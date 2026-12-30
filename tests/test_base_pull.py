"""681: opening a change and ship's base start from the remote's base.

`closing.pull_base()` fetches the base branch from `[release] remote` and fast-forwards the local
one when it is strictly behind, the main checkout has it out and is clean, before `new --worktree`,
`base` and `resolve` (its start). Every other case leaves the base and says why. Each test runs
against a scratch repo whose `origin` is a local bare repo, so none reaches the network.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import time
from pathlib import Path

import intents
import pytest
from factory_helpers import factory, sdlc

closing = sdlc.closing
PULL_KEYS = {"remote", "branch", "state", "from", "to", "commits", "why", "command"}
BASE_KEYS = {"change", "branch", "behind", "action", "from", "to", "undo", "reason", "resolvable"}
PULL_WORDS = ("pulled", "ahead", "left")


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", errors="replace",
        check=True,
    )  # fmt: skip
    return out.stdout.strip()


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _repo(tmp_path: Path, remote: bool = True, extra: dict[str, str] | None = None) -> Path:
    """A host on `main` that ignores its change worktrees, with `origin` a bare repo holding its
    `main` when `remote`."""
    root = tmp_path / "repo"
    _write(root / ".gitignore", ".claude/worktrees/\n")
    _write(root / "README.md", "a repo\n")
    for rel, text in (extra or {}).items():
        _write(root / rel, text)
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    if remote:
        bare = tmp_path / "origin.git"
        _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
        _git(root, "remote", "add", "origin", str(bare))
        _git(root, "push", "-q", "origin", "main")
    return root


def _remote_moves(tmp_path: Path, files: dict[str, str] | None = None, message: str = "") -> str:
    """A teammate's commit pushed to `origin`'s `main`: its sha."""
    mate = tmp_path / "mate"
    if not mate.is_dir():
        _git(tmp_path, "clone", "-q", str(tmp_path / "origin.git"), str(mate))
    _git(mate, "pull", "-q", "--ff-only")
    for rel, text in (files or {f"mate-{time.monotonic_ns()}.txt": "theirs\n"}).items():
        _write(mate / rel, text)
    _git(mate, "add", "-A")
    _git(mate, "commit", "-q", "-m", message or "a teammate's change")
    _git(mate, "push", "-q", "origin", "main")
    return _git(mate, "rev-parse", "HEAD")


def _new(root: Path, capsys, *args, **kwargs) -> tuple[int, str]:
    capsys.readouterr()
    code = sdlc.cmd_new(root, "thing", 1, None, *args, **kwargs)
    return code, capsys.readouterr().out


def _pull_lines(out: str) -> list[str]:
    return [ln for ln in out.splitlines() if ln.split()[:1] and ln.split()[0] in PULL_WORDS]


def _opened(root: Path, capsys) -> Path:
    code, out = _new(root, capsys, worktree=True)
    assert code == 0, out
    return root / ".claude" / "worktrees" / "001-thing"


def _base(tree: Path, capsys) -> tuple[int, dict]:
    capsys.readouterr()
    code = sdlc.cmd_base(tree, "001")
    return code, json.loads(capsys.readouterr().out)


def _fetches(monkeypatch) -> list[tuple[str, ...]]:
    """Every `_ask_remote` call from here on, each still made."""
    seen, ask = [], closing._ask_remote

    def spy(main, *args, **more):
        seen.append(args)
        return ask(main, *args, **more)

    monkeypatch.setattr(closing, "_ask_remote", spy)
    return seen


def test_new_branches_from_the_base_the_remote_moved(tmp_path: Path, capsys) -> None:
    """R1: the worktree branches from the remote's tip, the local base pulled to it first."""
    root = _repo(tmp_path)
    old = _git(root, "rev-parse", "main")
    _remote_moves(tmp_path)
    tip = _remote_moves(tmp_path)
    tree = _opened(root, capsys)
    assert _git(tree, "rev-parse", "HEAD^{}") == tip != old
    assert _git(root, "rev-parse", "main") == tip


def test_base_pulls_before_it_brings_the_branch_up(tmp_path: Path, capsys) -> None:
    """R2: a change current with the stale base is brought up to the remote's tip."""
    root = _repo(tmp_path)
    tree = _opened(root, capsys)
    tip = _remote_moves(tmp_path)
    code, out = _base(tree, capsys)
    assert code == 0 and out["action"] == "fast-forwarded" and out["behind"] == 1, out
    assert _git(tree, "rev-parse", "HEAD") == tip == _git(root, "rev-parse", "main")
    assert out["pull"]["state"] == "pulled" and out["pull"]["commits"] == 1, out


def _ahead(root: Path, tmp_path: Path) -> None:
    name = f"ours-{time.monotonic_ns()}.txt"
    _write(root / name, "ours\n")
    _git(root, "add", name)
    _git(root, "commit", "-q", "-m", "ours, unpushed")


def _diverged(root: Path, tmp_path: Path) -> None:
    _remote_moves(tmp_path)
    _ahead(root, tmp_path)


@pytest.mark.parametrize("state", ["current", "pulled", "ahead", "left"])
def test_base_reports_the_pull(tmp_path: Path, capsys, state: str) -> None:
    """R4: every key, whatever the state; `why` only where the base was left."""
    root = _repo(tmp_path)
    tree = _opened(root, capsys)
    if state == "pulled":
        _remote_moves(tmp_path)
    elif state == "ahead":
        _ahead(root, tmp_path)
    elif state == "left":
        _diverged(root, tmp_path)
    pull = _base(tree, capsys)[1]["pull"]
    assert set(pull) == PULL_KEYS and pull["state"] == state, pull
    assert pull["remote"] == "origin" and pull["branch"] == "main"
    assert (pull["why"] is None) is (state in ("current", "pulled")), pull
    assert pull["command"] is None
    assert pull["to"] == _git(root, "rev-parse", "main")


def _untracked_in_the_way(root: Path, tmp_path: Path) -> None:
    _remote_moves(tmp_path, {"clash.txt": "theirs\n"})
    _write(root / "clash.txt", "ours, untracked\n")


def _no_base_there(root: Path, tmp_path: Path) -> None:
    _git(tmp_path / "origin.git", "update-ref", "-d", "refs/heads/main")


def _fetch_fails(root: Path, tmp_path: Path) -> None:
    _git(root, "remote", "set-url", "origin", str(tmp_path / "nowhere.git"))


def _off_the_base(root: Path, tmp_path: Path) -> None:
    _remote_moves(tmp_path)
    _git(root, "checkout", "-q", "-b", "elsewhere")


def _dirty(root: Path, tmp_path: Path) -> None:
    _remote_moves(tmp_path)
    _write(root / "README.md", "edited, uncommitted\n")


LEFT = {
    "another branch": _off_the_base,
    "uncommitted": _dirty,
    "diverged": _diverged,
    "fetch fails": _fetch_fails,
    "no base there": _no_base_there,
    "untracked in the way": _untracked_in_the_way,
}


@pytest.mark.parametrize("case", LEFT)
def test_a_pull_that_cant_move_the_base_leaves_it_and_says_why(
    tmp_path: Path, capsys, case: str
) -> None:
    """R5: the base unmoved, `left` with why, and `base` exits as it would with no remote."""
    root = _repo(tmp_path)
    tree = _opened(root, capsys)
    LEFT[case](root, tmp_path)
    before, head = _git(root, "rev-parse", "main"), _git(root, "rev-parse", "HEAD")
    code, out = _base(tree, capsys)
    assert code == 0, out
    assert _git(root, "rev-parse", "main") == before
    assert _git(root, "rev-parse", "HEAD") == head, "the main checkout's branch moved"
    assert out["pull"]["state"] == "left" and out["pull"]["why"], out


def test_an_ahead_base_is_left_and_counted(tmp_path: Path, capsys) -> None:
    """R6: a local base the remote's tip is an ancestor of is `ahead`, counted and left."""
    root = _repo(tmp_path)
    tree = _opened(root, capsys)
    _ahead(root, tmp_path)
    _ahead(root, tmp_path)
    before = _git(root, "rev-parse", "main")
    pull = _base(tree, capsys)[1]["pull"]
    assert pull["state"] == "ahead" and pull["commits"] == 2, pull
    assert _git(root, "rev-parse", "main") == before


def test_a_current_base_says_nothing_from_new(tmp_path: Path, capsys) -> None:
    """R6: equal tips are `current`, which `new` prints nothing for."""
    root = _repo(tmp_path)
    code, out = _new(root, capsys, worktree=True)
    assert code == 0 and not _pull_lines(out), out
    tree = root / ".claude" / "worktrees" / "001-thing"
    assert _base(tree, capsys)[1]["pull"]["state"] == "current"


def test_no_remote_leaves_base_and_new_as_they_were(tmp_path: Path, capsys, monkeypatch) -> None:
    """R7: with no remote there is no fetch, no `pull` key and no line from `new`."""
    root = _repo(tmp_path, remote=False)
    seen = _fetches(monkeypatch)
    code, out = _new(root, capsys, worktree=True)
    assert code == 0 and not _pull_lines(out), out
    tree = root / ".claude" / "worktrees" / "001-thing"
    assert set(_base(tree, capsys)[1]) == BASE_KEYS
    assert seen == []


def test_new_pulls_only_the_base_it_branches_from(tmp_path: Path, capsys, monkeypatch) -> None:
    """R8: no fetch without `--worktree`, nor with `--base` naming another branch, which says so
    in one `left` line."""
    root = _repo(tmp_path)
    _git(root, "branch", "other")
    _remote_moves(tmp_path)
    before = _git(root, "rev-parse", "main")
    seen = _fetches(monkeypatch)
    code, out = _new(root, capsys)
    assert code == 0 and not _pull_lines(out) and seen == [], out
    capsys.readouterr()
    assert sdlc.cmd_new(root, "other-thing", 1, None, worktree=True, base="other") == 0
    lines = _pull_lines(capsys.readouterr().out)
    assert seen == [] and _git(root, "rev-parse", "main") == before
    assert len(lines) == 1 and lines[0].split()[0] == "left" and "--base" in lines[0], lines


def test_a_fetch_past_its_time_is_left_with_a_note(tmp_path: Path, capsys, monkeypatch) -> None:
    """R9: a fetch past `PULL_BASE_TIMEOUT` is stopped, and the base left with why."""
    root = _repo(tmp_path)
    tree = _opened(root, capsys)
    slow = tmp_path / "slow-upload-pack"
    _write(slow, '#!/bin/sh\nsleep 20\nexec git-upload-pack "$@"\n')
    slow.chmod(0o755)
    _git(root, "config", "remote.origin.uploadpack", str(slow))
    monkeypatch.setattr(closing, "PULL_BASE_TIMEOUT", 1)
    began = time.monotonic()
    code, out = _base(tree, capsys)
    assert time.monotonic() - began < 10, "the fetch outlived its bound"
    assert code == 0 and out["pull"]["state"] == "left", out
    assert "timed out" in out["pull"]["why"], out


def test_the_pull_fetches_outside_the_main_lock(tmp_path: Path, capsys, monkeypatch) -> None:
    """R10: no lock is held across the network."""
    root = _repo(tmp_path)
    tree = _opened(root, capsys)
    _remote_moves(tmp_path)
    held, ask = [], closing._ask_remote

    def spy(main, *args, **more):
        held.append(any(closing._lock_depth().values()))
        return ask(main, *args, **more)

    monkeypatch.setattr(closing, "_ask_remote", spy)
    assert _base(tree, capsys)[1]["pull"]["state"] == "pulled"
    assert held and not any(held), held


def _own(tmp_path: Path, monkeypatch) -> Path:
    """The plugin's own repo, read in place from its main checkout."""
    manifest = json.dumps({"name": "sdlc"})
    root = _repo(
        tmp_path, extra={".claude-plugin/plugin.json": manifest, "scripts/sdlc.py": "# sdlc\n"}
    )
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", root)
    return root


def test_the_own_repo_leaves_new_code_for_the_person(tmp_path: Path, capsys, monkeypatch) -> None:
    """R12: a pull bringing new running code leaves the base, with the hand command."""
    root = _own(tmp_path, monkeypatch)
    _remote_moves(tmp_path, {"docs/a.md": "prose\n"})
    _remote_moves(tmp_path, {"plugins/factory/scripts/x.py": "code\n"})
    before = _git(root, "rev-parse", "main")
    code, out = _new(root, capsys, worktree=True)
    assert code == 0 and _git(root, "rev-parse", "main") == before, out
    lines = _pull_lines(out)
    command = f"git -C {root.as_posix()} merge --ff-only origin/main"
    assert len(lines) == 1 and lines[0].split()[0] == "left" and command in lines[0], lines


def test_the_own_repo_pulls_what_runs_nothing(tmp_path: Path, capsys, monkeypatch) -> None:
    """R12: a range touching none of the running code is pulled."""
    root = _own(tmp_path, monkeypatch)
    tip = _remote_moves(tmp_path, {"docs/a.md": "prose\n", "tests/t.py": "x\n"})
    code, out = _new(root, capsys, worktree=True)
    assert code == 0 and _git(root, "rev-parse", "main") == tip, out
    assert [ln.split()[0] for ln in _pull_lines(out)] == ["pulled"]


def test_a_pull_runs_no_deploy(tmp_path: Path, capsys) -> None:
    """R13: a teammate's landing pulled in is not deployed from here."""
    marker = tmp_path / "deployed"
    config = f'[commands]\nland_deploy = "touch {marker.as_posix()}"\n'
    root = _repo(tmp_path, extra={".sdlc/config.toml": config})
    _remote_moves(tmp_path, {"landed.txt": "x\n"}, "Close 007-landed-elsewhere")
    assert _new(root, capsys, worktree=True)[0] == 0
    assert _git(root, "log", "-1", "--format=%s", "main") == "Close 007-landed-elsewhere"
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    assert not marker.exists() and not (common / sdlc.DEPLOY_RECORD).exists()


@pytest.mark.parametrize("state", ["pulled", "ahead", "left"])
def test_new_prints_the_pull_in_one_line(tmp_path: Path, capsys, state: str) -> None:
    """R14: one line per pull that moved the base or couldn't, never one the factory reads as
    the change or its issue."""
    root = _repo(tmp_path)
    if state == "pulled":
        old, tip = _git(root, "rev-parse", "main"), _remote_moves(tmp_path)
        want = f"  pulled   main to origin's: 1 commit(s), {old[:7]}..{tip[:7]}"
    elif state == "ahead":
        _ahead(root, tmp_path)
        want = "  ahead    main has 1 commit(s) origin lacks: left as it is"
    else:
        _diverged(root, tmp_path)
        want = "  left     main as it is: "
    code, out = _new(root, capsys, worktree=True)
    lines = [ln for ln in out.splitlines() if ln.startswith(want)]
    assert code == 0 and len(lines) == 1 and len(_pull_lines(out)) == 1, out
    assert not factory.CREATED_RE.match(lines[0]) and not factory.ISSUE_OPENED_RE.match(lines[0])
    assert factory.PULL_LINE_RE.match(lines[0]), lines


def test_the_pull_line_is_read_as_new_writes_it() -> None:
    """R15: `factory.PULL_LINE_RE` is a copy of `sdlc.PULL_LINE_RE`, pinned."""
    assert factory.PULL_LINE_RE.pattern == sdlc.PULL_LINE_RE.pattern


def test_a_github_remote_in_a_test_is_refused_at_once() -> None:
    """R18: git in the suite refuses every network transport."""
    made = subprocess.run(
        ["git", "ls-remote", "https://github.com/o/r.git"], capture_output=True, encoding="utf-8",
        errors="replace", stdin=subprocess.DEVNULL, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        timeout=30,
    )  # fmt: skip
    assert made.returncode != 0 and re.search("not allowed", made.stderr), made.stderr


# ---------------------------------------------------------------- 683: `sdlc.py pull-base`


def _pull_base(root: Path, capsys) -> tuple[int, dict]:
    capsys.readouterr()
    args = sdlc._parser("", True).parse_args(["pull-base"])
    code = sdlc.COMMANDS["pull-base"].run(root, sdlc.main_root(root), args)
    return code, json.loads(capsys.readouterr().out)


def _behind(root: Path, tmp_path: Path) -> None:
    _remote_moves(tmp_path)


def _current(root: Path, tmp_path: Path) -> None:
    pass


PULL_BASE_CASES = {
    "behind": (_behind, "pulled"),
    "current": (_current, "current"),
    "ahead": (_ahead, "ahead"),
    "diverged": (_diverged, "left"),
    "dirty main": (_dirty, "left"),
}


@pytest.mark.parametrize("case", PULL_BASE_CASES)
def test_pull_base_reports_the_pull_and_exits_0(tmp_path: Path, capsys, case: str) -> None:
    """683 R1: `pull-base` prints `{pull, line}`, the report and its `pull_line()`, and exits 0
    whatever the pull's state; only a base that is only behind moves, to the remote's tip."""
    root = _repo(tmp_path)
    make, state = PULL_BASE_CASES[case]
    make(root, tmp_path)
    before = _git(root, "rev-parse", "main")
    remote_tip = _git(tmp_path / "origin.git", "rev-parse", "main")
    code, out = _pull_base(root, capsys)
    assert code == 0 and set(out) == {"pull", "line"}, out
    assert out["pull"]["state"] == state and set(out["pull"]) == PULL_KEYS, out
    assert out["line"] == sdlc.pull_line(out["pull"]), out
    after = _git(root, "rev-parse", "main")
    assert after == (remote_tip if state == "pulled" else before), out


def test_pull_base_with_no_remote_prints_null(tmp_path: Path, capsys, monkeypatch) -> None:
    """683 R1: where `[release] remote` isn't a remote here, `pull` and `line` are null, and
    nothing is fetched."""
    root = _repo(tmp_path, remote=False)
    seen = _fetches(monkeypatch)
    code, out = _pull_base(root, capsys)
    assert (code, out, seen) == (0, {"pull": None, "line": None}, []), out


def test_pull_base_from_a_worktree_pulls_the_main_checkout(tmp_path: Path, capsys) -> None:
    """683 R1: run from a change's worktree, it pulls the main checkout's base, and the change's
    branch stays where it was."""
    root = _repo(tmp_path)
    tree = _opened(root, capsys)
    head = _git(tree, "rev-parse", "HEAD")
    tip = _remote_moves(tmp_path)
    code, out = _pull_base(tree, capsys)
    assert code == 0 and out["pull"]["state"] == "pulled", out
    assert _git(root, "rev-parse", "main") == tip and _git(tree, "rev-parse", "HEAD") == head


def test_pull_base_refuses_only_a_missing_base(tmp_path: Path, capsys) -> None:
    """683 R1: a trunk refusal exits 1 with `why`, and nothing is pulled."""
    root = _repo(tmp_path, extra={".sdlc/config.toml": '[git]\nbase = "trunk"\n'})
    code, out = _pull_base(root, capsys)
    assert code == 1 and "trunk" in out["why"] and out["pull"] is None, out


def test_pull_base_is_pull_base_s_report_and_writes(tmp_path: Path, capsys, monkeypatch) -> None:
    """683 R2: the command's `pull` is `closing.pull_base()`'s report unchanged, and it is a
    registered command in none of `READ_ONLY`, `ALLOW_RULES` or `OWN_SCRIPT_CMDS`."""
    root = _repo(tmp_path)
    said = {"remote": "origin", "branch": "main", "state": "ahead", "from": "a" * 40,
            "to": "a" * 40, "commits": 3, "why": "stand-in", "command": "x"}  # fmt: skip
    calls = []
    monkeypatch.setattr(closing, "pull_base", lambda main, cfg: calls.append(main) or dict(said))
    code, out = _pull_base(root, capsys)
    assert code == 0 and out["pull"] == said, out
    assert [p.resolve() for p in calls] == [root.resolve()], calls
    assert out["line"] == sdlc.pull_line(said)
    assert "pull-base" in sdlc.COMMANDS
    assert "pull-base" not in sdlc.READ_ONLY and "pull-base" not in sdlc.OWN_SCRIPT_CMDS
    assert not any(" pull-base " in rule for rule in sdlc.ALLOW_RULES)


# ---------------------------------------------------------------- 685: a local landing pulls first

LANDING_KEYS = {"remote", "branch", "state", "tip", "commits", "why", "command"}
QUIET = ("current", "ahead", "behind", "pulled")
PUSH_CLOSE = '[git]\npush = ["close"]\n'
PUSH_RELEASE = '[git]\npush = ["release"]\n'
RELEASE = '[release]\nversion_files = ["pkg.json"]\n'
PKG = '{\n  "name": "demo",\n  "version": "0.4.2"\n}\n'


def _host(tmp_path: Path, config: str = "", remote: bool = True, extra=None) -> Path:
    return _repo(tmp_path, remote, {".sdlc/config.toml": config, **(extra or {})})


def _shipped(root: Path, capsys, impact: str = "none") -> Path:
    """Change 001 opened in its worktree, shipped and committed there, as /sdlc:ship leaves it."""
    tree = _opened(root, capsys)
    intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
    text = intents.written(intent.read_text(encoding="utf-8"))
    _write(intent, text.replace("impact:\n", f"impact: {impact}\n", 1))
    assert sdlc.cmd_ship(root, "001") == 0
    _write(tree / "thing.txt", "the change\n")
    _git(tree, "add", "thing.txt", ".sdlc")
    _git(tree, "commit", "-q", "-m", f"ship {tree.name}")
    capsys.readouterr()
    return tree


def _close(root: Path, capsys, monkeypatch, check_only: bool = False) -> tuple[int, dict]:
    monkeypatch.chdir(root)
    capsys.readouterr()
    code = closing.cmd_close(root, "001", check_only)
    return code, json.loads(capsys.readouterr().out)


def _releasable(tmp_path: Path, config: str = "") -> Path:
    """A host with version files, released at v0.4.2, one change closed since, all pushed."""
    root = _host(tmp_path, RELEASE + config, extra={"pkg.json": PKG})
    _git(root, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
    folder = ".sdlc/work/002-reopen-drafts"
    _write(root / folder / "intent.md",
           "---\nid: 002\nslug: reopen-drafts\ntier: 1\nimpact: patch\nstage: shipped\n---\n\n"
           "# 002 — Reopen drafts\n")  # fmt: skip
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Reopen drafts")
    _git(root, "rm", "-r", "-q", folder)
    _git(root, "commit", "-q", "-m", "Close 002-reopen-drafts")
    _git(root, "push", "-q", "origin", "main", "v0.4.2")
    return root


def _release(root: Path, capsys, check_only: bool = False) -> tuple[int, dict]:
    capsys.readouterr()
    code = sdlc.cmd_release(root, check_only)
    return code, json.loads(capsys.readouterr().out)


def _held(root: Path, tmp_path: Path) -> None:
    """The remote's tip brought into this clone's objects, the base left where it is."""
    _git(root, "fetch", "-q", "origin")


def _unreadable(root: Path, tmp_path: Path) -> None:
    _git(root, "remote", "set-url", "origin", str(tmp_path / "nowhere.git"))


def _moves(root: Path, tmp_path: Path) -> None:
    _remote_moves(tmp_path)


# Each case: what is done before the change opens, what after it is shipped (a release's both
# after it is set up), and the state `--check` and the run then find.
CASES = {
    "current": ((), (), "current", "current"),
    "ahead": ((_ahead,), (), "ahead", "ahead"),
    "behind": ((), (_moves,), "behind", "pulled"),
    "behind held": ((), (_moves, _held), "behind", "pulled"),
    "diverged": ((_ahead,), (_moves, _held), "diverged", "diverged"),
    "left": ((), (_untracked_in_the_way,), "behind", "left"),
    "unreadable": ((), (_unreadable,), "unreadable", "unreadable"),
    "absent": ((), (_no_base_there,), "absent", "absent"),
}


def _closing(tmp_path: Path, capsys, case: str, config: str = "") -> tuple[Path, Path]:
    """A host whose change 001 is shipped, set up as `case` says: (the main checkout, its tree)."""
    root = _host(tmp_path, config)
    before, after, _, _ = CASES[case]
    for step in before:
        step(root, tmp_path)
    tree = _shipped(root, capsys)
    for step in after:
        step(root, tmp_path)
    return root, tree


def _releasing(tmp_path: Path, case: str, config: str = "") -> Path:
    root = _releasable(tmp_path, config)
    before, after, _, _ = CASES[case]
    for step in (*before, *after):
        step(root, tmp_path)
    return root


def _asked(monkeypatch) -> list[tuple[str, ...]]:
    """Every `_ask_remote` call from here on, each still made, with whether a main lock was held."""
    seen, ask = [], closing._ask_remote

    def spy(main, *args, **more):
        seen.append((any(closing._lock_depth().values()), *args))
        return ask(main, *args, **more)

    monkeypatch.setattr(closing, "_ask_remote", spy)
    return seen


def _refs(root: Path) -> tuple[str, str]:
    """Every ref and its commit, and how many objects the repo holds."""
    count = _git(root, "count-objects", "-v")
    return _git(root, "for-each-ref", "--format=%(refname) %(objectname)"), count


def test_a_landing_with_no_remote_reads_nothing(tmp_path: Path, capsys, monkeypatch) -> None:
    """R1: no remote, no reading: no `pull` key, and close and release run as today."""
    root = _host(tmp_path, RELEASE, remote=False, extra={"pkg.json": PKG})
    _git(root, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
    _shipped(root, capsys, "patch")
    seen = _asked(monkeypatch)
    for check_only in (True, False):
        code, out = _close(root, capsys, monkeypatch, check_only)
        assert code == 0 and "pull" not in out, out
    for check_only in (True, False):
        code, out = _release(root, capsys, check_only)
        assert code == 0 and "pull" not in out, out
    assert seen == []
    assert _git(root, "describe", "--tags", "--abbrev=0") == "v0.4.3"


REACHED = [(mode, case) for mode in ("check", "run") for case in CASES]


@pytest.mark.parametrize("mode, case", REACHED)
def test_a_landing_reports_the_pull_in_one_shape(
    tmp_path: Path, capsys, monkeypatch, mode: str, case: str
) -> None:
    """R2: close and release say what they found in one shape, `why` only where it is news."""
    state = CASES[case][2 if mode == "check" else 3]
    root, _ = _closing(tmp_path / "c", capsys, case)
    released = _releasing(tmp_path / "r", case)
    for out in (
        _close(root, capsys, monkeypatch, mode == "check")[1],
        _release(released, capsys, mode == "check")[1],
    ):
        pull = out["pull"]
        assert set(pull) == LANDING_KEYS and pull["state"] == state, pull
        assert (pull["remote"], pull["branch"]) == ("origin", "main")
        assert (pull["why"] is None) is (state in QUIET), pull


def test_a_close_behind_the_remote_pulls_then_refuses_as_behind(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """R3: the base brought up, the change refused as one that can't fast-forward, nothing
    landed."""
    root, tree = _closing(tmp_path, capsys, "behind", PUSH_CLOSE)
    theirs = _git(tmp_path / "origin.git", "rev-parse", "main")
    code, out = _close(root, capsys, monkeypatch)
    assert code == 1 and out["done"] == [] and out["pull"]["state"] == "pulled", out
    assert any("has moved past" in r for r in out["refusals"]), out
    assert _git(root, "rev-parse", "main") == theirs
    assert _git(tmp_path / "origin.git", "rev-parse", "main") == theirs, "nothing was pushed"
    assert tree.is_dir() and (tree / ".sdlc" / "work" / tree.name).is_dir()
    assert _git(root, "branch", "--list", tree.name)


def test_a_close_on_a_branch_holding_the_remote_tip_lands(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """R4: the change already on the remote's tip, the base behind: pulled, then landed."""
    root, tree = _closing(tmp_path, capsys, "behind", PUSH_CLOSE)
    _git(tree, "fetch", "-q", "origin")
    _git(tree, "rebase", "-q", "origin/main")
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and out["pull"]["state"] == "pulled" and "push" in out["done"], out
    assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {tree.name}"
    assert _git(tmp_path / "origin.git", "rev-parse", "main") == _git(root, "rev-parse", "main")


def test_a_close_on_a_diverged_base_is_refused_before_its_merge(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """R5: each side's commits counted, nothing landed, nothing moved."""
    root = _host(tmp_path, PUSH_CLOSE)
    _ahead(root, tmp_path)
    tree = _shipped(root, capsys)
    _moves(root, tmp_path)
    _moves(root, tmp_path)
    ours = _git(root, "rev-parse", "main")
    code, out = _close(root, capsys, monkeypatch)
    assert code == 1 and out["done"] == [] and out["pull"]["state"] == "diverged", out
    said = [r for r in out["refusals"] if "diverged" in r]
    assert len(said) == 1 and "1 commit" in said[0] and "2 commit" in said[0], out
    assert "Nothing has landed" in said[0], said
    assert _git(root, "rev-parse", "main") == ours
    assert tree.is_dir() and _git(root, "branch", "--list", tree.name)


def test_a_close_on_a_base_ahead_of_the_remote_lands(tmp_path: Path, capsys, monkeypatch) -> None:
    """R6: landed work not pushed yet lands as today, and goes with the push."""
    root, tree = _closing(tmp_path, capsys, "ahead", PUSH_CLOSE)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and "push" in out["done"], out
    assert (out["pull"]["state"], out["pull"]["commits"]) == ("ahead", 1), out
    assert _git(tmp_path / "origin.git", "rev-parse", "main") == _git(root, "rev-parse", "main")


def _left_by_code(tmp_path: Path, monkeypatch, capsys) -> tuple[Path, str | None]:
    root = _own(tmp_path, monkeypatch)
    _shipped(root, capsys)
    _remote_moves(tmp_path, {"scripts/sdlc.py": "# newer\n"})
    return root, f"git -C {root.as_posix()} merge --ff-only origin/main"


def _left_by_a_file(tmp_path: Path, monkeypatch, capsys) -> tuple[Path, str | None]:
    root, _ = _closing(tmp_path, capsys, "left")
    return root, None


@pytest.mark.parametrize("cause", [_left_by_a_file, _left_by_code], ids=["file", "running code"])
def test_a_base_the_pull_left_behind_refuses_the_close(
    tmp_path: Path, capsys, monkeypatch, cause
) -> None:
    """R7: the pull couldn't bring the base up: refused with its why, and its command."""
    root, command = cause(tmp_path, monkeypatch, capsys)
    before = _git(root, "rev-parse", "main")
    code, out = _close(root, capsys, monkeypatch)
    assert code == 1 and out["done"] == [] and out["pull"]["state"] == "left", out
    assert out["pull"]["why"] and any(out["pull"]["why"] in r for r in out["refusals"]), out
    assert out["pull"]["command"] == command
    assert command is None or any(command in r for r in out["refusals"]), out
    assert _git(root, "rev-parse", "main") == before


@pytest.mark.parametrize("push", [True, False], ids=["pushing", "not pushing"])
@pytest.mark.parametrize("command", ["close", "release"])
def test_an_unreadable_remote_refuses_only_a_landing_that_pushes(
    tmp_path: Path, capsys, monkeypatch, command: str, push: bool
) -> None:
    """R8: a remote that can't be read refuses only a landing that would push to it."""
    config = (PUSH_CLOSE if command == "close" else PUSH_RELEASE) if push else ""
    if command == "close":
        root, _ = _closing(tmp_path, capsys, "unreadable", config)
    else:
        root = _releasing(tmp_path, "unreadable", config)
    before = _git(root, "rev-parse", "main")
    run = _close(root, capsys, monkeypatch) if command == "close" else _release(root, capsys)
    code, out = run
    assert out["pull"]["state"] == "unreadable" and out["pull"]["why"], out
    if push:
        assert code == 1 and out["done"] == [] and _git(root, "rev-parse", "main") == before
        assert any("couldn't read" in r for r in out["refusals"]), out
        assert _git(root, "tag", "--list", "v0.4.3") == ""
    else:
        assert code == 0 and _git(root, "rev-parse", "main") != before, out


def test_a_remote_without_the_base_branch_lands_as_today(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """R9: no base branch there yet is neither a refusal nor a pull: the push makes it."""
    root, tree = _closing(tmp_path, capsys, "absent", PUSH_CLOSE)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and out["pull"]["state"] == "absent" and "push" in out["done"], out
    assert _git(tmp_path / "origin.git", "rev-parse", "main") == _git(root, "rev-parse", "main")


# `--check`'s refusals: close's for a branch not on the remote's tip, both's for the rest.
CHECK_REFUSES = {
    "close": {"behind", "behind held", "diverged", "unreadable", "left"},
    "release": {"diverged", "unreadable"},
}


@pytest.mark.parametrize("command", ["close", "release"])
@pytest.mark.parametrize("case", CASES)
def test_a_check_reads_the_remote_and_writes_nothing(
    tmp_path: Path, capsys, monkeypatch, case: str, command: str
) -> None:
    """R10: `--check` asks by `ls-remote` alone and leaves every ref and object as it was,
    refusing what its run would refuse."""
    if command == "close":
        root, _ = _closing(tmp_path, capsys, case, PUSH_CLOSE)
    else:
        root = _releasing(tmp_path, case, PUSH_RELEASE)
    before = _refs(root)
    seen = _asked(monkeypatch)
    if command == "close":
        code, out = _close(root, capsys, monkeypatch, check_only=True)
    else:
        code, out = _release(root, capsys, check_only=True)
    assert out["pull"]["state"] == CASES[case][2], out
    assert [s[1] for s in seen] == ["ls-remote"], seen
    assert _refs(root) == before
    refused = case in CHECK_REFUSES[command]
    assert (code == 1) is refused and bool(out["refusals"]) is refused, out
    if case == "behind held":
        assert out["pull"]["commits"] == 1, out
    elif case == "behind":
        assert out["pull"]["commits"] is None, out
    if command == "close" and case.startswith("behind"):
        assert any("/sdlc:ship" in r for r in out["refusals"]), out


def _dropped(root: Path, capsys) -> None:
    tree = _opened(root, capsys)
    intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("stage: plan\n", "stage: dropped\n", 1)
    _write(intent, text + "\n## Dropped\n\nNo.\n")
    assert sdlc.cmd_drop(tree, None) == 0


@pytest.mark.parametrize("way", ["rerun", "drop"])
def test_a_rerun_or_a_drop_never_reads_the_remote(
    tmp_path: Path, capsys, monkeypatch, way: str
) -> None:
    """R11: a change already on the base, or one dropped, lands as today: no reading."""
    root = _host(tmp_path, PUSH_CLOSE)
    if way == "rerun":
        tree = _shipped(root, capsys)
        _git(root, "merge", "-q", "--ff-only", tree.name)
    else:
        _dropped(root, capsys)
    _moves(root, tmp_path)
    seen = _asked(monkeypatch)
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and "pull" not in out, out
    assert not [s for s in seen if s[1] in ("ls-remote", "fetch")], seen
    assert "push_failed" in out, out


def test_a_release_behind_the_remote_pulls_and_releases_nothing(tmp_path: Path, capsys) -> None:
    """R12: the base brought up, and the release stopped before it edits anything."""
    root = _releasing(tmp_path, "behind", PUSH_RELEASE)
    theirs = _git(tmp_path / "origin.git", "rev-parse", "main")
    code, out = _release(root, capsys)
    assert code == 1 and out["done"] == [] and out["pull"]["state"] == "pulled", out
    said = [r for r in out["refusals"] if "/sdlc:release again" in r]
    assert len(said) == 1 and "nothing was released" in said[0], out
    assert _git(root, "rev-parse", "main") == theirs
    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
    assert _git(root, "tag", "--list", "v0.4.3") == ""
    assert _git(tmp_path / "origin.git", "rev-parse", "main") == theirs


def test_a_release_on_a_diverged_base_is_refused(tmp_path: Path, capsys) -> None:
    """R12: a diverged base refuses the release, run or check, with nothing written."""
    root = _releasing(tmp_path, "diverged")
    before = _refs(root)
    for check_only in (True, False):
        code, out = _release(root, capsys, check_only)
        assert code == 1 and out["pull"]["state"] == "diverged" and out["done"] == [], out
        assert any("diverged" in r for r in out["refusals"]), out
    assert _refs(root)[0] == before[0]


def test_a_landing_reads_the_remote_outside_the_main_lock(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """R13: no landing holds the main lock across the network."""
    root, _ = _closing(tmp_path / "c", capsys, "behind")
    released = _releasing(tmp_path / "r", "behind")
    seen = _asked(monkeypatch)
    assert _close(root, capsys, monkeypatch)[1]["pull"]["state"] == "pulled"
    assert _release(released, capsys)[1]["pull"]["state"] == "pulled"
    assert seen and not [s for s in seen if s[0]], seen


def test_the_landing_reads_the_base_branch_by_its_full_name(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """`ls-remote`'s pattern matches any ref ending in it: a branch named `a/refs/heads/main` on
    the remote, sorted first, is never read as the base."""
    root, _ = _closing(tmp_path, capsys, "current")
    other = _remote_moves(tmp_path)
    bare = tmp_path / "origin.git"
    _git(bare, "update-ref", "refs/heads/a/refs/heads/main", other)
    _git(bare, "update-ref", "refs/heads/main", _git(root, "rev-parse", "main"))
    code, out = _close(root, capsys, monkeypatch, check_only=True)
    assert out["pull"]["state"] == "current", out
    assert out["pull"]["tip"] == _git(root, "rev-parse", "main") and code == 0, out


COMMANDS = {
    "deploy": ("land_deploy = 'echo {}'\n", "echo {}"),
    "cleanup": ("close_cleanup = 'echo {}'\nclose_cleanup_runs = true\n", "echo {}"),
}


@pytest.mark.parametrize("which", COMMANDS)
def test_a_pull_that_changes_a_command_the_question_named_refuses_the_close(
    tmp_path: Path, capsys, monkeypatch, which: str
) -> None:
    """D4: the remote's base changes close's deploy or cleanup command after `--check` named it: the
    run pulls, refuses naming the command that changed, and lands nothing; `--check` again then
    names the new command, and the run lands."""
    line, shown = COMMANDS[which]
    root, tree = _closing(tmp_path, capsys, "current", "[commands]\n" + line.format("one"))
    code, out = _close(root, capsys, monkeypatch, check_only=True)
    assert code == 0 and out[which]["command"] == shown.format("one"), out
    theirs = _remote_moves(tmp_path, {".sdlc/config.toml": "[commands]\n" + line.format("two")})
    _git(tree, "fetch", "-q", "origin")
    _git(tree, "rebase", "-q", "origin/main")
    code, out = _close(root, capsys, monkeypatch)
    assert code == 1 and out["done"] == [] and out["pull"]["state"] == "pulled", out
    said = [r for r in out["refusals"] if f"{which} command" in r]
    assert len(said) == 1 and shown.format("one") in said[0] and shown.format("two") in said[0]
    assert "--check" in said[0] and _git(root, "rev-parse", "main") == theirs, said
    assert tree.is_dir()
    code, out = _close(root, capsys, monkeypatch, check_only=True)
    assert code == 0 and out[which]["command"] == shown.format("two"), out
    code, out = _close(root, capsys, monkeypatch)
    assert code == 0 and _git(root, "log", "-1", "--format=%s", "main") == f"Close {tree.name}"
