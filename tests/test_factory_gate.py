"""The gate: `gate` and its records, a build starting current (`fresh`), gates sharing the
machine's slots, and `check`.

`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
on a change branch with its folder, as `/sdlc:intent` leaves one, so nothing here runs an agent.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path

import in_process
import orphans
import pytest
from factory_helpers import (
    EVIDENCE,
    FACTORY_PY,
    FULL,
    HOST_PATTERN,
    INTENT,
    NAME,
    NOISY,
    PRESSURE_SAMPLES,
    PRINTS_NOISE,
    ROOT,
    TOKEN,
    _build_report,
    _change,
    _commit_on_main,
    _escalated,
    _files,
    _fixed,
    _from_main,
    _gate,
    _gate_config,
    _git,
    _load,
    _main_moves,
    _on_main,
    _recorded,
    _round,
    _run,
    _verdicts,
    _verified,
    assert_clean,
    factory,
    needs_uv,
    sdlc,
)

# ---------------------------------------------------------------- the gate


def test_the_gate_runs_the_base_branchs_check_and_records_each_attempt(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """R1–R4: the base branch's command, never the checkout's; each attempt appended, the first
    line the latest; a red gate is a fix for the same builder, appended to the round's report,
    and the fixed build is gated again before any review."""
    root = _change(tmp_path)
    _gate_config(root, 'echo base-ran; test -z "$FAKE_GATE_FAIL"')
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "echo mine"\n')
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("gate", 1) and out["gate"]["current"] is None

    monkeypatch.setenv("FAKE_GATE_FAIL", "1")
    code, out = _gate(root, capsys)
    assert code == 1 and (out["verdict"], out["attempt"], out["exit"]) == ("FAIL", 1, "1")
    record = (folder / "build" / "round-1.gate.md").read_text(encoding="utf-8")
    assert record.startswith("GATE: FAIL\n") and "    base-ran" in record and "mine" not in record
    out = _verdicts(root, capsys)
    assert (out["next"], out["gate"]["fails"]) == ("fix", 1), "no reviewer on a red build"

    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("builder-1\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    assert code == 0 and out["to"].endswith("build/round-1.md"), out
    argv = claude()[-1]["argv"]
    assert "The gate failed on round 1" in argv[1] and argv[-2:] == ["--resume", "builder-1"]
    report = (folder / "build" / "round-1.md").read_text(encoding="utf-8")
    assert report.startswith("Built slice 1.") and "the report" in report, "added, not replaced"
    assert _verdicts(root, capsys)["next"] == "gate", "a fixed build is gated again"

    monkeypatch.delenv("FAKE_GATE_FAIL")
    code, out = _gate(root, capsys)
    assert code == 0 and (out["verdict"], out["attempt"]) == ("PASS", 2)
    record = (folder / "build" / "round-1.gate.md").read_text(encoding="utf-8")
    assert record.startswith("GATE: PASS\n") and record.count("## Attempt ") == 2
    assert [a["verdict"] for a in factory.run_state.read_gate(folder, 1)["attempts"]] == [
        "FAIL",
        "PASS",
    ]
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["missing"]) == ("review", 1, [*FULL, "docs"])


# ---------------------------------------------------------------- the round check (321)


def _round_config(root: Path, check: str, fast: str | None, build: str | None = None) -> None:
    """The base branch's `check`, and its `round_check` and `build` when given."""
    extra = "" if fast is None else f"round_check = {json.dumps(fast)}\n"
    extra += "" if build is None else f"build = {json.dumps(build)}\n"
    _gate_config(root, check, extra=extra)


def _attempt_lines(folder: Path, name: str = "round-1.gate.md") -> list[str]:
    return (folder / "build" / name).read_text(encoding="utf-8").splitlines()


def test_a_round_gate_runs_the_base_branchs_round_check(tmp_path, capsys) -> None:
    """321 R2: with `check` and `round_check` on the base branch, a round gate runs the base
    branch's `round_check`, never the checkout's own value."""
    root = _change(tmp_path)
    _round_config(root, "echo full-ran", "echo fast-ran")
    (root / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "echo mine"\nround_check = "echo my-fast"\n', encoding="utf-8"
    )
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 0 and (out["verdict"], out["scope"]) == ("PASS", "round"), out
    lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
    assert "Command: echo fast-ran" in lines and "    fast-ran" in lines, lines
    assert not [x for x in lines if "mine" in x or "my-fast" in x or "full-ran" in x], lines


def test_without_round_check_the_round_gate_is_unchanged(tmp_path, capsys) -> None:
    """321 R3: no `round_check` on the base branch (the checkout's own is never read): the gate
    runs `check`, its record has no `Scope:` line, and its output says `full` with no `why`."""
    root = _change(tmp_path)
    _round_config(root, "echo full-ran", None)
    (root / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "echo mine"\nround_check = "echo my-fast"\n', encoding="utf-8"
    )
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 0 and out["scope"] == "full" and "why" not in out, out
    lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
    assert "Command: echo full-ran" in lines and not [x for x in lines if "Scope" in x], lines


def test_round_check_alone_gates_nothing(tmp_path, capsys) -> None:
    """321 R3: `round_check` with no `check` refuses as a gate with no `check` does, and runs
    nothing."""
    root = _change(tmp_path)
    ran = tmp_path / "ran"
    _git(root, "checkout", "-q", "main")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(
        f"[commands]\nround_check = {json.dumps(f'touch {ran.as_posix()}')}\n", encoding="utf-8"
    )
    _git(root, "add", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "fast only")
    _git(root, "checkout", "-q", NAME)
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 1 and out["refusals"] == [
        "the base branch's .sdlc/config.toml has no [commands] check"
    ]
    assert not ran.exists()
    assert not (root / ".sdlc" / "work" / NAME / "build" / "round-1.gate.md").exists()


def test_the_landing_gate_runs_the_full_check(tmp_path, capsys) -> None:
    """321 R4: `gate --land` runs `check` and `gate --land --build` runs `build`, whatever
    `round_check` says, and neither record has a `Scope:` line."""
    root = _change(tmp_path)
    _round_config(root, "echo full-ran", "echo fast-ran", build="echo build-ran")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "reviews" / "land-1").mkdir(parents=True)
    code, out = _run(capsys, factory.cmd_gate, root, "008", True)
    assert code == 0 and out["scope"] == "full", out
    code, out = _run(capsys, factory.cmd_gate, root, "008", True, True)
    assert code == 0 and out["scope"] == "full", out
    for name, ran in (("land-1.gate.md", "full-ran"), ("land-1.build.md", "build-ran")):
        lines = _attempt_lines(folder, name)
        assert f"Command: echo {ran}" in lines, lines
        assert not [x for x in lines if "Scope" in x or "fast-ran" in x], lines


def test_the_round_check_is_told_its_paths_and_fork(tmp_path, capsys) -> None:
    """321 R5: the round check gets `SDLC_CHANGED`, `_changed_paths()` joined by newlines
    (committed, uncommitted and untracked; never the change's folder), and `SDLC_FORK`, the merge
    base as a full sha."""
    root = _change(tmp_path)
    seen = tmp_path / "seen"
    write = (
        f'printf "%s" "$SDLC_CHANGED" > "{seen.as_posix()}.paths"; '
        f'printf "%s" "$SDLC_FORK" > "{seen.as_posix()}.fork"'
    )
    _round_config(root, "true", write)
    (root / "a.py").write_text("a = 1\n", encoding="utf-8")
    _git(root, "add", "a.py")
    _git(root, "commit", "-q", "-m", "a")
    (root / "README.md").write_text("changed\n", encoding="utf-8")
    (root / "new.txt").write_text("new\n", encoding="utf-8")
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 0 and out["scope"] == "round", out
    paths = Path(f"{seen}.paths").read_text(encoding="utf-8")
    assert paths == "README.md\na.py\nnew.txt"
    assert paths.split("\n") == factory._changed_paths(root, "main")
    fork = Path(f"{seen}.fork").read_text(encoding="utf-8")
    assert fork == _git(root, "merge-base", "main", "HEAD") and len(fork) == 40


def test_no_other_command_sees_the_changed_paths(tmp_path, capsys, monkeypatch) -> None:
    """321 R5: values set in this process never reach a command: `child_env()` strips both, a
    full round gate and a landing gate see neither, and `_run_check()` sets them only when told."""
    monkeypatch.setenv("SDLC_CHANGED", "stale.py")
    monkeypatch.setenv("SDLC_FORK", "0" * 40)
    env = factory.child_env()
    assert "SDLC_CHANGED" not in env and "SDLC_FORK" not in env
    show = 'printf "%s|%s" "${SDLC_CHANGED-unset}" "${SDLC_FORK-unset}"'
    assert factory._run_check(tmp_path, show, True, 1).stdout == "unset|unset"
    told = factory._run_check(tmp_path, show, True, 1, {"SDLC_CHANGED": "a", "SDLC_FORK": "b"})
    assert told.stdout == "a|b"

    root = _change(tmp_path)
    _round_config(root, show, None)
    _build_report(root, 1)
    assert _gate(root, capsys)[0] == 0
    folder = root / ".sdlc" / "work" / NAME
    assert "    unset|unset" in _attempt_lines(folder)
    (folder / "reviews" / "land-1").mkdir(parents=True)
    assert _run(capsys, factory.cmd_gate, root, "008", True)[0] == 0
    assert "    unset|unset" in _attempt_lines(folder, "land-1.gate.md")


def test_no_other_command_sees_the_red_gate(tmp_path, monkeypatch) -> None:
    """564 R5: `SDLC_RED_GATE` and `SDLC_RED_ATTEMPT` set in this process never reach a command:
    `child_env()` strips both, and `_run_check()` sets them only when told, as for a bisect."""
    monkeypatch.setenv("SDLC_RED_GATE", "/stale/land-1.gate.md")
    monkeypatch.setenv("SDLC_RED_ATTEMPT", "9")
    assert factory.BISECT_ENV == ("SDLC_RED_GATE", "SDLC_RED_ATTEMPT")
    env = factory.child_env()
    assert "SDLC_RED_GATE" not in env and "SDLC_RED_ATTEMPT" not in env
    show = 'printf "%s|%s" "${SDLC_RED_GATE-unset}" "${SDLC_RED_ATTEMPT-unset}"'
    assert factory._run_check(tmp_path, show, True, 1).stdout == "unset|unset"
    red = dict(zip(factory.BISECT_ENV, ("a", "2"), strict=True))
    told = factory._run_check(tmp_path, show, True, 1, red)
    assert told.stdout == "a|2"


BISECT_RECORD = (
    "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: ./check.sh --failed\nScope: bisect\n"
    "Bisects: 003-cc/build/land-1.gate.md attempt 2\nBuild: abc\nExit: 0\nSeconds: 4.0\n"
    "Tree: unchanged\n\nLast 80 lines of its output:\n\n    1 passed in 0.1s\n"
    "\n## Attempt 2\n\nVerdict: PASS\nCommand: ./check.sh\nBuild: abc\nExit: 0\nSeconds: 9.0\n"
    "Tree: unchanged\n\nLast 80 lines of its output:\n\n    9 passed in 0.1s\n"
)


def test_a_bisect_attempt_reads_as_bisect(tmp_path) -> None:
    """564 R6: an attempt marked `Scope: bisect` reads as `bisect`, never `full`, in both readers,
    and `read_gate_file()` keeps its `Bisects:` line; an attempt without one reads `bisects`
    None."""
    path = tmp_path / "land-1.gate.md"
    path.write_text(BISECT_RECORD, encoding="utf-8", newline="\n")
    first, second = factory.read_gate_file(path)["attempts"]
    assert (first["scope"], first["bisects"]) == ("bisect", "003-cc/build/land-1.gate.md attempt 2")
    assert (second["scope"], second["bisects"]) == ("full", None)
    read = factory.run_records.read_gate_attempts(BISECT_RECORD)
    assert [a["scope"] for a in read] == ["bisect", "full"], read


@pytest.mark.portable
@pytest.mark.parametrize("key", ["round_remote", "land_remote", "bisect_remote"])
def test_a_remote_line_reads_as_the_attempts_remote(key) -> None:
    """572 R8: `Remote: <key>` reads as the attempt's `remote`, its `Scope:` read as before, an
    attempt without the line (or with a key no remote has) `remote` None; `pipeline_counts()`
    passes it through with each gate."""
    bisects = "Bisects: 003-cc/build/land-1.gate.md attempt 2\n"
    text = BISECT_RECORD.replace(bisects, f"{bisects}Remote: {key}\n", 1)
    other = text.split("\n## Attempt 2\n", 1)[1].replace("Build: abc", "Remote: other\nBuild: abc")
    text += f"\n## Attempt 3\n{other}"
    first, second, third = factory.run_records.read_gate_attempts(text)
    assert (first["remote"], first["scope"]) == (key, "bisect"), first
    assert (second["remote"], second["scope"]) == (None, "full"), second
    assert third["remote"] is None, "only a key a remote has"
    files = {factory.run_records.DECISION_FILE: "decided\n", "build/land-1.gate.md": text}
    counts = factory.run_records.pipeline_counts(
        files.get, lambda top: "\n".join(p for p in files if p.startswith(f"{top}/"))
    )
    assert [g["remote"] for g in counts["gates"]] == [key, None, None], counts["gates"]


def _orphaned(root: Path) -> None:
    """Make the change's branch share no history with `main`."""
    _git(root, "checkout", "-q", "--orphan", "lone")
    _git(root, "commit", "-q", "-m", "lone")
    _git(root, "branch", "-q", "-M", "lone", NAME)


@pytest.mark.parametrize(
    ("case", "why"),
    [("newline", "newline"), ("long", "longer than"), ("no fork", "no merge base")],
)
def test_a_round_gate_falls_back_to_the_full_check(tmp_path, capsys, monkeypatch, case, why):
    """321 R6: a changed path holding a newline, a list longer than `CHANGED_MAX`, or no merge
    base runs `check` as a full attempt, its output saying `scope: full` and why."""
    root = _change(tmp_path)
    _round_config(root, "echo full-ran", "echo fast-ran")
    if case == "newline":
        (root / "two\nlines.txt").write_text("x\n", encoding="utf-8")
    elif case == "long":
        (root / "a-long-enough-name.txt").write_text("x\n", encoding="utf-8")
        monkeypatch.setattr(factory, "CHANGED_MAX", 8)
    else:
        _orphaned(root)
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 0 and out["scope"] == "full" and why in out["why"], out
    lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
    assert "Command: echo full-ran" in lines and not [x for x in lines if "Scope" in x], lines


def test_a_round_attempt_says_its_scope(tmp_path, capsys) -> None:
    """321 R7: a round check's attempt has `Scope: round` right after `Command:`, and both
    readers give `scope`: `round` for it, `full` for an attempt without the line."""
    root = _change(tmp_path)
    _round_config(root, "echo full-ran", "echo fast-ran")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    assert _gate(root, capsys)[0] == 0
    lines = _attempt_lines(folder)
    at = lines.index("Command: echo fast-ran")
    assert lines[at + 1] == "Scope: round" and sum(x.startswith("Scope:") for x in lines) == 1
    (folder / "reviews" / "land-1").mkdir(parents=True)
    assert _run(capsys, factory.cmd_gate, root, "008", True)[0] == 0
    for name, scope in (("round-1.gate.md", "round"), ("land-1.gate.md", "full")):
        path = folder / "build" / name
        assert [a["scope"] for a in factory.read_gate_file(path)["attempts"]] == [scope]
        assert [a["scope"] for a in sdlc.run_records.gate_attempts(path)] == [scope]


def test_a_round_attempt_records_its_tree_and_changed_paths(tmp_path, capsys) -> None:
    """484 R1: a round attempt carries `Worktree:`, a tree of the checkout it ran on, its
    untracked work included (502 R10: read back by `git ls-tree`, never recomputed), and a
    round-scope one `Changed:`, the sha256 of the exact `SDLC_CHANGED` it was told; a full-scope
    round attempt has no `Changed:`, and a landing attempt neither line. `read_gate_file()` gives
    `worktree`, `changed` and `reused` (None when absent)."""
    root = _change(tmp_path)
    seen = tmp_path / "seen"
    _round_config(root, "true", f'printf "%s" "$SDLC_CHANGED" > "{seen.as_posix()}"')
    (root / "new.txt").write_text("new\n", encoding="utf-8")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    files = _git(root, "ls-files", "--cached", "--others", "--exclude-standard").splitlines()
    assert "new.txt" in files
    assert _gate(root, capsys)[0] == 0
    told = seen.read_text(encoding="utf-8")
    [attempt] = factory.read_gate_file(folder / "build" / "round-1.gate.md")["attempts"]
    tree = attempt["worktree"]
    assert tree, attempt
    assert sorted(_git(root, "ls-tree", "-r", "--name-only", tree).splitlines()) == sorted(files)
    assert attempt["changed"] == hashlib.sha256(told.encode("utf-8")).hexdigest(), attempt
    assert attempt["reused"] is None
    assert attempt["untracked"] == 1, "new.txt, untracked as it ran: a landing never reuses it"
    lines = _attempt_lines(folder)
    assert f"Worktree: {tree}" in lines and f"Changed: {attempt['changed']}" in lines

    _round_config(root, "true", None)  # a full-scope round attempt: no Changed:
    assert _gate(root, capsys)[0] == 0
    full = factory.read_gate_file(folder / "build" / "round-1.gate.md")["attempts"][-1]
    assert full["scope"] == "full" and full["worktree"] and full["changed"] is None, full

    (folder / "reviews" / "land-1").mkdir(parents=True)
    assert _run(capsys, factory.cmd_gate, root, "008", True)[0] == 0
    [land] = factory.read_gate_file(folder / "build" / "land-1.gate.md")["attempts"]
    assert (land["worktree"], land["changed"], land["reused"]) == (None, None, None), land
    assert land["untracked"] == 0 and "Untracked:" not in (
        folder / "build" / "land-1.gate.md"
    ).read_text("utf-8")
    text = (folder / "build" / "land-1.gate.md").read_text(encoding="utf-8")
    assert "Worktree:" not in text and "Changed:" not in text


def test_the_gate_counts_untracked_paths_as_the_landing_reads_them(tmp_path, capsys) -> None:
    """515 R2: a round attempt's `Untracked:` count is the landing's own reader
    (`landing.untracked_outside()`) given every change folder: an untracked file outside them is
    counted, while the id counter and another change's untracked file are not."""
    root = _change(tmp_path)
    _round_config(root, "true", "true")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    other = root / ".sdlc" / "work" / "002-other" / "notes.md"
    other.parent.mkdir(parents=True)
    for path in (root / "new.txt", root / ".sdlc" / "last-id", other):
        path.write_text("x\n", encoding="utf-8")
    assert _git(root, "status", "--porcelain", "--", ".sdlc/last-id").startswith("??")
    assert _gate(root, capsys)[0] == 0
    [attempt] = factory.read_gate_file(folder / "build" / "round-1.gate.md")["attempts"]
    assert attempt["untracked"] == 1, attempt
    assert "Untracked: 1" in _attempt_lines(folder)


def test_a_round_attempt_without_a_tree_still_records_its_verdict(
    tmp_path, capsys, monkeypatch
) -> None:
    """484 R1: when git can't write the tree, the `Worktree:` line is left out and the verdict
    stands."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    _build_report(root, 1)
    monkeypatch.setattr(factory, "worktree_tree", lambda root: None)
    code, out = _gate(root, capsys)
    assert code == 0 and out["verdict"] == "PASS", out
    assert "Worktree:" not in "\n".join(_attempt_lines(root / ".sdlc" / "work" / NAME))


# ------------------------------------------------- a round gate run off this machine (567)


def _remote_config(root: Path, fast: str, remote: str, check: str = "echo full-ran") -> None:
    """The base branch's `check`, `round_check` and `round_remote`, in a pool of 6 slots: a gate
    weighs 4 of them and is told 12 of 18 cores, an agent 1 and 3 (with `_cores(18)`)."""
    extra = f"round_check = {json.dumps(fast)}\nround_remote = {json.dumps(remote)}\n"
    _gate_config(root, check, extra=extra)
    _on_main(root, "[machine]\nslots = 6\n")


def _seen_holds(root: Path, out: Path) -> str:
    """A shell command writing every live hold's JSON, one a line, and `SDLC_CPUS` to `out`."""
    holds = shlex.quote(str(factory._slot_dir(root))) + "/" + factory.run_records.HOLD_GLOB
    return (
        f'for f in {holds}; do cat "$f"; echo; done > {shlex.quote(str(out))}.holds; '
        f'printf %s "$SDLC_CPUS" > {shlex.quote(str(out))}.cpus'
    )


def _read_holds(out: Path) -> tuple[list[dict], str]:
    text = Path(f"{out}.holds").read_text(encoding="utf-8")
    holds = [json.loads(line) for line in text.splitlines() if line.strip()]
    return holds, Path(f"{out}.cpus").read_text(encoding="utf-8")


def _marker(path: Path) -> str:
    return f"touch {shlex.quote(str(path))}"


def test_a_remote_round_gate_holds_one_agent_slot(tmp_path, capsys, monkeypatch) -> None:
    """567 R2: where a round gate would run `round_check` and the base branch names
    `round_remote`, the remote runs first, holding one agent slot (`step: remote-gate`, weight 1)
    and no gate's, told an agent's share in `SDLC_CPUS`."""
    root = _change(tmp_path)
    seen = tmp_path / "remote"
    _remote_config(root, "echo round-ran", f"{_seen_holds(root, seen)}; echo remote-ran")
    _cores(monkeypatch, 18)
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 0 and (out["verdict"], out["scope"]) == ("PASS", "round"), out
    holds, cpus = _read_holds(seen)
    held = [(h["kind"], h["step"], h["weight"]) for h in holds]
    assert held == [("agent", "remote-gate", 1)], holds
    assert cpus == "3", "an agent's share of 18 cores in a pool of 6, never a gate's 12"


@pytest.mark.parametrize("exit_code", [0, 1, 3])
def test_a_remote_round_gate_decides_on_its_own_exit(tmp_path, capsys, exit_code) -> None:
    """567 R3: any exit of `round_remote` but 75 decides the attempt, `round_check` never running:
    `Command:` the remote, `Exit:` its own, `Scope: round`, `Worktree:` and `Changed:` as any round
    attempt's; PASS only on 0."""
    root = _change(tmp_path)
    ran = tmp_path / "round-ran"
    remote = f"echo remote-said; exit {exit_code}"
    _remote_config(root, _marker(ran), remote)
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    verdict = "PASS" if exit_code == 0 else "FAIL"
    assert (code, out["verdict"], out["exit"]) == (int(verdict == "FAIL"), verdict, str(exit_code))
    assert not ran.exists(), "round_check ran after a remote that decided"
    assert "why" not in out, out
    lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
    at = lines.index(f"Command: {remote}")
    assert lines[at + 1] == "Scope: round" and f"Exit: {exit_code}" in lines, lines
    assert [x for x in lines if x.startswith("Worktree: ")], lines
    assert [x for x in lines if x.startswith("Changed: ")], lines
    # 572 R7: the remote that decided it, the last line before `Build:`, and in the output.
    build = next(i for i, x in enumerate(lines) if x.startswith("Build: "))
    assert lines[build - 1] == "Remote: round_remote", lines
    assert lines.count("Remote: round_remote") == 1 and out["remote"] == "round_remote", out
    assert not [x for x in lines if x.startswith("Fallback: ")], lines


def test_a_remote_fallback_runs_the_round_check_on_a_gates_share(
    tmp_path, capsys, monkeypatch
) -> None:
    """567 R4: on the remote's 75, its agent slot let go, `round_check` runs in the same call, told
    the same `ROUND_ENV` and a gate's share, holding a gate's fixed weight (`step: gate`)."""
    root = _change(tmp_path)
    remote, local = tmp_path / "remote", tmp_path / "local"
    told = tmp_path / "told"
    show = f'printf "%s|%s" "$SDLC_CHANGED" "$SDLC_FORK" > {shlex.quote(str(told))}'
    _remote_config(
        root,
        f"{_seen_holds(root, local)}; {show}.local",
        f"{_seen_holds(root, remote)}; {show}.remote; exit 75",
    )
    (root / "new.txt").write_text("new\n", encoding="utf-8")
    _cores(monkeypatch, 18)
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 0 and (out["verdict"], out["scope"]) == ("PASS", "round"), out
    holds, cpus = _read_holds(local)
    assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("gate", "gate", 4)], holds
    assert cpus == "12", "a gate's share, never an agent's"
    assert _read_holds(remote)[1] == "3"
    same = Path(f"{told}.remote").read_text(encoding="utf-8")
    assert "new.txt" in same.split("|")[0].split("\n"), same
    assert Path(f"{told}.local").read_text(encoding="utf-8") == same


def test_a_remote_fallback_is_one_attempt(tmp_path, capsys, monkeypatch) -> None:
    """567 R5: a fallback is one attempt of a round attempt's lines alone: `Command:` and `Exit:`
    `round_check`'s, `Seconds:` the two runs' and `Waited:` the two waits' sums, its tail the
    remote's output then the round check's, and the output's `why` saying so."""
    root = _change(tmp_path)
    fast, remote = "echo round-said; sleep 0.5", "echo remote-said; sleep 0.5; exit 75"
    _remote_config(root, fast, remote)
    _build_report(root, 1)
    real = factory.machine_pool.machine_slots
    waits = {"agent": 1.5, "gate": 2.0}

    @contextmanager
    def waited(root, machine, change, kind="gate", *args, **kwargs):
        with real(root, machine, change, kind, *args, **kwargs) as (slot, _):
            yield slot, waits[kind]

    monkeypatch.setattr(factory.machine_pool, "machine_slots", waited)
    code, out = _gate(root, capsys)
    assert code == 0 and out["verdict"] == "PASS", out
    assert "round_remote" in out["why"] and "75" in out["why"] and "round_check" in out["why"]
    assert out["waited"] == 3.5 and out["seconds"] >= 1.0, out
    folder = root / ".sdlc" / "work" / NAME
    text = (folder / "build" / "round-1.gate.md").read_text(encoding="utf-8")
    assert text.count("## Attempt ") == 1, text
    lines = text.splitlines()
    assert f"Command: {fast}" in lines and "Exit: 0" in lines and "Waited: 3.5" in lines, lines
    [seconds] = [x for x in lines if x.startswith("Seconds: ")]
    assert float(seconds.split()[1]) >= 1.0, seconds
    assert lines.index("    remote-said") < lines.index("    round-said"), lines
    # The same lines a round attempt with no remote has, and its `Fallback:` line (600).
    monkeypatch.setattr(factory.machine_pool, "machine_slots", real)
    _round_config(root, "echo full-ran", fast)
    assert _gate(root, capsys)[0] == 0
    keys = _attempt_keys(folder, 1)
    assert [k for k in keys if k != "Fallback"] == _attempt_keys(folder, 2), text
    assert keys.count("Fallback") == 1 and "Fallback" not in _attempt_keys(folder, 2), text
    assert "Scope" in _attempt_keys(folder, 1)


@pytest.mark.parametrize(
    "said, why",
    [
        (
            [
                "The remote gate couldn't run: an older try. The gate to run here: ./check.sh.",
                "polling the run",
                "The remote gate couldn't run: the run was cancelled. The gate to run here: "
                "./check.sh --round.",
            ],
            "the run was cancelled",
        ),
        (["nothing to say"], "no reason printed"),
    ],
)
def test_a_remote_fallback_says_why(tmp_path, capsys, said, why) -> None:
    """600: a remote's 75 writes `Fallback: <why>` where `Remote:` would stand, the remote's own
    reason from its last "The remote gate couldn't run: " line, up to the gate to run here, or
    `no reason printed`; the output's `why` says the same."""
    root = _change(tmp_path)
    remote = "; ".join(f"echo {shlex.quote(line)}" for line in said) + "; exit 75"
    _remote_config(root, "echo round-said", remote)
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 0 and out["verdict"] == "PASS", out
    assert out["why"].endswith(f": {why}"), out
    lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
    build = next(i for i, x in enumerate(lines) if x.startswith("Build: "))
    assert lines[build - 1] == f"Fallback: {why}", lines
    assert [x for x in lines if x.startswith("Fallback: ")] == [f"Fallback: {why}"], lines


def test_a_fallbacks_reason_names_no_path_here(tmp_path, capsys) -> None:
    """600: the `Fallback:` line is the remote's reason as the tail is, through `_placeholders()`,
    so a path on this machine reads as its mark."""
    root = _change(tmp_path)
    said = f"The remote gate couldn't run: no {root}/x. The gate to run here: ./check.sh --round."
    _remote_config(root, "echo round-said", f"echo {shlex.quote(said)}; exit 75")
    _build_report(root, 1)
    assert _gate(root, capsys)[0] == 0
    lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
    [line] = [x for x in lines if x.startswith("Fallback: ")]
    assert str(root) not in line and "<path-to-clone>/x" in line, line


def test_a_gate_record_hides_what_the_repo_never_commits(tmp_path, capsys, monkeypatch) -> None:
    """839: a red attempt and a green one keep no credential, no match of the base branch's
    `[evidence] redact` and no line of a key longer than the tail, a failing test's name kept; the
    record is still vouched for and reads back as before. A change's own patterns are ignored."""
    root = _change(tmp_path)
    _gate_config(root, f'{PRINTS_NOISE}; test -z "$FAKE_GATE_FAIL"')
    _on_main(root, f"[evidence]\nredact = ['{HOST_PATTERN}']\n")
    (root / ".sdlc" / "factory.toml").write_text("[evidence]\nredact = []\n", encoding="utf-8")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    monkeypatch.setenv("FAKE_OUT", NOISY)
    monkeypatch.setenv("FAKE_GATE_FAIL", "1")
    assert _gate(root, capsys)[1]["verdict"] == "FAIL"
    _fixed(root)
    monkeypatch.delenv("FAKE_GATE_FAIL")
    assert _gate(root, capsys)[1]["verdict"] == "PASS"
    path = folder / "build" / "round-1.gate.md"
    assert_clean(path.read_text(encoding="utf-8"))
    assert factory.vouched(root, folder, path)
    attempts = factory.read_gate_file(path)["attempts"]
    assert [(a["verdict"], a["command"]) for a in attempts] == [
        ("FAIL", f'{PRINTS_NOISE}; test -z "$FAKE_GATE_FAIL"'),
        ("PASS", f'{PRINTS_NOISE}; test -z "$FAKE_GATE_FAIL"'),
    ]
    assert factory.forbidden_lines(folder, root) == [], "nothing for defuse to find"


def test_a_gate_record_is_one_the_checker_finds_nothing_in(tmp_path, capsys, monkeypatch) -> None:
    """839 round 2: the writer cleans as the checker reads, so a pattern matching a mark, or the
    tail's first line, or a block above the cut, leaves no line `forbidden_lines()` names."""
    from factory_helpers import EDGE_TOML, assert_edge_clean, edge_output

    root = _change(tmp_path)
    _gate_config(root, PRINTS_NOISE)
    _on_main(root, EDGE_TOML)
    _build_report(root, 1)
    monkeypatch.setenv("FAKE_OUT", edge_output(80))
    assert _gate(root, capsys)[1]["verdict"] == "PASS"
    folder = root / ".sdlc" / "work" / NAME
    assert_edge_clean((folder / "build" / "round-1.gate.md").read_text(encoding="utf-8"))
    assert factory.forbidden_lines(folder, root) == []


def test_a_fallbacks_reason_hides_a_credential(tmp_path, capsys, monkeypatch) -> None:
    """839: the `Fallback:` line is the remote's words, so it is cleaned as the tail is."""
    root = _change(tmp_path)
    said = f"The remote gate couldn't run: GH_TOKEN={TOKEN} was refused. The gate to run here: x."
    monkeypatch.setenv("FAKE_SAID", said)
    _remote_config(root, "echo round-said", 'echo "$FAKE_SAID"; exit 75')
    _build_report(root, 1)
    assert _gate(root, capsys)[0] == 0
    [line] = [x for x in _attempt_lines(root / ".sdlc" / "work" / NAME) if x.startswith("Fallback")]
    assert TOKEN not in line and line.endswith("was refused"), line


def _attempt_keys(folder: Path, n: int) -> list[str]:
    """The `Key:` names of attempt `n`'s lines in the round's gate record, in order."""
    text = (folder / "build" / "round-1.gate.md").read_text(encoding="utf-8")
    part = text.split(f"## Attempt {n}\n", 1)[1].split("## Attempt ", 1)[0]
    found = [re.match(r"^(\w+):", x) for x in part.splitlines()]
    return [m.group(1) for m in found if m]


def test_a_remote_75_falls_back_even_where_75_is_busy(tmp_path, capsys) -> None:
    """567 R6: with `[park] exit = 75`, the remote's 75 falls back and never parks; the round
    check's own 75 is read for busy as today."""
    root = _change(tmp_path)
    busy = 'printf "SDLC-BUSY-RESOURCE: staging db\\n"; exit 75'
    _remote_config(root, "echo round-ran", busy)
    _on_main(root, "[machine]\nslots = 6\n[park]\nexit = 75\n")
    _build_report(root, 1)
    parked = root / ".sdlc" / "work" / NAME / factory.run_records.PARKED
    code, out = _gate(root, capsys)
    assert code == 0 and out["verdict"] == "PASS", out
    assert not parked.exists()
    _gate_config(root, "true", extra=f"round_check = {json.dumps(busy)}\n"
                 f"round_remote = {json.dumps(busy)}\n")  # fmt: skip
    code, out = _gate(root, capsys)
    assert code == 1 and out["verdict"] == "BUSY", out
    assert parked.is_file()


def test_a_remote_round_gate_that_edits_the_tree_fails(tmp_path, capsys) -> None:
    """567 R7: a remote that changes the change's files fails the attempt, whatever its exit, and
    `round_check` doesn't run."""
    root = _change(tmp_path)
    ran = tmp_path / "round-ran"
    _remote_config(root, _marker(ran), "printf more >> README.md; exit 75")
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 1 and out["verdict"] == "FAIL" and out["exit"] == "75", out
    assert out["tree"] == "changed: README.md" and not ran.exists(), out
    assert "Tree: changed: README.md" in _attempt_lines(root / ".sdlc" / "work" / NAME)


def test_a_remote_fallback_that_waits_past_the_slot_wait_parks(
    tmp_path, capfd, monkeypatch
) -> None:
    """567 R8: a fallback whose gate slots stay held past `SLOT_WAIT` parks on `SLOT_BUSY`,
    recording no attempt, as a gate that never got its slots does."""
    root = _change(tmp_path)
    remote = tmp_path / "remote-ran"
    _remote_config(root, "echo round-ran", f"{_marker(remote)}; exit 75")
    _build_report(root, 1)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.2)
    machine = factory.machine_pool.machine_of(6)
    with factory.machine_pool.machine_slots(root, machine, "009-other") as (slot, _):
        assert slot == 0, "the gates' turn held by another gate"
        capfd.readouterr()
        code = factory.cmd_gate(root, "008")
        out = json.loads(capfd.readouterr().out)
    assert remote.exists(), "the remote ran on its agent slot"
    assert code == 1 and out["verdict"] == "BUSY", out
    assert out["parked"]["resource"] == factory.run_records.SLOT_BUSY["resource"], out
    folder = root / ".sdlc" / "work" / NAME
    assert not (folder / "build" / "round-1.gate.md").exists()
    assert (folder / factory.run_records.PARKED).is_file()


def test_a_remote_round_gate_never_teaches_the_gate_history(tmp_path, capsys, monkeypatch):
    """567 R9: the remote's use and history rows name `step: remote-gate`, never `gate`; a
    fallback's local run writes a `gate`'s."""
    monkeypatch.setattr(factory, "HISTORY_MIN_WALL", 0)
    root = _change(tmp_path)
    _remote_config(root, "echo round-ran", "echo remote-ran")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir()
    _build_report(root, 1)
    where = factory._slot_dir(root)

    def steps() -> tuple[list[str], list[str]]:
        use = (folder / factory.run_records.MACHINE_USE).read_text(encoding="utf-8")
        history = factory.machine_pool._history_rows(where)
        return [json.loads(x)["step"] for x in use.splitlines()], [r["step"] for r in history]

    assert _gate(root, capsys)[0] == 0
    assert steps() == (["remote-gate"], ["remote-gate"])
    _gate_config(root, "true", extra='round_check = "echo round-ran"\n'
                 'round_remote = "echo remote-ran; exit 75"\n')  # fmt: skip
    assert _gate(root, capsys)[0] == 0
    assert steps() == (["remote-gate"] * 2 + ["gate"], ["remote-gate"] * 2 + ["gate"])


@pytest.mark.parametrize("case", ["landing", "long"])
def test_round_remote_never_runs_outside_a_round_check(tmp_path, capsys, monkeypatch, case):
    """567 R10: `round_remote` runs only where `round_check` would: never at a landing, nor in a
    round sent back to `check` by its changed paths."""
    root = _change(tmp_path)
    ran = tmp_path / "remote-ran"
    _remote_config(root, "echo round-ran", _marker(ran))
    folder = root / ".sdlc" / "work" / NAME
    if case == "landing":
        (folder / "reviews" / "land-1").mkdir(parents=True)
        code, out = _run(capsys, factory.cmd_gate, root, "008", True)
    else:
        (root / "a-long-enough-name.txt").write_text("x\n", encoding="utf-8")
        monkeypatch.setattr(factory, "CHANGED_MAX", 8)
        _build_report(root, 1)
        code, out = _gate(root, capsys)
    assert code == 0 and out["scope"] == "full", out
    assert not ran.exists()


# ------------------------------------------------- a landing gate run off this machine (572)


def _land_remote_config(root: Path, remote: str, check: str = "echo check-ran",
                        extra: str = "", factory_toml: str = "") -> None:  # fmt: skip
    """The base branch's `check` and `land_remote`, in a pool of 6 slots, as `_remote_config`'s."""
    _gate_config(root, check, extra=f"land_remote = {json.dumps(remote)}\n{extra}")
    _on_main(root, f"[machine]\nslots = 6\n{factory_toml}")


def _gate_landing(root: Path, capsys) -> tuple[int, dict]:
    """`gate --land` on change 008, a landing round under way and no train."""
    (root / ".sdlc" / "work" / NAME / "reviews" / "land-1").mkdir(parents=True, exist_ok=True)
    return _run(capsys, factory.cmd_gate, root, "008", True)


def _land_lines(root: Path) -> list[str]:
    return _attempt_lines(root / ".sdlc" / "work" / NAME, "land-1.gate.md")


def test_a_remote_landing_gate_holds_one_agent_slot(tmp_path, capsys, monkeypatch) -> None:
    """572 R2: where a landing's gate would run `check` and the base branch names `land_remote`,
    the remote runs first, holding one agent slot (`step: remote-gate`, weight 1) at the landing's
    level, and no gate's, told an agent's share in `SDLC_CPUS`."""
    root = _change(tmp_path)
    seen, ran = tmp_path / "remote", tmp_path / "check-ran"
    _land_remote_config(root, f"{_seen_holds(root, seen)}; echo remote-ran", _marker(ran))
    _cores(monkeypatch, 18)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir()
    code, out = _gate_landing(root, capsys)
    assert code == 0 and (out["verdict"], out["scope"]) == ("PASS", "full"), out
    holds, cpus = _read_holds(seen)
    held = [(h["kind"], h["step"], h["weight"]) for h in holds]
    assert held == [("agent", "remote-gate", 1)], holds
    assert cpus == "3", "an agent's share of 18 cores in a pool of 6, never a gate's 12"
    use = (folder / factory.run_records.MACHINE_USE).read_text(encoding="utf-8").splitlines()
    assert [(json.loads(x)["step"], json.loads(x)["level"]) for x in use] == [
        ("remote-gate", "land")
    ], use
    assert not ran.exists(), "check never ran after a remote that decided"


@pytest.mark.parametrize("exit_code", [0, 1, 3])
def test_a_remote_landing_gate_decides_on_its_own_exit(tmp_path, capsys, exit_code) -> None:
    """572 R4: any exit of `land_remote` but 75 decides the attempt, `check` never running:
    `Command:` the remote, `Exit:` its own, no `Scope:`, `Remote: land_remote` the last line
    before `Build:`, `remote` in the output and no `why`; PASS only on 0."""
    root = _change(tmp_path)
    ran = tmp_path / "check-ran"
    remote = f"echo remote-said; exit {exit_code}"
    _land_remote_config(root, remote, _marker(ran))
    code, out = _gate_landing(root, capsys)
    verdict = "PASS" if exit_code == 0 else "FAIL"
    assert (code, out["verdict"], out["exit"]) == (int(verdict == "FAIL"), verdict, str(exit_code))
    assert not ran.exists(), "check ran after a remote that decided"
    assert "why" not in out and out["remote"] == "land_remote", out
    lines = _land_lines(root)
    at = lines.index(f"Command: {remote}")
    assert lines[at + 1] == "Remote: land_remote" and lines[at + 2].startswith("Build: "), lines
    assert f"Exit: {exit_code}" in lines and not [x for x in lines if x.startswith("Scope:")]
    [attempt] = factory.run_records.read_gate_attempts("\n".join(lines))
    assert (attempt["scope"], attempt["remote"]) == ("full", "land_remote"), attempt


def test_a_remote_landing_fallback_is_one_attempt_of_check(tmp_path, capsys, monkeypatch) -> None:
    """572 R5: on the remote's 75, its agent slot let go, `check` runs here on a gate's share
    (`step: gate`), in one attempt: `Command:` and `Exit:` `check`'s, no `Remote:` line,
    `Seconds:` and `Waited:` the two runs' sums, its tail the remote's output first, and a `why`
    naming `land_remote`, 75 and `check`."""
    root = _change(tmp_path)
    local = tmp_path / "local"
    check = f"{_seen_holds(root, local)}; echo check-said; sleep 0.5"
    _land_remote_config(root, "echo remote-said; sleep 0.5; exit 75", check)
    _cores(monkeypatch, 18)
    real = factory.machine_pool.machine_slots
    waits = {"agent": 1.5, "gate": 2.0}

    @contextmanager
    def waited(root, machine, change, kind="gate", *args, **kwargs):
        with real(root, machine, change, kind, *args, **kwargs) as (slot, _):
            yield slot, waits[kind]

    monkeypatch.setattr(factory.machine_pool, "machine_slots", waited)
    code, out = _gate_landing(root, capsys)
    assert code == 0 and out["verdict"] == "PASS" and "remote" not in out, out
    assert out["why"] == ("[commands] land_remote couldn't run (exit 75), so [commands] check "
                          "ran here: no reason printed"), out  # fmt: skip
    assert out["waited"] == 3.5 and out["seconds"] >= 1.0, out
    holds, cpus = _read_holds(local)
    assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("gate", "gate", 4)], holds
    assert cpus == "12", "a gate's share, never an agent's"
    text = (root / ".sdlc" / "work" / NAME / "build" / "land-1.gate.md").read_text("utf-8")
    assert text.count("## Attempt ") == 1, text
    lines = text.splitlines()
    assert f"Command: {check}" in lines and "Exit: 0" in lines and "Waited: 3.5" in lines, lines
    assert not [x for x in lines if x.startswith("Remote:")], lines
    assert lines.index("    remote-said") < lines.index("    check-said"), lines


def test_a_remote_landing_gate_that_edits_the_tree_fails(tmp_path, capsys) -> None:
    """572 R5: a remote that changes the change's files and exits 75 fails the attempt, and
    `check` doesn't run."""
    root = _change(tmp_path)
    ran = tmp_path / "check-ran"
    _land_remote_config(root, "printf more >> README.md; exit 75", _marker(ran))
    code, out = _gate_landing(root, capsys)
    assert code == 1 and out["verdict"] == "FAIL" and out["exit"] == "75", out
    assert out["tree"] == "changed: README.md" and not ran.exists(), out


def test_a_remote_landing_75_never_parks(tmp_path, capsys) -> None:
    """572 R5: with `[park] exit = 75`, the remote's 75 falls back to `check` and never parks."""
    root = _change(tmp_path)
    busy = 'printf "SDLC-BUSY-RESOURCE: staging db\\n"; exit 75'
    _land_remote_config(root, busy, factory_toml="[park]\nexit = 75\n")
    code, out = _gate_landing(root, capsys)
    assert code == 0 and out["verdict"] == "PASS" and "land_remote" in out["why"], out
    assert not (root / ".sdlc" / "work" / NAME / factory.run_records.PARKED).exists()


def test_a_remote_landing_fallback_that_waits_past_the_slot_wait_parks(
    tmp_path, capfd, monkeypatch
) -> None:
    """572 R5: a fallback whose gate slots stay held past `SLOT_WAIT` is busy on `SLOT_BUSY`,
    recording no attempt: at a landing, a `problem` that stops the train, as any landing gate's
    slot wait is."""
    root = _change(tmp_path)
    remote = tmp_path / "remote-ran"
    _land_remote_config(root, f"{_marker(remote)}; exit 75")
    (root / ".sdlc" / "work" / NAME / "reviews" / "land-1").mkdir(parents=True)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.2)
    machine = factory.machine_pool.machine_of(6)
    with factory.machine_pool.machine_slots(root, machine, "009-other") as (slot, _):
        assert slot == 0, "the gates' turn held by another gate"
        capfd.readouterr()
        code = factory.cmd_gate(root, "008", True)
        out = json.loads(capfd.readouterr().out)
    assert remote.exists(), "the remote ran on its agent slot"
    assert code == 1 and out["verdict"] == "BUSY" and out["problem"], out
    assert out["busy"]["resource"] == factory.run_records.SLOT_BUSY["resource"], out
    assert not (root / ".sdlc" / "work" / NAME / "build" / "land-1.gate.md").exists()


@pytest.mark.parametrize("key", ["land_remote", "bisect_remote"])
def test_land_remote_is_read_from_the_base_branch_alone(tmp_path, capsys, monkeypatch, key):
    """572 R1: a `land_remote` or `bisect_remote` set only in the change's own checkout never
    runs: the landing runs the base branch's `check`, and a landing gate at a bisected prefix the
    base branch's `bisect_check`; no attempt says `Remote:`."""
    root = _change(tmp_path)
    ran = tmp_path / "remote-ran"
    local = "echo check-ran" if key == "land_remote" else "echo bisect-ran"
    extra = f"bisect_check = {json.dumps(local)}\n" if key == "bisect_remote" else ""
    _gate_config(root, "echo check-ran", extra=extra)
    if key == "bisect_remote":
        _in_a_train(monkeypatch, bisect=local)
    own = f'[commands]\ncheck = "echo mine"\n{key} = {json.dumps(_marker(ran))}\n'
    (root / ".sdlc" / "config.toml").write_text(own, encoding="utf-8")
    code, out = _gate_landing(root, capsys)
    assert code == 0 and out["verdict"] == "PASS" and "remote" not in out, out
    assert out["scope"] == ("full" if key == "land_remote" else "bisect"), out
    lines = _land_lines(root)
    assert not ran.exists() and f"Command: {local}" in lines, lines
    assert not [x for x in lines if x.startswith("Remote:")], lines


def _in_a_train(monkeypatch, *, rest=None, bisect=None, leaks=()) -> None:
    """Change 008 at a landing in a train, the train's readers stood in: a reused round attempt
    with `rest` its remainder, else `bisect` its bisected prefix's command, or `leaks`."""
    found = {"from": "round-1", "attempt": 1, "tree": "0" * 40, "scope": "round"} if rest else None
    monkeypatch.setattr(factory.train, "train_names", lambda root, folder: ({}, {}))
    monkeypatch.setattr(factory.train, "leak_scan", lambda root, folder: (list(leaks), []))
    monkeypatch.setattr(factory.train, "reusable_gate", lambda state, name: found)
    monkeypatch.setattr(
        factory.train,
        "land_rest_for",
        lambda root, base, f: (rest, {"SDLC_CHANGED": ""}) if rest else None,
    )
    red = {"SDLC_RED_GATE": "/x/land-1.gate.md", "SDLC_RED_ATTEMPT": "1"}
    said = "009-x/build/land-1.gate.md attempt 1"
    monkeypatch.setattr(
        factory.train,
        "bisect_for",
        lambda root, state, name: (bisect, red, said) if bisect else None,
    )
    monkeypatch.setattr(factory.train, "train_gating", lambda root, folder, what: None)


@pytest.mark.parametrize(
    "case", ["round", "full round", "land build", "land_rest", "bisect", "leak", "check", "hand"]
)
def test_land_remote_runs_only_where_a_landing_runs_check(tmp_path, capfd, monkeypatch, case):
    """572 R6: `land_remote` never runs in a build round (with `round_check` or without), under
    `gate --land --build`, at a landing that runs `land_rest`, at a bisected prefix, at a
    leak-red gate, under `factory.py check` or under `sdlc.py gate`."""
    capsys = capfd  # `check` and `sdlc.py gate` write through the fd; `_run` reads either
    root = _change(tmp_path)
    ran = tmp_path / "remote-ran"
    extra = 'round_check = "echo round-ran"\n' if case == "round" else ""
    extra += 'build = "echo build-ran"\n' if case == "land build" else ""
    _land_remote_config(root, _marker(ran), extra=extra)
    if case in ("land_rest", "bisect", "leak"):
        _in_a_train(monkeypatch, rest="echo rest-ran" if case == "land_rest" else None,
                    bisect="echo bisect-ran" if case == "bisect" else None,
                    leaks=["a leak"] if case == "leak" else ())  # fmt: skip
    if case in ("round", "full round", "check", "hand"):
        _build_report(root, 1)
    if case in ("round", "full round"):
        code, out = _gate(root, capsys)
        assert code == 0 and out["scope"] == ("round" if case == "round" else "full"), out
    elif case == "land build":
        (root / ".sdlc" / "work" / NAME / "reviews" / "land-1").mkdir(parents=True)
        code, out = _run(capsys, factory.cmd_gate, root, "008", True, True)
        assert code == 0 and out["verdict"] == "PASS", out
    elif case == "check":
        assert factory.cmd_check(root, "008") == 0, capfd.readouterr()
    elif case == "hand":
        assert sdlc.cmd_gate(root, "008") == 0, capfd.readouterr()
    else:
        code, out = _gate_landing(root, capsys)
        assert out["scope"] == {"leak": "full"}.get(case, case), out
        assert code == (1 if case == "leak" else 0), out
    assert not ran.exists(), "land_remote ran outside a landing's check"


# ------------------------------------------------- a bisect run off this machine (572)


def _bisect_remote_config(root: Path, remote: str, local: str = "echo bisect-ran",
                          extra: str = "") -> None:  # fmt: skip
    """The base branch's `check`, `bisect_check` and `bisect_remote`, in a pool of 6 slots."""
    extra = f"bisect_check = {json.dumps(local)}\nbisect_remote = {json.dumps(remote)}\n{extra}"
    _gate_config(root, "echo check-ran", extra=extra)
    _on_main(root, "[machine]\nslots = 6\n")


def _told(out: Path) -> str:
    """A shell command writing the red record a bisect was told to `out`."""
    return f'printf "%s|%s" "$SDLC_RED_GATE" "$SDLC_RED_ATTEMPT" > {shlex.quote(str(out))}'


def test_a_remote_bisect_holds_one_agent_slot_and_is_told_the_red(
    tmp_path, capsys, monkeypatch
) -> None:
    """572 R3: at a bisected prefix, with `bisect_remote` on the base branch, the remote runs in
    `bisect_check`'s place first, told the same `BISECT_ENV`, holding one agent slot
    (`step: remote-gate`) at the landing's level, told an agent's share."""
    root = _change(tmp_path)
    seen, told, local = tmp_path / "remote", tmp_path / "told", tmp_path / "local-ran"
    _bisect_remote_config(root, f"{_seen_holds(root, seen)}; {_told(told)}", _marker(local))
    _in_a_train(monkeypatch, bisect=_marker(local))
    _cores(monkeypatch, 18)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir()
    code, out = _gate_landing(root, capsys)
    assert code == 0 and (out["verdict"], out["scope"]) == ("PASS", "bisect"), out
    holds, cpus = _read_holds(seen)
    assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("agent", "remote-gate", 1)]
    assert cpus == "3", "an agent's share, never a gate's"
    assert told.read_text(encoding="utf-8") == "/x/land-1.gate.md|1"
    use = (folder / factory.run_records.MACHINE_USE).read_text(encoding="utf-8").splitlines()
    assert [json.loads(x)["level"] for x in use] == ["land"], use
    assert not local.exists(), "bisect_check never ran after a remote that decided"


@pytest.mark.parametrize("exit_code", [0, 1, 3])
def test_a_remote_bisect_decides_on_its_own_exit(tmp_path, capsys, monkeypatch, exit_code):
    """572 R4: any exit of `bisect_remote` but 75 decides the attempt, `bisect_check` never
    running: `Command:` the remote, `Scope: bisect` and its `Bisects:` line, then
    `Remote: bisect_remote` the last line before `Build:`; PASS only on 0."""
    root = _change(tmp_path)
    local = tmp_path / "local-ran"
    remote = f"echo remote-said; exit {exit_code}"
    _bisect_remote_config(root, remote, _marker(local))
    _in_a_train(monkeypatch, bisect=_marker(local))
    code, out = _gate_landing(root, capsys)
    verdict = "PASS" if exit_code == 0 else "FAIL"
    assert (code, out["verdict"], out["exit"]) == (int(verdict == "FAIL"), verdict, str(exit_code))
    assert not local.exists() and "why" not in out and out["remote"] == "bisect_remote", out
    lines = _land_lines(root)
    at = lines.index(f"Command: {remote}")
    assert lines[at + 1 : at + 4] == [
        "Scope: bisect", "Bisects: 009-x/build/land-1.gate.md attempt 1", "Remote: bisect_remote",
    ] and lines[at + 4].startswith("Build: "), lines  # fmt: skip
    [attempt] = factory.run_records.read_gate_attempts("\n".join(lines))
    assert (attempt["scope"], attempt["remote"]) == ("bisect", "bisect_remote"), attempt


def test_a_remote_bisect_fallback_runs_bisect_check_here(tmp_path, capsys, monkeypatch) -> None:
    """572 R5: on the remote's 75, `bisect_check` runs here on a gate's share, told the same red,
    in one attempt: its `Command:` and `Exit:`, `Scope: bisect` and `Bisects:`, no `Remote:`,
    the remote's output first in its tail, and a `why` naming `bisect_remote`, 75 and
    `bisect_check`."""
    root = _change(tmp_path)
    told, local = tmp_path / "told", tmp_path / "local"
    check = f"{_seen_holds(root, local)}; {_told(told)}; echo local-said"
    _bisect_remote_config(root, "echo remote-said; exit 75", check)
    _in_a_train(monkeypatch, bisect=check)
    _cores(monkeypatch, 18)
    code, out = _gate_landing(root, capsys)
    assert code == 0 and (out["verdict"], out["scope"]) == ("PASS", "bisect"), out
    why = "[commands] bisect_remote couldn't run (exit 75), so [commands] bisect_check ran here: "
    why += "no reason printed"
    assert out["why"] == why and "remote" not in out, out
    holds, cpus = _read_holds(local)
    assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("gate", "gate", 4)], holds
    assert cpus == "12" and told.read_text(encoding="utf-8") == "/x/land-1.gate.md|1"
    lines = _land_lines(root)
    at = lines.index(f"Command: {check}")
    assert lines[at + 1 : at + 4] == [
        "Scope: bisect",
        "Bisects: 009-x/build/land-1.gate.md attempt 1",
        "Fallback: no reason printed",
    ], lines
    assert lines[at + 4].startswith("Build: ") and not [x for x in lines if "Remote:" in x], lines
    assert lines.index("    remote-said") < lines.index("    local-said"), lines


@pytest.mark.parametrize(
    "case", ["tip", "land_rest", "leak", "round", "full round", "land build", "patch"]
)
def test_bisect_remote_runs_only_where_bisect_check_would(tmp_path, capfd, monkeypatch, case):
    """572 R6: `bisect_remote` never runs where no bisected prefix is gated: at a train's tip or a
    prefix the reuse rules settle (`bisect_for()` giving none), at a landing's remainder or a
    leak, in a build or patch round, or under `gate --land --build`."""
    root = _change(tmp_path)
    ran = tmp_path / "remote-ran"
    extra = 'round_check = "echo round-ran"\n' if case in ("round", "patch") else ""
    extra += 'build = "echo build-ran"\n' if case == "land build" else ""
    _bisect_remote_config(root, _marker(ran), extra=extra)
    if case in ("tip", "land_rest", "leak"):
        _in_a_train(monkeypatch, rest="echo rest-ran" if case == "land_rest" else None,
                    leaks=["a leak"] if case == "leak" else ())  # fmt: skip
        code, out = _gate_landing(root, capfd)
        assert out["scope"] == ("land_rest" if case == "land_rest" else "full"), out
    elif case == "land build":
        (root / ".sdlc" / "work" / NAME / "reviews" / "land-1").mkdir(parents=True)
        code, out = _run(capfd, factory.cmd_gate, root, "008", True, True)
        assert code == 0, out
    elif case == "patch":
        monkeypatch.setattr(factory, "patch_state", lambda root, folder: {"state": "running",
                            "round": 1})  # fmt: skip
        monkeypatch.setattr(factory, "patch_asks", lambda root, folder: {1: {"base": "HEAD"}})
        code, out = _run(capfd, factory.cmd_gate, root, "008", False, False, True)
        assert code == 0 and out["patch"] == 1, out
    else:
        _build_report(root, 1)
        code, out = _gate(root, capfd)
        assert code == 0, out
    assert not ran.exists(), "bisect_remote ran where no bisected prefix is gated"


def test_every_gate_attempt_records_its_slot_wait(tmp_path, capsys) -> None:
    """175 R3: each attempt carries `Waited:` right after `Seconds:`, the wait `gate_slot()`
    yielded (0.0 for none), read back by `run_records.py`; a landing gate's record too."""
    root = _change(tmp_path)
    _gate_config(root, "echo ok")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    assert _gate(root, capsys)[0] == 0
    assert _gate(root, capsys)[0] == 0
    lines = (folder / "build" / "round-1.gate.md").read_text(encoding="utf-8").splitlines()
    seconds = [i for i, line in enumerate(lines) if factory.run_records.SECONDS_RE.match(line)]
    assert len(seconds) == 2, lines
    assert all(factory.run_records.WAITED_RE.match(lines[i + 1]) for i in seconds), lines
    assert sum(bool(factory.run_records.WAITED_RE.match(line)) for line in lines) == 2
    assert lines[seconds[0] + 1] == "Waited: 0.0"


def test_the_gate_records_no_path_of_this_machine(tmp_path, capsys, monkeypatch) -> None:
    """087: `claude plugin validate` prints its manifests' absolute paths and `pytest -n auto` a
    failing worker's venv, and the record is committed with the change, so the checkout reads
    `<path-to-clone>` and the home directory `<home>`. Home holds the checkout here: the checkout
    is written first, so it never reads `<home>/…`."""
    monkeypatch.setenv("HOME", str(tmp_path))
    root = _change(tmp_path)
    _gate_config(
        root,
        'echo "Validating marketplace manifest: $PWD/.claude-plugin/marketplace.json"; '
        'echo "[gw0] crashed under $HOME/.cache/uv/venv"; exit 1',
    )
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 1 and (out["verdict"], out["exit"]) == ("FAIL", "1")
    folder = root / ".sdlc" / "work" / NAME
    record = (folder / "build" / "round-1.gate.md").read_text(encoding="utf-8")
    for path in {str(root), str(root.resolve()), str(tmp_path), str(tmp_path.resolve())}:
        assert path not in record, path
    assert "    Validating marketplace manifest: <path-to-clone>/.claude-plugin/" in record
    assert "    [gw0] crashed under <home>/.cache/uv/venv" in record
    assert [
        (a["verdict"], a["exit"]) for a in factory.run_state.read_gate(folder, 1)["attempts"]
    ] == [("FAIL", "1")]


def test_the_gate_records_no_temp_path_or_user_name(tmp_path, capsys, monkeypatch) -> None:
    """A failing test's `tmp_path` sits under the temp directory, in pytest's `pytest-of-<login>`:
    the record reads `<tmp>`, and the login name `<user>` inside a marked path, while the same
    word in prose stays as it was printed."""
    temp = tmp_path / "T"
    temp.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(temp))
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    for name in ("LOGNAME", "USER", "LNAME", "USERNAME"):
        monkeypatch.setenv(name, "drafter")
    monkeypatch.setenv("FAKE_TMP_PATH", f"{temp}/pytest-of-drafter/popen-gw4/test_x0")
    root = _change(tmp_path)
    _gate_config(
        root,
        'echo "tmp_path = PosixPath(\'$FAKE_TMP_PATH\')"; echo "drafter said hi"; exit 1',
    )
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 1 and out["verdict"] == "FAIL"
    record = (root / ".sdlc" / "work" / NAME / "build" / "round-1.gate.md").read_text("utf-8")
    assert "    tmp_path = PosixPath('<tmp>/pytest-of-<user>/popen-gw4/test_x0')" in record
    assert "    drafter said hi" in record
    for path in {str(temp), str(temp.resolve()), "pytest-of-drafter"}:
        assert path not in record, path


def _forbidden_shapes() -> re.Pattern:
    """`tests/test_nothing_local.py`'s `PATTERNS`, the shapes the gate refuses in any record."""
    scan = _load("nothing_local_for_factory", ROOT / "tests" / "test_nothing_local.py")
    return re.compile("|".join(scan.PATTERNS), re.IGNORECASE)


def test_a_path_under_home_is_filed_in_a_form_the_scan_accepts(tmp_path, monkeypatch) -> None:
    """135: a path under the home directory but outside the clone, or a clone path that output
    cut short, keeps the directory after home: written `~/…`, it reads as a home path to the scan
    and the gate fails on a record whose change is fine."""
    monkeypatch.setenv("HOME", str(tmp_path))
    root = _change(tmp_path)
    text = (
        f"node at {tmp_path}/.nvm/versions/node/bin/node\n"
        f"cut short: {tmp_path}/repo-but-cut/s...\n"
        f"elsewhere: {tmp_path.resolve().as_posix()}/projects/other/x.py\n"
    )
    filed = factory._placeholders(text, root)
    assert str(tmp_path) not in filed and str(tmp_path.resolve()) not in filed
    assert f"{factory.run_records.HOME_MARK}/projects/other/x.py" in filed
    assert _forbidden_shapes().search(filed) is None, filed


def test_a_path_is_marked_only_as_a_whole_path(tmp_path, monkeypatch) -> None:
    """A temp directory as short as Linux's `/tmp` is a substring of `/var/tmp` and `/tmpfoo`:
    each is left as printed, and only the temp directory itself, whole, reads `<tmp>`."""
    temp = tmp_path / "t"
    temp.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(temp))
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    root = _change(tmp_path)
    text = f"{temp}/x and {temp}, then /var{temp}/y and {temp}foo/z\n"
    filed = factory._placeholders(text, root)
    assert filed == f"<tmp>/x and <tmp>, then /var{temp}/y and {temp}foo/z\n", filed


def _temp_at_tmp(tmp_path: Path, monkeypatch, resolved: str) -> Path:
    """A change's checkout on a machine whose temp folder is `/tmp`, which resolves to `resolved`,
    whatever this machine's own is."""
    real = Path.resolve

    def resolve(self: Path, strict: bool = False) -> Path:
        return Path(resolved) if self == Path("/tmp") else real(self, strict)

    monkeypatch.setattr(Path, "resolve", resolve)
    monkeypatch.setattr(tempfile, "tempdir", "/tmp")
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    return _change(tmp_path)


def test_a_path_right_after_a_mark_is_not_marked_again(tmp_path, monkeypatch) -> None:
    """548: with the temp folder at `/tmp`, as on Linux, `mktemp -d`'s `/tmp/tmp.a1` is marked
    once however often its text is, and a path after any other mark is part of that mark's."""
    root = _temp_at_tmp(tmp_path, monkeypatch, "/tmp")
    once = factory._placeholders("cd /tmp/tmp.a1/host\n", root)
    assert once == "cd <tmp>/tmp.a1/host\n"
    assert factory._placeholders(once, root) == once
    for kept in ("<path-to-clone>/tmp/x", "<home>/tmp/x", "<tmp>/pytest-of-<user>/tmp.a1"):
        assert factory._placeholders(kept, root) == kept


def test_a_temp_folder_with_two_spellings_is_marked_once(tmp_path, monkeypatch) -> None:
    """548: on a Mac with `TMPDIR=/tmp`, `/tmp` is a link to `/private/tmp`: a path marked by the
    longer spelling isn't marked again by the shorter."""
    root = _temp_at_tmp(tmp_path, monkeypatch, "/private/tmp")
    text = "/private/tmp/tmp.a1 and /tmp/tmp.a1\n"
    assert factory._placeholders(text, root) == "<tmp>/tmp.a1 and <tmp>/tmp.a1\n"


def test_a_redirect_s_path_is_still_marked(tmp_path, monkeypatch) -> None:
    """548: only a mark's own `>` keeps the path after it: a redirect's doesn't, nor does a line's
    start, a space, a quote or an `=`."""
    root = _temp_at_tmp(tmp_path, monkeypatch, "/tmp")
    text = "/tmp/a >/tmp/b 2>>/tmp/c '/tmp/d' \"/tmp/e\" F=/tmp/f /var/tmp/g /tmpfoo\n"
    assert factory._placeholders(text, root) == (
        "<tmp>/a ><tmp>/b 2>><tmp>/c '<tmp>/d' \"<tmp>/e\" F=<tmp>/f /var/tmp/g /tmpfoo\n"
    )


def test_every_reply_is_filed_without_this_machine_s_paths(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """135: an agent quoting `git worktree list` names the main checkout and the change's own
    worktree, and a reply is committed with the change: the builder's report and the spec draft
    read `<path-to-clone>` and the home mark, never the path, and what the agent concluded
    stays as it said it."""
    monkeypatch.setenv("HOME", str(tmp_path))
    root, tree = _from_main(tmp_path)
    folder = tree / ".sdlc" / "work" / NAME
    quoted = (
        f"- CHANGE: scripts/x.py: keep it\n\n## Evidence\n\n$ git worktree list\n"
        f"{root.resolve()}  abc123 [main]\n{tree}  def456 [{NAME}]\n"
        f"$ which node\n{tmp_path}/.nvm/bin/node\nexit: 0\n"
    )
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "Built it.\n" + quoted)
    code, out = _run(capsys, factory.cmd_agent, tree, "008", "build", None, None)
    assert code == 0, out
    report = (tree / out["to"]).read_text(encoding="utf-8")
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "---\nid: 008\n---\n\n# 008 — spec\n\n" + quoted)
    code, out = _run(capsys, factory.cmd_agent, tree, "008", "spec", None, None)
    assert code == 0, out
    draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
    for filed in (report, draft):
        for path in {str(root), str(root.resolve()), str(tree), str(tmp_path)}:
            assert path not in filed, path
        assert "<path-to-clone>  abc123 [main]\n" in filed
        assert f"<path-to-clone>  def456 [{NAME}]\n" in filed
        assert f"{factory.run_records.HOME_MARK}/.nvm/bin/node\n" in filed
        assert "- CHANGE: scripts/x.py: keep it\n" in filed
        assert _forbidden_shapes().search(filed) is None, filed


def test_a_reply_citing_its_own_change_by_number_is_filed_by_its_full_name(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """Bug 2026-11-18-42: an agent that cites its own change's folder by bare number or glob
    has it filed as the full folder name, which the gate's scan accepts; another change's number,
    a longer number, a path already named in full and a `*` followed by more of a name (nit
    2026-11-18-62) are left as the agent wrote them, but for the scan's placeholder."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    # Built from parts: written whole, each citation is the shape the scan refuses in this file.
    w, n = "work/", "008"
    reply = (
        "Built it.\n\n## Evidence\n\n"
        f"$ ls .sdlc/{w}{n}*/build\nround-1.md\nexit: 0\n"
        f"$ cat .sdlc/{w}{n}/intent.md\nid: 008\nexit: 0\n"
        f"Seen in {w}{n}, and in {w}{n}* too.\n"
        f"Already whole: {w}{NAME}/plan.md, {w}{n}9, {w}009 and {w}{n}-*.\n"
        f"Not a glob: {w}{n}*x.\n"
    )
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", reply)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    filed = (root / out["to"]).read_text(encoding="utf-8")
    assert f"$ ls .sdlc/{w}{NAME}/build\n" in filed
    assert f"$ cat .sdlc/{w}{NAME}/intent.md\n" in filed
    assert f"Seen in {w}{NAME}, and in {w}{NAME} too.\n" in filed
    assert f"Already whole: {w}{NAME}/plan.md, {w}<{n}9>, {w}<009> and {w}{n}-*.\n" in filed
    assert f"Not a glob: {w}<{n}>*x.\n" in filed, "never backtracked off its `*`"
    assert "Built it.\n\n## Evidence\n" in filed and "round-1.md\nexit: 0\n" in filed
    assert _forbidden_shapes().search(filed) is None, filed
    assert (folder / "build" / "round-1.md").is_file()


def test_the_shapes_the_factory_defuses_are_the_scan_s() -> None:
    """`DEFUSE` holds `tests/test_nothing_local.py`'s `PATTERNS`, in order: a shape the scan
    gains is one the factory writes as a placeholder too."""
    scan = _load("nothing_local_for_defuse", ROOT / "tests" / "test_nothing_local.py")
    assert [shape for shape, _ in factory.run_records.DEFUSE] == scan.PATTERNS


def test_a_record_quoting_the_tests_fixtures_is_filed_in_a_form_the_scan_accepts(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """A reply quoting a test's output names the fixtures' changes and homes, which the scan
    refuses in any committed record: each is filed as its placeholder, and the gate's own copy of
    a failing test's output too, so a red gate never makes the next one red."""
    root = _change(tmp_path)
    w = "work/"
    quoted = (
        f"E  assert '$ ls .sdlc/{w}046*/build' in report\n"
        "Cloned to /Users/"
        "someone/code/x, /home/"
        "someone/code/x and ~/"
        "code/x.\n"
        "Kept: ~/.claude/plugins/ and /Users/<name>/.\n"
    )
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "Built it.\n\n" + quoted)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    filed = (root / out["to"]).read_text(encoding="utf-8")
    assert f"$ ls .sdlc/{w}<046>*/build" in filed
    assert "/Users/<name>/code/x, /home/<name>/code/x and ~/<dir>/x" in filed
    assert "Kept: ~/.claude/plugins/ and /Users/<name>/." in filed
    assert _forbidden_shapes().search(filed) is None, filed
    (root / "quoted.txt").write_text(quoted, encoding="utf-8")
    _gate_config(root, "cat quoted.txt; exit 1")
    _gate(root, capsys)
    record = factory.gate_path(root / ".sdlc" / "work" / NAME, 1).read_text(encoding="utf-8")
    assert f"{w}<046>*" in record and _forbidden_shapes().search(record) is None, record


def test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """Nit 2026-11-18-72: the scan also refuses each regex in the main checkout's gitignored
    `.sdlc/terms.local`, so a reply quoting one is filed with it as `<term>`, from the change's
    own worktree, where the file has no copy. A line written by hand is named by `defuse` and
    the approver by its path and line, never the term, and `defuse` rewrites it."""
    root, tree = _from_main(tmp_path)
    folder = tree / ".sdlc" / "work" / NAME
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "terms.local").write_text("# kept out\n\n\\bstale widgets\\b\n")
    reply = "Built it for Stale Widgets.\n\n## Evidence\n\n$ grep x\nstale widgets\nexit: 0\n"
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", reply)
    code, out = _run(capsys, factory.cmd_agent, tree, "008", "build", None, None)
    assert code == 0, out
    filed = (tree / out["to"]).read_text(encoding="utf-8")
    assert "Built it for <term>.\n" in filed and "\n<term>\nexit: 0\n" in filed, filed
    assert "widgets" not in filed.lower()
    (folder / "notes.md").write_text("Seen in stale widgets first.\n", encoding="utf-8")
    assert factory.forbidden_lines(folder, tree) == ["notes.md:1"]
    code, out = _run(capsys, factory.cmd_defuse, tree, "008")
    assert code == 0 and out["changed"] == ["notes.md"] and out["left"] == [], out
    assert (folder / "notes.md").read_text(encoding="utf-8") == "Seen in <term> first.\n"
    assert "widgets" not in json.dumps(out)


def test_an_approver_s_decision_stops_on_a_folder_the_scan_would_refuse(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """The approver ends a build: a line the scan refuses anywhere in the folder, written by
    hand or filed before the rule, stops the change then, naming the file and line and the
    command that rewrites it, never at the landing's gate."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    (folder / "notes.md").write_text("Seen in work/" + "046 first.\n", encoding="utf-8")
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "DECISION: READY\n\n**Why.** Fine.\n")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "approve", None, None)
    assert code == 1 and "notes.md:1" in out["problem"], out
    assert "factory.py defuse 008" in out["problem"] and "046" not in out["problem"]
    assert (folder / "decision.md").is_file()
    code, out = _run(capsys, factory.cmd_defuse, root, "008")
    assert code == 0 and out["changed"] == ["notes.md"] and out["left"] == [], out
    assert (folder / "notes.md").read_text(encoding="utf-8") == "Seen in work/<046> first.\n"
    assert factory.forbidden_lines(folder) == []
    (folder / "decision.md").unlink()
    code, out = _run(capsys, factory.cmd_agent, root, "008", "approve", None, None)
    assert code == 0 and "problem" not in out, out


def test_a_third_red_gate_in_a_round_is_a_stop(tmp_path, capsys) -> None:
    """R5: two fixes a round; the third red gate stops the change, never a review."""
    root = _change(tmp_path)
    _gate_config(root, "exit 3")
    _build_report(root, 1)
    for fix in range(factory.GATE_FIXES):
        _gate(root, capsys)
        assert _verdicts(root, capsys)["next"] == "fix", fix
        _fixed(root)
    _gate(root, capsys)
    out = _verdicts(root, capsys)
    assert out["next"] == "stop"
    assert any("the gate failed 3 times in round 1: exit 3" in p for p in out["problems"])


def test_a_passed_gate_stays_current_while_only_the_change_folder_moves(tmp_path, capsys) -> None:
    """644: rewriting the round's report, or any file in the change's own folder, leaves a passed
    gate current, so the round goes to review, not to the gate again."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    folder = root / ".sdlc" / "work" / NAME
    (root / "README.md").write_text("built\n", encoding="utf-8")
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert (code, out["verdict"]) == (0, "PASS"), out
    assert _verdicts(root, capsys)["next"] == "review"
    report = folder / "build" / "round-1.md"
    report.write_text(report.read_text(encoding="utf-8") + "\nMended.\n", encoding="utf-8")
    (folder / "notes.md").write_text("- [ ] later\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert out["next"] == "review" and out["gate"]["current"] == "PASS", out


@pytest.mark.parametrize("edit", ["edited", "added", "removed"])
def test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted(tmp_path, capsys, edit):
    """644: any edit to a path that can land, with no snapshot after it, makes the gate due."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    (root / "README.md").write_text("built\n", encoding="utf-8")
    (root / "kept.txt").write_text("kept\n", encoding="utf-8")
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert (code, out["verdict"]) == (0, "PASS"), out
    if edit == "edited":
        (root / "README.md").write_text("built again\n", encoding="utf-8")
    elif edit == "added":
        (root / "other.txt").write_text("new\n", encoding="utf-8")
    else:
        (root / "kept.txt").unlink()
    out = _verdicts(root, capsys)
    assert out["next"] == "gate" and out["gate"]["current"] is None, out


def test_a_red_gate_is_gated_again_after_a_fix_that_edits_no_code(tmp_path, capsys) -> None:
    """644: a red gate stays current only while its report stands too, so a fix that only reports
    (a flaky check, say) is gated again rather than sent back to fix forever."""
    root = _change(tmp_path)
    _gate_config(root, "exit 3")
    _build_report(root, 1)
    _gate(root, capsys)
    assert _verdicts(root, capsys)["next"] == "fix"
    _fixed(root)
    out = _verdicts(root, capsys)
    assert out["next"] == "gate" and out["gate"]["current"] is None, out


def test_a_gate_that_edits_the_tree_is_a_fix_not_a_rerun(tmp_path, capsys) -> None:
    """644: a red attempt's build is the tree as the gate left it, so a gate that wrote into a
    landable path sends the builder to fix it, never straight back to the gate on that edit."""
    root = _change(tmp_path)
    _gate_config(root, "printf more >> README.md")
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 1 and out["tree"] == "changed: README.md", out
    out = _verdicts(root, capsys)
    assert out["next"] == "fix" and out["gate"]["current"] == "FAIL", out


def test_a_gate_that_changes_the_tree_or_runs_too_long_fails(tmp_path, capsys, monkeypatch):
    """R2: PASS only on exit 0, within the timeout, with the tree as the gate found it."""
    root = _change(tmp_path)
    _gate_config(root, "printf more >> README.md")
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 1 and out["exit"] == "0" and out["tree"] == "changed: README.md"
    _gate_config(root, "exec sleep 5")
    monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
    code, out = _gate(root, capsys)
    assert code == 1 and out["exit"] == "timeout" and out["attempt"] == 2


def test_a_gate_leaves_out_what_the_base_ignores(tmp_path, capsys) -> None:
    """422: gate output under a path the base branch's committed rules ignore, untracked in a
    change whose older rules don't, never changes the tree the gate compares, by `_unlanded()`'s
    rule; a path the base doesn't ignore still does."""
    root = _change(tmp_path)
    _gate_config(root, "mkdir -p out && printf ran > out/gate.log")
    _git(root, "checkout", "-q", "main")
    (root / ".gitignore").write_text("out/\n", encoding="utf-8", newline="\n")
    _git(root, "add", ".gitignore")
    _git(root, "commit", "-q", "-m", "main ignores out/")
    _git(root, "checkout", "-q", NAME)
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert (code, out["verdict"]) == (0, "PASS"), out
    assert (root / "out" / "gate.log").is_file(), "an ignored path is never deleted"
    _gate_config(root, "printf ran > gate.log")
    code, out = _gate(root, capsys)
    assert code == 1 and out["tree"] == "changed: gate.log", out


def test_landing_hashes_never_reads_an_unlanded_output(tmp_path, monkeypatch) -> None:
    """693 R20: `_landing_hashes()` drops what can never land before it hashes, so a gate's
    output the base ignores is never read; a path that can land is still hashed."""
    root = _change(tmp_path)
    _git(root, "checkout", "-q", "main")
    (root / ".gitignore").write_text("out/\n", encoding="utf-8", newline="\n")
    _git(root, "add", ".gitignore")
    _git(root, "commit", "-q", "-m", "main ignores out/")
    _git(root, "checkout", "-q", NAME)
    (root / "out").mkdir()
    (root / "out" / "gate.log").write_text("ran\n", encoding="utf-8", newline="\n")
    (root / "README.md").write_text("a repo, changed\n", encoding="utf-8", newline="\n")
    read, real = [], Path.read_bytes
    monkeypatch.setattr(Path, "read_bytes", lambda p: read.append(p.name) or real(p))
    hashes = factory._landing_hashes(root, "main")
    assert "README.md" in hashes and "out/gate.log" not in hashes, hashes
    assert "README.md" in read and "gate.log" not in read, read


def test_with_no_gate_the_build_goes_to_review(tmp_path, capsys) -> None:
    """R6: no `[commands] check` on the base branch, no step and no file, and why."""
    root = _change(tmp_path)
    _build_report(root, 1)
    out = _verdicts(root, capsys)
    assert out["next"] == "review" and out["gate"] is None and "[commands] check" in out["gate_why"]
    code, out = _gate(root, capsys)
    assert code == 1 and "no [commands] check" in out["refusals"][0]
    assert not (root / ".sdlc" / "work" / NAME / "build" / "round-1.gate.md").exists()


def test_the_light_depth_is_gated_too(tmp_path, capsys) -> None:
    """R7: a diff touching no sensitive path runs light, and its build is gated all the same."""
    root = _change(tmp_path)
    _gate_config(root, "true", '[review]\nsensitive = ["secrets/"]\n')
    _build_report(root, 1)
    out = _verdicts(root, capsys)
    assert (out["depth"], out["next"]) == ("light", "gate")


def test_a_reviewed_round_is_never_gated_after_the_fact(tmp_path, capsys) -> None:
    """R14: a run from before the gate, its round reviewed with no gate file, reads as it did."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    _round(root, 1, code="CHANGES")
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("arbitrate", 1) and out["problems"] == []


def test_close_counts_the_red_gates_only_for_a_run_that_had_one(tmp_path, capsys) -> None:
    """R10: `gate_fail` from the committed gate files reaches `Sdlc-Rework`; a run with no gate
    file says nothing, never 0, so an old trailer reads as unknown."""
    metrics = sdlc.metrics
    root = _change(tmp_path)
    _gate_config(root, "test -f fixed.txt")
    _round(root, 1)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").write_text("DECISION: READY\n\nAll pass.\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "built, no gate yet")
    assert "gate_fail" not in sdlc.closing._factory_files(root, NAME)
    _gate(root, capsys)
    (root / "fixed.txt").write_text("ok\n", encoding="utf-8")
    _fixed(root)
    _gate(root, capsys)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "gated")
    found = sdlc.closing._factory_files(root, NAME)
    assert found["gate_fail"] == 1 and found["rounds"] == 1, "the gate file is no review round"
    done = metrics.rework([], {}, found, None, 2)
    assert done["gate_fail"] == 1
    assert any("gate_fail=1" in line for line in metrics.in_change_trailers(done, {}, None))
    old = {k: v for k, v in found.items() if k != "gate_fail"}
    assert "gate_fail" not in metrics.rework([], {}, old, None, 2)


def test_a_fix_is_refused_unless_the_gate_is_red(tmp_path, capsys, claude) -> None:
    root = _change(tmp_path)
    _gate_config(root, "true")
    _build_report(root, 1)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    assert code == 1 and "verdicts says 'gate'" in out["refusals"][0] and not claude()


def test_measuring_reads_which_sessions_were_the_factorys_agents(tmp_path) -> None:
    root = _change(tmp_path)
    runs = root / ".sdlc" / "work" / NAME / "runs"
    runs.mkdir()
    (runs / "builder.sessions").write_text("s-1\ns-2\n", encoding="utf-8")
    (runs / "reviewer-code.sessions").write_text("s-3\n", encoding="utf-8")
    (runs / "reviewer-ui.sessions").write_text("s-4\n", encoding="utf-8")
    (runs / "reviewer-ux.sessions").write_text("s-5\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the run")
    found = sdlc.closing._agent_sessions(root, NAME, f".sdlc/work/{NAME}")
    assert found == {"s-1": "builder", "s-2": "builder", "s-3": "reviewer-code",
                     "s-4": "reviewer-ui", "s-5": "reviewer-ux"}  # fmt: skip


def test_a_resolver_session_is_its_own_role(tmp_path) -> None:
    """149 R12: a session in `runs/resolver.sessions` is named `resolver`, never `builder`."""
    root = _change(tmp_path)
    runs = root / ".sdlc" / "work" / NAME / "runs"
    runs.mkdir()
    (runs / "builder.sessions").write_text("s-1\n", encoding="utf-8")
    (runs / "resolver.sessions").write_text("s-2\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the run")
    found = sdlc.closing._agent_sessions(root, NAME, f".sdlc/work/{NAME}")
    assert found == {"s-1": "builder", "s-2": "resolver"}


def test_ready_lists_what_can_ship_in_the_order_to_ship_it(tmp_path, capsys) -> None:
    root = tmp_path / "repo"
    root.mkdir()
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    changes = (
        ("009-second", "[008]", "test"),
        ("008-first", "", "test"),
        ("010-busy", "", "build"),
    )
    for name, deps, stage in changes:
        tree = tmp_path / name
        _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
        folder = tree / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        text = INTENT.format(tier=2, stage=stage).replace("idea:\n", f"idea:\ndepends_on: {deps}\n")
        (folder / "intent.md").write_text(text, encoding="utf-8")
        (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
        (tree / "README.md").write_text(f"{name} edits this\n", encoding="utf-8")
    code, out = _run(capsys, factory.parking.cmd_ready, root)
    assert code == 0
    assert [r["change"] for r in out["ready"]] == ["008-first", "009-second"], "010 isn't ready"
    first, second = out["ready"]
    assert second["depends_on"] == ["008"] and first["overlaps"] == ["009-second"]
    assert first["cost"]["usd"] == 0.0 and first["cost"]["runs"] == 0, "no runs recorded yet"


def test_ready_leaves_a_stopped_run_out(tmp_path, capsys) -> None:
    """R13: a stopped run sits at `stage: build`, its record or not, and is never ready."""
    root = tmp_path / "repo"
    root.mkdir()
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    tree = tmp_path / NAME
    _git(root, "worktree", "add", "-q", "-b", NAME, str(tree), "main")
    folder = tree / ".sdlc" / "work" / NAME
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT.format(tier=2, stage="build"), encoding="utf-8")
    (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
    (folder / "runs").mkdir()
    (folder / factory.run_records.STOPPED).write_text(
        factory.stop_text(NAME, "rerun", ["a problem"]), encoding="utf-8"
    )
    code, out = _run(capsys, factory.parking.cmd_ready, root)
    assert code == 0 and out["ready"] == []


# ---------------------------------------------------------------- a build starts current (101)


def _behind(tmp_path: Path, slug: str = "fresh") -> tuple[Path, Path]:
    """A host repo and a change made by `sdlc.py new --worktree`, its folder uncommitted, as
    `/sdlc:intent` leaves one: (main checkout, the change's worktree)."""
    root = tmp_path / "host"
    root.mkdir(parents=True)
    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    code, _, said = factory._sdlc(["new", slug, "--tier", "2", "--worktree"], root)
    assert code == 0, said
    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    return root, tree


def _no_stash_or_merge(root: Path) -> None:
    assert _git(root, "stash", "list") == "", "never a stash"
    assert _git(root, "rev-list", "--merges", "--all") == "", "never a merge"


@needs_uv
def test_fresh_fast_forwards_a_change_behind_the_base(tmp_path, capsys, monkeypatch) -> None:
    """101 R2: a change with no commits of its own, two behind, moves onto `main`'s tip through
    `sdlc.py base`, its uncommitted folder carried across byte for byte, with the undo."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root, tree = _behind(tmp_path)
    folder = tree / ".sdlc" / "work" / tree.name
    _commit_on_main(root, "one.txt", "1\n")
    _commit_on_main(root, "two.txt", "2\n")
    before, files = _git(tree, "rev-parse", "HEAD"), _files(folder)
    code, out = _run(capsys, factory.cmd_fresh, tree, "001")
    assert (code, out["state"], out["behind"]) == (0, "fast-forwarded", 2), out
    assert _git(tree, "rev-parse", "HEAD") == _git(root, "rev-parse", "main")
    assert before.startswith(out["from"]) and out["head"] == _git(tree, "rev-parse", "--short",
                                                                  "HEAD")  # fmt: skip
    assert f"reset --keep {before}" in out["undo"] and out["refusals"] == []
    assert _files(folder) == files, "the change's folder, as it was"
    _no_stash_or_merge(root)
    code, out = _run(capsys, factory.cmd_fresh, tree, "001")
    assert (code, out["state"], out["behind"]) == (0, "current", 0), out


@needs_uv
def test_fresh_reports_the_base_it_pulled(tmp_path, capsys, monkeypatch) -> None:
    """681 R15: `fresh` carries the pull `sdlc.py base` made, the change moved onto the remote's
    tip; null where the repo has no remote."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root, tree = _behind(tmp_path)
    code, out = _run(capsys, factory.cmd_fresh, tree, "001")
    assert (code, out["state"], out["pull"]) == (0, "current", None), out
    bare, mate = tmp_path / "origin.git", tmp_path / "mate"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "origin", "main")
    _git(tmp_path, "clone", "-q", str(bare), str(mate))
    _commit_on_main(mate, "theirs.txt", "a teammate's\n")
    _git(mate, "push", "-q", "origin", "main")
    code, out = _run(capsys, factory.cmd_fresh, tree, "001")
    assert (code, out["state"]) == (0, "fast-forwarded"), out
    pull = out["pull"] or {}
    assert pull.get("state") == "pulled" and pull.get("commits") == 1, out
    assert _git(tree, "rev-parse", "HEAD") == _git(mate, "rev-parse", "HEAD")


def test_fresh_holds_a_run_that_stopped_part_way(tmp_path, capsys, monkeypatch) -> None:
    """101 R3: at `stage: build` its rounds were gated and reviewed on the base they had, so
    nothing moves, and `sdlc.py` isn't run at all."""
    root = _change(tmp_path, 2, "build")
    _main_moves(root, "one.txt")
    monkeypatch.setattr(factory, "_sdlc", lambda *a: pytest.fail("held: nothing to run"))
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    assert (code, out["state"], out["behind"]) == (0, "held", 1), out
    assert "landing rebases and gates it again" in out["reason"]
    assert _git(root, "rev-parse", "HEAD") == head and out["head"] == out["from"]


def test_fresh_refuses_a_stage_no_fresh_run_starts_from(tmp_path, capsys, monkeypatch) -> None:
    root = _change(tmp_path, 2, "test")
    monkeypatch.setattr(factory, "_sdlc", lambda *a: pytest.fail("refused: nothing to run"))
    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    assert (code, out["state"]) == (1, "refused") and "no decision.md" in out["refusals"][0]
    root = _change(tmp_path / "b", 1, "design")
    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    assert code == 1 and "tier 1 at stage: design" in out["refusals"][0], out
    root = _change(tmp_path / "c", 2, "test")
    _escalated(root)
    ran = []
    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd: ran.append(args) or (
        0, {"action": "current", "undo": None}, ""))  # fmt: skip
    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    assert (code, out["state"], ran) == (0, "current", [["base", NAME]]), "a restart starts fresh"


@needs_uv
def test_fresh_resolves_what_git_can_and_stops_on_a_real_conflict(
    tmp_path, capsys, monkeypatch
) -> None:
    """101 R4: (a) uncommitted work `main` then changes differently: `resolve` meets a real
    conflict, `fresh` aborts it and refuses, the worktree as it found it; (b) a commit of its own
    and uncommitted work, `main` changing another file: resolved, the work still uncommitted."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root, tree = _behind(tmp_path / "a")
    folder = tree / ".sdlc" / "work" / tree.name
    (tree / "README.md").write_text("the change's one\ntwo\nthree\n", encoding="utf-8")
    _commit_on_main(root, "README.md", "main's one\ntwo\nthree\n")
    head, files, status = _git(tree, "rev-parse", "HEAD"), _files(folder), _git(tree, "status")
    code, out = _run(capsys, factory.cmd_fresh, tree, "001")
    assert (code, out["state"]) == (1, "refused"), out
    assert "README.md" in out["refusals"][0] and "/sdlc:ship" in out["refusals"][0]
    assert _git(tree, "rev-parse", "HEAD") == head and out["head"] == out["from"]
    assert (tree / "README.md").read_text(encoding="utf-8") == "the change's one\ntwo\nthree\n"
    assert _files(folder) == files and _git(tree, "status") == status
    _no_stash_or_merge(root)

    root, tree = _behind(tmp_path / "b")
    (tree / "mine.txt").write_text("a commit of its own\n", encoding="utf-8")
    _git(tree, "add", "mine.txt")
    _git(tree, "commit", "-q", "-m", "the change's own")
    (tree / "README.md").write_text("the change's one\ntwo\nthree\n", encoding="utf-8")
    _commit_on_main(root, "other.txt", "elsewhere\n")
    code, out = _run(capsys, factory.cmd_fresh, tree, "001")
    assert (code, out["state"]) == (0, "resolved"), out
    assert "--abort" in out["undo"]
    main = _git(root, "rev-parse", "main")
    assert _git(tree, "rev-parse", "HEAD^") == main, "its own commit, onto main's tip"
    assert (tree / "README.md").read_text(encoding="utf-8").startswith("the change's one")
    assert "README.md" in _git(tree, "status", "--porcelain"), "the work still uncommitted"
    _no_stash_or_merge(root)


@needs_uv
def test_fresh_refuses_a_real_conflict_for_the_person(tmp_path, capsys, monkeypatch) -> None:
    """580 R5: `fresh_branch()` tells a real conflict it aborted cleanly (`conflict`, its bare
    words) from every other refusal, while `fresh`'s own output stays as it was: `state: refused`,
    the files named, left for the person; an abort that fails is still `refused`, its undo said."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root, tree = _behind(tmp_path)
    (tree / "README.md").write_text("the change's one\ntwo\nthree\n", encoding="utf-8")
    _commit_on_main(root, "README.md", "main's one\ntwo\nthree\n")
    head = _git(tree, "rev-parse", "HEAD")
    said = f"{tree.name} conflicts with main in README.md"
    assert factory.fresh_branch(tree, tree.name, "main") == ("conflict", None, said, None)
    assert _git(tree, "rev-parse", "HEAD") == head, "aborted: as it was"
    code, out = _run(capsys, factory.cmd_fresh, tree, "001")
    assert (code, out["state"]) == (1, "refused"), out
    assert out["refusals"] == [
        f"{said}: left as it was, for the person to resolve with /sdlc:ship from its worktree, "
        "or sdlc.py resolve"
    ], out

    def stand(args: list[str], cwd: Path, **more) -> tuple[int, dict, str]:
        if args[0] == "base":
            return 1, {"action": "refused", "resolvable": True, "reason": "a conflict"}, ""
        if "--abort" in args:
            return 1, {"state": "refused", "reason": "no rebase to abort"}, ""
        return 1, {"state": "conflict", "conflicted": ["README.md"], "undo": "the undo"}, ""

    monkeypatch.setattr(factory, "_sdlc", stand)
    state, undo, why, _ = factory.fresh_branch(tree, tree.name, "main")
    assert (state, undo) == ("refused", None) and why.startswith(f"{said}: left as it was"), why
    assert "resolve --abort refused (no rebase to abort): undo: the undo" in why


def test_fresh_refuses_without_its_own_sdlc(tmp_path, capsys, monkeypatch) -> None:
    """101 R5: no `sdlc.py` of the factory's version, and nothing moves."""
    root = _change(tmp_path, 2, "design")
    _main_moves(root, "one.txt")
    monkeypatch.setattr(factory, "sdlc_path", lambda *a: (None, "no sdlc 9.9 beside this factory"))
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    assert (code, out["state"]) == (1, "refused") and "no sdlc 9.9" in out["refusals"][0], out
    assert _git(root, "rev-parse", "HEAD") == head


# ---------------------------------------------------------------- gates share the machine (101)
# A gate that stamps when it starts and ends, from the worktree it runs in, and takes a second.
STAMP = (
    "import os, sys, time\n"
    "with open(sys.argv[2], 'a', encoding='utf-8', newline='\\n') as f:\n"
    "    f.write(f'{os.path.basename(os.getcwd())} {sys.argv[1]} {time.time()}\\n')\n"
)


def _second_change(root: Path, tmp_path: Path) -> Path:
    """Another change, `009-other`, in its own worktree of `root`'s repo, with a build report."""
    tree = tmp_path / "other"
    _git(root, "worktree", "add", "-q", "-b", "009-other", str(tree), "main")
    folder = tree / ".sdlc" / "work" / "009-other"
    (folder / "build").mkdir(parents=True)
    text = INTENT.format(tier=2, stage="build").replace("008", "009")
    (folder / "intent.md").write_text(
        text.replace("reopen-drafts", "other"), encoding="utf-8", newline="\n"
    )
    (folder / "build" / "round-1.md").write_text(
        "Built.\n" + EVIDENCE, encoding="utf-8", newline="\n"
    )
    return tree


def test_two_gates_with_a_limit_of_one_run_one_after_the_other(tmp_path) -> None:
    """101 R8, R9: two changes' gates started at once in two worktrees, in a pool of one slot: the
    second waits for the first's slot, says so, and its wait isn't in its time."""
    root = _change(tmp_path)
    log, stamp = tmp_path / "stamps.log", tmp_path / "stamp.py"
    stamp.write_text(STAMP, encoding="utf-8")
    py = Path(sys.executable).as_posix()
    run = f'"{py}" "{stamp.as_posix()}" {{}} "{log.as_posix()}"'
    _gate_config(root, f"{run.format('start')} && sleep 1 && {run.format('end')}")
    _on_main(root, "[machine]\nslots = 1\n")
    _build_report(root, 1)
    other = _second_change(root, tmp_path)
    gates = [
        subprocess.Popen([sys.executable, str(FACTORY_PY), "gate", ident], cwd=tree,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8")
        for tree, ident in ((root, "008"), (other, "009"))
    ]  # fmt: skip
    done = [g.communicate(timeout=60) for g in gates]
    assert [g.returncode for g in gates] == [0, 0], done
    outs = [json.loads(out) for out, _ in done]
    times: dict[str, dict[str, float]] = {}
    for line in log.read_text(encoding="utf-8").splitlines():
        where, what, when = line.split()
        times.setdefault(where, {})[what] = float(when)
    (a, b) = times.values()
    overlap = a["start"] < b["end"] and b["start"] < a["end"]
    waiting = [err for _, err in done if "waiting for a gate slot" in err]
    assert not overlap, times
    assert len(waiting) == 1 and "(1 of 1 in use)" in waiting[0], done
    waited = max(outs, key=lambda o: o["waited"])
    # Its time is its own command's run and what starts it, never its wait (670 R15).
    own = times[(other if waited is outs[1] else root).name]
    assert waited["waited"] >= 0.5, outs
    assert waited["seconds"] < own["end"] - own["start"] + waited["waited"], (outs, times)
    assert min(o["waited"] for o in outs) == 0.0


HOLD = """\
import importlib.util, sys, time
from pathlib import Path
spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
factory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(factory)
one = factory.machine_pool.machine_of(1)
with factory.machine_pool.machine_slots(Path(sys.argv[2]), one, "008-reopen-drafts") as (slot, waited):
    print(f"held {slot}", flush=True)
    time.sleep(60)
"""  # noqa: E501


@pytest.mark.portable
def test_a_killed_gate_frees_its_slot(tmp_path) -> None:
    """101 R10: a slot is a lock on an open descriptor, so the OS frees it however its gate ends,
    and the next gate takes it at once."""
    import time

    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    born = time.monotonic()
    child = subprocess.Popen(
        [sys.executable, "-c", HOLD, str(FACTORY_PY), str(root)],
        stdout=subprocess.PIPE, encoding="utf-8",
    )  # fmt: skip
    try:
        assert child.stdout.readline().strip() == "held 0"
        lock = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        lock = lock / "sdlc-factory-gate-0.lock"
        fd = os.open(lock, os.O_RDWR)
        try:
            assert not factory._try_lock(fd), "held while its gate runs"
        finally:
            os.close(fd)
    finally:
        child.kill()
        child.wait()
    lived = time.monotonic() - born
    with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
        slot,
        waited,
    ):
        assert slot == 0
    # A killed holder's lock may go a moment late, never later than the holder lived (670 R15).
    assert waited <= lived, ("the slot outlived its gate", waited, lived)
    assert lock.is_file(), "the file stays; only the lock goes"


# A child that holds slot 0 through `sdlc.py`'s `_hand_slot()`, the hand gate's, until killed.
HOLD_HAND = """\
import importlib.util, sys, time
from pathlib import Path
spec = importlib.util.spec_from_file_location("sdlc_child", sys.argv[1])
sdlc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sdlc)
one = {"slots": 1, "gate_weight": 1}
with sdlc._hand_slot(Path(sys.argv[2]), one, "009-other", 60) as (slot, waited):
    print(f"held {slot}", flush=True)
    time.sleep(60)
"""


def test_a_factory_gate_waits_for_a_hand_gates_slot(tmp_path) -> None:
    """113 R2: a slot `sdlc.py gate` holds is one the factory's gate waits for, and takes once
    the hand gate ends."""
    import time

    root = _change(tmp_path)
    _gate_config(root, "true")
    _on_main(root, "[machine]\nslots = 1\n")
    _build_report(root, 1)
    child = subprocess.Popen(
        [sys.executable, "-c", HOLD_HAND, str(ROOT / "scripts" / "sdlc.py"), str(root)],
        stdout=subprocess.PIPE, encoding="utf-8",
    )  # fmt: skip
    try:
        assert child.stdout.readline().strip() == "held 0"
        gate = subprocess.Popen(
            [sys.executable, str(FACTORY_PY), "gate", "008"], cwd=root,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
        )  # fmt: skip
        line = gate.stderr.readline()
        assert f"{NAME}: waiting for a gate slot (1 of 1 in use)" in line, line
        time.sleep(0.6)
    finally:
        child.kill()
        child.wait()
    out, err = gate.communicate(timeout=60)
    assert gate.returncode == 0, (out, err)
    got = json.loads(out)
    assert got["waited"] >= 0.5 and got["slot"] == 0, got


# ---------------------------------------------------- agents' full runs take a slot too (155)


def test_check_runs_the_base_branchs_command_and_exits_with_its_code(tmp_path, capfd) -> None:
    """155 R1: the base branch's `[commands] check`, never the checkout's, its output straight
    through and its exit code the command's."""
    root = _change(tmp_path)
    _gate_config(root, "echo base-ran; exit 3")
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "echo mine"\n')
    code = factory.cmd_check(root, "008")
    out = capfd.readouterr().out
    assert code == 3 and "base-ran" in out and "mine" not in out, out


@pytest.mark.parametrize("case", ["no base", "no check", "no change"])
def test_check_refuses_and_runs_nothing(tmp_path, capfd, case) -> None:
    """155 R2: no base branch, no `[commands] check` on it, or no such change: a refusal, in
    `gate`'s words, and the command never runs."""
    root = _change(tmp_path)
    stamp = tmp_path / "ran"
    if case != "no check":
        _gate_config(root, f'touch "{stamp.as_posix()}"')
    if case == "no base":
        _git(root, "branch", "-q", "-m", "main", "trunk")
    ident = "099" if case == "no change" else "008"
    code = factory.cmd_check(root, ident)
    out = json.loads(capfd.readouterr().out)
    assert code == 1 and out["refusals"], out
    why = {"no base": "no base branch", "no check": "has no [commands] check", "no change": "099"}
    assert why[case] in out["refusals"][0], out
    assert not stamp.exists()


@pytest.mark.portable
def test_two_checks_with_one_slot_run_one_after_the_other(tmp_path) -> None:
    """155 R3: two `check` runs at once in two worktrees, in a pool of one slot: the second waits
    for the first's slot and says so."""
    root = _change(tmp_path)
    log, stamp = tmp_path / "stamps.log", tmp_path / "stamp.py"
    stamp.write_text(STAMP, encoding="utf-8")
    py = Path(sys.executable).as_posix()
    run = f'"{py}" "{stamp.as_posix()}" {{}} "{log.as_posix()}"'
    _gate_config(root, f"{run.format('start')} && sleep 1 && {run.format('end')}")
    _on_main(root, "[machine]\nslots = 1\n")
    other = _second_change(root, tmp_path)
    checks = [
        subprocess.Popen([sys.executable, str(FACTORY_PY), "check", ident], cwd=tree,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8")
        for tree, ident in ((root, "008"), (other, "009"))
    ]  # fmt: skip
    done = [c.communicate(timeout=60) for c in checks]
    assert [c.returncode for c in checks] == [0, 0], done
    times: dict[str, dict[str, float]] = {}
    for line in log.read_text(encoding="utf-8").splitlines():
        where, what, when = line.split()
        times.setdefault(where, {})[what] = float(when)
    (a, b) = times.values()
    assert not (a["start"] < b["end"] and b["start"] < a["end"]), times
    waiting = [err for _, err in done if "waiting for a gate slot (1 of 1 in use)" in err]
    assert len(waiting) == 1, done


@pytest.mark.portable
def test_a_check_waits_for_a_gates_slot(tmp_path) -> None:
    """155 R3: a slot a gate holds is one `check` waits for: gates and checks share the slots."""
    import time

    root = _change(tmp_path)
    _gate_config(root, "echo checked")
    _on_main(root, "[machine]\nslots = 1\n")
    child = subprocess.Popen(
        [sys.executable, "-c", HOLD, str(FACTORY_PY), str(root)],
        stdout=subprocess.PIPE, encoding="utf-8",
    )  # fmt: skip
    try:
        assert child.stdout.readline().strip() == "held 0"
        check = subprocess.Popen(
            [sys.executable, str(FACTORY_PY), "check", "008"], cwd=root,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
        )  # fmt: skip
        line = check.stderr.readline()
        assert f"{NAME}: waiting for a gate slot (1 of 1 in use)" in line, line
        time.sleep(0.5)
        assert check.poll() is None, "it ran while the gate held the slot"
    finally:
        child.kill()
        child.wait()
    out, err = check.communicate(timeout=60)
    assert check.returncode == 0 and "checked" in out, (out, err)


def test_a_killed_check_frees_its_slot(tmp_path) -> None:
    """155 R4: the slot is a lock on `check`'s own descriptor, never inherited by the command it
    runs, so killing `check` frees it even while the command lives on. Not portable: it starts
    `check` with `start_new_session` and cleans up with `killpg`, which Windows has neither of."""
    import time

    root = _change(tmp_path)
    started = tmp_path / "started"
    _gate_config(root, f'touch "{started.as_posix()}"; sleep 30')
    born = time.monotonic()
    check = subprocess.Popen(
        [sys.executable, str(FACTORY_PY), "check", "008"], cwd=root, start_new_session=True,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )  # fmt: skip
    try:
        deadline = time.monotonic() + 30
        while not started.exists():
            assert time.monotonic() < deadline, "the command never started"
            time.sleep(0.05)
        check.kill()
        check.wait()
        lived = time.monotonic() - born
        with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
            slot,
            waited,
        ):
            assert slot == 0
        # Never later than the killed `check` lived (670 R15).
        assert waited <= lived, ("the slot outlived its check", waited, lived)
    finally:
        import contextlib
        import signal

        with contextlib.suppress(ProcessLookupError, PermissionError):
            os.killpg(check.pid, signal.SIGKILL)


def test_a_check_past_the_timeout_is_killed(tmp_path, capfd, monkeypatch) -> None:
    """155 R4: past `GATE_TIMEOUT` the command is killed, said on stderr, and `check` fails. Not
    portable: what is killed is an `sh` that `exec`s `sleep`, whose kill CI's Windows job, where
    Git for Windows' `sh` starts `sleep` as a process of its own, can't show."""
    root = _change(tmp_path)
    _gate_config(root, "exec sleep 5")
    monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
    code = factory.cmd_check(root, "008")
    assert code != 0 and "timed out after 0.5s" in capfd.readouterr().err


@pytest.mark.parametrize("capture", [True, False], ids=["gate", "check"])
def test_a_timed_out_check_ends_its_whole_tree(tmp_path, capfd, monkeypatch, capture) -> None:
    """458: past `GATE_TIMEOUT` `_run_check()` ends the check's whole process group, the
    grandchild its `sh` started included, not the `sh` alone, and raises the timeout as
    `subprocess.run` did, with the output read so far when it captures. Not portable: Git for
    Windows' `sh` gives no `$!` to signal."""
    command, pid = orphans.grandchild(tmp_path)
    monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
    with pytest.raises(subprocess.TimeoutExpired) as raised:
        factory._run_check(tmp_path, command, capture, 1)
    orphans.assert_gone(pid)
    if capture:
        out = raised.value.stdout
        assert "started" in (out.decode() if isinstance(out, bytes) else out or ""), raised.value
    capfd.readouterr()


def test_a_timed_out_gate_records_its_tail_and_frees_its_slots(tmp_path, capsys, monkeypatch):
    """458: a gate past `GATE_TIMEOUT` still records `Exit: timeout` with its output's tail, its
    grandchild is gone, and every slot it held is free again."""
    root = _change(tmp_path)
    command, pid = orphans.grandchild(tmp_path)
    _gate_config(root, command)
    _build_report(root, 1)
    monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
    code, out = _gate(root, capsys)
    assert code == 1 and out["exit"] == "timeout", out
    orphans.assert_gone(pid)
    record = (root / ".sdlc" / "work" / NAME / "build" / "round-1.gate.md").read_text("utf-8")
    assert "started" in record and "timed out after 0.5s" in record, record
    with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
        slot,
        _,
    ):
        assert slot == 0


def test_a_ctrl_c_ends_the_whole_tree(tmp_path) -> None:
    """458: a Ctrl-C while a host's command runs never reaches it, in a session of its own, so
    `_communicate_whole()` ends its group before the interrupt goes on."""
    command, pid = orphans.grandchild(tmp_path)
    proc = subprocess.Popen(
        factory._sh(command), stdout=subprocess.PIPE, stdin=subprocess.DEVNULL,
        encoding="utf-8", **factory._own_group(),
    )  # fmt: skip
    deadline = time.monotonic() + 30
    while not (pid.exists() and pid.read_text(encoding="utf-8")):
        assert time.monotonic() < deadline, "the command never started"
        time.sleep(0.05)
    real, calls = proc.communicate, []

    def interrupted(timeout=None):
        calls.append(timeout)
        if len(calls) == 1:
            raise KeyboardInterrupt
        return real(timeout=timeout)

    proc.communicate = interrupted
    with pytest.raises(KeyboardInterrupt):
        factory._communicate_whole(proc, 30)
    orphans.assert_gone(pid)
    assert proc.wait(timeout=10) is not None


# ---------------------------------------------------- a check stands for the round's gate (559)


def _counted(tmp_path: Path, then: str = "true") -> tuple[str, Path]:
    """A check command that adds a line to a file outside the repo each time it runs, and `then`
    after it; and that file."""
    ran = tmp_path / "ran"
    return f'echo ran >> "{ran.as_posix()}"; {then}', ran


def _times(ran: Path) -> int:
    return len(ran.read_text(encoding="utf-8").splitlines()) if ran.exists() else 0


def _checked(root: Path, capfd, code: int = 0) -> None:
    assert factory.cmd_check(root, "008") == code, capfd.readouterr()
    capfd.readouterr()


def _snapped(root: Path, capfd, n: int = 1) -> dict:
    code, out = _run(capfd, factory.cmd_snapshot, root, "008", n)
    assert code == 0 and (root / out["snapshot"]).is_file(), out
    return out


def _ledger(root: Path) -> Path:
    return Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER


def _check_rows(root: Path) -> list[dict]:
    path = _ledger(root)
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [row for row in map(json.loads, lines) if "check" in row]


def _attempts(root: Path, name: str = "round-1.gate.md") -> list[dict]:
    path = root / ".sdlc" / "work" / NAME / "build" / name
    return (factory.read_gate_file(path) or {"attempts": []})["attempts"]


def test_a_check_records_what_it_ran_in_the_ledger(tmp_path, capfd) -> None:
    """559 R1: a green and a red `check` each append one ledger row, with what it ran, on which
    tree and for how long, that vouches for no record and is no person's or `closes:` row."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    red = tmp_path / "red"
    command = f'test ! -e "{red.as_posix()}"'
    _gate_config(root, command)
    (root / "new.txt").write_text("new\n", encoding="utf-8")
    _checked(root, capfd)
    tree = factory.worktree_tree(root)
    built = factory.build_hash(root)
    red.touch()
    (root / "new.txt").write_text("newer\n", encoding="utf-8")
    _checked(root, capfd, 1)
    rows = _check_rows(root)
    assert len(rows) == 2, rows
    green, failed = rows
    keys = {"change", "check", "exit", "command", "scope", "tree", "untracked", "seconds",
            "python", "at", "build"}  # fmt: skip
    assert (green["build"], failed["build"]) == (built, factory.build_hash(root)), "656: its code"
    for row, verdict, code in ((green, "PASS", "0"), (failed, "FAIL", "1")):
        assert set(row) == keys and row["scope"] == "full", row
        assert (row["change"], row["check"], row["exit"]) == (NAME, verdict, code), row
        assert (row["command"], row["untracked"]) == (command, 1), row
        assert row["seconds"] >= 0 and row["python"], row
        assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", row["at"]), row
    moved = _git(root, "diff-tree", "-r", "--name-only", green["tree"], tree).splitlines()
    assert all(p.startswith(f".sdlc/work/{NAME}/runs/") for p in moved), moved
    assert "new.txt" in _git(root, "ls-tree", "-r", "--name-only", green["tree"]).splitlines()
    record = folder / "build" / "round-1.gate.md"
    record.parent.mkdir()
    for row in rows:
        record.write_text(json.dumps(row) + "\n", encoding="utf-8")
        assert not factory.vouched(root, folder, record)
    assert factory.person_rows(root, folder) == [] and factory.recorded_closes(folder) == []


@pytest.mark.parametrize("case", ["exit", "timeout", "edits"])
def test_only_a_pass_by_the_gates_rule_counts(tmp_path, capfd, monkeypatch, case) -> None:
    """559 R2: a check that exits non-zero, runs past `GATE_TIMEOUT` or edits a tracked file is a
    `FAIL` row, and the round's gate is still owed after the report and its snapshot."""
    root = _change(tmp_path)
    command = {"exit": "exit 3", "timeout": "exec sleep 5", "edits": "echo more >> README.md"}
    _gate_config(root, command[case])
    if case == "timeout":
        monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
    _checked(root, capfd, {"exit": 3, "timeout": 1, "edits": 0}[case])
    [row] = _check_rows(root)
    said = {"exit": "3", "timeout": "timeout", "edits": "0"}[case]
    assert (row["check"], row["exit"]) == ("FAIL", said), row
    _build_report(root, 1)
    gate = _snapped(root, capfd)["gate"]
    assert gate["taken"] is False and "fail" in gate["why"], gate
    assert _verdicts(root, capfd)["next"] == "gate" and _attempts(root) == []


def test_a_check_whose_row_cant_be_written_says_so_and_counts_for_nothing(tmp_path, capfd) -> None:
    """559 R3: with a ledger nothing can append to, `check` keeps its code and its output, says so
    in one stderr line, and nothing counts."""
    root = _change(tmp_path)
    _gate_config(root, "echo base-ran")
    _ledger(root).mkdir()
    assert factory.cmd_check(root, "008") == 0
    said = capfd.readouterr()
    assert said.out == "base-ran\n", said
    lines = [x for x in said.err.splitlines() if "counts for nothing" in x]
    assert len(lines) == 1 and lines[0].startswith(f"{NAME}: "), said.err
    _ledger(root).rmdir()
    _build_report(root, 1)
    assert "gate" not in _snapped(root, capfd)
    assert _verdicts(root, capfd)["next"] == "gate"


@pytest.mark.portable
def test_a_green_check_is_taken_as_the_rounds_gate(tmp_path, capfd) -> None:
    """559 R3, R4, R5, R6: a green `check` writes no gate record; once the builder has reported,
    the round's snapshot takes it as a vouched `PASS` in the gate's shape, `From: check` in the
    place of `Seconds:` and `Waited:`, and the round goes to review, the command run once."""
    root = _change(tmp_path)
    command, ran = _counted(tmp_path)
    _gate_config(root, command)
    folder = root / ".sdlc" / "work" / NAME
    (root / "README.md").write_text("built\n", encoding="utf-8")
    (root / "new.txt").write_text("new\n", encoding="utf-8")
    before = {k: v for k, v in _files(folder).items() if not k.startswith("runs/")}
    _checked(root, capfd)
    after = {k: v for k, v in _files(folder).items() if not k.startswith("runs/")}
    assert after == before, "only the machine's own rows"
    _build_report(root, 1)
    assert _verdicts(root, capfd)["next"] == "gate", "nothing counts until the snapshot"
    out = _snapped(root, capfd)
    record = folder / "build" / "round-1.gate.md"
    taken = {"taken": True, "attempt": 1, "to": record.relative_to(root).as_posix()}
    assert out.get("gate") == taken, out
    assert _verdicts(root, capfd)["next"] == "review"
    assert _times(ran) == 1, "the check ran once, and no gate ran it again"
    assert factory.vouched(root, folder, record)

    [row] = _check_rows(root)
    [attempt] = _attempts(root)
    assert (attempt["verdict"], attempt["exit"], attempt["command"]) == ("PASS", "0", command)
    assert attempt["build"] == factory.build_hash(root)
    assert (attempt["scope"], attempt["worktree"]) == ("full", row["tree"])
    assert (attempt["untracked"], attempt["source"]) == (1, "check")
    text = record.read_text(encoding="utf-8")
    assert text.startswith("GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\n"), text
    assert f"\nFrom: check, {row['seconds']}s, ended {row['at']}\n" in text, text
    assert "Seconds:" not in text and "Waited:" not in text, text
    assert len(attempt["tail"]) == 1 and "the session that ran the check" in attempt["tail"][0]


def test_a_check_is_never_added_to_a_record_the_script_didnt_write(tmp_path, capfd) -> None:
    """559 R6: over a hand-written gate record nothing is taken, and the file is left as it is."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    _checked(root, capfd)
    _build_report(root, 1)
    record = root / ".sdlc" / "work" / NAME / "build" / "round-1.gate.md"
    mine = "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nExit: 1\n"
    record.write_text(mine, encoding="utf-8")
    gate = _snapped(root, capfd)["gate"]
    assert gate["taken"] is False and "round-1.gate.md" in gate["why"], gate
    assert record.read_text(encoding="utf-8") == mine


def _edit(root: Path, path: str) -> None:
    file = root / path
    before = file.read_text(encoding="utf-8") if file.is_file() else ""
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(before + "edited\n", encoding="utf-8")


OWN = f".sdlc/work/{NAME}"


@pytest.mark.parametrize("path", ["README.md", "-README.md", "new.txt"])
def test_an_edit_after_the_check_voids_it(tmp_path, capfd, path) -> None:
    """559 R7, R13: a tracked file edited or deleted, or a new untracked file after the check, and
    the gate runs: the snapshot names what differs."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    _checked(root, capfd)
    if path.startswith("-"):
        path = path[1:]
        (root / path).unlink()
    else:
        _edit(root, path)
    _build_report(root, 1)
    gate = _snapped(root, capfd)["gate"]
    assert set(gate) == {"taken", "why"} and gate["taken"] is False, gate
    assert path in gate["why"], gate
    assert _verdicts(root, capfd)["next"] == "gate" and _attempts(root) == []


def test_what_the_script_writes_since_leaves_it_good(tmp_path, capfd) -> None:
    """559 R7, 656: the change's `build/` and `runs/` and its `decisions.md`, which the script and
    the person write between the check and the snapshot, and the builder's own `plan.md`,
    `notes.md` and `checks.md`, none of them code the gate reads, leave the check good."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    _checked(root, capfd)
    for path in ("build/extra.md", "runs/costs.jsonl", "decisions.md", "plan.md", "notes.md",
                 "checks.md"):  # fmt: skip
        _edit(root, f"{OWN}/{path}")
    _build_report(root, 1)
    assert _snapped(root, capfd)["gate"]["taken"] is True


def test_a_file_staged_since_the_check_voids_it(tmp_path, capfd) -> None:
    """559 R8: a check reading git's index never saw a file untracked as it ran, so staging it
    since voids the check, though the tree is the same."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    (root / "new.txt").write_text("new\n", encoding="utf-8")
    _checked(root, capfd)
    _git(root, "add", "new.txt")
    _build_report(root, 1)
    gate = _snapped(root, capfd)["gate"]
    assert gate["taken"] is False and "untracked" in gate["why"], gate
    assert _verdicts(root, capfd)["next"] == "gate"


@pytest.mark.parametrize("since", ["red check", "red gate", "green gate"])
def test_only_the_newest_run_counts(tmp_path, capfd, since) -> None:
    """559 R9: a green check is never taken after a later red one on the same tree, nor after the
    round's gate has run since, whichever way it went."""
    root = _change(tmp_path)
    red = tmp_path / "red"
    _gate_config(root, f'test ! -e "{red.as_posix()}"')
    _checked(root, capfd)
    _build_report(root, 1)
    if since.startswith("red"):
        red.touch()
    if since == "red check":
        # 656: a check on code already passed runs nothing, so the red one runs on an edit,
        # undone before the snapshot.
        readme = (root / "README.md").read_text(encoding="utf-8")
        _edit(root, "README.md")
        _checked(root, capfd, 1)
        (root / "README.md").write_text(readme, encoding="utf-8")
    else:
        assert _gate(root, capfd)[0] == (1 if since == "red gate" else 0)
    ran = [a["verdict"] for a in _attempts(root)]
    assert _snapped(root, capfd)["gate"]["taken"] is False
    assert [a["verdict"] for a in _attempts(root)] == ran, "no attempt was added"
    if since == "red check":
        assert _verdicts(root, capfd)["next"] == "gate"


def test_a_check_is_taken_once(tmp_path, capfd) -> None:
    """559 R9, 644: a check already taken is spent, never taken twice; a report added to since
    leaves its pass current, and a code edit since is gated."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    _checked(root, capfd)
    _build_report(root, 1)
    assert _snapped(root, capfd)["gate"]["taken"] is True
    _fixed(root)
    assert _snapped(root, capfd)["gate"]["taken"] is False
    assert len(_attempts(root)) == 1 and _verdicts(root, capfd)["next"] == "review"
    (root / "README.md").write_text("edited after\n", encoding="utf-8")
    assert _verdicts(root, capfd)["next"] == "gate"


def _ran_nothing(root: Path, capfd) -> str:
    """`check` on code already passed: exit 0, nothing run, and why on stderr."""
    assert factory.cmd_check(root, "008") == 0
    said = capfd.readouterr()
    assert said.out == "", said
    assert said.err.startswith(f"{NAME}: this code already passed") and "nothing ran" in said.err
    return said.err


def test_a_check_on_code_whose_round_gate_passed_runs_nothing(tmp_path, capfd) -> None:
    """656: the round's gate passed on this code, and a rewritten report leaves it current, so a
    `check` runs nothing, says so on stderr and writes no ledger row."""
    root = _change(tmp_path)
    command, ran = _counted(tmp_path)
    _gate_config(root, command)
    (root / "README.md").write_text("built\n", encoding="utf-8")
    _build_report(root, 1)
    assert _gate(root, capfd)[0] == 0 and _times(ran) == 1
    _fixed(root)
    assert "round 1's gate" in _ran_nothing(root, capfd)
    assert _times(ran) == 1 and _check_rows(root) == []
    (root / "README.md").write_text("edited after\n", encoding="utf-8")
    _checked(root, capfd)
    assert _times(ran) == 2, "an edit to the code runs it"


def test_a_check_on_code_a_green_check_passed_runs_nothing(tmp_path, capfd) -> None:
    """656: a green check not yet taken, on the same code by the same command: a second `check`,
    after a note edited, runs nothing, and the first is still taken at the snapshot, once."""
    root = _change(tmp_path)
    command, ran = _counted(tmp_path)
    _gate_config(root, command)
    (root / "README.md").write_text("built\n", encoding="utf-8")
    _checked(root, capfd)
    _edit(root, f"{OWN}/notes.md")
    assert "an earlier check" in _ran_nothing(root, capfd)
    assert _times(ran) == 1 and len(_check_rows(root)) == 1
    _build_report(root, 1)
    assert _snapped(root, capfd)["gate"]["taken"] is True
    assert [a["source"] for a in _attempts(root)] == ["check"]
    assert _verdicts(root, capfd)["next"] == "review"


@pytest.mark.parametrize("since", ["red", "edit", "command", "staged"])
def test_a_check_runs_again_on_what_never_passed(tmp_path, capfd, since) -> None:
    """656: a red check never counts as passed, so a second one with no edit runs the command; an
    edit to the code, another command or a file staged since runs it too."""
    root = _change(tmp_path)
    red = tmp_path / "red"
    if since == "red":
        red.touch()
    command, ran = _counted(tmp_path, f'test ! -e "{red.as_posix()}"')
    _gate_config(root, command)
    (root / "new.txt").write_text("new\n", encoding="utf-8")
    _checked(root, capfd, 1 if since == "red" else 0)
    if since == "edit":
        _edit(root, "README.md")
    elif since == "command":
        command += " && true"
        _gate_config(root, command)
    elif since == "staged":
        _git(root, "add", "new.txt")
    _checked(root, capfd, 1 if since == "red" else 0)
    assert _times(ran) == 2 and len(_check_rows(root)) == 2


def test_a_check_row_without_its_code_is_read_as_before(tmp_path, capfd) -> None:
    """656: a row written before checks recorded their code (a change in flight) never stands in
    for a run, and a note edited since it still voids it."""
    root = _change(tmp_path)
    command, ran = _counted(tmp_path)
    _gate_config(root, command)
    _checked(root, capfd)
    ledger = _ledger(root)
    rows = [json.loads(x) for x in ledger.read_text(encoding="utf-8").splitlines()]
    for row in rows:
        row.pop("build", None)
    ledger.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    _checked(root, capfd)
    assert _times(ran) == 2
    ledger.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    _edit(root, f"{OWN}/notes.md")
    _build_report(root, 1)
    gate = _snapped(root, capfd)["gate"]
    assert gate["taken"] is False and "notes.md" in gate["why"], gate


def test_a_check_after_a_red_gate_is_the_next_attempt(tmp_path, capfd) -> None:
    """559 R4, R9: a check run after the round's red gate, on the fix, is the round's second
    attempt, the first left as it was."""
    root = _change(tmp_path)
    red = tmp_path / "red"
    red.touch()
    _gate_config(root, f'test ! -e "{red.as_posix()}"')
    _build_report(root, 1)
    assert _gate(root, capfd)[0] == 1
    red.unlink()
    _checked(root, capfd)
    _fixed(root)
    assert _snapped(root, capfd)["gate"]["attempt"] == 2
    assert [(a["verdict"], a["source"]) for a in _attempts(root)] == [
        ("FAIL", None), ("PASS", "check")]  # fmt: skip
    assert _verdicts(root, capfd)["next"] == "review"


def test_a_check_of_another_command_is_not_taken(tmp_path, capfd) -> None:
    """559 R10: the base branch's `[commands] check` changed since, so what ran isn't the gate."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    _checked(root, capfd)
    _gate_config(root, "true && true")
    _build_report(root, 1)
    gate = _snapped(root, capfd)["gate"]
    assert gate["taken"] is False and "[commands] check" in gate["why"], gate
    assert _verdicts(root, capfd)["next"] == "gate"


def test_a_whole_check_satisfies_a_round_check_round(tmp_path, capfd) -> None:
    """559 R11: with `round_check` set, a green whole `check` is taken as a full attempt, naming
    `check`'s command, and `round_check` never runs."""
    root = _change(tmp_path)
    fast = tmp_path / "fast-ran"
    _round_config(root, "true", f'touch "{fast.as_posix()}"')
    _checked(root, capfd)
    _build_report(root, 1)
    assert _snapped(root, capfd)["gate"]["taken"] is True
    lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
    assert "Command: true" in lines and not [x for x in lines if x.startswith("Scope:")], lines
    assert _verdicts(root, capfd)["next"] == "review" and not fast.exists()


def test_a_report_that_claims_a_check_counts_for_nothing(tmp_path, capfd) -> None:
    """559 R12: a report saying the check passed, and citing it, with no check the script ran."""
    root = _change(tmp_path)
    _gate_config(root, "true")
    line = f"uv run --quiet --script {factory.FACTORY_SCRIPT.as_posix()} check 008"
    folder = root / ".sdlc" / "work" / NAME / "build"
    folder.mkdir()
    text = f"The whole check passed.\nFrom: check, 9.0s, ended now\n\n## Evidence\n\n$ {line}\n"
    (folder / "round-1.md").write_text(text, encoding="utf-8")
    _recorded(folder / "round-1.md")
    assert "gate" not in _snapped(root, capfd), "R13: no check row, no key"
    assert _verdicts(root, capfd)["next"] == "gate"


def test_a_landing_gate_and_a_reviewed_round_take_no_check(tmp_path, capfd) -> None:
    """559 R14: after a green check on the same tree, `gate --land` still runs its command, and a
    snapshot of a round that has a review, or of an older round, takes nothing."""
    root = _change(tmp_path)
    command, ran = _counted(tmp_path)
    _gate_config(root, command)
    _build_report(root, 1)
    _checked(root, capfd)
    (root / OWN / "reviews" / "land-1").mkdir(parents=True)
    assert _run(capfd, factory.cmd_gate, root, "008", True)[0] == 0
    assert _times(ran) == 2 and _attempts(root, "land-1.gate.md")[0]["source"] is None
    _checked(root, capfd)
    _build_report(root, 2)
    assert "newest" in _snapped(root, capfd, 1)["gate"].get("why", "")
    _round(root, 2)
    _checked(root, capfd)
    assert "review" in _snapped(root, capfd, 2)["gate"].get("why", "")
    assert _attempts(root) == [] and _attempts(root, "round-2.gate.md") == []


# ------------------------------------------- a builder's check run off this machine first (571)


def test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate(
    tmp_path, capfd, monkeypatch
) -> None:
    """571: where the base branch names `round_check` and `round_remote`, `check` runs the remote
    first, holding one agent slot (`step: remote-gate`), told the round's `ROUND_ENV` and an
    agent's share; on its pass nothing runs here, its row names the remote and `scope: round`, and
    the snapshot takes it as a `Scope: round` attempt with the remote's command and `Changed:`."""
    root = _change(tmp_path)
    seen, full, fast = tmp_path / "remote", tmp_path / "full-ran", tmp_path / "fast-ran"
    told = tmp_path / "told"
    remote = (f"{_seen_holds(root, seen)}; printf %s \"$SDLC_CHANGED\" > "
              f"{shlex.quote(str(told))}; echo remote-ran")  # fmt: skip
    _remote_config(root, _marker(fast), remote, check=_marker(full))
    (root / "new.txt").write_text("new\n", encoding="utf-8")
    _cores(monkeypatch, 18)
    assert factory.cmd_check(root, "008") == 0
    assert "remote-ran" in capfd.readouterr().out
    holds, cpus = _read_holds(seen)
    assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("agent", "remote-gate", 1)]
    assert cpus == "3", "an agent's share, never a gate's"
    assert "new.txt" in told.read_text(encoding="utf-8").split("\n")
    assert not full.exists() and not fast.exists(), "nothing ran here after a remote that passed"
    [row] = _check_rows(root)
    assert (row["check"], row["scope"], row["command"]) == ("PASS", "round", remote), row
    assert row["changed"] == factory.changed_digest(told.read_text(encoding="utf-8")), row
    assert row["build"] == factory.build_hash(root), "656: the code it ran on"
    _build_report(root, 1)
    assert _snapped(root, capfd)["gate"]["taken"] is True
    [attempt] = _attempts(root)
    assert (attempt["scope"], attempt["command"], attempt["source"]) == ("round", remote, "check")
    assert attempt["changed"] == row["changed"] and attempt["worktree"] == row["tree"], attempt
    assert _verdicts(root, capfd)["next"] == "review"
    assert not full.exists() and not fast.exists(), "and no gate ran after it"


def test_a_check_whose_remote_says_75_runs_the_check_here(tmp_path, capfd) -> None:
    """571: on the remote's 75, the tree as it found it, `check` runs the base branch's `check`
    here, as it does with no remote, and says so on stderr; its row is today's full one."""
    root = _change(tmp_path)
    command, ran = _counted(tmp_path, "echo full-said")
    _remote_config(root, "echo fast-said", "echo remote-said; exit 75", check=command)
    assert factory.cmd_check(root, "008") == 0
    said = capfd.readouterr()
    assert said.out.index("remote-said") < said.out.index("full-said"), said.out
    assert "fast-said" not in said.out and "75" in said.err, said
    assert _times(ran) == 1
    [row] = _check_rows(root)
    assert (row["check"], row["scope"], row["command"]) == ("PASS", "full", command), row
    assert "changed" not in row, row
    _build_report(root, 1)
    assert _snapped(root, capfd)["gate"]["taken"] is True
    [attempt] = _attempts(root)
    assert (attempt["scope"], attempt["command"], attempt["changed"]) == ("full", command, None)


@pytest.mark.parametrize(("held", "weight"), [("1", 3), (None, 4)])
def test_a_checks_fallback_holds_the_gates_cores(tmp_path, capfd, monkeypatch, held, weight):
    """577: a builder's `check` whose remote says a clean 75 runs here under a gate's hold of its
    own, less any agent slot the session holds (none for a `remote` command, which `command-run`
    runs unheld, 664), and the hold declares its cores, the gate's share, so `_reserved_cores()`
    books what the local run uses while it runs."""
    root = _change(tmp_path)
    seen = tmp_path / "fallback"
    _remote_config(root, "true", "exit 75", check=_seen_holds(root, seen))
    _cores(monkeypatch, 18)
    if held is None:
        monkeypatch.delenv(factory.MACHINE_HELD, raising=False)
    else:
        monkeypatch.setenv(factory.MACHINE_HELD, held)
    assert factory.cmd_check(root, "008") == 0, capfd.readouterr()
    holds, cpus = _read_holds(seen)
    assert [(h["kind"], h["step"], h["weight"], h["cores"]) for h in holds] == [
        ("gate", "check", weight, 12)
    ], holds
    assert cpus == "12", "a gate's share"


@pytest.mark.parametrize("case", ["red", "edits"])
def test_a_check_whose_remote_decides_returns_its_exit(tmp_path, capfd, case) -> None:
    """571: a remote's exit but 75, or a 75 that changed the tree, decides: its code returned,
    a `FAIL` row, nothing run here, and the round's gate still owed."""
    root = _change(tmp_path)
    command, ran = _counted(tmp_path)
    remote = {"red": "echo remote-said; exit 3", "edits": "echo more >> README.md; exit 75"}[case]
    _remote_config(root, "true", remote, check=command)
    assert factory.cmd_check(root, "008") == {"red": 3, "edits": 75}[case]
    capfd.readouterr()
    assert _times(ran) == 0, "the check ran here after a remote that decided"
    [row] = _check_rows(root)
    assert (row["check"], row["scope"], row["command"]) == ("FAIL", "round", remote), row
    _build_report(root, 1)
    assert _snapped(root, capfd)["gate"]["taken"] is False
    assert _verdicts(root, capfd)["next"] == "gate"


@pytest.mark.parametrize("since", ["tree", "remote", "check"])
def test_a_remote_check_is_not_taken_on_a_changed_tree_or_command(tmp_path, capfd, since) -> None:
    """571: a remote pass stands only on the tree it ran on and only while the base branch's
    `round_remote` is the command it ran; a new `check` alone leaves it good."""
    root = _change(tmp_path)
    _remote_config(root, "true", "echo remote-ran")
    _checked(root, capfd)
    if since == "tree":
        _edit(root, "README.md")
    else:
        remote = "echo remote-ran" + (" again" if since == "remote" else "")
        check = "echo another" if since == "check" else "echo full-ran"
        extra = f'round_check = "true"\nround_remote = {json.dumps(remote)}\n'
        _gate_config(root, check, extra=extra)
    _build_report(root, 1)
    gate = _snapped(root, capfd)["gate"]
    if since == "check":
        assert gate["taken"] is True, gate
        return
    assert gate["taken"] is False, gate
    assert {"tree": "README.md", "remote": "round_remote"}[since] in gate["why"], gate
    assert _verdicts(root, capfd)["next"] == "gate"


def test_the_builders_prompts_name_the_check_command(tmp_path, capsys) -> None:
    """155 R6: every prompt the builder is sent names the full `check` command, this factory's
    own script by its absolute path; no reviewer's, arbiter's or approver's does."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    line = f"uv run --quiet --script {factory.FACTORY_SCRIPT.as_posix()} check 008"
    assert factory.FACTORY_SCRIPT.is_absolute()

    def prompt(state: dict, task: str, role: str, decided: str | None = None) -> str:
        planned = factory._task(root, folder, state, task, role, decided)
        assert not isinstance(planned, str), planned
        return planned[0]

    state, _ = factory.run_state.loop_state(root, "008", None)
    assert state["next"] == "build"
    assert line in prompt(state, "build", "builder")
    assert line in prompt({**state, "next": "fix", "round": 1}, "fix", "builder")
    _build_report(root, 1, "- DECISION: [default] Page at 50.\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    path = folder / "decisions.md"
    path.write_text(path.read_text().replace("- [ ] D1", "- [x] D1").replace(
        "50.", "50. → decided: 50"))  # fmt: skip
    _round(root, 1, code="CHANGES")
    _verified(root, 1, kept=["code: code fix 1"])
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert state["next"] == "rework", state
    assert line in prompt(state, "rework", "builder")
    assert line in prompt(state, "decided", "builder", "D1")
    assert line in prompt(state, "mend", "builder")
    for task, role, step in (("review", "code", "review"), ("arbitrate", "arbiter", "arbitrate"),
                             ("approve", "approver", "approve")):  # fmt: skip
        told = prompt({**state, "next": step, "missing": ["code"]}, task, role)
        assert "check 008" not in told, (task, told)


def test_a_landing_verifiers_answer_names_its_landing_round(tmp_path) -> None:
    """111: a problem in a landing round's `verified.md` names the round `land-<n>`, as its file
    does, and a build round's names it `round <n>`."""
    reviews = {"code": {"verdict": "CHANGES", "changes": ["src/a.py:2: name it"]}}
    for kind, label in (("land", "land-1"), ("round", "round 1")):
        where = tmp_path / kind / "reviews" / f"{kind}-1"
        where.mkdir(parents=True)
        (where / "verified.md").write_text(
            "- KEPT: code: C9: made up\n- KEPT: code: src/b.py:1: reworded\n", encoding="utf-8"
        )
        _, problems = factory.read_verified(where / "verified.md", 1, reviews)
        assert f"C9, which no change of {label} is" in problems[1], problems
        assert f"reworded, which no review of {label} asks for" in problems[2], problems


# ---------------------------------------------------------- the machine's share (237)


def _cores(monkeypatch, count: int | None) -> None:
    """Stand in `count` usable cores, whichever way the running Python would count them."""
    monkeypatch.setattr(os, "process_cpu_count", lambda: count, raising=False)
    monkeypatch.delattr(os, "sched_getaffinity", raising=False)
    monkeypatch.setattr(os, "cpu_count", lambda: count)


@pytest.mark.portable
@pytest.mark.parametrize(
    ("cores", "weight", "slots", "share"),
    [(18, 9, 18, 9), (18, 1, 1, 18), (18, 4, 6, 12), (3, 1, 4, 1), (None, 1, 1, 1),
     (None, 3, 4, 1)],
)  # fmt: skip
def test_the_share_divides_the_cores(monkeypatch, cores, weight, slots, share) -> None:
    """237 R1, 355 R11: the usable cores times the step's weight over the pool, rounded down,
    never below 1; an unknown count is 1."""
    _cores(monkeypatch, cores)
    assert factory.machine_pool.machine_share(weight, slots) == share


@pytest.mark.portable
def test_the_share_falls_back_to_the_affinity_then_the_count(monkeypatch) -> None:
    """237 R1: without `process_cpu_count()`, the affinity's size; without that, `cpu_count()`."""
    monkeypatch.delattr(os, "process_cpu_count", raising=False)
    monkeypatch.setattr(os, "sched_getaffinity", lambda pid: {0, 1, 2, 3}, raising=False)
    monkeypatch.setattr(os, "cpu_count", lambda: 64)
    assert factory.machine_pool.usable_cores() == 4
    monkeypatch.delattr(os, "sched_getaffinity")
    assert factory.machine_pool.usable_cores() == 64


@pytest.mark.parametrize("how", ["gate", "check", "gate --land --build"])
def test_the_gate_gives_its_check_the_share(tmp_path, capfd, monkeypatch, how) -> None:
    """237 R2, 355 R11: the check (or a landing's build) runs with `SDLC_CPUS` set to a gate's
    share of the base branch's pool, over any `SDLC_CPUS` already in the environment: a pool of
    6 on 18 cores, a gate weighing 4 of it, is told 12."""
    root = _change(tmp_path)
    seen = tmp_path / "cpus"
    write = f'printf %s "$SDLC_CPUS" > "{seen.as_posix()}"'
    if how == "gate --land --build":
        _gate_config(root, "true", extra=f"build = {json.dumps(write)}\n")
    else:
        _gate_config(root, write)
    _on_main(root, "[machine]\nslots = 6\n")
    _cores(monkeypatch, 18)
    monkeypatch.setenv("SDLC_CPUS", "77")
    folder = root / ".sdlc" / "work" / NAME
    if how == "gate":
        _build_report(root, 1)
        code = factory.cmd_gate(root, "008")
    elif how == "check":
        code = factory.cmd_check(root, "008")
    else:
        (folder / "reviews" / "land-1").mkdir(parents=True)
        code = factory.cmd_gate(root, "008", True, build=True)
    assert code == 0, capfd.readouterr()
    assert seen.read_text(encoding="utf-8") == "12"


def test_check_sees_no_marker(tmp_path, monkeypatch) -> None:
    """293 R10: the check runs with no loop's marker, even one set in this process's environment,
    and with the share it is given in `SDLC_CPUS`."""
    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "held")
    monkeypatch.delenv("SDLC_CPUS", raising=False)
    _cores(monkeypatch, 18)
    name = factory.AUTOPILOT_RUN_ENV
    done = factory._run_check(tmp_path, f'printf "%s %s" "${{{name}-unset}}" "$SDLC_CPUS"', True, 9)
    assert (done.returncode, done.stdout) == (0, "unset 9"), done


@pytest.mark.portable
@pytest.mark.parametrize(("system", "text", "pressure"), PRESSURE_SAMPLES)
def test_pressure_is_read_from_each_platforms_text(system, text, pressure) -> None:
    """237 R6: macOS's level of 2 or more, Linux's PSI `some avg10` of 10 or more, else
    `MemAvailable` under a tenth of `MemTotal`, Windows' load of 90 or more; anything that won't
    parse, and any other platform, is no reading."""
    assert factory.machine_pool.pressure_of(system, text) is pressure


@pytest.mark.real_memory
@pytest.mark.portable
def test_a_failed_reading_is_none(monkeypatch) -> None:
    """237 R6: a reading that raises, or a platform with none, is None, never an error."""

    def broken(*a, **k):
        raise OSError("no sysctl here")

    monkeypatch.setattr(factory.subprocess, "run", broken)
    monkeypatch.setattr(factory.sys, "platform", "darwin")
    assert factory.machine_pool.memory_pressure() is None
    monkeypatch.setattr(factory.sys, "platform", "sunos5")
    assert factory.machine_pool.memory_pressure() is None


@pytest.mark.real_memory
@pytest.mark.skipif(
    sys.platform != "darwin",
    reason="only macOS's reading is sure on any machine: a container may have no pressure file",
)
def test_this_machine_reads_without_an_error() -> None:
    """237 R6: on macOS, where every machine that runs the gate has `MACOS_PRESSURE`, the reading
    is True or False, never None, so a broken command or parsing fails here (502 R2). That a
    failed reading is None is `test_a_failed_reading_is_none`'s."""
    assert factory.machine_pool.memory_pressure() in (True, False)


@pytest.mark.portable
def test_a_test_never_reads_this_machines_memory() -> None:
    """237: `conftest.py` stands in for every loaded script's reading unless a test is marked
    `real_memory`, so the suite's own gates never wait on the machine it runs on."""
    assert factory.machine_pool.memory_pressure() is None
    assert factory.machine_pool.memory_pressure.__name__ == "<lambda>"


@pytest.mark.real_memory
@pytest.mark.portable
def test_the_variable_turns_the_reading_off(monkeypatch) -> None:
    """239: with `SDLC_NO_MEMORY_READING=1`, the suite's own switch, the reading is None even where
    the machine says pressure; with it unset, or set to anything else, the machine is read."""
    monkeypatch.setattr(factory.machine_pool, "pressure_of", lambda system, text: True)
    monkeypatch.setattr(factory.sys, "platform", "darwin")
    monkeypatch.setattr(
        factory.subprocess, "run", lambda *a, **k: subprocess.CompletedProcess(a, 0, "4\n", "")
    )
    monkeypatch.delenv(factory.NO_MEMORY_READING, raising=False)
    assert factory.machine_pool.memory_pressure() is True
    monkeypatch.setenv(factory.NO_MEMORY_READING, "0")
    assert factory.machine_pool.memory_pressure() is True
    monkeypatch.setenv(factory.NO_MEMORY_READING, "1")
    assert factory.machine_pool.memory_pressure() is None


# ---------------------------------------------------------------- 464: memory wanted and has

GiB = 2**30
# The intent's macOS reading: 16 KiB pages, wired 340000 and anonymous 741000 (16.5 GB in use),
# 1265000 stored in the compressor (19.3 GB) in 688000 of its own (10.5 GB), 204.80M swapped.
VM_STAT = """\
Mach Virtual Memory Statistics: (page size of 16384 bytes)
Pages free:                                5000.
Pages active:                            300000.
Pages inactive:                          290000.
Pages speculative:                         2000.
Pages throttled:                              0.
Pages wired down:                        340000.
Pages purgeable:                           1000.
"Translation faults":                 123456789.
Pages copy-on-write:                    1234567.
File-backed pages:                       200000.
Anonymous pages:                         741000.
Pages stored in compressor:             1265000.
Pages occupied by compressor:            688000.
Decompressions:                          999999.
Swapins:                                      0.
"""
SYSCTL = "34359738368\ntotal = 2048.00M  used = 204.80M  free = 1843.20M  (encrypted)\n2\n"
MEMINFO = """\
MemTotal:       16384000 kB
MemFree:          500000 kB
MemAvailable:    4096000 kB
Buffers:          100000 kB
SwapTotal:       2097152 kB
SwapFree:        1048576 kB
"""
SWAPPED = round(204.80 * 2**20)
MACOS = {
    "wanted": (340000 + 741000 + 1265000) * 16384 + SWAPPED, "has": 32 * GiB,
    "parts": {"in_use": (340000 + 741000) * 16384, "compressed": 1265000 * 16384,
              "compressor": 688000 * 16384, "swapped": SWAPPED},
    "critical": False,
}  # fmt: skip
FIGURE_SAMPLES = [
    ("darwin", (VM_STAT, SYSCTL), MACOS),
    # A swapusage in G, and the kernel's critical level.
    ("darwin", (VM_STAT, "34359738368\ntotal = 4.00G  used = 1.50G  free = 2.50G\n4\n"),
     {**MACOS, "wanted": MACOS["wanted"] - SWAPPED + 3 * GiB // 2, "critical": True,
      "parts": {**MACOS["parts"], "swapped": 3 * GiB // 2}}),
    ("linux", (MEMINFO,), {
        "wanted": (16384000 - 4096000 + 2097152 - 1048576) * 1024, "has": 16384000 * 1024,
        "parts": {"in_use": (16384000 - 4096000) * 1024, "swapped": (2097152 - 1048576) * 1024},
        "critical": None,
    }),
    ("win32", ("25769803776 8589934592 17179869184",),
     {"wanted": 16 * GiB, "has": 16 * GiB, "parts": {}, "critical": None}),
    # Text that won't parse, a has of 0, and any other system: no figures.
    ("linux", (MEMINFO.replace("MemAvailable", "Cached"),), None),
    ("linux", ("nonsense",), None),
    ("darwin", ("garbage", SYSCTL), None),
    ("darwin", (VM_STAT, "garbage"), None),
    ("darwin", (VM_STAT, SYSCTL.replace("34359738368", "0")), None),
    ("darwin", (VM_STAT.replace("Anonymous pages", "Other pages"), SYSCTL), None),
    ("win32", ("a b c",), None),
    ("win32", ("1 0",), None),
    ("win32", ("25769803776 8589934592 0",), None),
    ("sunos5", (MEMINFO,), None),
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(("system", "texts", "figures"), FIGURE_SAMPLES)
def test_memory_figures_parse_each_platforms_text(system, texts, figures) -> None:
    """464 R1: `figures_of()` gives memory wanted and has, in whole bytes, and the parts of
    wanted, from each platform's raw text; None for text that won't parse, a has of 0, or any
    other system. The intent's macOS reading is 36.0 GB wanted of 32."""
    got = factory.machine_pool.figures_of(system, *texts)
    assert got == figures, got
    if figures is MACOS:
        shown = [f"{got[k] / GiB:.1f}" for k in ("wanted", "has")]
        parts = [f"{got['parts'][k] / GiB:.1f}" for k in got["parts"]]
        assert (shown, parts) == (["36.0", "32.0"], ["16.5", "19.3", "10.5", "0.2"])


@pytest.mark.real_memory
@pytest.mark.portable
def test_memory_figures_never_fail_a_reading(monkeypatch) -> None:
    """464 R2: a reading that raises, times out or exits non-zero gives no figures and raises
    nothing, as does a platform with none, and the suite's switch, even where the machine would
    answer."""

    def raises(*a, **k):
        raise OSError("no vm_stat here")

    def times_out(*a, **k):
        raise subprocess.TimeoutExpired(a[0], 5)

    def answers(code: int):
        def run(cmd, *a, **k):
            assert k.get("encoding") == "utf-8" and k.get("timeout") == factory.FIGURES_TIMEOUT
            assert k.get("stdin") is subprocess.DEVNULL and not k.get("shell")
            out = VM_STAT if cmd[0] == "vm_stat" else SYSCTL
            return subprocess.CompletedProcess(cmd, code, out, "")

        return run

    monkeypatch.delenv(factory.NO_MEMORY_READING, raising=False)
    monkeypatch.setattr(factory.sys, "platform", "darwin")
    monkeypatch.setattr(factory.subprocess, "run", answers(0))
    assert factory.machine_pool.memory_figures() == MACOS, "the stand-in answers"
    for run in (raises, times_out, answers(1)):
        monkeypatch.setattr(factory.subprocess, "run", run)
        assert factory.machine_pool.memory_figures() is None, run
    monkeypatch.setattr(factory.subprocess, "run", answers(0))
    monkeypatch.setenv(factory.NO_MEMORY_READING, "1")
    assert factory.machine_pool.memory_figures() is None, "the switch is set"
    monkeypatch.delenv(factory.NO_MEMORY_READING)
    monkeypatch.setattr(factory.sys, "platform", "sunos5")
    assert factory.machine_pool.memory_figures() is None, "no reading on this platform"


@pytest.mark.real_memory
@pytest.mark.portable
def test_this_machine_gives_memory_figures() -> None:
    """464 R2: on macOS, Linux or Windows, this machine's figures have a has above 0 and a wanted
    of 0 or more."""
    if not sys.platform.startswith(("darwin", "linux", "win32")):
        pytest.skip("no figures on this platform")
    got = factory.machine_pool.memory_figures()
    assert got is not None and got["has"] > 0 and got["wanted"] >= 0, got


# A `factory.py gate` started as a child, whose machine always says pressure: `pressure_of()`
# stands in for every platform's reading, and its waits are cut short.
PRESSED = """\
import importlib.util, sys
spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
factory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(factory)
factory.machine_pool.pressure_of = lambda system, text: True
factory.MEMORY_POLL, factory.SLOT_WAIT = 0.1, 1.0
sys.argv = [sys.argv[1], "gate", "008"]
sys.exit(factory.main())
"""


def test_a_child_gate_never_reads_memory_in_the_suite(tmp_path) -> None:
    """239: the suite's setup reaches a gate a test starts as a child process. Without the variable
    the child waits for memory (the stand-in says pressure); with the environment `conftest.py`
    gives every test, it runs at once."""
    assert os.environ.get(factory.NO_MEMORY_READING) == "1"
    root = _change(tmp_path)
    _gate_config(root, "echo ok")
    _build_report(root, 1)

    def gate(env: dict[str, str]) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, "-c", PRESSED, str(FACTORY_PY)], cwd=root, env=env,
            capture_output=True, encoding="utf-8", errors="replace", timeout=60,
        )  # fmt: skip

    unset = {k: v for k, v in os.environ.items() if k != factory.NO_MEMORY_READING}
    waited = gate(unset)
    assert f"{NAME}: waiting for memory" in waited.stderr, waited
    ran = gate(dict(os.environ))
    assert ran.returncode == 0, ran
    assert "waiting for memory" not in ran.stderr, ran
    assert json.loads(ran.stdout)["waited"] == 0.0, ran.stdout


# ------------------------------------------------- a remote runs only when it pays (575)


def _history_rows(root: Path) -> list[dict]:
    return factory.machine_pool._history_rows(factory._slot_dir(root))


def _remote_rows(root: Path) -> list[dict]:
    return [r for r in _history_rows(root) if r["step"] == "remote-gate"]


@pytest.mark.parametrize("how", ["round", "land", "check", "last line"])
def test_a_remote_run_records_its_overhead(tmp_path, capfd, monkeypatch, how) -> None:
    """575 R6: a remote run that decided writes `remote: <key>` and `overhead`, its seconds less
    those on its output's last `SDLC-REMOTE-CHECK:` line, on its `remote-gate` history row: a
    round's, a landing's and `factory.py check`'s alike."""
    monkeypatch.setattr(factory, "HISTORY_MIN_WALL", 0)
    root = _change(tmp_path)
    said = "echo 'SDLC-REMOTE-CHECK: 5'; " if how == "last line" else ""
    remote = f"{said}echo 'SDLC-REMOTE-CHECK: 0.1'; sleep 0.4; echo remote-ran"
    if how == "land":
        _land_remote_config(root, remote)
        code, out = _gate_landing(root, capfd)
    else:
        _remote_config(root, "echo round-ran", remote)
        _build_report(root, 1)
        if how == "check":
            code, out = factory.cmd_check(root, "008"), {}
        else:
            code, out = _gate(root, capfd)
    assert code == 0, out
    [row] = _remote_rows(root)
    key, level, scope = {"land": ("land_remote", "land", "full")}.get(
        how, ("round_remote", "normal", "round")
    )
    assert (row["remote"], row["level"], row["scope"]) == (key, level, scope), row
    assert row["seconds"] >= 0.4 and row["overhead"] == round(row["seconds"] - 0.1, 1), row


@pytest.mark.parametrize(
    "how", ["75", "timeout", "missing", "negative", "larger", "not a number", "nan"]
)
def test_no_overhead_from_a_75_a_timeout_or_a_bad_line(tmp_path, capsys, monkeypatch, how):
    """575 R6: a clean 75, a run past `GATE_TIMEOUT`, no `SDLC-REMOTE-CHECK:` line, or a value
    that isn't a finite number of 0 or more no larger than the run's seconds leaves the row its
    `remote` and no `overhead`."""
    monkeypatch.setattr(factory, "HISTORY_MIN_WALL", 0)
    root = _change(tmp_path)
    line = {"negative": "-1", "larger": "999", "not a number": "soon", "nan": "nan"}.get(how, "0")
    remote = "echo remote-ran" if how == "missing" else f"echo 'SDLC-REMOTE-CHECK: {line}'"
    remote += {"75": "; exit 75", "timeout": "; sleep 3"}.get(how, "; sleep 0.1")
    if how == "timeout":
        monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
    _remote_config(root, "echo round-ran", remote)
    _build_report(root, 1)
    _gate(root, capsys)
    [row] = _remote_rows(root)
    assert row["remote"] == "round_remote" and "seconds" in row, row
    assert "overhead" not in row, row


def _figures(root: Path, at: str, local: float | None, remote_key: str,
             overhead: float | None, n: int = 5) -> None:  # fmt: skip
    """`n` history rows of the local figure `at` names (`REMOTE_LOCAL`), each `local` seconds, and
    `n` `remote-gate` rows of `remote_key`, each `overhead`; none of a side given None."""
    step, level, scope = factory.REMOTE_LOCAL[at]
    rows = []
    if local is not None:
        rows += [{"step": step, "level": level, "scope": scope, "seconds": local, "cores": 1.0}] * n
    if overhead is not None:
        rows += [{"step": "remote-gate", "level": level, "scope": scope, "remote": remote_key,
                  "seconds": overhead + 1, "overhead": overhead, "cores": 0.1}] * n  # fmt: skip
    path = Path(factory._slot_dir(root)) / factory.MACHINE_HISTORY
    with path.open("a", encoding="utf-8", newline="\n") as f:
        f.write("".join(json.dumps(r) + "\n" for r in rows))


def _pair_gate(tmp_path: Path, capfd, monkeypatch, pair: str, remote: str, local,
               figures: tuple | None) -> tuple[Path, int, dict, list[str]]:  # fmt: skip
    """Change 008's gate where `pair`'s remote (`round`, `patch`, `land` or `bisect`) would run
    first, its remote and local commands `remote` and `local` (or `local(root)`), the history
    holding `figures` (local seconds, overhead) first: its root, exit, output and record's
    lines."""
    root = _change(tmp_path)
    local = local(root) if callable(local) else local
    at = "round" if pair == "patch" else pair
    remote_key, _ = factory.REMOTE_PAIRS[at]
    if at == "round":
        _remote_config(root, local, remote)
    elif pair == "land":
        _land_remote_config(root, remote, local)
    else:
        _bisect_remote_config(root, remote, local)
        _in_a_train(monkeypatch, bisect=local)
    if figures is not None:
        _figures(root, at, figures[0], remote_key, figures[1])
    folder = root / ".sdlc" / "work" / NAME
    if pair == "round":
        _build_report(root, 1)
        code, out = _gate(root, capfd)
        name = "round-1.gate.md"
    elif pair == "patch":
        monkeypatch.setattr(factory, "patch_state", lambda root, folder: {"state": "running",
                            "round": 1})  # fmt: skip
        monkeypatch.setattr(factory, "patch_asks", lambda root, folder: {1: {"base": "HEAD"}})
        code, out = _run(capfd, factory.cmd_gate, root, "008", False, False, True)
        name = "patch-1.gate.md"
    else:
        code, out = _gate_landing(root, capfd)
        name = "land-1.gate.md"
    return root, code, out, _attempt_lines(folder, name)


PAIRS = ["round", "patch", "land", "bisect"]


@pytest.mark.parametrize("pair", PAIRS)
def test_a_short_step_runs_here_by_the_rule(tmp_path, capfd, monkeypatch, pair) -> None:
    """575 R1: a step whose local figure is under twice its remote's overhead runs its local
    command here at once, on a gate's share (`kind: gate`, `step: gate`), the remote never
    running: no `Remote:` line, a `Weighed: … so here` line and a `why` naming the rule and both
    figures."""
    ran, seen = tmp_path / "remote-ran", tmp_path / "local"
    _cores(monkeypatch, 18)
    root, code, out, lines = _pair_gate(
        tmp_path, capfd, monkeypatch, pair, _marker(ran),
        lambda root: f"{_seen_holds(root, seen)}; echo local-said", (30.0, 60.0),
    )  # fmt: skip
    holds = f"{_seen_holds(root, seen)}; echo local-said"
    assert code == 0 and out["verdict"] == "PASS", out
    assert not ran.exists(), "the remote ran though the step is short"
    held, cpus = _read_holds(seen)
    assert [(h["kind"], h["step"], h["weight"]) for h in held] == [("gate", "gate", 4)], held
    assert cpus == "12", "a gate's share"
    remote_key, local_key = factory.REMOTE_PAIRS["round" if pair == "patch" else pair]
    text = f"{local_key} 30.0s here, {remote_key} 60.0s overhead, so here"
    assert f"Weighed: {text}" in lines and out["weighed"] == text, (lines, out)
    assert not [x for x in lines if x.startswith("Remote:")] and "remote" not in out, lines
    assert f"Command: {holds}" in lines, lines
    assert "30.0" in out["why"] and "60.0" in out["why"] and remote_key in out["why"], out


@pytest.mark.parametrize(("local", "overhead"), [(200.0, 60.0), (120.0, 60.0)])
def test_a_long_step_still_runs_remote_first(tmp_path, capfd, monkeypatch, local, overhead):
    """575 R2: with a local figure at or over twice the overhead, the remote runs first as today,
    and its 75 still falls back to the local command, the record keeping its `Weighed: … so
    remote` line and the 75's `why`."""
    order = tmp_path / "order"
    remote = f"echo remote >> {shlex.quote(str(order))}; exit 75"
    here = f"echo local >> {shlex.quote(str(order))}"
    _, code, out, lines = _pair_gate(tmp_path, capfd, monkeypatch, "round", remote, here,
                                     (local, overhead))  # fmt: skip
    assert code == 0 and out["verdict"] == "PASS", out
    assert order.read_text(encoding="utf-8").split() == ["remote", "local"]
    text = f"round_check {local:.1f}s here, round_remote {overhead:.1f}s overhead, so remote"
    assert f"Weighed: {text}" in lines and out["weighed"] == text, lines
    assert out["why"] == ("[commands] round_remote couldn't run (exit 75), so [commands] "
                          "round_check ran here: no reason printed"), out  # fmt: skip


def _unusable(root: Path, at: str, remote_key: str) -> None:
    """20 history rows of each kind that counts for nothing on either side (575 R3): written
    before this change, of another step, level, scope or remote key, and a line that won't
    parse."""
    step, level, scope = factory.REMOTE_LOCAL[at]
    base = {"step": step, "level": level, "scope": scope, "seconds": 1.0, "cores": 1.0}
    far = {"step": "remote-gate", "level": level, "scope": scope, "remote": remote_key,
           "seconds": 900.0, "overhead": 800.0, "cores": 0.1}  # fmt: skip
    kinds = [
        {k: v for k, v in base.items() if k not in ("seconds", "scope")},
        {k: v for k, v in far.items() if k != "overhead"},
        {**base, "step": "check" if step == "gate" else "gate"},
        {**base, "level": "elsewhere"},
        {**base, "scope": "land_rest"},
        {**far, "remote": "other_remote"},
        {**{k: v for k, v in far.items() if k != "seconds"}, "step": "gate"},
    ]
    path = Path(factory._slot_dir(root)) / factory.MACHINE_HISTORY
    with path.open("a", encoding="utf-8", newline="\n") as f:
        for row in kinds:
            f.write((json.dumps(row) + "\n") * 20)
        f.write("not json\n" * 20)


@pytest.mark.parametrize("short", ["local", "overhead", "file"])
def test_too_few_figures_run_the_remote_as_today(tmp_path, capfd, short) -> None:
    """575 R3: with fewer than `HISTORY_MIN` usable rows on either side (4, among 20 unusable
    ones of each kind), or a history that won't read, the remote runs first as today and the
    record has no `Weighed:` line."""
    ran = tmp_path / "remote-ran"
    root = _change(tmp_path)
    _remote_config(root, "echo round-ran", _marker(ran))
    if short == "file":
        _figures(root, "round", 30.0, "round_remote", 60.0)
        path = Path(factory._slot_dir(root)) / factory.MACHINE_HISTORY
        path.rename(path.with_suffix(".was"))
        path.mkdir()
    else:
        _figures(root, "round", 30.0 if short == "overhead" else None, "round_remote",
                 60.0 if short == "local" else None)  # fmt: skip
        _figures(root, "round", 30.0 if short == "local" else None, "round_remote",
                 60.0 if short == "overhead" else None, n=4)  # fmt: skip
        _unusable(root, "round", "round_remote")
    _build_report(root, 1)
    code, out = _gate(root, capfd)
    assert code == 0 and ran.exists(), out
    lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
    assert not [x for x in lines if x.startswith("Weighed:")] and "weighed" not in out, lines
    assert "Remote: round_remote" in lines, lines


@pytest.mark.parametrize("pair", ["round", "land", "bisect"])
def test_the_weighed_line_sits_before_remote(tmp_path, capfd, monkeypatch, pair) -> None:
    """575 R8: an attempt a remote decided by the rule says `Weighed: … so remote` after every
    other line it had and right before `Remote:`, still the last line before `Build:`."""
    remote = "echo remote-said"
    _, code, out, lines = _pair_gate(tmp_path, capfd, monkeypatch, pair, remote, "echo here",
                                     (500.0, 60.0))  # fmt: skip
    assert code == 0 and out["remote"] == factory.REMOTE_PAIRS[pair][0], out
    build = next(i for i, x in enumerate(lines) if x.startswith("Build: "))
    assert lines[build - 1] == f"Remote: {out['remote']}", lines
    assert lines[build - 2] == f"Weighed: {out['weighed']}", lines
    assert out["weighed"].endswith(", so remote"), out
    [attempt] = factory.run_records.read_gate_attempts("\n".join(lines))
    assert attempt["remote"] == out["remote"], attempt


@pytest.mark.parametrize("pair", ["round", "land", "bisect"])
def test_a_kept_here_attempt_reads_as_local(tmp_path, capfd, monkeypatch, pair) -> None:
    """575 R8: `read_gate_attempts()` reads an attempt the rule kept here as a local one: no
    `remote`, its scope as before."""
    _, code, out, lines = _pair_gate(tmp_path, capfd, monkeypatch, pair, "echo remote-said",
                                     "echo here", (30.0, 60.0))  # fmt: skip
    assert code == 0, out
    [attempt] = factory.run_records.read_gate_attempts("\n".join(lines))
    scope = {"round": "round", "land": "full", "bisect": "bisect"}[pair]
    assert (attempt["remote"], attempt["scope"]) == (None, scope), attempt
    assert attempt["command"] == "echo here", attempt


def test_check_runs_here_by_the_rule(tmp_path, capfd) -> None:
    """575 R9: where `factory.py check` would try `round_remote`, a `check` figure under twice
    its overhead runs `check` here as with no remote, one stderr line naming the rule and both
    figures, its ledger row a local check's (`scope: full`)."""
    root = _change(tmp_path)
    ran, full = tmp_path / "remote-ran", tmp_path / "full-ran"
    _remote_config(root, "echo round-ran", _marker(ran), check=_marker(full))
    _figures(root, "check", 30.0, "round_remote", 60.0)
    assert factory.cmd_check(root, "008") == 0
    err = capfd.readouterr().err
    assert not ran.exists() and full.exists(), err
    [row] = _check_rows(root)
    assert (row["scope"], row["command"]) == ("full", _marker(full)), row
    assert "check 30.0s here, round_remote 60.0s overhead, so here" in err, err
    # At twice the overhead or more, the remote runs first, as today.
    _figures(root, "check", 900.0, "round_remote", 60.0, n=20)
    _edit(root, "README.md")
    assert factory.cmd_check(root, "008") == 0
    assert ran.exists() and "so remote" in capfd.readouterr().err


@pytest.mark.parametrize("case", ["leak", "build", "land_rest", "no key"])
def test_nothing_is_weighed_without_a_remote_to_run(tmp_path, capfd, monkeypatch, case) -> None:
    """575 R10: a leaked landing attempt, `--build`, a `land_rest` remainder and a step with no
    remote key are never weighed, whatever the figures: no `Weighed:` line, no `weighed`."""
    root = _change(tmp_path)
    for at in ("round", "land", "bisect"):
        remote_key = factory.REMOTE_PAIRS[at][0]
        _figures(root, at, 30.0, remote_key, 60.0)
    step, level, _ = factory.REMOTE_LOCAL["land"]
    path = Path(factory._slot_dir(root)) / factory.MACHINE_HISTORY
    with path.open("a", encoding="utf-8", newline="\n") as f:
        for scope in ("land_rest", "full"):
            row = {"step": "build" if scope == "full" else step, "level": level, "scope": scope,
                   "seconds": 30.0, "cores": 1.0}  # fmt: skip
            f.write((json.dumps(row) + "\n") * 5)
    folder = root / ".sdlc" / "work" / NAME
    if case == "no key":
        _round_config(root, "echo full-ran", "echo round-ran")
        _build_report(root, 1)
        code, out = _gate(root, capfd)
        name = "round-1.gate.md"
    else:
        extra = 'build = "echo build-ran"\n' if case == "build" else ""
        _land_remote_config(root, "echo remote-ran", extra=extra)
        if case != "build":
            _in_a_train(monkeypatch, rest="echo rest-ran" if case == "land_rest" else None,
                        leaks=["a leak"] if case == "leak" else ())  # fmt: skip
        (folder / "reviews" / "land-1").mkdir(parents=True)
        code, out = _run(capfd, factory.cmd_gate, root, "008", True, case == "build")
        name = "land-1.build.md" if case == "build" else "land-1.gate.md"
    assert code == (1 if case == "leak" else 0), out
    lines = _attempt_lines(folder, name)
    assert not [x for x in lines if x.startswith("Weighed:")] and "weighed" not in out, lines


# ------------------------------------------------- a remote's warning for the person (602)


def _kept_warning(root: Path) -> dict | None:
    path = Path(factory._slot_dir(root)) / factory.run_records.REMOTE_WARNING
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _held_remote(root: Path, remote: str) -> dict:
    """One remote run through `_held_run()`, as `_remote_check()` holds it."""
    machine = factory.load_config(root)[0]["machine"]
    held = {"root": root, "machine": machine, "change": NAME, "kind": "agent", "level": "normal",
            "held": 0, "step": "remote-gate", "record": root / ".sdlc" / "work" / NAME}  # fmt: skip
    return factory._held_run(held, "main", remote, 1, None, False,
                             {"scope": "round", "remote": "round_remote"})  # fmt: skip


def test_a_remote_warning_is_kept_and_cleared(tmp_path, capsys, monkeypatch) -> None:
    """602 R11: a remote's run keeps its last `SDLC-REMOTE-WARN:` line, control characters dropped
    and cut to `WARNING_CUT`, as `{text, remote, at}` in `REMOTE_WARNING`; a run that ended with
    none removes it, one that timed out leaves it; a file that can't be written changes nothing."""
    root = _change(tmp_path)
    long = "x" * (factory.run_records.WARNING_CUT + 50)
    remote = (
        "echo 'SDLC-REMOTE-WARN: an older line'; "
        r"printf 'SDLC-REMOTE-WARN: the budget\001 runs\302\205 low\t\n'; echo remote-ran"
    )
    _remote_config(root, "echo round-ran", remote)
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    assert code == 0, out
    kept = _kept_warning(root)
    assert kept is not None, "no note was kept"
    assert (kept["text"], kept["remote"]) == ("the budget runs low", "round_remote"), kept
    assert factory.run_records._run_time(kept["at"]) is not None, kept
    _held_remote(root, f"echo 'SDLC-REMOTE-WARN: {long}'")
    assert _kept_warning(root)["text"] == "x" * factory.run_records.WARNING_CUT
    monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.3)
    assert _held_remote(root, "sleep 3")["exit_text"] == "timeout"
    assert _kept_warning(root)["text"] == "x" * factory.run_records.WARNING_CUT, "timed out"
    monkeypatch.setattr(factory, "GATE_TIMEOUT", 60)
    for code_ in (0, 1, 75):
        _held_remote(root, f"echo 'SDLC-REMOTE-WARN: again'; exit {code_}")
        assert _kept_warning(root)["text"] == "again", code_
        assert _held_remote(root, f"echo remote-ran; exit {code_}")["code"] == code_
        assert _kept_warning(root) is None, code_
    path = Path(factory._slot_dir(root)) / factory.run_records.REMOTE_WARNING
    path.mkdir()
    ran = _held_remote(root, "echo 'SDLC-REMOTE-WARN: unkept'; exit 1")
    assert ran["code"] == 1 and ran["warning"] == "unkept", ran
    assert path.is_dir()


VOLATILE = ("Seconds: ", "Waited: ")


def _warned_gate(tmp_path: Path, capsys, warn: bool, exit_code: int) -> tuple:
    """Change 008's round gate in `tmp_path`, its remote printing a warning or not, by a file
    beside the repo, so the command is the same, then exiting `exit_code`: the exit, output, the
    record's lines above its tail (times left out) and the ledger's rows (the hash of the record
    they vouch for, whose tail and times differ, left out)."""
    root = _change(tmp_path)
    if warn:
        (tmp_path / "warn.txt").write_text("SDLC-REMOTE-WARN: the budget runs low\n")
    remote = f"cat ../warn.txt 2>/dev/null; echo remote-said; exit {exit_code}"
    _remote_config(root, "echo round-said", remote)
    _build_report(root, 1)
    code, out = _gate(root, capsys)
    lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
    above = [x for x in lines if not x.startswith("    ") and not x.startswith(VOLATILE)]
    rows = [
        {k: v for k, v in row.items() if k not in ("seconds", "at", "waited", "sha256")}
        for row in map(json.loads, _ledger(root).read_text(encoding="utf-8").splitlines())
    ]
    return code, out, above, rows


@pytest.mark.parametrize("exit_code", [0, 1, 75])
def test_a_remote_warning_never_changes_a_gate(tmp_path, capsys, exit_code) -> None:
    """602 R12: the same remote, with and without the line, gives the same verdict, `Exit:`,
    ledger row and record lines above the tail; only the JSON's `remote_warning` differs."""
    code, out, above, rows = _warned_gate(tmp_path / "plain", capsys, False, exit_code)
    w_code, w_out, w_above, w_rows = _warned_gate(tmp_path / "warned", capsys, True, exit_code)
    assert (w_code, w_out["verdict"], w_out["exit"]) == (code, out["verdict"], out["exit"])
    assert w_above == above, (w_above, above)
    assert w_rows == rows and rows, (w_rows, rows)
    volatile = ("seconds", "waited", "to", "remote_warning")
    assert {k: v for k, v in w_out.items() if k not in volatile} == {
        k: v for k, v in out.items() if k not in volatile
    }
    assert w_out["remote_warning"] == "the budget runs low" and "remote_warning" not in out


def test_gate_and_check_say_the_remote_warning(tmp_path, capfd) -> None:
    """602 R13: `gate`'s JSON carries `remote_warning` when its remote printed one, and none when
    it didn't; `check` prints one stderr line, `<change>: the remote gate warns: <text>`."""
    root = _change(tmp_path)
    remote = "echo 'SDLC-REMOTE-WARN: the budget runs low'; exit 75"
    _remote_config(root, "echo round-said", remote)
    _build_report(root, 1)
    code, out = _gate(root, capfd)
    assert code == 0 and out["remote_warning"] == "the budget runs low", out
    _edit(root, "README.md")
    assert factory.cmd_check(root, "008") == 0
    err = capfd.readouterr().err.splitlines()
    assert err.count(f"{NAME}: the remote gate warns: the budget runs low") == 1, err
    other = _change(tmp_path / "plain")
    _remote_config(other, "echo round-said", "echo remote-said")
    _build_report(other, 1)
    code, out = _gate(other, capfd)
    assert code == 0 and "remote_warning" not in out, out
    _edit(other, "README.md")
    assert factory.cmd_check(other, "008") == 0
    assert "warns" not in capfd.readouterr().err
