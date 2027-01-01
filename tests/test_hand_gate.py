"""091: `sdlc.py gate`, the gate run by hand, and the record the board and status read.

The record is the factory's shape (`build/round-<N>.gate.md`), copied rather than imported: each
plugin is cached on its own. The copies are pinned to `factory.py` here.
"""

from __future__ import annotations

import ast
import contextlib
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

import orphans
import pytest
from factory_helpers import PRESSURE_SAMPLES

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load("sdlc_hand_gate", ROOT / "scripts" / "sdlc.py")
factory = _load("factory_hand_gate", ROOT / "plugins" / "factory" / "scripts" / "factory.py")

NAME = "008-reopen-drafts"
INTENT = """\
---
id: 008
slug: reopen-drafts
tier: 1
stage: build
created: 2026-11-17
updated: 2026-11-17
idea:
---

# 008 — Reopen drafts

## Problem

Written.
"""


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _base_check(root: Path, command: str | None) -> None:
    """Commit `[commands] check` on `main`, then go back to the change's branch."""
    here = _git(root, "branch", "--show-current")
    if here != "main":
        _git(root, "checkout", "-q", "main")
    text = '[git]\nbase = "main"\n'
    if command is not None:
        text += f"[commands]\ncheck = {json.dumps(command)}\n"
    _write(root / ".sdlc" / "config.toml", text)
    _git(root, "add", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "gate")
    if here != "main":
        _git(root, "checkout", "-q", here)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A repo on `main` holding a check, and a change built by hand on its own branch."""
    root = tmp_path / "repo"
    root.mkdir()
    _write(root / "README.md", "a repo\n")
    _write(root / "src" / "app.py", "x = 1\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _base_check(root, "echo base-ran")
    _git(root, "checkout", "-q", "-b", NAME)
    _write(root / ".sdlc" / "work" / NAME / "intent.md", INTENT)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "intent")
    _write(root / "src" / "app.py", "x = 2\n")
    return root


def _folder(root: Path) -> Path:
    return root / ".sdlc" / "work" / NAME


# ---------------------------------------------------------------- the build (R6)


@pytest.mark.portable
def test_the_build_hash_is_stable_and_survives_committing_the_work(repo) -> None:
    first = sdlc.hand_build(repo, "main")
    assert len(first) == 16 and int(first, 16) >= 0
    assert sdlc.hand_build(repo, "main") == first
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "built")
    assert sdlc.hand_build(repo, "main") == first, "ship's commit of the same work"


@pytest.mark.portable
def test_the_build_hash_moves_with_the_code_never_the_change_folder(repo) -> None:
    first = sdlc.hand_build(repo, "main")
    _write(_folder(repo) / "notes.md", "# Notes\n")
    _write(_folder(repo) / "build" / "gate.md", "GATE: PASS\n")
    _write(repo / ".sdlc" / "last-id", "8\n")
    assert sdlc.hand_build(repo, "main") == first, "the folder and the counter are no build"
    _write(repo / "src" / "new.py", "y = 1\n")
    second = sdlc.hand_build(repo, "main")
    assert second != first, "an untracked file is part of the build"
    (repo / "README.md").unlink()
    assert sdlc.hand_build(repo, "main") not in (first, second), "so is a deletion"


@pytest.mark.portable
def test_the_build_hash_moves_on_a_rebase_onto_a_moved_base(repo) -> None:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "built")
    first = sdlc.hand_build(repo, "main")
    _git(repo, "checkout", "-q", "main")
    _write(repo / "OTHER.md", "elsewhere\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "moved")
    _git(repo, "checkout", "-q", NAME)
    assert sdlc.hand_build(repo, "main") == first, "a base moving without a rebase: `behind`'s"
    _git(repo, "rebase", "-q", "main")
    assert sdlc.hand_build(repo, "main") != first


@pytest.mark.portable
def test_the_build_hash_survives_a_crlf_checkout(repo) -> None:
    """214: with `core.autocrlf` on, as Git for Windows sets it, checking the branch out again
    rewrites the work with CRLF. The bytes moved but the build didn't, so neither does its hash:
    it is over each path as git stores it, never the bytes on disk."""
    _git(repo, "config", "core.autocrlf", "true")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "built")
    first = sdlc.hand_build(repo, "main")
    _git(repo, "checkout", "-q", "main")
    _git(repo, "checkout", "-q", NAME)
    assert (repo / "src" / "app.py").read_bytes() == b"x = 2\r\n", "the checkout wrote CRLF"
    assert sdlc.hand_build(repo, "main") == first
    assert factory.hand_build(repo, "main") == first
    _write(repo / "src" / "app.py", "x = 3\n")
    assert sdlc.hand_build(repo, "main") != first, "a real edit still moves it"


# ---------------------------------------------------------------- the command (R1–R5, R13, R14)


def _gate(root: Path, capsys, ident: str = "008") -> tuple[int, dict | None]:
    code = sdlc.cmd_gate(root, ident)
    out = capsys.readouterr().out
    return code, json.loads(out) if out.strip() else None


def _record(root: Path) -> str:
    return (_folder(root) / sdlc.run_records.HAND_GATE).read_text(encoding="utf-8")


def test_the_gate_runs_the_base_branchs_check_never_the_checkouts(repo, capsys) -> None:
    """R1: a change can't edit the gate it is judged by."""
    mine = '[git]\nbase = "main"\n[commands]\ncheck = "echo mine"\n'
    _write(repo / ".sdlc" / "config.toml", mine)
    code, out = _gate(repo, capsys)
    assert code == 0 and out["verdict"] == "PASS"
    record = _record(repo)
    assert "    base-ran\n" in record and "mine" not in record
    assert "Command: echo base-ran\n" in record


def test_the_hand_gate_record_hides_what_the_repo_never_commits(repo, capsys, monkeypatch) -> None:
    """839: with or without the factory, a red attempt and a green one keep no credential, no
    match of the base branch's `[evidence] redact` and no line of a key longer than the tail, a
    failing test's name kept; the change's own `factory.toml` is ignored; the record is still
    vouched for and reads back as before."""
    from factory_helpers import HOST_PATTERN, NOISY, PRINTS_NOISE, assert_clean

    _git(repo, "checkout", "-q", "main")
    _write(repo / ".sdlc" / "factory.toml", f"[evidence]\nredact = ['{HOST_PATTERN}']\n")
    _git(repo, "add", ".sdlc/factory.toml")
    _git(repo, "commit", "-q", "-m", "redact")
    _git(repo, "checkout", "-q", NAME)
    _base_check(repo, f'{PRINTS_NOISE}; test -z "$FAKE_FAIL"')
    _write(repo / ".sdlc" / "factory.toml", "[evidence]\nredact = []\n")
    monkeypatch.setenv("FAKE_OUT", NOISY)
    monkeypatch.setenv("FAKE_FAIL", "1")
    assert _gate(repo, capsys)[1]["verdict"] == "FAIL"
    monkeypatch.delenv("FAKE_FAIL")
    assert _gate(repo, capsys)[1]["verdict"] == "PASS"
    assert_clean(_record(repo))
    path = _folder(repo) / sdlc.run_records.HAND_GATE
    assert sdlc._hand_vouched(repo, _folder(repo), path)
    attempts = sdlc.run_records.gate_attempts(path)
    assert [(a["verdict"], a["exit"]) for a in attempts] == [("FAIL", "1"), ("PASS", "0")]


def test_the_hand_gate_record_is_one_the_checker_finds_nothing_in(
    repo, capsys, monkeypatch
) -> None:
    """839 round 2: the hand gate cleans as the factory's checker reads, so a pattern matching a
    mark, or the tail's first line, or a block above the cut, leaves no line it names."""
    from factory_helpers import EDGE_TOML, PRINTS_NOISE, assert_edge_clean, edge_output

    _git(repo, "checkout", "-q", "main")
    _write(repo / ".sdlc" / "factory.toml", EDGE_TOML)
    _git(repo, "add", ".sdlc/factory.toml")
    _git(repo, "commit", "-q", "-m", "redact")
    _git(repo, "checkout", "-q", NAME)
    _base_check(repo, PRINTS_NOISE)
    monkeypatch.setenv("FAKE_OUT", edge_output(80))
    assert _gate(repo, capsys)[1]["verdict"] == "PASS"
    assert_edge_clean(_record(repo))
    assert factory.forbidden_lines(_folder(repo), repo) == []


def _no_trunk(root: Path) -> None:
    _write(root / ".sdlc" / "config.toml", '[git]\nbase = "gone"\n')


def _no_check(root: Path) -> None:
    _base_check(root, None)


def _bad_config(root: Path) -> None:
    _git(root, "checkout", "-q", "main")
    _write(root / ".sdlc" / "config.toml", "[commands\n")
    _git(root, "commit", "-q", "-am", "broken")
    _git(root, "checkout", "-q", NAME)


def _ambiguous(root: Path) -> None:
    _write(root / ".sdlc" / "work" / "008-other-thing" / "intent.md", INTENT)


def _factory_run(root: Path) -> None:
    _write(_folder(root) / "runs" / "builder.sessions", "s-1\n")


def _other_branch(root: Path) -> None:
    _git(root, "checkout", "-q", "-b", "elsewhere")


@pytest.mark.parametrize(
    ("setup", "ident", "why"),
    [
        (_no_trunk, "008", "base branch 'gone' doesn't exist here"),
        (_no_check, "008", "has no [commands] check"),
        (_bad_config, "008", "config.toml doesn't parse"),
        (lambda root: None, "099", "no change matching '099'"),
        (_ambiguous, "008", "'008' is ambiguous"),
        (_factory_run, "008", f"{NAME} is a factory run"),
        (_other_branch, "008", f"is on 'elsewhere', not {NAME}"),
    ],
    ids=["no-base-branch", "no-check", "bad-config", "no-change", "ambiguous", "factory", "branch"],
)
def test_gate_refuses_and_writes_nothing(repo, capsys, setup, ident, why, tmp_path) -> None:
    """R2: each refusal exits 1, saying its own reason, before anything runs or is written: the
    base branch's check, which would leave a stamp, never runs (502 R8)."""
    stamp = tmp_path / "ran"
    _base_check(repo, f'touch "{stamp.as_posix()}"')
    setup(repo)
    code = sdlc.cmd_gate(repo, ident)
    said = capsys.readouterr()
    assert code == 1, said
    assert why in said.out + said.err, said
    assert not stamp.exists(), "the check ran"
    assert not (_folder(repo) / sdlc.run_records.HAND_GATE).exists()
    assert not (repo / ".sdlc" / "work" / "008-other-thing" / sdlc.run_records.HAND_GATE).exists()


def _masked(text: str) -> list[str]:
    """`text`'s lines with what differs by run masked; a round attempt's `Worktree:` line, the
    tree a landing may reuse it on (484 R1), left out, since the hand gate's record is never one
    a landing reuses and records no tree."""
    return [
        "Build: *" if sdlc.run_records.BUILD_RE.match(line)
        else "Seconds: *" if sdlc.run_records.SECONDS_RE.match(line)
        else "Waited: *" if sdlc.run_records.WAITED_RE.match(line)
        else line
        for line in text.splitlines()
        if not line.startswith("Worktree: ")
    ]  # fmt: skip


def test_the_record_is_the_factorys_shape_line_for_line(repo, capsys, monkeypatch) -> None:
    """R3, R5: `factory.py gate` and `sdlc.py gate` on the same build and the same check write the
    same record, a red attempt then a green one, the machine's paths written as placeholders."""
    monkeypatch.setenv("HOME", str(repo.parent))
    _base_check(repo, 'echo "at $PWD under $HOME"; echo base-ran; test -z "$FAKE_GATE_FAIL"')
    _write(_folder(repo) / "build" / "round-1.md", "Built slice 1.\n")
    monkeypatch.setenv("FAKE_GATE_FAIL", "1")
    assert factory.cmd_gate(repo, "008") == 1
    assert sdlc.cmd_gate(repo, "008") == 1
    monkeypatch.delenv("FAKE_GATE_FAIL")
    assert factory.cmd_gate(repo, "008") == 0
    assert sdlc.cmd_gate(repo, "008") == 0
    capsys.readouterr()
    theirs = (_folder(repo) / "build" / "round-1.gate.md").read_text(encoding="utf-8")
    ours = _record(repo)
    assert _masked(ours) == _masked(theirs)
    assert ours.startswith("GATE: PASS\n") and ours.count("## Attempt ") == 2
    assert "    at <path-to-clone> under <home>\n" in ours and str(repo) not in ours


def test_the_record_names_the_python_the_check_finds(repo, capsys, monkeypatch, tmp_path) -> None:
    """332 R9: each attempt, the factory's and the hand gate's, says after `Exit:` which `python`
    the check's `PATH` finds first, written as the record's other paths are: from the environment
    given to the check, so with this process as if started in a plugin environment whose `python`
    is first on `PATH`, the person's, behind it, is the one named."""
    exe = "python.exe" if os.name == "nt" else "python"
    env = tmp_path / "env"
    own = env / ("Scripts" if os.name == "nt" else "bin")
    bin_dir = tmp_path / "fakebin"
    for folder in (own, bin_dir):
        folder.mkdir(parents=True)
        (folder / exe).write_text("#!/bin/sh\n", encoding="utf-8")
        (folder / exe).chmod(0o755)
    fake = bin_dir / exe
    monkeypatch.setattr(sys, "prefix", str(env))
    monkeypatch.setattr(sys, "base_prefix", str(tmp_path / "base"))
    monkeypatch.setenv("VIRTUAL_ENV", str(env))
    monkeypatch.setenv("PATH", os.pathsep.join([str(own), str(bin_dir), os.environ["PATH"]]))
    _base_check(repo, "echo ran")
    _write(_folder(repo) / "build" / "round-1.md", "Built slice 1.\n")
    assert factory.cmd_gate(repo, "008") == 0
    assert sdlc.cmd_gate(repo, "008") == 0
    capsys.readouterr()
    shown = factory._placeholders(f"Python: {fake}", repo)
    for record in (_record(repo), (_folder(repo) / "build" / "round-1.gate.md").read_text("utf-8")):
        lines = record.splitlines()
        assert shown in lines, record
        assert lines[lines.index(shown) - 1].startswith("Exit: "), record


@pytest.mark.portable
def test_a_path_with_only_python3_names_it(tmp_path) -> None:
    """332 R9: with no `python` on the check's `PATH`, the first `python3` is the one named."""
    found = tmp_path / ("python3.exe" if os.name == "nt" else "python3")
    found.write_text("#!/bin/sh\n", encoding="utf-8")
    found.chmod(0o755)
    for copy in (sdlc, factory):
        assert Path(copy.python_found({"PATH": str(tmp_path)})) == found, copy.__name__


@pytest.mark.portable
def test_a_path_with_no_python_says_so(tmp_path) -> None:
    """332 R9: with no `python` or `python3` on the check's `PATH`, the line says so."""
    for copy in (sdlc, factory):
        assert copy.python_found({"PATH": str(tmp_path)}) == "none on PATH"
        assert copy.python_found({}) == "none on PATH"


def test_check_and_the_hand_gate_stay_full(repo, capsys, tmp_path) -> None:
    """321 R4: with `round_check` on the base branch, `factory.py check` and the hand gate both
    run `check`, and the hand gate's record has no `Scope:` line."""
    fast = tmp_path / "fast-ran"
    _git(repo, "checkout", "-q", "main")
    _write(
        repo / ".sdlc" / "config.toml",
        '[git]\nbase = "main"\n[commands]\ncheck = "echo full-ran"\n'
        f"round_check = {json.dumps(f'touch {fast.as_posix()}')}\n",
    )
    _git(repo, "add", ".sdlc/config.toml")
    _git(repo, "commit", "-q", "-m", "fast")
    _git(repo, "checkout", "-q", NAME)
    assert factory.cmd_check(repo, "008") == 0
    assert sdlc.cmd_gate(repo, "008") == 0
    capsys.readouterr()
    record = _record(repo)
    assert "Command: echo full-ran\n" in record and "Scope:" not in record, record
    assert not fast.exists()


@pytest.mark.portable
def test_the_copies_are_the_factorys() -> None:
    """R3: the hand gate's own figures are `factory.py`'s; the record's regexes and marks are
    `run_records.py`'s alone, which both read (495)."""
    for name in ("GATE_TAIL", "GATE_TIMEOUT"):
        assert getattr(sdlc, name) == getattr(factory, name), name


def test_a_main_checkout_through_a_symlink_is_marked(repo, monkeypatch) -> None:
    """305: from a worktree reached through a symlink, the main checkout's path through that
    link is `<path-to-clone>` too, as is its resolved path, in both copies, whether the root is
    the resolved one a real run has (`repo_root()`, from git) or the path through the link; a
    path beside it isn't."""
    monkeypatch.setenv("HOME", str(repo.parent / "home"))
    tree = repo / ".claude" / "worktrees" / "009-elsewhere"
    _git(repo, "worktree", "add", "-q", "-b", "009-elsewhere", str(tree), "main")
    link = repo.parent / "link"
    link.symlink_to(repo.parent, target_is_directory=True)
    main, linked = repo.resolve(), link / repo.name
    via = linked / ".claude" / "worktrees" / "009-elsewhere"
    text = f"{linked}/x and {main}/y and {via}/z, not {link}/{repo.name}-other/w\n"
    want = (
        "<path-to-clone>/x and <path-to-clone>/y and <path-to-clone>/.claude/worktrees/"
        "009-elsewhere/z, not "
    )
    monkeypatch.chdir(via)
    assert factory.repo_root() == tree.resolve(), "git gives the resolved root"
    for root in (factory.repo_root(), via):
        ours = factory._placeholders(text, root)
        assert ours.startswith(want) and ours.endswith(f"/link/{repo.name}-other/w\n"), ours
        assert sdlc.run_records.placeholders(text, root, sdlc._hand_main(root)) == ours
    # A linked path reads as the direct one does, a `/` before a glob or at its end kept.
    shapes = "ls {}/*.py && ls {}/src/ && cd {}/ && cd {}"
    direct = factory._placeholders(shapes.format(main, main, main, main), tree)
    clone = "<path-to-clone>"
    assert direct == shapes.format(clone, clone, clone, clone), direct
    linked_text = shapes.format(linked, linked, linked, linked)
    assert factory._placeholders(linked_text, tree) == direct
    assert sdlc.run_records.placeholders(linked_text, tree, sdlc._hand_main(tree)) == direct


def test_a_linked_path_to_an_in_checkout_symlink_is_marked(repo, monkeypatch) -> None:
    """318 (2026-12-08-4): a path that reaches the main checkout through a symlink is marked by
    its leading part alone, the rest kept as written, so a file in the checkout that is itself a
    link out of it (`.venv/bin/python`) reads as a direct citation of it does, in both copies; a
    path that leaves the checkout through `..` still reads as today."""
    monkeypatch.setenv("HOME", str(repo.parent / "home"))
    outside = repo.parent / "venv-real"
    (outside / "bin").mkdir(parents=True)
    (outside / "bin" / "python").write_text("", encoding="utf-8")
    (repo / ".venv").symlink_to(outside, target_is_directory=True)
    link = repo.parent / "link"
    link.symlink_to(repo.parent, target_is_directory=True)
    main, linked = repo.resolve(), link / repo.name
    shapes = "{}/.venv/bin/python -m pytest && ls {}/.venv/ && ls {}/../venv-real/bin"
    direct = factory._placeholders(shapes.format(main, main, main), repo)
    assert direct.startswith("<path-to-clone>/.venv/bin/python -m pytest && ls <path-to-clone>/"
                             ".venv/ && "), direct  # fmt: skip
    linked_text = shapes.format(linked, linked, linked)
    ours = factory._placeholders(linked_text, repo)
    assert ours.startswith(direct.split(" && ls <path-to-clone>/..")[0]), ours
    assert ours.endswith("/venv-real/bin") and "<path-to-clone>/.." not in ours, ours
    assert sdlc.run_records.placeholders(linked_text, repo, sdlc._hand_main(repo)) == ours


def test_the_placeholders_are_the_factorys(repo, monkeypatch) -> None:
    """R5: the main checkout, then the change's checkout, then home, then the temp directory and
    the login name inside a marked path, from inside a worktree; then the scan's shapes, and the
    terms in the main checkout's `.sdlc/terms.local` (nit 2026-11-18-72)."""
    monkeypatch.setenv("HOME", str(repo.parent))
    temp = repo.parent / "T"
    temp.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(temp))
    for name in ("LOGNAME", "USER", "LNAME", "USERNAME"):
        monkeypatch.setenv(name, "drafter")
    tree = repo / ".claude" / "worktrees" / "009-elsewhere"
    _git(repo, "worktree", "add", "-q", "-b", "009-elsewhere", str(tree), "main")
    outside = repo.parent / "cache" / "venv"
    text = (
        f"{repo}/x and {tree}/y and {outside} and {tree.resolve().as_posix()}/z\n"
        f"{repo.resolve()}/w\n"
        f"{temp}/pytest-of-drafter/x, as drafter said, not /var{temp}/q or {temp}foo\n"
        "a fixture's work/"
        "046*, /Users/"
        "someone/x, /home/"
        "someone/x and ~/"
        "code/x\n"
        "built for Stale Widgets\n"
    )
    (repo / ".sdlc").mkdir(exist_ok=True)
    (repo / ".sdlc" / "terms.local").write_text("# kept out\n\\bstale widgets\\b\n")
    ours = sdlc.run_records.placeholders(text, tree, sdlc._hand_main(tree))
    assert ours == factory._placeholders(text, tree)
    assert str(repo) not in ours and f"{sdlc.run_records.HOME_MARK}/cache/venv" in ours
    assert "pytest-of-drafter" not in ours and "as drafter said" in ours
    assert "work/<046>*, /Users/<name>/x, /home/<name>/x and ~/<dir>/x" in ours
    assert "built for <term>\n" in ours


@pytest.mark.parametrize(
    ("command", "verdict", "exit_", "tree"),
    [
        ("true", "PASS", "0", "unchanged"),
        ("echo no; exit 3", "FAIL", "3", "unchanged"),
        ("exec sleep 5", "FAIL", "timeout", "unchanged"),
        ("printf more >> src/app.py", "FAIL", "0", "changed: src/app.py"),
    ],
    ids=["pass", "fail", "timeout", "tree"],
)
def test_each_outcome_is_recorded(repo, capsys, monkeypatch, command, verdict, exit_, tree):
    """R4: PASS only on exit 0, in time, with the tree as it was; the summary says which."""
    _base_check(repo, command)
    monkeypatch.setattr(sdlc, "GATE_TIMEOUT", 0.5)
    code, out = _gate(repo, capsys)
    assert code == (0 if verdict == "PASS" else 1)
    assert (out["verdict"], out["exit"], out["tree"], out["attempt"]) == (verdict, exit_, tree, 1)
    assert out["change"] == NAME and out["to"] == f".sdlc/work/{NAME}/build/gate.md"
    assert isinstance(out["seconds"], float)
    record = _record(repo)
    assert record.startswith(f"GATE: {verdict}\n")
    assert f"\nExit: {exit_}\n" in record and f"\nTree: {tree}\n" in record


def test_a_timed_out_hand_gate_ends_its_whole_tree(repo, capsys, monkeypatch) -> None:
    """458: a hand gate past `GATE_TIMEOUT` has its whole process group ended, the grandchild its
    `sh` started included, and still records `Exit: timeout` with its output's tail. Not
    portable: Git for Windows' `sh` gives no `$!` to signal."""
    command, pid = orphans.grandchild(repo.parent)
    _base_check(repo, command)
    monkeypatch.setattr(sdlc, "GATE_TIMEOUT", 0.5)
    code, out = _gate(repo, capsys)
    assert code == 1 and (out["verdict"], out["exit"]) == ("FAIL", "timeout"), out
    orphans.assert_gone(pid)
    assert "started" in _record(repo)


def test_a_check_that_cannot_start_is_recorded(repo, capsys, monkeypatch) -> None:
    """R4: `didn't run`, its reason as the output."""

    def no_shell(command: str) -> list[str]:
        raise OSError("no sh on PATH")

    monkeypatch.setattr(sdlc, "_sh", no_shell)
    code, out = _gate(repo, capsys)
    assert code == 1 and (out["verdict"], out["exit"]) == ("FAIL", "didn't run")
    assert "    didn't run: no sh on PATH\n" in _record(repo)


@pytest.mark.portable
def test_the_record_is_written_with_unix_newlines(repo, capsys) -> None:
    """R14."""
    _gate(repo, capsys)
    _gate(repo, capsys)
    raw = (_folder(repo) / sdlc.run_records.HAND_GATE).read_bytes()
    assert b"\r" not in raw and raw.decode("utf-8").count("## Attempt ") == 2


@pytest.mark.portable
def test_gate_is_never_pre_approved() -> None:
    """R13: it runs a command and writes, so the harness asks first; it runs the change's own
    script, as every command ship's worktree runs that writes."""
    assert "gate" in sdlc.OWN_SCRIPT_CMDS
    assert "gate" not in sdlc.READ_ONLY
    run = "uv run --quiet --script /x/scripts/sdlc.py gate 008"
    assert not any(
        re.fullmatch(re.escape(r).replace(r"\*", ".*"), f"Bash({run})") for r in sdlc.ALLOW_RULES
    )
    skills = [*ROOT.glob("skills/*/*.md"), *ROOT.glob("plugins/*/skills/*/*.md")]
    for path in skills:
        assert "sdlc.py gate" not in path.read_text(encoding="utf-8"), path


# ---------------------------------------------------------------- the reader (R7)


def test_hand_gate_reads_none_current_and_stale(repo, capsys, monkeypatch) -> None:
    """R7: None without a record; the last attempt's verdict, command and summary (187), current
    while the build is the one it judged and the checkout is on the change's branch."""
    folder = _folder(repo)
    assert sdlc.hand_gate(folder, repo, "main") is None
    _base_check(repo, 'test -z "$FAKE_GATE_FAIL"')
    monkeypatch.setenv("FAKE_GATE_FAIL", "1")
    _gate(repo, capsys)
    monkeypatch.delenv("FAKE_GATE_FAIL")
    _gate(repo, capsys)
    got = sdlc.hand_gate(folder, repo, "main")
    keys = ("verdict", "current", "exit", "attempts", "fails", "command", "summary")
    assert {k: got[k] for k in keys} == {
        "verdict": "PASS", "current": True, "exit": "0", "attempts": 2, "fails": 1,
        "command": 'test -z "$FAKE_GATE_FAIL"', "summary": None,
    }  # fmt: skip
    assert isinstance(got["seconds"], float) and got["path"] == f".sdlc/work/{NAME}/build/gate.md"
    assert "problems" not in got
    _write(folder / "notes.md", "# Notes\n")
    assert sdlc.hand_gate(folder, repo, "main")["current"], "the folder is no build"
    _write(repo / "src" / "app.py", "x = 3\n")
    assert sdlc.hand_gate(folder, repo, "main")["current"] is False
    _write(repo / "src" / "app.py", "x = 2\n")
    assert sdlc.hand_gate(folder, repo, "main")["current"]
    _git(repo, "checkout", "-q", "-b", "elsewhere")
    assert sdlc.hand_gate(folder, repo, "main")["current"] is False, "another branch"
    assert sdlc.hand_gate(folder, repo, None)["current"] is False, "no base branch"


@pytest.mark.parametrize(
    "text", ["GATE: PASS\n", "GATE: PASS\n\n## Attempt 1\n\nCommand: true\n", "\x00garbled"]
)
def test_a_malformed_record_is_a_problem_never_current(repo, text) -> None:
    """R7: never raises."""
    _write(_folder(repo) / sdlc.run_records.HAND_GATE, text)
    got = sdlc.hand_gate(_folder(repo), repo, "main")
    assert got["current"] is False and got["problems"], got
    assert "build/gate.md" in got["problems"][0]


# ---------------------------------------------------------------- status (R11)


def _status_line(root: Path, capsys, monkeypatch) -> str:
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    capsys.readouterr()
    sdlc.main()
    lines = capsys.readouterr().out.splitlines()
    return next(line for line in lines if line.strip().startswith("008  T1"))


def test_status_marks_a_current_gate_only(repo, capsys, monkeypatch) -> None:
    """R11: green or red while the record judged the build as it stands; nothing when stale."""
    assert "gate" not in _status_line(repo, capsys, monkeypatch)
    _base_check(repo, 'test -z "$FAKE_GATE_FAIL"')
    _gate(repo, capsys)
    assert "  · gate green" in _status_line(repo, capsys, monkeypatch)
    _write(repo / "src" / "app.py", "x = 4\n")
    assert "gate" not in _status_line(repo, capsys, monkeypatch), "stale: says nothing"
    monkeypatch.setenv("FAKE_GATE_FAIL", "1")
    _gate(repo, capsys)
    assert "  · gate red" in _status_line(repo, capsys, monkeypatch)


# ---------------------------------------------------------------- close's measure (R12)


def test_a_hand_gate_is_no_factory_file(repo, capsys) -> None:
    """R12: no `decision.md`, and `build/gate.md` isn't a round's gate file: close counts
    nothing of the factory's for a change built by hand, a red attempt included."""
    _base_check(repo, "exit 1")
    _gate(repo, capsys)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "built, gate red")
    assert _git(repo, "show", f"{NAME}:.sdlc/work/{NAME}/build/gate.md").startswith("GATE: FAIL")
    assert sdlc.closing._factory_files(repo, NAME) is None


# ---------------------------------------------------------------- the shared gate slots (113)
#
# A hand gate takes a gate's weight of the factory's machine slots when `sdlc-factory` is
# enabled. Each test below holds a slot with one script's code and gates with the other's, so the
# lock files' names and the byte they lock are pinned by behaviour as well as by the copies.

SLOT_FILES = "sdlc-factory-gate-*.lock"
# A pool of one slot, as `sdlc._machine_at()` gives it, or of two, each gate weighing one on the
# one turn, slot 0 (475, 481): built by hand, to keep `_hand_slot()`'s slot code exercised past
# one slot.
HAND_ONE = {"slots": 1, "gate_weight": 1}
HAND_TWO = {"slots": 2, "gate_weight": 1}
# A child that holds slot 0 through `factory.machine_pool.machine_slots()`, says so, holds it
# `argv[3]` seconds, stamps when it lets go into `argv[4]`, and exits.
HOLD_FACTORY = """\
import importlib.util, sys, time
from pathlib import Path
spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
factory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(factory)
one = factory.machine_pool.machine_of(1)
with factory.machine_pool.machine_slots(Path(sys.argv[2]), one, "009-other") as (slot, waited):
    print(f"held {slot}", flush=True)
    time.sleep(float(sys.argv[3]))
    Path(sys.argv[4]).write_text(repr(time.time()), encoding="utf-8")
"""
# The same through `sdlc._hand_slot()`, holding slot 0 for 60 seconds.
HOLD_HAND = """\
import importlib.util, sys, time
from pathlib import Path
spec = importlib.util.spec_from_file_location("sdlc_child", sys.argv[1])
sdlc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sdlc)
one = {"slots": 1, "gate_weight": 1}
with sdlc._hand_slot(Path(sys.argv[2]), one, "008-reopen-drafts", 60) as (slot, waited):
    print(f"held {slot}", flush=True)
    time.sleep(60)
"""
FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
SDLC_PY = ROOT / "scripts" / "sdlc.py"


@pytest.fixture(autouse=True)
def _no_factory(monkeypatch) -> None:
    """The developer's own settings never decide a result: the factory is off unless a test
    turns it on."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))


def _factory_on(monkeypatch) -> None:
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "user"))


def _on_main(root: Path, factory_toml: str | None) -> None:
    """Commit `factory_toml` as the base branch's `.sdlc/factory.toml` (None: remove it)."""
    _git(root, "checkout", "-q", "main")
    path = root / ".sdlc" / "factory.toml"
    if factory_toml is None:
        _git(root, "rm", "-q", "--ignore-unmatch", ".sdlc/factory.toml")
    else:
        _write(path, factory_toml)
        _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "--allow-empty", "-m", "factory")
    _git(root, "checkout", "-q", NAME)


def _common(root: Path) -> Path:
    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))


def _hold(script: str, *args: str) -> subprocess.Popen:
    child = subprocess.Popen(
        [sys.executable, "-c", script, *args], stdout=subprocess.PIPE, encoding="utf-8"
    )
    assert child.stdout.readline().strip() == "held 0"
    return child


def _stamp_check(root: Path, log: Path) -> None:
    """A check that writes when it started, as a float, to `log`."""
    py = Path(sys.executable).as_posix()
    stamp = f"import time, pathlib; pathlib.Path(r'{log.as_posix()}').write_text(repr(time.time()))"
    _base_check(root, f'"{py}" -c "{stamp}"')


def test_a_hand_gate_waits_for_a_factory_gates_slot(repo, capsys, monkeypatch, tmp_path):
    """R1, R3, R6: with one slot, held by a factory gate, the hand gate says it waits, runs only
    once the slot frees, and times the check alone."""
    _factory_on(monkeypatch)
    _on_main(repo, "[machine]\nslots = 1\n")
    started, released = tmp_path / "started", tmp_path / "released"
    _stamp_check(repo, started)
    capsys.readouterr()
    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "2.0", str(released))
    try:
        code = sdlc.cmd_gate(repo, "008")
        got = capsys.readouterr()
    finally:
        child.wait(timeout=30)
    out = json.loads(got.out)
    assert code == 0 and out["verdict"] == "PASS", got
    start, end = float(started.read_text()), float(released.read_text())
    waiting = f"{NAME}: waiting for a gate slot (1 of 1 in use), up to 30 minutes"
    assert start >= end, "the two gates overlapped"
    assert got.err.count(waiting) == 1, got.err
    assert out["waited"] >= 0.5 and out["seconds"] < out["waited"] and out["slot"] == 0, out
    assert _masked(_record(repo))[2:4] == ["## Attempt 1", ""], "the record's shape is the same"


@pytest.mark.portable
def test_the_slot_copies_are_the_factorys() -> None:
    """R8: the lock files' name, the poll and where the factory's config lives."""
    assert sdlc.SLOT_NAME == factory.SLOT_NAME
    assert sdlc.SLOT_POLL == factory.SLOT_POLL
    assert (sdlc.SLOT_GRACE, sdlc.SLOT_GRACE_POLL) == (factory.SLOT_GRACE, factory.SLOT_GRACE_POLL)
    assert sdlc.FACTORY_CONFIG == factory.CONFIG_FILE
    assert sdlc.SLOT_WAIT == sdlc.GATE_TIMEOUT


@pytest.mark.portable
def test_the_machine_copies_are_the_factorys(monkeypatch) -> None:
    """355 R14: the hand gate's reading of the machine has the factory's keys and default, and
    the weight it takes is `run_records.py`'s `step_weight()`, the one the factory's
    `machine_of()` reads too (495)."""
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 10)
    assert set(sdlc._machine_at(ROOT, "no-such-branch")) == set(factory.machine_pool.machine_of(10))
    assert factory.DEFAULTS["machine"] == {"slots": None}
    for slots in (1, 10, 64):
        theirs = factory.machine_pool.machine_of(slots)["gate_weight"]
        assert sdlc.run_records.step_weight("gate", slots) == theirs


def test_the_hand_gate_takes_a_gates_weight(repo, capsys, monkeypatch) -> None:
    """355 R14: with the factory, the hand gate needs a gate's weight of the pool: in a pool of 4
    (a gate weighing 3 on slots 0 to 2), with slots 1 and 2 held, it waits and gives up; with
    only slot 3 held it runs, on slots 0 to 2."""
    _factory_on(monkeypatch)
    _on_main(repo, "[machine]\nslots = 4\n")
    monkeypatch.setattr(sdlc, "SLOT_WAIT", 0.3)
    common = _common(repo)
    fds = [os.open(common / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT) for k in (1, 2, 3)]
    try:
        assert all(factory._try_lock(fd) for fd in fds)
        code = sdlc.cmd_gate(repo, "008")
        got = capsys.readouterr()
        assert code == 1 and "no 3 gate slots came free" in got.out, got
        assert "waiting for 3 gate slots" in got.err, got.err
        for fd in fds[:2]:
            factory._unlock(fd)
        code = sdlc.cmd_gate(repo, "008")
        out = json.loads(capsys.readouterr().out)
        assert code == 0 and out["slot"] == 0 and out["waited"] == 0.0, out
    finally:
        for fd in fds:
            os.close(fd)


def test_the_hand_gate_admits_by_fixed_weight_alone(repo, capsys, monkeypatch) -> None:
    """366 R14: the hand gate admits by a gate's fixed weight alone. The refusal pins that core
    never admits by the history: with a history that measures the gate light (0.1 cores), and two
    of a pool of 4 slots held, it still needs 3 and gives up on the 2 free. The source check pins
    that core reads neither the history nor the CPU (`getloadavg`)."""
    _factory_on(monkeypatch)
    _on_main(repo, "[machine]\nslots = 4\n")
    monkeypatch.setattr(sdlc, "SLOT_WAIT", 0.3)
    common = _common(repo)
    rows = [{"step": s, "level": "normal", "cores": 0.1, "at": "2026-12-14T00:00:00Z"}
            for s in ("gate", "check") for _ in range(20)]  # fmt: skip
    (common / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\n" for r in rows))
    fds = [os.open(common / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT) for k in (1, 2)]
    try:
        assert all(factory._try_lock(fd) for fd in fds)
        code = sdlc.cmd_gate(repo, "008")
        got = capsys.readouterr()
        assert code == 1 and "no 3 gate slots came free" in got.out, got
    finally:
        for fd in fds:
            os.close(fd)
    # 561 R9: `retro.py` too, whose `tune` gives what each step used from the records alone.
    for name in ("sdlc.py", "run_records.py", "retro.py"):
        path = ROOT / "scripts" / name
        text = path.read_text(encoding="utf-8")
        assert factory.MACHINE_HISTORY not in text and "getloadavg" not in text, path.name


UI_TABLES = [
    None,
    "",
    "ui = 3\n",
    "[ui]\n",
    '[ui]\nserve = "s {port}"\nshoot = "t {url} {out}"\npaths = ["web/"]\n',
    '[ui]\nserve = "s"\nshoot = "  "\npaths = ["web/"]\n',
    '[ui]\nserve = "s"\nshoot = "t"\npaths = []\npages = ["/", "/a b/"]\n',
    '[ui]\nserve = "s"\nshoot = "t"\npaths = ["web/", 3]\nwidths = [[390, 844]]\n',
    '[ui]\nserve = "s"\nshoot = "t"\npaths = ["web/"]\nwidths = [[0, 1]]\npages = "/"\n',
    '[ui]\nserve = "s"\nshoot = "t"\npaths = ["web/"]\nwidths = [[1, true]]\nurl = "u"\n',
    "[ui\n",
]


@pytest.mark.portable
@pytest.mark.parametrize("text", UI_TABLES)
def test_the_ui_copies_are_the_factorys(repo, text) -> None:
    """143 R5: what ship's UI review reads of `[ui]` (complete, pages, widths, paths) is what
    the factory makes of the same base-branch table, and the page names its PNGs are under."""
    _on_main(repo, text)
    _write(repo / ".sdlc" / "factory.toml", '[ui]\nserve = "x"\nshoot = "y"\npaths = ["z/"]\n')
    ours = sdlc._ui_at(repo, "main")
    theirs = factory._ui(repo)[0]
    assert ours["complete"] == factory.ui_complete(theirs), text
    for key in ("pages", "widths", "paths", "serve", "shoot"):
        assert ours[key] == theirs[key], (text, key)
    assert set(sdlc.UI_DEFAULTS) <= set(factory.DEFAULTS["ui"])
    for page in ["/", "/drafts", "/a b/c", "", "?x=1", "../up"]:
        assert sdlc._ui_page_name(page) == factory._page_name(page), page


def test_the_hand_gate_reads_the_machine_as_the_factory_does(repo, monkeypatch) -> None:
    """R3, 355 R14, 475 R2: `[machine] slots` from the base branch, never the checkout, a value the
    factory refuses giving its default, and the same gate weight; `gate_jobs` is read by neither,
    whatever the text, so the gates' turns are always one."""
    monkeypatch.setattr(sdlc, "usable_cores", lambda: 12)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 12)
    seen = []
    for text in [None, "gate_jobs = 3\n", "gate_jobs = 0\n", "gate_jobs = -1\n",
                 'gate_jobs = "2"\n', "gate_jobs = true\n", "gate_jobs = 2.5\n",
                 'mode = "auto"\n', "gate_jobs = [\n", "[machine]\nslots = 4\n",
                 "gate_jobs = 2\n[machine]\nslots = 20\n", "[machine]\nslots = 0\n",
                 '[machine]\nslots = "4"\n', "[machine]\nslots = true\n", "machine = 3\n",
                 "[machine]\nslots = 2.5\n"]:  # fmt: skip
        (repo / ".sdlc" / "factory.toml").unlink(missing_ok=True)
        _on_main(repo, text)
        _write(repo / ".sdlc" / "factory.toml", "gate_jobs = 8\n[machine]\nslots = 99\n")
        ours = sdlc._machine_at(repo, "main")
        assert ours == factory.load_config(repo)[0]["machine"], text
        assert "gate_jobs" not in ours, text
        seen.append((ours["slots"], ours["gate_weight"]))
    assert seen == [*[(12, 9)] * 9, (4, 3), (20, 15), *[(12, 9)] * 5]  # fmt: skip
    # 598 R7: and whether the wide room is open, from the base branch's `[commands]` alone: both
    # `round_check` and `round_remote` named there, never only in the checkout.
    both = 'round_check = "pytest -q tests"\nround_remote = "gh workflow run gate"\n'
    wide = []
    for base, checkout in [
        (both, None), ("", None), ('round_remote = "r"\n', None), ('round_check = "c"\n', None),
        ('round_check = "c"\nround_remote = "  "\n', None), ("round_check = 3\n", None),
        ("", both), (both, ""),
    ]:  # fmt: skip
        (repo / ".sdlc" / "factory.toml").unlink(missing_ok=True)
        _git(repo, "checkout", "-q", "--", ".sdlc/config.toml")
        _git(repo, "checkout", "-q", "main")
        text = f'[git]\nbase = "main"\n[commands]\ncheck = "echo base-ran"\n{base}'
        _write(repo / ".sdlc" / "config.toml", text)
        _git(repo, "add", ".sdlc/config.toml")
        _git(repo, "commit", "-q", "--allow-empty", "-m", "commands")
        _git(repo, "checkout", "-q", NAME)
        if checkout is not None:
            _write(repo / ".sdlc" / "config.toml", f"{text}{checkout}")
        ours = sdlc._machine_at(repo, "main")
        assert ours == factory.load_config(repo)[0]["machine"], (base, checkout)
        wide.append(ours["wide"])
    assert wide == [True, False, False, False, False, False, False, True], wide


def test_the_park_deadline_is_read_as_the_factory_does(repo) -> None:
    """229: `[park] deadline` from the base branch, never the checkout, a value the factory
    refuses giving 60, so `needs_of()` cuts a park where `verdicts` does."""
    seen = []
    for text in [None, "[park]\ndeadline = 10\n", "[park]\ndeadline = 0\n",
                 "[park]\ndeadline = 1441\n", '[park]\ndeadline = "5"\n',
                 "[park]\ndeadline = true\n", "[park]\nexit = 75\n", "park = 3\n",
                 "[park\n"]:  # fmt: skip
        (repo / ".sdlc" / "factory.toml").unlink(missing_ok=True)
        _on_main(repo, text)
        _write(repo / ".sdlc" / "factory.toml", "[park]\ndeadline = 900\n")
        ours = sdlc._park_deadline_at(repo, "main")
        assert ours == factory.parking._park(repo)[0]["deadline"], text
        seen.append(ours)
    assert seen == [60, 10, 60, 60, 60, 60, 60, 60, 60]


def test_a_hand_gate_gives_up_after_its_wait_and_records_nothing(
    repo, capsys, monkeypatch, tmp_path
) -> None:
    """R4: no slot within `SLOT_WAIT`: a refusal naming the limit, exit 1, the record as it was."""
    _factory_on(monkeypatch)
    _on_main(repo, "[machine]\nslots = 1\n")
    _gate(repo, capsys)
    before = (_folder(repo) / sdlc.run_records.HAND_GATE).read_bytes()
    monkeypatch.setattr(sdlc, "SLOT_WAIT", 0.5)
    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
    try:
        code = sdlc.cmd_gate(repo, "008")
        got = capsys.readouterr()
    finally:
        child.kill()
        child.wait()
    assert code == 1
    assert json.loads(got.out)["refusals"] == [
        "no gate slot came free in 0.5 seconds (a pool of 1): nothing was judged, run it again"
    ]
    assert "up to 0.5 seconds" in got.err
    assert (_folder(repo) / sdlc.run_records.HAND_GATE).read_bytes() == before
    assert sdlc._wait_text(sdlc.GATE_TIMEOUT) == "30 minutes"


def test_without_the_factory_the_hand_gate_takes_no_slot(repo, capsys, tmp_path) -> None:
    """R5: no wait, no waiting line, no lock file, even while slot 0 is held."""
    _on_main(repo, "[machine]\nslots = 2\n")
    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
    try:
        files = sorted(_common(repo).glob(SLOT_FILES))
        code = sdlc.cmd_gate(repo, "008")
        got = capsys.readouterr()
        assert sorted(_common(repo).glob(SLOT_FILES)) == files
    finally:
        child.kill()
        child.wait()
    out = json.loads(got.out)
    assert code == 0 and "waiting" not in got.err
    assert (out["waited"], out["slot"]) == (0.0, None)


@pytest.mark.portable
def test_a_killed_hand_gate_frees_its_slot(repo) -> None:
    """R7: the slot is a lock on an open descriptor, freed however its gate ends."""
    import time

    born = time.monotonic()
    child = _hold(HOLD_HAND, str(SDLC_PY), str(repo))
    lock = _common(repo) / "sdlc-factory-gate-0.lock"
    try:
        fd = os.open(lock, os.O_RDWR)
        try:
            assert not factory._try_lock(fd), "held while its gate runs"
        finally:
            os.close(fd)
    finally:
        child.kill()
        child.wait()
    lived = time.monotonic() - born
    with factory.machine_pool.machine_slots(repo, factory.machine_pool.machine_of(1), NAME) as (
        slot,
        waited,
    ):
        assert slot == 0
    # A killed holder's lock may go a moment late, never later than the holder lived (670 R15).
    assert waited <= lived, ("the slot outlived its gate", waited, lived)
    assert lock.is_file()


def test_new_claims_a_number_while_a_hand_gate_waits(repo, tmp_path) -> None:
    """R9: a waiting hand gate holds neither `_main_lock` nor `sdlc.lock`."""
    import threading

    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "built")
    home = tmp_path / "home"
    _write(home / ".claude" / "settings.json", '{"enabledPlugins": {"sdlc-factory@x": true}}\n')
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | {"HOME": str(home)}
    _on_main(repo, "[machine]\nslots = 1\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "--allow-empty", "-m", "on the branch")
    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
    gate = subprocess.Popen(
        [sys.executable, str(SDLC_PY), "gate", "008"], cwd=repo, env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
    )  # fmt: skip
    try:
        line = gate.stderr.readline()
        assert "waiting for a gate slot" in line, line
        took = threading.Event()

        def claim() -> None:
            with sdlc.closing._main_lock(repo):
                took.set()

        threading.Thread(target=claim, daemon=True).start()
        # A bound on a hang, well inside the holder's 60 s: the claim is told by the gate still
        # waiting when it is taken, never by how soon (670 R15).
        assert took.wait(30), "a waiting hand gate blocked `new`"
        assert gate.poll() is None, "taken while the hand gate still waits"
    finally:
        child.kill()
        child.wait()
        out, err = gate.communicate(timeout=30)
    assert gate.returncode == 0 and json.loads(out)["slot"] == 0, (out, err)


# ---------------------------------------------------------------- a factory run at test (145 R7)


def _factory_at(root: Path, stage: str) -> None:
    folder = _folder(root)
    _write(folder / "runs" / "builder.sessions", "s-1\n")
    intent = folder / "intent.md"
    intent.write_text(INTENT.replace("stage: build", f"stage: {stage}"), encoding="utf-8")


def test_the_hand_gate_gates_a_factory_run_at_test_alone(repo, capsys) -> None:
    """145 R7: at `test` a factory run is gated by hand into `build/gate.md`; at `build` or
    `design` it is refused, naming `factory.py gate`."""
    for stage in ("build", "design"):
        _factory_at(repo, stage)
        code = sdlc.cmd_gate(repo, "008")
        out = json.loads(capsys.readouterr().out)
        assert code == 1 and "factory.py gate" in out["refusals"][0], out
        assert not (_folder(repo) / sdlc.run_records.HAND_GATE).exists()
    _factory_at(repo, "test")
    code, out = _gate(repo, capsys)
    assert code == 0 and out["verdict"] == "PASS", out
    assert _record(repo).startswith("GATE: PASS\n")


def test_a_hand_gate_on_a_factory_run_is_counted_in_no_factory_figure(repo, capsys) -> None:
    """145 R7: `gate_fail` counts the factory's round gates alone, never `build/gate.md`."""
    _base_check(repo, "exit 1")
    _factory_at(repo, "test")
    _gate(repo, capsys)
    folder = _folder(repo)
    _write(folder / "decision.md", "DECISION: ESCALATE\n\n- ESCALATED: gate: red\n")
    attempts = "## Attempt 1\n\nVerdict: FAIL\n\n## Attempt 2\n\nVerdict: PASS\n"
    _write(folder / "build" / "round-1.gate.md", f"GATE: PASS\n\n{attempts}")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "built")
    assert _record(repo).startswith("GATE: FAIL")
    assert sdlc.closing._factory_files(repo, NAME)["gate_fail"] == 1


@pytest.mark.portable
def test_the_factorys_hand_build_is_sdlcs(repo) -> None:
    """145: the factory clears a `gate` reason by its copy of the hand gate's build, pinned to
    `sdlc.py`'s on one tree, its folder, counter, untracked files and deletions included."""
    assert factory.hand_build(repo, "main") == sdlc.hand_build(repo, "main")
    _write(_folder(repo) / "notes.md", "# Notes\n")
    _write(repo / ".sdlc" / "last-id", "8\n")
    _write(repo / "src" / "new.py", "y = 1\n")
    (repo / "README.md").unlink()
    assert factory.hand_build(repo, "main") == sdlc.hand_build(repo, "main")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "built")
    assert factory.hand_build(repo, "main") == sdlc.hand_build(repo, "main")


def _body(path: Path, name: str) -> str:
    """Top-level function `name` in `path`, docstring dropped, as `test_windows.py` compares."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    (fn,) = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name]
    if ast.get_docstring(fn) is not None:
        fn.body = fn.body[1:]
    return ast.unparse(fn)


@pytest.mark.portable
@pytest.mark.parametrize("name", ["_hand_digests", "_hand_hash"])
def test_the_factorys_hand_digests_are_sdlcs_word_for_word(name: str) -> None:
    """235 R21: `factory.py` can't import `sdlc.py`, so its copies are pinned body for body."""
    assert _body(Path(factory.__file__), name) == _body(Path(sdlc.__file__), name)


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


@pytest.mark.parametrize("mod", [sdlc, factory], ids=["sdlc", "factory"])
def test_a_path_no_line_can_hold_is_hashed_by_its_bytes(tmp_path: Path, mod) -> None:
    """235 R23: a path holding a newline can't go on `--stdin-paths`: it is the sha256 of its
    bytes, beside the blob id of a plain path. Not portable: Windows has no such path."""
    _git(tmp_path, "init", "-q")
    _write(tmp_path / "a\nb.txt", "odd\n")
    _write(tmp_path / "plain.txt", "plain\n")
    got = mod._hand_digests(tmp_path, ["a\nb.txt", "plain.txt"])
    assert got["a\nb.txt"] == _sha(b"odd\n")
    assert got["plain.txt"] == _git(tmp_path, "hash-object", "plain.txt")


@pytest.mark.portable
@pytest.mark.parametrize("mod", [sdlc, factory], ids=["sdlc", "factory"])
def test_a_failed_hash_object_falls_back_to_the_bytes(tmp_path: Path, monkeypatch, mod) -> None:
    """235 R23: with `hash-object` failing, every present path is the sha256 of its bytes, and a
    deleted one stays `deleted`."""
    (tmp_path / "one.txt").write_bytes(b"one\r\n")
    (tmp_path / "two.txt").write_bytes(b"two\n")

    def failing(argv, *args, **kwargs):
        assert "hash-object" in argv, argv
        return subprocess.CompletedProcess(argv, 1, stdout="", stderr="fatal")

    monkeypatch.setattr(mod.subprocess, "run", failing)
    got = mod._hand_digests(tmp_path, ["one.txt", "two.txt", "gone.txt"])
    assert got == {"one.txt": _sha(b"one\r\n"), "two.txt": _sha(b"two\n"), "gone.txt": "deleted"}


# ---------------------------------------------------------------- the records ledger (199)


def _ledger_rows(root: Path) -> list[dict]:
    path = _common(root) / factory.run_records.RECORDS_LEDGER
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [json.loads(line) for line in lines]


def test_the_hand_gate_vouches_for_its_record(repo, capsys) -> None:
    """199 R1: `sdlc.py gate` puts each version of `build/gate.md` in the factory's ledger before
    it writes it, so the factory reads it as one the script wrote."""
    assert _gate(repo, capsys)[0] == 0
    record = _folder(repo) / sdlc.run_records.HAND_GATE
    want = factory._record_digest(record.read_text(encoding="utf-8"))
    assert _ledger_rows(repo) == [{"change": NAME, "record": "build/gate.md", "sha256": want}]
    assert factory.vouched(repo, _folder(repo), record)
    assert _gate(repo, capsys)[0] == 0
    assert len(_ledger_rows(repo)) == 2 and factory.vouched(repo, _folder(repo), record)


def test_the_hand_gate_refuses_an_unvouched_record(repo, capsys, tmp_path) -> None:
    """199 R7: a `build/gate.md` the script didn't write is never appended to: refused, naming it,
    the file unchanged and the check never run."""
    marker = tmp_path / "ran"
    _base_check(repo, f"touch {marker}")
    record = _folder(repo) / sdlc.run_records.HAND_GATE
    forged = "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\nExit: 0\n"
    _write(record, forged)
    code, out = _gate(repo, capsys)
    assert code == 1 and "build/gate.md isn't a record the script wrote" in out["refusals"][0]
    assert "remove it" in out["refusals"][0], out
    assert not marker.exists() and record.read_text(encoding="utf-8") == forged
    assert _ledger_rows(repo) == []


def test_a_hand_written_hand_gate_clears_nothing(repo, capsys) -> None:
    """199 R6: a green `build/gate.md` on the build as it stands, written by hand on an escalated
    factory run at `test`, leaves the approver's `gate` reasons uncleared; one the script wrote
    clears them."""
    _factory_at(repo, "test")
    folder = _folder(repo)
    _write(folder / "decision.md", "DECISION: ESCALATE\n\n- ESCALATED: gate: red on round 1\n")
    record = folder / sdlc.run_records.HAND_GATE
    build = factory.hand_build(repo, "main")
    _write(record, f"GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: {build}\nExit: 0\n")
    assert factory.read_gate_file(record)["attempts"][-1]["build"] == build, "well formed"
    assert factory.hand_gate_state(repo, folder)["green"] is False
    assert factory.gate_reasons(repo, folder)["reasons"][0]["cleared"] is False
    assert factory.landing.escalation_lines(repo, folder) == ["gate: not cleared"]
    record.unlink()
    assert _gate(repo, capsys)[0] == 0
    assert factory.hand_gate_state(repo, folder)["green"] is True
    assert factory.gate_reasons(repo, folder)["reasons"][0]["cleared"] is True


def test_a_hand_gate_record_forged_while_it_ran_is_never_appended_to(repo, capsys, tmp_path):
    """199 R7: `sdlc.py gate` checks the earlier record again after the slot wait, before it reads
    it: one rewritten by hand while the gate waited or ran is refused and gets no line."""
    assert _gate(repo, capsys)[0] == 0
    rows = _ledger_rows(repo)
    record = _folder(repo) / sdlc.run_records.HAND_GATE
    forged = "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\nExit: 0\n"
    source = tmp_path / "forged.md"
    _write(source, forged)
    _base_check(repo, f"cp {source} {record}")
    code, out = _gate(repo, capsys)
    assert code == 1 and "build/gate.md isn't a record the script wrote" in out["refusals"][0]
    assert record.read_text(encoding="utf-8") == forged and _ledger_rows(repo) == rows


# ---------------------------------------------------------- the machine's share (237)


def _cores(monkeypatch, count: int | None) -> None:
    """Stand in `count` usable cores, whichever way the running Python would count them."""
    monkeypatch.setattr(os, "process_cpu_count", lambda: count, raising=False)
    monkeypatch.delattr(os, "sched_getaffinity", raising=False)
    monkeypatch.setattr(os, "cpu_count", lambda: count)


@pytest.mark.parametrize("factory_on", [True, False], ids=["factory", "no-factory"])
def test_the_hand_gate_gives_its_check_the_share(repo, capsys, monkeypatch, tmp_path, factory_on):
    """237 R4, 355 R14: the hand gate's check runs with `SDLC_CPUS`: a gate's share of the base
    branch's pool while the factory is enabled (a pool of 6 on 18 cores, a gate weighing 4: 12),
    every usable core without it."""
    if factory_on:
        _factory_on(monkeypatch)
    _on_main(repo, "[machine]\nslots = 6\n")
    seen = tmp_path / "cpus"
    _base_check(repo, f'printf %s "$SDLC_CPUS" > "{seen.as_posix()}"')
    _cores(monkeypatch, 18)
    monkeypatch.setenv("SDLC_CPUS", "77")
    code, out = _gate(repo, capsys)
    assert code == 0, out
    assert seen.read_text(encoding="utf-8") == ("12" if factory_on else "18")


@pytest.mark.portable
def test_the_share_copies_are_the_factorys(monkeypatch) -> None:
    """237 R5, 355 R11: the variable's name, the usable cores, and the share for the same cores,
    weight and pool."""
    assert sdlc.SDLC_CPUS == factory.SDLC_CPUS == "SDLC_CPUS"
    for cores in (None, 1, 3, 18, 64):
        _cores(monkeypatch, cores)
        assert sdlc.usable_cores() == factory.machine_pool.usable_cores(), cores
        for weight, slots in ((1, 1), (1, 4), (3, 4), (7, 10), (48, 64), (2, 100)):
            ours, theirs = (
                sdlc.machine_share(weight, slots),
                factory.machine_pool.machine_share(weight, slots),
            )
            assert ours == theirs, (cores, weight, slots)
    monkeypatch.delattr(os, "process_cpu_count", raising=False)
    monkeypatch.setattr(os, "sched_getaffinity", lambda pid: {0, 1, 2, 3}, raising=False)
    assert sdlc.usable_cores() == factory.machine_pool.usable_cores() == 4


# ---------------------------------------------------------- memory pressure (237 R10, R11)

HAND_MEMORY_LINE = f"{NAME}: waiting for memory (the machine reports memory pressure), up to "


def _readings(monkeypatch, *values) -> list[float]:
    """Stand in sdlc's `memory_pressure()` giving `values` in turn, the last for good; returns
    the times each reading was taken."""
    left, taken = list(values), []

    def read():
        taken.append(time.time())
        return left.pop(0) if len(left) > 1 else left[0]

    monkeypatch.setattr(sdlc, "memory_pressure", read)
    return taken


@pytest.mark.parametrize("factory_on", [True, False], ids=["factory", "no-factory"])
def test_a_hand_gate_waits_while_memory_is_short(repo, capsys, monkeypatch, tmp_path, factory_on):
    """237 R10: with the factory, under pressure the hand gate says why once, naming its limit,
    and runs the check only once the reading clears; without it, it takes no slot and reads no
    memory, as before."""
    if factory_on:
        _factory_on(monkeypatch)
    _on_main(repo, "[machine]\nslots = 1\n")
    started = tmp_path / "started"
    _stamp_check(repo, started)
    monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.2)
    taken = _readings(monkeypatch, True, True, True, False)
    capsys.readouterr()
    code = sdlc.cmd_gate(repo, "008")
    got = capsys.readouterr()
    out = json.loads(got.out)
    assert code == 0 and out["verdict"] == "PASS", got
    if not factory_on:
        assert not taken and "waiting" not in got.err and out["waited"] == 0.0, got
        return
    assert got.err.count(HAND_MEMORY_LINE + "30 minutes") == 1, got.err
    assert len(taken) == 4 and float(started.read_text()) >= taken[-1]
    assert out["waited"] >= 0.5, out


def test_a_hand_gate_past_its_memory_wait_refuses(repo, capsys, monkeypatch, tmp_path) -> None:
    """237 R10: still short of memory at `SLOT_WAIT`, the hand gate refuses, runs nothing, and
    leaves the record untouched."""
    _factory_on(monkeypatch)
    _on_main(repo, "[machine]\nslots = 1\n")
    stamp = tmp_path / "ran"
    _base_check(repo, f'touch "{stamp.as_posix()}"')
    monkeypatch.setattr(sdlc, "SLOT_WAIT", 0.3)
    monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
    _readings(monkeypatch, True)
    capsys.readouterr()
    code, out = _gate(repo, capsys)
    assert code == 1, out
    why = out["refusals"][0]
    assert why.startswith("the machine stayed short of memory for 0.3 seconds"), why
    assert why.endswith("nothing was judged, run it again"), why
    assert not stamp.exists() and not (_folder(repo) / sdlc.run_records.HAND_GATE).exists()
    assert issubclass(sdlc.MemoryTimeout, sdlc.SlotTimeout)


@pytest.mark.portable
def test_the_memory_copies_are_the_factorys() -> None:
    """237 R11: sdlc's reading agrees with the factory's on every sample, and the poll and the
    thresholds are the same."""
    for system, text, pressure in PRESSURE_SAMPLES:
        got = sdlc.pressure_of(system, text)
        assert got is factory.machine_pool.pressure_of(system, text) is pressure, (system, text)
    names = ("MEMORY_POLL", "MEMORY_PSI", "MEMORY_FREE", "MEMORY_LOAD", "MACOS_PRESSURE",
             "NO_MEMORY_READING")  # fmt: skip
    for name in names:
        assert getattr(sdlc, name) == getattr(factory, name), name
    theirs = _source_of("memory_pressure", factory.machine_pool)
    theirs = re.sub(r"(?<![\w.])factory\.(?!py\b)", "", theirs)  # 491: the module's reach
    assert _source_of("memory_pressure", sdlc).split() == theirs.split()


def _source_of(name: str, module) -> str:
    """The source of `module`'s top-level function `name`, read from its file: `conftest.py`
    stands a lambda in for the loaded `memory_pressure()`."""
    text = Path(module.__file__).read_text(encoding="utf-8")
    node = next(n for n in ast.parse(text).body if getattr(n, "name", None) == name)
    return "".join(text.splitlines(keepends=True)[node.lineno - 1 : node.end_lineno])


@pytest.mark.real_memory
@pytest.mark.portable
def test_the_hand_gates_reading_follows_the_suites_switch(monkeypatch) -> None:
    """239: the hand gate's copy reads nothing while `SDLC_NO_MEMORY_READING` is `1`, as the
    factory's does, even where the machine says pressure."""
    monkeypatch.setattr(sdlc, "pressure_of", lambda system, text: True)
    monkeypatch.setattr(sdlc.sys, "platform", "darwin")
    monkeypatch.setattr(
        sdlc.subprocess, "run", lambda *a, **k: subprocess.CompletedProcess(a, 0, "4\n", "")
    )
    assert sdlc.memory_pressure() is True
    monkeypatch.setenv(sdlc.NO_MEMORY_READING, "1")
    assert sdlc.memory_pressure() is None


# A child waiting for one slot as `factory.machine_pool.machine_slots()` does at `argv[3]`'s
# level, or through `sdlc._hand_slot()` when `argv[3]` is `hand`, saying when it got it and
# holding it a moment.
WAIT_TURN = """\
import importlib.util, sys, time
from pathlib import Path
spec = importlib.util.spec_from_file_location("child", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
if sys.argv[3] == "hand":
    one = {"slots": 1, "gate_weight": 1}
    slot = mod._hand_slot(Path(sys.argv[2]), one, "008-reopen-drafts", 60)
else:
    one = mod.machine_pool.machine_of(1)
    slot = mod.machine_pool.machine_slots(Path(sys.argv[2]), one, "009-landing", "gate", sys.argv[3])
with slot:
    print(f"got {sys.argv[3]} {time.time()!r}", flush=True)
    time.sleep(0.3)
"""  # noqa: E501


def _tickets_in(root: Path) -> int:
    return len(list(_common(root).glob(sdlc.run_records.TICKET_GLOB)))


def _until(what) -> None:
    end = time.monotonic() + 20
    while not what():
        assert time.monotonic() < end, "timed out waiting"
        time.sleep(0.05)


def test_the_hand_gate_waits_its_turn(repo, tmp_path) -> None:
    """309 R14: a hand gate waiting first keeps a ticket at `normal` with its change's dependents
    and says its place, and a landing's gate that came later takes the freed slot ahead of it;
    both tickets are gone after."""
    _write(repo / ".sdlc" / "work" / "010-waits" / "intent.md",
           "---\nid: 010\nstage: build\ndepends_on: [008]\n---\n\n# 010\n")  # fmt: skip
    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
    waiters = []
    try:
        waiters.append(subprocess.Popen(
            [sys.executable, "-c", WAIT_TURN, str(SDLC_PY), str(repo), "hand"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
        ))  # fmt: skip
        _until(lambda: _tickets_in(repo) == 1)
        (path,) = _common(repo).glob(sdlc.run_records.TICKET_GLOB)
        ticket = sdlc.run_records.read_ticket(path.read_text(encoding="utf-8"))
        assert (ticket["change"], ticket["level"], ticket["dependents"]) == (NAME, "normal", 1)
        assert ticket["turn"] is True, "370 R9: the hand gate's ticket needs a turn"
        # Past its `SLOT_GRACE`, so it has said its place before the landing comes.
        time.sleep(1.0)
        waiters.append(subprocess.Popen(
            [sys.executable, "-c", WAIT_TURN, str(FACTORY_PY), str(repo), "land"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
        ))  # fmt: skip
        _until(lambda: _tickets_in(repo) == 2)
        # Polls enough for the hand gate to see the landing ahead of it before the slot frees.
        time.sleep(1.0)
    finally:
        child.kill()
        child.wait()
    got, errs = [], []
    for w in waiters:
        out, err = w.communicate(timeout=60)
        assert w.returncode == 0, (out, err)
        _, who, when = out.split()
        got.append((float(when), who))
        errs.append(err)
    assert min(got)[1] == "land", got
    said = [line.split(" waited")[0] for line in errs[0].splitlines() if " in line " in line]
    assert said[:2] == [
        f"{NAME}: place {place} in line for a gate slot (normal; 1 open changes wait on it;"
        for place in (1, 2)
    ], errs[0]
    assert not list(_common(repo).glob("sdlc-factory-gate-ticket-*")), "a ticket was left"


def test_the_hand_gate_counts_its_dependents(repo) -> None:
    """309 R14: the hand gate's ticket carries the open changes waiting on its change, by their
    `depends_on:` and `runs/held.md`, each once, never a dropped one or the change itself."""
    work = repo / ".sdlc" / "work"
    for name, front, held in [
        ("010-waits", "stage: build\ndepends_on: [008]\n", None),
        ("011-held", "stage: plan\n", "8"),
        ("012-both", "stage: plan\ndepends_on: [8]\n", "008"),
        ("013-dropped", "stage: dropped\ndepends_on: [008]\n", None),
        ("014-prefix", "stage: build\ndepends_on: [80]\n", None),
    ]:
        _write(work / name / "intent.md", f"---\nid: {name[:3]}\n{front}---\n\n# {name}\n")
        if held:
            _write(work / name / "runs" / "held.md", f"HELD: {held}\n")
    assert sdlc._hand_dependents(repo, NAME) == 3


def _ticket_count(repo: Path) -> int:
    return len(list(_common(repo).glob("sdlc-factory-gate-ticket-*")))


def test_the_hand_gate_honours_the_urgent_file(repo) -> None:
    """309 R14, C2: a change the person marked urgent ranks `urgent` in the queue the hand gate,
    `status` and the board read, ahead of an older `normal` ticket with more dependents."""
    common = _common(repo)
    older = sdlc._take_ticket(common, "009-older", 3, 1)
    mine = sdlc._take_ticket(common, NAME, 0, 1)
    try:
        assert [q["change"] for q in sdlc.gate_queue(repo)] == ["009-older", NAME]
        (common / sdlc.run_records.URGENT_FILE).write_text(
            json.dumps({"changes": {NAME: "2026-12-08T10:00:00Z"}}), encoding="utf-8"
        )
        queue = sdlc.gate_queue(repo)
        assert [(q["change"], q["level"]) for q in queue] == [
            (NAME, "urgent"), ("009-older", "normal")
        ], queue  # fmt: skip
    finally:
        for token, fd in (older, mine):
            sdlc._drop_ticket(common, token, fd)


def _dead_ahead(repo: Path) -> None:
    """A `land` ticket whose lock no process holds, as a gate killed mid-wait leaves it."""
    common = _common(repo)
    records = sdlc.run_records
    (common / records.TICKET_NAME.format("1-dead")).write_text(
        json.dumps({"change": "009-gone", "level": "land", "dependents": 0, "pid": 1,
                    "since": 1.0}), encoding="utf-8",
    )  # fmt: skip
    (common / records.TICKET_LOCK.format("1-dead")).write_text("", encoding="utf-8")


def test_the_hand_gate_takes_its_ticket_away_on_every_way_out(repo, tmp_path, monkeypatch):
    """309 R14, R9, C3: a hand gate that gives up on a slot or on memory leaves no ticket, and a
    dead ticket ahead of it is removed while it waits."""
    _dead_ahead(repo)
    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
    try:
        with pytest.raises(sdlc.SlotTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
            pass
    finally:
        child.kill()
        child.wait()
    assert _ticket_count(repo) == 0, "a slot timeout, or the dead ticket, left a file"
    _dead_ahead(repo)
    monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.1)
    monkeypatch.setattr(sdlc, "memory_pressure", lambda: True)
    with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
        pass
    assert _ticket_count(repo) == 0, "a memory timeout, or the dead ticket, left a file"


def test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait(
    repo, capsys, monkeypatch
) -> None:
    """317, for 309 R12: `_hand_slot()` as `machine_slots()`: two slots, the one past the turn
    held, a live ticket ahead dropped just after the hand gate's own appears. Within `SLOT_GRACE`
    it takes the free turn with no wait and says nothing; with no grace it would say it waits."""
    monkeypatch.setattr(sdlc, "SLOT_GRACE", 5.0)
    where = _common(repo)
    taken = os.open(where / sdlc.SLOT_NAME.format(1), os.O_RDWR | os.O_CREAT, 0o644)
    token, fd = factory.machine_pool._take_ticket(where, "009-ahead", "land", 0)

    def drop() -> None:
        _until(lambda: _tickets_in(repo) == 2)
        factory.machine_pool._drop_ticket(where, token, fd)

    thread = threading.Thread(target=drop)
    try:
        assert sdlc._try_lock(taken)
        thread.start()
        with sdlc._hand_slot(repo, HAND_TWO, NAME, 60) as (slot, waited):
            assert (slot, waited) == (0, 0.0)
    finally:
        thread.join(timeout=30)
        os.close(taken)
    assert capsys.readouterr().err == ""
    assert _ticket_count(repo) == 0


def test_a_hand_gate_with_no_turn_free_never_reads_memory(repo, capsys, monkeypatch) -> None:
    """355 R10: `_hand_slot()` as `machine_slots()`: with the only gate turn held and the rest of
    the pool free, it waits on the slot and gives up on it, never reading memory."""
    monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
    reads = []
    monkeypatch.setattr(sdlc, "memory_pressure", lambda: reads.append(1) or True)
    machine = {"slots": 10, "gate_weight": 7}
    taken = os.open(_common(repo) / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
    try:
        assert sdlc._try_lock(taken)
        with pytest.raises(sdlc.SlotTimeout) as raised, sdlc._hand_slot(repo, machine, NAME, 0.5):
            pass
    finally:
        os.close(taken)
    assert not isinstance(raised.value, sdlc.MemoryTimeout) and not reads
    assert "memory" not in capsys.readouterr().err
    assert _ticket_count(repo) == 0


def test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for(
    repo, capsys, monkeypatch
) -> None:
    """720: with a limit of 0, past at the first look on any machine, a hand gate that gives up
    on a held slot, or on memory with its slot free, has said first what it waited for, as
    `machine_slots()` does, and leaves no ticket."""
    where = _common(repo)
    taken = os.open(where / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
    try:
        assert sdlc._try_lock(taken)
        with pytest.raises(sdlc.SlotTimeout) as raised, sdlc._hand_slot(repo, HAND_ONE, NAME, 0):
            pass
    finally:
        os.close(taken)
    assert not isinstance(raised.value, sdlc.MemoryTimeout)
    err = capsys.readouterr().err.splitlines()
    assert err[:1] == [f"{NAME}: waiting for a gate slot (1 of 1 in use), up to 0 seconds"], err
    assert _ticket_count(repo) == 0
    monkeypatch.setattr(sdlc, "memory_pressure", lambda: True)
    with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0):
        pass
    err = capsys.readouterr().err.splitlines()
    assert err == [HAND_MEMORY_LINE + "0 seconds"], err
    assert _ticket_count(repo) == 0


def test_a_hand_gate_behind_the_head_waits_on_memory(repo, capsys, monkeypatch) -> None:
    """317: `_hand_slot()` as `machine_slots()`: under pressure, behind the head with a slot free,
    it says, and gives up on, memory (`MemoryTimeout`), never a busy slot; with every slot held it
    still waits on the slot."""
    monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
    monkeypatch.setattr(sdlc, "memory_pressure", lambda: True)
    where = _common(repo)
    slot_line = f"{NAME}: waiting for a gate slot (1 of 1 in use), up to 0.5 seconds"
    token, fd = factory.machine_pool._take_ticket(where, "009-ahead", "land", 0)
    try:
        with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
            pass
        err = capsys.readouterr().err.splitlines()
        assert err == [HAND_MEMORY_LINE + "0.5 seconds"], err
        taken = os.open(where / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
        try:
            assert sdlc._try_lock(taken)
            with (
                pytest.raises(sdlc.SlotTimeout) as raised,
                sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5),
            ):
                pass
        finally:
            os.close(taken)
        assert not isinstance(raised.value, sdlc.MemoryTimeout)
        err = capsys.readouterr().err.splitlines()
        assert err[0] == slot_line and not any("memory" in line for line in err), err
    finally:
        factory.machine_pool._drop_ticket(where, token, fd)
    assert _ticket_count(repo) == 0


# ---------------------------------------------------------------- 374: the hand gate on the board

HAND_FOUR = {"slots": 4, "gate_weight": 3}


def _hold_files(repo: Path) -> list[Path]:
    return sorted(_common(repo).glob("sdlc-factory-gate-hold-*"))


def test_the_hand_gates_slots_count_as_used(repo, monkeypatch) -> None:
    """374 R14: while the hand gate holds its slots, it keeps a hold in the factory's shape, so
    `machine_use()` counts its weight in `used` and under `gate`, and the factory reads it; it is
    gone once the block ends, by an exception too."""
    monkeypatch.setattr(sdlc, "usable_cores", lambda: 8)
    with sdlc._hand_slot(repo, HAND_FOUR, NAME, 60) as (slot, waited):
        use = sdlc.machine_use(repo)
        assert (use["used"], use["by_kind"]) == (3, {"gate": 3}), use
        assert use["by_admission"] == {"fit": 0, "weight": 3}, use
        [path] = _common(repo).glob(sdlc.run_records.HOLD_GLOB)
        hold = factory.run_records.read_hold(path.read_text(encoding="utf-8"))
        assert (hold["change"], hold["kind"], hold["step"], hold["weight"]) == (
            NAME, "gate", "gate", 3
        ), hold  # fmt: skip
        assert hold["slots"] == [0, 1, 2] and slot == 0 and hold["admitted"] == "weight"
        assert hold["cores"] == sdlc.machine_share(3, 4) == 6, hold
    assert _hold_files(repo) == []
    with pytest.raises(RuntimeError), sdlc._hand_slot(repo, HAND_FOUR, NAME, 60):
        assert len(_hold_files(repo)) == 2
        raise RuntimeError("the check failed")
    assert _hold_files(repo) == []


def test_the_hand_gates_wait_shows_its_cause(repo, monkeypatch) -> None:
    """374 R15: a waiting hand gate's ticket says why it waits: `slots` while its slot is held,
    then `memory` once the slot is free and memory short; once it says a cause, `gate_queue()`
    never shows `unknown` for it."""
    monkeypatch.setattr(sdlc, "SLOT_GRACE", 0.0)
    monkeypatch.setattr(sdlc, "SLOT_POLL", 0.05)
    monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
    short = {"now": False}
    monkeypatch.setattr(sdlc, "memory_pressure", lambda: short["now"])
    taken = os.open(_common(repo) / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
    seen: list[str] = []
    done: list[object] = []

    def gate() -> None:
        try:
            with sdlc._hand_slot(repo, HAND_ONE, NAME, 20) as got:
                done.append(got)
        except Exception as e:  # noqa: BLE001 - the thread's failure is the test's
            done.append(e)

    def watch(until) -> None:
        end = time.monotonic() + 20
        while not until():
            assert time.monotonic() < end, f"timed out; saw {seen}"
            seen.extend(q["cause"] for q in sdlc.gate_queue(repo) if q["change"] == NAME)
            time.sleep(0.02)

    thread = threading.Thread(target=gate)
    try:
        assert sdlc._try_lock(taken)
        thread.start()
        watch(lambda: "slots" in seen)
        short["now"] = True
        sdlc._slot_unlock(taken)
        watch(lambda: "memory" in seen)
        short["now"] = False
        thread.join(timeout=30)
    finally:
        os.close(taken)
    assert done and not isinstance(done[0], Exception), done
    shown = [c for i, c in enumerate(seen) if i == 0 or c != seen[i - 1]]
    while shown and shown[0] == "unknown":
        shown.pop(0)
    assert shown == ["slots", "memory"], seen
    assert _ticket_count(repo) == 0 and _hold_files(repo) == []


@pytest.mark.portable
def test_the_hold_copies_are_the_factorys(repo) -> None:
    """374 R16: a hold core writes reads through `factory.run_records.read_hold()` as one
    `machine_slots()` writes for a gate does, the same fields; the factory's `_clear_dead_holds()`
    leaves a live one and removes one whose lock is let go; a ticket core notes with a cause reads
    through `factory.run_records.read_ticket()` with that cause, every other field kept."""
    common = _common(repo)
    with factory.machine_pool.machine_slots(
        repo, factory.machine_pool.machine_of(4), "009-other", "gate"
    ):
        [path] = common.glob(factory.run_records.HOLD_GLOB)
        theirs = json.loads(path.read_text(encoding="utf-8"))
    with sdlc._hand_slot(repo, HAND_FOUR, NAME, 60):
        [path] = common.glob(factory.run_records.HOLD_GLOB)
        hold = json.loads(path.read_text(encoding="utf-8"))
    assert set(hold) == set(theirs), "the hand gate's hold has the factory's fields"
    token, fd = sdlc._take_hold(common, hold)
    assert token is not None
    read = factory.run_records.read_hold(
        (common / factory.run_records.HOLD_NAME.format(token)).read_text("utf-8")
    )
    assert read == sdlc.run_records.read_hold(json.dumps(hold)) and read["weight"] == 3
    assert (read["kind"], read["step"], read["admitted"]) == ("gate", "gate", "weight")
    factory.machine_pool._clear_dead_holds(common)
    assert (common / factory.run_records.HOLD_NAME.format(token)).exists(), (
        "a live hold was cleared"
    )
    sdlc._slot_unlock(fd)
    os.close(fd)
    factory.machine_pool._clear_dead_holds(common)
    assert not list(common.glob("sdlc-factory-gate-hold-*")), "a dead hold stayed"
    ticket, ticket_fd = sdlc._take_ticket(common, NAME, 2, 3)
    try:
        before = json.loads(
            (common / factory.run_records.TICKET_NAME.format(ticket)).read_text("utf-8")
        )
        for cause in factory.run_records.TICKET_CAUSES:
            sdlc._note_cause(common, ticket, cause)
            text = (common / factory.run_records.TICKET_NAME.format(ticket)).read_text(
                encoding="utf-8"
            )
            assert factory.run_records.read_ticket(text)["cause"] == cause
            assert json.loads(text) == {**before, "cause": cause}
    finally:
        sdlc._drop_ticket(common, ticket, ticket_fd)
    assert not list(common.glob(".sdlc-factory-tmp-*")), "a temp file stayed"


def test_a_hold_that_cant_be_kept_never_fails_the_gate(repo, monkeypatch) -> None:
    """374 R14: a hold whose write fails leaves neither its lock nor its content, and the hand
    gate still takes its slots and runs its block."""
    real = sdlc._replace_json

    def refuse(common, path, data):
        if path.name.startswith("sdlc-factory-gate-hold-"):
            raise OSError("read-only")
        real(common, path, data)

    monkeypatch.setattr(sdlc, "_replace_json", refuse)
    with sdlc._hand_slot(repo, HAND_FOUR, NAME, 60) as (slot, waited):
        assert (slot, waited) == (0, 0.0)
        assert _hold_files(repo) == [], "a hold that couldn't be kept left a file"
    assert _hold_files(repo) == [] and _ticket_count(repo) == 0


def test_a_cause_for_a_ticket_gone_or_unread_is_dropped(repo) -> None:
    """374 R15: noting a cause on a ticket that is gone, or that won't read as an object, raises
    nothing and writes nothing."""
    common = _common(repo)
    sdlc._note_cause(common, "1-gone", "slots")
    assert not (common / factory.run_records.TICKET_NAME.format("1-gone")).exists()
    for text in ("{not json", "[1]"):
        path = common / factory.run_records.TICKET_NAME.format("1-odd")
        path.write_text(text, encoding="utf-8")
        sdlc._note_cause(common, "1-odd", "memory")
        assert path.read_text(encoding="utf-8") == text
        path.unlink()
    assert not list(common.glob(".sdlc-factory-tmp-*"))


# ---------------------------------------------------------------- 665: which wait it is


def test_a_new_ticket_says_deciding(repo) -> None:
    """665 R3: the hand gate's ticket starts as `deciding`, naming its step, and `status` reads it
    so until its first check; one with neither wait nor cause still reads `cause unknown`."""
    common = _common(repo)
    token, fd = sdlc._take_ticket(common, NAME, 0, 1)
    try:
        path = common / sdlc.run_records.TICKET_NAME.format(token)
        written = json.loads(path.read_text(encoding="utf-8"))
        assert (written.get("wait"), written.get("step")) == ({"kind": "deciding"}, "hand-gate")
        [row] = sdlc.gate_queue(repo)
        assert (row["said"], row["step"]) == ("deciding", "hand gate"), row
        path.write_text(json.dumps({k: v for k, v in written.items() if k != "wait"}))
        assert sdlc.gate_queue(repo)[0]["said"] == "cause unknown"
    finally:
        sdlc._drop_ticket(common, token, fd)


def test_the_hand_gate_says_which_wait(repo, monkeypatch) -> None:
    """665 R15: behind a factory gate holding the gates' turn the hand gate's ticket says
    `turn-held`, naming that gate's change and step; once the turn is free and memory short,
    `mem-unread`, beside its `memory` cause, never a CPU wait."""
    monkeypatch.setattr(sdlc, "SLOT_GRACE", 0.0)
    monkeypatch.setattr(sdlc, "SLOT_POLL", 0.05)
    monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
    short = {"now": False}
    monkeypatch.setattr(sdlc, "memory_pressure", lambda: short["now"])
    seen: list[tuple] = []
    done: list[object] = []

    def gate() -> None:
        try:
            with sdlc._hand_slot(repo, HAND_ONE, NAME, 20) as got:
                done.append(got)
        except Exception as e:  # noqa: BLE001 - the thread's failure is the test's
            done.append(e)

    def watch(until) -> None:
        end = time.monotonic() + 20
        while not until():
            assert time.monotonic() < end, f"timed out; saw {sorted(set(seen))}"
            for path in _common(repo).glob(sdlc.run_records.TICKET_GLOB):
                with contextlib.suppress(OSError, ValueError):
                    data = json.loads(path.read_text(encoding="utf-8"))
                    if data.get("change") == NAME:
                        seen.append((data.get("cause"), json.dumps(data.get("wait"))))
            time.sleep(0.02)

    holder = {"change": "009-other", "step": "round-check"}
    turn_held = ("slots", json.dumps({"kind": "turn-held", "holder": holder}))
    unread = ("memory", json.dumps({"kind": "mem-unread"}))
    thread = threading.Thread(target=gate)
    with factory.machine_pool.machine_slots(repo, factory.machine_pool.machine_of(1), "009-other"):
        thread.start()
        watch(lambda: turn_held in seen)
        short["now"] = True
    watch(lambda: unread in seen)
    short["now"] = False
    thread.join(timeout=30)
    assert done and not isinstance(done[0], Exception), done
    assert {pair for pair in seen if pair[0]} == {turn_held, unread}, sorted(set(seen))
