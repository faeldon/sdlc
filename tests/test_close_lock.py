"""139: close holds `_main_lock()` from its merge to its `Close` commit (R12–R15), and a close that
hands itself to the merged script runs under its parent's hold (451). `scripts/closing.py` is the
code under test; a round that changes it runs these.

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does.
Nothing here runs an agent: a review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

import in_process
import intents
import pytest
from factory_helpers import (
    ROOT,
)
from train_helpers import (
    INBOX,
    REGISTER,
    _git,
    _plain_repo,
    _run,
    _shipped,
    factory,
    sdlc,
)
from uv_run import uv_script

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


@pytest.fixture(autouse=True)
def _editor_fails(monkeypatch) -> None:
    """334: an editor that fails, so a rebase that lost its own `GIT_EDITOR=true` fails here
    rather than taking the shell's."""
    monkeypatch.setenv("GIT_EDITOR", "false")


# ---------------------------------------------------------------- close's lock (R12–R15)


@pytest.mark.portable
def test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads(tmp_path) -> None:
    """R14: a thread holding `_main_lock()` takes it again without deadlock, since only its
    outermost hold takes the OS lock; another thread still waits for it."""
    root = _plain_repo(tmp_path)
    done = threading.Event()

    def other() -> None:
        with sdlc.closing._main_lock(root):
            done.set()

    with sdlc.closing._main_lock(root):
        with sdlc.closing._main_lock(root):
            worker = threading.Thread(target=other)
            worker.start()
            assert not done.wait(0.5), "another thread got the lock while this one held it twice"
        assert not done.wait(0.3), "the inner exit let go of the lock"
    worker.join(10)
    assert done.is_set(), "the outer exit let go"


@pytest.mark.portable
def test_close_holds_the_lock_from_its_merge_to_its_close(tmp_path, capsys, monkeypatch) -> None:
    """R13: with close paused after its merge, a session filing an idea under the lock waits, so
    no `File` commit can land between the change's commit and its `Close`."""
    root = _plain_repo(tmp_path)
    tree, folder = _shipped(root, "reopen")
    paused, go = threading.Event(), threading.Event()
    real = sdlc.closing.measure_change

    def pausing(main, branch, cfg, *kept):
        paused.set()  # just after the merge, before the Close commit
        assert go.wait(10)
        return real(main, branch, cfg, *kept)

    monkeypatch.setattr(sdlc.closing, "measure_change", pausing)
    results: dict = {}

    def closing() -> None:
        results["close"] = sdlc.closing.cmd_close(root, "001")

    filed = threading.Event()

    def filing() -> None:
        with sdlc.closing._main_lock(root):
            (root / INBOX).write_text(
                REGISTER + "\n## [2026-10-03-1] [idea] Late\n\nFiled meanwhile.\n", "utf-8"
            )
            results["file"] = sdlc.cmd_inbox_commit(root)
        filed.set()

    closer = threading.Thread(target=closing)
    closer.start()
    assert paused.wait(10), "close never reached its measure step"
    assert _git(root, "log", "-1", "--format=%s", "main") == f"ship {folder.name}", "merged"
    filer = threading.Thread(target=filing)
    filer.start()
    assert not filed.wait(0.5), "the idea was filed while close held the lock"
    go.set()
    closer.join(30)
    filer.join(30)
    assert results == {"close": 0, "file": 0}, capsys.readouterr().out
    subjects = _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()
    assert subjects == ["File 2026-10-03-1", f"Close {folder.name}", f"ship {folder.name}", "init"]


def test_close_refuses_a_branch_carrying_another_change(tmp_path, capsys) -> None:
    """R12: a branch whose commits touch another change's folder, as a crashed train leaves one,
    is refused before anything is written: its fast-forward would land the other change with no
    `Close`."""
    root = _plain_repo(tmp_path)
    a_tree, a = _shipped(root, "first", counter=False)
    b_tree, b = _shipped(root, "second", counter=False)
    _git(b_tree, "-c", "user.name=t", "-c", "user.email=t@t", "rebase", "-q", a.name)
    assert _git(b_tree, "rev-parse", "HEAD^") == _git(a_tree, "rev-parse", "HEAD"), "stacked"
    before = _git(root, "rev-parse", "main")
    code, out = _run(capsys, sdlc.closing.cmd_close, root, "002")
    assert code == 1, out
    assert any(a.name in r and "another change" in r for r in out["refusals"]), out["refusals"]
    assert out["done"] == [] and _git(root, "rev-parse", "main") == before
    assert b_tree.exists() and a_tree.exists()


def _close_env() -> dict[str, str]:
    """The environment a close is run in from a test: without this session's virtualenv, so `uv`
    builds the script's own, and without the flags a handed-off close reads."""
    dropped = (
        "VIRTUAL_ENV",
        sdlc.closing.HANDOFF_ENV,
        sdlc.OWN_SCRIPT_ENV,
        sdlc.closing.LOCK_HELD_ENV,
        sdlc.closing.LOCK_RELEASE_ENV,
    )
    return {k: v for k, v in os.environ.items() if k not in dropped}


def _plugin_copy(root: Path, config: str) -> Path:
    """A scratch copy of the plugin at `root`, its `.sdlc/config.toml` holding `config`, all
    committed on `main`: its own repo, where close hands itself off. Its script's path."""
    for name in (".claude-plugin", "scripts", "templates", "defaults", "guide"):
        shutil.copytree(ROOT / name, root / name, ignore=shutil.ignore_patterns("__pycache__"))
    (root / ".gitignore").write_text(".claude/worktrees/\n__pycache__/\n", encoding="utf-8")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the plugin")
    return root / "scripts" / "sdlc.py"


def _script_change(script: Path, root: Path) -> Path:
    """A change opened through `uv` that edits `scripts/`, shipped and committed: its worktree.
    Idea 2026-11-19-75: a copy at a new path resolves its dependencies, so with no network it runs
    from uv's cache, or the test skips naming the network, as the adoption tests do."""
    made = uv_script(script, root, ["new", "lock-probe", "--worktree"], _close_env(), timeout=600)
    assert made.returncode == 0, made.stderr
    tree = next((root / ".claude" / "worktrees").glob("*-lock-probe"))
    intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
    text = intents.written(intent.read_text("utf-8"))
    intent.write_text(text.replace("impact:\n", "impact: none\n", 1), "utf-8")
    with (tree / "scripts" / "sdlc.py").open("a", encoding="utf-8") as f:
        f.write("\n# a change to the script, so close hands itself to the merged code\n")
    shipped = uv_script(script, tree, ["ship", "001"], _close_env(), timeout=600)
    assert shipped.returncode == 0, shipped.stderr
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"ship {tree.name}")
    return tree


@pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
@pytest.mark.real_processes
def test_a_close_that_hands_off_runs_under_the_parents_hold(tmp_path) -> None:
    """R14: in the plugin's own repo a change editing `scripts/` is closed by main's script, which
    holds `_main_lock()` from its merge and hands the rest to the merged code; the child is told
    the parent holds the lock and takes none, so the close finishes. Were the variable not passed,
    the child would wait on the parent's lock for good, and this test's timeout would fail it."""
    root = tmp_path / "plugin"
    script = _plugin_copy(root, '[archive]\ntarget = "none"\n')
    tree = _script_change(script, root)
    start = time.monotonic()
    closed = uv_script(script, root, ["close", "001"], _close_env(), timeout=600)
    assert closed.returncode == 0, closed.stdout + closed.stderr
    out = json.loads(closed.stdout)
    assert out["ran"] == "merged code" and "remove folder" in out["done"], out
    assert time.monotonic() - start < 600
    subjects = _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()
    assert subjects[:2] == [f"Close {tree.name}", f"ship {tree.name}"], subjects
    assert not tree.exists()


def _waits_on(marker: Path, go: Path) -> str:
    """A shell script's text that writes `marker`, then waits, boundedly, until `go` exists."""
    return (
        f'touch "{marker.as_posix()}"\n'
        f'for i in $(seq 1200); do test -f "{go.as_posix()}" && break; sleep 0.1; done\n'
    )


def _until(path: Path, seconds: float) -> bool:
    """Whether `path` exists within `seconds`, polled."""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if path.exists():
            return True
        time.sleep(0.05)
    return path.exists()


def _holding(root: Path) -> tuple[threading.Event, threading.Event]:
    """Another process's `_main_lock()` on `root`, on a thread: the first event is set once it
    holds it, and it lets go once the second is set."""
    got, let_go = threading.Event(), threading.Event()

    def hold() -> None:
        with sdlc.closing._main_lock(root):
            got.set()
            let_go.wait(120)

    threading.Thread(target=hold, daemon=True).start()
    return got, let_go


@pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
@pytest.mark.real_processes
def test_a_handed_off_close_frees_the_lock_after_its_close_commit(tmp_path) -> None:
    """451 R9: a close handed off after its merge lets the main lock go once the child's `Close`
    commit is made: another process takes it while the child's push waits, and again while its
    deploy waits, and the child's rewrite of the deploy record then waits on that real lock."""
    root, waits = tmp_path / "plugin", tmp_path / "waits"
    waits.mkdir()
    deploy = tmp_path / "deploy.sh"
    deploy.write_text(_waits_on(waits / "deploying", waits / "B"), encoding="utf-8", newline="\n")
    config = (
        '[archive]\ntarget = "none"\n[git]\npush = ["close"]\n'
        f"[commands]\nland_deploy = 'sh \"{deploy.as_posix()}\"'\n"
    )
    script = _plugin_copy(root, config)
    remote = tmp_path / "remote.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    _git(root, "remote", "add", "origin", str(remote))
    _git(root, "push", "-q", "-u", "origin", "main")
    hooks = tmp_path / "hooks"
    hooks.mkdir()
    hook = hooks / "pre-push"
    text = "#!/bin/sh\n" + _waits_on(waits / "pushing", waits / "A")
    hook.write_text(text, encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    _git(root, "config", "core.hooksPath", str(hooks))
    tree = _script_change(script, root)
    closed: dict = {}

    def closing() -> None:
        closed["ran"] = uv_script(script, root, ["close", "001"], _close_env(), timeout=600)

    closer = threading.Thread(target=closing)
    closer.start()
    assert _until(waits / "pushing", 600), "the close never reached its push"
    got, let_go = _holding(root)
    assert got.wait(10), "the lock was still held while the handed-off close pushed"
    let_go.set()
    (waits / "A").write_text("", encoding="utf-8")
    assert _until(waits / "deploying", 120), "the close never reached its deploy"
    got, let_go = _holding(root)
    assert got.wait(10), "the lock was still held while the handed-off close deployed"
    (waits / "B").write_text("", encoding="utf-8")
    closer.join(1)
    assert closer.is_alive(), "the deploy record was rewritten while another process held the lock"
    assert sdlc.deploy_record(root)[tree.name]["state"] == "deploying"
    let_go.set()
    closer.join(600)
    ran = closed["ran"]
    assert ran.returncode == 0, ran.stdout + ran.stderr
    out = json.loads(ran.stdout)
    assert out["ran"] == "merged code", out
    assert "push" in out["done"] and "deploy" in out["done"], out
    assert tree.name not in sdlc.deploy_record(root), "the deploy record still holds the change"
    subjects = _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()
    assert subjects[:2] == [f"Close {tree.name}", f"ship {tree.name}"], subjects


class _FakeChild:
    """What `_handoff()` reads of a child process: its two pipes, its exit, and a kill."""

    def __init__(self, stdout: str, stderr: str = "", code: int = 0) -> None:
        self.stdout, self.stderr = io.StringIO(stdout), io.StringIO(stderr)
        self.returncode = code

    def wait(self, timeout=None) -> int:
        return self.returncode

    def poll(self) -> int:
        return self.returncode

    def kill(self) -> None:
        pass


def _fake_children(monkeypatch) -> list[dict | None]:
    """`subprocess.Popen` standing in for every child but git: each one's environment is kept in
    the list returned, and it answers an empty close's report."""
    seen: list[dict | None] = []
    real = subprocess.Popen

    def popen(argv, *args, **kwargs):
        if Path(str(argv[0])).stem == "git":
            return real(argv, *args, **kwargs)  # the lock path's own read
        seen.append(kwargs.get("env"))
        return _FakeChild('{"done": [], "refusals": []}')

    monkeypatch.setattr(sdlc.closing.subprocess, "Popen", popen)
    return seen


@pytest.mark.portable
def test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed(
    tmp_path, monkeypatch, capsys
) -> None:
    """617: a child's report holding JSON's `\\udcXX` escape, a name that isn't UTF-8, is printed
    with that escape, valid UTF-8 that reads back as the same name."""
    root = _plain_repo(tmp_path)
    real = subprocess.Popen
    said = '{"done": [], "refusals": [], "files": ["caf\\udce9.lock"]}'

    def popen(argv, *args, **kwargs):
        if Path(str(argv[0])).stem == "git":
            return real(argv, *args, **kwargs)
        return _FakeChild(said)

    monkeypatch.setattr(sdlc.closing.subprocess, "Popen", popen)
    capsys.readouterr()
    sdlc.closing._handoff(root, ["001"], "merged", {"change": "001", "refusals": [], "done": []})
    printed = capsys.readouterr().out
    assert '"caf\\udce9.lock"' in printed, printed
    assert json.loads(printed)["files"] == ["caf\udce9.lock"]


@pytest.mark.portable
def test_the_handoff_asks_for_the_release_only_on_its_own_hold(tmp_path, monkeypatch) -> None:
    """451 R1: `LOCK_RELEASE_ENV` goes beside `LOCK_HELD_ENV` only when the caller gave a
    `release` and this thread holds the lock at depth 1 by its own OS lock; never with no hold, an
    inherited one, or a nested one."""
    root = _plain_repo(tmp_path)
    lock = str(sdlc.closing._lock_path(root))
    seen = _fake_children(monkeypatch)
    report = {"change": "001", "refusals": [], "done": []}
    cl = sdlc.closing

    def handoff(**kwargs) -> dict:
        cl._handoff(root, ["001"], "merged", dict(report), **kwargs)
        return seen[-1]

    asked = handoff(release=lambda: None)
    assert cl.LOCK_RELEASE_ENV not in asked and cl.LOCK_HELD_ENV not in asked, "no hold"
    with cl._main_lock(root):
        own = handoff(release=lambda: None)
        unasked = handoff()
        with cl._main_lock(root):
            nested = handoff(release=lambda: None)
    assert own[cl.LOCK_HELD_ENV] == lock and own[cl.HANDOFF_ENV] == "merged"
    assert re.fullmatch(r"[0-9a-f]{16}", own[cl.LOCK_RELEASE_ENV]), own
    assert unasked[cl.LOCK_HELD_ENV] == lock and cl.LOCK_RELEASE_ENV not in unasked
    assert nested[cl.LOCK_HELD_ENV] == lock and cl.LOCK_RELEASE_ENV not in nested, "nested"
    inherited: dict = {}

    def child() -> None:  # a thread of its own: the hold it inherits is its alone
        assert cl._inherit_lock(root, lock)
        inherited.update(handoff(release=lambda: None))

    thread = threading.Thread(target=child)
    thread.start()
    thread.join(30)
    assert inherited[cl.LOCK_HELD_ENV] == lock and cl.LOCK_RELEASE_ENV not in inherited
    again = handoff(release=lambda: None)
    assert cl.LOCK_RELEASE_ENV not in again, "let go again: nothing to pass"
    first = own[cl.LOCK_RELEASE_ENV]
    with cl._main_lock(root):
        assert handoff(release=lambda: None)[cl.LOCK_RELEASE_ENV] != first, "a fresh token"


@pytest.mark.portable
def test_the_handoff_passes_the_hold_and_the_child_takes_no_lock(tmp_path, monkeypatch) -> None:
    """R14: a close told the parent holds the lock pops the variable before any other process
    starts, and runs to its end while another thread holds the OS lock, since it takes none of its
    own. 451 R3: told only that, as an older parent tells it, it never says it let go and keeps its
    inherited hold to the end; R8: neither variable reaches a process it starts."""
    root = _plain_repo(tmp_path)
    lock = str(sdlc.closing._lock_path(root))
    real = subprocess.run
    _, folder = _shipped(root, "reopen")
    carried: list[bool] = []
    names = (sdlc.closing.LOCK_HELD_ENV, sdlc.closing.LOCK_RELEASE_ENV)

    def watching(argv, **kwargs):
        env = kwargs.get("env") or os.environ
        carried.append(any(name in env for name in names))
        return real(argv, **kwargs)

    monkeypatch.setattr(sdlc.subprocess, "run", watching)
    said = io.StringIO()
    monkeypatch.setattr(sys, "stderr", said)
    held, done = threading.Event(), threading.Event()
    result: dict = {}

    def holding() -> None:
        with sdlc.closing._main_lock(root):
            held.set()
            assert done.wait(60), "the close never finished under the parent's hold"

    def closing() -> None:
        result["code"] = sdlc.closing.cmd_close(root, "001")
        result["depth"] = sdlc.closing._lock_depth().get(lock)
        done.set()

    holder = threading.Thread(target=holding)
    holder.start()
    assert held.wait(10)
    monkeypatch.setenv(sdlc.closing.LOCK_HELD_ENV, lock)  # as the parent sets it for its child
    monkeypatch.setenv(sdlc.closing.LOCK_RELEASE_ENV, "")  # an empty token asks nothing
    closer = threading.Thread(target=closing)
    closer.start()
    closer.join(60)
    assert done.is_set(), "the close deadlocked on the lock its parent holds"
    holder.join(10)
    assert result["code"] == 0
    assert not any(name in os.environ for name in names), "popped at the close's entry"
    assert carried and not any(carried), "no subprocess of the close saw either variable"
    assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {folder.name}"
    assert sdlc.closing.RELEASE_LINE.strip() not in said.getvalue(), "never asked: never said"
    assert result["depth"] == 1, "the inherited hold stands until the process ends"


class _Stderr(io.StringIO):
    """`sys.stderr`, calling `heard` on the thread that writes, at the moment the write carries
    `RELEASE_LINE`."""

    def __init__(self, heard) -> None:
        super().__init__()
        self.heard = heard

    def write(self, text: str) -> int:
        if sdlc.closing.RELEASE_LINE in text:
            self.heard(text)
        return super().write(text)


@pytest.mark.portable
@pytest.mark.parametrize("commits", [True, False], ids=["committed", "commit-fails"])
def test_a_handed_off_close_says_it_let_go_after_its_close_commit(
    tmp_path, monkeypatch, capsys, commits
) -> None:
    """451 R2: a close told both variables says so once, on stderr, after its `Close` commit and
    before it tells the issues, its depth already 0; a close whose `Close` commit fails says
    nothing."""
    root = _plain_repo(tmp_path)
    lock = str(sdlc.closing._lock_path(root))
    _, folder = _shipped(root, "reopen")
    token = "ab" * 8
    told: list[bool] = []
    at_line: list[dict] = []
    real_tell = sdlc.closing._step_tell_issues

    def tell(c) -> None:
        told.append(True)
        real_tell(c)

    def heard(text: str) -> None:
        at_line.append(
            {
                "text": text,
                "tip": _git(root, "log", "-1", "--format=%s", "main"),
                "depth": sdlc.closing._lock_depth().get(lock),
                "told": bool(told),
            }
        )

    monkeypatch.setattr(sdlc.closing, "_step_tell_issues", tell)
    if not commits:
        monkeypatch.setattr(sdlc.closing, "_close_commit", lambda *a, **k: "refused here")
    said = _Stderr(heard)
    monkeypatch.setattr(sys, "stderr", said)
    held, done = threading.Event(), threading.Event()
    result: dict = {}

    def holding() -> None:  # the parent, which took the OS lock
        with sdlc.closing._main_lock(root):
            held.set()
            assert done.wait(60)

    def closing() -> None:
        result["code"] = sdlc.closing.cmd_close(root, "001")
        done.set()

    holder = threading.Thread(target=holding)
    holder.start()
    assert held.wait(10)
    monkeypatch.setenv(sdlc.closing.LOCK_HELD_ENV, lock)
    monkeypatch.setenv(sdlc.closing.LOCK_RELEASE_ENV, token)
    capsys.readouterr()
    closer = threading.Thread(target=closing)
    closer.start()
    closer.join(60)
    holder.join(10)
    assert done.is_set()
    out = json.loads(capsys.readouterr().out)
    if not commits:
        assert result["code"] == 1 and at_line == [], at_line
        assert out["refusals"] == ["remove folder failed: refused here"], out
        assert sdlc.closing.RELEASE_LINE.strip() not in said.getvalue()
        return
    assert result["code"] == 0
    assert said.getvalue().count(sdlc.closing.RELEASE_LINE) == 1, said.getvalue()
    assert f"{sdlc.closing.RELEASE_LINE}{token}\n" in said.getvalue()
    [moment] = at_line
    assert moment["tip"] == f"Close {folder.name}", "said only once the Close commit is made"
    assert moment["depth"] == 0, "no longer counting the hold when it says so"
    assert not moment["told"] and told, "said before the issues are told"


@pytest.mark.portable
def test_after_the_release_the_childs_lock_is_real(tmp_path, monkeypatch) -> None:
    """451 R4: once a child has said it let go, its next `_main_lock()` takes the OS lock, and so
    waits on another holder, where before it nested on the parent's hold."""
    root = _plain_repo(tmp_path)
    lock = str(sdlc.closing._lock_path(root))
    held, seen, again, go, entered = (threading.Event() for _ in range(5))
    monkeypatch.setattr(sys, "stderr", _Stderr(lambda _text: seen.set()))
    nested: list[bool] = []

    def holding() -> None:  # the parent: lets go on the line, then another process takes it
        with sdlc.closing._main_lock(root):
            held.set()
            assert seen.wait(30)
        with sdlc.closing._main_lock(root):
            again.set()
            assert go.wait(30)

    def child() -> None:
        assert sdlc.closing._inherit_lock(root, lock, release="cd" * 8)
        with sdlc.closing._main_lock(root):  # nested on the parent's hold: no wait
            nested.append(True)
        sdlc.closing._hand_back(root)
        assert again.wait(30)
        with sdlc.closing._main_lock(root):  # the deploy record's rewrite
            entered.set()

    holder = threading.Thread(target=holding)
    holder.start()
    assert held.wait(10)
    kid = threading.Thread(target=child)
    kid.start()
    assert again.wait(10), "the parent never saw the line"
    assert nested == [True]
    assert not entered.wait(0.5), "the child's lock nested on a hold no one holds"
    go.set()
    assert entered.wait(10), "the child's lock never came once it was free"
    kid.join(10)
    holder.join(10)


def _stub_main(tmp_path: Path, monkeypatch, body: str) -> tuple[Path, list]:
    """A scratch main whose `scripts/sdlc.py` is a stub child running `body`, with `here` (its
    folder), `token` (the `LOCK_RELEASE_ENV` it was given), `say(text)` (a line on stderr),
    `wait()` (until a file `go` is beside it) and `report(*done)` (a close's report on stdout) in
    scope; `_handoff()` runs it on this interpreter. The list returned gains each child
    `_handoff()` starts."""
    main = tmp_path / "main"
    (main / "scripts").mkdir(parents=True)
    _git(main, "init", "-q", "-b", "main")
    stub = (
        "import json, os, sys, time, pathlib\n"
        "here = pathlib.Path(__file__).resolve().parent\n"
        f"token = os.environ.get({sdlc.closing.LOCK_RELEASE_ENV!r}, '')\n"
        f"LINE = {sdlc.closing.RELEASE_LINE!r}\n"
        "def say(text):\n"
        "    print(text, file=sys.stderr, flush=True)\n"
        "def report(*done):\n"
        "    print(json.dumps({'done': list(done), 'refusals': []}))\n"
        "def wait():\n"
        "    for _ in range(1200):\n"
        "        if (here / 'go').exists():\n"
        "            return\n"
        "        time.sleep(0.05)\n"
    )
    (main / "scripts" / "sdlc.py").write_text(stub + body, encoding="utf-8", newline="\n")
    monkeypatch.setattr(sdlc, "_script_cmd", lambda: [sys.executable])
    children: list = []
    real = subprocess.Popen

    class Seen(real):
        def __init__(self, args, *rest, **kwargs) -> None:
            super().__init__(args, *rest, **kwargs)
            if "close" in [str(a) for a in args]:
                children.append(self)

    monkeypatch.setattr(subprocess, "Popen", Seen)
    return main, children


def _parent(main: Path, result: dict, holding: threading.Event, release=None) -> threading.Thread:
    """A thread standing in for the parent close: it takes `_main_lock()` in an `ExitStack`, as
    `_run_close_steps()` does, and hands off to the stub, `release` (by default the stack's
    `close`) let go on the child's line; `result` gains its code, the calls to `release` and any
    exception."""
    result["released"] = 0

    def run() -> None:
        try:
            with contextlib.ExitStack() as hold:
                hold.enter_context(sdlc.closing._main_lock(main))
                holding.set()

                def let_go() -> None:
                    result["released"] += 1
                    (release or hold.close)()

                report = {"change": "001-probe", "refusals": [], "done": []}
                result["code"] = sdlc.closing._handoff(
                    main, ["001-probe"], "merged", report, release=let_go
                )
        except BaseException as e:  # the test reads it
            result["raised"] = e

    thread = threading.Thread(target=run)
    thread.start()
    assert holding.wait(10), "the parent never took the lock"
    return thread


def _taker(main: Path, children: list) -> tuple[threading.Event, list]:
    """Another process's `_main_lock()`, on a thread: the event is set once it holds it, and the
    list gains whether the child had exited by then."""
    got, exited = threading.Event(), []

    def take() -> None:
        with sdlc.closing._main_lock(main):
            exited.append(children[-1].poll() is not None)
            got.set()

    threading.Thread(target=take, daemon=True).start()
    return got, exited


@pytest.mark.portable
@pytest.mark.real_processes
def test_the_parent_lets_go_when_the_child_says_so(tmp_path, monkeypatch, capsys) -> None:
    """451 R5: `_handoff()` lets its hold go on the first line that is exactly `RELEASE_LINE` and
    its own token, read as the child runs, once; a line with another token releases nothing, and
    the line is never the child's last word. Its report and exit code are the child's."""
    body = (
        "say(LINE + '0' * 16)\n"
        "say(LINE + token)\n"
        "say(LINE + token)\n"
        "wait()\n"
        "report('push')\n"
        "sys.exit(3)\n"
    )
    main, children = _stub_main(tmp_path, monkeypatch, body)
    result: dict = {}
    parent = _parent(main, result, threading.Event())
    got, exited = _taker(main, children)
    assert got.wait(10), "the parent never let go on the child's line"
    assert exited == [False], "let go while the child still ran"
    (main / "scripts" / "go").write_text("", encoding="utf-8")
    parent.join(60)
    assert "raised" not in result, result
    assert result["code"] == 3 and result["released"] == 1, result
    out = json.loads(capsys.readouterr().out)
    assert out == {"done": ["push"], "refusals": [], "ran": "merged code"}

    # A child that fails after it said so: its last word is its own, never the line; and a byte
    # that isn't UTF-8 stops nothing.
    body = (
        "sys.stderr.buffer.write(b'\\xff\\n')\n"
        "sys.stderr.buffer.flush()\n"
        "say('the merged code broke')\n"
        "say(LINE + token)\n"
        "sys.exit(1)\n"
    )
    main, children = _stub_main(tmp_path / "again", monkeypatch, body)
    result = {}
    _parent(main, result, threading.Event()).join(60)
    assert result["code"] == 1 and result["released"] == 1, result
    out = json.loads(capsys.readouterr().out)
    assert out["refusals"][-1].startswith("merged code didn't run: the merged code broke;"), out


@pytest.mark.portable
@pytest.mark.real_processes
@pytest.mark.parametrize(
    "body",
    [
        "wait()\nreport()\n",
        "wait()\nsay('no report')\nsys.exit(1)\n",
        "say(LINE + 'f' * 16)\nwait()\nreport()\n",
    ],
    ids=["exits-0", "fails", "wrong-token"],
)
def test_a_child_that_never_says_so_is_held_until_it_exits(tmp_path, monkeypatch, body) -> None:
    """451 R6: with no line, or a line with another token, the parent's hold stands until the
    child has exited, and its `with` lets go after, as before."""
    main, children = _stub_main(tmp_path, monkeypatch, body)
    result: dict = {}
    parent = _parent(main, result, threading.Event())
    got, exited = _taker(main, children)
    assert not got.wait(0.5), "the lock came free while the child ran"
    (main / "scripts" / "go").write_text("", encoding="utf-8")
    parent.join(60)
    assert got.wait(10), "the lock was never let go"
    assert exited == [True] and result["released"] == 0, (exited, result)


@pytest.mark.portable
@pytest.mark.real_processes
@pytest.mark.parametrize("error", [RuntimeError, KeyboardInterrupt])
def test_a_parent_that_fails_while_waiting_stops_the_child(tmp_path, monkeypatch, error) -> None:
    """451 R7: an exception leaving `_handoff()`'s wait, an interrupt included, kills the child
    and waits for it before it goes on, so no child runs on under a hold no one holds."""
    body = "say(LINE + token)\ntime.sleep(60)\n"
    main, children = _stub_main(tmp_path, monkeypatch, body)
    result: dict = {}

    def failing() -> None:
        raise error("the parent failed")

    _parent(main, result, threading.Event(), release=failing).join(60)
    assert isinstance(result.get("raised"), error), result
    assert children and children[-1].poll() is not None, "the child still runs"
