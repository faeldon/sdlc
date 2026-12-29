"""669: the fake `gh` answered in the test's own process, behind `Tracker._gh`, and still as a
script on `PATH` (`tests/fake_gh.py`, the `gh` fixture in `conftest.py`)."""

from __future__ import annotations

import ast
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

import fake_gh
import pytest
import test_pull_request as pr

ROOT = Path(__file__).resolve().parents[1]
TESTS = ROOT / "tests"
GITHUB = ROOT / "scripts" / "trackers" / "github.py"
CFG = {"archive": {"target": "github"}}


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load("sdlc_fake_gh", ROOT / "scripts" / "sdlc.py")


def _script() -> Path:
    """The fake the `gh` fixture wrote, as `PATH` finds it."""
    return Path(shutil.which("gh"))


def _is_own(mod) -> bool:
    """Whether `mod`'s `Tracker._gh` is the module's own definition."""
    return mod.Tracker.__dict__["_gh"].__globals__ is vars(mod)


# R1, R2, R5


def _calls(state: Path) -> list[tuple[dict, list[str], str | None]]:
    """Each kind of call the fake models: `(env, argv, stdin)`."""
    reviews = "repos/o/r/pulls/1001/reviews"
    return [
        ({}, ["issue", "create", "--title", "One", "--label", "bug", "--label", "idea",
              "--body-file", "-"], "body one\r\nline two\n"),
        ({}, ["issue", "edit", "1", "--body-file", "-", "--title", "Uno", "--add-label", "x",
              "--remove-label", "bug"], "edited\n"),
        ({}, ["issue", "comment", "1", "--body-file", "-"], "a comment"),
        ({}, ["issue", "view", "1", "--json", "number,title,labels,comments,body,state"], None),
        ({}, ["issue", "list", "--label", "idea", "--state", "open", "--json",
              "number,title,labels", "--limit", "10"], None),
        ({}, ["issue", "close", "1", "--reason", "completed", "--comment", "done"], None),
        ({}, ["pr", "create", "--head", "001-thing", "--base", "main", "--title", "A thing",
              "--body-file", "-"], "Why.\n"),
        ({}, ["pr", "view", "001-thing", "--json", "number,url,state"], None),
        ({}, ["pr", "list", "--base", "main", "--limit", "5", "--json", "number"], None),
        ({}, ["pr", "list", "--head", "001-thing", "--json", "number"], None),
        ({}, ["api", "user", "--jq", ".login"], None),
        ({}, ["api", "graphql", "-f", "query={repository{autoMergeAllowed}}"], None),
        ({}, ["api", reviews, "--method", "POST", "--input", "-"],
         json.dumps({"body": "looks fine", "event": "COMMENT"})),
        ({}, ["api", "--paginate", f"{reviews}?per_page=100", "--jq", ".[]"], None),
        ({}, ["api", "repos/o/r/issues/comments/1001", "--method", "PATCH", "--input", "-"],
         json.dumps({"body": "edited comment"})),
        ({}, ["pr", "close", "1001", "--comment", "bye"], None),
        ({}, ["run", "list", "--commit", "abc", "--branch", "main", "--json", "headSha"], None),
        ({}, ["auth", "token"], None),
        ({"FAKE_GH_NOAUTH": "1"}, ["auth", "token"], None),
        ({"FAKE_GH_FAIL": "all"}, ["issue", "list", "--state", "all"], None),
        ({"FAKE_GH_FAIL_AFTER": "7"}, ["issue", "create", "--title", "Two", "--body-file", "-"],
         "lost\n"),
        ({"FAKE_GH_FAIL_PR": "view"}, ["pr", "view", "1001"], None),
        ({}, ["frobnicate", "now"], None),
    ]  # fmt: skip


@pytest.mark.real_gh
def test_both_transports_answer_alike(tmp_path: Path, gh, monkeypatch) -> None:
    """R1, R2, R5: one list of calls, through the PATH script as a process and through the
    stand-in in this process, each on a fresh state, gives the same `_gh` answers and states; and
    no call that takes no input reads one."""
    mod = sdlc._tracker_module("github")
    assert _is_own(mod), "a real_gh test's tracker keeps its own _gh"
    own = mod.Tracker._gh
    stand_in = fake_gh.in_process_gh(mod, own, _script())
    tracker = mod.make(tmp_path, CFG)

    def unread() -> str:
        raise AssertionError("the fake read a stdin the call didn't give")

    monkeypatch.setattr(fake_gh, "_unread", unread)
    states = {"process": tmp_path / "process.json", "in-process": tmp_path / "in-process.json"}
    for env, argv, stdin in _calls(states["process"]):
        got = {}
        for side, call in (("process", own), ("in-process", stand_in)):
            with monkeypatch.context() as m:
                m.setenv("FAKE_GH_STATE", str(states[side]))
                for k, v in env.items():
                    m.setenv(k, v)
                ran = call(tracker, *argv, stdin=stdin)
            got[side] = (ran.args, ran.returncode, ran.stdout, ran.stderr)
        assert got["process"] == got["in-process"], argv
        assert json.loads(states["process"].read_text(encoding="utf-8")) == json.loads(
            states["in-process"].read_text(encoding="utf-8")
        ), argv
    assert got["process"][1] == 2 and "unexpected:" in got["process"][3]


def test_a_bad_argument_is_refused_as_a_process_would(tmp_path: Path, gh) -> None:
    """R5: an argument `subprocess.run` refuses raises the same `TypeError` in-process."""
    mod = sdlc._tracker_module("github")
    tracker = mod.make(tmp_path, CFG)
    stand_in = mod.Tracker._gh
    assert not _is_own(mod), "the gh fixture stood in"
    with pytest.raises(TypeError) as process:
        stand_in.__wrapped__(tracker, "issue", 1)
    with pytest.raises(TypeError) as in_process:
        tracker._gh("issue", 1)
    assert str(process.value) == str(in_process.value)
    ran = tracker._gh("issue", "view", Path("1"), b"--json", "number")
    assert ran.args == ["gh", "issue", "view", Path("1"), b"--json", "number"]
    assert ran.returncode == 1, "no issue 1 yet: view exits 1"
    assert gh()["calls"] == [["issue", "view", "1", "--json", "number"]]


# R3


def test_a_tracker_call_starts_no_gh_process(tmp_path: Path, gh, no_gh_process) -> None:
    """R3: every `Tracker._gh` call is answered in this process, on any loaded copy of
    `sdlc.py`, through `upstream_tracker()`, and after `_TRACKERS` is emptied."""
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    for copy in (sdlc, pr.sdlc):
        tracker = copy.tracker(tmp_path, CFG)
        made = tracker._gh("issue", "create", "--title", "t", "--body-file", "-", stdin="b")
        assert made.returncode == 0, made.stderr
        number = made.stdout.strip().rsplit("/", 1)[1]
        seen = tracker._gh("issue", "view", number, "--json", "title")
        assert json.loads(seen.stdout) == {"title": "t"}
        listed = tracker._gh("issue", "list", "--state", "all", "--json", "number")
        assert {"number": int(number)} in json.loads(listed.stdout)
        assert tracker.open_proposals("main", 5, 1)["open"] == []
    upstream = sdlc.upstream.upstream_tracker(tmp_path)
    assert upstream.login() == "me"
    for copy in (sdlc, pr.sdlc):
        was = copy._tracker_module("github")
        copy._TRACKERS.clear()
        tracker = copy.tracker(tmp_path, CFG)
        assert copy._tracker_module("github") is not was, "a fresh module was loaded"
        assert tracker._gh("auth", "token").returncode == 0
    assert no_gh_process == []
    login, token = ["api", "user", "--jq", ".login"], ["auth", "token"]
    assert gh()["calls"][-3:] == [login, token, token]


# R4


def test_the_stand_in_answers_only_for_the_fixtures_gh(tmp_path: Path, gh, monkeypatch) -> None:
    """R4: with no `gh` on `PATH`, the tracker's own `_gh` raises and `_read()` words it; with
    another `gh` on `PATH`, the call reaches that one."""
    tracker = sdlc.tracker(tmp_path, CFG)
    only_git = tmp_path / "only-git"
    only_git.mkdir()
    (only_git / "git").symlink_to(shutil.which("git"))
    with monkeypatch.context() as m:
        m.setenv("PATH", str(only_git))
        out = tracker.proposal(1)
    assert out["state"] == "unknown" and "failed:" in out["why"], out
    other, log = tmp_path / "other", tmp_path / "other.log"
    other.mkdir()
    (other / "gh").write_text(
        f"#!{sys.executable}\nimport json, sys\n"
        f"open({str(log)!r}, 'a').write(json.dumps(sys.argv[1:]) + '\\n')\n",
        encoding="utf-8",
        newline="\n",
    )
    (other / "gh").chmod(0o755)
    with monkeypatch.context() as m:
        m.setenv("PATH", f"{other}{os.pathsep}{os.environ['PATH']}")
        assert tracker._gh("api", "user").returncode == 0
    assert json.loads(log.read_text(encoding="utf-8")) == ["api", "user"]
    assert gh()["calls"] == []


# R6


def test_a_fault_in_the_fake_is_an_exit(tmp_path: Path, gh) -> None:
    """R6: an exception inside the fake is exit 1 with its traceback, raised nowhere, the state
    left as it was."""
    tracker = sdlc.tracker(tmp_path, CFG)
    assert tracker._gh("auth", "token").returncode == 0
    before = gh()
    out = tracker._gh("issue", "edit", "99", "--title", "x")
    assert out.returncode == 1 and "Traceback" in out.stderr, out
    assert gh() == before


# R7


def test_threads_share_one_state(tmp_path: Path, gh) -> None:
    """R7: two threads' in-process calls on one state lose none of each other's writes."""
    tracker = sdlc.tracker(tmp_path, CFG)
    failed: list = []

    def make(tag: str) -> None:
        for n in range(50):
            out = tracker._gh("issue", "create", "--title", f"{tag}{n}", stdin="b")
            if out.returncode:
                failed.append(out.stderr)

    threads = [threading.Thread(target=make, args=(tag,)) for tag in "ab"]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert failed == []
    state = gh()
    assert len(state["issues"]) == 100 and len(state["calls"]) == 100


# R8


def test_a_hang_knob_in_process_names_the_marker(tmp_path: Path, gh, monkeypatch) -> None:
    """R8: an in-process call that would wait answers at once, exit 1 naming the marker, and the
    fixture's teardown check fails the test for it."""
    tracker = sdlc.tracker(tmp_path, CFG)
    held = tmp_path / "held"
    held.write_text("", encoding="utf-8")
    for knob, value, argv in (
        ("FAKE_GH_SLEEP", "5", ("run", "list", "--json", "headSha")),
        ("FAKE_GH_HOLD_PR", str(held), ("pr", "view", "1")),
    ):
        with monkeypatch.context() as m:
            m.setenv(knob, value)
            began = time.monotonic()
            out = tracker._gh(*argv, timeout=10)
        assert time.monotonic() - began < 2, knob
        assert out.returncode == 1, out
        assert "real_gh" in out.stderr and "REAL_GH_TESTS" in out.stderr, out.stderr
    with pytest.raises(AssertionError, match="real_gh"):
        fake_gh.check_refusals("test_a_hang_knob_in_process_names_the_marker")
    fake_gh.REFUSALS.clear()


# R9


def test_the_stand_in_is_undone_and_loads_nothing(tmp_path: Path) -> None:
    """R9: installing loads no tracker module, a test's own `_gh` is never overwritten by a later
    load, and the context's exit puts every copy and module back."""
    copies = [sdlc, pr.sdlc]
    loaders = {id(c): c._tracker_module for c in copies}
    loaded = {id(c): dict(c._TRACKERS) for c in copies}
    with pytest.MonkeyPatch.context() as m:
        fake_gh.stand_in(m, tmp_path / "gh", copies)
        assert {id(c): dict(c._TRACKERS) for c in copies} == loaded
        mod = sdlc._tracker_module("github")
        assert mod.Tracker._gh.__globals__ is vars(fake_gh), "the loader stood in"

        def mine(self, *args, stdin=None, timeout=None):
            return subprocess.CompletedProcess(["gh", *args], 0, "mine", "")

        m.setattr(mod.Tracker, "_gh", mine)
        assert sdlc._tracker_module("github") is mod
        assert mod.Tracker.__dict__["_gh"] is mine
    for c in copies:
        assert c._tracker_module is loaders[id(c)]
    assert _is_own(mod)


# R10


def _marked(path: Path) -> set[str]:
    """The functions in `path` decorated `pytest.mark.real_gh`, as `<file>::<name>`."""
    found = set()
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.FunctionDef):
            marks = {ast.unparse(d) for d in node.decorator_list}
            if "pytest.mark.real_gh" in marks:
                found.add(f"{path.name}::{node.name}")
    return found


def test_the_real_gh_set_is_named() -> None:
    """R10: the tests marked `real_gh` are exactly `REAL_GH_TESTS`."""
    marked: set[str] = set()
    for path in sorted(TESTS.glob("test_*.py")):
        if "real_gh" in path.read_text(encoding="utf-8"):
            marked |= _marked(path)
    assert marked == fake_gh.REAL_GH_TESTS, marked ^ fake_gh.REAL_GH_TESTS


# R11


def test_readiness_asks_through_gh_alone(tmp_path: Path, gh, no_gh_process, monkeypatch) -> None:
    """R11: `readiness()` asks `gh auth token` through `_gh`, and reads its exit alone."""
    tracker = sdlc.tracker(tmp_path, CFG)
    assert tracker.readiness()[0][:2] == ("gh auth", "ok")
    monkeypatch.setenv("FAKE_GH_NOAUTH", "1")
    assert tracker.readiness()[0][:2] == ("gh auth", "missing")
    assert gh()["calls"] == [["auth", "token"], ["auth", "token"]]


def test_every_gh_process_the_tracker_starts_is_gh_s() -> None:
    """R11: the one list literal starting `"gh"` handed to a `subprocess` call in the GitHub
    tracker is `_gh`'s."""
    tree = ast.parse(GITHUB.read_text(encoding="utf-8"))
    found = []
    for fn in ast.walk(tree):
        if not isinstance(fn, ast.FunctionDef):
            continue
        for call in ast.walk(fn):
            if not (
                isinstance(call, ast.Call)
                and isinstance(call.func, ast.Attribute)
                and isinstance(call.func.value, ast.Name)
                and call.func.value.id == "subprocess"
                and call.args
                and isinstance(call.args[0], ast.List)
                and call.args[0].elts
            ):
                continue
            first = call.args[0].elts[0]
            if isinstance(first, ast.Constant) and first.value == "gh":
                found.append(fn.name)
    assert found == ["_gh"], found
