"""What the landing runs behind its yes: acceptance checks, cleared before ready (308), a host's own
skills' cases (313), its landing probe (365) and deploy (448), and what a close runs (452).

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does, so
the landing runs the real ship, base and close, never a copy. Nothing here runs an agent: a
review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import in_process
import pytest
from factory_helpers import (
    ROOT,
    _folder,
    needs_uv,
)
from land_helpers import (
    BUG,
    CHECKS,
    LAND_SKILL,
    NIT_LINE,
    NIT_NOTE,
    PRE,
    _config,
    _entry,
    _forge,
    _git,
    _held,
    _hook,
    _land_step,
    _named,
    _ready,
    _repo,
    _resnap,
    _run,
    _sets,
    _stack,
    _with_cases,
    factory,
    sdlc,
)

# A train begun by the person or a batch is refused in an agent's session (688), and a builder
# may run this suite in one: each test here runs as the person unless it sets the marker.
pytestmark = pytest.mark.usefixtures("as_the_person")


@pytest.fixture(autouse=True)
def _in_process(request, monkeypatch) -> None:
    """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
    if not request.node.get_closest_marker("real_processes"):
        in_process.in_process(monkeypatch, factory, sdlc)


@pytest.mark.portable
def test_this_files_steps_run_in_process() -> None:
    """349 R6: outside the boundary set this file's fixture puts the stand-ins in place, so a
    loop step and an `sdlc.py` call run in this process, and a script process is refused."""
    assert factory._sdlc.__module__ == "in_process" and hasattr(factory._sdlc, "__wrapped__")
    assert factory.train._run_one.__module__ == "in_process"
    assert factory.train._run_group.__module__ == "in_process"
    with pytest.raises(in_process.InProcessRefused, match="sdlc.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / "sdlc.py"), "config"])


# ---------------------------------------------------------------- checks and cases, behind the yes


@needs_uv
def test_the_accept_digest_leaves_out_what_the_base_ignores(tmp_path) -> None:
    """422: a file the base branch's committed rules ignore, written after the build (a gate's
    output), leaves the build's acceptance digest as it was, by `_unlanded()`'s rule; a file the
    base doesn't ignore moves it, as before."""
    root = _repo(tmp_path)
    tree = _ready(root, "digest", "digest's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main ignores out/")
    build = factory.accept_build(tree, folder)
    (tree / "out").mkdir()
    (tree / "out" / "gate.log").write_text("passed\n", encoding="utf-8")
    assert "out/" in _git(tree, "status", "--porcelain"), "untracked in the change's own rules"
    assert factory.accept_build(tree, folder) == build, "ignored gate output never counts"
    (tree / "other.txt").write_text("by hand\n", encoding="utf-8")
    assert factory.accept_build(tree, folder) != build, "an unignored file still counts"


@needs_uv
def test_factory_accept_records_sdlc_accepts_verdict(tmp_path, capsys) -> None:
    """103 R4: `factory.py accept` runs `sdlc.py accept` and records its verdict on the build as it
    stands, in the gate file's shape; the record never changes the build it records."""
    root = _repo(tmp_path)
    tree = _ready(root, "checked", "checked's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    build = factory.accept_build(tree, folder)
    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS") and out["to"].endswith("build/land-accept.md")
    assert out["passed"] is True, "accept's own JSON passes through"
    record = folder / "build" / "land-accept.md"
    assert record.read_text(encoding="utf-8").startswith("ACCEPT: PASS\n")
    assert factory.read_gate_file(record)["attempts"] == [
        {"verdict": "PASS", "build": build, "exit": None, "command": None, "scope": "full",
         "worktree": None, "changed": None, "untracked": 0, "reused": None, "timed_out": None,
         "bisects": None, "source": None, "tail": []}
    ]  # fmt: skip
    assert factory.accept_build(tree, folder) == build, "the record is outside what it records"
    # 619: each check's line keeps its seconds, which read back as `sdlc.py accept` gave them.
    text = record.read_text(encoding="utf-8")
    assert re.search(r"(?m)^- It runs: exit 0, passed, \d+(\.\d+)?s$", text), text
    assert factory.run_records.accept_check_times(text) == [
        {"name": c["name"], "seconds": c["seconds"]} for c in out["checks"]
    ] and isinstance(out["checks"][0]["seconds"], float)

    (folder / "checks.md").write_text(CHECKS.replace("true", "pwd; false"), encoding="utf-8")
    code, said, _ = factory._sdlc(["accept", tree.name], tree)
    assert code == 1 and said["passed"] is False
    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    assert (code, out["verdict"]) == (1, "FAIL")
    text = record.read_text(encoding="utf-8")
    assert text.startswith("ACCEPT: FAIL\n") and "## Attempt 2" in text
    assert "- It runs: exit 1, failed" in text
    assert str(tree) not in text and "<path-to-clone>" in text, "no path of this machine's"
    attempts = factory.read_gate_file(record)["attempts"]
    assert [a["verdict"] for a in attempts] == ["PASS", "FAIL"]
    assert attempts[1]["build"] != build, "checks.md is part of the build"
    assert factory.landing._accept_state(tree, folder) == "FAIL"
    (tree / "README.md").write_text("changed again\n", encoding="utf-8")
    assert factory.landing._accept_state(tree, folder) is None, "a new build needs a new run"


def test_the_accept_record_hides_what_the_repo_never_commits(tmp_path, capsys, monkeypatch) -> None:
    """839: a passing and a failing check's output keep no credential, no match of the base
    branch's `[evidence] redact` and no line of a key longer than the tail, a failing test's name
    kept; the record is still vouched for and reads back as before."""
    from factory_helpers import HOST_PATTERN, NOISY, PRINTS_NOISE, assert_clean

    root = _repo(tmp_path)
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "factory.toml").write_text(
        f"[evidence]\nredact = ['{HOST_PATTERN}']\n", encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "redact")
    tree = _ready(root, "noisy", "noisy's one")
    folder = _folder(tree)
    checks = CHECKS.replace("true", f'{PRINTS_NOISE}\ntest -z "$FAKE_FAIL"')
    (folder / "checks.md").write_text(checks, encoding="utf-8")
    monkeypatch.setenv("FAKE_OUT", NOISY)
    monkeypatch.setenv("FAKE_FAIL", "1")
    assert _run(capsys, factory.cmd_accept, tree, "001")[1]["verdict"] == "FAIL"
    monkeypatch.delenv("FAKE_FAIL")
    assert _run(capsys, factory.cmd_accept, tree, "001")[1]["verdict"] == "PASS"
    record = folder / "build" / "land-accept.md"
    text = record.read_text(encoding="utf-8")
    assert_clean(text)
    assert factory.vouched(tree, folder, record)
    assert [a["verdict"] for a in factory.read_gate_file(record)["attempts"]] == ["FAIL", "PASS"]
    assert "- It runs: exit 1, failed" in text and "- It runs: exit 0, passed" in text


def test_an_accept_record_is_one_the_checker_finds_nothing_in(
    tmp_path, capsys, monkeypatch
) -> None:
    """839 round 2: `sdlc.py accept` cleans the whole output before its own 40-line cut, so a
    block the cut falls inside is hidden whole, and the factory cleans the tail as the checker
    reads it."""
    from factory_helpers import EDGE_TOML, PRINTS_NOISE, assert_edge_clean, edge_output

    root = _repo(tmp_path)
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "factory.toml").write_text(EDGE_TOML, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "redact")
    tree = _ready(root, "edgy", "edgy's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS.replace("true", PRINTS_NOISE), encoding="utf-8")
    monkeypatch.setenv("FAKE_OUT", edge_output(40, inside=20))
    assert _run(capsys, factory.cmd_accept, tree, "001")[1]["verdict"] == "PASS"
    # Cleaned whole first, the block is one line, so `tail-start` starts no text and is kept.
    text = (folder / "build" / "land-accept.md").read_text(encoding="utf-8")
    assert_edge_clean(text, ("confidential-line", "CONFIDENTIAL", "<home>/file"))
    assert "    tail-start here\n" in text
    assert factory.forbidden_lines(folder, tree) == []


# ------------------------------------------ checks cleared before ready (308 R6, R7, R11, R12)


def _staged(folder: Path, stage: str) -> None:
    """The change moved to `stage`, as `factory.py stage` leaves its intent."""
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8")
    now = next(ln for ln in text.splitlines() if ln.startswith("stage: "))
    intent.write_text(text.replace(now, f"stage: {stage}", 1), encoding="utf-8")


def _at_build(root: Path, slug: str, checks: str | None = CHECKS) -> tuple[Path, Path]:
    """A change whose decision is in, still at `stage: build`, with `checks` as its `checks.md`."""
    tree = _ready(root, slug, f"{slug}'s one")
    folder = _folder(tree)
    _staged(folder, "build")
    if checks is not None:
        (folder / "checks.md").write_text(checks, encoding="utf-8")
    return tree, folder


@needs_uv
def test_a_pass_recorded_at_build_is_current_at_test(tmp_path, capsys) -> None:
    """308 R6: the build's digest is the same at `stage: build` and `stage: test`, so an attempt
    recorded during the build reads `PASS` once the change is handed back, and once ship stamped
    it with its commit not made (round 6); after the commit it is the commit, as before."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "early")
    at_build = factory.accept_build(tree, folder)
    assert at_build != factory.landed_build(tree), "the uncommitted build, never HEAD"
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS"), out
    _staged(folder, "test")
    assert factory.accept_build(tree, folder) == at_build
    assert factory.landing._accept_state(tree, folder) == "PASS"
    _staged(folder, "shipped")
    assert factory.accept_build(tree, folder) == at_build, "stamped, not yet committed"
    _git(tree, "add", "-A")
    _git(tree, "commit", "-qm", "landed")
    assert factory.accept_build(tree, folder) == factory.landed_build(tree)


@needs_uv
def test_precheck_runs_read_only_checks_and_marks_no_landing(tmp_path, capsys) -> None:
    """308 R7: every check on the read-only list: run through `sdlc.py accept`, the attempt
    recorded and vouched on the build as it stands; no landing step or landing time written,
    and one `checks` row in `runs/ready-waits.jsonl`. A failing run is a `FAIL`, exit 0."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "prechecked", CHECKS.replace("true", "grep -q four README.md"))
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert (code, out["verdict"], out["ran"]) == (0, "FAIL", True), "README has no four"
    (folder / "checks.md").write_text(CHECKS.replace("true", "grep -q three README.md"), "utf-8")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS"), out
    record = folder / "build" / "land-accept.md"
    attempts = factory.read_gate_file(record)["attempts"]
    assert [a["verdict"] for a in attempts] == ["FAIL", "PASS"]
    assert attempts[-1]["build"] == factory.accept_build(tree, folder)
    assert factory.vouched(tree, folder, record)
    assert (
        not (folder / factory.run_records.LAND_STEP).exists()
        and not (folder / factory.run_records.LAND_TIMES).exists()
    )
    rows = [
        json.loads(line)
        for line in (folder / factory.run_records.READY_WAITS).read_text().splitlines()
    ]
    assert len(rows) == 2 and {r["cause"] for r in rows} == {"checks"}
    assert all(r["since"] <= r["until"] for r in rows)


@needs_uv
def test_precheck_runs_checks_in_the_prescribed_shapes(tmp_path, capsys) -> None:
    """652 R8: checks in the three shapes `templates/checks.md` prescribes (a token, a phrase a
    rewrap split, an absence) pass the read-only list, so the precheck runs them unattended and
    records a `PASS` the landing reads on the build as it stands: no `accept` before the commit."""
    root = _repo(tmp_path)
    shapes = (
        _named("Token", "grep -qF 'three' README.md")
        + _named("Phrase", "grep -qzE 'one[[:space:]]+two' README.md")
        + _named("Absent", "grep -cF 'four' README.md | grep -qx 0")
    )
    tree, folder = _at_build(root, "shaped", f"# Checks\n\n> Acceptance checks.\n\n{shapes}")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert (code, out["ran"], out["verdict"]) == (0, True, "PASS"), out
    assert factory.landing._accept_state(tree, folder) == "PASS"


def _unclocked(text: str) -> str:
    """An accept record with each check line's seconds (619) taken out, for a test of the rest of
    its text, which no clock moves."""
    return re.sub(r"(?m)^(- .+: (?:exit \S+, (?:passed|failed)|timed out after \d+s)), [\d.]+s",
                  r"\1", text)  # fmt: skip


@needs_uv
@pytest.mark.parametrize("cmd", ["accept", "precheck"])
def test_a_check_out_of_time_is_recorded_as_timed_out(tmp_path, capsys, monkeypatch, cmd) -> None:
    """529 R8: a run only a timeout kept from passing is a `FAIL` whose header names each check
    that ran out and its limit, and whose check line says so; `accept` and `precheck` both say it
    in their JSON, and `precheck` still exits 0. One real failure and the header line is gone,
    the timed-out check's own line as it was. The next attempt that passes says neither."""
    root = _repo(tmp_path)
    # Each hanging check held to a fifth of a second through the real kill, its own limit still
    # the one recorded (670 R20).
    real = sdlc._communicate_whole

    def hung(proc, timeout):
        return real(proc, 0.2 if "tail -f" in proc.args[-1] else timeout)

    monkeypatch.setattr(sdlc, "_communicate_whole", hung)
    slow = [_named("It hangs", "tail -f README.md", "Timeout: 1"),
            _named("So does it", "tail -f README.md", "Timeout: 2")]  # fmt: skip
    tree, folder = _at_build(root, "slow", "# Checks\n\n> x.\n\n" + "\n".join(slow))
    fn, code_ = (factory.cmd_accept, 1) if cmd == "accept" else (factory.landing.cmd_precheck, 0)
    code, out = _run(capsys, fn, tree, "001")
    assert (code, out["verdict"], out["timed_out"]) == (code_, "FAIL", True), out
    record = folder / "build" / "land-accept.md"
    text = _unclocked(record.read_text(encoding="utf-8"))
    by = "By: precheck\n" if cmd == "precheck" else ""
    head = (f"ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: "
            f"{factory.accept_build(tree, folder)}\n{by}"
            "Timed out: It hangs (1s), So does it (2s)\n\n"
            "- It hangs: timed out after 1s\n")  # fmt: skip
    assert text.startswith(head) and "\n- So does it: timed out after 2s\n" in text, text
    assert "exit None" not in text and factory.vouched(tree, folder, record)
    [attempt] = factory.read_gate_file(record)["attempts"]
    assert attempt["timed_out"] == "It hangs (1s), So does it (2s)", attempt

    broke = _named("It broke", "grep -q nowhere README.md")
    (folder / "checks.md").write_text(f"# Checks\n\n> x.\n\n{slow[0]}\n{broke}", encoding="utf-8")
    code, out = _run(capsys, fn, tree, "001")
    assert (code, out["verdict"], out["timed_out"]) == (code_, "FAIL", False), out
    second = _unclocked(record.read_text(encoding="utf-8")).split("## Attempt 2")[1]
    assert "Timed out:" not in second and "- It hangs: timed out after 1s\n" in second, second
    assert "- It broke: exit 1, failed\n" in second, second
    assert factory.read_gate_file(record)["attempts"][1]["timed_out"] is None


@needs_uv
def test_a_record_with_no_timeout_reads_as_it_did(tmp_path, capsys) -> None:
    """529 R10: with no check out of time, a passing and a failing attempt are byte for byte what
    they were before a check could time out, but for each check's seconds (619)."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "plain", CHECKS.replace("true", "echo three"))
    first = factory.accept_build(tree, folder)
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    record = folder / "build" / "land-accept.md"
    passed = (
        f"## Attempt 1\n\nVerdict: PASS\nBuild: {first}\n\n- It runs: exit 0, passed\n    three\n"
    )
    assert _unclocked(record.read_text(encoding="utf-8")) == f"ACCEPT: PASS\n\n{passed}"
    (folder / "checks.md").write_text(
        CHECKS.replace("true", "touch left.txt; exit 3") + _named("Holds", "true"), "utf-8"
    )
    second = factory.accept_build(tree, folder)
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
    assert _unclocked(record.read_text(encoding="utf-8")) == (
        f"ACCEPT: FAIL\n\n{passed}\n## Attempt 2\n\nVerdict: FAIL\nBuild: {second}\n\n"
        "- It runs: exit 3, failed, left ?? left.txt\n    (no output)\n"
        "- Holds: exit 0, passed\n    (no output)\n"
    )


@pytest.mark.parametrize(
    ("listed", "limit"),
    [
        ([1800, 1800, 1800], 3 * 1800 + 600),
        ([300], 3600),
        (None, 3600),
    ],
    ids=["three-raised", "one-default", "unread"],
)
def test_an_accept_is_given_the_time_its_checks_may_take(
    tmp_path, monkeypatch, listed, limit
) -> None:
    """529 R14: the outer limit on `sdlc.py accept` is the larger of `SDLC_TIMEOUT` and the sum of
    its checks' own limits and ten minutes, so it never cuts off checks each within its limit; it
    stays `SDLC_TIMEOUT` when the checks can't be read."""
    folder = tmp_path / ".sdlc" / "work" / "001-x"
    folder.mkdir(parents=True)
    given = {}

    def fake(args, cwd, *, pinned=False, cpus=None, timeout=None):
        if args[0] == "checks":
            found = None if listed is None else {"checks": [{"timeout": n} for n in listed]}
            return (0 if found else 1), found, ""
        given[args[0]] = timeout
        return 1, None, "stopped here"

    monkeypatch.setattr(factory, "_sdlc", fake)
    monkeypatch.setattr(factory, "accept_base", lambda root, folder: None)
    cfg = {"evidence": factory.run_records.evidence_table({})[0]}
    assert "stopped here" in factory._accept_attempt(tmp_path, folder, "f0f0", cfg)[1]
    assert given == {"accept": limit}


def test_sdlc_is_run_under_the_time_it_is_given(tmp_path, monkeypatch) -> None:
    """529 R14: `_sdlc()` hands its `timeout` to the process it starts, an hour without one."""
    seen = []

    def run(argv, **kwargs):
        seen.append(kwargs["timeout"])
        return subprocess.CompletedProcess(argv, 0, "{}", "")

    monkeypatch.setattr(factory, "sdlc_path", lambda: (tmp_path / "sdlc.py", None))
    monkeypatch.setattr(factory.subprocess, "run", run)
    real = getattr(factory._sdlc, "__wrapped__", factory._sdlc)
    real(["accept", "001"], tmp_path, timeout=6000)
    real(["ship", "001"], tmp_path)
    assert seen == [6000, factory.SDLC_TIMEOUT] and factory.SDLC_TIMEOUT == 3600


@needs_uv
def test_precheck_holds_a_check_off_the_list(tmp_path, capsys) -> None:
    """308 R7: a check off the read-only list runs nothing; a held attempt, vouched, on the build
    as it stands, with why, which no reader takes for a verdict; exit 0, and no wait row."""
    root = _repo(tmp_path)
    marker = tmp_path / "ran"
    tree, folder = _at_build(root, "offlist", CHECKS.replace("true", f"touch {marker}"))
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 0 and out["verdict"] is None and "touch" in out["held"], out
    assert not marker.exists(), "nothing ran"
    record = folder / "build" / "land-accept.md"
    text = record.read_text(encoding="utf-8")
    assert "touch" in text and factory.vouched(tree, folder, record)
    [attempt] = factory.read_gate_file(record)["attempts"]
    assert attempt["verdict"] is None and attempt["build"] == factory.accept_build(tree, folder)
    [core] = sdlc.run_records.gate_attempts(record)
    assert core["verdict"] is None
    assert factory.landing._accept_state(tree, folder) is None
    assert not (folder / factory.run_records.READY_WAITS).exists()
    assert not (folder / factory.run_records.LAND_STEP).exists()


@needs_uv
def test_precheck_holds_every_check_not_just_the_first(tmp_path, capsys) -> None:
    """308 R7: every check is judged: a read-only one first and an off-list one second is held,
    naming the second, and neither runs."""
    root = _repo(tmp_path)
    marker = tmp_path / "ran"
    two = CHECKS + f"\n## It writes\n\n```sh\ntouch {marker}\n```\n"
    tree, folder = _at_build(root, "twochecks", two)
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 0 and out["verdict"] is None, out
    assert out["held"].startswith("It writes:") and "touch" in out["held"], out
    assert not marker.exists(), "nothing ran"
    assert not (folder / factory.run_records.READY_WAITS).exists()


@needs_uv
def test_precheck_holds_checks_it_cant_read(tmp_path, capsys) -> None:
    """308 R7: checks preflight can't read (a section with no command block) run nothing: a held
    attempt with the problem, exit 0, no wait row."""
    root = _repo(tmp_path)
    broken = CHECKS + "\n## No command\n\nJust words.\n"
    tree, folder = _at_build(root, "unread", broken)
    pre, _ = factory.landing._preflight(folder, tree)
    problems = (pre.get("checks") or {}).get("problems")
    assert problems, pre.get("checks")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 0 and out["verdict"] is None and out["held"], out
    assert " ".join(problems[0].split())[:30] in out["held"], (problems, out["held"])
    [attempt] = factory.read_gate_file(folder / "build" / "land-accept.md")["attempts"]
    assert attempt["verdict"] is None
    assert not (folder / factory.run_records.READY_WAITS).exists()


@needs_uv
def test_precheck_refuses_outside_stage_build(tmp_path, capsys) -> None:
    """308 R7: at a stage other than `build`, with no decision, with no `checks.md`, or beside a
    record the script didn't write: exit 1, nothing written."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "refused")
    record = folder / "build" / "land-accept.md"
    _staged(folder, "test")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 1 and "stage: build" in out["refusals"][0], out
    assert not record.exists()
    _staged(folder, "build")
    (folder / "decision.md").rename(folder / "held-decision.md")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 1 and "decision" in out["refusals"][0], out
    assert not record.exists()
    (folder / "held-decision.md").rename(folder / "decision.md")
    (folder / "checks.md").unlink()
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 1 and "checks.md" in out["refusals"][0], out
    assert not record.exists()
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    record.parent.mkdir(exist_ok=True)
    forged = "ACCEPT: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\n"
    record.write_text(forged, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.landing.cmd_precheck, tree, "001")
    assert code == 1 and "isn't a record the script wrote" in out["refusals"][0], out
    assert record.read_text(encoding="utf-8") == forged, "never appended to"
    assert not (folder / factory.run_records.READY_WAITS).exists()


@needs_uv
@pytest.mark.parametrize("checks", [CHECKS, CHECKS.replace("true", "touch x")])
def test_a_precheck_attempt_is_no_accept_stop(tmp_path, capsys, checks) -> None:
    """308: `precheck`'s attempts, run or held, carry `By: precheck`, so the retrospective's
    accept stops (`pipeline_counts()`'s `accepts`) count only the landing's: one precheck attempt
    and one landing attempt is one stop."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "stopless", checks)
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    record = folder / "build" / "land-accept.md"

    def show(rel: str) -> str | None:
        path = folder / rel
        return path.read_text(encoding="utf-8") if path.is_file() else None

    def listing(rel: str) -> str:
        return "\n".join(
            p.relative_to(folder).as_posix() for p in (folder / rel).rglob("*") if p.is_file()
        )

    assert factory.run_records.PRECHECK_BY in record.read_text(encoding="utf-8").splitlines()
    assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 0
    _staged(folder, "test")
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    assert len(factory.read_gate_file(record)["attempts"]) == 2
    assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 1


@needs_uv
def test_only_a_persons_accept_is_a_stop(tmp_path, capsys, monkeypatch) -> None:
    """316: one `build/land-accept.md` holding a `precheck` attempt, one the train loop ran as
    stacked (`By: train`), one autopilot ran before its train (`By: autopilot`) and a person's
    (no `By:` line) is one accept stop: only the person's stopped anyone."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "stopped")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    for marker in (factory.train.TRAIN_RUN_ENV, factory.AUTOPILOT_RUN_ENV, None):
        monkeypatch.setattr(factory, "LOOP_MARKERS", {marker: "held"} if marker else {})
        monkeypatch.delenv(factory.train.TRAIN_RUN_ENV, raising=False)
        monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    record = folder / "build" / "land-accept.md"
    sections = record.read_text(encoding="utf-8").split("## Attempt ")[1:]
    bys = [[ln for ln in s.splitlines() if ln.startswith("By: ")] for s in sections]
    assert bys == [
        [factory.run_records.PRECHECK_BY],
        [factory.run_records.TRAIN_BY],
        [factory.run_records.AUTOPILOT_BY],
        [],
    ], bys

    def show(rel: str) -> str | None:
        path = folder / rel
        return path.read_text(encoding="utf-8") if path.is_file() else None

    def listing(rel: str) -> str:
        return "\n".join(
            p.relative_to(folder).as_posix() for p in (folder / rel).rglob("*") if p.is_file()
        )

    assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 1


def test_the_land_skill_runs_accept_only_for_checks_not_passed() -> None:
    """308 R11, as 632 R2 and R3 run it: the land skill's Step 3 runs `accept` only for a change
    `train --begin`'s `accept` names, its checks not passed on its tree as it stands after the
    bring-up: a change whose checks passed there needs no run, the train running them again as
    stacked."""
    text = LAND_SKILL.read_text(encoding="utf-8")
    step3 = " ".join(text.split("## Step 3", 1)[1].split("\n## ", 1)[0].split())
    first, after = step3.split("factory.py accept <NNN>", 1)
    assert "Its `accept` names each change whose acceptance checks are still to run" in first
    assert "A change it doesn't name needs no run here" in after, after[:200]


@needs_uv
def test_land_question_says_checks_passed(tmp_path, capsys) -> None:
    """308 R11: a change whose checks passed on the build as it stands has each check `passed`,
    shown so under them; with every checked change passed the question says they passed and run
    again as stacked, and `land` needs no `accept` first."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "passed")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    pre, _ = factory.landing._preflight(folder, tree)
    parts = factory.landing.land_parts(folder, pre, tree)
    assert parts["checks"] == [
        {"name": "It runs", "command": "true", "passed": True, "warning": None}
    ]
    shown = factory.landing.land_shown([{"change": folder.name, **parts}])
    assert "  - It runs: true (passed on the build as it stands)" in shown, shown
    asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
    assert "its acceptance checks passed as shown, and run again as stacked" in asked
    assert "run as shown, and again as stacked" not in asked
    mixed = factory.landing.land_question(
        [{"change": folder.name, **parts},
         _entry("002-b", checks=[{"name": "x", "command": "true", "passed": False}])],
        "main",
    )  # fmt: skip
    assert "its acceptance checks run as shown, and again as stacked" in mixed
    assert "accept" not in factory.landing._land_readiness(tree, folder, "person")["before"]


@needs_uv
@pytest.mark.parametrize("how", ["passed", "failed"])
def test_checks_passed_on_the_build_as_it_stands_are_no_signal(tmp_path, capsys, how) -> None:
    """308 D3: a change whose acceptance checks passed on the build as it stands carries no
    `acceptance checks to run` signal, so its batch may approve itself; checks not passed still
    signal, and the batch stays the person's."""
    root = _repo(tmp_path)
    checks = CHECKS if how == "passed" else CHECKS.replace("true", "false")
    tree, folder = _at_build(root, how, checks)
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    said = " | ".join(entry["signals"])
    if how == "passed":
        assert "acceptance checks to run" not in said and batch["clear"] is True, batch
        assert entry["checks"][0]["passed"] is True
    else:
        assert "acceptance checks to run: 1" in said and batch["clear"] is False, batch


@needs_uv
def test_an_auto_landing_with_passed_checks_commits_on_rerun(tmp_path, capsys) -> None:
    """308 D3, round 3: an `auto` landing whose checks passed on the build, its commit refused
    after ship stamped it, commits on its rerun as `by=auto`: the checks it passed before ship
    are no signal once the build's digest gives way to `HEAD`."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "retried")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    before = _git(tree, "rev-parse", "HEAD")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
    message = _git(tree, "log", "-1", "--format=%B")
    assert message.splitlines()[-1] == "Sdlc-Landed: by=auto signals=none", message


@needs_uv
def test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:
    """308 R12, round 5: shipped with its commit refused, then `accept` run on a `checks.md` that
    now fails: the latest attempt is `FAIL`, so the checks show unpassed and `auto` is refused."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "refailed")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    _hook(root, "hook says no")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[0] == 1
    _hook(root, None)
    (folder / "checks.md").write_text(CHECKS.replace("true", "false"), encoding="utf-8")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
    pre, _ = factory.landing._preflight(folder, tree)
    parts = factory.landing.land_parts(folder, pre, tree)
    assert parts["checks"] and not any(c["passed"] for c in parts["checks"]), parts["checks"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "acceptance checks to run: 1" in out["refusals"][0], out


@needs_uv
def test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:
    """308 R12, round 6: shipped with its commit refused, then `checks.md` edited and no `accept`
    run: the `PASS` ran on the build before the edit, so the checks show unpassed, the batch isn't
    `clear`, and `auto` is refused."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "reedited")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    _hook(root, "hook says no")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[0] == 1
    _hook(root, None)
    (folder / "checks.md").write_text(CHECKS.replace("true", "false"), encoding="utf-8")
    pre, _ = factory.landing._preflight(folder, tree)
    parts = factory.landing.land_parts(folder, pre, tree)
    assert parts["checks"] and not any(c["passed"] for c in parts["checks"]), parts["checks"]
    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False, batch
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "acceptance checks to run: 1" in out["refusals"][0], out
    assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B")


@needs_uv
def test_a_persons_rerun_after_a_refused_commit_asks_for_accept(tmp_path, capsys) -> None:
    """316: shipped with its commit refused, then `checks.md` edited: a person's rerun is refused
    asking for `accept`, as at `stage: test`, with nothing committed; once `accept` passes on the
    change as it stands, the rerun commits."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "rechecked")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    before = _git(tree, "rev-parse", "HEAD")
    _hook(root, "hook says no")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[0] == 1
    _hook(root, None)
    (folder / "checks.md").write_text(CHECKS.replace("true", "true || false"), encoding="utf-8")
    assert factory.landing._land_readiness(tree, folder, "person")["before"] == ["accept"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "run factory.py accept 001" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == before, "nothing committed"
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"


@needs_uv
def test_an_unvouched_pass_is_not_passed(tmp_path, capsys) -> None:
    """308 D3, round 3: a `PASS` in a `build/land-accept.md` the script didn't write marks no
    check `passed`, so the batch keeps its checks signal and isn't `clear`."""
    root = _repo(tmp_path)
    tree, folder = _at_build(root, "forged")
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    _staged(folder, "test")
    path = factory.accept_path(folder)
    path.write_text(path.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert entry["checks"][0]["passed"] is False, entry["checks"]
    assert "acceptance checks to run: 1" in " | ".join(entry["signals"]) and not batch["clear"]


@needs_uv
def test_gate_land_refuses_a_landing_record_it_didnt_write(tmp_path, capsys) -> None:
    """Seed 2026-12-08-20: `gate --land` beside a `build/land-1.gate.md` with no ledger line
    refuses, naming the record: the check never runs, and the record is left as it was."""
    root = _repo(tmp_path)
    marker = tmp_path / "ran"
    _config(root, f"[commands]\ncheck = {json.dumps(f'touch {marker.as_posix()}')}\n")
    tree = _ready(root, "forged", "forged's one")
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    out = _stack(root, tree, capsys)
    assert (out["state"], out["round"]) == ("stacked", 1), out
    record = factory.land_gate_path(_folder(tree), 1)
    _forge(record, "GATE", factory.landed_build(tree))
    forged = record.read_bytes()
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert code == 1, out
    assert "build/land-1.gate.md isn't a record the script wrote" in out["refusals"][0], out
    assert not marker.exists(), "the check never ran"
    assert record.read_bytes() == forged, "never appended to"
    record.unlink()
    assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0 and marker.exists()


@needs_uv
@pytest.mark.parametrize("how", ["failed", "held", "stale", "edited"])
def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:
    """308 R12: a `FAIL`, a held attempt, or a record on a build or a `checks.md` that changed
    since: the checks show unpassed, the question asks today's clause, and `land` must run
    `accept` first."""
    root = _repo(tmp_path)
    checks = {"failed": CHECKS.replace("true", "false"),
              "held": CHECKS.replace("true", "touch x")}.get(how, CHECKS)  # fmt: skip
    tree, folder = _at_build(root, how, checks)
    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    if how == "stale":
        (tree / "README.md").write_text("changed since\n", encoding="utf-8")
    elif how == "edited":
        (folder / "checks.md").write_text(CHECKS.replace("true", "true && true"), "utf-8")
    _staged(folder, "test")
    pre, _ = factory.landing._preflight(folder, tree)
    parts = factory.landing.land_parts(folder, pre, tree)
    assert parts["checks"] and not any(c["passed"] for c in parts["checks"])
    assert "passed on the build" not in factory.landing.land_shown([{"change": "x", **parts}])
    asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
    assert "its acceptance checks run as shown, and again as stacked" in asked
    assert "accept" in factory.landing._land_readiness(tree, folder, "person")["before"]


def _ledger_rows(tree: Path) -> list[dict]:
    common = Path(_git(tree, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    path = common / factory.run_records.RECORDS_LEDGER
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [json.loads(line) for line in lines]


@needs_uv
def test_accept_vouches_for_its_record_and_refuses_one_it_didnt_write(tmp_path, capsys) -> None:
    """199 R1, R7: `factory.py accept` puts each version of `build/land-accept.md` in the ledger
    before it writes it; a record it didn't write is refused, unchanged, its checks never run."""
    root = _repo(tmp_path)
    tree = _ready(root, "vouched", "vouched's one")
    folder = _folder(tree)
    marker = tmp_path / "ran"
    (folder / "checks.md").write_text(CHECKS.replace("true", f"touch {marker}"), encoding="utf-8")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0 and marker.is_file()
    record = folder / "build" / "land-accept.md"
    want = factory._record_digest(record.read_text(encoding="utf-8"))
    assert {"change": tree.name, "record": "build/land-accept.md", "sha256": want} in (
        _ledger_rows(tree)
    )
    marker.unlink()
    forged = record.read_text(encoding="utf-8").replace("Attempt 1", "Attempt 1 ")
    record.write_text(forged, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    assert (
        code == 1 and "build/land-accept.md isn't a record the script wrote" in (out["refusals"][0])
    ), out
    assert not marker.exists() and record.read_text(encoding="utf-8") == forged


@needs_uv
def test_a_record_forged_while_accept_ran_is_never_appended_to(tmp_path, capsys) -> None:
    """215, nit 2026-11-20-61: the earlier record is checked again after the checks ran, before it
    is read, as the gate's is: one rewritten while they ran is refused, left as it is, and gets no
    line in the ledger."""
    root = _repo(tmp_path)
    tree = _ready(root, "rewritten", "rewritten's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    record = folder / "build" / "land-accept.md"
    rows = _ledger_rows(tree)
    forged = "ACCEPT: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\n"
    source = tmp_path / "forged.md"
    source.write_text(forged, encoding="utf-8", newline="\n")
    (folder / "checks.md").write_text(CHECKS.replace("true", f"cp {source} {record}"), "utf-8")
    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    assert (
        code == 1 and "build/land-accept.md isn't a record the script wrote" in (out["refusals"][0])
    ), out
    assert "this attempt was not recorded" in out["refusals"][0]
    assert record.read_text(encoding="utf-8") == forged, "never appended to"
    assert _ledger_rows(tree) == rows, "nothing vouched"


@needs_uv
@pytest.mark.parametrize("record", ["accept", "round gate"])
def test_land_refuses_a_hand_written_record(tmp_path, capsys, record) -> None:
    """199 R3: a well-formed green `build/land-accept.md` with the right `Build:`, or a green
    `build/round-1.gate.md` on the round's build, written by hand: `land` refuses, naming it,
    before it commits anything."""
    root = _repo(tmp_path)
    tree = _ready(root, "forged", "forged's one")
    folder = _folder(tree)
    if record == "accept":
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        rel = "build/land-accept.md"
        _forge(folder / rel, "ACCEPT", factory.accept_build(tree, folder))
        assert factory.landing._accept_state(tree, folder) == "PASS", "it reads as green"
    else:
        rel = "build/round-1.gate.md"
        _forge(folder / rel, "GATE", factory.build_hash(tree))
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    assert f"{rel} isn't a record the script wrote" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head, "the branch is unmoved"
    assert "stage: test" in (folder / "intent.md").read_text(encoding="utf-8"), "nothing written"


@needs_uv
def test_factory_cases_writes_the_note_ship_reads_or_stops(tmp_path, capsys, monkeypatch) -> None:
    """103 R5, 156 R11: `factory.py cases` runs `sdlc.py run-cases` for one change and writes the
    `Skill evals:` line ship reads, as run-cases worded it, once: on a pass, a skip, and a failed
    case too, which exits 1, its note replaced by a rerun of the command."""
    root = _repo(tmp_path)
    tree = _ready(root, "cased", "cased's one")
    folder = _folder(tree)
    calls, reply = [], {}

    def fake(args: list[str], cwd: Path):
        calls.append(args)
        return reply["code"], reply["data"], json.dumps(reply["data"])

    monkeypatch.setattr(factory, "_sdlc", fake)
    rows = [{"case": "ship-basic", "score": 1.0}, {"case": "ship-risky", "score": 1.0}]
    reply.update(code=0, data={"run": ".sdlc/reports/cases-1", "cases": rows, "failed": [],
                               "passed": True, "note": "Skill evals: ran, 2 of 2"})  # fmt: skip
    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    assert code == 0 and calls == [["run-cases", tree.name]]
    findings = folder / "findings.md"
    assert findings.read_text(encoding="utf-8") == (
        factory.FINDINGS_HEAD + "\nSkill evals: ran, 2 of 2\n"
    ), "a missing file starts from the template's note"
    assert sdlc.findings_entries(folder)["cases"] == {"ran": True, "said": "2 of 2"}

    # A rerun replaces the line, in a findings.md that has findings, inside its note.
    findings.write_text(
        "# Findings\n\nFresh review: ran\nSkill evals: ran, 2 of 2\n\n## F1. [nit] [cost] A nit\n\n"
        "Evidence: a.py:1\nClass: style\nDisposition: minor\n",
        encoding="utf-8",
    )
    reply.update(code=0, data={"skipped": "plugin eval is unavailable: early access"})
    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    text = findings.read_text(encoding="utf-8")
    assert code == 0 and text.count("Skill evals:") == 1, text
    assert "Fresh review: ran\nSkill evals: skipped, plugin eval is unavailable" in text
    assert sdlc.findings_entries(folder)["cases"]["ran"] is False

    failed = "Skill evals: ran, 1 of 2; failed: ship-risky; run: .sdlc/reports/cases-2"
    reply.update(code=1, data={"run": ".sdlc/reports/cases-2", "cases": rows, "note": failed,
                               "failed": ["ship-risky"], "passed": False})  # fmt: skip
    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    assert code == 1 and out["failed"] == ["ship-risky"] and out["note"] == failed
    text = findings.read_text(encoding="utf-8")
    assert text.count("Skill evals:") == 1 and f"Fresh review: ran\n{failed}\n" in text, text
    assert sdlc.findings_entries(folder)["cases"]["ran"] is True
    reply["data"] = {**reply["data"], "note": failed.replace("1 of 2", "0 of 2")}
    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    text = findings.read_text(encoding="utf-8")
    assert code == 1 and text.count("Skill evals:") == 1 and "ran, 0 of 2" in text, text


@needs_uv
def test_factory_cases_skip_writes_why_and_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
    """156 R12: `cases --skip <why>` writes `Skill evals: skipped, <why>` and runs nothing; it
    refuses an empty why, and a change whose cases already ran."""
    root = _repo(tmp_path)
    tree = _ready(root, "skipped", "skipped's one")
    folder = _folder(tree)
    calls = []
    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd: calls.append(args) or (0, {}, ""))
    code, out = _run(capsys, factory.cmd_cases, tree, "001", skip="  ")
    assert code == 1 and "why" in out["refusals"][0] and not (folder / "findings.md").exists()
    code, out = _run(capsys, factory.cmd_cases, tree, "001", skip="declined at landing")
    assert (code, out["note"]) == (0, "Skill evals: skipped, declined at landing")
    assert sdlc.findings_entries(folder)["cases"] == {"ran": False, "why": "declined at landing"}
    assert calls == [], "a skip runs nothing"
    factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 1; run: r")
    code, out = _run(capsys, factory.cmd_cases, tree, "001", skip="declined at landing")
    assert code == 1 and "already ran" in out["refusals"][0], out
    assert "Skill evals: ran, 1 of 1" in (folder / "findings.md").read_text(encoding="utf-8")


def _a_failed_run(root: Path, name: str = "cases-2026-11-18-1") -> str:
    """A run of the skills' cases in the main checkout's reports, `ship-basic` failed twice."""
    run = root / ".sdlc" / "reports" / name
    run.mkdir(parents=True)
    graders = [{"name": "asks-the-question", "explanation": "pattern not found"}]
    record = {"scope": "change", "verdicts": {
        "ship-basic": {"result": "failed", "runs": [
            {"score": 0.5, "graders": graders, "trace": f"{run}/traces/ship-basic-1.jsonl"},
            {"score": 0.5, "graders": [*graders, {"name": "never-writes", "explanation": "1x"}],
             "trace": None}]},
        "ship-risky": {"result": "environment", "runs": []}}}  # fmt: skip
    (run / "scope.json").write_text(json.dumps(record), encoding="utf-8")
    return f".sdlc/reports/{name}"


@needs_uv
def test_a_failed_case_is_a_signal_not_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    """156 R13, R14, R15: a failed, environment or skipped case is a signal, with its graders and
    run, so `--by auto` can't land the change; the person's yes, which saw it (the question
    `land-check --asking` recorded, 632 R7), does. `land` never refuses a change whose cases ran
    with failures the question showed, or were skipped: only one where they didn't."""
    root = _repo(tmp_path)
    tree = _ready(root, "failing", "failing's one")
    folder = _folder(tree)
    _with_cases(monkeypatch, ["ship-basic", "ship-risky"])
    run = _a_failed_run(root)
    note = f"Skill evals: ran, 0 of 2; failed: ship-basic; environment: ship-risky; run: {run}"
    factory._note_line(folder, factory.CASES_RE, note)
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's question
    cfg, _ = factory.load_config(tree)
    signals, excluded = factory.landing.land_signals(folder, tree, "READY", cfg)
    assert excluded == []
    assert (f"skills' cases failed: ship-basic (asks-the-question, never-writes), trace in {run}"
            in signals), signals  # fmt: skip
    assert "skills' cases hit the environment: ship-risky" in signals
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [], asking=True)
    part = batch["batch"][0]["cases"]
    assert part == {"scope": ["ship-basic", "ship-risky"], "cap_usd": 5, "noted": True,
                    "failed": [{"case": "ship-basic",
                                "graders": ["asks-the-question", "never-writes"]}],
                    "environment": ["ship-risky"], "skipped": None, "run": run,
                    "inconclusive": False}  # fmt: skip
    assert "its failed or skipped skills' cases approved as shown" in batch["details"]
    assert (
        f"  - failed: ship-basic (asks-the-question, never-writes), trace in {run}/traces"
        in (batch["shown"])
    )
    assert factory.landing._land_readiness(tree, folder, "person")["before"] == []
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "skills' cases failed: ship-basic" in out["refusals"][0], out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out

    other = _ready(root, "skipping", "skipping's one")
    skipped = _folder(other)
    assert factory.landing._land_readiness(other, skipped, "person")["before"] == ["cases"]
    factory._note_line(skipped, factory.CASES_RE, "Skill evals: skipped, declined at landing")
    assert factory.landing._land_readiness(other, skipped, "person")["before"] == []
    signals, _ = factory.landing.land_signals(skipped, other, "READY", cfg)
    assert "skills' cases skipped: declined at landing" in signals
    # With no readable record, the note alone still names the failed case.
    factory._note_line(
        skipped,
        factory.CASES_RE,
        "Skill evals: ran, 1 of 2; failed: ship-basic; run: .sdlc/reports/gone",
    )
    signals, _ = factory.landing.land_signals(skipped, other, "READY", cfg)
    assert "skills' cases failed: ship-basic, trace in .sdlc/reports/gone" in signals, signals


@needs_uv
def test_accept_and_cases_record_their_landing_step(tmp_path, capsys, monkeypatch) -> None:
    """2026-11-18-39: before the landing's commit, `accept` records `checks` and `cases` records
    `cases` in `runs/land-step.md`, so the board's track shows them rather than the build's; after
    the commit (145 R26) it records `recheck`, its own step after the gate."""
    root = _repo(tmp_path)
    tree = _ready(root, "stepped", "stepped's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    reply = {"code": 0, "data": {"passed": True, "checks": [], "problems": []}}
    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **_: (reply["code"], reply["data"], ""))
    assert _land_step(folder) is None
    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS"), out
    step = _land_step(folder)
    assert (step["step"], step["round"], step["moves"]) == ("checks", None, 0), step
    assert "checks" in factory.run_records.LAND_STEPS and "cases" in factory.run_records.LAND_STEPS
    reply["data"] = {"skipped": "plugin eval is unavailable: early access"}
    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    assert code == 0 and _land_step(folder)["step"] == "cases"
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("stage: test", "stage: shipped"),
        encoding="utf-8",
    )
    reply["data"] = {"passed": True, "checks": [], "problems": []}
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    assert _land_step(folder)["step"] == "recheck", "145 R26: its own step after the gate"
    assert "recheck" in factory.run_records.LAND_STEPS


@needs_uv
def test_land_refuses_a_change_whose_checks_or_cases_havent_run(
    tmp_path, capsys, monkeypatch
) -> None:
    """103 R7, R12: `land` itself refuses, before writing anything, a change whose checks haven't
    passed on the build as it stands, or whose skills' cases haven't run; once they have, the
    person's yes lands it, and the commit says so."""
    root = _repo(tmp_path)
    tree = _ready(root, "checked", "checked's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")

    def refused(why: str) -> None:
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and why in out["refusals"][0], out
        intent = (folder / "intent.md").read_text(encoding="utf-8")
        assert "stage: test" in intent and "impact: minor" not in intent, "nothing written"
        assert _git(tree, "log", "-1", "--format=%s") == "init", "nothing committed"

    refused("factory.py accept 001")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    (tree / "README.md").write_text("checked's one, again\ntwo\nthree\n", encoding="utf-8")
    refused("factory.py accept 001")
    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0

    _with_cases(monkeypatch, ["ship-basic"])
    refused("factory.py cases 001")
    factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 1")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    body = _git(tree, "log", "-1", "--format=%B")
    assert "Sdlc-Landed: by=person" in body
    shown = _git(tree, "show", "--name-only", "--format=")
    assert f".sdlc/work/{tree.name}/build/land-accept.md" in shown, "the record lands with it"


OPEN_FINDING = (
    "# Findings\n\n## F1. [important] [correctness] A wrong count\n\nEvidence: a.py:1\n"
    "Class: logic\nDisposition: open\n"
)


@needs_uv
def test_a_landing_carries_drops_and_confirms_once(tmp_path, capsys) -> None:
    """103 R8: on the person's yes, land carries an undone item as a seed in the register, drops
    one the approver proposed dropping, confirms each assumed decision, all by line, before ship;
    when ship refuses after them, a rerun writes nothing twice."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(
        "# Notes\n\n- [ ] Page the list\n- [ ] Rename the flag\n", encoding="utf-8"
    )
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50? Going with 50.\n",
        encoding="utf-8",
    )
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n"
        "- UNDONE: Rename the flag → dropped: the flag went away in round 2\n",
        encoding="utf-8",
    )
    (folder / "findings.md").write_text(OPEN_FINDING, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "sdlc.py ship refused" in out["refusals"][0], out

    def written() -> tuple[str, str, list[dict]]:
        notes = (folder / "notes.md").read_text(encoding="utf-8")
        decisions = (folder / "decisions.md").read_text(encoding="utf-8")
        return notes, decisions, sdlc.inbox_entries(_held(tree))

    notes, decisions, entries = written()
    assert [(e["status"], e["title"]) for e in entries] == [("idea", "Page the list")]
    seed = entries[0]["id"]
    assert f"- [x] Page the list → seed: {seed}\n" in notes
    assert "- [x] Rename the flag → dropped: the flag went away in round 2\n" in notes
    assert "- [ ]" not in notes
    assert (
        "- [x] D1 (builder round 1, default): Page at 50? Going with 50. → decided: the assumed "
        "default, confirmed when landing\n"
    ) in decisions
    assert "notes.md" in " ".join(entries[0]["text"])

    (folder / "findings.md").write_text(
        OPEN_FINDING.replace("Disposition: open", "Disposition: fixed"), encoding="utf-8"
    )
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert written() == (notes, decisions, entries), "the rerun wrote nothing twice"
    body = _git(tree, "log", "-1", "--format=%B")
    assert f"Carried forward:\n- Page the list → {seed}\n" in body
    assert "Dropped:\n- Rename the flag: the flag went away in round 2\n" in body
    names = _git(tree, "show", "--name-only", "--format=").splitlines()
    assert f".sdlc/work/{tree.name}/entries.md" in names, "committed, held for close"
    assert ".sdlc/work/inbox.md" not in names, "134 R1: the register never rides the branch"


NOTES = (
    "# Notes\n\n- [ ] Page the drafts list. Fifty a page would match the\n"
    "  search results, which page at fifty.\n"
    "  Nobody asked yet.\n\nAfter the list.\n"
    "- [ ] Rename the flag\n  to what the docs call it\n"
    "```\n- [ ] an example, never an item\n```\n"
)
CARRIED = (
    "Page the drafts list. Fifty a page would match the search results, which page at fifty. "
    "Nobody asked yet."
)


@needs_uv
def test_a_carried_note_keeps_its_continuation_lines(tmp_path, capsys) -> None:
    """109 R11: a note's text runs on through its indented lines, joined with single spaces, in
    what land-check shows and in the seed it is carried as; the tick goes on its `- [ ]` line."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(NOTES, encoding="utf-8")
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n"
        "- UNDONE: Rename the flag → dropped: the docs moved on\n",
        encoding="utf-8",
    )
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    undone = batch["batch"][0]["undone"]
    assert [u["text"] for u in undone] == [CARRIED, "Rename the flag to what the docs call it"]
    assert "dropped" in undone[1], "a proposal on the note's first line still matches"
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    entry = next(e for e in sdlc.inbox_entries(_held(tree)) if e["status"] == "idea")
    assert CARRIED in " ".join(entry["text"]), entry
    notes = (folder / "notes.md").read_text(encoding="utf-8")
    assert f"- [x] Page the drafts list. Fifty a page would match the → seed: {entry['id']}\n" in (
        notes
    )
    assert "  search results, which page at fifty.\n  Nobody asked yet.\n" in notes
    assert "- [x] Rename the flag → dropped: the docs moved on\n  to what" in notes


def test_an_unproposed_seed_is_titled_from_its_first_sentence(tmp_path) -> None:
    """109 R12: with no proposal, a carried note's seed is titled by its first sentence, split as
    the landing commit splits a Problem; a note with no sentence end is its own title. A proposal
    matches a note by its first line or its full text."""
    assert factory.OPEN_NOTE_RE.pattern == sdlc.OPEN_ITEM_RE.pattern, "read as preflight reads"
    folder = tmp_path / "001-noted"
    folder.mkdir()
    (folder / "notes.md").write_text(NOTES, encoding="utf-8")
    pre = {"undone": {"items": [
        {"line": 3, "text": "Page the drafts list. Fifty a page would match the"},
        {"line": 8, "text": "Rename the flag"},
    ]}}  # fmt: skip
    parts = factory.landing.land_parts(folder, pre)["undone"]
    assert [p.get("seed") for p in parts] == [
        "Page the drafts list.",
        "Rename the flag to what the docs call it",
    ]
    assert [p["line"] for p in parts] == [3, 8], "ticked on its `- [ ]` line"
    (folder / "decision.md").write_text(
        f"DECISION: READY\n\n- UNDONE: {CARRIED} → seed: Page the drafts\n", encoding="utf-8"
    )
    assert factory.landing.land_parts(folder, pre)["undone"][0]["seed"] == "Page the drafts"


@needs_uv
def test_the_approver_proposes_dispositions_and_recovery(tmp_path, capsys) -> None:
    """103 R10: the approver is told the irreversible paths the diff touches, from the base
    branch's list, and asked for the RECOVER and UNDONE lines; an item it proposed nothing for is
    carried, never dropped; and a change with an irreversible path but no RECOVER stays out."""
    root = _repo(tmp_path)
    _config(root, '[review]\nirreversible = ["deploy/"]\n')
    tree = _ready(root, "deployed", "deployed's one")
    folder = _folder(tree)
    (tree / "deploy").mkdir()
    (tree / "deploy" / "run.sh").write_text("echo hi\n", encoding="utf-8")
    state = {"next": "approve", "round": 1, "exhausted": False}
    prompt, to, _ = factory._task(tree, folder, state, "approve", "builder", None)
    assert to == folder / "decision.md"
    assert "deploy/run.sh" in prompt and "- RECOVER:" in prompt and "- UNDONE:" in prompt
    approver = (ROOT / "plugins" / "factory" / "agents" / "approver.md").read_text(encoding="utf-8")
    assert "- UNDONE: <item text> → seed: <title>" in approver and "- RECOVER: <path" in approver

    pre = {"undone": {"items": [{"line": 3, "text": "Page the list"}]}}
    assert factory.landing.land_parts(folder, pre)["undone"] == [
        {"line": 3, "text": "Page the list", "seed": "Page the list"}
    ], "nothing proposed: carried as a seed titled by itself"

    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["batch"] == [] and "no How to recover for deploy/run.sh" in " ".join(
        batch["excluded"][0]["excluded"]
    )
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and out["refusals"][0].startswith("ship it by hand"), out
    assert _git(tree, "log", "-1", "--format=%s") == "config", "nothing committed"


STEPS = (
    "DECISION: READY\n\n- IMPACT: minor — x\n"
    "- RECOVER: deploy/: as the admin role, typed by the person:\n"
    "  1. Open the console.\n\n"
    "  2. Run `undo`.\n"
    "     It takes a minute.\n"
    "  3. Check the log.\n"
    "- RECOVER: secrets/:\n"
    "    1. Rotate the key.\n"
    "- RECOVER: db/: fix forward: drop it\n"
    "\nFine.\n"
)


def test_a_recover_item_keeps_the_steps_under_it(tmp_path) -> None:
    """242 (2026-12-04-3): an item's indented lines are part of it, in `recover`, the landing's
    preview and the commit's `How to recover:`, never its first line alone."""
    folder = tmp_path / ".sdlc" / "work" / "008-reopen-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        "---\nid: 008\n---\n\n# 008 — Reopen drafts\n\n## Problem\n\nIt can't.\n", encoding="utf-8"
    )
    (folder / "decision.md").write_text(STEPS, encoding="utf-8")
    recover = factory.landing.land_parts(folder, {})["recover"]
    assert recover == [
        "deploy/: as the admin role, typed by the person:\n  1. Open the console.\n"
        "  2. Run `undo`.\n     It takes a minute.\n  3. Check the log.",
        "secrets/:\n  1. Rotate the key.",
        "db/: fix forward: drop it",
    ]
    assert factory.landing.recover_unread(folder) == []
    message = factory.landing.land_message(tmp_path, folder, "person", False)
    assert (
        "How to recover:\n- deploy/: as the admin role, typed by the person:\n"
        "  1. Open the console.\n  2. Run `undo`.\n     It takes a minute.\n  3. Check the log.\n"
        "- secrets/:\n  1. Rotate the key.\n- db/: fix forward: drop it\n\n"
    ) in message
    shown = factory.landing.land_shown([_entry("008-reopen-drafts", recover=recover)])
    assert shown.endswith(
        "  How to recover:\n  - deploy/: as the admin role, typed by the person:\n"
        "    1. Open the console.\n    2. Run `undo`.\n       It takes a minute.\n"
        "    3. Check the log.\n  - secrets/:\n    1. Rotate the key.\n"
        "  - db/: fix forward: drop it"
    ), shown


def test_a_recover_subject_covers_the_paths_its_brace_list_or_glob_names() -> None:
    """242 (2026-11-23-1): a brace list and a glob with a note after it each cover the paths they
    name, as a plain comma list does; a subject whose brackets don't balance covers nothing."""
    L = factory.landing
    assert L.recover_subjects("skills/{intent,spec,plan}/SKILL.md") == [
        "skills/intent/SKILL.md", "skills/spec/SKILL.md", "skills/plan/SKILL.md"
    ]  # fmt: skip
    assert L.recover_subjects("`a/{b,c}/{d,e}.md`") == [
        "a/b/d.md",
        "a/b/e.md",
        "a/c/d.md",
        "a/c/e.md",
    ]
    assert L.recover_subjects("`agents/*.md` (builder, approver, …), b.md") == [
        "agents/*.md",
        "b.md",
    ]
    assert L.recover_subjects("a.md, `b.md`") == ["a.md", "b.md"]
    assert L.recover_subjects("skills/{intent,spec/SKILL.md") is None
    paths = ["skills/intent/SKILL.md", "skills/spec/SKILL.md", "skills/plan/SKILL.md",
             "agents/builder.md", "a.md", "b.md", "skills/ship/SKILL.md"]  # fmt: skip
    recover = [
        ("skills/{intent,spec,plan}/SKILL.md", "fix forward"),
        ("skills/*/SKILL.md (build, intent, …)", "fix forward"),
        ("agents/*.md (builder, approver)", "fix forward"),
        ("a.md, `b.md`", "fix forward"),
    ]
    assert L.unrecovered(paths, recover) == []
    assert L.unrecovered(paths, recover[:1] + recover[2:]) == ["skills/ship/SKILL.md"]
    assert L.covering_none(paths, [("skills/{a,b/SKILL.md", "x"), ("a.md", "y")]) == [
        "skills/{a,b/SKILL.md"
    ]


@needs_uv
def test_a_recover_item_the_script_cant_read_is_quoted(tmp_path, capsys) -> None:
    """242: a `- RECOVER:` line that doesn't read refuses the change quoting it, and a path left
    uncovered by a subject that covers nothing quotes that subject, beside every uncovered path."""
    root = _repo(tmp_path)
    _config(root, '[review]\nirreversible = ["deploy/"]\n')
    tree = _ready(root, "deployed", "deployed's one")
    folder = _folder(tree)
    (tree / "deploy").mkdir()
    for name in ("a.sh", "b.sh", "c.sh", "d.sh", "e.sh", "f.sh"):
        (tree / "deploy" / name).write_text("echo hi\n", encoding="utf-8")
    decision = (folder / "decision.md").read_text(encoding="utf-8")

    def excluded(lines: str) -> str:
        (folder / "decision.md").write_text(decision + lines, encoding="utf-8")
        _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert batch["batch"] == [], batch
        return " | ".join(batch["excluded"][0]["excluded"])

    said = excluded("- RECOVER: deploy/{a,b,c,d,e,f}.sh: fix forward: x\n- RECOVER: deploy/\n")
    assert "`- RECOVER: deploy/`" in said and "no How to recover" not in said, said
    said = excluded("- RECOVER: deploy/{a,b.sh: fix forward: x\n")
    assert "`- RECOVER: deploy/{a,b.sh:` covers none of the irreversible paths" in said, said
    assert "deploy/a.sh, deploy/b.sh, deploy/c.sh, deploy/d.sh, deploy/e.sh, deploy/f.sh" in said
    said = excluded("- RECOVER: deploy/{a,b,c,d,e}.sh: fix forward: x\n")
    assert said == "decision.md proposes no How to recover for deploy/f.sh: ship it by hand", said


@needs_uv
def test_a_recover_line_in_backticks_counts_as_written(tmp_path, capsys) -> None:
    """298 R1 (2026-12-07-16): a `- RECOVER:` line in one pair of backticks, either shape
    `WRAPPED_RE` takes, reads as the bare line; `land-check` keeps the change, and the commit's
    `How to recover:` holds the item without the wrapping backticks."""
    root = _repo(tmp_path)
    _config(root, '[review]\nirreversible = ["deploy/"]\n')
    tree = _ready(root, "deployed", "deployed's one")
    folder = _folder(tree)
    (tree / "deploy").mkdir()
    (tree / "deploy" / "run.sh").write_text("echo hi\n", encoding="utf-8")
    decision = (folder / "decision.md").read_text(encoding="utf-8")
    bare = "- RECOVER: deploy/: fix forward: run the old script"
    for line in (f"`{bare}`", "- `RECOVER: deploy/: fix forward: run the old script`"):
        (folder / "decision.md").write_text(f"{decision}{line}\n", encoding="utf-8")
        assert factory.landing.read_recover(folder) == (
            [("deploy/", "fix forward: run the old script")],
            [],
        ), line
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert [c["change"] for c in batch["batch"]] == [tree.name], batch
        assert batch["batch"][0]["recover"] == ["deploy/: fix forward: run the old script"]
        message = factory.landing.land_message(tree, folder, "person", False)
        assert "How to recover:\n- deploy/: fix forward: run the old script\n" in message


def test_a_wrapped_recover_line_ends_the_item_above_and_is_quoted_as_written(tmp_path) -> None:
    """298 R2: a wrapped `- RECOVER:` line under an item ends it, as a bare one does, and one that
    still doesn't read is quoted as the approver wrote it, backticks included."""
    folder = tmp_path / "001-wrapped"
    folder.mkdir()
    (folder / "decision.md").write_text(
        "DECISION: READY\n\n"
        "- RECOVER: deploy/: as the admin:\n"
        "  1. Open the console.\n"
        "  `- RECOVER: db/: fix forward: drop it`\n"
        "`- RECOVER: secrets/`\n",
        encoding="utf-8",
    )
    items, unread = factory.landing.read_recover(folder)
    assert items == [
        ("deploy/", "as the admin:\n  1. Open the console."),
        ("db/", "fix forward: drop it"),
    ], items
    assert unread == ["`- RECOVER: secrets/`"], unread


@pytest.mark.portable
def test_a_recover_subject_with_too_many_brace_paths_is_none() -> None:
    """298 R9 (2026-12-04-7): a subject's brace lists are expanded only up to
    `RECOVER_PATHS_MAX` paths; past it the subject is None, never a million-path list."""
    L = factory.landing
    assert L.RECOVER_PATHS_MAX == 256
    assert len(L.recover_subjects("a" + "{x,y}" * 8) or []) == 256
    assert L.recover_subjects("a" + "{x,y}" * 9) is None
    assert L.recover_subjects("a" + "{x,y}" * 20) is None
    # Counted across the subject's pieces: 128 and 256 paths are 384.
    assert L.recover_subjects("a" + "{x,y}" * 7 + ", b" + "{x,y}" * 8) is None


def test_the_approver_may_propose_a_preexisting_item_as_a_bug(tmp_path) -> None:
    """114 R17: a `pre-existing:` item may be proposed as a bug, its severity, paths and title
    read from the line; the prompt and the agent file both give the format."""
    folder = tmp_path / "001-noted"
    folder.mkdir()
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {PRE}\n- [ ] Page the list\n")
    (folder / "decision.md").write_text(f"DECISION: READY\n\n{BUG}")
    undone, _ = factory.landing.read_proposals(folder)
    title = "The second line is never read"
    assert undone[PRE] == ("bug", "med", ["README.md", "docs/a.md"], title)
    pre = {"undone": {"items": [{"line": 3, "text": PRE}, {"line": 4, "text": "Page the list"}]}}
    parts = factory.landing.land_parts(folder, pre)["undone"]
    assert parts[0]["bug"] == {"severity": "med", "paths": ["README.md", "docs/a.md"],
                               "title": "The second line is never read"}  # fmt: skip
    assert parts[0]["shown"] == (
        "filed as a bug, med: The second line is never read (README.md, docs/a.md)"
    )
    assert parts[1] == {"line": 4, "text": "Page the list", "seed": "Page the list"}
    assert factory.TICKED_RE.match(f"- [x] {PRE} → bug: 2026-11-18-3").group(2) == "bug"
    state = {"next": "approve", "round": 1, "exhausted": False}
    prompt, _, _ = factory._task(folder.parent, folder, state, "approve", "builder", None)
    assert "→ bug: <severity>: <path>[, <path>…]: <title>" in prompt
    approver = (ROOT / "plugins" / "factory" / "agents" / "approver.md").read_text(encoding="utf-8")
    assert "- UNDONE: <item text> → bug: <severity>: <path>[, <path>…]: <title>" in approver


WRAP_NOTE = "Rename the flag to what the docs call it, once the docs settle on a name"


@pytest.mark.parametrize(
    "item, wrapped",
    [
        (
            f"- UNDONE: {WRAP_NOTE} → seed: Rename the flag",
            f"- UNDONE: {WRAP_NOTE}\n  → seed: Rename the flag",
        ),
        (
            f"- UNDONE: {WRAP_NOTE} → dropped: the flag went away in round 2",
            "- UNDONE: Rename the flag to what the docs call it,\n"
            "    once the docs settle on a name → dropped: the flag went\n"
            "    away in round 2",
        ),
        (
            BUG.rstrip("\n"),
            f"- UNDONE: {PRE}\n  → bug: med: README.md,\n\n"
            "  docs/a.md: The second line is never read",
        ),
        (
            f"- UNDONE: {WRAP_NOTE} → seed: Rename the flag",
            f"`- UNDONE: {WRAP_NOTE} → seed: Rename the flag`",
        ),
    ],
    ids=["seed", "dropped", "bug", "backticked"],
)
def test_a_wrapped_undone_item_reads_as_its_one_line_twin(tmp_path, item, wrapped) -> None:
    """368 (2026-12-12-1): an `- UNDONE:` item wrapped onto indented lines, blank ones between them
    skipped, reads as the same item on one line: its text, joined with single spaces, and its
    disposition, a bug's severity, paths and title included; and a line in one pair of backticks
    reads as the bare one (`run_records.unwrapped()`)."""
    folder = tmp_path / "001-wrapped"
    folder.mkdir()
    decision = folder / "decision.md"
    decision.write_text(f"DECISION: READY\n\n{item}\n", encoding="utf-8")
    one_line = factory.landing.read_proposals(folder)
    assert one_line[0], "the one-line twin reads"
    decision.write_text(f"DECISION: READY\n\n{wrapped}\n", encoding="utf-8")
    assert factory.landing.read_proposals(folder) == one_line


NIT_READ = ("nit", ["README.md", "docs/a.md"], "Say what the flag is", "docs", "S", "med")


@pytest.mark.parametrize(
    "line",
    [
        NIT_LINE,
        f"- UNDONE: {NIT_NOTE}\n  → nit: README.md,\n    docs/a.md: Say what the flag is\n"
        "    {docs S med}",
        f"`{NIT_LINE}`",
        NIT_LINE.replace("README.md, docs/a.md", "`README.md`, `docs/a.md`"),
        NIT_LINE.replace("{docs S med}", "{ docs   S  med }"),
    ],
    ids=["one-line", "wrapped", "backticked", "backticked-paths", "spaced-weights"],
)
def test_read_proposals_reads_a_nit_in_every_shape(tmp_path, line) -> None:
    """371 R1: `→ nit: <path>[, …]: <title> {<theme> <cost> <value>}` reads as its paths, title
    and weights, the same on one line, wrapped, backticked, with backticked paths, or with extra
    spaces inside the braces."""
    folder = tmp_path / "001-nitted"
    folder.mkdir()
    (folder / "decision.md").write_text(f"DECISION: READY\n\n{line}\n", encoding="utf-8")
    undone, _ = factory.landing.read_proposals(folder)
    assert undone == {NIT_NOTE: NIT_READ}, undone


@pytest.mark.parametrize(
    "tail, title, why",
    [
        (": Say what the flag is {docs S med}", "Say what the flag is", "it names no path"),
        ("README.md: Say what the flag is", "Say what the flag is",
         "it has no {<theme> <cost> <value>}"),
        ("README.md: Say what the flag is {docs L med}", "Say what the flag is",
         "its cost L isn't S or M"),
        ("README.md: Say what the flag is {docs S high}", "Say what the flag is",
         "its value high isn't med or low"),
        ("Say what the flag is {docs S med}", factory.first_sentence(NIT_NOTE),
         "its paths and title don't read"),
        ("Tidy the log: say it once {docs S low}", "Tidy the log: say it once",
         "it names no path"),
        ("README.md:12: Say the flag {docs S med}", "README.md:12: Say the flag",
         "it names no path"),
        ("README.md and docs/a.md: Say the flag {docs S med}",
         "README.md and docs/a.md: Say the flag", "it names no path"),
        ("README.md (the intro): Say the flag {docs S med}",
         "README.md (the intro): Say the flag", "it names no path"),
    ],
    ids=["no-path", "no-weights", "cost", "value", "unsplit", "colon-title", "path-line",
         "prose-paths", "parenthesised-path"],
)  # fmt: skip
def test_a_nit_that_cant_be_filed_is_carried_as_a_seed(tmp_path, tail, title, why) -> None:
    """371 R2: a `→ nit:` with no path, no weights, a cost or value outside the rubric, or a tail
    that doesn't split is carried as a seed, titled by its title (else the note's first sentence),
    its `shown` line saying why, never a nit and never a refusal."""
    folder = tmp_path / "001-nitted"
    folder.mkdir()
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {NIT_NOTE}\n", encoding="utf-8")
    (folder / "decision.md").write_text(
        f"DECISION: READY\n\n- UNDONE: {NIT_NOTE} → nit: {tail}\n", encoding="utf-8"
    )
    pre = {"undone": {"items": [{"line": 3, "text": NIT_NOTE}]}}
    [part] = factory.landing.land_parts(folder, pre)["undone"]
    assert "nit" not in part and part["seed"] == title, part
    assert part["shown"] == f"seed: {title} (proposed as a nit, but {why})"
    assert factory.landing.bad_bugs([part], ["med"]) == []
    shown = factory.landing.land_shown([{**_entry("001-nitted"), "undone": [part]}])
    assert f"- {NIT_NOTE} → seed: {title} (proposed as a nit, but {why})" in shown, shown


@needs_uv
def test_land_check_shows_an_undone_nit_and_the_question_names_it(tmp_path, capsys) -> None:
    """371 R3: `land-check` gives a fileable `→ nit:` its `nit` and `shown` line, the batch's
    shown lists it under Undone notes, and the question names nits among the dispositions."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {NIT_NOTE}\n", encoding="utf-8")
    decision = folder / "decision.md"
    decision.write_text(decision.read_text(encoding="utf-8") + f"\n{NIT_LINE}\n", encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    [part] = entry["undone"]
    assert part["nit"] == {"theme": "docs", "paths": ["README.md", "docs/a.md"], "cost": "S",
                           "value": "med", "title": "Say what the flag is"}  # fmt: skip
    shown = "filed as a nit, [nit] Say what the flag is (docs, S, med; README.md, docs/a.md)"
    assert part["shown"] == shown
    assert f"  Undone notes:\n  - {NIT_NOTE} → {shown}" in batch["shown"], batch["shown"]
    assert "its undone notes carried, filed as nits or dropped as shown" in batch["details"]
    both = factory.landing.land_question(
        [_entry("001-a", undone=[part]),
         _entry("002-b", undone=[{"line": 1, "text": PRE, "bug": {}, "shown": "x"}])], "main",
    )  # fmt: skip
    assert "its undone notes carried, filed as bugs or nits, or dropped as shown" in both


def test_a_wrapped_undone_item_stops_at_the_next_item(tmp_path) -> None:
    """368: an item's continuation never takes the next `- UNDONE:` or `- RECOVER:` line, even one
    indented deeper, nor a line at the item's own indent; a `- RECOVER:` item stops at a wrapped
    `- UNDONE:` line, whose first line alone doesn't read; a backticked next item stops it too,
    and reads as the bare one."""
    folder = tmp_path / "001-wrapped"
    folder.mkdir()
    (folder / "decision.md").write_text(
        "DECISION: READY\n\n"
        "- UNDONE: Page the list\n"
        "  → seed: Paging\n"
        "  - UNDONE: Rename the flag → dropped: gone\n"
        "    - RECOVER: deploy/: fix forward: redeploy\n"
        "- UNDONE: Trim the docs\n"
        "  → dropped: done\n"
        "  `- UNDONE: Ship the docs → seed: Shipping`\n"
        "  - `RECOVER: secrets/: fix forward: rotate`\n"
        "Fine.\n"
        "- RECOVER: db/: as the admin:\n"
        "  1. Open the console.\n"
        "  - UNDONE: Sort the list\n"
        "    → seed: Sorting\n",
        encoding="utf-8",
    )
    undone, recover = factory.landing.read_proposals(folder)
    assert undone == {
        "Page the list": ("seed", "Paging"),
        "Rename the flag": ("dropped", "gone"),
        "Trim the docs": ("dropped", "done"),
        "Ship the docs": ("seed", "Shipping"),
        "Sort the list": ("seed", "Sorting"),
    }, undone
    assert recover == [
        ("deploy/", "fix forward: redeploy"),
        ("secrets/", "fix forward: rotate"),
        ("db/", "as the admin:\n  1. Open the console."),
    ], recover


@needs_uv
def test_land_check_shows_a_wrapped_undone_items_disposition(tmp_path, capsys) -> None:
    """368: `land-check` on a change whose `decision.md` wraps an undone item shows the approver's
    disposition, a drop here, never the seed it falls back to with no proposal read."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {WRAP_NOTE}\n", encoding="utf-8")
    decision = folder / "decision.md"
    decision.write_text(
        decision.read_text(encoding="utf-8")
        + "\n- UNDONE: Rename the flag to what the docs call it,\n"
        "  once the docs settle on a name\n"
        "  → dropped: the flag went away in round 2\n",
        encoding="utf-8",
    )
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["undone"][0].get("dropped") == "the flag went away in round 2", entry["undone"]
    assert "seed" not in entry["undone"][0], entry["undone"]


@needs_uv
def test_a_landing_files_each_approved_bug_once(tmp_path, capsys) -> None:
    """114 R18: land-check checks a bug's severity against the process doc's words, its paths and
    its item, leaving a bad one for ship; the person's yes files each approved bug once, with its
    `Severity:` and `Paths:`, ticks it `→ bug: <id>`, and the commit names it in no paragraph."""
    root = _repo(tmp_path)
    tree = _ready(root, "noted", "noted's one")
    folder = _folder(tree)
    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {PRE}\n- [ ] Page the list\n")
    decision = folder / "decision.md"
    head = "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n"
    for bad, why in (
        (BUG.replace("bug: med:", "bug: urgent:"), "urgent, not one of high, med, low"),
        (BUG.replace("med: README.md, docs/a.md:", "med: :"), "names no paths"),
        ("- UNDONE: Page the list → bug: med: README.md: Paging\n", "isn't a pre-existing: item"),
    ):  # fmt: skip
        decision.write_text(head + bad)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert batch["batch"] == [], batch
        said = " ".join(batch["excluded"][0]["excluded"])
        assert why in said and "ship it by hand" in said, said
    decision.write_text(head + BUG)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["undone"][0]["shown"].startswith("filed as a bug, med: The second line")
    assert "filed as bugs" in batch["details"]
    assert f"- {PRE} → filed as a bug, med: The second line" in batch["shown"], batch["shown"]

    (folder / "findings.md").write_text(OPEN_FINDING, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "sdlc.py ship refused" in out["refusals"][0], out
    bugs, problems = sdlc.bug_entries(_held(tree))
    assert problems == [] and len(bugs) == 1
    [bug] = bugs
    assert (bug["title"], bug["severity"], bug["paths"]) == (
        "The second line is never read",
        "med",
        ["README.md", "docs/a.md"],
    )
    assert bug["introduced_by"] is None, "an escape is confirmed, never assumed here"
    assert bug["text"].startswith(f"Found by the review of {tree.name}. {PRE}")
    notes = (folder / "notes.md").read_text(encoding="utf-8")
    assert f"- [x] {PRE} → bug: {bug['id']}\n" in notes
    register = (folder / factory.landing.ENTRIES).read_text(encoding="utf-8")

    (folder / "findings.md").write_text(
        OPEN_FINDING.replace("Disposition: open", "Disposition: fixed"), encoding="utf-8"
    )
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert (folder / factory.landing.ENTRIES).read_text(encoding="utf-8") == register, (
        "a rerun files nothing twice"
    )
    body = _git(tree, "log", "-1", "--format=%B")
    assert "Carried forward:\n- Page the list →" in body
    assert "second line" not in body, "a bug is in neither Carried forward nor Dropped"


# ---------------------------------------------------------------- 313: a host's own skills' cases


def _with_parts(monkeypatch, parts: dict[str, dict]) -> None:
    """`sdlc.py` as it is, but for `preflight`'s cases part, given per change by its slug: a host's
    `[cases]` whose `scope` printed a cap, or failed to read."""
    real = factory._sdlc

    def fake(args: list[str], cwd: Path, **kw):
        code, data, out = real(args, cwd, **kw)
        if args[0] == "preflight" and data is not None:
            data["cases"] = next(p for slug, p in parts.items() if args[1].endswith(slug))
        return code, data, out

    monkeypatch.setattr(factory, "_sdlc", fake)


@needs_uv
def test_a_hosts_cases_show_its_cap_and_an_unread_scope_is_due(
    tmp_path, capsys, monkeypatch
) -> None:
    """313 R16: a host's change shows the cap its `scope` printed, never the plugin's $5; one
    whose `scope` failed to read is due its cases step, a signal, and never lands by `auto`."""
    root = _repo(tmp_path)
    capped = _ready(root, "capped", "capped's one")
    unread = _ready(root, "unread", "unread's one")
    _with_parts(monkeypatch, {
        "capped": {"available": True, "source": "host", "skills": ["drafts"],
                   "scope": ["reopen-drafts"], "cases": {}, "cap_usd": 2},
        "unread": {"available": True, "source": "host", "scope": [], "unread": "exit 1"},
    })  # fmt: skip
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    by = {c["change"]: c for c in batch["batch"]}
    assert by[capped.name]["cases"]["cap_usd"] == 2
    assert "Skills' cases (at most $2, to run after your yes): reopen-drafts" in batch["shown"]
    assert by[unread.name]["cases"]["unread"] == "exit 1"
    assert "skills' cases' scope unread: exit 1" in by[unread.name]["signals"]
    # 313 F6: an unread scope's cap is unknown, shown so, and left out of the question's total.
    assert by[unread.name]["cases"]["cap_usd"] is None
    assert "Skills' cases (cap unknown: scope unread, to run after your yes): " in batch["shown"]
    assert "(at most $2, not counting an unread scope's unknown cap)" in batch["details"]
    assert factory.landing._land_readiness(unread, _folder(unread), "person")["before"] == ["cases"]
    code, out = _run(capsys, factory.landing.cmd_land, unread, "002", "auto")
    assert code == 1 and "the gate is the person's" in out["refusals"][0], out


def test_the_questions_ceiling_sums_each_changes_cap() -> None:
    """313 R16: two changes capped at $2 and $3 are at most $5 between them, still to run (632
    R8) or noted."""
    for noted, said in ((False, "run after your yes"), (True, "run as shown")):
        asked = factory.landing.land_question(
            [_entry("001-a", cases={"scope": ["a"], "cap_usd": 2, "noted": noted}),
             _entry("002-b", cases={"scope": ["b"], "cap_usd": 3, "noted": noted})], "main",
        )  # fmt: skip
        assert f"its skills' cases {said} (at most $5)" in asked, asked


def test_the_question_says_cases_not_yet_run_run_after_the_yes() -> None:
    """632 R8: a change whose cases are due and not `noted` puts one clause in the full terms
    (`CASES_AFTER_SAID`), saying they run after the yes, at most the cap of the cases still to
    run, and that a change whose cases don't pass is left out, the rest landing; the short form's
    `⚠` line says the same; its `Skills' cases` line says `to run after your yes`. Noted cases are
    shown as before, and their caps leave both totals."""
    torun = _entry("001-a", cases={"scope": ["a"], "cap_usd": 3, "noted": False}, signals=[])
    failed = {"scope": ["b"], "cap_usd": 2, "noted": True, "failed": [{"case": "b", "graders": []}]}
    noted = _entry("002-b", signals=[], cases=failed)
    asked = factory.landing.land_question([torun, noted], "main")
    clause = factory.landing.CASES_AFTER_SAID.format(ceiling="3", unknown="")
    assert f", {clause}, " in asked, asked
    for words in ("after your yes", "at most $3", "fail, hit the environment, are inconclusive or "
                  "are skipped", "left out of the train", "the rest landed"):  # fmt: skip
        assert words in clause, words
    assert "its skills' cases run as shown" not in asked, "one clause for the cases"
    assert "its failed or skipped skills' cases approved as shown" in asked, "the noted keep theirs"
    _, eye = factory.landing.land_short([torun, noted], "main")
    paid = [line for line in eye if line.startswith("A paid run")]
    assert paid == [factory.landing.CASES_AFTER_SHORT.format(ceiling="3", unknown="")], eye
    assert "after your yes" in paid[0] and "left out of the train" in paid[0], paid
    shown = factory.landing.land_shown([torun, noted])
    assert "  Skills' cases (at most $3, to run after your yes): a\n" in shown, shown
    assert "  Skills' cases (at most $2): b\n" in shown, shown
    unread = _entry("003-c", cases={"scope": [], "cap_usd": None, "unread": "exit 1"})
    assert "  Skills' cases (cap unknown: scope unread, to run after your yes): " in (
        factory.landing.land_shown([unread])
    )
    assert "(at most $0, not counting an unread scope's unknown cap)" in (
        factory.landing.land_question([unread], "main")
    )


def test_the_question_is_todays_when_every_changes_cases_are_noted() -> None:
    """632 R8: with every change's cases `noted`, the question, its short form and the blocks are
    word for word what they were: run as shown, at most every change's cap."""
    noted = [
        _entry("001-a", cases={"scope": ["a"], "cap_usd": 2, "noted": True}, signals=[]),
        _entry("002-b", cases={"scope": ["b"], "cap_usd": 3, "noted": True}, signals=[]),
    ]
    asked = factory.landing.land_question(noted, "main")
    assert "give, its skills' cases run as shown (at most $5), committed" in asked, asked
    assert "after your yes" not in asked
    _, eye = factory.landing.land_short(noted, "main")
    assert eye == ["A paid run: the skills' cases run, at most $5."], eye
    assert "to run after your yes" not in factory.landing.land_shown(noted)


@needs_uv
def test_a_change_with_cases_still_to_run_is_never_clear(tmp_path, capsys, monkeypatch) -> None:
    """632 R9: a change whose cases are due and not `noted` has the `cases` signal, so the batch
    isn't clear and neither `--by auto` nor autopilot lands it."""
    root = _repo(tmp_path)
    _ready(root, "cased", "cased's one")
    _with_cases(monkeypatch, ["ship-basic"])
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = batch["batch"][0]
    assert entry["cases"]["noted"] is False and "cases" in entry["signal_kinds"], entry
    assert batch["clear"] is False
    assert "to run after your yes" in batch["shown"], batch["shown"]


def test_a_hosts_run_record_without_verdicts_lists_the_notes_failures(tmp_path: Path) -> None:
    """313 R17: a host run's `scope.json` holds no verdicts: its failed cases are the note's,
    with no graders, never an exception."""
    run = tmp_path / ".sdlc" / "reports" / "cases-2026-12-08-1"
    run.mkdir(parents=True)
    record = {"scope": "change", "source": "host", "cases": ["reopen-drafts"], "cap_usd": 2}
    (run / "scope.json").write_text(json.dumps(record), encoding="utf-8")
    note = {"failed": ["reopen-drafts"], "run": ".sdlc/reports/cases-2026-12-08-1"}
    assert factory.landing._case_failures(tmp_path, note) == [
        {"case": "reopen-drafts", "graders": []}
    ]


def test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown(tmp_path: Path) -> None:
    """313: a host's run that exited 1 with no case failed is `inconclusive` in its `scope.json`;
    the note alone (`ran, 1 of 2`) reads as a pass, so the landing reads the record: the change's
    cases show it with the run, its signals name it, and the question approves it as shown."""
    root = tmp_path / "host"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    rel = ".sdlc/reports/cases-2026-12-08-1"
    (root / rel).mkdir(parents=True)
    record = {"scope": "change", "source": "host", "cases": ["a", "b"], "inconclusive": True}
    (root / rel / "scope.json").write_text(json.dumps(record), encoding="utf-8")
    folder = root / ".sdlc" / "work" / "001-a"
    folder.mkdir(parents=True)
    factory._note_line(folder, factory.CASES_RE, f"Skill evals: ran, 1 of 2; run: {rel}")
    part = factory.landing._cases_part(root, folder, {"scope": ["a", "b"], "cap_usd": 2})
    assert part["inconclusive"] is True and part["failed"] == []
    assert f"skills' cases inconclusive: no case failed, run in {rel}" in (
        factory.landing._cases_signals(part)
    )
    shown = factory.landing.land_shown([_entry("001-a", cases=part)])
    assert f"  - inconclusive: no case failed, run in {rel}" in shown
    asked = factory.landing.land_question([_entry("001-a", cases=part)], "main")
    assert "its failed, inconclusive or skipped skills' cases approved as shown" in asked
    # 313 F3: a note's `run:` leading outside `.sdlc/reports/` reads no record.
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "elsewhere" / "scope.json").write_text(json.dumps(record), encoding="utf-8")
    factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 2; run: ../elsewhere")
    outside = factory.landing._cases_part(root, folder, {"scope": ["a", "b"], "cap_usd": 2})
    assert outside["inconclusive"] is False
    factory._note_line(folder, factory.CASES_RE, f"Skill evals: ran, 1 of 2; run: {rel}")
    (root / rel / "scope.json").write_text(json.dumps({"scope": "change"}), encoding="utf-8")
    plain = factory.landing._cases_part(root, folder, {"scope": ["a"], "cap_usd": 2})
    assert plain["inconclusive"] is False
    assert "approved as shown" not in factory.landing.land_question(
        [_entry("001-a", cases=plain)], "main"
    )


def test_an_unread_scope_is_shown_before_the_yes() -> None:
    """313: the person reads why a host's scope didn't read under the change's cases."""
    cases = {"scope": [], "cap_usd": 5, "unread": "exit 1", "failed": [], "environment": [],
             "skipped": None, "run": None}  # fmt: skip
    shown = factory.landing.land_shown([_entry("001-a", cases=cases)])
    assert "Skills' cases (at most $5, to run after your yes)" in shown
    assert "  - scope unread: exit 1" in shown


# ---------------------------------------------------------------- the host's landing probe (365)


def _probe_main(root: Path, toml: str) -> None:
    """Commit `toml` as the base branch's `.sdlc/factory.toml`, from the main checkout."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(toml, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "factory.toml")


def test_the_probe_is_the_base_branchs_alone(tmp_path) -> None:
    """365 R1: `[land] probe` is read from the base branch alone, unset by default; a change that
    sets or edits its own is never read."""
    root = _repo(tmp_path)
    assert factory.load_config(root)[0]["land"]["probe"] is None, "unset by default"
    _git(root, "checkout", "-q", "-b", "change")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "factory.toml").write_text('[land]\nprobe = "sh mine.sh"\n', "utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a change sets its own probe")
    assert factory.load_config(root)[0]["land"]["probe"] is None, "never the change's own"
    _git(root, "checkout", "-q", "main")
    _probe_main(root, '[land]\nprobe = "sh probe.sh {checkout}"\n')
    _git(root, "checkout", "-q", "change")
    _git(root, "merge", "-q", "-X", "ours", "main", "-m", "edit it")
    (root / ".sdlc" / "factory.toml").write_text('[land]\nprobe = "true {checkout}"\n', "utf-8")
    _git(root, "commit", "-q", "-am", "a change edits the base branch's probe")
    assert factory.load_config(root)[0]["land"]["probe"] == "sh probe.sh {checkout}"


@pytest.mark.parametrize("bad", ["3", '""', '"   "', "true", '["sh"]'])
def test_a_probe_that_isnt_a_command_warns_and_runs_nothing(tmp_path, bad) -> None:
    """365 R1: a non-string or blank `probe` is a warning, and counts as unset."""
    root = _repo(tmp_path)
    _probe_main(root, f"[land]\nprobe = {bad}\n")
    cfg, warnings = factory.load_config(root)
    assert cfg["land"]["probe"] is None, bad
    assert any("land.probe" in w for w in warnings), (bad, warnings)


# What a probe script on the base branch says: its first argument must be the change's checkout.
PROBE_SH = (
    'test "$#" -eq 1 && test -d "$1" || { echo "SDLC-PROBE: refuse: bad args $#"; exit 0; }\n'
    'echo "SDLC-PROBE: refuse: base says no to $1"\n'
)


def _probed(tmp_path: Path, name: str = "change tree") -> tuple[Path, Path]:
    """A main checkout whose base branch holds `probe.sh`, and a worktree for branch `change`
    at a path holding a space, with one commit of its own."""
    root = _repo(tmp_path)
    (root / "probe.sh").write_text(PROBE_SH, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "probe")
    tree = root / ".claude" / "worktrees" / name
    _git(root, "worktree", "add", "-q", "-b", "change", str(tree))
    (tree / "README.md").write_text("changed\n", encoding="utf-8", newline="\n")
    _git(tree, "commit", "-q", "-am", "change")
    return root, tree


@pytest.mark.portable
@pytest.mark.parametrize(
    "stdout, want",
    [
        ("SDLC-PROBE: pass\n", None),
        ("noise\nSDLC-PROBE: pass\n\n\n", None),
        ("SDLC-PROBE: pass\r\n\r\n", None),
        ("SDLC-PROBE: refuse: table empty\n", ("refused", '"table empty"')),
        ("x\r\nSDLC-PROBE: refuse: table empty  \r\n", ("refused", '"table empty"')),
        ("SDLC-PROBE: refuse: " + "y" * 300 + "\n", ("refused", '"' + "y" * 200 + '"')),
    ],
)
def test_the_probe_answer_is_read_from_its_last_line(stdout, want) -> None:
    """365 R5: an exit 0 is read from its last non-empty stdout line: `pass` is no signal, a
    refusal is the host's reason, quoted and cut to 200 characters."""
    assert factory.landing.probe_answer(0, stdout, "") == want


@pytest.mark.portable
@pytest.mark.parametrize(
    "code, stdout, stderr, said",
    [
        (3, "SDLC-PROBE: pass\n", "", 'exit 3, the probe said: "SDLC-PROBE: pass"'),
        (1, "out\n", "boom\n", 'exit 1, the probe said: "boom"'),
        (2, "", "", "exit 2"),
        (0, "", "", "printed nothing"),
        (0, "all good\n", "", '"all good"'),
        (0, "SDLC-PROBE: refuse:\n", "", '"SDLC-PROBE: refuse:"'),
        (0, "SDLC-PROBE: refuse:   \n", "", "SDLC-PROBE: refuse:"),
        (0, "SDLC-PROBE: maybe\n", "", '"SDLC-PROBE: maybe"'),
    ],
)
def test_a_probe_answer_that_doesnt_read_is_unread(code, stdout, stderr, said) -> None:
    """365 R6: a non-zero exit, no line, or a last line that is neither answer (a refusal with an
    empty reason among them) is `unread`, with why, never a pass."""
    got = factory.landing.probe_answer(code, stdout, stderr)
    assert got is not None and got[0] == "unread" and said in got[1], got


def test_the_probe_runs_the_base_branchs_script(tmp_path) -> None:
    """365 R3, R4: the probe runs from the base branch's tree, so a change that edits the script
    it names still gets the base branch's answer, and a worktree path holding a space reaches it
    as one argument."""
    root, tree = _probed(tmp_path)
    (tree / "probe.sh").write_text('echo "SDLC-PROBE: pass"\n', encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "the change passes itself")
    got = factory.landing.run_probe(tree, "sh probe.sh {checkout}")
    assert got == ("refused", json.dumps(f"base says no to {tree.resolve().as_posix()}")), got


def test_the_probe_gets_the_merge_base(tmp_path) -> None:
    """365 R4: `{base}` is the merge base of the change's branch and the base branch."""
    root, tree = _probed(tmp_path)
    fork = _git(tree, "merge-base", "main", "HEAD")
    got = factory.landing.run_probe(tree, 'echo "SDLC-PROBE: refuse: at {base}" # {checkout}')
    assert got == ("refused", json.dumps(f"at {fork}")), got


def test_the_probe_runs_the_base_branchs_tip_given_the_fork(tmp_path) -> None:
    """365 R3, R4: the base branch moved after the change forked: the probe runs the tip's
    script, while `{base}` is still the fork, never the tip."""
    root, tree = _probed(tmp_path)
    fork = _git(tree, "merge-base", "main", "HEAD")
    (root / "probe.sh").write_text(
        'echo "SDLC-PROBE: refuse: tip, given $2"\n', encoding="utf-8", newline="\n"
    )
    _git(root, "commit", "-q", "-am", "the base branch's probe moves on")
    tip = _git(root, "rev-parse", "main")
    assert tip != fork
    got = factory.landing.run_probe(tree, "sh probe.sh {checkout} {base}")
    assert got == ("refused", json.dumps(f"tip, given {fork}")), got


def test_a_change_naming_its_own_base_still_gets_the_base_branchs_probe(tmp_path) -> None:
    """365 R3 (round 1, C1, C4): a change whose own `.sdlc/config.toml` names its own branch as
    `[git] base`, and which edits the probe's script, still gets the answer of the base branch
    the main checkout names."""
    root, tree = _probed(tmp_path)
    (tree / ".sdlc").mkdir()
    (tree / ".sdlc" / "config.toml").write_text(
        '[git]\nbase = "change"\n', encoding="utf-8", newline="\n"
    )
    (tree / "probe.sh").write_text('echo "SDLC-PROBE: pass"\n', encoding="utf-8", newline="\n")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "the change names itself the base and passes itself")
    got = factory.landing.run_probe(tree, "sh probe.sh {checkout}")
    assert got == ("refused", json.dumps(f"base says no to {tree.resolve().as_posix()}")), got


def test_a_probe_with_no_checkout_starts_nothing(tmp_path) -> None:
    """365 R4: a probe naming no `{checkout}` runs nothing and is unread, saying so."""
    root, tree = _probed(tmp_path)
    log = tmp_path / "ran.log"
    got = factory.landing.run_probe(tree, f"echo ran >> {log.as_posix()}")
    assert got == ("unread", "the base branch's [land] probe names no {checkout}"), got
    assert not log.exists(), "nothing ran"


@pytest.mark.parametrize("answer", ["pass", "refuse", "exit", "timeout"])
def test_the_probe_leaves_no_tree_and_writes_no_checkout(tmp_path, monkeypatch, answer) -> None:
    """365 R3: after a pass, a refusal, a non-zero exit and a timeout, no `sdlc-cases-*` tree is
    left, and neither checkout's status nor the worktree list has changed."""
    root, tree = _probed(tmp_path)
    temp = tmp_path / "temp"
    temp.mkdir()
    monkeypatch.setattr(factory.landing.tempfile, "tempdir", str(temp))
    # Only the probe that must run out has its limit cut (670 R20).
    monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 0.2 if answer == "timeout" else 1)
    command = {
        "pass": 'echo "SDLC-PROBE: pass" # {checkout}',
        "refuse": "sh probe.sh {checkout}",
        "exit": "touch made-here; exit 4 # {checkout}",
        "timeout": "sleep 20 # {checkout}",
    }[answer]
    before = [_git(root, "status", "--porcelain"), _git(tree, "status", "--porcelain"),
              _git(root, "worktree", "list", "--porcelain")]  # fmt: skip
    got = factory.landing.run_probe(tree, command)
    assert (got is None) == (answer == "pass"), got
    assert list(temp.iterdir()) == [], "the base tree is removed"
    assert before == [_git(root, "status", "--porcelain"), _git(tree, "status", "--porcelain"),
                      _git(root, "worktree", "list", "--porcelain")]  # fmt: skip


def test_a_probe_that_cant_run_or_find_its_base_is_unread(tmp_path, monkeypatch) -> None:
    """365 R6: an `OSError` starting it, a base tree git couldn't check out, and no merge base
    are each unread, with why, never a pass."""
    root, tree = _probed(tmp_path)
    command = 'echo "SDLC-PROBE: pass" # {checkout}'

    def no_sh(command):
        raise OSError("no sh on PATH")

    with monkeypatch.context() as m:
        m.setattr(factory, "_sh", no_sh)
        assert factory.landing.run_probe(tree, command) == ("unread", "didn't run: no sh on PATH")
    with monkeypatch.context() as m:
        m.setattr(factory.landing, "_git_env", lambda *a, **k: None)
        got = factory.landing.run_probe(tree, command)
        assert got[0] == "unread" and "couldn't check out the base branch at" in got[1], got
    _git(tree, "checkout", "-q", "--orphan", "lone")
    _git(tree, "commit", "-q", "-m", "no shared history")
    got = factory.landing.run_probe(tree, command)
    assert got == ("unread", "no merge base with 'main'"), got


def test_a_timed_out_probe_takes_its_children_with_it(tmp_path, monkeypatch) -> None:
    """365 R6: a probe that times out is unread, and is killed with everything it started, a
    grandchild holding its stdout included."""
    import time

    root, tree = _probed(tmp_path)
    pid_file = tmp_path / "grandchild.pid"
    monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 2)
    got = factory.landing.run_probe(
        tree, f"sleep 30 & echo $! > {pid_file.as_posix()}; wait # {{checkout}}"
    )
    assert got == ("unread", "timed out after 2s"), got
    pid = int(pid_file.read_text(encoding="utf-8"))

    def alive() -> bool:
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        return True

    deadline = time.monotonic() + 5
    while alive() and time.monotonic() < deadline:
        time.sleep(0.05)
    assert not alive(), f"grandchild {pid} outlived its probe"


def test_the_probe_gets_no_loop_marker(tmp_path, monkeypatch) -> None:
    """365 R11: the probe gets `child_env()`, so neither loop's marker reaches it, and an empty
    stdin, even when this process's own stdin holds text."""
    root, tree = _probed(tmp_path)
    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "1")
    monkeypatch.setenv(factory.train.TRAIN_RUN_ENV, "1")
    out, read = tmp_path / "env.txt", tmp_path / "stdin.txt"
    r, w = os.pipe()
    os.write(w, b"the person's own input\n")
    os.close(w)
    saved = os.dup(0)
    os.dup2(r, 0)
    try:
        got = factory.landing.run_probe(
            tree,
            f"env > {out.as_posix()}; cat > {read.as_posix()}; "
            'echo "SDLC-PROBE: pass" # {checkout}',
        )
    finally:
        os.dup2(saved, 0)
        os.close(saved)
        os.close(r)
    assert got is None, got
    names = {ln.split("=", 1)[0] for ln in out.read_text(encoding="utf-8").splitlines()}
    assert factory.AUTOPILOT_RUN_ENV not in names and factory.train.TRAIN_RUN_ENV not in names
    assert read.read_text(encoding="utf-8") == "", "nothing of this process's stdin reaches it"


def test_a_probe_printing_bytes_that_arent_utf8_is_still_read(tmp_path) -> None:
    """365 R11: the probe's output is read with `errors="replace"`, so a line that isn't UTF-8
    never crashes `land-check`, and its last line is still read."""
    root, tree = _probed(tmp_path)
    got = factory.landing.run_probe(
        tree, "printf '\\377\\376 junk\\n'; echo 'SDLC-PROBE: refuse: odd bytes' # {checkout}"
    )
    assert got == ("refused", '"odd bytes"'), got
    got = factory.landing.run_probe(tree, "printf 'x\\377\\n' # {checkout}")
    assert got[0] == "unread" and "\ufffd" in got[1], got


# A probe that refuses a change whose checkout path names `refused`, and passes the rest, logging
# each checkout it was given to `$PROBE_LOG`.
SPLIT_PROBE = (
    'echo {checkout} >> "$PROBE_LOG"; case {checkout} in *refused*) '
    'echo "SDLC-PROBE: refuse: table empty";; *) echo "SDLC-PROBE: pass";; esac'
)


@needs_uv
def test_an_unset_probe_runs_nothing_and_land_check_reads_as_before(
    tmp_path, capsys, monkeypatch
) -> None:
    """365 R2: with no `[land] probe`, no probe runs and `land-check` carries no `probe` key or
    kind; a probe that passes leaves its output exactly as it was unset."""
    root = _repo(tmp_path)
    _ready(root, "plain", "plain's one")
    _probe_main(root, "[land]\nbatch = 5\n")

    def never(*a, **k):
        raise AssertionError("no probe runs with the key unset")

    with monkeypatch.context() as m:
        m.setattr(factory.landing, "run_probe", never)
        _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = unset["batch"][0]
    assert "probe" not in entry and "probe" not in entry["signal_kinds"], entry
    # 510 R4, R6: `changed` and `preview` beside `shown`.
    assert sorted(unset) == ["auto", "batch", "changed", "clear", "details", "excluded", "limit",
                             "over_limit", "preview", "question", "shown", "typed",
                             "warnings"]  # fmt: skip
    monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
    _probe_main(root, f"[land]\nbatch = 5\nprobe = '{SPLIT_PROBE}'\n")
    _, passed = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert (tmp_path / "probe.log").is_file(), "the probe ran"
    assert passed == unset


@needs_uv
def test_land_check_probes_each_change_once_with_its_own_checkout(
    tmp_path, capsys, monkeypatch
) -> None:
    """365 R7: `land-check` over two changes runs the probe twice, each given its own
    `{checkout}`."""
    root = _repo(tmp_path)
    one, two = _ready(root, "one", "one's"), _ready(root, "two", "two's")
    log = tmp_path / "probe.log"
    monkeypatch.setenv("PROBE_LOG", str(log))
    _probe_main(root, f"[land]\nprobe = '{SPLIT_PROBE}'\n")
    _run(capsys, factory.landing.cmd_land_check, root, [])
    got = log.read_text(encoding="utf-8").splitlines()
    assert sorted(got) == sorted(t.resolve().as_posix() for t in (one, two)), got


@needs_uv
def test_a_probe_refusal_is_a_signal_only(tmp_path, capsys, monkeypatch) -> None:
    """365 R5, R8: a refused change stays in the batch, in its place, with a `probe` signal in
    the host's words; nothing is excluded or over the limit, and the batch is never clear."""
    root = _repo(tmp_path)
    _ready(root, "refused", "refused's")
    _ready(root, "plain", "plain's")
    monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
    _probe_main(root, "[land]\nbatch = 5\n")
    _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
    _probe_main(root, f"[land]\nbatch = 5\nprobe = '{SPLIT_PROBE}'\n")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert [c["change"] for c in out["batch"]] == [c["change"] for c in unset["batch"]]
    assert (
        (out["excluded"], out["over_limit"]) == (unset["excluded"], unset["over_limit"]) == ([], [])
    )
    assert out["clear"] is False
    refused = next(c for c in out["batch"] if c["change"].endswith("refused"))
    said = 'the host\'s probe refuses it: "table empty"'
    assert refused["probe"] == said and said in refused["signals"], refused
    assert refused["signal_kinds"][refused["signals"].index(said)] == "probe"
    plain = next(c for c in out["batch"] if c["change"].endswith("plain"))
    assert "probe" not in plain and "probe" not in plain["signal_kinds"], plain
    assert "Host's probe: the host's probe refuses it" in out["shown"]
    assert "its host probe's refusals approved as shown" in out["details"]
    assert factory.landing.SIGNAL_KINDS.index("probe") == (
        factory.landing.SIGNAL_KINDS.index("cases") + 1
    )


@needs_uv
def test_land_by_auto_refuses_what_the_probe_refuses_and_by_person_probes_nothing(
    tmp_path, capsys, monkeypatch
) -> None:
    """365 R7: `land --by auto` rechecks the probe and refuses a change it refuses, in its
    words; `land --by person` starts no probe and lands it."""
    root = _repo(tmp_path)
    tree = _ready(root, "refused", "refused's")
    monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
    _probe_main(root, f"[land]\nprobe = '{SPLIT_PROBE}'\n")
    readiness = factory.landing._land_readiness(tree, _folder(tree), "auto")
    assert "the gate is the person's" in readiness["refusal"], readiness["refusal"]
    assert 'the host\'s probe refuses it: "table empty"' in readiness["refusal"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "the host's probe refuses it" in out["refusals"][0], out
    ran: list[str] = []
    monkeypatch.setattr(factory.landing, "run_probe", lambda *a: ran.append("probe"))
    readiness = factory.landing._land_readiness(tree, _folder(tree), "autopilot")
    assert readiness["refusal"] is None and ran == [], "autopilot's land starts no probe"
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert ran == [], "no probe inside the train"


@needs_uv
@pytest.mark.parametrize(
    "probe, why",
    [
        ("echo boom >&2; exit 3 # {checkout}", 'exit 3, the probe said: "boom"'),
        ("echo all fine # {checkout}", "its last line isn't SDLC-PROBE: pass"),
    ],
)
def test_an_unread_probe_is_a_signal_that_stops_an_auto_landing(
    tmp_path, capsys, probe, why
) -> None:
    """365 R6, R7 (round 1, C2): a probe that doesn't read is a `probe` signal saying so, in the
    batch and its question, the batch never clear, and `land --by auto` refuses with it."""
    root = _repo(tmp_path)
    tree = _ready(root, "unread", "unread's")
    _probe_main(root, f"[land]\nprobe = '{probe}'\n")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    (entry,) = out["batch"]
    said = entry["probe"]
    assert said.startswith("the host's probe didn't read: ") and why in said, said
    assert entry["signal_kinds"][entry["signals"].index(said)] == "probe"
    assert out["clear"] is False and f"Host's probe: {said}" in out["shown"]
    readiness = factory.landing._land_readiness(tree, _folder(tree), "auto")
    assert "the gate is the person's" in readiness["refusal"] and said in readiness["refusal"]


def _names_itself_base(tree: Path) -> str:
    """Write, uncommitted, a `.sdlc/config.toml` in worktree `tree` naming its own branch as
    `[git] base`; return the branch."""
    branch = _git(tree, "rev-parse", "--abbrev-ref", "HEAD")
    (tree / ".sdlc").mkdir(exist_ok=True)
    (tree / ".sdlc" / "config.toml").write_text(
        f'[git]\nbase = "{branch}"\n', encoding="utf-8", newline="\n"
    )
    return branch


def test_a_worktree_never_picks_the_base_branch_whose_policy_it_reads(tmp_path) -> None:
    """367: a change whose worktree names its own branch as `[git] base`, a branch holding its
    own `[land]` and `[review]`, still reads the base branch's, as the main checkout names it."""
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text(
        '[review]\nsensitive = ["src/"]\n', encoding="utf-8", newline="\n"
    )
    _probe_main(root, "[land]\nauto = true\nbatch = 4\n")
    tree = root / ".claude" / "worktrees" / "own-base"
    _git(root, "worktree", "add", "-q", "-b", "own-base", str(tree))
    (tree / ".sdlc" / "factory.toml").write_text(
        "[land]\nauto = false\nbatch = 1\n", encoding="utf-8", newline="\n"
    )
    (tree / ".sdlc" / "config.toml").write_text(
        "[review]\nsensitive = []\n", encoding="utf-8", newline="\n"
    )
    _git(tree, "commit", "-q", "-am", "a change loosens its own policy")
    assert _names_itself_base(tree) == "own-base"
    assert factory._base(tree) == "main", "the main checkout's base, never the worktree's"
    assert factory._base_factory(tree)["land"] == {"auto": True, "batch": 4}
    assert factory.load_config(tree)[0]["land"]["auto"] is True
    assert factory._review_list(tree, factory._base(tree), "sensitive") == ["src/"]


@needs_uv
def test_a_worktree_naming_its_own_base_still_gets_the_base_branchs_probe(
    tmp_path, monkeypatch
) -> None:
    """367: `land --by auto`'s recheck reads `[land] probe` from the main checkout's base branch,
    whatever branch the change's own uncommitted config names."""
    root = _repo(tmp_path)
    tree = _ready(root, "refused", "refused's")
    monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
    _probe_main(root, f"[land]\nprobe = '{SPLIT_PROBE}'\n")
    _names_itself_base(tree)
    _resnap(tree)  # the edit as reviewed: the probe alone is left to refuse it
    readiness = factory.landing._land_readiness(tree, _folder(tree), "auto")
    assert 'the host\'s probe refuses it: "table empty"' in readiness["refusal"]


def test_the_landing_shows_the_probe_and_its_clause() -> None:
    """365 R9: a change with a probe signal gets a `Host's probe:` line in what the dialog shows,
    and the question its clause, after the cases' clauses; neither appears without one."""
    said = 'the host\'s probe refuses it: "table empty"'
    plain = [_entry("001-a"), _entry("002-b")]
    probed = [_entry("001-a", probe=said), _entry("002-b")]
    assert "Host's probe" not in factory.landing.land_shown(plain)
    assert "probe" not in factory.landing.land_question(plain, "main")
    shown = factory.landing.land_shown(probed)
    assert f"001-a\n  Impact: none proposed\n  Host's probe: {said}" in shown, shown
    question = factory.landing.land_question(
        [
            _entry(
                "001-a",
                probe=said,
                cases={"scope": ["c"], "cap_usd": 1, "failed": [{"case": "c", "graders": []}]},
            )
        ],
        "main",
    )
    assert "cases approved as shown, its host probe's refusals approved as shown," in question


@needs_uv
@pytest.mark.parametrize("ledger", ["missing", "unreadable"])
def test_land_close_reports_released_whatever_the_supervisor_ledger(
    tmp_path, capsys, ledger
) -> None:
    """434 R11: `land --close` still reports `released` with no supervisor ledger, and with one it
    can't read, then with a `released_problem` naming it: the change has landed."""
    root = _repo(tmp_path)
    tree = _ready(root, "told", "told's one")
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    if ledger == "unreadable":
        (common / factory.run_records.SUPERVISOR_LEDGER).mkdir()
    _stack(root, tree, capsys, "person")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and out["released"] == [], out
    if ledger == "missing":
        assert "released_problem" not in out, out
    else:
        assert factory.run_records.SUPERVISOR_LEDGER in out["released_problem"], out


# ---------------------------------------------------------------- the host's deploy (448)


def _deploy_main(root: Path, command: str | None) -> None:
    """Commit `.sdlc/config.toml` on the base branch, naming `land_deploy` when `command` is set."""
    (root / ".sdlc").mkdir(exist_ok=True)
    text = f"[commands]\nland_deploy = '{command}'\n" if command else ""
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "--allow-empty", "-m", "config.toml")


@needs_uv
def test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it(tmp_path, capsys) -> None:
    """448 R12: with the base branch's `land_deploy` set, each change carries a `deploy` signal,
    the batch is never clear, the question names the command, and `shown` names it with the
    change's number; unset, the question and `shown` are as they were."""
    root = _repo(tmp_path)
    _ready(root, "one", "one's")
    _ready(root, "two", "two's")
    _deploy_main(root, None)
    _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert all("deploy" not in c["signal_kinds"] and "deploy" not in c for c in unset["batch"])
    assert "deploy" not in unset["details"] and "Deploy" not in unset["shown"]
    _deploy_main(root, "! make deploy {id}")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert out["clear"] is False
    for c in out["batch"]:
        number = c["change"].split("-")[0]
        assert c["deploy"] == f"make deploy {number}"
        said = f"its deploy runs after its close: make deploy {number}"
        assert c["signal_kinds"][c["signals"].index(said)] == "deploy"
        assert f"Deploy after its close: make deploy {number}" in out["shown"]
    clause = (
        "each change's deploy (make deploy {id}) run from the main checkout after its close, "
        "in order, stopping at the first deploy that stops"
    )
    assert clause in out["details"], out["details"]
    assert out["details"].replace(f", {clause}", "") == unset["details"]


# ---------------------------------------------------------------- what a close runs (452)


SETS_CLOSE = "[commands]\nland_deploy = '! make deploy {id}'\n\n[git]\npush = [\"close\"]\n"
SETS_SAID = (
    'sets what a close runs: commands.land_deploy: unset → "! make deploy {id}"; '
    'git.push: unset → ["close"]'
)
SETS_CLAUSE = "what its changes set for a close to run taking effect as shown"


def test_a_close_value_escapes_hidden_characters() -> None:
    """453: a close key's value shows each Unicode format, line or paragraph separator character
    as its escape, so the question names what close runs; other values render as `json.dumps`
    does, non-ASCII letters raw."""
    hidden = "make \u202edeploy\u200b {id}\u2028make other \U000e0001"
    got = factory.landing._close_value(
        {"commands": {"land_deploy": hidden}}, "commands", "land_deploy"
    )
    assert got == '"make \\u202edeploy\\u200b {id}\\u2028make other \\U000e0001"', got
    assert not any(c in got for c in "\u202e\u200b\u2028\U000e0001")
    para = factory.landing._close_value({"git": {"push": ["a\u2029b"]}}, "git", "push")
    assert para == '["a\\u2029b"]', para
    plain = {"release": {"remote": "ürsprung — 起源"}}
    assert factory.landing._close_value(plain, "release", "remote") == '"ürsprung — 起源"'
    assert factory.landing._close_value(plain, "git", "push") == factory.landing.CLOSE_UNSET


def test_a_close_key_shows_its_control_characters_escaped() -> None:
    """456 R25: a control character `json.dumps` lets through, DEL (`\\x7f`) or a C1 control
    (`\\x85`), is shown as its escape too; those it escapes itself render as it writes them."""
    got = factory.landing._close_value(
        {"commands": {"land_deploy": "make\x7fdeploy\x85 {id}\tthen"}}, "commands", "land_deploy"
    )
    assert got == '"make\\u007fdeploy\\u0085 {id}\\tthen"', got
    assert not any(c in got for c in "\x7f\x85\t")


def test_a_change_that_sets_who_lands_directly_names_it(tmp_path) -> None:
    """682 R3: a change that sets `[git] direct` in its own config is named by `close_keys_set()`,
    so the landing question shows it as it shows every other close key."""
    root = _repo(tmp_path)
    tree = tmp_path / "001-thing"
    _git(root, "worktree", "add", "-q", "-b", "001-thing", str(tree))
    (tree / ".sdlc").mkdir()
    (tree / ".sdlc" / "config.toml").write_text('[git]\ndirect = "write"\n', encoding="utf-8")
    assert factory.landing.close_keys_set(tree) == (
        [{"key": "git.direct", "base": "unset", "lands": '"write"'}], None,
    )  # fmt: skip


@needs_uv
def test_a_change_that_sets_a_close_key_carries_a_signal(tmp_path, capsys) -> None:
    """452 R1, R6: a change whose own config sets `land_deploy` and `git.push` carries one
    `commands` signal naming each key with its base and landed values, in the close keys' order;
    its entry carries `commands`, `shown` lists them under it, the question adds its clause, and
    the batch is never clear. The change that sets nothing carries no key."""
    root = _repo(tmp_path)
    plain = _ready(root, "plain", "plain's")
    tree = _ready(root, "sets", "sets'")
    _sets(tree, SETS_CLOSE)
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    by = {c["change"]: c for c in out["batch"]}
    entry = by[tree.name]
    assert entry["signals"] == [SETS_SAID] and entry["signal_kinds"] == ["commands"], entry
    assert out["clear"] is False
    assert entry["commands"] == [
        {"key": "commands.land_deploy", "base": "unset", "lands": '"! make deploy {id}"'},
        {"key": "git.push", "base": "unset", "lands": '["close"]'},
    ]
    assert "commands" not in by[plain.name] and by[plain.name]["signals"] == []
    [block] = [b for b in out["shown"].split("\n\n") if b.startswith(tree.name)]
    assert (
        "  What a close runs, as it sets it:\n"
        '  - commands.land_deploy: unset → "! make deploy {id}"\n'
        '  - git.push: unset → ["close"]'
    ) in block, out["shown"]
    assert out["shown"].count("What a close runs") == 1
    assert SETS_CLAUSE in out["details"], out["details"]


@needs_uv
@pytest.mark.parametrize("case", ["base moved", "other keys", "base holds it"])
def test_a_key_only_the_base_changed_is_never_the_changes(tmp_path, capsys, case) -> None:
    """452 R2: no `commands` signal for a key the base set after the change forked (the change
    still carries its `deploy` signal), for a change editing only other keys, or for a change
    setting a key to the value the base's tip already holds."""
    root = _repo(tmp_path)
    if case == "base moved":
        _config(root, "[commands]\nland_deploy = 'make old {id}'\n")
        tree = _ready(root, "plain", "plain's")
        _deploy_main(root, "make new {id}")
    elif case == "other keys":
        _config(root, "[git]\npush = []\n")
        tree = _ready(root, "plain", "plain's")
        _sets(tree, '[git]\npush = []\n\n[review]\nsensitive = ["x/"]\n')
    else:
        tree = _ready(root, "plain", "plain's")
        _deploy_main(root, "make deploy {id}")
        _sets(tree, "[commands]\nland_deploy = 'make deploy {id}'\n")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = out["batch"]
    assert "commands" not in entry["signal_kinds"] and "commands" not in entry, entry
    assert SETS_CLAUSE not in out["details"]
    if case != "other keys":
        assert "deploy" in entry["signal_kinds"], entry


@needs_uv
def test_an_unparsable_config_is_a_commands_signal(tmp_path, capsys) -> None:
    """452 R3: a change whose config won't parse is a `commands` signal saying where, never an
    exclusion. A base tip whose config won't parse is refused before the question (679): where
    a change lands can't be read, and close would refuse it."""
    root = _repo(tmp_path)
    tree = _ready(root, "broken", "broken's")
    _sets(tree, "[commands\nland_deploy = 'x'\n")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert out["excluded"] == [], out["excluded"]
    [entry] = out["batch"]
    said = (
        "sets what a close runs: .sdlc/config.toml doesn't parse at the change: what its closes "
        "run can't be read"
    )
    assert entry["signal_kinds"][entry["signals"].index(said)] == "commands", entry
    assert entry["commands"] == [], "a signal, with nothing to list"
    assert SETS_CLAUSE not in out["details"] and "What a close runs" not in out["shown"]
    _config(root, "[commands\n")
    _sets(tree, "[commands]\nland_deploy = 'x'\n")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 1 and not out.get("question"), out
    assert [r for r in out["refusals"] if "on main won't parse" in r], out


@needs_uv
def test_land_by_auto_refuses_a_change_that_sets_a_close_key(tmp_path) -> None:
    """452 R7: `land --by auto`'s recheck refuses a change that sets `land_deploy`, naming the
    signal, since the gate is the person's."""
    root = _repo(tmp_path)
    tree = _ready(root, "sets", "sets'")
    _sets(tree, "[commands]\nland_deploy = 'make deploy {id}'\n")
    got = factory.landing._land_readiness(tree, _folder(tree), "auto")
    said = 'sets what a close runs: commands.land_deploy: unset → "make deploy {id}"'
    assert got["refusal"] == f"the gate is the person's: {said}", got["refusal"]


@needs_uv
def test_a_change_that_moves_the_push_remote_carries_a_signal(tmp_path, capsys) -> None:
    """452 D2: `release.remote`, where every later close pushes the base branch, is a close key,
    named after `git.push`, so a change moving it to another remote is shown before the yes."""
    root = _repo(tmp_path)
    tree = _ready(root, "remote", "remote's")
    _sets(tree, '[git]\npush = ["close"]\n\n[release]\nremote = "upstream"\n')
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = out["batch"]
    assert entry["signal_kinds"] == ["commands"] and out["clear"] is False, entry
    assert entry["commands"] == [
        {"key": "git.push", "base": "unset", "lands": '["close"]'},
        {"key": "release.remote", "base": "unset", "lands": '"upstream"'},
    ]
    assert '  - release.remote: unset → "upstream"' in out["shown"], out["shown"]


@needs_uv
@pytest.mark.parametrize(
    ("base", "mine", "was", "lands"),
    [
        ("", "land_deploy_handover = [77]\n", "unset", "[77]"),
        ("land_deploy_handover = []\n", "land_deploy_handover = [77]\n", "[]", "[77]"),
        ("land_deploy_handover = [77]\n", "", "[77]", "unset"),
        ("land_deploy_handover = [77]\n", "land_deploy_handover = [77]\n", None, None),
    ],
    ids=["sets", "changes", "removes", "as forked"],
)
def test_a_change_that_sets_the_handover_codes_carries_a_signal(
    tmp_path, capsys, base, mine, was, lands
) -> None:
    """522: `land_deploy_handover` decides how a later close reads its deploy's exit, so a change
    that sets, changes or removes it carries a `commands` signal naming it with its base and
    landed values; one that edits another key and leaves it as it forked carries none."""
    root = _repo(tmp_path)
    _config(root, f"[commands]\n{base}")
    tree = _ready(root, "handover", "handover's")
    _sets(tree, f"[commands]\n{mine}\n[review]\nsensitive = ['x/']\n")
    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = out["batch"]
    if was is None:
        assert "commands" not in entry["signal_kinds"] and "commands" not in entry, entry
        return
    key = "commands.land_deploy_handover"
    assert entry["signal_kinds"] == ["commands"] and out["clear"] is False, entry
    assert entry["signals"] == [f"sets what a close runs: {key}: {was} → {lands}"]
    assert entry["commands"] == [{"key": key, "base": was, "lands": lands}]
    assert f"  - {key}: {was} → {lands}" in out["shown"], out["shown"]


@needs_uv
def test_the_bases_cleanup_is_named_only_when_close_runs_it(tmp_path, capsys) -> None:
    """452 R8: the base's `close_cleanup` is named in the entries (`{id}` filled), `shown` and the
    question only while its `close_cleanup_runs` is true, and is never a signal; unset, or off,
    all three read as with no cleanup. `land-check` runs neither the deploy nor the cleanup."""
    root = _repo(tmp_path)
    _ready(root, "one", "one's")
    deploy = f"touch '{tmp_path}/deployed'"
    cleanup = f"touch '{tmp_path}/cleaned' {{id}}"
    head = f'[commands]\nland_deploy = "{deploy}"\n'

    def check(text: str) -> dict:
        _config(root, text)
        return _run(capsys, factory.landing.cmd_land_check, root, [])[1]

    plain = check(head)
    for text in (
        head + "close_cleanup_runs = true\n",
        head + f'close_cleanup = "! {cleanup}"\nclose_cleanup_runs = false\n',
        head + f'close_cleanup = "! {cleanup}"\n',
    ):
        out = check(text)
        assert (out["details"], out["shown"], out["batch"]) == (
            plain["details"],
            plain["shown"],
            plain["batch"],
        ), text
    out = check(head + f'close_cleanup = "! {cleanup}"\nclose_cleanup_runs = true\n')
    [entry] = out["batch"]
    number = entry["change"].split("-")[0]
    assert entry["cleanup"] == f"touch '{tmp_path}/cleaned' {number}"
    assert (entry["signals"], entry["signal_kinds"]) == (
        plain["batch"][0]["signals"],
        plain["batch"][0]["signal_kinds"],
    ), "never a signal"
    assert (
        f"  Deploy after its close: {deploy}\n"
        f"  Cleanup after its close: touch '{tmp_path}/cleaned' {number}"
    ) in out["shown"], out["shown"]
    clause = (
        f", each change's cleanup ({cleanup}) run from the main checkout as its close's last step"
    )
    assert "stopping at the first deploy that stops" + clause in out["details"], out["details"]
    assert out["details"].replace(clause, "") == plain["details"]
    assert not (tmp_path / "deployed").exists() and not (tmp_path / "cleaned").exists()


def test_an_accept_attempt_redacts_by_the_config_its_caller_holds(tmp_path, monkeypatch) -> None:
    """846 R14 (2027-01-02-6): `_accept_attempt()` reads the redaction shapes from the config its
    caller passes, never the base branch again: with that read made to fail, the attempt is still
    recorded, the shape the config names redacted."""
    root = _repo(tmp_path)
    tree = _ready(root, "quiet", "quiet's one")
    folder = _folder(tree)
    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    found = {
        "passed": True,
        "checks": [
            {"name": "It runs", "exit": 0, "passed": True, "output": "saw widget-42 here\n"}
        ],
    }

    def fake(args, cwd, *, pinned=False, cpus=None, timeout=None):
        return (0, {"checks": []}, "") if args[0] == "checks" else (0, found, "")

    def unread(*args, **kwargs):
        raise AssertionError("the base branch's factory.toml was read again")

    monkeypatch.setattr(factory, "_sdlc", fake)
    monkeypatch.setattr(factory, "accept_base", lambda root, folder: None)
    cfg = {"evidence": factory.run_records.evidence_table({"redact": ["widget-[0-9]+"]})[0]}
    monkeypatch.setattr(factory, "_base_factory", unread)
    out, why = factory._accept_attempt(tree, folder, "f0f0", cfg)
    assert why is None and out["verdict"] == "PASS", (out, why)
    text = (folder / "build" / "land-accept.md").read_text(encoding="utf-8")
    assert "widget-42" not in text and factory.run_records.REDACTED in text, text
