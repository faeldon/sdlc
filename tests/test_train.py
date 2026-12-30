"""139: the landing train. A batch is stacked, in `land-check`'s order, each change on the one
before; gated once at the tip; a red tip bisected and the change at fault ejected; conflicts
resolved once by one landing agent; the changes closed in order, each by `sdlc.py close`'s
fast-forward, so the base branch's first-parent line reads as a one-at-a-time landing. And close
holds `_main_lock()` from its merge to its `Close` commit.

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does.
Nothing here runs an agent: a review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import contextlib
import importlib.util
import inspect
import io
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import threading
import time
from datetime import UTC, datetime
from pathlib import Path

import in_process
import intents
import pytest
from factory_helpers import _recorded, git_calls, said_calls
from train_driver import asked, drive_train, fake_claude, file_ruling, meet, verdict, verified
from uv_run import uv_script

# A train begun by the person or a batch is refused in an agent's session (688), and a builder
# may run this suite in one: each test here runs as the person unless it sets the marker.
pytestmark = pytest.mark.usefixtures("as_the_person")

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load("sdlc_for_train", ROOT / "scripts" / "sdlc.py")
factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
# The reviewers a round of these changes expects: the full depth, and the docs reviewer, which a
# diff touching README.md, a path outside tests/, calls in (227).
REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]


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


INBOX = ".sdlc/work/inbox.md"
REGISTER = "# Inbox\n\n> The register.\n\n## [2026-10-01-1] [idea] Keep drafts\n\nThe first.\n"


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    capsys.readouterr()
    code = fn(*args, **kwargs)
    return code, json.loads(capsys.readouterr().out)


# ---------------------------------------------------------------- close's lock (R12–R15)


def _plain_repo(tmp_path: Path) -> Path:
    """A repo with a register, its changes made by `sdlc.py new` in process: no `uv`."""
    root = tmp_path / "repo"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / INBOX).write_text(REGISTER, encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _shipped(root: Path, slug: str, counter: bool = True) -> tuple[Path, Path]:
    """A change opened in its worktree, built and shipped, its commit made by hand as
    `/sdlc:ship` makes it. Without `counter`, `.sdlc/last-id` is left out of its commit, so two
    such branches rebase onto each other with nothing to conflict on."""
    assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    branch = next(b for _, b in sdlc.worktrees(root) if b.endswith(f"-{slug}"))
    tree = root / ".claude" / "worktrees" / branch
    folder = tree / ".sdlc" / "work" / branch
    intent = intents.write(folder / "intent.md")
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("impact:\n", "impact: none\n", 1),
        "utf-8",
        newline="\n",
    )
    if not counter:
        (tree / ".sdlc" / "last-id").unlink()
    (tree / f"{branch}.txt").write_text("the change\n", encoding="utf-8", newline="\n")
    assert sdlc.cmd_ship(tree, branch.split("-")[0], add=[f"{branch}.txt"]) == 0
    _git(tree, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", f"ship {branch}")
    return tree, folder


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


# ---------------------------------------------------------------- the train's repo


needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")


def _repo(tmp_path: Path, check: str | None = None, light: bool = True) -> Path:
    """A scratch host on `main`; with `check`, its base branch names that `[commands] check`; with
    `light`, as most real runs are, it lists a sensitive path no change here touches, so a run
    reviews at the light depth (`LIGHT_LISTED`); a test that needs the full depth passes
    `light=False`."""
    root = tmp_path / "host"
    root.mkdir()
    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / INBOX).write_text(REGISTER, encoding="utf-8", newline="\n")
    body = f"[commands]\ncheck = {json.dumps(check)}\n" if check is not None else ""
    config = _config(body, light)
    if config:
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _config(body: str, light: bool = True) -> str:
    """A base branch's `.sdlc/config.toml` holding `body`, as a test writes it whole after
    `_repo()`; with `light`, the light listing first (`LIGHT_LISTED`), so a key appended after
    `body` still lands under its last table. A body with a `[review]` table of its own passes
    `light=False`."""
    return LIGHT_LISTED.lstrip("\n") + "\n" + body if light else body


def _ready(
    root: Path,
    slug: str,
    edit: dict[str, str],
    tier: int = 1,
    gone: tuple[str, ...] = (),
    reported: bool = True,
) -> Path:
    """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
    `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
    test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
    factory run leaves one. Returns its worktree. With `reported` false the round is built but
    holds no report, snapshot or review yet, as when the builder's `check` runs (587)."""
    assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    folder = tree / ".sdlc" / "work" / tree.name
    intent = intents.write(folder / "intent.md")
    text = intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test")
    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8", newline="\n")
    if tier == 2:
        (folder / "spec.md").write_text(
            f"# {tree.name} — spec\n\n## Requirements\n\n1. R1. It does what {slug} says.\n",
            encoding="utf-8",
            newline="\n",
        )
        (folder / "plan.md").write_text(
            "# plan\n\n## Files to change\n\n- README.md\n", "utf-8", newline="\n"
        )
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nIt does what it says.\n\n- IMPACT: minor — a test change\n",
        encoding="utf-8",
        newline="\n",
    )
    for path, content in edit.items():
        (tree / path).parent.mkdir(parents=True, exist_ok=True)
        (tree / path).write_text(content, encoding="utf-8", newline="\n")
    for path in gone:
        (tree / path).unlink()
    if not reported:
        return tree
    (folder / "build").mkdir()
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8", newline="\n")
    hashes = factory._tree_hashes(tree, "main")
    factory.snapshot_path(folder, 1).write_text(
        "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8", newline="\n"
    )
    config = root / ".sdlc" / "config.toml"
    _reviewed(folder, light=config.exists() and LIGHT_PATH in config.read_text("utf-8"))
    return tree


# A sensitive path no change here touches: a run on a base branch listing it reviews at the light
# depth, where the landing's own behaviour review still runs (651 R1).
LIGHT_PATH = "vault/**"
LIGHT_LISTED = f"\n[review]\nsensitive = {json.dumps([LIGHT_PATH])}\n"


def _reviewed(folder: Path, light: bool = False) -> None:
    """Round 1's reviews, every reviewer passing it, each vouched as a factory run leaves it; with
    `light`, the light depth's panel and those beside it, no security reviewer."""
    (folder / "reviews" / "round-1").mkdir(parents=True)
    for role in [r for r in REVIEWED if not (light and r == "security")]:
        (folder / "reviews" / "round-1" / f"{role}.md").write_text(
            verdict(factory, role), "utf-8", newline="\n"
        )
        _recorded(folder / "reviews" / "round-1" / f"{role}.md")


def test_a_config_written_whole_keeps_the_light_listing(tmp_path) -> None:
    """668: a test that writes the base branch's config whole through `_config()` keeps the light
    listing ahead of its own `[commands]`, so the base still reviews at the light depth, and a key
    appended after it still lands under `[commands]`; with `light=False` it is the body alone."""
    body = '[commands]\ncheck = "true"\n'
    root = _repo(tmp_path)
    _commit(root, {".sdlc/config.toml": _config(body) + 'build = "true"\n'}, "the gates")
    read, warnings, parsed = sdlc.load_config(root)
    assert parsed and not warnings, warnings
    assert read["review"]["sensitive"] == [LIGHT_PATH], read["review"]
    assert read["commands"]["check"] == "true" and read["commands"]["build"] == "true", read
    assert _config(body, light=False) == body


def _folder(tree: Path) -> Path:
    return tree / ".sdlc" / "work" / tree.name


def _move(root: Path, n: int) -> None:
    """The base branch moves on, touching nothing a change does."""
    (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", f"elsewhere-{n}.txt")
    _git(root, "commit", "-q", "-m", f"main moves on, {n}")


# ---------------------------------------------------------------- land stops at its commit (R2)


@needs_uv
def test_land_commits_and_leaves_the_rebase_to_the_train(tmp_path, capsys) -> None:
    """R2: `land --by` ships and commits, then stops with `committed`: the branch's parent is
    still its old base though the base branch moved, and a rerun says the same."""
    root = _repo(tmp_path)
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    base = _git(root, "rev-parse", "main")
    _move(root, 1)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"], out["round"]) == (0, "committed", None), out
    assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
    assert _git(tree, "rev-parse", "HEAD^") == base, "not rebased: the train stacks it"
    assert _git(tree, "status", "--porcelain") == ""
    assert not list((_folder(tree) / "reviews").glob("land-*")), "no landing round opened"
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD") == head, "a rerun commits nothing again"


# ---------------------------------------------------------------- the question (R16)


def _entry(name: str, **parts) -> dict:
    base = {"change": name, "checks": [], "cases": {}, "undone": [], "assumed": [], "recover": []}
    return {**base, **parts}


@pytest.mark.portable
def test_the_question_says_the_batch_is_stacked_and_gated_once() -> None:
    """R16: the one question says what a train does: stacked in this order, gated once at the
    tip, a red tip bisected and the change at fault patched in place (581 R16), conflicts
    resolved by one landing agent and reviewed again, up to date as often as the base moves,
    closed in order."""
    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main", 4)
    assert plain == (
        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
        "shown, or the one you give, "
        "committed, stacked in this order on main, gated once at the tip (a change alone on the "
        "base reusing its round gate where that passed on the tree that lands, running only "
        "what a round check left out; a red tip bisected and the change at fault patched in "
        "place by the builder; a change whose landing review keeps changes patched in place "
        "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by the "
        "reviewers that raised what it builds and, on a sensitive path, security (none for one "
        "that changes no code, or answers a red alone off a sensitive path); "
        "the train stopping for you on a fourth round, a loop, or a patch that "
        "changes these terms; a conflict resolved by one landing agent and reviewed again), "
        "a marshal agent able to change this order (each change kept after what it depends on), "
        "put back a change that can't land on these terms, or stop the train for you, "
        "brought up to date as often as main moves while "
        "landing, up to 4 times (a move that touches only the register rebased as each "
        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
        "says? "
        "(yes / yes, with a change / leave one out / no)"
    )
    assert "its builder" not in plain, "one landing agent, never each change's own builder"
    one = factory.landing.land_question(
        [_entry("001-a", checks=[{"name": "x", "command": "true"}])], "t"
    )
    assert one.startswith(
        "Land 1 change in this order, 001-a, each shipped with its approver's "
        "impact as shown, or the one you give, its acceptance checks run "
        "as shown, and again as stacked, "
        "committed, stacked in this "
        "order on t, gated once at the tip"
    )


# ---------------------------------------------------------------- driving a train as the skill does


def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    """Begin a train over `idents`, or over every ready change."""
    names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    assert code == 0 and out["state"] == "begun", out
    return out


def _keeping(name: str):
    """Stand-ins for a landing round in which change `name`'s behaviour check asks for a change
    and the arbiter keeps it; every other reply passes."""

    def review(folder: Path, n: int, role: str) -> None:
        asks = folder.name == name and role == "behaviour"
        text = verdict(factory, role, "CHANGES", ("bb.txt:1: say more",)) if asks else None
        text = text or verdict(factory, role)
        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

    def arbitrate(folder: Path, found: dict) -> None:
        verified(factory, folder, found["round"], kept=asked(found))

    return review, arbitrate


@pytest.fixture
def ejecting(monkeypatch) -> None:
    """A train that ejects a gate's fault and stops on kept lines, as autopilot's does (581 R3),
    for the tests of the ejection itself: a person's or an auto train patches in place instead."""
    monkeypatch.setattr(factory.train, "TRAIN_PATCHERS", ())


def _three(
    tmp_path: Path, check: str | None = None, n: int = 3, light: bool = True
) -> tuple[Path, list[Path]]:
    """A host with three ready changes (or the first `n`), each editing a file of its own; with
    `light`, the default, each reviewed at the light depth (`_repo()`)."""
    root = _repo(tmp_path, check, light)
    slugs = ("aa", "bb", "cc")[:n]
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in slugs]
    return root, trees


def _first_parent(root: Path) -> list[str]:
    return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()


def _state_file(root: Path) -> Path:
    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    return Path(common) / factory.run_records.TRAIN_STATE


# ---------------------------------------------------------- stacking and closing (R1, R9, R11, R19)


@needs_uv
def test_a_train_stacks_each_change_on_the_one_before(tmp_path, capsys, monkeypatch) -> None:
    """R1: change 1 goes onto the base branch's tip and change k onto stacked commit k−1, each
    rebased in its own worktree; `<trunk>..<k>` holds exactly changes 1..k's commits.

    310 R1: at the train's first `close`, one more reading asks git each question the memo keeps
    once a checkout: no branch tip, `--git-path`, config at the base or intent at a commit read
    twice.

    R11: then stopped, every change not landed goes back to its pre-train commit: its parent is
    its old base again, its tree outside its own folder is its pre-train commit's, a `stop`
    record is in its commit, and no branch holds another change's commit.

    180 R4, 174 R4: the stopped train leaves one `stop` row in each committed change's commit,
    each naming the train by its `began`, 174's three keys first (its time, and the landing round
    the change had reached, which its commit still holds: nit 2026-11-19-38) and `train` last; a
    change the train never moved records nothing. One walk to the first close serves all four
    (416)."""
    root, trees = _three(tmp_path)
    base = _git(root, "rev-parse", "main")
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
    assert readings[-1].get("change") == trees[0].name, readings
    heads = [_git(t, "rev-parse", "HEAD") for t in trees]
    base = _git(root, "rev-parse", "main")
    assert _git(trees[0], "rev-parse", "HEAD^") == base
    for k in (1, 2):
        assert _git(trees[k], "rev-parse", "HEAD^") == heads[k - 1], f"{k + 1} on {k}"
        own = _git(trees[k], "rev-list", f"main..{trees[k].name}").splitlines()
        assert own == list(reversed(heads[: k + 1])), "exactly changes 1..k, one commit each"
        dirty = _git(trees[k], "status", "--porcelain").splitlines()
        assert all(f".sdlc/work/{trees[k].name}/" in d for d in dirty), (
            "only the folder's records are uncommitted, for the close to amend in; nothing stashed"
        )
    stacked = readings[-1]["changes"]
    assert [stacked[t.name]["stacked"] for t in trees] == heads
    assert all(stacked[t.name]["pre"] != stacked[t.name]["stacked"] for t in trees[1:])
    assert stacked[trees[0].name]["pre"] == heads[0], "the first change didn't move"
    assert "merge" not in " ".join(_git(root, "reflog", "--format=%gs").splitlines()[:5])

    # 310 R1: one more reading asks git each question once.
    calls = git_calls(monkeypatch)
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (code, out["next"]) == (0, "close"), out
    kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
    assert any(c[2] == "rev-parse" for c in kept) and any(c[2] == "show" for c in kept), calls
    twice = sorted({c for c in kept if kept.count(c) > 1})
    assert not twice, f"asked git twice in one reading: {twice}"

    # R11, 180 R4: the train stopped at its first close.
    pre = {n: c["pre"] for n, c in readings[-1]["changes"].items()}
    moved = [n for n, c in readings[-1]["changes"].items() if c.get("pre")]
    assert len(moved) >= 2, readings[-1]
    began = factory.read_train(root)["began"]
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped" and out["problems"] == [], out
    assert [p["change"] for p in out["put_back"]] == [t.name for t in trees]
    undone = {p["change"]: p["undo"] for p in out["put_back"]}
    assert undone[trees[0].name] is None, "the first change never moved: nothing to undo"
    assert not _state_file(root).exists()
    for tree in trees:
        head = _git(tree, "rev-parse", "HEAD")
        assert _git(tree, "rev-parse", "HEAD^") == base, tree.name
        assert _git(tree, "status", "--porcelain") == "", tree.name
        assert subprocess.run(
            ["git", "-C", str(tree), "diff", "--quiet", pre[tree.name], head, "--", ".",
             ":(exclude).sdlc/work"], capture_output=True,
        ).returncode == 0, f"{tree.name}: outside its folder, its pre-train tree"  # fmt: skip
        assert _git(tree, "rev-list", "--count", f"main..{tree.name}") == "1"
        if tree is not trees[0]:
            step = factory.run_records.read_land_step(
                _git(
                    tree,
                    "show",
                    f"HEAD:.sdlc/work/{tree.name}/{factory.run_records.LAND_STEP.as_posix()}",
                )
            )
            assert step["step"] == "stop" and step["problems"], step
        found = subprocess.run(
            ["git", "-C", str(tree), "show", f"HEAD:.sdlc/work/{tree.name}/runs/ejections.jsonl"],
            capture_output=True,
            encoding="utf-8",
        ).stdout
        if tree.name not in moved:
            assert not found, "a change the train never moved has nothing to record"
            continue
        rows = [json.loads(x) for x in found.splitlines()]
        assert [(r["cause"], r["train"]) for r in rows] == [("stop", began)], rows
        assert list(rows[0]) == ["at", "land", "cause", "train"], rows
        assert rows[0]["land"] == factory.land_round(_folder(tree)), (tree.name, rows)
        assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", rows[0]["at"]), rows
    for tree in trees[1:]:
        assert undone[tree.name].startswith("git reset --keep "), undone


@needs_uv
def test_a_rerun_resumes_the_train_and_a_second_refuses(tmp_path, capsys) -> None:
    """R19: the train's state lives in the git common dir, never in a tree; a second `--begin`
    refuses while one is under way, and a later reading carries on where it was.

    R9: landed, on a base with no `[commands] check`, the base branch's first-parent line reads
    A, Close A, B, Close B, C, Close C, and `closed_changes()` reads three records in that order,
    each `sha` its `Close`'s parent, each intent shipped with its metrics from its `Close`
    commit (folded in by 416)."""
    root, trees = _three(tmp_path)
    names = [t.name for t in trees]
    begun = _begin(root, capsys)
    assert begun["order"] == names
    assert _state_file(root).is_file() and ".git" in _state_file(root).parts, "the common dir"
    assert _git(root, "status", "--porcelain") == "", "the main checkout is untouched"
    drive_train(factory, root, capsys, until=lambda o: o["next"] == "stack")
    code, again = _run(capsys, factory.train.cmd_train, root, begin=["1", "2"], by="person")
    assert code == 1 and "under way" in again["refusals"][0], again
    # A new session: the reading resumes from the state alone.
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names
    assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 3
    # R9: three closes, in order.
    subjects = _first_parent(root)
    closes = [s for s in subjects if s.startswith("Close ")]
    assert closes == [f"Close {n}" for n in reversed(names)], subjects
    for name in reversed(names):
        at = subjects.index(f"Close {name}")
        parent = _git(root, "rev-parse", f"main~{at + 1}")
        shown = _git(root, "show", f"{parent}:.sdlc/work/{name}/intent.md")
        assert "stage: shipped" in shown, name
        assert "Sdlc-Landed: by=auto" in _git(root, "log", "-1", "--format=%B", parent)
    records = sdlc.closed_changes(root, None, "main")
    assert [r["name"] for r in records] == names
    for r in records:
        assert r["sha"] == _git(root, "rev-parse", "--short", f"{r['close_sha']}^"), r
        assert r["metrics"] and "coverage" in r["metrics"], r["metrics"]
    assert not any(t.exists() for t in trees), "every worktree removed by close"
    assert not _state_file(root).exists(), "the train is over"
    assert _run(capsys, factory.train.cmd_train, root)[1]["under_way"] is False


# ---------------------------------------------------------------- the person's impact (275 R3)


@pytest.mark.portable
def test_factory_impacts_match_sdlcs() -> None:
    """275 R3: `factory.py` never imports `sdlc.py`, so its `IMPACTS` is a copy, pinned here."""
    assert factory.IMPACTS == sdlc.IMPACTS


@needs_uv
def test_train_begin_stores_the_persons_impact(tmp_path, capsys) -> None:
    """275 R3: `--impact <NNN>=<part>` is stored on that change's train entry; one equal to the
    approver's is no change, and nothing is stored for it."""
    root, trees = _three(tmp_path)
    names = [t.name for t in trees]
    code, out = _run(
        capsys,
        factory.train.cmd_train,
        root,
        begin=names,
        by="person",
        impacts=["001=breaking", "2=minor"],
    )
    assert (code, out["state"]) == (0, "begun"), out
    changes = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
    assert changes[names[0]]["impact"] == "breaking"
    assert "impact" not in changes[names[1]], "the approver's minor: no change"
    assert "impact" not in changes[names[2]]


@needs_uv
@pytest.mark.parametrize("by", ["auto", "autopilot"])
def test_train_begin_refuses_an_impact_not_by_person(tmp_path, capsys, monkeypatch, by) -> None:
    """275 R3: only the person's yes carries a changed impact; any other `--by` is refused, and
    no state is written."""
    root, trees = _three(tmp_path)
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    code, out = _run(
        capsys, factory.train.cmd_train, root, begin=[trees[0].name], by=by, impacts=["001=patch"]
    )
    assert code == 1 and "--by person" in out["refusals"][0], out
    assert not _state_file(root).exists()


@needs_uv
@pytest.mark.parametrize(
    "impacts, said",
    [
        (["003=minor"], "isn't in the batch"),
        (["001=major"], "isn't one of breaking, minor, patch, none"),
        (["001=huge"], "isn't one of breaking, minor, patch, none"),
        (["001"], "isn't one of breaking, minor, patch, none"),
        (["001=breaking", "1=patch"], "two impacts"),
    ],
)
def test_train_begin_refuses_an_impact_outside_the_batch_or_the_values(
    tmp_path, capsys, impacts, said
) -> None:
    """275 R3: a change not in the batch, a value not among the four, or one change named with two
    values: refused before any state is written."""
    root, trees = _three(tmp_path)
    code, out = _run(
        capsys,
        factory.train.cmd_train,
        root,
        begin=[t.name for t in trees[:2]],
        by="person",
        impacts=impacts,
    )
    assert code == 1 and said in out["refusals"][0], out
    assert not _state_file(root).exists()
    code, out = _run(
        capsys,
        factory.train.cmd_train,
        root,
        begin=[trees[0].name],
        by="person",
        impacts=["001=breaking", "001=breaking"],
    )
    assert code == 0, "the same value twice is one value"


@needs_uv
def test_train_begin_and_end_are_logged(tmp_path, capsys) -> None:
    """308 R4: `train --begin` appends its `began` to the train log in the git common dir, and
    the train's end, `--stop` or `done` (each removes the state through `write_train(.., None)`),
    appends `began` and `ended`; core reads the log with `run_records.train_spans()`, a begin
    with no end open until the close."""
    root, trees = _three(tmp_path)
    log = _state_file(root).parent / factory.run_records.TRAIN_LOG
    _begin(root, capsys, "auto", trees[0].name)
    [begun] = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
    assert set(begun) == {"began"}, begun
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    rows = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
    assert rows[1]["began"] == begun["began"] and set(rows[1]) == {"began", "ended"}, rows
    _begin(root, capsys, "auto", trees[1].name)
    factory.train.write_train(root, None)  # as `done` ends a train
    rows = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 4 and set(rows[3]) == {"began", "ended"}, rows
    factory.train.write_train(root, None)  # no train: nothing more logged
    assert len(log.read_text(encoding="utf-8").splitlines()) == 4
    text = log.read_text(encoding="utf-8")
    closed = datetime.now(UTC)
    spans = sdlc.run_records.train_spans(text + '{"began": "2026-10-01T10:00:00Z"}\n', closed)
    assert len(spans) == 3 and spans[-1][1] == closed, "an open begin runs to the close"
    assert all(s <= e for s, e in spans)
    # A begin whose end was lost is ended by the next train's begin: only one is ever under way.
    lost = (
        '{"began": "2026-10-01T09:00:00Z"}\n'
        '{"began": "2026-10-01T10:00:00Z"}\n'
        '{"began": "2026-10-01T10:00:00Z", "ended": "2026-10-01T10:30:00Z"}\n'
    )
    spans = sdlc.run_records.train_spans(lost, closed)
    assert [(s.hour, s.minute, e.hour, e.minute) for s, e in spans] == [
        (9, 0, 10, 0), (10, 0, 10, 30),
    ]  # fmt: skip


# -------------------------------------------------- the gate, once; a red tip bisected (R5–R8, R17)


def _gate_attempts(root: Path, rev: str, name: str) -> list[dict]:
    """Every gate attempt in change `name`'s `build/land-*.gate.md` files as commit `rev` holds
    them, oldest file first."""
    rel = f".sdlc/work/{name}/build"
    listed = _git(root, "ls-tree", "--name-only", rev, "--", rel + "/") or ""
    found: list[dict] = []
    for path in sorted(p for p in listed.splitlines() if p.endswith(".gate.md") and "land-" in p):
        text = _git(root, "show", f"{rev}:{path}")
        attempts: list[dict] = []
        for line in text.splitlines():
            if line.startswith("## Attempt "):
                attempts.append({"file": path})
            elif attempts and line.startswith("Verdict: "):
                attempts[-1]["verdict"] = line[len("Verdict: ") :]
            elif attempts and line.startswith("Build: "):
                attempts[-1]["build"] = line[len("Build: ") :]
        found += attempts
    return found


def _closes(root: Path) -> dict[str, str]:
    """Each landed change's own commit, by name, from its `Close` on the first-parent line."""
    log = _git(root, "log", "--first-parent", "--format=%H %s", "main").splitlines()
    return {
        line.split(" ", 1)[1][len("Close ") :]: _git(root, "rev-parse", f"{line.split()[0]}^")
        for line in log
        if line.split(" ", 1)[1].startswith("Close ")
    }


@needs_uv
def test_a_green_train_of_three_gates_once(tmp_path, capsys, monkeypatch) -> None:
    """R5: a train of three with no red gate, no fix and no move runs the base branch's check
    once, at the tip, in change 3's worktree, before any reviewer reads any change.

    R17: each landed change's commit holds `runs/land-train.md` with its place, what it stacked
    on, and the tip's gate: its verdict, commit and the change folder whose gate file holds it.

    310 R2: the plain readings of the train, driven to `done`, start no more git calls than
    `READING_GIT_BOUND`, under half what they started before the memo. 326 R6: the git calls
    `land`, `gate --land` and `land --close` start in process over it stay within
    `STEP_GIT_BOUND`. One drive serves all four (416)."""
    root, trees = _three(tmp_path, check="true")
    _begin(root, capsys)
    calls = git_calls(monkeypatch)
    spans = _counted_readings(monkeypatch, calls)
    counted: list[int] = []

    def wrap(owner, name: str) -> None:
        real = getattr(owner, name)

        def step(*args, **kwargs):
            start = len(calls)
            try:
                return real(*args, **kwargs)
            finally:
                counted.append(len(calls) - start)

        monkeypatch.setattr(owner, name, step)

    wrap(factory.landing, "cmd_land")
    wrap(factory.landing, "cmd_land_close")
    wrap(factory, "cmd_gate")
    readings = drive_train(factory, root, capsys, strict=True)
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
    read = sum(end - start for start, end in spans)
    assert read <= READING_GIT_BOUND, f"{read} git calls in {len(spans)} readings"
    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    steps = [(r["next"], r.get("change")) for r in readings]
    gates = [c for step, c in steps if step == "gate"]
    assert gates == [trees[2].name], "one gate, at the tip, in change 3's worktree"
    assert steps.index(("gate", trees[2].name)) < min(
        i for i, (step, _) in enumerate(steps) if step == "review"
    ), "before any reviewer"
    own = _closes(root)
    attempts = [a for name, sha in own.items() for a in _gate_attempts(root, sha, name)]
    assert len(attempts) == 1 and attempts[0]["verdict"] == "PASS", attempts
    assert attempts[0]["file"] == f".sdlc/work/{trees[2].name}/build/land-1.gate.md"
    # R17: each change's place in the train.
    names = [t.name for t in trees]
    tip_commit = None
    for k, name in enumerate(names, 1):
        text = _git(root, "show", f"{own[name]}:.sdlc/work/{name}/runs/land-train.md")
        lines = text.splitlines()
        assert f"TRAIN: {k} of 3" in lines, text
        assert f"STACKED ON: {names[k - 2] if k > 1 else 'main'}" in lines, text
        tip = next(ln for ln in lines if ln.startswith("TIP GATE: "))
        words = tip.split()
        assert words[2] == "PASS" and words[4] == f"{names[2]}/build/land-1.gate.md", tip
        tip_commit = tip_commit or words[3]
        assert words[3] == tip_commit, "one tip gate, named by every change"
    gated = _gate_attempts(root, own[names[2]], names[2])[0]["build"]
    assert tip_commit.startswith(gated) or gated.startswith(tip_commit), (tip_commit, gated)
    # 484 R11: the two under the tip were covered by its gate; the tip ran `check` itself.
    assert [_gate_field(root, n) for n in names] == ["train", "train", "full"]


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_red_tip_ejects_the_change_at_fault(tmp_path, capsys) -> None:
    """R6, R7: a check that fails while change 2's file exists: the tip is red, the prefixes are
    bisected (at most 1 + ⌈log₂ 3⌉ gates before the re-stack), change 2 is ejected back to its
    pre-train commit with its reason and the gate file that shows why, 1 and 3 land, nothing of
    2 reaches the base branch, and the re-stacked tip is gated again.

    174 R4: `--eject` appends one row to `runs/ejections.jsonl` in the change it puts back, its
    landing round and cause, amended into the change's commit; no row of `costs.jsonl` is
    rewritten. `--stop`'s rows: `test_a_train_stacks_each_change_on_the_one_before` (416)."""
    root, trees = _three(tmp_path, check="test ! -f bb.txt")
    base = _git(root, "rev-parse", "main")
    costs = '{"session": "s-1", "role": "builder", "cost_usd": 0.5, "purpose": "build"}\n'
    (_folder(trees[1]) / "runs").mkdir(exist_ok=True)
    (_folder(trees[1]) / "runs" / "costs.jsonl").write_text(costs, encoding="utf-8")  # land commits
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done", last
    assert last["landed"] == [trees[0].name, trees[2].name]
    assert [e["change"] for e in last["ejected"]] == [trees[1].name]
    reason = last["ejected"][0]["reason"]
    assert "the gate failed" in reason and f"{trees[1].name}/build/land-1.gate.md" in reason
    steps = [(r["next"], r.get("change")) for r in readings]
    ejected_at = steps.index(("eject", trees[1].name))
    before = [c for step, c in steps[:ejected_at] if step == "gate"]
    assert len(before) <= 3 and before[0] == trees[2].name, before
    assert steps[ejected_at + 1 :].count(("gate", trees[2].name)) == 1, "the new tip, gated again"
    # R7: nothing of 2 on the base branch; its branch back as it was, with its reason.
    touched = _git(root, "log", "--format=", "--name-only", "main").splitlines()
    assert not any(p.startswith(f".sdlc/work/{trees[1].name}/") or p == "bb.txt" for p in touched)
    pre = readings[-1]["changes"][trees[1].name]["pre"]
    tree = trees[1]
    assert tree.exists() and _git(tree, "rev-parse", "HEAD^") == base, "its parent is its old base"
    assert subprocess.run(
        ["git", "-C", str(tree), "diff", "--quiet", pre, "HEAD", "--", ".", ":(exclude).sdlc/work"],
        capture_output=True,
    ).returncode == 0, "its tree outside its folder is its pre-train commit's"  # fmt: skip
    assert _git(tree, "status", "--porcelain") == "", "the record is in its commit"
    rel = f".sdlc/work/{tree.name}"
    step = factory.run_records.read_land_step(
        _git(tree, "show", f"HEAD:{rel}/{factory.run_records.LAND_STEP.as_posix()}")
    )
    assert step["step"] == "eject" and step["problems"] == [f"ejected from the train: {reason}"]
    assert "GATE: 2 FAIL" in _git(tree, "show", f"HEAD:{rel}/runs/land-train.md")
    did = readings[ejected_at]["did"]
    assert did["state"] == "ejected" and did["undo"].startswith("git reset --keep "), did
    assert _git(tree, "show", f"HEAD:{rel}/build/land-1.gate.md").startswith("GATE: FAIL")
    own = _closes(root)
    tips = _gate_attempts(root, own[trees[2].name], trees[2].name)
    assert [a["verdict"] for a in tips] == ["FAIL", "PASS"], tips
    # 174 R4: the ejection's row, amended in; `costs.jsonl` never rewritten.
    shown = _git(tree, "show", f"HEAD:{rel}/runs/ejections.jsonl")
    rows = [json.loads(x) for x in shown.splitlines()]
    assert [(r["land"], r["cause"]) for r in rows] == [(1, "gate")], rows
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", rows[0]["at"]), rows
    assert _git(tree, "show", f"HEAD:{rel}/runs/costs.jsonl") + "\n" == costs, "never rewritten"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_kept_landing_change_ejects_only_its_change(tmp_path, capsys) -> None:
    """R8: a landing review that keeps a change in change 2 ejects change 2 alone; 1 and 3 land."""
    root, trees = _three(tmp_path, check="true")
    base = _git(root, "rev-parse", "main")
    _begin(root, capsys)

    review, arbitrate = _keeping(trees[1].name)

    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
    last = readings[-1]
    assert last["next"] == "done", last
    assert last["landed"] == [trees[0].name, trees[2].name]
    assert [e["change"] for e in last["ejected"]] == [trees[1].name]
    assert "kept 1 change" in last["ejected"][0]["reason"], last["ejected"]
    assert trees[1].exists() and _git(trees[1], "rev-parse", "HEAD^") == base, "its old base"
    assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 2


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh(tmp_path, capsys) -> None:
    """A change ejected by its landing review, fixed and brought up to date with the base by hand,
    then landed again: already in place, its stack moves nothing, and the new landing opens a
    round of its own, never judged by the ejected round's kept change. Two changes, the second
    ejected, are enough (416)."""
    root, trees = _three(tmp_path, check="true", n=2)
    _begin(root, capsys)

    review, arbitrate = _keeping(trees[1].name)

    first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
    assert [e["change"] for e in first["ejected"]] == [trees[1].name], first
    folder = _folder(trees[1])
    ejected_round = factory.land_round(folder)
    code, out, said = factory._sdlc(["resolve", trees[1].name], trees[1])
    assert code == 0 and out["state"] == "clean", said
    _begin(root, capsys, "person", trees[1].name)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [trees[1].name], last
    assert not last["ejected"], last["ejected"]
    rounds = {r["verdict"]["round"] for r in readings if r.get("next") == "review"}
    assert rounds == {ejected_round + 1}, "reviewed in a round of its own"


@needs_uv
def test_failing_acceptance_checks_as_stacked_eject_only_that_change(tmp_path, capsys) -> None:
    """R8: change 2's acceptance check passes on its own but fails once stacked on change 1
    (whose file it forbids): the check runs again on its stacked commit, and 2 alone is ejected,
    with the check's record named; 1 lands. (A change after the ejected one re-stacks and lands:
    `test_a_kept_landing_change_ejects_only_its_change`, 310.)"""
    root, trees = _three(tmp_path, check="true", n=2)
    (_folder(trees[1]) / "checks.md").write_text(
        "# Checks\n\n> Acceptance checks.\n\n## No aa.txt\n\n```sh\ntest ! -f aa.txt\n```\n",
        encoding="utf-8",
    )
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done", last
    assert last["landed"] == [trees[0].name]
    assert [e["change"] for e in last["ejected"]] == [trees[1].name]
    assert "acceptance checks failed" in last["ejected"][0]["reason"], last["ejected"]
    assert "build/land-accept.md" in last["ejected"][0]["reason"]
    steps = [(r["next"], r.get("change")) for r in readings]
    commit = next(r for r in readings if r["next"] == "commit" and r["change"] == trees[1].name)
    assert commit["before"] == ["accept"], "passed before the train, on its own base"
    assert ("accept", trees[1].name) in steps, "run again on the stacked commit"
    assert ("eject", trees[1].name) in steps
    record = _git(trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/build/land-accept.md")
    assert record.startswith("ACCEPT: FAIL") and record.count("## Attempt") == 2, record
    assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 1


def _slow_once_stacked(tmp_path: Path) -> tuple[Path, list[Path], Path]:
    """Two ready changes, aa and bb; bb's check passes alone and, once aa is under it, outlives
    the second it asks for until `warm` exists, as a check does whose first build is slow."""
    root, trees = _three(tmp_path, check="true", n=2)
    warm = tmp_path / "warm"
    (_folder(trees[1]) / "checks.md").write_text(
        "# Checks\n\n> Acceptance checks.\n\n## The tables match\n\nTimeout: 1\n\n"
        f"```sh\ntest ! -f aa.txt || test -f '{warm.as_posix()}' || sleep 5\n```\n",
        encoding="utf-8",
    )
    return root, trees, warm


@needs_uv
@pytest.mark.parametrize("then", ["run it again", "leave it out"])
def test_a_stacked_check_out_of_time_pauses_the_train(tmp_path, capsys, monkeypatch, then) -> None:
    """529 R11, R12: change 2's check passes alone and runs out of time once stacked: the loop
    stops with cause `review`, ejecting nothing, and says it ran out of time, which check, its
    limit and the record, never that it failed or to ship it by hand; its way on is that rerun
    first, then leaving it out. A rerun that passes lands both with no ejection; the landing
    rerun instead leaves change 2 out, as any review stop does."""
    root, trees, warm = _slow_once_stacked(tmp_path)
    fake_claude(tmp_path, monkeypatch)
    _to_the_stack(root, capsys, trees)
    code, out, _ = _loop(root, capsys)
    assert code == 1 and not out["ejected"], out
    stopped = out["stopped"]
    two = trees[1].name
    assert (stopped["next"], stopped["cause"], stopped["change"]) == ("eject", "review", two), out
    why = stopped["reason"]
    for said in ("ran out of time", "The tables match (1s)", "build/land-accept.md",
                 "run them again", "raise the limit"):  # fmt: skip
        assert said in why, why
    assert "failed" not in why and "ship it by hand" not in why, why
    way = stopped["way_on"]
    assert way.startswith("factory.py accept 002, then rerun /sdlc-factory:land"), way
    assert way.index("factory.py accept 002") < way.index("leave 002 out"), way
    if then == "run it again":
        warm.write_text("", encoding="utf-8")
        code, ran = _run(capsys, factory.cmd_accept, trees[1], "002")
        assert (code, ran["verdict"], ran["timed_out"]) == (0, "PASS", False), ran
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True) and not out["ejected"], out
        assert out["landed"] == [t.name for t in trees], out
        return
    code, ejected = _run(capsys, factory.train.cmd_train, root, eject=two)
    assert code == 0 and ejected["cause"] == "review", ejected
    code, out, _ = _loop(root, capsys)
    assert (code, out["landed"]) == (0, [trees[0].name]), out
    assert [(e["change"], e["reason"]) for e in out["ejected"]] == [(two, why)], out


@needs_uv
def test_a_timeout_beside_another_fault_isnt_only_a_rerun(tmp_path, capsys, monkeypatch) -> None:
    """529 R12: with another problem in the round, running the checks again wouldn't land the
    change, so the reading gives no timeout to run again and the way on doesn't offer it."""
    root, trees, _ = _slow_once_stacked(tmp_path)
    _to_the_stack(root, capsys, trees)
    late = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "eject")[-1]
    assert late["timed_out"] == "The tables match (1s)", late
    monkeypatch.setattr(factory, "edit_problems", lambda root, folder: ["an agent edited spec.md"])
    code, both = _run(capsys, factory.train.cmd_train, root)
    assert both["next"] == "eject" and not both.get("timed_out"), both
    assert "ran out of time" in both["reason"] and "edited spec.md" in both["reason"], both
    stopped = factory.train._run_plan(root, both)[1]
    assert "factory.py accept" not in stopped["way_on"], stopped


@pytest.mark.parametrize(
    ("entry", "given"),
    [
        (None, None),
        ({"on": None, "stacking": None}, None),
        ({"on": "f0f0f0f", "stacking": None}, "f0f0f0f"),
        ({"on": "a1a1a1a", "stacked": "b2b2b2b", "stacking": None}, "a1a1a1a"),
        ({"on": "f0f0f0f", "stacking": "a1a1a1a"}, None),
    ],
    ids=["no-train", "uncommitted", "committed", "stacked", "mid-stack"],
)
def test_accept_base_is_the_trains_on_only_while_settled(
    tmp_path, monkeypatch, entry, given
) -> None:
    """511 R4: `accept` and `precheck` pass `--base <on>` only for a change live in a train whose
    entry has `on` set and no `stacking`: the merge base `train` found once it is committed, the
    commit of the change below once stacked; else none, and `sdlc.py` takes the merge base."""
    folder = tmp_path / ".sdlc" / "work" / "002-bb"
    named = None if entry is None else ({"changes": {folder.name: entry}}, entry)
    monkeypatch.setattr(factory.train, "train_names", lambda root, f: named)
    assert factory.accept_base(tmp_path, folder) == given


def _stacked_check(tmp_path: Path, command: str) -> tuple[Path, list[Path]]:
    """Two ready changes, aa and bb; bb's `checks.md` holds `command`."""
    root, trees = _three(tmp_path, check="true", n=2)
    (_folder(trees[1]) / "checks.md").write_text(
        f"# Checks\n\n> Acceptance checks.\n\n## Leaves aa.txt alone\n\n```sh\n{command}\n```\n",
        encoding="utf-8",
    )
    return root, trees


@needs_uv
def test_a_check_on_sdlc_base_passes_as_stacked(tmp_path, capsys) -> None:
    """511 R5: change 2's check compares against `"$SDLC_BASE"`, which as stacked is the train's
    `on`, change 1's commit, so change 1's file is no difference of 2's: it passes before the
    stack and again as stacked, and both land."""
    root, trees = _stacked_check(tmp_path, 'git diff --quiet "$SDLC_BASE" HEAD -- aa.txt')
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and not last["ejected"], last
    assert last["landed"] == [trees[0].name, trees[1].name], last
    steps = [(r["next"], r.get("change")) for r in readings]
    assert steps.count(("accept", trees[1].name)) == 1, "run again as stacked"
    # The `Close` commit's first parent is the change's own, which still holds its folder.
    record = _git(root, "show", f"main^:.sdlc/work/{trees[1].name}/build/land-accept.md")
    assert record.startswith("ACCEPT: PASS") and record.count("## Attempt") == 2, record


@needs_uv
def test_a_check_on_merge_base_fails_as_stacked(tmp_path, capsys) -> None:
    """511 R5: the same check written with `git merge-base HEAD main` passes before the stack and
    fails as stacked, where the merge base lies below change 1: change 2 is ejected."""
    check = 'git diff --quiet "$(git merge-base HEAD main)" HEAD -- aa.txt'
    root, trees = _stacked_check(tmp_path, check)
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [trees[0].name], last
    assert [e["change"] for e in last["ejected"]] == [trees[1].name]
    assert "acceptance checks failed" in last["ejected"][0]["reason"], last["ejected"]
    commit = next(r for r in readings if r["next"] == "commit" and r["change"] == trees[1].name)
    assert commit["before"] == ["accept"], "passed before the train, on its own base"


@needs_uv
def test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change(tmp_path, capsys):
    """R8: change 2's behaviour check gives verdict lines that disagree, none of them first (a
    verdict after a preamble alone is read, as `opening()` says); mended once, it does so again,
    and asked afresh once (264, the person's step), again, which is a stop for the round and so
    2's ejection alone; 1 lands. (A change after the ejected one re-stacks and lands:
    `test_a_kept_landing_change_ejects_only_its_change`, 416.)"""
    root, trees = _three(tmp_path, check="true", n=2)
    _begin(root, capsys)
    unreadable = "I ran it first.\n\nVERDICT: CHANGES\n- CHANGE: x\n" + verdict(
        factory, "behaviour"
    )

    def review(folder: Path, n: int, role: str) -> None:
        text = unreadable if folder.name == trees[1].name else verdict(factory, role)
        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

    def mend(folder: Path, n: int, role: str) -> None:
        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(unreadable, encoding="utf-8")
        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

    readings = drive_train(factory, root, capsys, review=review, mend=mend)
    last = readings[-1]
    assert last["next"] == "done", last
    assert last["landed"] == [trees[0].name]
    assert [e["change"] for e in last["ejected"]] == [trees[1].name]
    assert (
        "holds no VERDICT: PASS or VERDICT: CHANGES the script reads"
        in last["ejected"][0]["reason"]
    ), last["ejected"]
    steps = [(r["next"], r.get("change")) for r in readings]
    assert steps.count(("mend", trees[1].name)) == 1, "mended once"
    assert steps.count(("reask", trees[1].name)) == 1, "asked afresh once, then a stop"
    assert steps.index(("reask", trees[1].name)) < steps.index(("eject", trees[1].name))
    assert "/sdlc:ship" in last["ejected"][0]["reason"], last["ejected"]
    assert ("eject", trees[1].name) in steps
    mended = _git(
        trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/{factory.run_records.MENDED.as_posix()}"
    )
    assert mended.split("\n")[0] == "behaviour land-1"
    assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 1


@needs_uv
def test_a_landing_reask_with_no_mend_writes_a_vouched_reply(tmp_path, capsys):
    """264: the driver's own reask, with no `mend` or `reask` stand-in. Change 2's behaviour check
    has no evidence record, with its landing mend already spent, so the round asks it afresh; the
    driver's reply is vouched (`_recorded()`) as every other reply it writes, so 2 lands too."""
    root, trees = _three(tmp_path, check="true", n=2)
    _begin(root, capsys)

    def review(folder: Path, n: int, role: str) -> None:
        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
        reply.write_text(verdict(factory, role), encoding="utf-8")
        if folder.name == trees[1].name and role == "behaviour":
            with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                f.write(f"{role} land-{n}\n")
        else:
            _recorded(reply)

    readings = drive_train(factory, root, capsys, review=review)
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("reask", trees[1].name) in steps and ("mend", trees[1].name) not in steps, steps
    last = readings[-1]
    assert last["next"] == "done", last
    assert last["landed"] == [t.name for t in trees] and not last["ejected"], last


def _conflicting(
    tmp_path: Path,
    check: str | None = "true",
    tier2: bool = False,
    extra: dict | None = None,
    light: bool = True,
) -> tuple[Path, list[Path]]:
    """Two ready changes that edit README's first line: stacking the second conflicts. `extra` is
    more the second writes, which merges without a conflict; `light` as `_repo()` takes it."""
    root = _repo(tmp_path, check, light)
    first = _ready(root, "first", {"README.md": "first's one\ntwo\nthree\n"})
    second = _ready(
        root,
        "second",
        {"README.md": "second's one\ntwo\nthree\n", **(extra or {})},
        tier=2 if tier2 else 1,
    )
    return root, [first, second]


def _resolving(tree: Path, files: list[str]) -> None:
    assert files == ["README.md"], files
    (tree / "README.md").write_text("first's one, and second's\ntwo\nthree\n", encoding="utf-8")


@needs_uv
def test_a_train_resolution_is_reviewed_before_it_closes(tmp_path, capsys) -> None:
    """R4: a stack conflict resolved in change 2 is reviewed by every reviewer at its depth after
    the tip's gate passes; `land --close` refuses it while that review is missing."""
    root, trees = _conflicting(tmp_path, light=False)
    _begin(root, capsys)
    readings = drive_train(
        factory, root, capsys, resolve=_resolving, until=lambda o: o.get("next") == "review"
    )
    last = readings[-1]
    assert last["change"] == trees[1].name and set(last["verdict"]["missing"]) == set(REVIEWED), (
        last
    )
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("resolve", trees[1].name) in steps and ("gate", trees[1].name) in steps
    assert steps.index(("gate", trees[1].name)) < steps.index(("review", trees[1].name))
    code, out = _run(capsys, factory.landing.cmd_land_close, trees[1], "002")
    assert code == 1 and "no landing review has passed it" in out["refusals"][0], out
    assert _git(root, "log", "-1", "--format=%s", "main") == "init", "nothing closed"
    readings = drive_train(factory, root, capsys, resolve=_resolving)
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]
    assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")


def _stages(tree: Path) -> dict[str, list[str]]:
    """Each conflicted path's stage-2 and stage-3 blob ids, then their modes, as `git ls-files -u`
    reads them (298 R11)."""
    found: dict[str, list[str]] = {}
    for row in _git(tree, "ls-files", "-u", "-z").split("\0"):
        if row:
            meta, path = row.split("\t", 1)
            mode, sha, stage = meta.split()
            if stage in ("2", "3"):
                entry = found.setdefault(path, ["-", "-", "-", "-"])
                entry[int(stage) - 2], entry[int(stage)] = sha, mode
    return found


RESOLUTION = ".sdlc/work/{name}/runs/land-resolution"


@needs_uv
def test_a_stack_conflict_keeps_its_stages_and_records_its_resolution(tmp_path, capsys) -> None:
    """289 R3, R4: `resolve --onto` keeps each conflicted path's stage ids in the train's state as
    it stops, before any agent; a resolver that stages its file first changes nothing kept; and
    `--continue` writes `runs/land-resolution` (the round, then each path's two stage ids and its
    resolved blob), vouched, into the stacked commit."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    second = trees[1]
    stages = _stages(second)
    assert set(stages) == {"README.md"}, stages
    kept = factory.read_train(root)["changes"][second.name]["conflict"]
    assert kept == stages, kept
    _resolving(second, ["README.md"])
    _git(second, "add", "README.md")  # the resolver stages it: the stages are gone from the index
    code, out = _run(capsys, factory.train.cmd_resolve, second, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    rel = RESOLUTION.format(name=second.name)
    record = _git(second, "show", f"HEAD:{rel}").splitlines()
    blob = _git(second, "hash-object", "README.md")
    ours, theirs = stages["README.md"][:2]
    assert record == ["land-1", f"{ours} {theirs} {blob} README.md"], record
    assert factory.vouched(second, _folder(second), second / rel), "the ledger vouches for it"
    assert not any(rel in ln for ln in _git(second, "status", "--porcelain").splitlines())
    assert not factory.read_train(root)["changes"][second.name].get("conflict"), "cleared"


def _red_while(flag: Path) -> str:
    """A check red at a tip holding the second change's resolution while `flag` exists: a gate
    fault in the second change alone, which bisection finds."""
    return f"test ! -f {flag} || ! grep -q second README.md"


def _no_resolver(tree: Path, files: list[str]) -> None:
    raise AssertionError(f"the resolver ran on a replayed resolution: {files}")


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_review_ejection_drops_its_resolution(tmp_path, capsys) -> None:
    """289 R5: a change its landing review ejects has `runs/land-resolution` removed from its
    pre-train commit. A gate's ejection keeps it:
    `test_a_gate_ejected_resolution_is_replayed_on_the_next_stack` (416)."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    review, arbitrate = _keeping(trees[1].name)
    last = drive_train(
        factory, root, capsys, resolve=_resolving, review=review, arbitrate=arbitrate
    )[-1]
    assert [(e["change"], e["cause"]) for e in last["ejected"]] == [(trees[1].name, "review")]
    rel = RESOLUTION.format(name=trees[1].name)
    listed = _git(trees[1], "ls-tree", "-r", "--name-only", "HEAD", f".sdlc/work/{trees[1].name}")
    assert rel not in listed.splitlines(), "a resolution a review stopped on is never replayed"
    assert _git(trees[1], "status", "--porcelain") == ""


@needs_uv
def test_a_stopped_train_keeps_its_resolution(tmp_path, capsys) -> None:
    """289 R5: `train --stop` keeps the resolution in the change's pre-train commit."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, resolve=_resolving, until=lambda o: o.get("next") == "gate")
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    rel = RESOLUTION.format(name=trees[1].name)
    assert _git(trees[1], "show", f"HEAD:{rel}").startswith("land-1")


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_gate_ejected_resolution_is_replayed_on_the_next_stack(tmp_path, capsys) -> None:
    """289 R6, R7: a change the gate ejected lands again over the same conflict: its kept
    resolution is replayed with no resolver, the reading says `replayed`, and the round is still a
    resolved conflict, a signal until every reviewer at its depth passes it, never a stop for a
    missing resolver's report.

    289 R5: the change the gate ejects keeps `runs/land-resolution` in its pre-train commit, its
    status clean (folded in by 416)."""
    flag = tmp_path / "red"
    flag.write_text("red\n", encoding="utf-8")
    root, trees = _conflicting(tmp_path, check=_red_while(flag), light=False)
    _begin(root, capsys)
    last = drive_train(factory, root, capsys, resolve=_resolving)[-1]
    assert [(e["change"], e["cause"]) for e in last["ejected"]] == [(trees[1].name, "gate")], last
    rel = RESOLUTION.format(name=trees[1].name)
    assert _git(trees[1], "show", f"HEAD:{rel}").startswith("land-1"), "kept on a gate's ejection"
    assert _git(trees[1], "status", "--porcelain") == ""
    flag.unlink()
    second = trees[1]
    _begin(root, capsys, "person", second.name)
    readings = drive_train(
        factory, root, capsys, resolve=_no_resolver, until=lambda o: o.get("next") == "review"
    )
    resolving = [r for r in readings if r["next"] == "resolve"]
    assert len(resolving) == 1 and resolving[0]["replayed"] is True, resolving
    folder = _folder(second)
    n = factory.land_round(folder)
    assert not (folder / "build" / f"land-{n}.md").exists(), "no resolver's report"
    prompt, _, _ = factory._land_task(second, folder, "land-review", "code")
    assert "runs/land-resolution" in prompt and f"build/land-{n}.md" not in prompt, prompt
    cfg, _ = factory.load_config(second)
    found = factory.landing.land_verdict(second, folder, cfg, n)
    assert found["next"] == "review" and set(found["missing"]) == set(REVIEWED), found
    assert factory.landing.LANDING_RESOLVED in factory.landing.resolution_signals(
        second, folder, cfg
    )
    assert _git(second, "show", "HEAD:README.md") == "first's one, and second's\ntwo\nthree"
    last = drive_train(factory, root, capsys, resolve=_no_resolver)[-1]
    assert last["next"] == "done" and last["landed"] == [second.name], last
    assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")


@needs_uv
def test_a_resolution_whose_side_changed_is_not_replayed(tmp_path, capsys) -> None:
    """289 R6: once the base's side of the conflicted file is another blob, nothing is replayed:
    the reading names today's `resolve`, for the resolver."""
    flag = tmp_path / "red"
    flag.write_text("red\n", encoding="utf-8")
    root, trees = _conflicting(tmp_path, check=_red_while(flag))
    _begin(root, capsys)
    drive_train(factory, root, capsys, resolve=_resolving)
    flag.unlink()
    (root / "README.md").write_text("first's one, again\ntwo\nthree\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main edits its side again")
    second = trees[1]
    _begin(root, capsys, "person", second.name)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    assert readings[-1]["replayed"] is False, readings[-1]
    assert "<<<<<<<" in (second / "README.md").read_text(encoding="utf-8"), "nothing written"


@needs_uv
def test_conflict_stages_keep_each_sides_mode(tmp_path, capsys) -> None:
    """298 R11 (2026-12-07-17): the train keeps each conflicted path's two stage ids and each
    side's mode, as `git ls-files -u` gives them."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    kept = factory.read_train(root)["changes"][trees[1].name]["conflict"]
    assert kept == _stages(trees[1]), kept
    assert kept["README.md"][2:] == ["100644", "100644"], kept


@needs_uv
@pytest.mark.parametrize("how", ["symlink", "mode", "no-modes"])
def test_a_replay_never_writes_through_a_symlink(tmp_path, capsys, monkeypatch, how) -> None:
    """298 R11: a kept resolution is never replayed over a path that is a symlink in the
    worktree, or whose side's mode is a symlink's (`120000`), or whose kept entry has no modes
    (a train state from before 298): the file the symlink points to is never written."""
    flag = tmp_path / "red"
    flag.write_text("red\n", encoding="utf-8")
    root, trees = _conflicting(tmp_path, check=_red_while(flag))
    _git(root, "config", "rerere.enabled", "false")  # a global rerere would resolve it itself
    _begin(root, capsys)
    drive_train(factory, root, capsys, resolve=_resolving)
    flag.unlink()
    second = trees[1]
    outside = tmp_path / "outside.txt"
    outside.write_text("not the change's\n", encoding="utf-8")
    real = factory.train._conflict_stages

    def stages(tree: Path) -> dict[str, list[str]]:
        kept = real(tree)
        if how == "symlink":
            (tree / "README.md").unlink()
            (tree / "README.md").symlink_to(outside)
        elif how == "mode":
            kept = {p: [*ids[:2], "120000", ids[3]] for p, ids in kept.items()}
        else:
            kept = {p: ids[:2] for p, ids in kept.items()}
        return kept

    monkeypatch.setattr(factory.train, "_conflict_stages", stages)
    _begin(root, capsys, "person", second.name)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    assert readings[-1]["replayed"] is False, readings[-1]
    assert outside.read_text(encoding="utf-8") == "not the change's\n", "never written through"
    if how != "symlink":
        assert "<<<<<<<" in (second / "README.md").read_text(encoding="utf-8"), "nothing written"


@pytest.mark.portable
def test_train_run_skips_the_resolver_on_a_replay(tmp_path) -> None:
    """289 R6: on a replayed resolution the loop runs `resolve --continue` alone, no agent."""
    reading = {
        "next": "resolve",
        "change": "002-b",
        "worktree": str(tmp_path),
        "files": ["README.md"],
        "replayed": True,
    }
    groups, stop = factory.train._run_plan(tmp_path, reading)
    assert stop is None and [[argv for argv, _ in g] for g in groups] == [
        [["resolve", "002-b", "--continue"]]
    ]
    groups, _ = factory.train._run_plan(tmp_path, {**reading, "replayed": False})
    assert [g[0][0][0] for g in groups] == ["agent", "resolve"]


@needs_uv
def test_a_train_conflict_goes_to_the_resolver_with_every_change(tmp_path, capsys, monkeypatch):
    """R3 (147), 149 R1-R3, R9, R10: the conflict goes to the resolver as `train-resolve`, a fresh
    session whose prompt names every change in the train, its spec (`spec.md`, or `intent.md` at
    Tier 1) and its diff; its session id and cost land under `resolver`, the builder's records
    untouched; a file the commit staged cleanly passes the fence, as the rebase left it; the
    counter still settles itself."""
    root, trees = _conflicting(tmp_path, tier2=True, extra={"notes.txt": "second's notes\n"})
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    last = readings[-1]
    assert last["change"] == trees[1].name and last["files"] == ["README.md"], last
    folder = _folder(trees[1])
    pre = {n: c["pre"] for n, c in last["changes"].items()}
    prompt, target, append = factory._land_task(trees[1], folder, "train-resolve", "resolver")
    assert target == folder / "build" / "land-1.md" and append is False
    for tree in trees:
        intent = _git(tree, "show", f"{pre[tree.name]}:.sdlc/work/{tree.name}/intent.md")
        title = next(ln[2:] for ln in intent.splitlines() if ln.startswith("# "))
        assert title in prompt, (title, prompt)
        spec = "spec.md" if tree is trees[1] else "intent.md"
        assert f"git show {pre[tree.name]}:.sdlc/work/{tree.name}/{spec}" in prompt, prompt
        assert f"git show {pre[tree.name]}`" in prompt, prompt
    assert "README.md" in prompt and "## Evidence" in prompt
    ident = trees[1].name.split("-", 1)[0]
    assert f"factory.py check {ident}`: it waits for a gate slot." in prompt, "155 R6"
    calls: list[list[str]] = []

    def fake(argv: list[str], cwd: Path):
        calls.append(argv)
        _resolving(trees[1], ["README.md"])
        figures = {"usd": 0.25, "duration_ms": 900, "turns": 2}
        reply = "Kept both lines.\n\n## Evidence\n\n$ true\nexit: 0\n"
        return 0, reply, None, figures, said_calls(reply)

    monkeypatch.setattr(factory, "_claude", fake)
    runs = folder / "runs"
    builder = runs / "builder.sessions"
    before = builder.read_bytes() if builder.is_file() else None
    costs = runs / "costs.jsonl"
    rows_before = costs.read_text(encoding="utf-8").splitlines() if costs.is_file() else []
    untouched = (trees[1] / "notes.txt").read_bytes()
    code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "train-resolve", None, None)
    assert code == 0 and out["role"] == "resolver" and out["model"] == "sonnet", out
    argv = calls[0]
    assert "--session-id" in argv and "--resume" not in argv, "never a resumed session"
    assert argv[argv.index("--agent") + 1] == "sdlc-factory:resolver", argv
    assert argv[argv.index("--model") + 1] == "sonnet", argv
    assert argv[argv.index("--effort") + 1] == "medium", "454 R4: the resolver's own effort"
    session = out["session"]
    assert (runs / "resolver.sessions").read_text(encoding="utf-8").split() == [session]
    assert (builder.read_bytes() if builder.is_file() else None) == before, "builder's untouched"
    rows = costs.read_text(encoding="utf-8").splitlines()
    assert rows[: len(rows_before)] == rows_before
    added = [json.loads(r) for r in rows[len(rows_before) :]]
    assert [(r["role"], r["model"], r["session"]) for r in added] == [
        ("resolver", "sonnet", session)
    ], added
    code, out = _run(capsys, factory.train.cmd_resolve, trees[1], "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert (trees[1] / "notes.txt").read_bytes() == untouched, "R10: left as the rebase left it"
    assert (trees[1] / ".sdlc" / "last-id").read_text(encoding="utf-8").strip() == "002"
    dirty = _git(trees[1], "status", "--porcelain").splitlines()
    assert not any("resolver.sessions" in d for d in dirty), "the session id went into the commit"
    committed = _git(trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/runs/resolver.sessions")
    assert committed.split() == [session]
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]


@needs_uv
def test_a_train_conflict_in_a_non_ascii_path_resolves(tmp_path, capsys) -> None:
    """149 R14 (bug 2026-11-18-73): stacking conflicts in a file whose name holds non-ASCII
    characters; the conflict names it as it is, never git's quoted form, and `--continue` stages it
    by that name and continues."""
    name = "docs/café.md"
    root = _repo(tmp_path, "true")
    (root / "docs").mkdir()
    (root / name).write_text("one\ntwo\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a non-ASCII file")
    _ready(root, "first", {name: "first's one\ntwo\n"})
    second = _ready(root, "second", {name: "second's one\ntwo\n"})
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    assert readings[-1]["files"] == [name], readings[-1]
    assert factory._conflicted(second) == [name]
    (second / name).write_text("first's one, and second's\ntwo\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, second, "002", True)
    assert (code, out["state"], out["resolved"]) == (0, "resolved", [name]), out
    assert _git(second, "show", f"HEAD:{name}").startswith("first's one, and second's")


@needs_uv
def test_train_resolve_runs_no_role_but_the_resolver(tmp_path, capsys, monkeypatch) -> None:
    """149 R4: `train-resolve --role builder` is refused before any session starts or any
    `.sessions` file is written; `--role resolver` is the one it takes."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    calls: list[list[str]] = []
    monkeypatch.setattr(
        factory, "_claude", lambda argv, cwd: calls.append(argv) or (1, "", "x", None)
    )
    runs = _folder(trees[1]) / "runs"
    before = sorted(p.name for p in runs.glob("*.sessions"))
    for role in ("builder", "code", "arbiter"):
        code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "train-resolve", role, None)
        assert code == 1 and "resolver" in out["refusals"][0], out
    assert not calls and sorted(p.name for p in runs.glob("*.sessions")) == before


@needs_uv
def test_a_stack_conflicting_on_last_id_too_resolves(tmp_path, capsys) -> None:
    """171 R11 (nit 2026-11-18-84): a stack that conflicts on both README.md and `.sdlc/last-id`
    (each change numbered locally, the base holding no counter) goes to the resolver with
    README.md alone; it writes only that, and `--continue` goes through, the counter holding the
    higher number: `_settle_counter()` staged it before `_stray()` reads the status, so the fence
    never counts it."""
    root, trees = _conflicting(tmp_path)
    counter = ".sdlc/last-id"
    assert _git(root, "ls-tree", "--name-only", "main", counter) == "", "the base has none"
    assert [(t / counter).read_text(encoding="utf-8").strip() for t in trees] == ["001", "002"]
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    assert readings[-1]["files"] == ["README.md"], readings[-1]
    sides = [_git(tree, "show", f"{rev}:{counter}") for rev in ("HEAD", "REBASE_HEAD")]
    assert sides == ["001", "002"], "both sides added the counter: it conflicted"
    status = {line[3:]: line[:2] for line in _git(tree, "status", "--porcelain").splitlines()}
    assert status[counter][1] == " ", ("settled and staged, never left to the resolver", status)
    _resolving(tree, ["README.md"])
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(tree, "show", f"HEAD:{counter}") == "002"
    assert (tree / counter).read_text(encoding="utf-8").strip() == "002"


@needs_uv
def test_a_resolution_outside_its_files_is_refused(tmp_path, capsys) -> None:
    """149 R8, R9: a resolution that also edits a tracked file the conflict didn't name, or
    leaves an untracked one, is refused by `--continue`, naming it, with nothing staged, no
    marker, and the rebase left under way; undone, the same resolution goes through, the file
    the replayed commit staged cleanly passing as the commit's own."""
    root, trees = _conflicting(tmp_path, extra={"notes.txt": "second's notes\n"})
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _resolving(tree, ["README.md"])
    marker = folder / "runs" / "land-resolved"

    def refused(label: str, stray: str) -> None:
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
        assert code == 1 and out["state"] == "refused", (label, out)
        why = out["refusals"][0]
        assert stray in why and "outside its conflicted files" in why, (label, why)
        assert not marker.exists(), f"{label}: no marker"
        assert factory._rebasing(tree), f"{label}: the rebase is left under way"
        assert factory._conflicted(tree) == ["README.md"], f"{label}: nothing staged"
        step = factory.run_records.read_land_step(
            (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        )
        assert any("resolve 002 --continue" in p for p in step["problems"]), (label, step)

    (tree / "LICENSE.txt").write_text("not the conflict's\n", encoding="utf-8")
    refused("untracked", "LICENSE.txt")
    (tree / "LICENSE.txt").unlink()
    with (tree / ".gitignore").open("a", encoding="utf-8") as f:
        f.write("# touched\n")
    refused("tracked", ".gitignore")
    _git(tree, "checkout", "--", ".gitignore")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(tree, "show", "HEAD:notes.txt") == "second's notes"


def _failed(root: Path, name: str) -> str | None:
    return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]["failed"]


def _outside_folder(tree: Path) -> list[str]:
    """`git status --porcelain` in a change's worktree, less its own folder's lines: what a
    refused `--continue`'s own records (`runs/land-step.md`) leave aside, the index and tree a
    resolution is judged on."""
    rel = f".sdlc/work/{tree.name}/"
    return [ln for ln in _git(tree, "status", "--porcelain").splitlines() if rel not in ln]


@needs_uv
def test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on(tmp_path, capsys):
    """279 (bugs 2026-12-04-59, -60): a resolution that leaves an in-place sed's backup of a
    conflicted file is refused naming it as one, with deleting it as the way on; the train then
    reads `eject`. Deleted, `resolve --continue` finishes, the change's refusal is cleared, and
    the train's next reading goes on rather than ejecting a change whose resolution was right.
    BSD's `-E` and GNU's `.bak` run in turn in one repo, each deleted back to the status the
    resolution had before it, which the last `--continue` then finishes (416)."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _resolving(tree, ["README.md"])
    resolved = _outside_folder(tree)
    for suffix in ("-E", ".bak"):
        backup = tree / f"README.md{suffix}"
        backup.write_text("second's one\ntwo\nthree\n", encoding="utf-8")
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
        assert code == 1 and out["state"] == "refused", (suffix, out)
        why = out["refusals"][0]
        assert f"README.md{suffix}" in why and "sed backup" in why, why
        step = factory.run_records.read_land_step(
            (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        )
        assert any(f"rm -- README.md{suffix}" in p for p in step["problems"]), step
        assert _failed(root, tree.name), f"{suffix}: the refusal is the train's"
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
        backup.unlink()
        assert _outside_folder(tree) == resolved, f"{suffix}: deleted, as the resolution was"
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _failed(root, tree.name) is None
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] != "eject" and not reading["ejected"], reading


@needs_uv
def test_a_sed_backup_refusal_quotes_each_path(tmp_path, capsys, monkeypatch) -> None:
    """298 R10 (2026-12-05-3): the `rm -- …` a sed backup's refusal suggests quotes each path
    (`shlex.join()`), so a backup named with a space is one word."""
    monkeypatch.setattr(factory.train, "SED_BACKUPS", (*factory.train.SED_BACKUPS, " old.bak"))
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _resolving(tree, ["README.md"])
    (tree / "README.md old.bak").write_text("second's one\ntwo\nthree\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and "sed backup" in out["refusals"][0], out
    step = factory.run_records.read_land_step(
        (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert any("rm -- 'README.md old.bak')" in p for p in step["problems"]), step


@needs_uv
def test_resolve_continue_reads_status_once(tmp_path, capsys, monkeypatch) -> None:
    """298 R12 (2026-11-20-44): `resolve --continue` reads `git status` once, before anything is
    staged, on a refusal that reaches the sed backup check and on a resolution that goes on. The
    print a refusal leaves the train, after `--continue`'s own checks (400 R7), reads its own and
    is stood in for here."""
    calls: list[Path] = []
    real = factory.landing._status_entries

    def counted(root: Path, olds: bool = False):
        calls.append(root)
        return real(root, olds)

    monkeypatch.setattr(factory.landing, "_status_entries", counted)
    monkeypatch.setattr(factory.train, "_worktree_print", lambda tree, folder: "a print")
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    _resolving(tree, ["README.md"])
    backup = tree / "README.md.bak"
    backup.write_text("second's one\ntwo\nthree\n", encoding="utf-8")
    calls.clear()
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and "sed backup" in out["refusals"][0], out
    assert len(calls) == 1, calls
    backup.unlink()
    calls.clear()
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert len(calls) == 1, calls


@needs_uv
def test_resolve_continue_refuses_when_status_cant_be_read(tmp_path, capsys, monkeypatch) -> None:
    """298 R12: a `git status` that can't be read refuses `resolve --continue`, never reads as an
    empty listing: nothing is staged and the rebase is still under way."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    _resolving(tree, ["README.md"])
    monkeypatch.setattr(factory.landing, "_status_entries", lambda root, olds=False: None)
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and out["refusals"][0] == "git status failed in the change's worktree", out
    assert factory._rebasing(tree), "the rebase was never continued"
    assert "README.md" in _git(tree, "ls-files", "-u"), "nothing staged"


def _refused_resolution(tmp_path: Path, capsys) -> tuple[Path, Path, Path]:
    """A train whose second change's resolution was refused on a sed backup, the train's next
    reading `eject`: (root, its worktree, the backup)."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    _resolving(tree, ["README.md"])
    backup = tree / "README.md.bak"
    backup.write_text("second's one\ntwo\nthree\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and out["state"] == "refused", out
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
    return root, tree, backup


def _train_entry(root: Path, name: str) -> dict:
    return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]


@needs_uv
def test_an_ejected_change_stays_ejected_after_resolve_continue(tmp_path, capsys) -> None:
    """279 (nit 2026-12-05-4): the person's `train --eject` puts the change back, its rebase
    with it, so a `resolve --continue` after it has nothing to finish and the change stays out."""
    root, tree, backup = _refused_resolution(tmp_path, capsys)
    code, ejected = _run(capsys, factory.train.cmd_train, root, eject=tree.name)
    assert code == 0 and ejected["state"] == "ejected", ejected
    before = _train_entry(root, tree.name)
    backup.unlink()
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and out["state"] == "refused", out
    assert _train_entry(root, tree.name) == before and before["ejected"], before
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert tree.name in [e["change"] for e in reading["ejected"]], reading


@needs_uv
def test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry(tmp_path, capsys) -> None:
    """279: a change the train records as ejected while its rebase is still under way, the
    refusal kept, is left as it is by a `resolve --continue` that then finishes: the refusal is
    cleared only while the change is live (`_train_cleared()`), so nothing brings it back."""
    root, tree, backup = _refused_resolution(tmp_path, capsys)
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["changes"][tree.name]["ejected"] = "the person's choice"
    path.write_text(json.dumps(state), encoding="utf-8", newline="\n")
    before = _train_entry(root, tree.name)
    assert before["failed"], "the refusal is kept"
    backup.unlink()
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _train_entry(root, tree.name) == before
    live = factory.train.train_live(json.loads(path.read_text(encoding="utf-8")))
    assert tree.name not in live, live


def _refusing_commits(root: Path, refuse: bool) -> None:
    """A `commit-msg` hook in the scratch repo, shared by its worktrees, that refuses every
    commit; False removes it."""
    hook = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    hook = hook / "hooks" / "commit-msg"
    if not refuse:
        hook.unlink()
        return
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text("#!/bin/sh\necho 'hook says no' >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)


@needs_uv
def test_a_rerun_commit_that_lands_clears_the_trains_refusal(tmp_path, capsys) -> None:
    """279: a train change whose landing commit is refused reads `eject`; once the cause is gone,
    `land` run again makes the commit, which clears the refusal, and the train goes on."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    _begin(root, capsys, "person")
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
    _refusing_commits(root, True)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
    _refusing_commits(root, False)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _failed(root, tree.name) is None
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] != "eject" and not reading["ejected"], reading


def _moving(tmp_path: Path, deletes_second: bool) -> tuple[Path, list[Path]]:
    """Two ready changes over `old.txt`: one moves it to `new.txt` (deletes it, adds the copy),
    the other edits its first line. With `deletes_second`, the second moves it (git's `UD` when it
    stacks); else the first does (`DU`)."""
    root = _repo(tmp_path, "true")
    (root / "old.txt").write_text("one\ntwo\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "old.txt")
    edit = {"old.txt": "edited one\ntwo\n"}
    move = {"new.txt": "one\nthree\nfour\nfive\n"}  # a split, never a rename git detects
    first = _ready(
        root, "first", edit if deletes_second else move, gone=() if deletes_second else ("old.txt",)
    )
    second = _ready(
        root,
        "second",
        move if deletes_second else edit,
        gone=("old.txt",) if deletes_second else (),
    )
    return root, [first, second]


def _carrying(tree: Path, files: list[str]) -> None:
    """The resolver's answer to a modify/delete: the deletion stands and the edit goes where the
    content went."""
    assert files == ["old.txt"], files
    (tree / "old.txt").unlink()
    (tree / "new.txt").write_text("edited one\nthree\nfour\nfive\n", encoding="utf-8")


@needs_uv
@pytest.mark.parametrize("deletes_second", [True, False], ids=["UD", "DU"])
def test_a_modify_delete_conflict_reaches_the_resolver_and_lands(
    tmp_path, capsys, deletes_second
) -> None:
    """196 (bug 2026-11-20-14): a stack where one change deletes a file the other edited goes to
    the resolver, told which side deleted it, where the surviving text is, what the other side
    changed and where the content went; it keeps the deletion and carries the edit into the moved
    file, `--continue` stages both and continues, the marker names both for the review, and the
    train lands."""
    root, trees = _moving(tmp_path, deletes_second)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    assert readings[-1]["files"] == ["old.txt"], readings[-1]
    tree, folder = trees[1], _folder(trees[1])
    prompt, _, _ = factory._land_task(tree, folder, "train-resolve", "resolver")
    side = "this change" if deletes_second else "the change it is stacked on"
    stage = ":2:" if deletes_second else ":3:"
    assert f"old.txt is deleted by {side}" in prompt, prompt
    assert f"git show {stage}old.txt" in prompt and "new.txt" in prompt, prompt
    assert "git diff " in prompt and " -- old.txt" in prompt, prompt
    _carrying(tree, ["old.txt"])
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(tree, "ls-tree", "--name-only", "HEAD", "old.txt") == "", "the deletion stands"
    assert _git(tree, "show", "HEAD:new.txt") == "edited one\nthree\nfour\nfive"
    marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
    assert marker[1] == "old.txt, new.txt", marker
    assert _git(tree, "status", "--porcelain") == ""
    readings = drive_train(factory, root, capsys, resolve=_carrying)
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]
    assert not (root / "old.txt").exists()
    assert (root / "new.txt").read_text(encoding="utf-8") == "edited one\nthree\nfour\nfive\n"


@needs_uv
@pytest.mark.parametrize("deletes_second", [True, False], ids=["UD", "DU"])
@pytest.mark.parametrize("stage_carried", [False, True], ids=["edited", "staged"])
def test_a_staged_modify_delete_resolution_lands(
    tmp_path, capsys, deletes_second, stage_carried
) -> None:
    """197 (bug 2026-11-20-23): in the order a landing runs it, the resolver carries the edit into
    the moved file, then the deletion is staged (`git rm`, as 194's resolver did), then
    `--continue`: no unmerged entry is left, and still the moved file passes the fence, the marker
    names both, and the train lands. Staged by the resolver too, the carried file is still named
    for the review. Every case leaves a clean status; one (`UD`, `staged`) is driven to `done`,
    as `test_a_modify_delete_conflict_reaches_the_resolver_and_lands` drives the edited ones
    (416)."""
    root, trees = _moving(tmp_path, deletes_second)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _carrying(tree, ["old.txt"])
    _git(tree, "rm", "-q", "--cached", "old.txt")
    if stage_carried:
        _git(tree, "add", "new.txt")
    assert factory._conflicted(tree) == [], "the staging left no unmerged entry"
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert out["carried"] == ["new.txt"], out
    assert _git(tree, "ls-tree", "--name-only", "HEAD", "old.txt") == "", "the deletion stands"
    assert _git(tree, "show", "HEAD:new.txt") == "edited one\nthree\nfour\nfive"
    marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
    assert marker[1] == "old.txt, new.txt", marker
    assert _git(tree, "status", "--porcelain") == ""
    if deletes_second and stage_carried:
        readings = drive_train(factory, root, capsys, resolve=_carrying)
        assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]


@needs_uv
def test_a_path_staged_as_kept_is_no_deletion(tmp_path, capsys) -> None:
    """Nit 2026-11-20-29: a modify/delete whose path the resolution staged as kept (`git add`, so
    it is back in the index) is no deletion: `deleted_sides()` reads it from neither the index's
    unmerged stages nor the commits, though one side deleted it and the other changed it."""
    root, trees = _moving(tmp_path, deletes_second=True)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    assert [d["path"] for d in factory.deleted_sides(tree)] == ["old.txt"]
    _git(tree, "add", "old.txt")
    assert factory._conflicted(tree) == [], "staged: no unmerged entry left"
    assert factory.deleted_sides(tree) == []


@needs_uv
def test_a_moved_file_the_resolution_deleted_is_not_carried(tmp_path, capsys) -> None:
    """Nit 2026-11-20-30: `_neither_side()` is True for a path git can't hash, but a moved file
    the resolution deleted never reaches it: `deleted_sides()` names only moved files still in the
    tree, so the deletion is refused as an edit outside the conflicted files, never carried."""
    root, trees = _moving(tmp_path, deletes_second=True)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    (tree / "old.txt").unlink()
    (tree / "new.txt").unlink()
    assert factory.train._neither_side(tree, "new.txt"), "git can't hash it"
    assert [d["moved"] for d in factory.deleted_sides(tree)] == [[]]
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (1, "refused"), out
    why = out["refusals"][0]
    assert "new.txt" in why and "outside its conflicted files" in why, why
    assert not (folder / "runs" / "land-resolved").exists(), "no marker"
    assert factory._rebasing(tree), "the rebase is left under way"


@needs_uv
@pytest.mark.parametrize("staged", [False, True], ids=["deleted", "git-rm"])
def test_a_deleted_both_modified_file_is_refused(tmp_path, capsys, staged) -> None:
    """197 (nit 2026-11-20-20): a conflicted file both sides changed (`UU`) that the resolution
    deletes, by hand or staged with `git rm`, is refused by `--continue`, naming it, with the
    rebase left under way: only one side of a modify/delete may go."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    if staged:
        _git(tree, "rm", "-q", "-f", "README.md")
    else:
        (tree / "README.md").unlink()
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (1, "refused"), out
    why = out["refusals"][0]
    assert "README.md" in why and "modify/delete" in why, why
    assert not (folder / "runs" / "land-resolved").exists(), "no marker"
    assert factory._rebasing(tree), "the rebase is left under way"


@needs_uv
def test_a_modify_delete_resolution_outside_the_moved_files_is_refused(tmp_path, capsys) -> None:
    """196: the files the deleting commit added or changed are the only ones beyond the conflict a
    modify/delete resolution may edit: another tracked file is still refused."""
    root, trees = _moving(tmp_path, deletes_second=True)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree = trees[1]
    _carrying(tree, ["old.txt"])
    (tree / "README.md").write_text("not the conflict's\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and "README.md" in out["refusals"][0], out
    assert "new.txt" not in out["refusals"][0], out


@needs_uv
def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys) -> None:
    """198 R1-R5 (bug 2026-11-20-27): a resolution that stages a path outside the replayed
    commit's own (an edit to a file it didn't touch, a new file, a `git rm` of a file only `HEAD`
    holds, a `git mv` of a file it didn't touch onto one it added) is refused by `--continue`,
    naming the path, with no marker and the rebase left under way; undone, the same resolution
    goes through, the file the replayed commit staged cleanly passing as its own. The four cases
    run in turn in one repo, each undone back to the status the resolution had before it, which
    the last `--continue` then finishes (416)."""
    root, trees = _conflicting(tmp_path, extra={"notes.txt": "second's notes\n"})
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _resolving(tree, ["README.md"])
    head_only = f".sdlc/work/{trees[0].name}/intent.md"
    assert _git(tree, "ls-tree", "--name-only", "REBASE_HEAD", head_only) == ""
    resolved = _outside_folder(tree)
    for how in ("edit", "add", "rm", "mv"):
        if how == "edit":
            stray = ".gitignore"
            with (tree / stray).open("a", encoding="utf-8") as f:
                f.write("# touched\n")
            _git(tree, "add", stray)
        elif how == "add":
            stray = "LICENSE.txt"
            (tree / stray).write_text("not the conflict's\n", encoding="utf-8")
            _git(tree, "add", stray)
        elif how == "rm":
            stray = head_only
            _git(tree, "rm", "-q", stray)
        else:
            # 235 R8: not the `edit` case's file, so this case alone pins that a rename's old path
            # is named when only its new path is the replayed commit's own.
            stray = INBOX
            _git(tree, "mv", "-f", stray, "notes.txt")
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
        assert code == 1 and out["state"] == "refused", (how, out)
        why = out["refusals"][0]
        assert stray in why and "outside its conflicted files" in why, (how, why)
        if how == "mv":
            assert "notes.txt" not in why, why
        assert not (folder / "runs" / "land-resolved").exists(), f"{how}: no marker"
        assert factory._rebasing(tree), f"{how}: the rebase is left under way"
        assert factory._conflicted(tree) == ["README.md"], f"{how}: nothing staged"
        if how == "add":
            _git(tree, "rm", "-q", "--cached", stray)
            (tree / stray).unlink()
        else:
            _git(tree, "checkout", "HEAD", "--", stray)
        if how == "mv":
            _git(tree, "checkout", "REBASE_HEAD", "--", "notes.txt")
        assert _outside_folder(tree) == resolved, f"{how}: undone, as the resolution was"
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(tree, "show", "HEAD:notes.txt") == "second's notes"
    assert _git(tree, "status", "--porcelain") == ""


@needs_uv
def test_resolve_continue_with_no_rebase_under_way_is_refused(tmp_path, capsys) -> None:
    """198 R8: `REBASE_HEAD` outlives its rebase; a `--continue` after the rebase finished refuses
    before it reads or stages anything, saying no rebase is under way."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tree, folder = trees[1], _folder(trees[1])
    _resolving(tree, ["README.md"])
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert not factory._rebasing(tree) and _git(tree, "rev-parse", "-q", "--verify", "REBASE_HEAD")
    marker = folder / "runs" / "land-resolved"
    before = marker.read_bytes()
    with (tree / ".gitignore").open("a", encoding="utf-8") as f:
        f.write("# touched\n")
    _git(tree, "add", ".gitignore")
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and "no rebase under way" in out["refusals"][0], out
    assert _git(tree, "diff", "--cached", "--name-only") == ".gitignore", "nothing else staged"
    assert marker.read_bytes() == before and _git(tree, "rev-parse", "HEAD") == head


@needs_uv
def test_resolve_continue_reads_rebase_head_once(tmp_path, capsys, monkeypatch) -> None:
    """198 R9 (nit 2026-11-20-28): a `--continue` with two staged deletions (the resolver's `git
    rm` of a modify/delete's file, and one the replayed commit made cleanly) reads `REBASE_HEAD`'s
    paths with one `diff-tree`, never a `cat-file` per deletion, and continues."""
    root = _repo(tmp_path, "true")
    (root / "old.txt").write_text("one\ntwo\n", encoding="utf-8")
    (root / "spare.txt").write_text("spare\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "old.txt and spare.txt")
    _ready(root, "first", {"old.txt": "edited one\ntwo\n"})
    second = _ready(
        root, "second", {"new.txt": "one\nthree\nfour\nfive\n"}, gone=("old.txt", "spare.txt")
    )
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    _carrying(second, ["old.txt"])
    _git(second, "rm", "-q", "--cached", "old.txt")
    staged = _git(second, "diff", "--cached", "--name-only", "--diff-filter=D").splitlines()
    assert sorted(staged) == ["old.txt", "spare.txt"], staged
    calls: list[list[str]] = []
    real = subprocess.run

    def recording(argv, *args, **kwargs):
        calls.append([str(a) for a in argv])
        return real(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", recording)
    code, out = _run(capsys, factory.train.cmd_resolve, second, "002", True)
    monkeypatch.undo()
    assert (code, out["state"]) == (0, "resolved"), out
    git = [c for c in calls if c and c[0] == "git"]
    assert not [c for c in git if "cat-file" in c], "no cat-file per deletion"
    reads = [c for c in git if "diff-tree" in c and "REBASE_HEAD" in c]
    assert len(reads) == 1, reads


# ------------------------------------------------------------- the base moves under the train (R10)


@needs_uv
def test_a_train_stop_has_a_plain_line_over_its_raw_text(tmp_path, capsys) -> None:
    """2026-11-18-20, in the train: a stray file refusing the stack, a stack git refuses and
    markers left after `resolve --continue` each record a plain line naming the way on, git's or
    the script's raw words under it, and the refusal keeps the raw words."""

    def stop(tree: Path) -> list[str]:
        return factory.run_records.read_land_step(
            (_folder(tree) / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        )["problems"]

    for sub in ("three", "two"):
        (tmp_path / sub).mkdir()
    root, _ = _three(tmp_path / "three", check="true")
    _begin(root, capsys)
    out = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")[-1]
    tree, num = Path(out["worktree"]), out["change"].split("-")[0]
    (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
    code, done = _run(capsys, factory.train.cmd_resolve, tree, num, False, onto=out["onto"])
    assert code == 1 and done["refusals"][0].startswith("uncommitted outside"), done
    plain, raw = stop(tree)
    assert (
        "stray.txt" in plain and f"/sdlc-factory:land {num}" in plain and raw == done["refusals"][0]
    )
    (tree / "stray.txt").unlink()
    code, done = _run(capsys, factory.train.cmd_resolve, tree, num, False, onto="0" * 40)
    assert code == 1 and done["refusals"][0].startswith("git rebase --onto"), done
    plain, raw = stop(tree)
    assert plain.startswith("stacking it onto") and f"/sdlc-factory:land {num}" in plain
    assert raw == done["refusals"][0]

    root, (_, second) = _conflicting(tmp_path / "two")
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda r: r.get("next") == "resolve")
    code, done = _run(capsys, factory.train.cmd_resolve, second, "002", True)
    assert code == 1 and "conflict markers left" in done["refusals"][0], "not resolved yet"
    plain, raw = stop(second)
    assert "factory.py resolve 002 --continue" in plain, "a plain line first"
    assert "eject 002" in plain and "sdlc.py resolve" not in plain, plain  # 298 R8
    assert raw.startswith("conflict markers left in: README.md"), "the raw text"


def _file_an_idea(root: Path, capsys, n: int) -> None:
    """Another session files an idea on the base branch: `inbox-commit`, a `File` commit."""
    text = (root / INBOX).read_text(encoding="utf-8")
    (root / INBOX).write_text(
        text + f"\n## [2026-10-02-{n}] [idea] Late {n}\n\nFiled meanwhile.\n", encoding="utf-8"
    )
    code, out = _run(capsys, sdlc.cmd_inbox_commit, root)
    assert code == 0, out


@needs_uv
def test_a_move_mid_train_re_stacks_the_rest_and_counts_once(tmp_path, capsys) -> None:
    """R10, 270 R4: an `inbox-commit` and a commit touching a code path, between `Close A` and B,
    are a move: B and C re-stack onto the base, the new tip is gated once more, B is reviewed
    again, the move counts once for the train, and B lands with `Close B`'s parent being B. With
    `[land] moves = 1` on the base branch, that first move is followed and a second, before C
    closes, stops the train, C back at its pre-train commit. The register beside a code path is
    never a register-only move."""
    root = _repo(tmp_path, check="true")
    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "land.moves = 1")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb", "cc")]
    names = [t.name for t in trees]
    base = _git(root, "rev-parse", "main")
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:1])
    assert readings[-1]["next"] == "close" and readings[-1]["change"] == names[1], readings[-1]
    pre = {n: c["pre"] for n, c in readings[-1]["changes"].items()}
    _file_an_idea(root, capsys, 1)
    _move(root, 1)
    more = drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:2])
    assert more[-1]["moves"] == 1, "one move, counted once for the train"
    steps = [(r["next"], r.get("change")) for r in readings + more]
    assert [c for step, c in steps if step == "gate"] == [names[2], names[2]], "one more gate"
    assert [c for step, c in steps if step == "stack"].count(names[1]) == 2, "B re-stacked"
    assert [c for step, c in steps if step == "review"].count(names[1]) == 2, "B reviewed again"
    subjects = _first_parent(root)
    assert subjects[:4] == [
        f"Close {names[1]}",
        _title(root, names[1]),
        "main moves on, 1",
        "File 2026-10-02-1",
    ], subjects
    assert "Late 1" in (root / INBOX).read_text(encoding="utf-8")
    text = _git(root, "show", f"{_closes(root)[names[1]]}:.sdlc/work/{names[1]}/runs/land-train.md")
    assert "STACKED ON: " + names[0] in text and "TIP GATE: PASS" in text

    _file_an_idea(root, capsys, 2)
    _move(root, 2)
    rest = drive_train(factory, root, capsys)
    assert rest[-2]["next"] == "stop" and "moved 2 times" in rest[-2]["reason"], rest[-2]
    assert rest[-1]["state"] == "stopped"
    assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 2
    tree = trees[2]
    assert tree.exists() and _git(tree, "rev-parse", "HEAD^") == base
    assert _git(tree, "status", "--porcelain") == ""
    assert subprocess.run(
        ["git", "-C", str(tree), "diff", "--quiet", pre[tree.name], "HEAD", "--", ".",
         ":(exclude).sdlc/work"], capture_output=True,
    ).returncode == 0  # fmt: skip
    assert not _state_file(root).exists()


def _title(root: Path, name: str) -> str:
    """A landed change's commit subject: its intent's title, as `land_message()` writes it."""
    own = _closes(root)
    return _git(root, "log", "-1", "--format=%s", own[name])


# ------------------------------------------------- a move of the register alone (270)


def _commit(root: Path, paths: dict[str, str], subject: str) -> str:
    for path, text in paths.items():
        (root / path).write_text(text, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "--allow-empty", "-m", subject)
    return _git(root, "rev-parse", "HEAD")


@pytest.mark.portable
def test_a_register_only_move_is_told_from_any_other(tmp_path, monkeypatch) -> None:
    """270 R1: a move is the register's alone when the base's new tip descends from the tip the
    train expected, their trees differ in the register or nowhere, and no live change's own
    commits touch the register; anything else, git failing included, is not."""
    root = _repo(tmp_path)
    only = factory.landing.register_only
    filed = REGISTER + "\n## [2026-10-02-1] [idea] Late\n\nx\n"
    old = _git(root, "rev-parse", "HEAD")
    new = _commit(root, {INBOX: filed}, "File 2026-10-02-1")
    assert only(root, old, new, []) is True, "a File commit"
    mixed = _commit(root, {"elsewhere.txt": "code\n"}, "a code commit")
    assert only(root, old, mixed, []) is False, "a File commit and a code path"
    empty = _commit(root, {}, "changes nothing")
    assert only(root, mixed, empty, []) is True, "no path at all"
    _git(root, "checkout", "-q", "-b", "side", old)
    rewritten = _commit(root, {INBOX: filed + "y\n"}, "a rewritten base")
    assert only(root, new, rewritten, []) is False, "the old tip isn't the new one's ancestor"
    carrying = _commit(root, {INBOX: filed + "z\n"}, "a change's own register edit")
    live = [{"on": rewritten, "stacked": carrying}, {"on": None, "stacked": None}]
    _git(root, "checkout", "-q", "main")
    assert only(root, old, new, live) is False, "a live change carries the register"
    assert only(root, old, new, live[1:]) is True, "a change not stacked yet carries nothing"
    monkeypatch.setattr(factory.landing, "_z_listing", lambda *a: None)
    assert only(root, old, new, []) is False, "git failing"


@needs_uv
def test_a_register_only_move_lands_with_no_new_gate(tmp_path, capsys) -> None:
    """270 R2, R3: an idea filed before A's close and another before B's are followed by the
    close's own rebase past: nothing re-stacks, the tip is gated once, B is reviewed once, and
    under `[land] moves = 1` the train still lands both, the two moves counted apart. Two changes
    take a move before each close, with B still to close after the first (339)."""
    root = _repo(tmp_path, check="true")
    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "land.moves = 1")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    names = [t.name for t in trees]
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
    assert readings[-1]["change"] == names[0], readings[-1]
    _file_an_idea(root, capsys, 1)
    readings += drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:1])
    _file_an_idea(root, capsys, 2)
    readings += drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == names, last
    assert (last["moves"], last["register_moves"]) == (0, 2), last
    ended = json.loads(_ran(capsys, factory.train._run_end, root, last, []))
    assert (ended["moves"], ended["register_moves"]) == (0, 2), ended
    steps = [(r["next"], r.get("change")) for r in readings]
    assert [c for step, c in steps if step == "gate"] == [names[1]], "one gate, at the tip"
    assert [c for step, c in steps if step == "stack"].count(names[1]) == 1, "B stacked once"
    assert [c for step, c in steps if step == "review"].count(names[1]) == 1, "B reviewed once"
    own = _closes(root)
    landing = _git(
        root, "ls-tree", "-d", "--name-only", own[names[1]], f".sdlc/work/{names[1]}/reviews/"
    )
    assert f".sdlc/work/{names[1]}/reviews/land-2" not in landing.splitlines(), landing
    attempts = [a for name, sha in own.items() for a in _gate_attempts(root, sha, name)]
    assert [a["verdict"] for a in attempts] == ["PASS"], attempts
    assert _first_parent(root)[:6] == [
        f"Close {names[1]}",
        _title(root, names[1]),
        "File 2026-10-02-2",
        f"Close {names[0]}",
        _title(root, names[0]),
        "File 2026-10-02-1",
    ]
    register = (root / INBOX).read_text(encoding="utf-8")
    assert "Late 1" in register and "Late 2" in register


@needs_uv
def test_a_change_carrying_the_register_re_stacks_on_a_register_move(tmp_path, capsys) -> None:
    """270 R6: B's own commit edits the register, so even a `File` commit alone, before B's close,
    is followed as any move: B re-stacks, where only `resolve --onto` handles the register."""
    root = _repo(tmp_path, check="true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    names = [t.name for t in trees]
    code, out = _run(capsys, factory.landing.cmd_land, trees[1], names[1][:3], "auto")
    assert (code, out["state"]) == (0, "committed"), out
    text = (trees[1] / INBOX).read_text(encoding="utf-8")
    (trees[1] / INBOX).write_text(text.replace("# Inbox", "# Inbox, as B left it"), "utf-8")
    _git(trees[1], "add", INBOX)
    _git(trees[1], "commit", "-q", "--amend", "--no-edit")
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:1])
    _file_an_idea(root, capsys, 1)
    more = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "stack")
    assert (more[-1]["change"], more[-1]["moves"]) == (names[1], 1), more[-1]
    steps = [(r["next"], r.get("change")) for r in readings + more]
    assert [c for step, c in steps if step == "stack"].count(names[1]) == 2, "B re-stacked"
    assert more[-1].get("register_moves") == 0, more[-1]


def _ran(capsys, fn, *args) -> str:
    capsys.readouterr()
    fn(*args)
    return capsys.readouterr().out


# ---------------------------------------------------------------- waiting its turn (145 R22)


def _waits(tree: Path) -> tuple[str, str | None]:
    rec = factory.run_records.read_land_step(
        (_folder(tree) / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    return rec["step"], rec["waits"]


@needs_uv
def test_a_waiting_change_records_what_it_waits_on(tmp_path, capsys) -> None:
    """145 R22: as the train turns to a change, each committed change after it records `wait`
    and the live change before it: to stack on while it isn't stacked, to close after once it is;
    the train lands all three as before."""
    root, trees = _three(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "stack")
    assert readings[-1]["change"] == names[1], readings[-1]
    assert _waits(trees[2]) == ("wait", f"stack on {names[1]}")
    assert _waits(trees[0])[0] != "wait", "a change before the one acted on never waits"
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
    assert readings[-1]["change"] == names[0], readings[-1]
    assert _waits(trees[1]) == ("wait", f"close after {names[0]}")
    assert _waits(trees[2]) == ("wait", f"close after {names[1]}")
    times = factory.run_records.read_land_times(
        (_folder(trees[2]) / factory.run_records.LAND_TIMES).read_text(encoding="utf-8")
    )
    assert any(row["step"] == "wait" for row in times), times
    drive_train(factory, root, capsys)
    assert [s for s in _first_parent(root) if s.startswith("Close ")] == [
        f"Close {n}" for n in reversed(names)
    ]


# ------------------------------------------------------- a resolution leaves it clean (147 R14)


@needs_uv
def test_a_resolution_leaves_the_worktree_clean(tmp_path, capsys) -> None:
    """147 R14: after `resolve --continue`, the landing agent's reply and `runs/land-resolved`
    are in the rebased commit, and the worktree is clean."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    out = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")[-1]
    tree, folder = trees[1], _folder(trees[1])
    reply = folder / "build" / f"land-{out['round']}.md"
    reply.parent.mkdir(exist_ok=True)
    reply.write_text("Kept both lines.\n\n## Evidence\n\n$ true\nexit: 0\n", encoding="utf-8")
    _resolving(tree, out["files"])
    code, done = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, done["state"]) == (0, "resolved"), done
    assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
    rel = f".sdlc/work/{tree.name}"
    marker = _git(tree, "show", f"HEAD:{rel}/runs/land-resolved")
    assert marker.splitlines() == [f"land-{out['round']}", "README.md"], marker
    assert "Kept both lines." in _git(tree, "show", f"HEAD:{rel}/build/land-{out['round']}.md")


@needs_uv
def test_a_failed_resolution_leaves_no_marker(tmp_path, capsys) -> None:
    """147 R14: a second conflict aborts the rebase, and the abort takes the staged marker with
    it: the branch is where it was, and no `runs/land-resolved` is left."""
    root = _repo(tmp_path)
    tree = _ready(root, "twice", {"README.md": "twice's one\ntwo\nthree\n"})
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "built")
    (tree / "README.md").write_text("twice's one, again\ntwo\nthree\n", encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "built again")
    (root / "README.md").write_text("main's one\ntwo\nthree\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main moves")
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto="main")
    assert (code, out["state"]) == (0, "conflict"), out
    (tree / "README.md").write_text("main's one, and twice's\ntwo\nthree\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", True)
    assert code == 1 and "second conflict" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head, "the abort put the branch back"
    assert not (_folder(tree) / "runs" / "land-resolved").exists(), "no marker left"


# ------------------------------------------------------------- one driver for a train (147 R15)


@pytest.mark.portable
def test_the_train_driver_takes_every_step_a_reading_names() -> None:
    """147 R15: `TRAIN_STEPS` lists every `next` `_train_reading()` can emit (its own `done()`
    calls, `_train_gate()`'s and the landing round's, as `land_verdict()` names them), and both
    the shared test driver (by a branch of `drive_train()`'s own, read from its source) and the
    loop (`RUN_STEPS`, a stop in `RUN_STOPS`, or `done`) take each; no test file keeps a driver
    of its own."""
    emitted = set(re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.train._train_reading)))
    for steps in (factory.train._train_gate, factory.train._train_build):
        emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
    emitted |= {"checks"}  # `checks_clearance()`'s `step`, named through `done()`
    verdicts = inspect.getsource(factory.landing.land_verdict)
    emitted |= set(re.findall(r'out\["next"\](?:, out\["\w+"\])? = \(?\s*"(\w+)"', verdicts))
    emitted |= {"eject", "stop"}  # `ejecting()` and `stopping()`
    emitted |= set(factory.train.ROUND_STEPS.values())  # a train round's, through `done(nxt)`
    emitted.discard("pass")  # a passing round goes on to the next change, never a step
    assert {"commit", "stack", "gate", "build", "review", "close", "done"} <= emitted
    assert emitted <= set(factory.train.TRAIN_STEPS), emitted - set(factory.train.TRAIN_STEPS)
    # The driver's own branches, read from its source: `nxt == "<step>"` and `nxt in (…)`.
    driver = inspect.getsource(drive_train)
    taken = set(re.findall(r'\bnxt == "([\w-]+)"', driver))
    for group in re.findall(r"\bnxt in \(([^)]*)\)", driver):
        taken |= set(re.findall(r'"([\w-]+)"', group))
    assert set(factory.train.TRAIN_STEPS) <= taken, set(factory.train.TRAIN_STEPS) - taken
    covered = set(factory.train.RUN_STEPS) | set(factory.train.RUN_STOPS) | {"done"}
    assert covered == set(factory.train.TRAIN_STEPS), covered ^ set(factory.train.TRAIN_STEPS)
    # 185: `accept` is both, the loop's own step while cleared and the person's while not.
    assert set(factory.train.RUN_STEPS) & set(factory.train.RUN_STOPS) == {"accept"}
    own = [f"def _{name}(" for name in ("drive", "land_train")]  # never this test's own text
    for path in (ROOT / "tests").glob("test_*.py"):
        text = path.read_text(encoding="utf-8")
        assert not any(d in text for d in own), path.name


# ------------------------------------------------------------- the loop: train --run (147)

SCRIPT = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
KEEPS = "VERDICT: CHANGES\n- CHANGE: bb.txt:1: say more\n\n## Evidence\n$ true\nexit: 0\n"


def _loop(root: Path, capsys) -> tuple[int, dict, str]:
    """`train --run` in process, its own steps each a subprocess: exit, JSON, progress lines."""
    capsys.readouterr()
    code = factory.train.cmd_train(root, run=True)
    said = capsys.readouterr()
    return code, json.loads(said.out), said.err


def _committed_step(root: Path, name: str) -> dict:
    """The `runs/land-step.md` a landed change's own commit holds."""
    own = _closes(root)[name]
    return factory.run_records.read_land_step(
        _git(root, "show", f"{own}:.sdlc/work/{name}/{factory.run_records.LAND_STEP.as_posix()}")
    )


@needs_uv
@pytest.mark.parametrize(
    "record, n", [("gate", 2), ("build", 2), ("gate", 1)], ids=["gate", "build", "gate-of-one"]
)
def test_train_run_stops_on_a_hand_written_record(tmp_path, capsys, monkeypatch, record, n) -> None:
    """199 R5: a green `build/land-1.gate.md` (or `.build.md`) written by hand on the tip's stacked
    commit is never copied into the train's state: `train --run` stops, naming it, and closes
    nothing. 217 R4: a train of one too."""
    build = '\nbuild = "true"\n' if record == "build" else ""
    root = _repo(tmp_path, check="true")
    if build:
        (root / ".sdlc" / "config.toml").write_text(
            _config('[commands]\ncheck = "true"' + build), encoding="utf-8"
        )
        _git(root, "commit", "-qam", "build")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")[:n]]
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    want = "build" if build else "gate"
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == want)
    assert readings[-1]["next"] == want and readings[-1]["change"] == trees[-1].name, readings[-1]
    tip = trees[-1]
    stacked = readings[-1]["changes"][tip.name]["stacked"]
    path = _folder(tip) / "build" / f"land-1.{record}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text(
        f"{record.upper()}: PASS\n\n## Attempt 1\n\nVerdict: PASS\n"
        f"Build: {stacked[:16]}\nExit: 0\n",
        encoding="utf-8",
        newline="\n",
    )
    code, out, _ = _loop(root, capsys)
    assert code == 1, out
    said = json.dumps(out)
    assert f"build/land-1.{record}.md isn't a record the script wrote" in said, out
    assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    kept = state["gates"] if record == "gate" else state.get("builds", [])
    assert not [g for g in kept if g["change"] == tip.name], kept


@needs_uv
@pytest.mark.real_processes
def test_train_run_records_each_step(tmp_path, capsys, monkeypatch) -> None:
    """147 R2: each step the loop takes is recorded by its command in the change's
    `runs/land-step.md`, which each landed commit holds as `close` with its place in the train;
    the loop says each step on stderr, one line a step."""
    root = _repo(tmp_path, check="true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    calls = fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert code == 0, out
    # 349 R9: through real child processes, no agent a step started held either loop's marker.
    assert calls() and [c for c in calls() if c["markers"]] == [], calls()
    lines = err.splitlines()
    for step, tree in (
        ("commit", trees[0]),
        ("commit", trees[1]),
        ("stack", trees[1]),
        ("gate", trees[1]),
        ("review", trees[1]),
        ("close", trees[0]),
        ("close", trees[1]),
    ):
        assert any(ln.startswith(f"train: {step} {tree.name}") for ln in lines), (step, err)
    for k, tree in enumerate(trees, 1):
        step = _committed_step(root, tree.name)
        assert step["step"] == "close" and step["train"] == {"k": k, "n": 2}, step
    review = _git(
        root,
        "show",
        f"{_closes(root)[trees[1].name]}:.sdlc/work/{trees[1].name}/reviews/land-1/behaviour.md",
    )
    assert review.startswith("VERDICT: PASS"), review


@pytest.mark.portable
def test_the_loop_runs_only_its_named_commands() -> None:
    """147 R3: `RUN_STEPS` names exactly the commands the loop may run; never `cases` or
    `--stop`, `--eject` only as the gate's step, and since 185 `accept` only as stacked and
    cleared (`_run_plan()`), the approver's `land-checks`, and `gate --land --build`."""
    commands = {" ".join(argv) for argvs in factory.train.RUN_STEPS.values() for argv in argvs}
    assert commands == {
        "land {change} --by {by}",
        "resolve {change} --onto {onto}",
        "agent {change} --task train-resolve",
        "resolve {change} --continue",
        "gate {change} --land",
        "train --eject {change}",
        "agent {change} --task land-review --role {role}",
        "agent {change} --task land-arbitrate",
        "agent {change} --task land-mend --role {role}",
        "land {change} --close",
        "accept {change}",
        "agent {change} --task land-checks",
        "gate {change} --land --build",
        # A train round behind the landing's yes (581 R17).
        "train --patch {change}",
        "agent {change} --task patch",
        "gate {change} --patch",
        "agent {change} --task patch-review --role {role}",
        "agent {change} --task patch-fix",
        "agent {change} --task patch-arbitrate",
        "agent {change} --task patch-mend --role {role}",
        "patch-verdicts {change} --record",
        "land {change} --patched",
        # A pair's upper round set aside, its code put back (614 R8).
        "train --aside {change}",
        # The marshal's ruling (596 R18), and nothing else for its step.
        "agent {change} --task marshal",
    }, commands
    assert factory.train.RUN_STEPS["marshal"] == (("agent", "{change}", "--task", "marshal"),)
    assert "marshal" in factory.train.TRAIN_STEPS
    # A gate's fault in autopilot's train, and a change the marshal put back (596 R10).
    assert factory.train.RUN_EJECTS == ("gate", "marshal")
    # 264 R9: a landing `reask` is a paid session, the person's: a stop, never a run step.
    assert set(factory.train.RUN_STOPS) == {"accept", "stop", "reask"}


def _stubbed_loop(
    tmp_path: Path, capsys, monkeypatch, reading: dict, result: dict | None = None
) -> tuple[int, dict, list]:
    """`train --run` over a train that names `reading` once and `done` after, its steps' commands
    answering `result` (exit 0 and no JSON when None), with no process started: the loop's own
    stops, apart from the commands they follow. Returns its exit, its JSON and the groups run."""
    readings = iter([reading, {"next": "done"}])
    ran: list = []
    monkeypatch.setattr(factory.train, "_run_one", lambda main, argv, cwd: (0, next(readings), ""))

    def group(main: Path, members: list) -> list[dict]:
        ran.append(members)
        answer = {"code": 0, "said": "", "out": None, **(result or {})}
        return [{"argv": argv, **answer} for argv, _ in members]

    monkeypatch.setattr(factory.train, "_run_group", group)
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    return code, json.loads(capsys.readouterr().out), ran


def _step(nxt: str, **parts) -> dict:
    return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}


@pytest.mark.portable
def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None:
    """264 R9: a landing reading naming `reask` stops the loop, which runs nothing: no ejection
    and no agent. The stop names the change, each role and that a fresh session is a paid run,
    and its way on is `land-reask` for each role, then the landing again, or leaving it out."""
    verdict_ = {"round": 1, "reask": ["behaviour", "code"], "mend": [], "problems": ["x"]}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("reask", verdict=verdict_))
    assert code == 1 and ran == [], out
    stopped = out["stopped"]
    assert stopped["next"] == "reask" and stopped["change"] == "002-bb", stopped
    assert "002-bb" in stopped["reason"] and "behaviour" in stopped["reason"], stopped
    assert "code" in stopped["reason"] and "paid" in stopped["reason"], stopped
    for role in ("behaviour", "code"):
        assert f"factory.py agent 002 --task land-reask --role {role}" in stopped["way_on"]
    assert "/sdlc-factory:land" in stopped["way_on"] and "leave 002 out" in stopped["way_on"]
    assert not out["ejected"], out
    assert "reask" not in factory.train.RUN_STEPS and "reask" in factory.train.RUN_STOPS


@pytest.mark.portable
def test_train_run_stops_at_a_failed_step(tmp_path, capsys, monkeypatch) -> None:
    """171 R13 (nit 2026-11-18-70): a step whose command exits non-zero stops the loop, naming
    the exit, and runs nothing after it."""
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"), {"code": 2})
    assert code == 1 and len(ran) == 1, (out, ran)
    assert out["stopped"]["next"] == "commit" and out["stopped"]["reason"] == "exit 2", out
    assert factory.train.PUT_BACK in out["stopped"]["way_on"], out


# Git's own words when another git process holds the index (268).
LOCKED = (
    "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\n"
    "Another git process seems to be running in this repository"
)


def _answers(monkeypatch, results: list[dict]) -> list:
    """Each group the loop runs answers the next of `results` (the last once they run out), its
    waits between tries skipped: the groups run, as `_stubbed_loop()` returns them."""
    answers, ran = iter(results), []
    monkeypatch.setattr(factory.train, "LOCK_WAIT", 0)

    def group(main: Path, members: list) -> list[dict]:
        ran.append(members)
        answer = {"code": 0, "said": "", "out": None, **next(answers, results[-1])}
        return [{"argv": argv, **answer} for argv, _ in members]

    monkeypatch.setattr(factory.train, "_run_group", group)
    return ran


@pytest.mark.portable
def test_train_run_retries_a_step_that_met_gits_lock(tmp_path, capsys, monkeypatch) -> None:
    """268: a step that fails on git's lock (`index.lock` held by another git process) is run
    again after a wait, and the train goes on when it then succeeds."""
    locked = {"code": 1, "out": {"state": "refused", "refusals": [LOCKED]}}
    ran = _answers(monkeypatch, [locked, {}])
    readings = iter([_step("commit"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert code == 0 and out["done"], out
    assert [m[0][0] for m in ran] == [["land", "002-bb", "--by", "auto"]] * 2, ran


@pytest.mark.portable
def test_train_run_stops_naming_the_lock_once_its_tries_are_spent(
    tmp_path, capsys, monkeypatch
) -> None:
    """268: a step that meets git's lock on every try stops after `LOCK_TRIES`, naming the lock
    as the cause, and the way on is to rerun the landing, never to eject or put back."""
    locked = {"code": 1, "said": LOCKED}
    ran = _answers(monkeypatch, [locked])
    readings = iter([_step("stack", onto="main"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert code == 1 and len(ran) == factory.train.LOCK_TRIES > 1, (out, ran)
    stopped = out["stopped"]
    assert "another git process" in stopped["reason"] and "index.lock" in stopped["reason"], out
    assert factory.train.RERUN in stopped["way_on"], out
    assert "eject" not in stopped["way_on"] and factory.train.PUT_BACK not in stopped["way_on"]


@pytest.mark.portable
def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None:
    """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
    it is tried once and left to the next reading; a step's `problem` naming the lock is git's."""

    def said(argv: list[str], **kw) -> dict:
        return {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}

    met = factory.train._met_lock
    assert met(said(["land", "002-bb"])), "a landing command's stderr"
    assert not met(said(["gate", "--land"])) and not met(said(["accept", "002-bb"]))
    problem = said(["gate", "--land"], said="", out={"problem": LOCKED})
    assert met(problem), "a problem the script words is never the host's output"
    assert not met(said(["land", "002-bb"], code=0)), "a step that succeeded met nothing"
    ran = _answers(monkeypatch, [{"code": 1, "said": LOCKED}, {}])
    readings = iter([_step("gate"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert (code, out.get("done")) == (0, True) and len(ran) == 1, (out, ran)


@pytest.mark.portable
def test_train_run_never_retries_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    """268: a refusal that isn't git's lock stops the loop at once, as before: one try."""
    refused = {"code": 1, "out": {"refusals": ["sdlc.py ship refused: a stray file"]}}
    ran = _answers(monkeypatch, [refused, {}])
    readings = iter([_step("commit"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert code == 1 and len(ran) == 1, (out, ran)
    assert out["stopped"]["reason"] == "sdlc.py ship refused: a stray file", out


@pytest.mark.portable
def test_train_run_stops_at_an_agents_problem(tmp_path, capsys, monkeypatch) -> None:
    """171 R13: an agent whose JSON holds `problem`, though it exited 0, stops the loop, naming
    the problem."""
    problem = {"out": {"problem": "the arbiter's reply holds no KEPT or DROPPED line"}}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("arbitrate"), problem)
    assert code == 1 and len(ran) == 1, (out, ran)
    assert out["stopped"]["reason"] == problem["out"]["problem"], out


@pytest.mark.portable
def test_train_run_stops_at_a_resolve_with_no_conflict(tmp_path, capsys, monkeypatch) -> None:
    """171 R13: `resolve` named with no conflicted file stops the loop before any agent starts,
    telling the person to run git status in the change's worktree."""
    reading = _step("resolve", files=[])
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, reading)
    assert code == 1 and ran == [], (out, ran)
    assert "with no conflicted file" in out["stopped"]["reason"], out
    assert out["stopped"]["way_on"].startswith("run git status in its worktree"), out


@pytest.mark.portable
def test_train_run_stops_at_the_trains_stop(tmp_path, capsys, monkeypatch) -> None:
    """171 R13: a train that reads `stop` (past `land.moves`) stops the loop with the train's own
    reason, and the way on puts every change not landed back."""
    why = "main moved 4 times while landing, past land.moves (3)"
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("stop", reason=why))
    assert code == 1 and ran == [], (out, ran)
    assert out["stopped"]["reason"] == why, out
    assert factory.train.PUT_BACK in out["stopped"]["way_on"], out


@needs_uv
def test_train_run_never_runs_a_prompted_command(tmp_path, capsys, monkeypatch) -> None:
    """147 R3: a change with an acceptance check not yet run stops the loop at its commit, whose
    `before` names `accept`; the loop never runs it, so `build/land-accept.md` is never written."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "checked", {"checked.txt": "checked\n"})
    (_folder(tree) / "checks.md").write_text(
        "# Checks\n\n> Acceptance checks.\n\n## Its file\n\n```sh\ntest -f checked.txt\n```\n",
        encoding="utf-8",
    )
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys, "person")
    code, out, _ = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "commit", out
    assert out["stopped"]["change"] == tree.name and "accept" in out["stopped"]["way_on"], out
    assert not (_folder(tree) / "build" / "land-accept.md").exists(), "accept never ran"
    assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B"), "nothing committed"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_train_run_stops_at_a_kept_change_and_resumes(tmp_path, capsys, monkeypatch) -> None:
    """147 R4, R2: over a base that moved, the landing reviewer of change one keeps a change: the
    loop exits naming `eject`, cause `review`, change one, its reason and the way on, recorded as
    a `stop` in one's `runs/land-step.md`; one is still at its stacked commit, and nothing is
    closed. Then it resumes, re-stacking two past one and landing it (two changes, 310)."""
    root, trees = _three(tmp_path, check="true", n=2)
    _move(root, 1)  # so change one moves, and its landing round is reviewed
    one = trees[0].name
    fake_claude(
        tmp_path,
        monkeypatch,
        {
            f"{one}:reviewer-behaviour": {"reply": KEEPS.replace("bb.txt", "aa.txt")},
            f"{one}:arbiter": {"reply": "- KEPT: behaviour: aa.txt:1: say more\n"},
        },
    )
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert code == 1, out
    stopped = out["stopped"]
    assert (stopped["next"], stopped["cause"], stopped["change"]) == ("eject", "review", one), out
    assert "kept 1 change" in stopped["reason"], stopped
    assert "/sdlc-factory:land" in stopped["way_on"] and "train --stop" in stopped["way_on"]
    reading = _run(capsys, factory.train.cmd_train, root)[1]
    assert _git(trees[0], "rev-parse", "HEAD") == reading["changes"][one]["stacked"]
    assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
    step = factory.run_records.read_land_step(
        (_folder(trees[0]) / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert step["step"] == "stop" and step["problems"] == [stopped["reason"], stopped["way_on"]]

    # 147 R5, R16: the person's `train --eject <one>` keeps the cause, then `train --run`
    # re-stacks two past it and lands it, its exit listing one's ejection with that cause.
    code, ejected = _run(capsys, factory.train.cmd_train, root, eject=one)
    assert code == 0 and ejected["cause"] == "review", ejected
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [trees[1].name]
    assert [(e["change"], e["cause"]) for e in out["ejected"]] == [(one, "review")]
    assert _first_parent(root)[0] == f"Close {trees[1].name}"


@needs_uv
def test_a_refusal_whose_cause_is_removed_resumes_at_its_step(tmp_path, capsys, monkeypatch):
    """147 R4, 400 R8: a step command that refuses stops the loop with its words; with its cause
    removed by hand, the rerun's reading names the step it refused again (`stack`), not an
    ejection, and the train lands all three with no new question."""
    root, trees = _three(tmp_path, check="true")
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    out = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")[-1]
    tree = Path(out["worktree"])
    (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
    code, out, _ = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "stack", out
    assert out["stopped"]["reason"].startswith("uncommitted outside"), out
    (tree / "stray.txt").unlink()
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("stack", tree.name), reading
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), (out, err)
    assert out["landed"] == [t.name for t in trees] and not out["ejected"], out


@needs_uv
def test_a_refused_commit_whose_stray_is_removed_commits(tmp_path, capsys) -> None:
    """400 R8 (#394): a `commit` refused on an untracked file outside the change's folder
    (`_ship_args()`) reads `eject` while the file is there; removed, the reading names `commit`
    again, and the landing commits."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    _begin(root, capsys, "person")
    (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "stray.txt" in out["refusals"][0], out
    assert _failed(root, tree.name), "the train is told"
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
    (tree / "stray.txt").unlink()
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] != "eject" and not reading["ejected"], reading


@needs_uv
def test_a_refusal_with_nothing_changed_stays_an_eject_naming_it(tmp_path, capsys) -> None:
    """400 R8: a rerun after a refusal with nothing in the worktree changed reads `eject`, cause
    `refusal`, its reason the refusal's words and that nothing changed since."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    _begin(root, capsys, "person")
    (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[0] == 1
    failed = _failed(root, tree.name)
    for _ in range(2):
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
        said = f"{failed}: nothing in its worktree changed since it refused"
        assert reading["reason"] == said, reading


@needs_uv
def test_a_refusal_records_its_worktree_print(tmp_path, capsys) -> None:
    """400 R7: a refusal stores its worktree's print beside `failed`, whether a rebase was under
    way, and no retry: the same worktree refused twice prints the same, a rewrite of
    `runs/land-step.md` included, and a stray changes it."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    folder = _folder(tree)
    _begin(root, capsys, "person")
    factory.train._train_fail(tree, folder, "the first refusal")
    first = _train_entry(root, tree.name)
    assert first["failed_print"] and first["failed_in_rebase"] is False, first
    assert first["retried"] is None, first
    factory._record_land(tree, folder, "stop", ["another line"])
    factory.train._train_fail(tree, folder, "the second refusal")
    assert _train_entry(root, tree.name)["failed_print"] == first["failed_print"]
    (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
    factory.train._train_fail(tree, folder, "the third refusal")
    assert _train_entry(root, tree.name)["failed_print"] != first["failed_print"]


@needs_uv
def test_a_refusal_fixed_in_the_uncommitted_folder_is_retried(tmp_path, capsys) -> None:
    """538 (#530): a `commit` refused on the change's own `intent.md`, untracked until that step,
    reads `eject` until the file is edited, then names `commit` again, and the landing commits."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    intent = _folder(tree) / "intent.md"
    whole = intent.read_text(encoding="utf-8")
    broken = "".join(ln for ln in whole.splitlines(True) if not ln.startswith("origin:"))
    assert broken != whole
    _begin(root, capsys, "person")
    intent.write_text(broken, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "origin" in " ".join(out["refusals"]), out
    refused = _train_entry(root, tree.name)["failed_print"]
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
    intent.write_text(whole, encoding="utf-8", newline="\n")
    assert factory.train._worktree_print(tree, _folder(tree)) != refused
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out


@needs_uv
def test_the_worktree_print_reads_untracked_files_and_never_runs(tmp_path) -> None:
    """538: an edit to any untracked file, a stray's included, changes the print; one under the
    change's `runs/` doesn't, nor does what a link points at, only where it points. A nested
    repo, which git lists as a directory, still leaves a print."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    folder = _folder(tree)
    away = tmp_path / "away.txt"
    away.write_text("outside\n", encoding="utf-8")
    (tree / "link").symlink_to(away)
    (tree / "dangling").symlink_to(tmp_path / "nowhere")
    (tree / "nested").mkdir()
    _git(tree / "nested", "init", "-q")
    (tree / "nested" / "inside.txt").write_text("its own\n", encoding="utf-8")
    assert ("??", "nested/") in factory.landing._status_entries(tree), "listed as a directory"
    factory._record_land(tree, folder, "stop", ["one line"])

    def now() -> str:
        said = factory.train._worktree_print(tree, folder)
        assert said
        return said

    first = now()
    factory._record_land(tree, folder, "stop", ["another line"])
    away.write_text("edited outside\n", encoding="utf-8")
    assert now() == first
    (tree / "lone.txt").write_text("edited\n", encoding="utf-8")
    second = now()
    assert second != first
    (tree / "link").unlink()
    (tree / "link").symlink_to(tmp_path / "nowhere")
    assert now() != second


@needs_uv
def test_the_worktree_print_is_none_when_a_listed_file_is_gone(tmp_path, monkeypatch) -> None:
    """538: an untracked file git listed that can't be read leaves nothing to compare (400 R11)."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    entries = [*factory.landing._status_entries(tree), ("??", "gone.txt")]
    monkeypatch.setattr(factory.landing, "_status_entries", lambda root, olds=False: entries)
    assert factory.train._worktree_print(tree, _folder(tree)) is None


@needs_uv
@pytest.mark.parametrize("how", ["no-print", "unreadable"])
def test_a_refusal_with_no_print_stays_an_eject(tmp_path, capsys, monkeypatch, how) -> None:
    """400 R11: a refusal with no `failed_print` (a state written before it was kept), or a print
    git can't read now, reads `eject` as before, its reason the refusal's words alone."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    _begin(root, capsys, "person")
    factory.train._train_fail(tree, _folder(tree), "an old refusal")
    if how == "no-print":
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["changes"][tree.name].pop("failed_print")
        path.write_text(json.dumps(state), encoding="utf-8", newline="\n")
    else:
        monkeypatch.setattr(factory.train, "_worktree_print", lambda tree, folder: None)
    (tree / "other.txt").write_text("changed since\n", encoding="utf-8")
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
    assert reading["reason"] == "an old refusal", reading


@needs_uv
@pytest.mark.parametrize("cause", ["gate", "review"])
@pytest.mark.usefixtures("ejecting")
def test_a_gate_or_review_fault_is_never_retried(tmp_path, capsys, cause) -> None:
    """400 R9: only a refusal is retried: a change at fault in a red tip, or one its landing
    review stops, reads the same `eject` after its worktree is edited."""
    if cause == "gate":
        root, trees = _three(tmp_path, check="test ! -f bb.txt")
        _begin(root, capsys)
        review = arbitrate = None
    else:
        root, trees = _three(tmp_path, check="true")
        _begin(root, capsys)
        review, arbitrate = _keeping(trees[1].name)
    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate,
                           until=lambda r: r.get("next") == "eject")  # fmt: skip
    first = readings[-1]
    assert (first["next"], first["change"], first["cause"]) == ("eject", trees[1].name, cause)
    (trees[1] / "note.txt").write_text("edited by hand\n", encoding="utf-8")
    code, again = _run(capsys, factory.train.cmd_train, root)
    keys = ("next", "change", "cause", "reason")
    assert {k: again[k] for k in keys} == {k: first[k] for k in keys}, again


@needs_uv
def test_a_retried_resolution_runs_only_resolve_continue(tmp_path, capsys) -> None:
    """400 R10: a fresh stack's conflict goes to the resolver; a refused `resolve --continue`
    whose cause is removed while that rebase is still under way reads `resolve` with `retried`,
    for which the loop runs `resolve --continue` alone, and it goes on."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    fresh = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")[-1]
    assert not fresh.get("retried"), fresh
    groups, _ = factory.train._run_plan(root, fresh)
    assert [g[0][0][0] for g in groups] == ["agent", "resolve"], "a fresh stack resolves afresh"
    tree = trees[1]
    _resolving(tree, ["README.md"])
    backup = tree / "README.md.bak"
    backup.write_text("second's one\ntwo\nthree\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert code == 1 and out["state"] == "refused", out
    assert _train_entry(root, tree.name)["failed_in_rebase"] is True
    backup.unlink()
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"], reading["retried"]) == ("resolve", tree.name, True)
    groups, stop = factory.train._run_plan(root, reading)
    assert stop is None and [[argv for argv, _ in g] for g in groups] == [
        [["resolve", tree.name, "--continue"]]
    ], groups
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert not _train_entry(root, tree.name).get("retried"), "cleared once it finished"


@needs_uv
def test_a_train_names_a_readiness_refusal_as_its_cause(tmp_path, capsys) -> None:
    """212: a change the landing can no longer take when the train reads it (its decision gone,
    so `_land_readiness()` refuses it) is named for ejection with cause `refusal`, which the loop
    leaves to the person, never `review` or `gate`, which it doesn't."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    _begin(root, capsys, "person")
    (_folder(tree) / "decision.md").unlink()
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("eject", tree.name), reading
    assert reading["cause"] == "refusal" and "isn't ready" in reading["reason"], reading
    assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B"), "nothing committed"


@needs_uv
def test_train_run_stops_at_a_refused_push(tmp_path, capsys, monkeypatch) -> None:
    """147 R4: a close whose push is refused has landed the change, and stops the loop with
    close's own words. The remote refuses the push itself (685 R8: one that can't be read is
    refused before the merge now)."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "config.toml").write_text(
        _config('[git]\npush = ["close"]\n'), encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "push on close")
    bare = tmp_path / "origin.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "origin", "main")
    hook = bare / "hooks" / "pre-receive"
    hook.write_text("#!/bin/sh\necho 'no pushes today' >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    stopped = out["stopped"]
    assert code == 1 and (stopped["next"], stopped["change"]) == ("close", trees[0].name), out
    assert "/sdlc:publish" in stopped["way_on"], stopped
    assert out["landed"] == [trees[0].name], "the change has landed"
    assert _first_parent(root)[0] == f"Close {trees[0].name}"


@needs_uv
def test_train_run_stops_when_nothing_moves(tmp_path, capsys, monkeypatch) -> None:
    """147 R4: the same step named for the same change twice in a row, with the train's state
    unchanged, is a stop: here every step is stood in for by one that does nothing."""
    root, trees = _three(tmp_path, check="true")
    _begin(root, capsys)
    ran: list[list[str]] = []

    def idle(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
        ran.extend(argv for argv, _ in group)
        return [{"argv": argv, "code": 0, "out": {}, "said": ""} for argv, _ in group]

    monkeypatch.setattr(factory.train, "_run_group", idle)
    code, out, _ = _loop(root, capsys)
    stopped = out["stopped"]
    assert code == 1 and (stopped["next"], stopped["change"]) == ("commit", trees[0].name), out
    assert "twice" in stopped["reason"] and "/sdlc-factory:land" in stopped["way_on"], stopped
    # The marshal's plan first (596), which with no reply falls back: the state moved.
    plan = ["agent", trees[0].name, "--task", "marshal"]
    assert ran == [plan, ["land", trees[0].name, "--by", "auto"]], "one try, then the stop"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_train_run_ejects_a_gate_fault_and_lands_the_rest(tmp_path, capsys, monkeypatch) -> None:
    """147 R5: a check that fails whenever change one's file exists: one `train --run` ends
    `done` with two re-stacked past it and landed; one is back at its pre-train commit, its
    committed `runs/land-step.md` says `eject` and names its gate file, and the exit JSON lists it
    under `ejected` with cause `gate` and the undo `--eject` printed (two changes, 310)."""
    root, trees = _three(tmp_path, check="test ! -f aa.txt", n=2)
    base = _git(root, "rev-parse", "main")
    _move(root, 1)  # so change one moves, and its ejection has an undo
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [trees[1].name]
    [ejected] = out["ejected"]
    assert (ejected["change"], ejected["cause"]) == (trees[0].name, "gate"), ejected
    assert out["undos"] and out["undos"][0]["undo"].startswith("git reset --keep "), out
    assert _first_parent(root)[0] == f"Close {trees[1].name}"
    tree = trees[0]
    assert _git(tree, "rev-parse", "HEAD^") == base and _git(tree, "status", "--porcelain") == ""
    rel = f".sdlc/work/{tree.name}"
    step = factory.run_records.read_land_step(
        _git(tree, "show", f"HEAD:{rel}/{factory.run_records.LAND_STEP.as_posix()}")
    )
    assert step["step"] == "eject" and f"{tree.name}/build/land-1.gate.md" in step["problems"][0]


@needs_uv
def test_the_loops_run_with_no_memo(tmp_path, capsys, monkeypatch) -> None:
    """385 R4: `train --run` entered under an open memo, as `main()` enters it, runs its body with
    none: each of the loop's own calls (`_run_one()`, `_run_retried()`, `_run_end()`) finds
    `_GIT_MEMO` None, each step opening its own; once it returns, the outer memo is back, emptied.
    The loop writes no train itself, every `write_train` being a step's; autopilot's loop is
    `test_autopilot.py`'s `test_the_autopilot_loop_runs_with_no_memo`."""
    root, _ = _three(tmp_path, check="true", n=1)
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    seen: list[tuple[str, bool]] = []

    def wrap(name: str) -> None:
        real = getattr(factory.train, name)

        def wrapped(*args, **kwargs):
            seen.append((name, factory._GIT_MEMO is None))
            return real(*args, **kwargs)

        monkeypatch.setattr(factory.train, name, wrapped)

    for name in ("_run_one", "_run_retried", "_run_end"):
        wrap(name)
    with factory.git_memo():
        outer = factory._GIT_MEMO
        assert factory._git(root, "rev-parse", "HEAD")
        code, out, _ = _loop(root, capsys)
        assert factory._GIT_MEMO is outer and outer == {}, "the outer memo, back and emptied"
    assert (code, out.get("done")) == (0, True), out
    assert {n for n, _ in seen} == {"_run_one", "_run_retried", "_run_end"}, seen
    assert all(none for _, none in seen), f"the loop ran with a memo open: {seen}"


@needs_uv
@pytest.mark.real_processes
def test_a_read_after_a_child_is_gits(tmp_path) -> None:
    """385 R5: under an open memo, a change's branch tip read through `factory._git()`, then a
    real `landing._run_one()` child that moves that branch (`fresh`, two commits behind `main`),
    then read again: the second read is git's, never the memo's."""
    root = _repo(tmp_path)
    assert sdlc.cmd_new(root, "aa", 2, None, worktree=True) == 0
    tree = next((root / ".claude" / "worktrees").iterdir())
    for name in ("one.txt", "two.txt"):
        (root / name).write_text(f"{name}\n", encoding="utf-8", newline="\n")
        _git(root, "add", name)
        _git(root, "commit", "-q", "-m", name)
    ref = f"refs/heads/{tree.name}"
    with factory.git_memo():
        old = factory._git(tree, "rev-parse", ref)
        assert factory._git(tree, "rev-parse", ref) == old and factory._GIT_MEMO, "kept"
        code, out, said = factory.train._run_one(root, ["fresh", "001"], tree)
        assert (code, (out or {}).get("state")) == (0, "fast-forwarded"), said
        new = factory._git(tree, "rev-parse", ref)
    assert new == _git(tree, "rev-parse", ref) == _git(root, "rev-parse", "main") != old


@needs_uv
def test_a_second_train_run_refuses_while_one_runs(tmp_path, capsys, monkeypatch) -> None:
    """147 R6: while the run lock is held, a second `--run`, `--begin`, `--eject` and `--stop`
    refuse and a plain reading says `running: true`, none of them touching the state file; with
    the loop's marker set (`TRAIN_RUN_ENV`), each goes ahead."""
    root, trees = _three(tmp_path)
    _begin(root, capsys)
    state = _state_file(root)
    before = state.read_bytes()
    monkeypatch.delenv(factory.train.TRAIN_RUN_ENV, raising=False)
    with factory.train.run_lock(root) as held:
        assert held
        for kwargs in (
            {"run": True},
            {"begin": ["1"], "by": "auto"},
            {"eject": "2"},
            {"stop": True},
        ):
            code, out = _run(capsys, factory.train.cmd_train, root, **kwargs)
            assert code == 1 and "train --run is under way" in out["refusals"][0], (kwargs, out)
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert code == 0 and out == {"under_way": True, "running": True}, out
        assert state.read_bytes() == before, "nothing written"
        monkeypatch.setenv(factory.train.TRAIN_RUN_ENV, "held")
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert code == 0 and out["next"] == "marshal" and "running" not in out, out  # 596's plan
        code, out = _run(capsys, factory.train.cmd_train, root, eject="2")
        assert "no fault" in out["refusals"][0], "past the lock, to its own check"
        code, out = _run(capsys, factory.train.cmd_train, root, begin=["1"], by="auto")
        assert "a train is under way" in out["refusals"][0], "past the lock, to its own check"
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped", out
    with factory.train.run_lock(root) as held:
        assert held, "let go when its holder ended"


@needs_uv
@pytest.mark.real_processes
def test_train_run_cancels_between_steps(tmp_path, capsys, monkeypatch) -> None:
    """147 R7: `--cancel` with no loop running refuses; a cancel asked while change two's review
    runs lets that step finish, then the loop exits `cancel`, removes the file and leaves the
    train under way; a rerun lands the batch. Two changes are enough for a step in flight and a
    rerun (339)."""
    root, trees = _three(tmp_path, check="true", n=2)
    code, out = _run(capsys, factory.train.cmd_train, root, cancel=True)
    assert code == 1 and "no train --run is under way" in out["refusals"][0], out
    cancel = [sys.executable, str(SCRIPT), "train", "--cancel"]
    calls = fake_claude(
        tmp_path,
        monkeypatch,
        {
            f"{trees[1].name}:reviewer-behaviour": {"run": cancel},
        },
    )
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "cancel", out
    ran = [c["change"] for c in calls() if c["agent"] != "marshal"]  # its plan (596)
    assert ran == [trees[1].name], "the step in flight finished"
    assert not (_state_file(root).parent / factory.train.TRAIN_CANCEL).exists()
    assert factory.read_train(root) is not None, "the train is still under way"
    assert not [s for s in _first_parent(root) if s.startswith("Close ")]
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [t.name for t in trees], out


@needs_uv
@pytest.mark.real_processes
def test_train_run_starts_a_rounds_reviewers_together(tmp_path, capsys, monkeypatch) -> None:
    """147 R10: a resolved conflict's landing round needs every reviewer at the run's depth; the
    loop starts their sessions together, so each starts before any ends. Its pool fits them all
    (355: a pool of 24 keeps 7 slots for agents), whatever this machine's cores."""
    root = _repo(tmp_path, "true", light=False)
    (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 24\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "machine.slots = 24")
    trees = [_ready(root, "first", {"README.md": "first's one\ntwo\nthree\n"}),
             _ready(root, "second", {"README.md": "second's one\ntwo\nthree\n"})]  # fmt: skip
    second = trees[1].name
    resolved = {"README.md": "first's one, and second's\ntwo\nthree\n"}
    plan = {f"{second}:resolver": {"write": resolved}}
    for role in REVIEWED:
        plan[f"{second}:reviewer-{role}"] = {"meet": meet(tmp_path / "met", len(REVIEWED))}
    calls = fake_claude(tmp_path, monkeypatch, plan)
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    reviews = [c for c in calls() if c["change"] == second and c["agent"].startswith("reviewer-")]
    assert len(reviews) == len(REVIEWED), reviews
    assert all(c["met"] for c in reviews), ("together", reviews)
    assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")


# How long a killed-loop test waits for its loop to reach the point it is killed at, in seconds:
# a bound on a hang, never a pause, since each poll ends the moment the marker file appears. The
# loop's startup takes a minute or more on a loaded machine; one bound for every kill test.
STARTED_WITHIN = 120


@needs_uv
@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
@pytest.mark.real_processes
def test_a_killed_train_run_resumes(tmp_path, capsys, monkeypatch) -> None:
    """147 R8: a loop killed while a stand-in reviewer blocks leaves state a second `train --run`
    resumes from: every change closed once, and no branch carries another change's commit.
    147 R1: that `train --run`, its agents stood in for by a fake `claude`, ends `done` with three
    `Close` commits on the base branch's first-parent line, in order, gated once."""
    root, trees = _three(tmp_path, check="true")
    flag = tmp_path / "blocked"
    calls = fake_claude(
        tmp_path,
        monkeypatch,
        {
            f"{trees[1].name}:reviewer-behaviour": {"block": str(flag)},
        },
    )
    _begin(root, capsys)
    loop = subprocess.Popen(
        [sys.executable, str(SCRIPT), "train", "--run"],
        cwd=root,
        start_new_session=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    started = Path(str(flag) + ".started")
    deadline = time.monotonic() + STARTED_WITHIN
    while not started.exists() and loop.poll() is None and time.monotonic() < deadline:
        time.sleep(0.05)
    assert started.exists(), "the reviewer never started"
    os.killpg(loop.pid, signal.SIGKILL)
    loop.wait(30)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    names = [t.name for t in trees]
    assert out["landed"] == names and out["ejected"] == [] and out["gates"] == 1, out
    closes = [s for s in _first_parent(root) if s.startswith("Close ")]
    assert closes == [f"Close {n}" for n in reversed(names)], closes
    agents = {c["agent"] for c in calls()} - {"marshal"}  # its plan (596)
    assert agents == {"reviewer-behaviour"}, "the stacked ones reviewed"
    assert not _state_file(root).exists()
    for name, own in _closes(root).items():
        touched = _git(root, "show", "--format=", "--name-only", own).splitlines()
        assert all(
            not p.startswith(".sdlc/work/") or p.startswith(f".sdlc/work/{name}/") for p in touched
        ), (name, touched)


# A host's `[commands] check` that blocks for good on its first call, writing `<flag>.started`,
# and passes once `<flag>` exists: a loop killed at its gate, with no shebang file to start.
BLOCKING_CHECK = """\
import pathlib, sys, time
flag = pathlib.Path(sys.argv[1])
if not flag.exists():
    pathlib.Path(sys.argv[1] + ".started").touch()
    while not flag.exists():
        time.sleep(0.1)
"""


def _killed_at_its_gate(tmp_path: Path, capsys, popen: dict, kill) -> None:
    """A `train --run` started with `popen`, killed by `kill(proc)` while the host's check blocks
    at the tip's gate, then run again: the second run gates afresh and ends `done`, each change
    closed once, and no `Close` commit carries another change's folder. The behaviour checks the
    stacked changes owe are written as the agent would reply, so no agent starts."""
    script, flag = tmp_path / "gate.py", tmp_path / "blocked"
    script.write_text(BLOCKING_CHECK, encoding="utf-8", newline="\n")
    py = Path(sys.executable).as_posix()
    # Two changes are enough for "no `Close` carries another's folder" (310).
    root = _repo(tmp_path, check=f'"{py}" "{script.as_posix()}" "{flag.as_posix()}"')
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    _begin(root, capsys)
    loop = subprocess.Popen(
        [sys.executable, str(SCRIPT), "train", "--run"],
        cwd=root,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        **popen,
    )
    started = Path(str(flag) + ".started")
    try:
        deadline = time.monotonic() + STARTED_WITHIN
        while not started.exists() and loop.poll() is None and time.monotonic() < deadline:
            time.sleep(0.05)
        assert started.exists(), f"the gate never started (exit {loop.poll()})"
    finally:  # 239: the loop and its blocking check never outlive the test, pass or fail
        with contextlib.suppress(OSError):
            kill(loop)
        loop.wait(30)
        flag.touch()
    for tree in trees:
        for land in (_folder(tree) / "reviews").glob("land-*"):
            (land / "behaviour.md").write_text(
                verdict(factory, "behaviour"), encoding="utf-8", newline="\n"
            )
            _recorded(land / "behaviour.md")
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    names = [t.name for t in trees]
    closes = [s for s in _first_parent(root) if s.startswith("Close ")]
    assert closes == [f"Close {n}" for n in reversed(names)], closes
    for name, own in _closes(root).items():
        touched = _git(root, "show", "--format=", "--name-only", own).splitlines()
        assert all(
            not p.startswith(".sdlc/work/") or p.startswith(f".sdlc/work/{name}/") for p in touched
        ), (name, touched)


@needs_uv
@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
@pytest.mark.real_processes
def test_a_train_run_killed_at_its_gate_resumes(tmp_path, capsys) -> None:
    """171 R17's body on POSIX, so the Windows test's path through the gate is shown here too: a
    loop killed with its process group while the host's check blocks resumes."""
    _killed_at_its_gate(
        tmp_path,
        capsys,
        {"start_new_session": True},
        lambda proc: os.killpg(proc.pid, signal.SIGKILL),
    )


@needs_uv
@pytest.mark.portable
@pytest.mark.skipif(os.name != "nt", reason="kills a process tree with taskkill, on Windows")
@pytest.mark.real_processes
def test_a_killed_train_run_resumes_on_windows(tmp_path, capsys) -> None:
    """171 R17 (idea 2026-11-18-67): `train --run` in a process group of its own, killed with its
    whole tree by `taskkill /T /F` while the host's check blocks at the gate, leaves state a
    second run resumes from. It blocks at the gate, not at an agent: the fake `claude` is a
    shebang file Windows can't start."""

    def kill(proc: subprocess.Popen) -> None:
        subprocess.run(
            ["taskkill", "/T", "/F", "/PID", str(proc.pid)],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )

    _killed_at_its_gate(
        tmp_path, capsys, {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}, kill
    )


# ------------------------------------------------------- an ejection leaves a durable record (174)


@pytest.mark.portable
def test_the_cores_train_gate_copy_reads_every_gate_line() -> None:
    """175 R10: `run_records.TRAIN_GATE_RE` reads each `GATE:` line `train_record()` writes, a
    red prefix of two and a green tip, and the record's path is `run_records.LAND_TRAIN`."""
    state = {"order": ["001-a", "002-b"], "base": "main", "changes": {"001-a": {}, "002-b": {}}}
    gates = [
        {"prefix": 2, "verdict": "FAIL", "commit": "ab" * 20, "file": "002-b/build/land-1.gate.md"},
        {"prefix": 1, "verdict": "PASS", "commit": "cd" * 20, "file": "001-a/build/land-1.gate.md"},
    ]
    text = factory.train.train_record(state, "002-b", gates)
    lines = [ln for ln in text.splitlines() if ln.startswith("GATE: ")]
    read = [sdlc.run_records.TRAIN_GATE_RE.match(ln) for ln in lines]
    assert len(lines) == 2 and all(read), lines
    assert [m.groups() for m in read] == [
        ("2", "FAIL", "ab" * 6, "002-b/build/land-1.gate.md"),
        ("1", "PASS", "cd" * 6, "001-a/build/land-1.gate.md"),
    ]
    assert not sdlc.run_records.TRAIN_GATE_RE.match(text.splitlines()[4]), "TIP GATE: isn't"
    assert not hasattr(factory.landing, "LAND_TRAIN"), "one name, factory.py's"


# ------------------------------------------------- an ejection's row names its train (180 R4, R5)


@needs_uv
def test_an_ejection_that_cant_be_recorded_still_ejects(tmp_path, capsys) -> None:
    """180 R5: when the row can't be appended (`OSError`, here a directory where the file goes),
    the change is ejected all the same, its undo printed and the train's state written, and the
    failure is a problem naming the file. Two changes are enough for a red tip with the fault in
    the second (416)."""
    root, trees = _three(tmp_path, check="test ! -f bb.txt", n=2)
    tree = trees[1]
    (_folder(tree) / "runs" / "ejections.jsonl").mkdir(parents=True)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert [e["change"] for e in readings[-1]["ejected"]] == [tree.name]
    [did] = [r["did"] for r in readings if r.get("next") == "eject"]
    assert did["state"] == "ejected" and did["undo"], did
    assert [p for p in did["problems"] if "runs/ejections.jsonl" in p], did


@needs_uv
def test_a_stop_that_cant_be_recorded_still_stops(tmp_path, capsys) -> None:
    """Nit 2026-11-19-55, 180 R5: the stop's half of it. When a change's row can't be appended,
    the train stops all the same, that change put back, and the failure is a problem naming the
    change and the file."""
    root, trees = _three(tmp_path)
    tree = trees[0]
    (_folder(tree) / "runs" / "ejections.jsonl").mkdir(parents=True)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o["next"] == "close")
    assert readings[-1]["changes"][tree.name].get("pre"), readings[-1]
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert tree.name in [p["change"] for p in out["put_back"]], out
    assert [
        p for p in out["problems"] if p.startswith(f"{tree.name}: ") and "runs/ejections.jsonl" in p
    ], out
    assert factory.read_train(root) is None or factory.read_train(root)["state"] == "stopped"


@needs_uv
def test_a_stop_before_any_change_moved_leaves_no_row(tmp_path, capsys) -> None:
    """Nit 2026-11-19-57, 180's edge case: a train stopped before it stacked anything moved no
    branch, so each change has no undo and no row to count."""
    root, trees = _three(tmp_path)
    _begin(root, capsys)
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped" and out["problems"] == [], out
    assert [p["undo"] for p in out["put_back"]] == [None, None, None], out
    for tree in trees:
        assert not (_folder(tree) / "runs" / "ejections.jsonl").exists(), tree.name


# ------------------------------------------------- acceptance checks as stacked (185 R1–R10)


READ_ONLY_PASSES = [
    "grep -q keep README.md",
    "test -f README.md && test ! -f gone.txt",
    "[ -f README.md ]",
    "cat README.md | wc -l",
    "head -n 2 README.md; tail -n 1 README.md",
    "true || false",
    "grep -rn 'a > b $x `y` (z)' src",
    "grep -rn -e keep src",
    'grep -c "keep" README.md',
    "git log --oneline -3",
    "git show HEAD:README.md",
    "git diff --stat HEAD~1 -- src",
    "git log --format=%H -1",
    "grep -r --directories=skip keep src",
    "grep -r --de keep src",
    "grep -r -d recurse keep src",
    "grep -r --directories=recurse keep src",
    "grep -r --no-dereference keep src",
    "grep --no-config -q keep README.md",
    "test -f README.md\ngrep -q one README.md",
    # 320: ugrep named as itself reads `-O` as its extension filter, not BSD's follow.
    "ugrep -r -O md keep src",
    "ugrep -rnOmd keep src",
    "ugrep -r --file-extension=md keep src",
    "ugrep -q keep README.md",
    # 562: a comment is read as the shell reads it, and a `#` inside a word or quotes is text.
    "grep -q keep README.md # the keep line",
    "true # first\ngrep -q keep README.md # second",
    "grep -q a#b README.md",
    "grep -q '# keep' README.md",
]

READ_ONLY_REFUSALS = [
    ("cat README.md > out.txt", ">"),
    ("grep x < README.md", "<"),
    ("cat `ls`", "`"),
    ("cat $HOME/x", "$"),
    ('grep "$(id)" README.md', "$"),
    ("cat README\\.md", "\\"),
    ("true & false", "&"),
    ("(cat README.md)", "("),
    ("{ cat README.md; }", "{"),
    ("cat *.md", "*"),
    ("cat README.m?", "?"),
    ("cat [R]EADME.md", "["),
    ("rm -rf x", "rm"),
    ("sed -n 1p README.md", "sed"),
    # 560 R9: `ls`, as `sed -n` above, is slot-free under `command-run` alone, never run here.
    ("ls src", "`ls`"),
    ("awk '{print}' README.md", "awk"),
    ("/bin/cat README.md", "/bin/cat"),
    ("FOO=1 cat README.md", "FOO=1"),
    ("git status", "git status"),
    ("git -C . log", "git -C"),
    ("git push", "git push"),
    ("git diff --output=x.txt", "--output"),
    ("git diff --ext-diff", "--ext-diff"),
    ("git log -p --textconv", "--textconv"),
    ("cat /etc/passwd", "/etc/passwd"),
    ("cat ~/.ssh/id_rsa", "~/.ssh/id_rsa"),
    ("cat src/../../x", ".."),
    ("grep --file=/etc/passwd x", "/etc/passwd"),
    ("grep -f/etc/passwd x", "/etc/passwd"),
    ("cat out-link/secret", "out-link/secret"),
    ("grep -R keep .", "-R"),
    ("grep -rnS keep .", "-rnS"),
    ("grep -O -r keep .", "-O"),
    ("grep --dereference-recursive keep .", "--dereference-recursive"),
    ("grep --der keep .", "--der"),
    ("grep -n --dereference keep .", "--dereference"),
    ("grep --dereference-recursive=x keep .", "--dereference-recursive=x"),
    # 212: ugrep's own ways to follow a link, and GNU's prefixes of them.
    ("grep -r --dereference-files keep .", "--dereference-files"),
    ("grep -r --dereference-fil keep .", "--dereference-fil"),
    ("grep -r --dereference-files=x keep .", "--dereference-files=x"),
    ("grep --directories=dereference-recurse keep .", "--directories=dereference-recurse"),
    ("grep -ddereference-recurse keep .", "-ddereference-recurse"),
    ("grep -d dereference-recurse keep .", "dereference-recurse"),
    ("grep -rd dereference-recurse keep .", "dereference-recurse"),
    # 235 R19: the word as grep's pattern, not `-d`'s value, is refused too: the trade-off D2
    # accepts, since telling the two apart means parsing grep's options.
    ("grep -n dereference-recurse README.md", "dereference-recurse"),
    # 212: ugrep's options that run a program, write a file or read options from one.
    ("grep --filter='txt:touch ran' -q keep README.md", "--filter"),
    ("grep --pager=less keep README.md", "--pager"),
    ("grep --view=vi keep README.md", "--view"),
    ("grep --save-config keep README.md", "--save-config"),
    ("grep --config keep README.md", "--config"),
    ("grep --config=.ugrep keep README.md", "--config=.ugrep"),
    ("grep ---my.cfg keep README.md", "---my.cfg"),
    # 320: `-O` stays refused for any grep not named as ugrep, one that looks like it included;
    # ugrep keeps every other refusal, and `ug`, which loads a `.ugrep` config, stays off the list.
    ("grep -r -O md keep src", "-O"),
    ("grep --no-config -rOmd keep src", "-rOmd"),
    ("grep -r --file-extension=md -O md keep src", "-O"),
    ("ugrep -R keep .", "-R"),
    ("ugrep -rS keep .", "-rS"),
    ("ugrep -rOmdS keep .", "-rOmdS"),
    ("ugrep -r --dereference-files keep .", "--dereference-files"),
    ("ugrep -d dereference-recurse keep .", "dereference-recurse"),
    ("ugrep --filter='txt:touch ran' -q keep README.md", "--filter"),
    ("ugrep ---my.cfg keep README.md", "---my.cfg"),
    ("ugrep -r -O md keep /etc", "/etc"),
    ("ug -r -O md keep src", "`ug`"),
    # 320 round 1: ugrep's `--from` reads the names of the files to search from a file or stdin.
    ("ugrep --from=names.txt keep", "--from=names.txt"),
    ("cat names.txt | ugrep --from=- keep", "--from=-"),
    ("ugrep --from names.txt keep", "--from"),
    ("/usr/local/bin/ugrep -r -O md keep src", "/usr/local/bin/ugrep"),
    ("cat 'unclosed", "quote"),
    ("cat README.md &&", "empty"),
    # 562: a quote inside a comment opens nothing, so the command on the next line is judged.
    ("true # it's\nrm -rf x\n# '", "`rm`"),
    ("true # it's\nrm -rf x # '", "`rm`"),
    ("true # it's\nrm -rf x\ntrue # '\n", "`rm`"),
    ('true # say "\nrm -rf x\n# "', "`rm`"),
    ("true\t#it's\nrm -rf x\n#'", "`rm`"),
    ("true;# it's\nrm -rf x\n# '", "empty"),
    ("true # it's\r\nrm -rf x\r\n# '", "`rm`"),
    ("true && # it's\nrm -rf x\n# '", "empty"),
    ("# it's\nrm -rf x\n# '", "empty"),
    # 562: what was refused for its comment's text before comments were read stays refused.
    ("true # it's", "quote"),
    ("cat README.md # see (this)", "("),
    ("cat README.md # one; two", "`two`"),
    ("cat README.md # not /etc/passwd", "/etc/passwd"),
    # 652 R7: a check naming `"$SDLC_BASE"` stays the person's to run.
    ('git diff --quiet "$SDLC_BASE" -- README.md', "$"),
    # 652 R10: the shapes builders wrote before the template prescribed on-list ones stay refused.
    ("tr -s '[:space:]' ' ' < README.md | grep -qF 'a b'", "<"),
    ("! grep -q x README.md", "`!`"),
    ('cat "$(git rev-parse --show-toplevel)/README.md"', "$"),
]


@pytest.mark.portable
@pytest.mark.parametrize("command", READ_ONLY_PASSES)
def test_read_only_command_passes(tmp_path, command) -> None:
    """185 R5: each command only reads inside the checkout, with the listed programs alone."""
    (tmp_path / "README.md").write_text("one\n", encoding="utf-8")
    (tmp_path / "src").mkdir()
    assert factory.landing.read_only_command(command, tmp_path) is None, command


@pytest.mark.portable
@pytest.mark.parametrize("command, named", READ_ONLY_REFUSALS)
def test_read_only_command(tmp_path, command, named) -> None:
    """185 R5: each rule refuses its case, saying why, the offending text named."""
    (tmp_path / "checkout").mkdir()
    checkout = tmp_path / "checkout"
    (checkout / "README.md").write_text("one\n", encoding="utf-8")
    (checkout / "src").mkdir()
    (tmp_path / "outside").mkdir()
    (tmp_path / "outside" / "secret").write_text("s\n", encoding="utf-8")
    if command.startswith("cat out-link"):
        if not hasattr(os, "symlink"):
            pytest.skip("no symlinks here")
        try:
            (checkout / "out-link").symlink_to(tmp_path / "outside", target_is_directory=True)
        except OSError:
            pytest.skip("this account can't make a symlink")
    why = factory.landing.read_only_command(command, checkout)
    assert why is not None and named in why, (command, why)
    if named == "--config":  # 298 R13 (2026-11-21-26): said of grep, as ugrep, never "makes ugrep"
        assert why == (
            "`--config` makes grep (ugrep) run a program, write a file, or read options or file "
            "names from one"
        ), why


@pytest.mark.portable
@pytest.mark.parametrize(
    "command, parts",
    [
        ("true # it's; rm\ncat x", ["true ", "cat x"]),
        ("true #", ["true "]),
        ("true|#a\ncat x", ["true", "", "cat x"]),
        ("grep a#b x; true", ["grep a#b x", " true"]),
        ("grep ''# x; true", ["grep ''# x", " true"]),
        ("grep ' # ' x; true", ["grep ' # ' x", " true"]),
        ('grep " # " x; true', ['grep " # " x', " true"]),
        # The shell's blanks are a space and a tab alone: after any other, `#` is in a word.
        ("grep \v# x; true", ["grep \v# x", " true"]),
    ],
)
def test_simple_commands_reads_a_comment_as_the_shell_does(command, parts) -> None:
    """562: an unquoted `#` that starts a word runs to the end of its line, which still splits;
    one inside a word or quotes is a character."""
    assert factory.landing._simple_commands(command) == (parts, None), command


CHECKS_HEAD = "# Checks\n\n> Acceptance checks.\n"


def _checks(tree: Path, *checks: tuple[str, str]) -> Path:
    """Write the change's `checks.md`, one `## ` check per (name, command)."""
    body = "".join(f"\n## {name}\n\n```sh\n{command}\n```\n" for name, command in checks)
    path = _folder(tree) / "checks.md"
    path.write_text(CHECKS_HEAD + body, encoding="utf-8", newline="\n")
    return path


def _sha(path: Path) -> str:
    import hashlib

    return hashlib.sha256(path.read_bytes()).hexdigest()


def _to_the_stack(root: Path, capsys, trees: list[Path], by: str = "person") -> None:
    """Begin a train over `trees` and drive it, in process, through each change's commit (its
    checks run first, as the land skill's Step 3 does): up to its first `stack`."""
    drive_train(factory, root, capsys, trees, by, until=lambda o: o.get("next") == "stack")


@needs_uv
def test_begin_records_each_changes_approved_checks(tmp_path, capsys) -> None:
    """185 R1: `--begin` records each change's `checks_sha` (its `checks.md`'s sha256, or null
    with none) and its `checks`, each name and command as `sdlc.py preflight` gives them."""
    root = _repo(tmp_path, check="true")
    checked = _ready(root, "checked", {"checked.txt": "checked\n"})
    plain = _ready(root, "plain", {"plain.txt": "plain\n"})
    path = _checks(
        checked, ("Its file", "test -f checked.txt"), ("Says it", "grep -q c checked.txt")
    )
    _begin(root, capsys, "person")
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    mine, other = state["changes"][checked.name], state["changes"][plain.name]
    assert mine["checks_sha"] == _sha(path), mine
    assert mine["checks"] == [
        {"name": "Its file", "command": "test -f checked.txt"},
        {"name": "Says it", "command": "grep -q c checked.txt"},
    ]
    assert other["checks_sha"] is None and other["checks"] == [], other


@needs_uv
def test_train_begin_records_the_findings_its_yes_saw(tmp_path, capsys) -> None:
    """479 R7: `--begin` records on each change's entry `findings`, the ids of the finding lines
    open in its `decisions.md` as it begins, never a ticked one nor any other kind; `[]` with
    none."""
    root = _repo(tmp_path, check="true")
    found = _ready(root, "found", {"found.txt": "found\n"})
    plain = _ready(root, "plain", {"plain.txt": "plain\n"})
    (found / ".sdlc" / "work" / found.name / "decisions.md").write_text(
        "# Decisions\n\n"
        "- [ ] D1 (builder round 1, finding): half the Approach needed no code\n"
        "- [x] D2 (code round 1, finding): R4 names no table → decided: seen\n"
        "- [x] D3 (code round 1, blocking): keep drafts? → decided: 30 days\n"
        "- [ ] D4 (security round 2, finding): the token reaches the log\n",
        encoding="utf-8",
    )
    _begin(root, capsys, "person")
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    assert state["changes"][found.name]["findings"] == ["D1", "D4"], state["changes"]
    assert state["changes"][plain.name]["findings"] == [], state["changes"]


@needs_uv
def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:
    """185 R2: a change with checks, stacked over a base that moved: each reading names `accept`
    cleared `as approved`, and the loop runs it itself, to `done`; each landed commit's
    `build/land-accept.md` holds a second attempt, on its stacked commit. One change is stacked,
    and so accepted again, as each of a batch is (339)."""
    root = _repo(tmp_path, check="true")
    trees = [_ready(root, "aa", {"aa.txt": "aa\n"})]
    for tree in trees:
        _checks(tree, ("Its file", f"test -f {tree.name.split('-', 1)[1]}.txt"))
    _move(root, 1)
    fake_claude(tmp_path, monkeypatch)
    _to_the_stack(root, capsys, trees)
    readings: list[dict] = []
    real = factory.train._run_plan

    def plan(main: Path, reading: dict):
        readings.append(reading)
        return real(main, reading)

    monkeypatch.setattr(factory.train, "_run_plan", plan)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [t.name for t in trees], out
    accepts = [r for r in readings if r["next"] == "accept"]
    assert [r["change"] for r in accepts] == [t.name for t in trees], readings
    assert all(r["checks"] == {"clear": True, "why": "as approved"} for r in accepts), accepts
    for tree in trees:
        own = _closes(root)[tree.name]
        record = _git(root, "show", f"{own}:.sdlc/work/{tree.name}/build/land-accept.md")
        builds = re.findall(r"^Build: (\w+)$", record, re.M)
        assert record.startswith("ACCEPT: PASS") and len(builds) == 2, record
        assert builds[0] != builds[1], "run again on the stacked commit"


@needs_uv
def test_checks_failing_as_stacked_pause_as_a_review_ejection(tmp_path, capsys, monkeypatch):
    """185 R3: a check that passes alone and fails once stacked: the loop runs it, reads the train
    again, and stops at the reading's ejection with cause `review`, which pauses; never a failed
    command's stop, and the loop ejects nothing itself."""
    root, trees = _three(tmp_path, check="true")
    _checks(trees[1], ("No aa.txt", "test ! -f aa.txt"))
    fake_claude(tmp_path, monkeypatch)
    _to_the_stack(root, capsys, trees)
    code, out, _ = _loop(root, capsys)
    assert code == 1, out
    stopped = out["stopped"]
    assert (stopped["next"], stopped["change"], stopped["cause"]) == (
        "eject",
        trees[1].name,
        "review",
    ), stopped
    assert "acceptance checks failed" in stopped["reason"], stopped
    assert not stopped["way_on"].startswith("fix what it says"), stopped
    assert out["ejected"] == [] and out["undos"] == [], "the loop ejected nothing"
    record = (_folder(trees[1]) / "build" / "land-accept.md").read_text(encoding="utf-8")
    assert record.startswith("ACCEPT: FAIL") and record.count("## Attempt") == 2, record


@needs_uv
def test_a_changed_check_off_the_list_stops_before_the_approver(tmp_path, capsys, monkeypatch):
    """185 R4: a check edited after the yes to run what the read-only list refuses stops the loop
    at `accept`, saying `checks.md` changed and naming the command and why; no approver runs,
    and no check runs."""
    root = _repo(tmp_path, check="true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    _checks(trees[1], ("Its file", "test -f bb.txt"))
    calls = fake_claude(tmp_path, monkeypatch)
    _to_the_stack(root, capsys, trees)
    _checks(trees[1], ("Its file", "test -f bb.txt"), ("Tidy", "rm -f bb.txt"))
    code, out, _ = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "accept", out
    reason = out["stopped"]["reason"]
    assert "checks.md changed since the yes" in reason and "rm -f bb.txt" in reason, reason
    assert "`rm` isn't a read-only program" in reason, reason
    assert "approver" not in {c["agent"] for c in calls()}, calls()
    record = (_folder(trees[1]) / "build" / "land-accept.md").read_text(encoding="utf-8")
    assert record.count("## Attempt") == 1, "only the run before the commit"


APPROVED = [{"name": "Its file", "command": "test -f bb.txt"}]


def _judging(tmp_path: Path, monkeypatch, current: list[dict]) -> tuple[Path, Path, dict]:
    """A change in a landing round whose `checks.md` changed since the yes to hold `current`,
    which `sdlc.py preflight` is stood in for to give; its train entry approved `APPROVED`."""
    tree = tmp_path / "002-bb"
    folder = tree / ".sdlc" / "work" / "002-bb"
    (folder / "reviews" / "land-1").mkdir(parents=True)
    (tree / "bb.txt").write_text("bb\n", encoding="utf-8", newline="\n")
    _checks(tree, *((c["name"], c["command"]) for c in current))
    monkeypatch.setattr(
        factory.landing, "_preflight", lambda folder, tree: ({"checks": {"checks": current}}, "")
    )
    return tree, folder, {"checks_sha": "0" * 64, "checks": APPROVED}


def _judged(folder: Path, reply: str, sha: str | None = None) -> None:
    sha = sha or factory.landing.checks_sha(folder)
    path = factory.land_checks_path(folder, 1)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"Judged: {sha[:16]}\n\n{reply}", encoding="utf-8", newline="\n")


@pytest.mark.portable
@pytest.mark.parametrize(
    "reply, clear, step, said",
    [
        ("CHECKS: HARMLESS\n\nIt only greps.\n", True, "accept", "judged harmless"),
        ("CHECKS: ESCALATE\n\nIt reads .env, a secret.\n", False, "accept", "reads .env"),
        ("It looks fine to me.\n", False, "accept", "holds no CHECKS: HARMLESS"),
        ("CHECKS: HARMLESS\nCHECKS: ESCALATE\n", False, "accept", "holds no CHECKS: HARMLESS"),
        ("Hm.\nCHECKS: HARMLESS\nCHECKS: ESCALATE\n", False, "accept", "holds no CHECKS"),
        (None, False, "checks", "the approver judges what changed"),
        ("stale", False, "checks", "the approver judges what changed"),
    ],
    ids=["harmless", "escalate", "unreadable", "disagreeing", "preamble", "missing", "stale"],
)
def test_the_approvers_answer_decides_a_changed_check(
    tmp_path, monkeypatch, reply, clear, step, said
) -> None:
    """185 R6, R7: a changed check the read-only list passes goes to the approver (`checks`)
    while no record judges the file as it stands, missing or stale; a current record clears it
    only when it opens `CHECKS: HARMLESS` with no `CHECKS:` line that disagrees; anything else
    stops at `accept`, saying why."""
    current = [*APPROVED, {"name": "Says it", "command": "grep -q bb bb.txt"}]
    tree, folder, mine = _judging(tmp_path, monkeypatch, current)
    if reply == "stale":
        _judged(folder, "CHECKS: HARMLESS\n", sha="f" * 64)
    elif reply is not None:
        _judged(folder, reply)
    found = factory.landing.checks_clearance(tree, folder, mine)
    assert (found["clear"], found["step"]) == (clear, step), found
    assert said in found["why"] and "checks.md changed since the yes" in found["why"], found
    assert found["changed"] == [current[1]] and found["off_list"] == [], found


@pytest.mark.portable
@pytest.mark.parametrize(
    ("before", "after", "told"),
    [
        (None, 600, 'Its file: "test -f bb.txt" (limit 600s)'),
        (600, 900, 'Its file: "test -f bb.txt" (limit 900s)'),
        (600, None, 'Its file: "test -f bb.txt"'),
        (None, None, None),
        (600, 600, None),
    ],
    ids=["added", "changed", "removed", "never-had-one", "kept"],
)
def test_a_changed_limit_is_a_changed_check(tmp_path, monkeypatch, before, after, told) -> None:
    """529 R15: a check whose own `Timeout:` line was added, changed or removed since the yes is
    an edited check: the approver judges it, told the limit, before it runs unattended. An entry
    from before 529 holds no limits, and reads as a check that set none; a check whose limit is
    the repo's is never edited by the repo's moving."""
    own = {} if after is None else {"timeout": after}
    current = [{**APPROVED[0], "timeout": 1200, "timeout_set": False, **own}]
    if own:
        current[0]["timeout_set"] = True
    other = {"name": "Says it", "command": "grep -q bb bb.txt", "timeout": 1200,
             "timeout_set": False}  # fmt: skip
    tree, folder, mine = _judging(tmp_path, monkeypatch, [*current, other])
    kept = {"name": other["name"], "command": other["command"]}
    mine["checks"] = [{**APPROVED[0], **({} if before is None else {"timeout": before})}, kept]
    found = factory.landing.checks_clearance(tree, folder, mine)
    assert found["changed"] == ([{**APPROVED[0], **own}] if told else []), found
    assert (found["clear"], found["step"]) == (False, "checks"), found
    if told is None:
        return
    monkeypatch.setattr(factory.train, "train_names", lambda root, folder: ({}, mine))
    prompt = factory._land_task(tree, folder, "land-checks", "approver")[0]
    assert f"Added or edited: {told}. Removed" in prompt, prompt
    assert prompt.count(f"(limit {before}s)") == (0 if before is None else 2), prompt
    _judged(folder, "CHECKS: HARMLESS\n\nIt only reads.\n")
    assert factory.landing.checks_clearance(tree, folder, mine)["clear"], "read-only, and judged"


@pytest.mark.portable
def test_harmless_never_clears_a_command_off_the_list(tmp_path, monkeypatch) -> None:
    """185 R8: a current `CHECKS: HARMLESS` record, written by hand, for a file holding a command
    the read-only list refuses: not clear, named, and the loop plans no `accept` for it."""
    current = [*APPROVED, {"name": "Tidy", "command": "rm -rf x"}]
    tree, folder, mine = _judging(tmp_path, monkeypatch, current)
    _judged(folder, "CHECKS: HARMLESS\n\nFine.\n")
    found = factory.landing.checks_clearance(tree, folder, mine)
    assert (found["clear"], found["step"]) == (False, "accept"), found
    assert "rm -rf x" in found["why"] and "isn't read-only" in found["why"], found
    state = {"order": ["002-bb"], "changes": {"002-bb": mine}}
    monkeypatch.setattr(factory, "read_train", lambda root: state)
    reading = _step("accept", worktree=str(tree), checks={"clear": True, "why": "as approved"})
    groups, stopped = factory.train._run_plan(tmp_path, reading)
    assert groups is None and "rm -rf x" in stopped["reason"], stopped


@needs_uv
def test_the_loop_rechecks_before_it_runs_accept(tmp_path, capsys) -> None:
    """185 R9: a reading names `accept` cleared as approved; `checks.md` is edited before the loop
    plans the step: `_run_plan()` reads it again and stops, planning no `accept`. Unedited, it
    plans `accept`."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(tree, ("Its file", "test -f bb.txt"))
    _move(root, 1)
    readings = drive_train(
        factory, root, capsys, [tree], "person", until=lambda o: o.get("next") == "accept"
    )
    reading = readings[-1]
    assert reading["checks"] == {"clear": True, "why": "as approved"}, reading
    groups, stopped = factory.train._run_plan(root, reading)
    assert stopped is None and groups == [[(["accept", tree.name], tree)]], groups
    _checks(tree, ("Its file", "test -f bb.txt"), ("Tidy", "rm -f bb.txt"))
    groups, stopped = factory.train._run_plan(root, reading)
    assert groups is None and stopped["next"] == "accept", stopped
    assert "checks.md changed since the yes" in stopped["reason"], stopped
    assert "rm -f bb.txt" in stopped["reason"], stopped
    # Nit 2026-11-19-73: an edit the read-only list passes still loses the yes's clearance, and
    # with no approver's judgement of the file as it stands the loop plans no `accept` either.
    _checks(tree, ("Its file", "test -f bb.txt"), ("Says it", "grep -q bb bb.txt"))
    groups, stopped = factory.train._run_plan(root, reading)
    assert groups is None and stopped["next"] == "accept", stopped
    assert "checks.md changed since the yes" in stopped["reason"], stopped
    assert "the approver judges what changed" in stopped["reason"], stopped


@needs_uv
def test_changed_read_only_checks_go_to_the_approver(tmp_path, capsys, monkeypatch) -> None:
    """185 R6: a check added after the yes that the read-only list passes: the loop runs the
    approver (`agent --task land-checks`), told the approved, current and changed checks; its
    reply is filed in `build/land-1.checks.md` under `Judged: <sha16>`; HARMLESS, the loop runs
    the checks itself and lands it."""
    root = _repo(tmp_path, check="true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    _checks(trees[1], ("Its file", "test -f bb.txt"))
    calls = fake_claude(
        tmp_path,
        monkeypatch,
        {
            "approver": {"reply": "CHECKS: HARMLESS\n\nThe new check only greps bb.txt.\n"},
        },
    )
    _to_the_stack(root, capsys, trees)
    path = _checks(trees[1], ("Its file", "test -f bb.txt"), ("Says it", "grep -q bb bb.txt"))
    judged = _sha(path)[:16]
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    [asked_] = [c for c in calls() if c["agent"] == "approver"]
    assert asked_["change"] == trees[1].name, asked_
    assert 'Says it: "grep -q bb bb.txt"' in asked_["prompt"], asked_["prompt"]
    assert 'Its file: "test -f bb.txt"' in asked_["prompt"], asked_["prompt"]
    own = _closes(root)[trees[1].name]
    rel = f".sdlc/work/{trees[1].name}/build"
    record = _git(root, "show", f"{own}:{rel}/land-1.checks.md")
    assert record.startswith(f"Judged: {judged}\n\nCHECKS: HARMLESS"), record
    accept = _git(root, "show", f"{own}:{rel}/land-accept.md")
    assert accept.startswith("ACCEPT: PASS") and accept.count("## Attempt") == 2, accept
    assert "Says it: exit 0, passed" in accept, accept


@needs_uv
def test_land_checks_refuses_outside_a_changed_train_change(tmp_path, capsys, monkeypatch):
    """185 R6: `agent --task land-checks` refuses a change no live train names, and one whose
    `checks.md` still hashes to what the yes covered; no session starts."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(tree, ("Its file", "test -f bb.txt"))
    calls = fake_claude(tmp_path, monkeypatch)
    (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
    assert code == 1 and "no train under way names" in out["refusals"][0], out
    (_folder(tree) / "reviews" / "land-1").rmdir()
    _move(root, 1)
    drive_train(factory, root, capsys, [tree], "person", until=lambda o: o.get("next") == "accept")
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
    assert code == 1 and "as approved" in out["refusals"][0], out
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", "code", None)
    assert code == 1 and "runs the approver" in out["refusals"][0], out
    (_folder(tree) / "checks.md").unlink()  # removed after the yes: nothing left to judge
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
    assert code == 1 and "checks.md is gone" in out["refusals"][0], out
    assert calls() == [], "no session started"
    assert not factory.land_checks_path(_folder(tree), 1).exists()


# ------------------------------------------------------------- commands.build (185 R10–R16)


def _build_repo(
    tmp_path: Path,
    build: str | None = "true",
    when: str | None = None,
    sensitive: list[str] | None = None,
    check: str = "true",
) -> Path:
    """A scratch host whose base branch names `check`, and `build` and `build_when` when given,
    and `[review] sensitive` when given."""
    root = _repo(tmp_path, check=check)
    lines = [f"[commands]\ncheck = {json.dumps(check)}\n"]
    if build is not None:
        lines.append(f"build = {json.dumps(build)}\n")
    if when is not None:
        lines.append(f"build_when = {json.dumps(when)}\n")
    if sensitive is not None:
        lines.append(f"\n[review]\nsensitive = {json.dumps(sensitive)}\n")
    # A `sensitive` list given is the base's own `[review]` table, in the listing's place.
    (root / ".sdlc" / "config.toml").write_text(
        _config("".join(lines), light=sensitive is None), encoding="utf-8"
    )
    _git(root, "commit", "-q", "--allow-empty", "-am", "the base's commands")
    return root


@needs_uv
def test_gate_build_runs_the_bases_build_and_records_it(tmp_path, capsys) -> None:
    """185 R11: `gate --land --build` runs the base branch's `[commands] build`, never the
    checkout's, in a gate slot, and adds the attempt to `build/land-<n>.build.md`, first line
    `BUILD: <verdict>`, in the gate file's shape."""
    root = _build_repo(tmp_path, build="echo base-built")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    config = tree / ".sdlc" / "config.toml"
    config.write_text(
        config.read_text(encoding="utf-8").replace("echo base-built", "touch checkout-ran"),
        encoding="utf-8",
    )
    (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True, build=True)
    assert (code, out["verdict"]) == (0, "PASS"), out
    assert out["to"] == f".sdlc/work/{tree.name}/build/land-1.build.md", out
    assert not (tree / "checkout-ran").exists(), "the checkout's build never runs"
    path = factory.land_build_path(_folder(tree), 1)
    text = path.read_text(encoding="utf-8")
    assert text.startswith("BUILD: PASS\n") and "Command: echo base-built" in text, text
    assert "base-built" in text.split("output:", 1)[1], text
    record = factory.read_gate_file(path)
    assert [a["verdict"] for a in record["attempts"]] == ["PASS"], record
    assert not factory.land_gate_path(_folder(tree), 1).exists(), "the gate's record is its own"


@needs_uv
def test_gate_build_records_its_own_landing_step(tmp_path, capsys) -> None:
    """470: `gate --land --build` records the landing step `build`, with its own `SINCE:`, and
    the gate before it leaves its own `gate` row in `runs/land-times.jsonl`; the plain gate still
    records `gate`."""
    root = _build_repo(tmp_path, build="true")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    folder = _folder(tree)
    (folder / "reviews" / "land-1").mkdir(parents=True)
    assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0
    assert _waits(tree)[0] == "gate"
    step = folder / factory.run_records.LAND_STEP
    old = re.sub(r"(?m)^SINCE: .*$", "SINCE: 2000-01-01T00:00:00Z", step.read_text("utf-8"))
    step.write_text(old, encoding="utf-8", newline="\n")
    assert _run(capsys, factory.cmd_gate, tree, "001", True, build=True)[0] == 0
    rec = factory.run_records.read_land_step(step.read_text(encoding="utf-8"))
    assert rec["step"] == "build" and rec["since"] != "2000-01-01T00:00:00Z", rec
    times = factory.run_records.read_land_times(
        (folder / factory.run_records.LAND_TIMES).read_text(encoding="utf-8")
    )
    assert [r["step"] for r in times] == ["gate"], times


@needs_uv
def test_a_trains_lower_changes_show_its_gate_and_build(tmp_path, capsys) -> None:
    """470: while a train of three gates, then builds, at its tip, each live stacked change below
    the tip records the same step with its own place, `TRAIN: k of n`."""
    root = _build_repo(tmp_path, build="true", when=".")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb", "cc")]
    names = [t.name for t in trees]
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "gate")
    assert readings[-1]["change"] == names[2], readings[-1]
    assert _run(capsys, factory.cmd_gate, trees[2], names[2].split("-")[0], True)[0] == 0
    for k, tree in enumerate(trees, 1):
        rec = factory.run_records.read_land_step(
            (_folder(tree) / factory.run_records.LAND_STEP).read_text("utf-8")
        )
        assert (rec["step"], rec["train"]) == ("gate", {"k": k, "n": 3}), (k, rec)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "build")
    assert readings[-1]["change"] == names[2], readings[-1]
    code, out = _run(capsys, factory.cmd_gate, trees[2], names[2].split("-")[0], True, build=True)
    assert code == 0, out
    for k, tree in enumerate(trees, 1):
        rec = factory.run_records.read_land_step(
            (_folder(tree) / factory.run_records.LAND_STEP).read_text("utf-8")
        )
        assert (rec["step"], rec["train"]) == ("build", {"k": k, "n": 3}), (k, rec)


@needs_uv
def test_a_bisected_gate_marks_only_its_prefix(tmp_path, capsys) -> None:
    """470: a red tip gated again by prefix records `gate` only on the changes in the prefix it
    gates: at prefix 2 of 3, change 1 reads `gate` and change 3 does not."""
    root, trees = _three(tmp_path, check="test ! -f cc.txt")
    names = [t.name for t in trees]
    _begin(root, capsys)
    readings = drive_train(
        factory, root, capsys, until=lambda o: o.get("next") == "gate" and o.get("prefix") == 2
    )
    assert readings[-1]["change"] == names[1], readings[-1]
    # Change 1 was gated alone as prefix 1: set aside, so only prefix 2's gate can mark it.
    factory._record_land(trees[0], _folder(trees[0]), "wait", waits="nothing")
    assert _waits(trees[2])[0] == "wait", "the tip waits while the prefix is gated"
    assert _run(capsys, factory.cmd_gate, trees[1], names[1].split("-")[0], True)[0] == 0
    first = factory.run_records.read_land_step(
        (_folder(trees[0]) / factory.run_records.LAND_STEP).read_text("utf-8")
    )
    assert (first["step"], first["train"]) == ("gate", {"k": 1, "n": 3}), first
    assert _waits(trees[2])[0] == "wait", "outside the prefix: left as it is"


@needs_uv
def test_gate_build_refuses_without_a_build(tmp_path, capsys) -> None:
    """185 R11: with no `[commands] build` on the base branch, `gate --land --build` refuses and
    writes no record; `--build` without `--land` refuses too."""
    root = _build_repo(tmp_path, build=None)
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True, build=True)
    assert code == 1 and "[commands] build" in out["refusals"][0], out
    code, out = _run(capsys, factory.cmd_gate, tree, "001", False, build=True)
    assert code == 1 and "--land" in out["refusals"][0], out
    assert not list((_folder(tree) / "build").glob("land-*")), "no record on a refusal"


@needs_uv
@pytest.mark.parametrize(
    "build, when, sensitive, edited, due",
    [
        (None, None, None, "src/a.py", False),
        ("true", None, None, "docs/a.md", True),
        ("true", "^src/", None, "src/a.py", True),
        ("true", "^src/", None, "docs/a.md", False),
        ("true", "^src/", ["docs/"], "docs/a.md", True),
        ("true", "([", None, "docs/a.md", True),
    ],
    ids=["no-build", "when-unset", "when-matches", "when-misses", "sensitive", "bad-regex"],
)
def test_which_changes_call_for_the_build(tmp_path, build, when, sensitive, edited, due) -> None:
    """185 R12: a change calls for the build when the base branch sets it and `build_when` is
    unset, matches a path in its diff, or isn't a valid regex, or a path in its diff is on the
    base branch's `[review] sensitive`; never when the base sets no build."""
    root = _build_repo(tmp_path, build=build, when=when, sensitive=sensitive)
    tree = _ready(root, "bb", {edited: "bb\n"})
    assert factory.train.build_due(tree, "main") is due


@needs_uv
def test_a_train_of_one_runs_the_build_before_it_lands(tmp_path, capsys, monkeypatch) -> None:
    """185 R13: a train of one that never moved, whose change calls for the build: the train
    names `build` at its tip, the loop runs it, and its commit holds `build/land-1.build.md`."""
    root = _build_repo(tmp_path, build="true", when=".")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert f"train: build {tree.name}" in err, err
    own = _closes(root)[tree.name]
    record = _git(root, "show", f"{own}:.sdlc/work/{tree.name}/build/land-1.build.md")
    assert record.startswith("BUILD: PASS"), record


@needs_uv
def test_a_red_build_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    """185 R14: a red build at the tip stops the train, naming the exit and the record's file;
    never bisected, and the loop ejects nothing."""
    root = _build_repo(tmp_path, build="false", when=".")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "stop", out
    reason = out["stopped"]["reason"]
    assert "exit 1" in reason and f"{trees[1].name}/build/land-1.build.md" in reason, reason
    assert out["ejected"] == [] and out["undos"] == [] and "eject" not in err, out
    assert err.count("train: build") == 1, "run once, at the tip, never bisected"
    assert not (_folder(trees[0]) / "build" / "land-1.build.md").exists()


@needs_uv
@pytest.mark.parametrize(
    "build, when", [(None, None), ("true", "^nothing/")], ids=["no-build", "none-calls"]
)
def test_no_build_runs_unless_a_change_calls_for_it(tmp_path, capsys, monkeypatch, build, when):
    """185 R15: with no `commands.build`, or none of the train's changes calling for it, no build
    is planned and no `.build.md` is written. One change a case is enough (416)."""
    root = _build_repo(tmp_path, build=build, when=when)
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert "train: build" not in err, err
    listed = _git(root, "ls-tree", "-r", "--name-only", _closes(root)[tree.name])
    assert ".build.md" not in listed, listed


@needs_uv
def test_a_build_rounds_gate_never_runs_the_build(tmp_path, capsys) -> None:
    """185 R16: a build round's gate runs `[commands] check` alone; a red build changes nothing."""
    root = _build_repo(tmp_path, build="false", when=".")
    tree = _ready(root, "bb", {"bb.txt": "bb\n"})
    code, out = _run(capsys, factory.cmd_gate, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS"), out
    assert out["to"].endswith("build/round-1.gate.md"), out


# ------------------------------------------------- a green build reused past a patch round (427)


@contextlib.contextmanager
def _as_person():
    """The person's own commands, `patch` among them, refused inside an agent's session (456 R10):
    this suite may run in a builder's, so the marker is taken out for the block."""
    said = os.environ.pop(factory.AGENT_SESSION_ENV, None)
    try:
        yield
    finally:
        if said is not None:
            os.environ[factory.AGENT_SESSION_ENV] = said


def _patched(tree: Path, capsys, fixed: str, text: str = "said more\n") -> None:
    """The person's patch round on change `tree`, put back by a train, through `done`: `start`
    offers its kept landing line, `patch` opens it, the builder's edit writes `text` to `fixed`
    and its report, the patch gate passes, each reviewer passes when a review is due, and
    `patch-verdicts --record` ends it. The evidence
    judge, which reads a session's own stream, is stood in for."""
    num = tree.name.split("-")[0]
    real = factory.evidence.evidence_problems
    factory.evidence.evidence_problems = lambda *a, **k: []
    try:
        with _as_person():
            code, out = _run(capsys, factory.cmd_start, tree, num, "build")
            assert code == 0 and out["patch"]["kept"], out
            assert _run(capsys, factory.patch_round.cmd_patch, tree, num, None)[0] == 0
        (tree / fixed).parent.mkdir(parents=True, exist_ok=True)
        (tree / fixed).write_text(text, encoding="utf-8", newline="\n")
        report = factory.patch_path(_folder(tree), 1, "report")
        report.write_text("Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_gate, tree, num, False, False, True)
        assert code == 0, out
        code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
        if out["next"] == "review":  # due on a sensitive path: every reviewer passes
            # Each reply as `agent` writes it, for the build it read (733).
            folder = _folder(tree)
            read = factory.patch_round.review_build(tree, folder)
            where = factory.patch_path(folder, 1, "reviews")
            where.mkdir(parents=True, exist_ok=True)
            for role in out["missing"]:
                (where / f"{role}.md").write_text(verdict(factory, role), encoding="utf-8")
                reply = where / f"{role}.md"
                assert factory.patch_round.record_review_build(tree, folder, reply, read) is None
            code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
        assert out["next"] == "done" and out["recorded"], out
    finally:
        factory.evidence.evidence_problems = real


def _kept_then_fixed(
    tmp_path: Path,
    capsys,
    fixed: str,
    sensitive: list[str] | None = None,
    how: str = "same",
    when: str | None = "^src/",
    before=None,
) -> tuple[Path, list[dict]]:
    """Change bb (002), editing `src/`, which `build_when` (`^src/` unless given) calls the build
    for, lands alone on a base that moved, so its landing round is reviewed: the build passes at
    the tip, the review keeps a change and the train puts it back. The person's patch round builds
    the kept line by editing `fixed` (456). `how`: `same` reruns bb alone on the same base,
    `moved` after the base moves, `batch` with aa (001) stacked under it. `before(tree)` runs on
    bb's worktree before the rerun begins. Returns bb's worktree and the second train's
    readings."""
    root = _build_repo(
        tmp_path, build="true", when=when, sensitive=[*(sensitive or []), LIGHT_PATH]
    )
    aa = _ready(root, "aa", {"aa.txt": "aa\n"})
    bb = _ready(root, "bb", {"src/bb.py": "bb = 1\n"})
    _move(root, 1)
    _begin(root, capsys, "auto", "2")
    review, arbitrate = _keeping(bb.name)
    first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
    assert ("build", bb.name) in [(r["next"], r.get("change")) for r in first], "built once"
    assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
    _patched(bb, capsys, fixed)
    if how == "moved":
        _move(root, 2)
    if before is not None:
        before(bb)
    names = ["1", "2"] if how == "batch" else ["2"]
    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by="person")
    assert code == 0 and out["order"][-1] == bb.name, out
    del aa
    return bb, drive_train(factory, root, capsys)


@needs_uv
def test_a_put_back_change_takes_its_patch_into_its_landing_commit(
    tmp_path, capsys, monkeypatch
) -> None:
    """456 R18: a change a train put back keeps its landing commit; the person's done patch round
    on it is amended into that commit when the next train names `commit` for it, before it sets
    `pre`: its paths, and a `Patched (patch-1): …` paragraph just before the trailers, once. An
    untracked path the ask record listed as there before the round is refused, named, until it is
    gone; `build/patch-1.amended`, vouched, keeps a rerun from amending twice; and it lands."""
    root = _build_repo(tmp_path, build=None, sensitive=[LIGHT_PATH])
    bb = _ready(root, "bb", {"bb.txt": "bb\n"})
    folder = _folder(bb)
    _move(root, 1)
    # Autopilot's train ejects on kept lines; a person's or an auto one patches in place (581 R2).
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    _begin(root, capsys, "autopilot")
    review, arbitrate = _keeping(bb.name)
    first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
    assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
    monkeypatch.undo()
    (bb / "stray.txt").write_text("there before\n", encoding="utf-8")
    _patched(bb, capsys, "bb.txt")
    _begin(root, capsys, "person", "001")
    reading = _run(capsys, factory.train.cmd_train, root)[1]
    assert (reading["next"], reading["change"]) == ("commit", bb.name), reading
    assert reading["changes"][bb.name]["pre"] is None, "named before pre is set"

    code, out = _run(capsys, factory.landing.cmd_land, bb, "001", "person")
    assert code == 1 and "stray.txt" in out["refusals"][0], out
    (bb / "stray.txt").unlink()
    # Every path the landing stages is a literal pathspec, never a glob git expands.
    added, real = [], factory._git

    def spy(where, *args):
        if "add" in args[:2]:
            added.append(args)
        return real(where, *args)

    monkeypatch.setattr(factory, "_git", spy)
    code, out = _run(capsys, factory.landing.cmd_land, bb, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert added and all(a[:2] == ("--literal-pathspecs", "add") for a in added), added
    monkeypatch.setattr(factory, "_git", real)
    body = _git(bb, "log", "-1", "--format=%B")
    paragraphs = body.split("\n\n")
    line = "Patched (patch-1): land-1: behaviour: bb.txt:1: say more"
    assert paragraphs[-2] == line and paragraphs[-1].startswith("Sdlc-"), paragraphs
    assert _git(bb, "show", "HEAD:bb.txt") == "said more"
    amended = factory.patch_path(folder, 1, "amended")
    assert amended.read_text(encoding="utf-8") == "bb.txt\n"
    assert factory.vouched(bb, folder, amended)
    head = _git(bb, "rev-parse", "HEAD")
    assert _run(capsys, factory.landing.cmd_land, bb, "001", "person")[0] == 0
    assert _git(bb, "rev-parse", "HEAD") == head and body.count("Patched (patch-1)") == 1
    assert _git(bb, "status", "--porcelain") == ""

    last = drive_train(factory, root, capsys)[-1]
    assert last["next"] == "done" and last["landed"] == [bb.name], last
    assert _git(root, "show", "main:bb.txt") == "said more"


@needs_uv
def test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping(
    tmp_path, capsys, monkeypatch
) -> None:
    """480 R3: change bb (002), at `stage: test` with a patch round that ended `done` before any
    landing commit, is landed by one `train --run` that ends `done`: its one `land` takes the round
    in, so the next reading sets its `pre` and stacks it on aa past the base's move, never naming
    `commit` for it twice in a row; the round's edit reaches the base branch."""
    root = _repo(tmp_path, check="true")
    _ready(root, "aa", {"aa.txt": "aa\n"})
    bb = _ready(root, "bb", {"bb.txt": "bb\n"})
    folder, num = _folder(bb), bb.name.split("-")[0]
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] R1 (person, patch): say more\n", encoding="utf-8"
    )
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
    with _as_person():
        code, out = _run(capsys, factory.patch_round.cmd_patch, bb, num, "R1")
        assert code == 0, out
    (bb / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    report = factory.patch_path(folder, 1, "report")
    report.write_text("Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8")
    assert _run(capsys, factory.cmd_gate, bb, num, False, False, True)[0] == 0
    code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, bb, num, True)
    assert out["next"] == "done" and out["recorded"], out
    _move(root, 1)
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys, "person")
    code, out, said = _loop(root, capsys)
    assert "twice in a row" not in json.dumps(out), out
    assert (code, out.get("done")) == (0, True), out
    assert bb.name in out["landed"], out
    steps = re.findall(r"^train: (\w+) (\S+)$", said, re.M)
    assert steps.count(("commit", bb.name)) == 1, steps
    assert ("stack", bb.name) in steps, steps
    assert _git(root, "show", "main:patched.txt") == "said more"
    message = _git(root, "log", "-1", "--format=%B", _closes(root)[bb.name])
    assert "\n\nPatched (patch-1): R1: say more\n\nSdlc-Landed: by=person" in message, message


def _newest_build_record(tree: Path) -> tuple[str, str]:
    """The newest `build/land-<n>.build.md` in change `tree`'s landed commit: its path from the
    change's folder, and its text."""
    root = tree.parents[2]
    own, rel = _closes(root)[tree.name], f".sdlc/work/{tree.name}"
    listed = _git(root, "ls-tree", "--name-only", f"{own}:{rel}/build").splitlines()
    newest = max((n for n in listed if re.fullmatch(r"land-\d+\.build\.md", n)),
                 key=lambda n: int(n[5:].split(".")[0]))  # fmt: skip
    return f"build/{newest}", _git(root, "show", f"{own}:{rel}/build/{newest}")


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_docs_only_fix_reuses_the_green_build(tmp_path, capsys) -> None:
    """427: a landing fix touching no `build_when` or sensitive path, on the same base, the same
    changes in the same order: the train names no `build`, appends a reused PASS to the tip's
    build record naming the attempt it came from, vouched, and its reading says so."""
    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md")
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [bb.name], last
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("build", bb.name) not in steps, steps
    [said] = [r["reused"] for r in readings if r.get("reused")][:1]
    assert said["change"] == bb.name and said["from"] == "land-1", said
    record, text = _newest_build_record(bb)
    assert record != "build/land-1.build.md", "the fix's round has a record of its own"
    root = bb.parents[2]
    assert factory.vouched_text(root, _folder(bb), record, text + "\n"), "vouched like any record"
    assert text.startswith("BUILD: PASS\n") and "Reused: land-1 attempt 1, build " in text, text
    assert "build: reused from land-1" in text and "Seconds:" not in text, text


@needs_uv
@pytest.mark.parametrize(
    "fixed, sensitive, how",
    [
        ("src/more.py", None, "same"),
        ("docs/bb.md", ["docs/"], "same"),
        ("docs/bb.md", None, "moved"),
        ("docs/bb.md", None, "batch"),
    ],
    ids=["build-when", "sensitive", "moved-base", "changed-batch"],
)
@pytest.mark.usefixtures("ejecting")
def test_a_fix_the_green_build_cant_cover_runs_it_in_full(
    tmp_path, capsys, fixed, sensitive, how
) -> None:
    """427: the build runs in full when the fix touches a `build_when` or sensitive path, the
    base moved, or the batch changed; nothing is reused."""
    bb, readings = _kept_then_fixed(tmp_path, capsys, fixed, sensitive, how)
    assert readings[-1]["next"] == "done", readings[-1]
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("build", bb.name) in steps, steps
    assert not [r for r in readings if r.get("reused")], "nothing reused"
    record, text = _newest_build_record(bb)
    assert record != "build/land-1.build.md" and "Reused:" not in text, text


def _ran_in_full(bb: Path, readings: list[dict]) -> None:
    """The second train named `build` for bb and reused nothing."""
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("build", bb.name) in steps, steps
    assert not [r for r in readings if r.get("reused")], "nothing reused"


@needs_uv
@pytest.mark.parametrize("when", [None, "("], ids=["when-unset", "bad-regex"])
@pytest.mark.usefixtures("ejecting")
def test_no_reuse_without_a_valid_build_when(tmp_path, capsys, when) -> None:
    """427: with `build_when` unset or no valid regex, every change calls for the build
    (`build_due()`), and a docs-only fix still runs it in full: nothing says what it misses."""
    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", when=when)
    _ran_in_full(bb, readings)


def _rewrite_build(tree: Path, old: str, new: str, vouch: bool = True) -> None:
    """bb's `build/land-1.build.md` with `old` (once) as `new`, vouched unless told not to."""
    folder = _folder(tree)
    path = factory.land_build_path(folder, 1)
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, text
    text = text.replace(old, new)
    if vouch:
        factory._vouch(tree, folder, path, text)
    path.write_text(text, encoding="utf-8", newline="\n")


def _build_failed(tree: Path) -> None:
    _rewrite_build(tree, "BUILD: PASS", "BUILD: FAIL", vouch=False)
    _rewrite_build(tree, "Verdict: PASS", "Verdict: FAIL")


@needs_uv
@pytest.mark.parametrize(
    "before",
    [
        lambda t: _rewrite_build(t, "Exit: 0", "Exit: 0 ", vouch=False),
        _build_failed,
        lambda t: _rewrite_build(t, "Command: true", "Command: make slow"),
        lambda t: _rewrite_build(t, "Exit: 0\n", "Exit: 0\nReused: land-0 attempt 1, build 0\n"),
    ],
    ids=["unvouched", "failed", "other-command", "itself-reused"],
)
@pytest.mark.usefixtures("ejecting")
def test_an_earlier_build_the_reuse_cant_take_runs_it_in_full(tmp_path, capsys, before) -> None:
    """427: the earlier green build is reused only from a record the script wrote (vouched), an
    attempt that passed, by the base branch's `[commands] build` as it stands, and that itself
    ran rather than reused another's; any other, and a docs-only fix runs the build in full."""
    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", before=before)
    _ran_in_full(bb, readings)


def test_a_stack_matches_only_the_same_changes_in_the_same_order(tmp_path) -> None:
    """427: `_stack_matches()` holds for a commit exactly as many commits above the base as the
    train's changes, each bringing in the change at its place; the same count in another order,
    another change in one's place, or another base, never."""
    root = _plain_repo(tmp_path)
    base = _git(root, "rev-parse", "HEAD")
    for name in ("001-aa", "002-bb"):
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text("---\nid: x\n---\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", name)
    tip = _git(root, "rev-parse", "HEAD")
    matches = factory.train._stack_matches
    assert matches(root, tip, base, ["001-aa", "002-bb"])
    assert not matches(root, tip, base, ["002-bb", "001-aa"]), "reordered"
    assert not matches(root, tip, base, ["003-cc", "002-bb"]), "another change below the tip"
    assert not matches(root, tip, base, ["002-bb"]), "a change left out"
    assert not matches(root, tip, _git(root, "rev-parse", "HEAD^"), ["001-aa", "002-bb"])


@pytest.mark.portable
def test_train_run_says_a_build_was_reused(tmp_path, capsys, monkeypatch) -> None:
    """427: a reading that reused a green build has the loop say so on its output, naming the
    landing round it came from and the change."""
    _answers(monkeypatch, [{}])
    reused = {"change": "002-bb", "from": "land-1", "attempt": 1, "build": "0" * 16}
    readings = iter([_step("close", reused=reused), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    err = capsys.readouterr().err
    assert code == 0 and "train: build reused from land-1 on 002-bb" in err, err


# ------------------------------------------- a green round gate reused at the landing (484)


def _gated(root: Path, capsys, slug: str = "aa", tracked: bool = True) -> Path:
    """A ready change whose build round's gate passed on its worktree, as a factory run leaves
    one: its record vouched, its attempt naming the tree it ran on. Its file is on the base first,
    so the round edits a tracked file, unless `tracked` is false: then it is new, and untracked
    as the gate runs."""
    if tracked:
        _commit(root, {f"{slug}.txt": "before\n"}, f"{slug}.txt on the base")
    tree = _ready(root, slug, {f"{slug}.txt": f"{slug}\n"})
    code, out = _run(capsys, factory.cmd_gate, tree, tree.name.split("-")[0])
    assert code == 0 and out["verdict"] == "PASS", out
    return tree


def _rewrite_round(tree: Path, old: str, new: str, vouch: bool = True) -> None:
    """The change's `build/round-1.gate.md` with `old` (once) as `new`, vouched unless told not."""
    folder = _folder(tree)
    path = factory.gate_path(folder, 1)
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, text
    text = text.replace(old, new)
    if vouch:
        factory._vouch(tree, folder, path, text)
    path.write_text(text, encoding="utf-8", newline="\n")


def _round_tree(tree: Path) -> str:
    [line] = [x for x in factory.gate_path(_folder(tree), 1).read_text("utf-8").splitlines()
              if x.startswith("Worktree: ")]  # fmt: skip
    return line[len("Worktree: ") :]


def _gate_named(root: Path, capsys) -> tuple[list[dict], dict]:
    """The train driven up to the first step past committing and stacking: the readings, and the
    train's state there."""
    readings = drive_train(
        factory, root, capsys, until=lambda r: r.get("next") not in ("commit", "stack", "marshal")
    )
    return readings, factory.read_train(root)


@needs_uv
@pytest.mark.parametrize(
    "case",
    ["code-move", "build-due", "unvouched", "newest-fails", "other-command", "pruned",
     "no-worktree", "untracked"],
)  # fmt: skip
def test_reusable_gate_refuses(tmp_path, capsys, case) -> None:
    """484 R2: no reuse, so the train names its `gate`, when the base moved by code, a build is
    due, the round record isn't vouched, the newest attempt on the tree that lands is a FAIL, its
    command isn't the base's `check` now, its tree object is gone, it has no `Worktree:`, or a
    path was untracked as it ran (`Untracked:`), which a check reading git's index never saw
    (217 R2)."""
    root = _repo(tmp_path, check="true")
    if case == "build-due":
        slow = '[commands]\ncheck = "true"\nbuild = "true"\n'
        _commit(root, {".sdlc/config.toml": _config(slow)}, "a slow gate")
    tree = _gated(root, capsys, tracked=case != "untracked")
    if case == "code-move":
        _move(root, 1)
    else:
        _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    # Each record rewritten once `land` has committed it, as it would refuse an unvouched one.
    drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")
    if case == "unvouched":
        _rewrite_round(tree, "Exit: 0", "Exit: 0 ", vouch=False)
    elif case == "newest-fails":
        _rewrite_round(tree, "Verdict: PASS", "Verdict: FAIL")
    elif case == "other-command":
        _rewrite_round(tree, "Command: true", "Command: make check")
    elif case == "pruned":
        _rewrite_round(tree, f"Worktree: {_round_tree(tree)}", "Worktree: " + "ab" * 20)
    elif case == "no-worktree":
        _rewrite_round(tree, f"Worktree: {_round_tree(tree)}\n", "")
    readings, state = _gate_named(root, capsys)
    assert readings[-1]["next"] == "gate" and readings[-1]["change"] == tree.name, readings[-1]
    assert factory.train.reusable_gate(state, tree.name) is None
    assert "rest" not in readings[-1] and not [r for r in readings if r.get("gate_reused")]


@needs_uv
def test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict(
    tmp_path, capsys, monkeypatch
) -> None:
    """484 R2: a train of one whose base moved only by an `inbox-commit` stands on its round gate;
    a conflict resolved while stacking (`conflict` or `replayed` in its entry, or
    `runs/land-resolved` in its folder) never does."""
    root = _repo(tmp_path, check="true")
    tree = _gated(root, capsys)
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    monkeypatch.setattr(factory.train, "_reuse_gate", lambda *a: "held for the test")
    readings, state = _gate_named(root, capsys)
    assert readings[-1]["next"] == "stop", "the reuse was tried, and stood in for here"
    found = factory.train.reusable_gate(state, tree.name)
    assert found and (found["from"], found["attempt"], found["scope"]) == ("round-1", 1, "full")
    assert found["tree"] == _round_tree(tree) and found["command"] == "true", found
    for key in ("conflict", "replayed"):
        changed = json.loads(json.dumps(state))
        changed["changes"][tree.name][key] = {"x": 1} if key == "conflict" else True
        assert factory.train.reusable_gate(changed, tree.name) is None, key
    marker = _folder(tree) / "runs" / "land-resolved"
    marker.write_text("land-1\n", encoding="utf-8")
    assert factory.train.reusable_gate(state, tree.name) is None, "runs/land-resolved"


@needs_uv
def test_a_train_of_one_reuses_its_round_gate(tmp_path, capsys) -> None:
    """484 R3, R6: a train of one whose base moved by an `inbox-commit` alone, its round gate
    green on its tree, runs no `gate`: its landing record holds a vouched reused PASS naming the
    round attempt, the reading says `gate_reused` once, `runs/land-train.md` a `REUSED GATE:` line
    after its `TIP GATE:`, and it closes."""
    root = _repo(tmp_path, check="true")
    tree = _gated(root, capsys)
    ran_on = _round_tree(tree)
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [tree.name], last
    assert "gate" not in [r["next"] for r in readings], [r["next"] for r in readings]
    said = [r["gate_reused"] for r in readings if r.get("gate_reused")]
    assert said == [{"change": tree.name, "from": "round-1", "attempt": 1,
                     "tree": ran_on[:16], "ran": None}], said  # fmt: skip
    own = _closes(root)[tree.name]
    rel = f".sdlc/work/{tree.name}"
    text = _git(root, "show", f"{own}:{rel}/build/land-1.gate.md") + "\n"
    assert factory.vouched_text(root, _folder(tree), "build/land-1.gate.md", text), text
    assert text.startswith("GATE: PASS\n") and "Exit: reused\n" in text, text
    assert f"Reused: round-1 attempt 1, tree {ran_on[:16]}\n" in text, text
    assert "Seconds:" not in text and "Scope:" not in text, text
    lines = _git(root, "show", f"{own}:{rel}/runs/land-train.md").splitlines()
    at = next(i for i, x in enumerate(lines) if x.startswith("TIP GATE: PASS"))
    assert lines[at + 1] == f"REUSED GATE: round-1 attempt 1 tree {ran_on[:12]}", lines
    reused = [x for x in lines if x.startswith("REUSED GATE:")]
    assert not [x for x in reused if sdlc.run_records.TRAIN_GATE_RE.match(x)], "no GATE: line"
    assert _gate_field(root, tree.name) == "reused", "R11: its commit says so"


@needs_uv
def test_a_train_of_one_reuses_a_round_gate_taken_from_a_check(tmp_path, capfd) -> None:
    """559 R15: a lone change whose round gate was taken from a `check` lands on it as on any
    green round attempt: its landing record a reused PASS, the host's command run once in all."""
    ran = tmp_path / "ran"
    root = _repo(tmp_path, check=f'echo ran >> "{ran.as_posix()}"')
    _commit(root, {"aa.txt": "before\n"}, "aa.txt on the base")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    folder, num = _folder(tree), tree.name.split("-")[0]
    # The round as it was before its reviews: a check counts only for an unreviewed one.
    reviews = folder / "reviews"
    reviews.rename(tmp_path / "reviews")
    assert factory.cmd_check(tree, num) == 0
    capfd.readouterr()
    code, out = _run(capfd, factory.cmd_snapshot, tree, num, 1)
    assert code == 0 and out["gate"]["taken"] is True, out
    (tmp_path / "reviews").rename(reviews)
    _file_an_idea(root, capfd, 1)
    _begin(root, capfd)
    readings = drive_train(factory, root, capfd)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [tree.name], last
    assert "gate" not in [r["next"] for r in readings], [r["next"] for r in readings]
    text = _git(root, "show", f"{_closes(root)[tree.name]}:.sdlc/work/{tree.name}/"
                              "build/land-1.gate.md")  # fmt: skip
    assert "Exit: reused\n" in text and "Reused: round-1 attempt 1, tree " in text, text
    assert ran.read_text(encoding="utf-8").splitlines() == ["ran"]


@needs_uv
def test_a_train_of_two_never_reuses_the_tips_round_gate(tmp_path, capsys) -> None:
    """484 R5: in a train of two, the tip's stack holds the first change's code and folder, so
    its own round gate, green on its own tree, never stands for the landing gate."""
    root = _repo(tmp_path, check="true")
    _gated(root, capsys, "aa")
    bb = _gated(root, capsys, "bb")
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    readings, state = _gate_named(root, capsys)
    assert (readings[-1]["next"], readings[-1]["change"]) == ("gate", bb.name), readings[-1]
    assert factory.train.reusable_gate(state, bb.name) is None


def _round_scoped(tmp_path: Path, rest: str | None) -> Path:
    """A host whose base branch names `check`, `round_check` and, with `rest`, `land_rest`."""
    root = _repo(tmp_path)
    extra = "" if rest is None else f"land_rest = {json.dumps(rest)}\n"
    config = f'[commands]\ncheck = "echo full-ran"\nround_check = "echo round-ran"\n{extra}'
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    return root


def _gate_field(root: Path, name: str) -> str | None:
    """The `gate=` field on landed change `name`'s `Sdlc-Landed:` line (484 R11)."""
    body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    return sdlc.metrics.parse_trailers(body)["landed"].get("gate")


def _landed_gate_text(root: Path, name: str) -> str:
    own = _closes(root)[name]
    return _git(root, "show", f"{own}:.sdlc/work/{name}/build/land-1.gate.md")


@needs_uv
def test_a_round_scope_reuse_runs_land_rest(tmp_path, capsys) -> None:
    """484 R4, R6: a train of one past an `inbox-commit`, its round gate a round check whose
    changed paths' digest the landing's own list matches, with `land_rest` set: the train names
    `gate` with `rest`, `gate --land` runs `land_rest` in `check`'s place, told the same paths,
    its attempt `Scope: land_rest` with a `Reused:` line, the reading says `gate_reused` with what
    ran, and `runs/land-train.md` says `then <command>`."""
    rest = 'echo rest-ran "$SDLC_CHANGED"'
    root = _round_scoped(tmp_path, rest)
    tree = _gated(root, capsys)
    ran_on = _round_tree(tree)
    assert "Scope: round" in factory.gate_path(_folder(tree), 1).read_text(encoding="utf-8")
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
    [gate] = [r for r in readings if r["next"] == "gate"]
    assert gate["rest"] == rest, gate
    text = _landed_gate_text(root, tree.name)
    assert f"Command: {rest}\nScope: land_rest\n" in text, text
    assert f"Reused: round-1 attempt 1, tree {ran_on[:16]}\n" in text and "    aa.txt" in text
    said = [r["gate_reused"] for r in readings if r.get("gate_reused")]
    assert said == [{"change": tree.name, "from": "round-1", "attempt": 1, "tree": ran_on[:16],
                     "ran": rest}], said  # fmt: skip
    own = _closes(root)[tree.name]
    record = _git(root, "show", f"{own}:.sdlc/work/{tree.name}/runs/land-train.md")
    assert f"REUSED GATE: round-1 attempt 1 tree {ran_on[:12]} then {rest}" in record, record
    assert _gate_field(root, tree.name) == "rest", "R11"


@needs_uv
def test_a_remote_round_pass_is_reusable(tmp_path, capsys) -> None:
    """567 R11: a round attempt that passed on the base branch's `round_remote` stands for the
    landing gate as one on its `round_check` does: with `land_rest` set, the train names `gate`
    with `rest`, and `gate --land` runs `land_rest` in `check`'s place."""
    rest = 'echo rest-ran "$SDLC_CHANGED"'
    root = _repo(tmp_path)
    config = (
        '[commands]\ncheck = "echo full-ran"\nround_check = "echo round-ran"\n'
        f'round_remote = "echo remote-ran"\nland_rest = {json.dumps(rest)}\n'
    )
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    tree = _gated(root, capsys)
    text = factory.gate_path(_folder(tree), 1).read_text(encoding="utf-8")
    assert "Command: echo remote-ran\nScope: round\n" in text, text
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
    [gate] = [r for r in readings if r["next"] == "gate"]
    assert gate.get("rest") == rest, gate
    assert f"Command: {rest}\nScope: land_rest\n" in _landed_gate_text(root, tree.name)


@needs_uv
def test_a_remote_round_gate_taken_before_the_report_runs_land_rest(tmp_path, capfd) -> None:
    """587: a builder's `check` runs `round_remote` before the round's report exists, and the
    snapshot takes it as the round's gate; the report and the reviews are written after it. With
    `land_rest` set, the landing's own changed paths are the ones the round check was told, so
    their digests match and `land_rest` runs in `check`'s place: the change folder, which the
    round wrote into after its gate, is in neither list (`_changed_with_fork()`)."""
    round_told, land_told = tmp_path / "round-told", tmp_path / "land-told"
    remote = f'printf %s "$SDLC_CHANGED" > {shlex.quote(str(round_told))}'
    rest = f'printf %s "$SDLC_CHANGED" > {shlex.quote(str(land_told))}'
    root = _repo(tmp_path)
    config = (
        '[commands]\ncheck = "echo full-ran"\nround_check = "echo round-ran"\n'
        f"round_remote = {json.dumps(remote)}\nland_rest = {json.dumps(rest)}\n"
    )
    _commit(root, {".sdlc/config.toml": _config(config), "aa.txt": "before\n"}, "the gates")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"}, reported=False)
    folder, ident = _folder(tree), tree.name.split("-")[0]
    assert not (folder / "build" / "round-1.md").exists()
    assert factory.cmd_check(tree, ident) == 0
    (folder / "build").mkdir(exist_ok=True)
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8", newline="\n")
    capfd.readouterr()
    assert factory.cmd_snapshot(tree, ident, 1) == 0
    assert json.loads(capfd.readouterr().out)["gate"]["taken"] is True
    _reviewed(folder)
    text = factory.gate_path(folder, 1).read_text(encoding="utf-8")
    assert f"Command: {remote}\nScope: round\n" in text and "From: check" in text, text
    [changed] = [x[len("Changed: ") :] for x in text.splitlines() if x.startswith("Changed: ")]
    _file_an_idea(root, capfd, 1)
    _begin(root, capfd)
    readings = drive_train(factory, root, capfd)
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
    [gate] = [r for r in readings if r["next"] == "gate"]
    assert gate.get("rest") == rest, gate
    assert f"Command: {rest}\nScope: land_rest\n" in _landed_gate_text(root, tree.name)
    told = land_told.read_text(encoding="utf-8")
    assert told == round_told.read_text(encoding="utf-8"), told
    assert "aa.txt" in told.split("\n") and ".sdlc/work/" not in told, told
    assert factory.changed_digest(told) == changed


@needs_uv
@pytest.mark.parametrize("case", ["unset", "other-digest"])
def test_a_round_scope_gate_runs_check_without_its_remainder(tmp_path, capsys, case) -> None:
    """484 R4: with `land_rest` unset, or the round's `Changed:` digest not the landing's own
    list's, the landing gate runs `check` as before, and nothing says a gate was reused."""
    root = _round_scoped(tmp_path, None if case == "unset" else "echo rest-ran")
    tree = _gated(root, capsys)
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    if case == "other-digest":
        drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")
        [line] = [x for x in factory.gate_path(_folder(tree), 1).read_text("utf-8").splitlines()
                  if x.startswith("Changed: ")]  # fmt: skip
        _rewrite_round(tree, line, "Changed: " + "0" * 64)
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
    [gate] = [r for r in readings if r["next"] == "gate"]
    assert "rest" not in gate and not [r for r in readings if r.get("gate_reused")], gate
    text = _landed_gate_text(root, tree.name)
    assert "Command: echo full-ran\n" in text and "Scope:" not in text and "Reused:" not in text
    assert _gate_field(root, tree.name) == "full", "R11"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_red_land_rest_ejects_the_change(tmp_path, capsys) -> None:
    """484 R4: a red `land_rest` is a red gate, read as one: the change at fault, here the train's
    only one, is ejected and never closes."""
    root = _round_scoped(tmp_path, "echo rest-failed; false")
    tree = _gated(root, capsys)
    _file_an_idea(root, capsys, 1)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert [r["change"] for r in readings if r["next"] == "eject"] == [tree.name], readings
    assert readings[-1]["landed"] == [] and tree.name not in _closes(root), readings[-1]
    assert not [r for r in readings if r.get("gate_reused")], "a red remainder reuses nothing"


# A line the repo's leak scan refuses, split so this file holds none.
LEAK = "Seen at /Users/" + "someone/x first.\n"


def _leaked(tree: Path) -> None:
    """A refused line written in change `tree`'s folder after its round gate, as the person's
    `tell` or a hand edit writes one."""
    with (_folder(tree) / "notes.md").open("a", encoding="utf-8", newline="\n") as f:
        f.write(LEAK)


@needs_uv
@pytest.mark.parametrize("ran", ["reused", "land_rest", "check"])
@pytest.mark.usefixtures("ejecting")
def test_a_leak_in_the_folder_is_a_red_landing_gate(tmp_path, capsys, ran) -> None:
    """484 D6: a line the leak scan refuses, written in the change's folder after its round gate,
    makes its landing gate red whatever it would have run (a reused PASS, `land_rest`, or
    `check`), with nothing run: the record says `Exit: leak` and names the file and line, never
    the text, and the change is ejected, never closed."""
    if ran == "land_rest":
        root = _round_scoped(tmp_path, "echo rest-ran")
    else:
        root = _repo(tmp_path, check="echo full-ran")
    tree = _gated(root, capsys)
    if ran == "check":
        _move(root, 1)
    else:
        _file_an_idea(root, capsys, 1)
    _leaked(tree)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    [eject] = [r for r in readings if r["next"] == "eject"]
    assert eject["change"] == tree.name and "(exit leak)" in eject["reason"], eject
    assert readings[-1]["landed"] == [] and tree.name not in _closes(root), readings[-1]
    assert not [r for r in readings if r.get("gate_reused")], "a leak reuses nothing"
    text = factory.land_gate_path(_folder(tree), 1).read_text(encoding="utf-8")
    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    assert f"{tree.name}/notes.md:1" in text and "    full-ran" not in text, text
    assert "Command: echo full-ran\n" in text and "Scope:" not in text and "Reused:" not in text
    assert "someone" not in text and "someone" not in json.dumps(readings)


@needs_uv
def test_a_leak_under_the_tip_ejects_the_change_that_holds_it(tmp_path, capsys) -> None:
    """484 D6: the scan reads every change of the gated prefix, each folder in its own worktree,
    so a leak in the first change's folder reddens the tip's gate, the bisection finds the first
    change, and the second lands."""
    root = _repo(tmp_path, check="true")
    aa = _gated(root, capsys, "aa")
    bb = _gated(root, capsys, "bb")
    _leaked(aa)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert [r["change"] for r in readings if r["next"] == "eject"] == [aa.name], readings
    assert readings[-1]["landed"] == [bb.name], readings[-1]
    assert aa.name not in _closes(root)


# A term only the main checkout's scratch terms file names, as a host's private one would.
TERM = "quokka" + "-harbour"


@needs_uv
@pytest.mark.parametrize("held", ["term", "clean"])
def test_a_term_in_a_pushed_file_is_a_red_landing_gate(tmp_path, capsys, held) -> None:
    """594: a term of the main checkout's `.sdlc/terms.local` in a doc the change edits, outside
    its folder, makes its landing gate red with nothing run, though the remote gate stand-in
    would pass where the terms aren't: the record names `<path>:<line>`, never the text, says the
    line is in the change's code or docs and offers no `defuse` for it, and the train patches the
    change in place (581): once its builder takes the term out, it lands. Without the term, it
    lands through the remote."""
    root = _repo(tmp_path)
    config = '[commands]\ncheck = "true"\nland_remote = "echo remote-said"\n'
    ignore = ".claude/worktrees/\n.sdlc/terms.local\n"
    _commit(root, {".sdlc/config.toml": _config(config), ".gitignore": ignore}, "the gates")
    (root / ".sdlc" / "terms.local").write_text(f"{TERM}\n", encoding="utf-8", newline="\n")
    line = f"Seen at {TERM} first.\n" if held == "term" else "Seen first.\n"
    tree = _ready(root, "aa", {"docs/guide.md": f"# Guide\n{line}"})
    _begin(root, capsys)
    patched = lambda r: r.get("next") == "patch"  # noqa: E731
    readings = drive_train(factory, root, capsys, until=patched)
    if held == "clean":
        assert readings[-1]["landed"] == [tree.name], readings[-1]
        assert "Remote: land_remote" in _landed_gate_text(root, tree.name)
        return
    assert patched(readings[-1]) and readings[-1]["change"] == tree.name, readings[-1]
    assert not [r for r in readings if r["next"] == "eject"], readings
    text = factory.land_gate_path(_folder(tree), 1).read_text(encoding="utf-8")
    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    assert "  docs/guide.md:2\n" in text and "remote-said" not in text, text
    assert "the change's code or docs" in text and "defuse" not in text, text
    assert TERM not in text and TERM not in json.dumps(readings)

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> None:
        (tree / "docs" / "guide.md").write_text("# Guide\nSeen first.\n", "utf-8", newline="\n")

    readings = drive_train(factory, root, capsys, builder=builder)
    assert readings[-1]["landed"] == [tree.name], readings[-1]
    assert not [r for r in readings if r["next"] == "eject"], readings


def test_a_pushed_file_list_git_cannot_give_is_a_hit(tmp_path, monkeypatch) -> None:
    """594: with terms to look for, a landing whose pushed files git can't list is refused, never
    read as clean: `pushed_leaks()` gives `UNLISTED`, which reddens the gate."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "terms.local").write_text(f"{TERM}\n", encoding="utf-8", newline="\n")
    assert factory.train.pushed_leaks(root) == []
    monkeypatch.setattr(factory, "_git_z", lambda root, *args: None)
    assert factory.train.pushed_leaks(root) == [factory.train.UNLISTED]


@pytest.mark.parametrize("case", ["symlink", "dirty", "uncommitted"])
def test_the_leak_scan_reads_what_the_landing_pushes(tmp_path, case) -> None:
    """610: `pushed_leaks()` reads each pushed file's committed content, what git pushes, so a
    symlink is read by the target text git stores, never by what it points at, and a clean
    working tree over a committed hit hides nothing. A term in a tracked file's uncommitted text
    is still refused, as before: reading the commit only adds hits."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "terms.local").write_text(f"{TERM}\n", encoding="utf-8", newline="\n")
    (root / ".git" / "info" / "exclude").write_text(".sdlc/terms.local\n", "utf-8", newline="\n")
    _git(root, "checkout", "-q", "-b", "change")
    (root / "docs").mkdir()
    if case == "symlink":
        (root / "docs" / f"{TERM}.md").write_text("Seen first.\n", "utf-8", newline="\n")
        os.symlink(f"{TERM}.md", root / "docs" / "link.md")
        _git(root, "add", "docs")
        _git(root, "commit", "-q", "-m", "a link")
        assert (root / "docs" / "link.md").read_text(encoding="utf-8") == "Seen first.\n"
        assert factory.train.pushed_leaks(root) == ["docs/link.md:1"]
        return
    committed = f"# Guide\nSeen at {TERM} first.\n" if case == "dirty" else "# Guide\nSeen.\n"
    _commit(root, {"docs/guide.md": committed}, "a guide")
    dirty = "# Guide\nSeen first.\n" if case == "dirty" else f"# Guide\nSeen.\n{TERM}\n"
    (root / "docs" / "guide.md").write_text(dirty, encoding="utf-8", newline="\n")
    want = ["docs/guide.md:2"] if case == "dirty" else ["docs/guide.md:3"]
    assert factory.train.pushed_leaks(root) == want


# ------------------------------------------------ a red tip bisected by `bisect_check` (564)


# What a bisected prefix's stand-in `bisect_check` writes, in the git common dir so no worktree
# changes, before it runs the train's own check: where it ran and what it was told.
SEEN = "bisect-seen"
NARROW = (
    'printf "%s|%s|%s\\n" "$PWD" "${SDLC_RED_GATE-unset}" "${SDLC_RED_ATTEMPT-unset}" '
    f'>> "$(git rev-parse --git-common-dir)/{SEEN}"; test ! -f bb.txt'
)


def _seen(root: Path) -> list[list[str]]:
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    path = common / SEEN
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [line.split("|") for line in lines]


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_red_tip_is_bisected_by_bisect_check(tmp_path, capsys) -> None:
    """564 R3, R8, R4: three changes, `check` red while change 2's file exists, the base branch
    naming `bisect_check`: the red tip is gated by `check`, each bisected prefix runs
    `bisect_check` in its place, told the tip's red record by absolute path and its attempt, its
    attempt `Scope: bisect` with a `Bisects:` line from the change folders; a bisect red next to a
    bisect green ejects change 2 with a reason naming `bisect_check`, before any full gate there;
    the new tip is gated by `check` again, and the two land."""
    root = _repo(tmp_path)
    config = f'[commands]\ncheck = "test ! -f bb.txt"\nbisect_check = {json.dumps(NARROW)}\n'
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    aa, bb, cc = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("aa", "bb", "cc"))
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [aa.name, cc.name], last
    gates = [(r["change"], r.get("bisect")) for r in readings if r["next"] == "gate"]
    assert gates == [(cc.name, None), (aa.name, NARROW), (bb.name, NARROW), (cc.name, None)]
    [eject] = [r for r in readings if r["next"] == "eject"]
    assert eject["change"] == bb.name and "by bisect_check" in eject["reason"], eject
    red = cc / ".sdlc" / "work" / cc.name / "build" / "land-1.gate.md"
    seen = _seen(root)
    assert [Path(where).resolve() for where, _, _ in seen] == [aa.resolve(), bb.resolve()], seen
    for _, told, attempt in seen:
        assert Path(told).is_absolute() and Path(told).resolve() == red.resolve(), told
        assert attempt == "1"
    text = _landed_gate_text(root, aa.name)
    bisects = f"Scope: bisect\nBisects: {cc.name}/build/land-1.gate.md attempt 1\n"
    assert f"Command: {NARROW}\n{bisects}" in text, text
    assert str(tmp_path) not in text and str(tmp_path.resolve()) not in text, "no machine path"
    assert [_gate_field(root, n) for n in (aa.name, cc.name)] == ["train", "full"]
    own = _closes(root)
    record = f"{own[aa.name]}:.sdlc/work/{aa.name}/runs/land-train.md"
    [line] = [x for x in _git(root, "show", record).splitlines() if x.startswith("TIP GATE: ")]
    where = line.split()[-1]
    assert where.startswith(f"{cc.name}/build/land-"), "the tip's check, never a bisect's"
    tip = _git(root, "show", f"{own[cc.name]}:.sdlc/work/{where}")
    assert tip.startswith("GATE: PASS") and "Scope:" not in tip, "the new tip gated by check"


@needs_uv
def test_bisect_check_is_read_from_the_base_branch_alone(tmp_path, capsys) -> None:
    """564 R2, R4: a `bisect_check` set only in a change's own checkout is never run: every
    prefix runs the base branch's `check`, and no attempt says `Scope: bisect`."""
    root = _repo(tmp_path, check="test ! -f bb.txt")
    own = f'[commands]\ncheck = "test ! -f bb.txt"\nbisect_check = {json.dumps(NARROW)}\n'
    aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": _config(own)})
    bb, cc = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("bb", "cc"))
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["landed"] == [aa.name, cc.name], readings[-1]
    assert not [r for r in readings if r.get("bisect")], "no step names a bisect"
    assert _seen(root) == [], "the change's own bisect_check never ran"
    [eject] = [r for r in readings if r["next"] == "eject"]
    assert eject["change"] == bb.name and "bisect_check" not in eject["reason"], eject
    for name in (aa.name, cc.name):
        assert "Scope:" not in _landed_gate_text(root, name)


# ------------------------------------------------ a landing gate and a bisect run remotely (572)


# What a bisected prefix's stand-in `bisect_remote` writes, as `NARROW` does, to its own file.
REMOTE_SEEN = "bisect-remote-seen"
NARROW_REMOTE = NARROW.replace(SEEN, REMOTE_SEEN)


def _remote_seen(root: Path) -> list[list[str]]:
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    path = common / REMOTE_SEEN
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [line.split("|") for line in lines]


@needs_uv
def test_a_remote_tip_gate_covers_the_train_and_lands_gate_full(tmp_path, capsys) -> None:
    """572 R8: two changes, the base branch naming `land_remote`: the tip is gated once, by the
    remote, its attempt `Remote: land_remote`; its PASS covers the train, so the tip lands
    `gate=full` and the change under it `gate=train`."""
    root = _repo(tmp_path)
    config = '[commands]\ncheck = "true"\nland_remote = "echo remote-said"\n'
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    aa, bb = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("aa", "bb"))
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [aa.name, bb.name], last
    assert [r["change"] for r in readings if r["next"] == "gate"] == [bb.name], readings
    text = _landed_gate_text(root, bb.name)
    assert "Command: echo remote-said\nRemote: land_remote\nBuild: " in text, text
    assert [_gate_field(root, n) for n in (aa.name, bb.name)] == ["train", "full"]


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_red_remote_tip_is_bisected_remotely(tmp_path, capsys) -> None:
    """572 R8: three changes, `land_remote` red while change 2's file exists: that red is the
    tip's; each bisected prefix runs `bisect_remote` in `bisect_check`'s place (which would be
    red everywhere), told the tip's red record, its attempt `Scope: bisect`, `Bisects:` and
    `Remote: bisect_remote`; change 2 is ejected naming `bisect_check`, and the new tip, gated
    by `land_remote` again, lands the two."""
    root = _repo(tmp_path)
    config = (
        '[commands]\ncheck = "true"\nland_remote = "test ! -f bb.txt"\n'
        f'bisect_check = "exit 1"\nbisect_remote = {json.dumps(NARROW_REMOTE)}\n'
    )
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    aa, bb, cc = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("aa", "bb", "cc"))
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [aa.name, cc.name], last
    gated = [r["change"] for r in readings if r["next"] == "gate"]
    assert gated == [cc.name, aa.name, bb.name, cc.name], gated
    [eject] = [r for r in readings if r["next"] == "eject"]
    assert eject["change"] == bb.name and "by bisect_check" in eject["reason"], eject
    red = cc / ".sdlc" / "work" / cc.name / "build" / "land-1.gate.md"
    seen = _remote_seen(root)
    assert [Path(where).resolve() for where, _, _ in seen] == [aa.resolve(), bb.resolve()], seen
    assert {(Path(told).resolve(), n) for _, told, n in seen} == {(red.resolve(), "1")}, seen
    bisects = f"Scope: bisect\nBisects: {cc.name}/build/land-1.gate.md attempt 1\n"
    text = _landed_gate_text(root, aa.name)
    assert f"Command: {NARROW_REMOTE}\n{bisects}Remote: bisect_remote\nBuild: " in text, text
    first = _landed_gate_text(root, cc.name)
    assert "Verdict: FAIL\nCommand: test ! -f bb.txt\nRemote: land_remote\n" in first, first
    own = _closes(root)
    record = f"{own[aa.name]}:.sdlc/work/{aa.name}/runs/land-train.md"
    [line] = [x for x in _git(root, "show", record).splitlines() if x.startswith("TIP GATE: ")]
    tip = _git(root, "show", f"{own[cc.name]}:.sdlc/work/{line.split()[-1]}")
    assert tip.startswith("GATE: PASS") and "Remote: land_remote" in tip, "the new tip, remote"
    assert [_gate_field(root, n) for n in (aa.name, cc.name)] == ["train", "full"]


@needs_uv
def test_bisect_remote_is_read_from_the_base_branch_alone(tmp_path, capsys) -> None:
    """572 R1: a `bisect_remote` set only in a change's own checkout never runs: each bisected
    prefix runs the base branch's `bisect_check` here, and no attempt says `Remote:`."""
    root = _repo(tmp_path)
    config = f'[commands]\ncheck = "test ! -f bb.txt"\nbisect_check = {json.dumps(NARROW)}\n'
    _commit(root, {".sdlc/config.toml": _config(config)}, "the gates")
    own = config + f"bisect_remote = {json.dumps(NARROW_REMOTE)}\n"
    aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": _config(own)})
    bb, cc = (_ready(root, s, {f"{s}.txt": f"{s}\n"}) for s in ("bb", "cc"))
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["landed"] == [aa.name, cc.name], readings[-1]
    assert _remote_seen(root) == [], "the change's own bisect_remote never ran"
    assert len(_seen(root)) == 2, "the base branch's bisect_check ran at each prefix"
    for name in (aa.name, cc.name):
        assert "Remote:" not in _landed_gate_text(root, name)


def _remote_record(verdict: str, build: str, said: str, remote: str) -> str:
    """A landing gate record of one attempt a remote decided, with `said` its scope lines."""
    exit_ = "0" if verdict == "PASS" else "1"
    return (f"GATE: {verdict}\n\n## Attempt 1\n\nVerdict: {verdict}\nCommand: ./check.sh --remote\n"
            f"{said}Remote: {remote}\nBuild: {build}\nExit: {exit_}\nSeconds: 1.0\n"
            "Tree: unchanged\n\nLast 80 lines of its output:\n\n    said\n")  # fmt: skip


@pytest.mark.portable
def test_a_remote_bisect_red_ejects_as_a_local_one(tmp_path, monkeypatch) -> None:
    """572 R8: read from the changes' own records by the train's reader, a remote tip's red is
    the tip's red (`_tip_red()`), and a remote bisect's red next to a remote bisect's green
    ejects the change at fault, its reason naming `bisect_check`, as a local one does."""
    monkeypatch.setattr(factory, "_base_check", lambda root, base: "true")
    monkeypatch.setattr(factory, "vouched", lambda root, folder, path: True)
    bisects = "Scope: bisect\nBisects: c/build/land-1.gate.md attempt 1\n"
    records = {"a": ("PASS", bisects, "bisect_remote"), "b": ("FAIL", bisects, "bisect_remote"),
               "c": ("FAIL", "", "land_remote")}  # fmt: skip
    trees = {}
    for name, (said_verdict, said, remote) in records.items():
        trees[name] = tmp_path / name
        build = trees[name] / ".sdlc" / "work" / name / "build"
        build.mkdir(parents=True)
        text = _remote_record(said_verdict, f"{name * 4}", said, remote)
        (build / "land-1.gate.md").write_text(text, encoding="utf-8", newline="\n")
    state = _bisect_state(["a", "b", "c"], [])
    for name in trees:
        state["changes"][name]["stacked"] = f"{name * 4}1234"
    step = factory.train._named_gate(tmp_path, {}, state, trees)
    assert (step["next"], step["change"]) == ("eject", "b"), (step, state["gates"])
    assert "the gate failed on the stack up to b by bisect_check (exit 1)" in step["reason"], step
    assert factory.train._tip_red(state)["change"] == "c"


def _gate_entry(change: str, verdict: str, attempt: int = 1, **more) -> dict:
    """A train state's gate entry on change `change`'s stacked commit, `s-<change>` unless `more`
    names its `commit`."""
    entry = {"change": change, "commit": f"s-{change}", "attempt": attempt, "verdict": verdict,
             "exit": "0" if verdict == "PASS" else "1", "prefix": 0,
             "file": f"{change}/build/land-1.gate.md", "scope": "full", "command": "true",
             "reused": None, "bisects": None}  # fmt: skip
    return entry | more


def _bisected(red: str, attempt: int = 1) -> dict:
    """What a bisect entry told of `red`'s attempt carries."""
    return {"scope": "bisect", "bisects": f"{red}/build/land-1.gate.md attempt {attempt}"}


def _bisect_state(names: list[str], gates: list[dict], **changes: dict) -> dict:
    """A train over `names`, each stacked at `s-<name>` with no worktree but what `changes` gives
    it, holding `gates`."""
    return {
        "base": "main", "base_tip": "t", "order": names, "gates": gates, "ejections": [],
        "changes": {n: {"stacked": f"s-{n}", "on": "x"} | changes.get(n, {}) for n in names},
    }  # fmt: skip


@pytest.fixture
def _commands(monkeypatch):
    """The base branch's commands as a dict the test fills, the train's records read as none: a
    train state alone decides the step."""
    commands = {"check": "true"}
    monkeypatch.setattr(factory, "_base_command", lambda root, base, key: commands.get(key))
    monkeypatch.setattr(factory.train, "_read_gates", lambda main, state, trees: [])
    return commands


@pytest.mark.portable
def test_a_bisect_pass_at_the_new_tip_never_settles_it(tmp_path, _commands) -> None:
    """564 R7 (a): the last change was at fault and is ejected; the new tip's stacked commit holds
    the bisect PASS that found it: the next step is `gate` at the tip, run by `check`."""
    _commands["bisect_check"] = "narrow"
    gates = [_gate_entry("c", "FAIL"), _gate_entry("b", "PASS", **_bisected("c"))]
    state = _bisect_state(["a", "b", "c"], gates, c={"ejected": True})
    trees = dict.fromkeys("abc", tmp_path)
    step = factory.train._train_gate(tmp_path, {}, state, trees)
    assert step == {"next": "gate", "change": "b", "prefix": 2, "of": 2}, step
    assert factory.train.bisect_for(tmp_path, state, "b") is None, "a tip runs check"


def _tip_record(tmp_path: Path, name: str = "c") -> Path:
    """The tip's worktree, holding its red gate record."""
    tree = tmp_path / "tip"
    record = tree / ".sdlc" / "work" / name / "build" / "land-1.gate.md"
    record.parent.mkdir(parents=True)
    record.write_text("GATE: FAIL\n", encoding="utf-8", newline="\n")
    return tree


@pytest.mark.portable
def test_a_bisect_pass_bound_to_an_old_red_is_bisected_again(tmp_path, _commands) -> None:
    """564 R7 (b): change b was ejected by a bisect; the tip, restacked, is red again by `check`.
    The bisect PASS at prefix 1, told of the tip's first red, is no verdict now: prefix 1 is
    gated again, by `bisect_check` told the new red, never read green to eject the tip."""
    _commands["bisect_check"] = "narrow"
    tip = _tip_record(tmp_path)
    gates = [
        _gate_entry("c", "FAIL"),
        _gate_entry("a", "PASS", **_bisected("c")),
        _gate_entry("b", "FAIL", **_bisected("c")),
        _gate_entry("c", "FAIL", 2, commit="s-c2"),
    ]
    state = _bisect_state(["a", "b", "c"], gates, b={"ejected": True},
                          c={"stacked": "s-c2", "worktree": str(tip)})  # fmt: skip
    trees = {"a": tmp_path, "b": tmp_path, "c": tip}
    step = factory.train._train_gate(tmp_path, {}, state, trees)
    assert (step["next"], step["change"], step["prefix"]) == ("gate", "a", 1), step
    assert step["bisect"] == "narrow"
    command, env, said = factory.train.bisect_for(tmp_path, state, "a")
    assert said == "c/build/land-1.gate.md attempt 2", "told the red as it is now"
    assert env["SDLC_RED_ATTEMPT"] == "2"


@pytest.mark.portable
def test_a_bisect_red_next_to_a_green_ejects_the_change_at_fault(tmp_path, _commands) -> None:
    """564 R8: a bisect red at prefix 2 above a bisect green at prefix 1 ejects change b, with
    no full gate at prefix 2 first, its reason naming `bisect_check`; a `check` red says no such
    thing."""
    _commands["bisect_check"] = "narrow"
    gates = [
        _gate_entry("c", "FAIL"),
        _gate_entry("a", "PASS", **_bisected("c")),
        _gate_entry("b", "FAIL", **_bisected("c")),
    ]
    state = _bisect_state(["a", "b", "c"], gates)
    step = factory.train._named_gate(tmp_path, {}, state, {})
    assert (step["next"], step["change"]) == ("eject", "b"), step
    assert "the gate failed on the stack up to b by bisect_check (exit 1)" in step["reason"], step
    gates[2] = _gate_entry("b", "FAIL")
    step = factory.train._named_gate(tmp_path, {}, state, {})
    assert step["next"] == "eject" and "bisect_check" not in step["reason"], step


@pytest.mark.portable
def test_bisect_for_names_the_tip_red_only_when_every_condition_holds(tmp_path, _commands) -> None:
    """564 R3, R4: `bisect_for()` gives the base branch's `bisect_check`, the absolute path of the
    tip's red record and its attempt, and the `Bisects:` line, only at a live prefix below a red
    tip whose record is there; unset, at the tip, with a green tip, a bisect the newest at the
    tip, or the record gone, None, and the prefix runs `check`."""
    tip = _tip_record(tmp_path)
    gates = [_gate_entry("c", "FAIL", 3)]
    state = _bisect_state(["a", "b", "c"], gates, c={"worktree": str(tip)})
    assert factory.train.bisect_for(tmp_path, state, "a") is None, "the key unset"
    _commands["bisect_check"] = "narrow"
    command, env, said = factory.train.bisect_for(tmp_path, state, "b")
    record = tip / ".sdlc" / "work" / "c" / "build" / "land-1.gate.md"
    assert command == "narrow" and said == "c/build/land-1.gate.md attempt 3"
    assert env == {"SDLC_RED_GATE": str(record.absolute()), "SDLC_RED_ATTEMPT": "3"}
    assert Path(env["SDLC_RED_GATE"]).is_absolute()
    assert factory.train.bisect_for(tmp_path, state, "c") is None, "never at the tip"
    gates.append(_gate_entry("c", "PASS", 4, **_bisected("c", 3)))
    assert factory.train.bisect_for(tmp_path, state, "a") is not None, "a bisect isn't the red"
    gates.append(_gate_entry("c", "PASS", 5))
    assert factory.train.bisect_for(tmp_path, state, "a") is None, "a green tip"
    gates.pop()
    record.unlink()
    assert factory.train.bisect_for(tmp_path, state, "a") is None, "its record gone"


@pytest.mark.portable
def test_bisect_remote_alone_bisects_nothing(tmp_path, _commands) -> None:
    """572 R6: `bisect_remote` stands in for `bisect_check` only: with `bisect_check` unset, a
    prefix below a red tip is no bisect (`bisect_for()` None), so its gate runs `check`."""
    tip = _tip_record(tmp_path)
    state = _bisect_state(["a", "b", "c"], [_gate_entry("c", "FAIL")], c={"worktree": str(tip)})
    _commands["bisect_remote"] = "remote"
    assert factory.train.bisect_for(tmp_path, state, "a") is None
    _commands["bisect_check"] = "narrow"
    assert factory.train.bisect_for(tmp_path, state, "a")[0] == "narrow", "the local command"


@pytest.mark.portable
def test_without_bisect_check_every_prefix_runs_check(tmp_path, _commands) -> None:
    """564 R4: with the base branch naming no `bisect_check`, a bisected prefix's step names no
    `bisect`, and a bisect entry left in the state is no verdict at the tip."""
    tip = _tip_record(tmp_path)
    state = _bisect_state(["a", "b", "c"], [_gate_entry("c", "FAIL")], c={"worktree": str(tip)})
    trees = {"a": tmp_path, "b": tmp_path, "c": tip}
    step = factory.train._train_gate(tmp_path, {}, state, trees)
    assert step == {"next": "gate", "change": "a", "prefix": 1, "of": 3, "green": 0, "red": 3}
    state["gates"] = [_gate_entry("c", "PASS", **_bisected("c"))]
    step = factory.train._named_gate(tmp_path, {}, state, trees)
    assert (step["next"], step["prefix"]) == ("gate", 3), "a bisect pass never settles a tip"


@pytest.mark.portable
def test_a_bisect_pass_is_no_tip_gate_line() -> None:
    """564 R9: `runs/land-train.md` names no `TIP GATE:` from a bisect's pass; it lists the gate
    among those the change took part in, and a `check` pass is still the tip's line."""
    state = _bisect_state(["a", "b"], [])
    bisect = _gate_entry("a", "PASS", **_bisected("b"))
    text = factory.train.train_record(state, "a", [bisect])
    assert "TIP GATE:" not in text and "GATE: 0 PASS s-a" in text, text
    full = _gate_entry("b", "PASS", commit="s-b")
    text = factory.train.train_record(state, "a", [bisect, full])
    assert "TIP GATE: PASS s-b b/build/land-1.gate.md" in text, text
    assert factory.train.covers(full) and not factory.train.covers(bisect)


@pytest.mark.portable
def test_train_run_says_a_gate_was_reused(tmp_path, capsys, monkeypatch) -> None:
    """484 R6: a reading that reused a round gate has the loop say so on its output, naming the
    round it came from and the change, and its exit JSON lists it in `gates_reused`."""
    _answers(monkeypatch, [{}])
    reused = {"change": "002-bb", "from": "round-2", "attempt": 1, "tree": "0" * 16, "ran": None}
    readings = iter([_step("close", gate_reused=reused), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    said = capsys.readouterr()
    assert code == 0 and "train: gate reused from round-2 on 002-bb" in said.err, said.err
    assert json.loads(said.out)["gates_reused"] == [reused]
    readings = iter([_step("close"), {"next": "done"}])
    capsys.readouterr()
    factory.train._run_loop(tmp_path)
    said = capsys.readouterr()
    assert "gate reused" not in said.err and json.loads(said.out)["gates_reused"] == []


# ---------------------------------------------------------------- a train of one is gated (217)


def _fresh_before_begin(root: Path, tree: Path) -> None:
    """The base moves and the change's branch is brought onto it before the train begins, as
    `factory.py fresh` leaves it: nothing of the change committed yet, so a fast-forward."""
    _move(root, 1)
    _git(tree, "merge", "-q", "--ff-only", "main")


@needs_uv
@pytest.mark.parametrize("moved", [False, True], ids=["still", "rebased"])
def test_a_train_of_one_is_gated_at_its_tip(tmp_path, capsys, moved) -> None:
    """217 R1: a one-change train whose stacked commit is its pre-train commit reads `gate`
    (prefix 1 of 1) before it ever reads `close`: never touched since its build, or brought onto
    a base that moved before `--begin`."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    if moved:
        _fresh_before_begin(root, tree)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o["next"] in ("gate", "close"))
    last = readings[-1]
    assert (last["next"], last["change"]) == ("gate", tree.name), [r["next"] for r in readings]
    assert (last["prefix"], last["of"]) == (1, 1), last
    stacked = last["changes"][tree.name]
    assert stacked["stacked"] == stacked["pre"], "it never moved in the train"


FORBIDDEN = "! git ls-files | grep -qx forbidden.txt"


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_a_train_of_one_whose_commit_fails_the_check_is_ejected(
    tmp_path, capsys, monkeypatch
) -> None:
    """217 R2: a check that reads `git ls-files` passes on the build's uncommitted tree, where the
    change's new file is untracked, and fails once `land` commits it. `train --run` ejects the
    change with cause `gate`, the base branch's tip unmoved and nothing closed; the change's
    branch stays at its landing commit, the red gate file and its ejection row amended in."""
    root = _repo(tmp_path, check=FORBIDDEN)
    tree = _ready(root, "aa", {"forbidden.txt": "the change\n"})
    code, out = _run(capsys, factory.cmd_gate, tree, "001")
    assert (code, out["verdict"]) == (0, "PASS"), "the build's gate never sees an untracked file"
    base = _git(root, "rev-parse", "main")
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done"), out["landed"]) == (0, True, []), out
    [ejected] = out["ejected"]
    assert (ejected["change"], ejected["cause"]) == (tree.name, "gate"), ejected
    assert f"{tree.name}/build/land-1.gate.md" in ejected["reason"], ejected
    assert "exit 1" in ejected["reason"], ejected
    assert _git(root, "rev-parse", "main") == base, "the base branch never moved"
    assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
    assert out["undos"] == [{"change": tree.name, "undo": None}], out["undos"]
    assert _git(tree, "status", "--porcelain") == "", "its records are in its commit"
    assert _git(tree, "rev-parse", "HEAD^") == base, "still its landing commit, on its old base"
    assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
    rel = f".sdlc/work/{tree.name}"
    assert _git(tree, "show", f"HEAD:{rel}/build/land-1.gate.md").startswith("GATE: FAIL")
    rows = [
        json.loads(x) for x in _git(tree, "show", f"HEAD:{rel}/runs/ejections.jsonl").splitlines()
    ]
    assert [r["cause"] for r in rows] == ["gate"], rows


@needs_uv
def test_a_green_train_of_one_records_its_tip_gate(tmp_path, capsys, monkeypatch) -> None:
    """217 R3: a one-change `train --run` on a base whose check passes ends `done` with one gate,
    `ungated` null, and the change's own commit holds `build/land-1.gate.md` (PASS) and a
    `TIP GATE: PASS` line in `runs/land-train.md`."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done"), out["landed"]) == (0, True, [tree.name]), out
    assert (out["gates"], out["ungated"]) == (1, None), out
    assert f"train: gate {tree.name}" in err, err
    own = _closes(root)[tree.name]
    rel = f".sdlc/work/{tree.name}"
    assert _git(root, "show", f"{own}:{rel}/build/land-1.gate.md").startswith("GATE: PASS")
    record = _git(root, "show", f"{own}:{rel}/runs/land-train.md").splitlines()
    assert any(ln.startswith("TIP GATE: PASS ") for ln in record), record


@needs_uv
def test_a_landing_with_no_check_says_it_ran_no_gate(tmp_path, capsys, monkeypatch) -> None:
    """217 R6: on a base branch with no `[commands] check`, a one-change landing ends `done` with
    no gate, and `ungated` says so and why; a reading says the same while it runs."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    code, reading = _run(capsys, factory.train.cmd_train, root)
    why = "main's .sdlc/config.toml names no [commands] check"
    assert reading["ungated"] == why, reading
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done"), out["landed"]) == (0, True, [tree.name]), out
    assert (out["gates"], out["ungated"]) == (0, why), out
    assert _gate_field(root, tree.name) == "none", "484 R11"


@pytest.mark.portable
def test_the_loop_reports_released_holds(tmp_path, capsys, monkeypatch) -> None:
    """303 R8: the loop's exit JSON carries `released`, every hold the closes it ran released, as
    each `land --close` gave it; none when it closed nothing."""
    released = [{"change": "003-held", "approves": "build", "starts": True, "why": []},
                {"change": "004-plain", "approves": None}]  # fmt: skip
    result = {"out": {"done": ["merge"], "released": released}}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 0 and out["done"], out
    assert ran[0][0][0] == ["land", "002-bb", "--close"], ran
    assert out["released"] == released, out
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"))
    assert code == 0 and out["released"] == [], out

    # Two closes, each releasing its own: the exit carries both.
    first = {"change": "005-first", "approves": None}
    ran = _answers(monkeypatch, [{"out": {"done": ["merge"], "released": [first]}},
                                 {"out": {"done": ["merge"], "released": released}}])  # fmt: skip
    readings = iter([_step("close"), _step("close", change="003-cc"), {"next": "done"}])
    monkeypatch.setattr(factory.train, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    capsys.readouterr()
    code = factory.train._run_loop(tmp_path)
    out = json.loads(capsys.readouterr().out)
    assert code == 0 and len(ran) == 2, (out, ran)
    assert sorted(r["change"] for r in out["released"]) == [
        "003-held", "004-plain", "005-first"], out["released"]  # fmt: skip


# ---------------------------------------------------------------- one reading asks git once (310)

# The git calls the plain readings of a driven train of three start, at most: under half the 743
# the same readings started before the memo (310 R2, notes.md's `## Gate time`). 329 on the base
# branch before 407, 242 with its cuts (407's notes.md, `## Reading profile (after)`), the bound
# that plus 5%.
READING_GIT_BOUND = 255


def _counted_readings(monkeypatch, calls: list) -> list[tuple[int, int]]:
    """Each plain reading's stretch of `calls` (`git_calls()`), as `(start, end)`: `cmd_train`
    wrapped where the driver reaches it, its steps (`--eject`, `--stop`) left out."""
    spans: list[tuple[int, int]] = []
    real = factory.train.cmd_train

    def reading(root, **kwargs):
        if kwargs:
            return real(root, **kwargs)
        start = len(calls)
        try:
            return real(root)
        finally:
            spans.append((start, len(calls)))

    monkeypatch.setattr(factory.train, "cmd_train", reading)
    return spans


@needs_uv
def test_the_memo_changes_no_reading(tmp_path, capsys, monkeypatch) -> None:
    """310 R3: through a train that stacks, gates, bisects and ejects, each reading taken with the
    memo off and again with it on, the state file and every `runs/land-step.md` put back between
    the two, prints the same JSON."""
    root, trees = _three(tmp_path, check="test ! -f bb.txt")
    _begin(root, capsys)
    real, memo = factory.train.cmd_train, factory.git_memo
    state = _state_file(root)
    steps = [_folder(t) / factory.run_records.LAND_STEP for t in trees]
    compared: list[str] = []

    def both(root_, **kwargs):
        if kwargs:
            return real(root_, **kwargs)
        kept = {p: p.read_bytes() if p.exists() else None for p in [state, *steps]}
        monkeypatch.setattr(factory, "git_memo", contextlib.nullcontext)
        capsys.readouterr()
        real(root_)
        off = capsys.readouterr().out
        for p, data in kept.items():
            if data is None:
                p.unlink(missing_ok=True)
            else:
                p.write_bytes(data)
        monkeypatch.setattr(factory, "git_memo", memo)
        code = real(root_)
        on = capsys.readouterr().out
        assert json.loads(off) == json.loads(on), (off, on)
        compared.append(json.loads(on)["next"])
        print(on, end="")
        return code

    monkeypatch.setattr(factory.train, "cmd_train", both)
    drive_train(factory, root, capsys, until=lambda o: bool(o.get("ejected")))
    assert {"stack", "gate", "eject"} <= set(compared), compared
    assert compared.count("gate") >= 3, f"a tip gate, then a bisected prefix or two: {compared}"


def _a_landed_change(tmp_path: Path) -> tuple[Path, Path]:
    """A repo with one change committed as its landing commits it (`Sdlc-Landed:`, its intent
    shipped) and a train over it under way, its state written as `train --begin` writes it: git
    and the scripts in process alone, no `uv`. Returns the main checkout and the worktree."""
    root = _plain_repo(tmp_path)
    tree, folder = _shipped(root, "reopen")
    _git(tree, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "--amend", "-q", "-m",
         f"ship {tree.name}\n\n{factory.run_records.LANDED}: by=auto")  # fmt: skip
    tip = _git(root, "rev-parse", "main")
    mine = {"worktree": str(tree), "pre": None, "on": None, "stacked": None, "stacking": None,
            "landed": None, "ejected": None, "failed": None, "fault": None,
            "rounds_before": 0, "checks_sha": None, "checks": []}  # fmt: skip
    factory.train.write_train(root, {
        "base": "main", "by": "auto", "order": [tree.name], "changes": {tree.name: mine},
        "base_tip": tip, "expected": tip, "moves": 0, "register_moves": 0, "gates": [],
        "ejections": [], "began": factory._utc_now(),
    })  # fmt: skip
    return root, tree


@pytest.mark.portable
def test_the_memo_lives_for_one_reading(tmp_path, capsys, monkeypatch) -> None:
    """310 R4: nothing outlives a reading. A fix amended into the change between two readings is
    the second's `stacked` tip, and once a reading returns the memo is gone, so a `_git` call
    runs git again."""
    root, tree = _a_landed_change(tmp_path)
    code, first = _run(capsys, factory.train.cmd_train, root)
    assert (code, first["next"]) == (0, "close"), first
    assert factory._GIT_MEMO is None, "the memo outlived its reading"
    (tree / f"{tree.name}.txt").write_text("the change, fixed\n", encoding="utf-8")
    _git(tree, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-a", "--amend",
         "--no-edit")  # fmt: skip
    fixed = _git(tree, "rev-parse", "HEAD")
    assert fixed != first["changes"][tree.name]["stacked"]
    code, second = _run(capsys, factory.train.cmd_train, root)
    assert second["changes"][tree.name]["stacked"] == fixed, second
    calls = git_calls(monkeypatch)
    for _ in range(2):
        assert factory._git(tree, "rev-parse", f"refs/heads/{tree.name}") == fixed
    assert len(calls) == 2, f"each call outside a reading runs git: {calls}"


@pytest.mark.portable
def test_a_git_write_empties_the_memo(tmp_path, monkeypatch) -> None:
    """310 R5: inside one scope a branch tip is read once; a commit made through `_git` (a
    command the memo doesn't know as a read) empties it, so the next read is git's new tip."""
    root = _plain_repo(tmp_path)
    calls = git_calls(monkeypatch)
    with factory.git_memo():
        old = factory._git(root, "rev-parse", "refs/heads/main")
        assert factory._git(root, "rev-parse", "refs/heads/main") == old
        assert len(calls) == 1, f"the second read is the memo's: {calls}"
        assert factory._git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit",
                            "--allow-empty", "-q", "-m", "moved") is not None  # fmt: skip
        new = factory._git(root, "rev-parse", "refs/heads/main")
    assert new and new != old, "the read after the write was the memo's"
    assert new == _git(root, "rev-parse", "main")


@pytest.mark.portable
def test_the_memo_keeps_git_z_unstripped(tmp_path, monkeypatch) -> None:
    """310 R6, 246: `_git()` and `_git_z()` are kept under keys of their own, so a listing whose
    first path starts with a space keeps it, read through `_git_z()` after `_git()` asked the
    same, and again from the memo."""
    root = _plain_repo(tmp_path)
    old = _git(root, "rev-parse", "HEAD")
    (root / " lead.txt").write_text("x\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "lead")
    args = ("diff", "--name-only", "-z", old, "HEAD")
    calls = git_calls(monkeypatch)
    with factory.git_memo():
        assert factory._git(root, *args) == "lead.txt\0", "`_git()` strips, as ever"
        assert factory._git_z(root, *args) == [" lead.txt"]
        assert factory._git_z(root, *args) == [" lead.txt"]
    assert len(calls) == 2, f"one call a kind, the second `_git_z()` the memo's: {calls}"


@pytest.mark.portable
def test_the_memo_never_keeps_a_working_tree_or_index_read(tmp_path) -> None:
    """310: inside one open memo, `status`, `ls-files`, a one-revision `diff`, and `show`,
    `rev-parse` and `cat-file` of an index path (`:<path>`) are asked of git each time: the tree
    and the index changed with the test's own git, never through `factory._git()` (which would
    empty the memo), each is read anew."""
    root = _plain_repo(tmp_path)
    reads = [
        ("status", "--porcelain"),
        ("ls-files",),
        ("diff", "--name-only", "HEAD"),
        ("show", ":.gitignore"),
        ("rev-parse", ":.gitignore"),
        ("cat-file", "blob", ":.gitignore"),
    ]
    with factory.git_memo():
        before = [factory._git(root, *args) for args in reads]
        (root / ".gitignore").write_text(".claude/worktrees/\nbuild/\n", encoding="utf-8")
        (root / "new.txt").write_text("new\n", encoding="utf-8")
        _git(root, "add", ".gitignore", "new.txt")
        after = [factory._git(root, *args) for args in reads]
    for args, old, new in zip(reads, before, after, strict=True):
        assert old != new, f"{' '.join(args)} was the memo's answer: {new!r}"


@needs_uv
def test_a_run_of_sdlc_empties_the_memo(tmp_path) -> None:
    """310: `_sdlc()` empties an open memo before it runs `sdlc.py`, which may move a ref: a tip
    moved outside `factory._git()` is read anew after it."""
    root = _plain_repo(tmp_path)
    with factory.git_memo():
        old = factory._git(root, "rev-parse", "refs/heads/main")
        _git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "--allow-empty", "-q",
             "-m", "moved")  # fmt: skip
        assert factory._git(root, "rev-parse", "refs/heads/main") == old, "the memo's, as yet"
        factory._sdlc(["config"], root)
        new = factory._git(root, "rev-parse", "refs/heads/main")
    assert new == _git(root, "rev-parse", "main") != old


# ------------------------------------------------- each landing step asks git once (326)


def _read_through_memo(root: Path, ref: str) -> str | None:
    """`ref` read twice through `factory._git()` under the open memo: the second is the memo's."""
    first = factory._git(root, "rev-parse", ref)
    assert factory._git(root, "rev-parse", ref) == first
    return first


@pytest.mark.portable
def test_the_landings_git_writes_empty_the_memo(tmp_path) -> None:
    """326 R1: each kind of git write the landing makes (its commit, `rebase --onto`, `rebase
    --continue`, `reset --keep`), run through `landing._git_run()` under an open memo, empties
    it: the ref it moved, read through `factory._git()` before, is git's new value after."""
    root = _plain_repo(tmp_path)
    run = factory.landing._git_run
    editor = {**os.environ, "GIT_EDITOR": "true"}
    with factory.git_memo():
        # The landing's commit.
        (root / "a.txt").write_text("one\n", encoding="utf-8", newline="\n")
        _git(root, "add", "a.txt")
        old = _read_through_memo(root, "HEAD")
        done = run(root, ["commit", "-q", "-F", "-"], input="the commit\n")
        assert done.returncode == 0, done.stderr
        assert factory._git(root, "rev-parse", "HEAD") == _git(root, "rev-parse", "HEAD") != old
        # `reset --keep` back to where it was.
        moved = _read_through_memo(root, "HEAD")
        assert run(root, ["reset", "-q", "--keep", old]).returncode == 0
        assert factory._git(root, "rev-parse", "HEAD") == old != moved
        # `rebase --onto` a side branch: `a.txt` written one way on main, another on `side`.
        _git(root, "checkout", "-q", "-b", "side")
        (root / "a.txt").write_text("side\n", encoding="utf-8", newline="\n")
        _git(root, "add", "a.txt")
        _git(root, "commit", "-q", "-m", "side")
        _git(root, "checkout", "-q", "main")
        (root / "b.txt").write_text("b\n", encoding="utf-8", newline="\n")
        _git(root, "add", "b.txt")
        _git(root, "commit", "-q", "-m", "main moves")
        _git(root, "checkout", "-q", "side")
        before = _read_through_memo(root, "HEAD")
        done = run(root, ["rebase", "-q", "--onto", "main", old], env=editor)
        assert done.returncode == 0, done.stderr
        assert factory._git(root, "rev-parse", "HEAD") == _git(root, "rev-parse", "HEAD") != before
        # `rebase --continue` past a conflict the test's own git resolved.
        _git(root, "checkout", "-q", "main")
        (root / "a.txt").write_text("main\n", encoding="utf-8", newline="\n")
        _git(root, "add", "a.txt")
        _git(root, "commit", "-q", "-m", "main edits a")
        _git(root, "checkout", "-q", "side")
        base = _git(root, "merge-base", "side", "main")
        assert run(root, ["rebase", "-q", "--onto", "main", base], env=editor).returncode != 0
        stopped = _read_through_memo(root, "HEAD")
        (root / "a.txt").write_text("both\n", encoding="utf-8", newline="\n")
        _git(root, "add", "a.txt")
        done = run(root, ["rebase", "--continue"], env=editor)
        assert done.returncode == 0, done.stderr
        assert factory._git(root, "rev-parse", "HEAD") == _git(root, "rev-parse", "HEAD") != stopped


@pytest.mark.portable
def test_landing_starts_git_only_through_its_runner() -> None:
    """326 R2: no call in `landing.py` starts git but `_git_run()`'s own: a `subprocess` call whose
    argv is a list starting with `"git"` anywhere else would read stale under a step's memo. But
    for `_git_env()`, the landing probe's pinned copy of `sdlc.py`'s (365 R12), which reads no
    memo and writes only a throwaway index under the temp dir (`_base_tree()`)."""
    import ast

    path = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
    tree = ast.parse(path.read_text(encoding="utf-8"))
    runners = [
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef) and n.name in ("_git_run", "_git_env")
    ]
    assert sorted(n.name for n in runners) == ["_git_env", "_git_run"]
    inside = {id(n) for runner in runners for n in ast.walk(runner)}
    found = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
            continue
        owner = node.func.value
        if not (isinstance(owner, ast.Name) and owner.id == "subprocess" and node.args):
            continue
        argv = node.args[0]
        first = argv.elts[0] if isinstance(argv, ast.List) and argv.elts else None
        if isinstance(first, ast.Constant) and first.value == "git" and id(node) not in inside:
            found.append(node.lineno)
    assert found == [], f"landing.py starts git outside _git_run() at lines {found}"
    # 500 R8: the train and the patch round start git only through `factory.landing._git_run()`.
    for name in ("train.py", "patch_round.py"):
        other = ast.parse((path.parent / name).read_text(encoding="utf-8"))
        starts = [
            node.lineno
            for node in ast.walk(other)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "subprocess"
            and node.args
            and isinstance(node.args[0], ast.List)
            and node.args[0].elts
            and isinstance(node.args[0].elts[0], ast.Constant)
            and node.args[0].elts[0].value == "git"
        ]
        assert starts == [], f"{name} starts git outside _git_run() at lines {starts}"


def _tag_steps(monkeypatch) -> tuple[list[tuple[str, bool]], list[bool]]:
    """`land`, `gate` (`gate --land` with `land`), `land --close` and `land-verdicts` wrapped where
    a step reaches them: each `factory.emit` made inside one as `(step, memo open)`; and each
    `factory.main()` call's return as whether no memo outlived it (385 R10)."""
    emitted: list[tuple[str, bool]] = []
    returned: list[bool] = []
    current: list[str] = []
    real_emit, real_main = factory.emit, factory.main

    def emit(out: dict, code: int = 0) -> int:
        if current:
            emitted.append((current[-1], factory._GIT_MEMO is not None))
        return real_emit(out, code)

    def wrap(owner, name: str, label) -> None:
        real = getattr(owner, name)

        def step(*args, **kwargs):
            current.append(label(args, kwargs))
            try:
                return real(*args, **kwargs)
            finally:
                current.pop()

        monkeypatch.setattr(owner, name, step)

    def main() -> int:
        try:
            return real_main()
        finally:
            returned.append(factory._GIT_MEMO is None)

    monkeypatch.setattr(factory, "emit", emit)
    monkeypatch.setattr(factory, "main", main)
    wrap(factory.landing, "cmd_land", lambda a, k: "land")
    wrap(factory.landing, "cmd_land_close", lambda a, k: "land --close")
    wrap(factory.landing, "cmd_land_verdicts", lambda a, k: "land-verdicts")
    gate = lambda a, k: "gate --land" if (a[2] if len(a) > 2 else k.get("land")) else "gate"  # noqa: E731
    wrap(factory, "cmd_gate", gate)
    return emitted, returned


@needs_uv
def test_each_landing_step_opens_one_memo_for_its_call(tmp_path, capsys, monkeypatch) -> None:
    """326 R3: `land`, `gate --land`, `land-verdicts` and `land --close` each emit with a memo
    open; and (388 R8) so does a build round's `gate`, called by itself, under its command's memo
    (`memo_call`), as every command now is. 385 R10: each step's memo is its
    command's, `main()`'s, so none outlives a `factory.main()` call. A train of one takes every
    one of those steps (339): driven to its close, `land-verdicts` run through `main()`, then
    `train --run`, its steps in process, each through `main()`."""
    root, trees = _three(tmp_path, check="true", n=1)
    fake_claude(tmp_path, monkeypatch)
    emitted, returned = _tag_steps(monkeypatch)
    code, out = _run(capsys, factory.cmd_gate, trees[0], "001")
    assert out.get("verdict") == "PASS", out
    _begin(root, capsys)
    first = drive_train(factory, root, capsys, strict=True, until=lambda o: o["next"] == "close")
    tree, num = Path(first[-1]["worktree"]), first[-1]["change"].split("-")[0]
    with monkeypatch.context() as m:
        m.setattr(sys, "argv", [str(SCRIPT), "land-verdicts", num])
        m.chdir(tree)
        assert factory.main() == 0
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    steps = {tag for tag, _ in emitted}
    assert steps == {"gate", "land", "gate --land", "land-verdicts", "land --close"}, emitted
    wrong = [(tag, open_) for tag, open_ in emitted if not open_]
    assert not wrong, f"a step emitted with the memo the wrong way: {wrong}"
    assert returned and all(returned), f"a memo outlived its main(): {returned}"


def test_a_hosts_check_empties_the_memo(tmp_path) -> None:
    """326 R4: `_run_check()` empties an open memo before the host's command runs, which may move
    a ref: a tip moved outside `factory._git()` is read anew after it."""
    root = _plain_repo(tmp_path)
    with factory.git_memo():
        old = _read_through_memo(root, "HEAD")
        _git(root, "commit", "--allow-empty", "-q", "-m", "moved")
        assert factory._git(root, "rev-parse", "HEAD") == old, "the memo's, as yet"
        assert factory._run_check(root, "true", True, 1).returncode == 0
        new = factory._git(root, "rev-parse", "HEAD")
    assert new == _git(root, "rev-parse", "HEAD") != old


@needs_uv
def test_a_landing_gate_keeps_nothing_across_its_slot_wait(tmp_path, capsys, monkeypatch) -> None:
    """326 R4: a landing's gate asks git anew once its slot is taken: no answer its memo held as it
    entered `machine_slots()` is still there when the host's check starts."""
    root, _ = _three(tmp_path, check="true")
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "gate")
    tree, num = Path(readings[-1]["worktree"]), readings[-1]["change"].split("-")[0]
    real_slot, real_check = factory.machine_pool.machine_slots, factory._run_check
    entered: list[dict] = []

    @contextlib.contextmanager
    def slot(*args, **kwargs):
        entered.append(dict(factory._GIT_MEMO or {}))
        with real_slot(*args, **kwargs) as held:
            yield held

    def check(*args, **kwargs):
        memo = factory._GIT_MEMO or {}
        stale = [key for key, kept in entered[-1].items() if memo.get(key) is kept]
        assert not stale, f"kept across the slot wait: {stale}"
        return real_check(*args, **kwargs)

    monkeypatch.setattr(factory.machine_pool, "machine_slots", slot)
    monkeypatch.setattr(factory, "_run_check", check)
    code, out = _run(capsys, factory.cmd_gate, tree, num, True)
    assert (code, out.get("verdict")) == (0, "PASS"), out
    assert entered and entered[0], "the step's memo held answers as it entered its slot"


def test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait(tmp_path, capsys, monkeypatch):
    """388 R4: a build round's gate called directly, now under its command's memo, holds answers
    as it enters its slot, and reads the base's tip moved while it waited anew: no answer kept as
    it entered is still there when the host's check starts, and the tip it reads then is git's."""
    root, trees = _three(tmp_path, check="true", n=1)
    real_slot, real_check = factory.machine_pool.machine_slots, factory._run_check
    entered: list[dict] = []
    tips: list[tuple[str, str | None]] = []

    @contextlib.contextmanager
    def slot(*args, **kwargs):
        entered.append(dict(factory._GIT_MEMO or {}))
        factory._git(root, "rev-parse", "main")  # kept, as the wait begins
        _git(root, "commit", "--allow-empty", "-q", "-m", "moved while the gate waited")
        with real_slot(*args, **kwargs) as held:
            yield held

    def check(*args, **kwargs):
        memo = factory._GIT_MEMO or {}
        stale = [key for key, kept in entered[-1].items() if memo.get(key) is kept]
        assert not stale, f"kept across the slot wait: {stale}"
        tips.append((_git(root, "rev-parse", "main"), factory._git(root, "rev-parse", "main")))
        return real_check(*args, **kwargs)

    monkeypatch.setattr(factory.machine_pool, "machine_slots", slot)
    monkeypatch.setattr(factory, "_run_check", check)
    code, out = _run(capsys, factory.cmd_gate, trees[0], "001")
    assert (code, out.get("verdict")) == (0, "PASS"), out
    assert entered and entered[0], "the command's memo held answers as it entered its slot"
    assert tips and tips[0][0] == tips[0][1], f"the memo's tip, not git's: {tips}"
    assert factory._GIT_MEMO is None, "the memo outlived its command"


# What R5 compares of every JSON a reading or a step prints.
COMPARED = ("next", "change", "state", "verdict", "refusals")

# Every git process a driven train of two starts, `train --begin` and every in-process step's and
# `sdlc.py` call's included (385 R11): 593 on the base branch before 385, 535 with it; 527 on the
# base branch before 388, measured with the bound set to 0, and 508 with every command function
# under its own memo (`memo_call`) and the base's `factory.toml` read once a commit (388 R9, its
# notes.md, `## Measurements`), the bound that plus 10% then. 512 on the base branch before 407,
# 468 with its cuts to the readings (407's notes.md, `## Bounds`), the bound that plus 10%.
# Counted on `test_the_step_memos_change_no_step`'s memo-on run since 416. 515 on the base branch
# before 558, at the bound; 532 with its reading of the base branch's `[register] backend`, one
# `show` a command (`base_config()`) and the factory's own where no other reader asked, the bound
# that exactly (558's notes.md). 531 on the stack before 598; 539 with its reading of the base
# branch's `round_check` and `round_remote` in every `load_config()` (the wide room), 533 once that
# reading is kept a commit a process (`_base_file()`) and shown with the argv the base's other
# readers give, the bound that exactly. 546 with the marshal's plan and its call on the red tip
# (596), each reply read and its checked record vouched, the bound that exactly. 547 with the
# put-back's one `git status` for the edits left outside the ejected change's folder (634). 494
# once each `sdlc.py` command asks git each question once (671), the bound that exactly.
TRAIN_GIT_BOUND = 494


@needs_uv
@pytest.mark.usefixtures("ejecting")
def test_the_step_memos_change_no_step(tmp_path, capsys, monkeypatch) -> None:
    """326 R5: a train that stacks, gates, bisects and ejects, driven to `done` once with
    `git_memo` stood out and once as shipped, in two scratch repos, prints the same readings and
    the same `state`, `verdict` and `refusals` from every step. Two changes take every one of
    those steps: the tip is red, `aa` alone is green, and `bb` is ejected (339).

    385 R11: the memo-on train of two, begun and driven to `done`, starts at most
    `TRAIN_GIT_BOUND` git processes, every in-process step's and `sdlc.py` call's counted."""
    real_emit, memo = factory.emit, factory.git_memo
    runs: dict[str, list] = {}
    calls: list = []
    for name, opened in (("off", contextlib.nullcontext), ("on", memo)):
        (tmp_path / name).mkdir()
        root, _ = _three(tmp_path / name, check="test ! -f bb.txt", n=2)
        if name == "on":
            calls = git_calls(monkeypatch, children=True)
        seen: list = []

        def emit(out: dict, code: int = 0, seen=seen, root=root) -> int:
            text = json.dumps({k: out.get(k) for k in COMPARED})
            for where in (str(root.resolve()), str(root)):
                text = text.replace(where, "<root>")
            seen.append(json.loads(text))
            return real_emit(out, code)

        monkeypatch.setattr(factory, "emit", emit)
        monkeypatch.setattr(factory, "git_memo", opened)
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys)
        assert readings[-1]["next"] == "done", readings[-1]
        assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
        runs[name] = seen
    assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    steps = [o for o in runs["on"] if o["state"] or o["verdict"] in ("PASS", "FAIL")]
    assert len(steps) >= 6, f"the steps printed too little to compare: {runs['on']}"
    assert runs["off"] == runs["on"]


# The git calls the steps a driven train of three takes (`land`, `gate --land`, `land --close`)
# start in this process, at most: measured at 149 with the step memos (326 R6, notes.md), and at
# 395 with `git_memo` stood out; 146 on the base branch before 388, 142 with every command's memo
# and the base's `factory.toml` read once a commit (388 R9, its notes.md), and 142 still with 407's
# cuts to the readings. Measured again at 156 on 2026-12-20 (487), on the base after 484 landed,
# whose calls had grown to meet the old bound exactly: the bound is that plus 10%, so the next
# change that adds a git call to a landing step has room.
STEP_GIT_BOUND = 171


# ---------------------------------------------------------------- a kept change at landing (311)


def _landed_alone(tmp_path: Path, line: str) -> tuple[Path, Path]:
    """A repo whose `HEAD` is a landing commit ending in `line`, and change `001-alone`'s folder."""
    tmp_path.mkdir(parents=True)
    root = _plain_repo(tmp_path)
    folder = root / ".sdlc" / "work" / "001-alone"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text("---\nid: 001\nstage: shipped\n---\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"Alone\n\nIt does.\n\nRefs #1\n{line}")
    return root, folder


def _train_of(root: Path, folder: Path, by: str, relanded: bool) -> None:
    state = {"by": by, "order": [folder.name], "base": "main",
             "changes": {folder.name: {"worktree": str(root), "relanded": relanded}}}  # fmt: skip
    factory.train.write_train(root, state)


def test_only_the_persons_train_records_a_relanded_landing_as_theirs(tmp_path) -> None:
    """311 D2: `_relanded_by_person()` rewrites `by=` alone, and only for a change already
    committed when a train the person began took it: never under an `auto` or `autopilot` train,
    nor for a change that train committed itself."""
    L = factory.landing
    for n, (by, relanded) in enumerate((("auto", True), ("autopilot", True), ("person", False))):
        root, folder = _landed_alone(tmp_path / str(n), "Sdlc-Landed: by=auto")
        _train_of(root, folder, by, relanded)
        before = _git(root, "log", "-1", "--format=%B")
        assert L._relanded_by_person(root, folder) is None
        assert _git(root, "log", "-1", "--format=%B") == before, (by, relanded)
    line = "Sdlc-Landed: by=autopilot impact=minor proposed=patch unreviewed=2"
    root, folder = _landed_alone(tmp_path / "person", line)
    _train_of(root, folder, "person", True)
    before = _git(root, "log", "-1", "--format=%B")
    assert L._relanded_by_person(root, folder) is None
    after = _git(root, "log", "-1", "--format=%B")
    assert after == before.replace("by=autopilot", "by=person"), after
    assert L._relanded_by_person(root, folder) is None
    assert _git(root, "log", "-1", "--format=%B") == after, "once"


@needs_uv
def test_a_relanded_close_never_commits_a_staged_stray(tmp_path, capsys) -> None:
    """311 D2: a file staged outside the change's folder before `land --close` of a relanded
    change stays out of its commit: the rewrite of `by=` amends the message alone, and close
    refuses the stray."""
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    _begin(root, capsys, "person", "001")
    assert factory.read_train(root)["changes"][tree.name]["relanded"] is True
    (tree / "stray.txt").write_text("unreviewed\n", encoding="utf-8")
    _git(tree, "add", "stray.txt")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 1, out
    assert "stray.txt" not in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert "stray.txt" not in _git(root, "ls-tree", "-r", "--name-only", "main").splitlines()


# ------------------------------------------------- a fix a train stored before 456 (R21)


@needs_uv
@pytest.mark.parametrize("how", ["stop", "eject"])
def test_a_train_holding_an_unmade_fix_stops_and_carries_it(tmp_path, capsys, how) -> None:
    """456 R21: a train state written before 456, holding a fix for change one the landing no
    longer makes, stops its reading as soon as one is stacked, naming the fix and the way on;
    `--stop`, or `--eject` of the change, still carries the fix in `runs/land-fix-carried`,
    vouched and amended into the change's commit, for a patch round to build."""
    root, trees = _three(tmp_path, check="true", n=2)
    one = trees[0].name
    (_folder(trees[0]) / "decisions.md").write_text(
        "# Decisions\n\n- [x] R1 (person, fix): say it louder\n", encoding="utf-8"
    )
    _begin(root, capsys, "person")
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["changes"][one]["fix"] = {"ask": "R1", "round": None, "done": False}
    path.write_text(json.dumps(state), encoding="utf-8")
    readings = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stop")
    said = f"{one} holds the fix R1 the landing no longer makes: train --stop, then " \
        "/sdlc-factory:build 001"  # fmt: skip
    assert readings[-1]["next"] == "stop" and readings[-1]["reason"] == said, readings[-1]
    assert not factory.read_train(root)["gates"], "no gate past it"
    if how == "stop":
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    else:
        factory.train._train_fail(trees[0], _folder(trees[0]), "a refusal for the test")
        code, out = _run(capsys, factory.train.cmd_train, root, eject=one)
    assert code == 0, out
    folder = _folder(trees[0])
    carried = folder / factory.train.LAND_FIX_CARRIED
    assert carried.read_text(encoding="utf-8") == "R1\n"
    assert factory.vouched(trees[0], folder, carried), "the ledger vouches for it"
    rel = carried.relative_to(trees[0]).as_posix()
    assert _git(trees[0], "show", f"HEAD:{rel}") == "R1", "amended in with the records"
    assert factory.landing.carried_fix(trees[0], folder) == {"ask": "R1", "words": "say it louder"}


# ---------------------------------------------------------------- the host's deploy (448)


@pytest.mark.portable
@pytest.mark.parametrize(
    ("deploy", "said"),
    [
        ({"state": "stopped", "exit": 77, "line": '{"run": "./admin.sh 2"}',
          "command": "make deploy 002", "tail": {"stdout": [], "stderr": []}},
         '002-bb landed, but its deploy stopped (exit 77): {"run": "./admin.sh 2"}'),
        ({"state": "stopped", "exit": None, "line": "timed out after 1800s",
          "command": "make deploy 002"},
         "002-bb landed, but its deploy stopped (timed out): timed out after 1800s"),
        ({"state": "stopped", "exit": None, "why": "didn't run: no such shell",
          "command": "make deploy 002"},
         "002-bb landed, but its deploy stopped (never ran: didn't run: no such shell)"),
        # A report from an older close still stops the train.
        ({"state": "failed", "exit": 4, "line": "it broke"},
         "002-bb landed, but its deploy stopped (exit 4): it broke"),
    ],
)  # fmt: skip
def test_train_run_stops_after_a_close_whose_deploy_stopped(
    tmp_path, capsys, monkeypatch, deploy, said
) -> None:
    """488 R13: a `land --close` whose `deploy.state` is anything but `done` stops the loop with
    the change landed; the reason names how it ended and its own last line, its way on is to do
    what its output says, `sdlc.py deployed`, then the landing again; and the exit JSON lists
    each close's deploy."""
    result = {"out": {"done": ["merge"], "deploy": deploy}}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 1 and len(ran) == 1, out
    stopped = out["stopped"]
    assert (stopped["next"], stopped["change"]) == ("close", "002-bb"), stopped
    assert stopped["reason"] == said, stopped
    assert stopped["way_on"] == (
        "do what its output says (sdlc.py status shows its last lines); then sdlc.py deployed "
        f"002; then {factory.train.RERUN}"
    ), stopped
    for word in ("fix", "by hand"):
        assert word not in stopped["way_on"], stopped
    assert out["deploys"] == [{"change": "002-bb", **deploy}]


WAITING = {"state": "waiting", "exit": 77, "line": "make: Error 77", "command": "make deploy 002",
           "tail": {"stdout": [], "stderr": ["make: Error 77"]},
           "person_command": "! make deploy -- 2"}  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(
    ("deploy", "said"),
    [
        (WAITING, "002-bb landed, but its deploy is waiting on you (exit 77): ! make deploy -- 2"),
        ({k: v for k, v in WAITING.items() if k != "person_command"},
         "002-bb landed, but its deploy is waiting on you (exit 77): make: Error 77"),
    ],
)  # fmt: skip
def test_train_run_stops_at_a_waiting_deploy(tmp_path, capsys, monkeypatch, deploy, said) -> None:
    """516 R9: a close whose deploy handed the rest to the person stops the loop, the change
    landed, as a stopped one does: the person's step is owed before the next change lands. Its
    reason says it waits on you, with the person's command, else its own line."""
    result = {"out": {"done": ["merge"], "deploy": deploy}}
    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 1 and len(ran) == 1, out
    stopped = out["stopped"]
    assert (stopped["next"], stopped["change"]) == ("close", "002-bb"), stopped
    assert stopped["reason"] == said, stopped
    assert out["deploys"] == [{"change": "002-bb", **deploy}]


@pytest.mark.portable
@pytest.mark.parametrize(
    "deploy",
    [
        WAITING,
        {k: v for k, v in WAITING.items() if k != "person_command"},
        {"state": "stopped", "exit": 77, "line": '{"run": "./admin.sh 2"}'},
        {"state": "stopped", "exit": None, "line": "timed out after 1800s"},
        {"state": "stopped", "exit": None, "why": "the push was refused"},
        {"state": "stopped", "exit": None, "why": "its close ended", "started": "t"},
        {"state": "stopped", "exit": 3},
    ],
)
def test_deploy_said_agrees_with_deploy_line(deploy) -> None:
    """516 R9: the train's words for how a deploy ended are `sdlc.py`'s `deploy_line()`'s, for a
    waiting deploy and a stopped one alike: the line opens with `<change>'s deploy ` and them."""
    line = sdlc.deploy_line("002-bb", deploy)
    assert line.startswith(f"002-bb's deploy {factory.train.deploy_said(deploy)}; "), line


@pytest.mark.portable
def test_a_refused_push_and_a_stopped_deploy_are_both_named(tmp_path, capsys, monkeypatch) -> None:
    """448 R13, 488 R13: with the push refused too, the stop names both, the push's way first."""
    deploy = {"state": "stopped", "exit": None, "command": "make deploy 002",
              "why": "the push was refused"}  # fmt: skip
    result = {"out": {"done": ["merge"], "push_failed": "rejected", "deploy": deploy}}
    code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    stopped = out["stopped"]
    assert code == 1 and stopped["reason"] == (
        "002-bb landed, but its push was refused and its deploy stopped (never ran: the push was "
        "refused)"
    ), stopped
    assert stopped["way_on"] == (
        "rejected; do what its output says (sdlc.py status shows its last lines); then sdlc.py "
        f"deployed 002; then {factory.train.RERUN}"
    ), stopped


@pytest.mark.portable
def test_a_ran_false_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    """488 R13: a close that ran no deploy (`ran: false`, no state) is no deploy stop."""
    why = "its record holds no deploy to run"
    deploy = {"command": "make deploy 002", "ran": False, "why": why}
    result = {"out": {"done": ["merge"], "deploy": deploy}}
    code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 0 and out["done"] is True, out


@pytest.mark.portable
def test_a_done_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    result = {"out": {"done": ["merge", "deploy"], "deploy": {"state": "done"}}}
    code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
    assert code == 0 and out["done"] is True, out
    assert out["deploys"] == [{"change": "002-bb", "state": "done"}]


def test_no_train_begins_in_pr_mode_with_a_prerequisite_unmet(tmp_path, capsys) -> None:
    """555 R2, retiring 527 R28's refusal: with `[git] land = "pr"` on the base branch, `train
    --begin` refuses before it writes its state while `sdlc.py pr-check` finds a prerequisite
    unmet, naming it with its way on."""
    root, _ = _three(tmp_path, n=1)
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(_config('[git]\nland = "pr"\n'), encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "land through a pull request")
    code, out = _run(capsys, factory.train.cmd_train, root, begin=["001"], by="auto")
    assert code == 1 and out["refusals"][0].startswith("pr-check: tracker is unmet"), out
    assert factory.read_train(root) is None


# ---------------------------------------------------------------- 581: the yes covers patch rounds

FIXED_REPORT = "Fixed.\n\n- FIXED: `bad.txt`\n\n## Evidence\n\n$ true\nexit: 0\n"


def _red_middle(tmp_path: Path) -> tuple[Path, list[Path]]:
    """Three ready changes, the middle one adding `bad.txt`, which the base branch's check
    refuses: a red tip the bisection lays on change 2."""
    root = _repo(tmp_path, "test ! -f bad.txt")
    trees = [
        _ready(root, "aa", {"aa.txt": "aa\n"}),
        _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
        _ready(root, "cc", {"cc.txt": "cc\n"}),
    ]
    return root, trees


def _fixing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that removes what the gate refuses, and says so."""
    (tree / "bad.txt").unlink(missing_ok=True)
    return FIXED_REPORT


def _named(r: dict) -> bool:
    return r["next"] in ("patch", "eject")


@needs_uv
def test_a_red_laid_on_a_change_patches_it_in_place(tmp_path, capsys) -> None:
    """581 R1: under a person's or an auto yes, the red the bisection lays on change 2 names
    `patch` for it, `cause` `gate` and the red's record, never `eject`: its branch stays at its
    stacked commit, no ejection is recorded, and once its round is done the batch lands whole,
    change 2 with its `Patched (patch-1):` paragraph and without what the gate refused."""
    root, trees = _red_middle(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys, until=_named)
    named = readings[-1]
    assert (named["next"], named["change"], named["cause"]) == ("patch", names[1], "gate"), named
    assert named["gate"]["file"].startswith(f"{names[1]}/build/land-1.gate.md"), named
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    assert state["ejections"] == [], "nothing put back"
    assert _git(trees[1], "rev-parse", "HEAD") == state["changes"][names[1]]["stacked"]
    readings += drive_train(factory, root, capsys, builder=_fixing)
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == names, last
    assert last["ejected"] == [], last
    own = _closes(root)
    message = _git(root, "log", "-1", "--format=%B", own[names[1]])
    assert "Patched (patch-1): " in message, message
    assert not (root / "bad.txt").exists() and (root / "bb.txt").exists()


def _saying_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that makes the kept change: `bb.txt` says more."""
    (tree / "bb.txt").write_text("bb, and more\n", encoding="utf-8")
    return "Said more in bb.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"


@needs_uv
def test_kept_lines_alone_patch_and_other_stops_eject(tmp_path, capsys) -> None:
    """581 R2: a landing round that stops only because its arbiter kept a change names `patch`
    for that change, the kept lines its direction (`land-<n>: <role>: <change>`), and the change
    lands once its round is done; a landing round that stops for anything else, here acceptance
    checks that fail as stacked, still ejects with `cause` `review`."""
    root, trees = _three(tmp_path, check="true")
    names = [t.name for t in trees]
    _begin(root, capsys, "auto")
    review, arbitrate = _keeping(names[1])
    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate, until=_named)
    named = readings[-1]
    assert (named["next"], named["change"], named["cause"]) == ("patch", names[1], "review"), named
    assert named["kept"] == ["land-1: behaviour: bb.txt:1: say more"], named
    readings += drive_train(
        factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more
    )
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == names and last["ejected"] == [], last
    assert _git(root, "show", "main:bb.txt") == "bb, and more"

    other = tmp_path / "other"
    other.mkdir()
    root, trees = _three(other, check="true", n=2)
    (_folder(trees[1]) / "checks.md").write_text(
        "# Checks\n\n> Acceptance checks.\n\n## No aa.txt\n\n```sh\ntest ! -f aa.txt\n```\n",
        encoding="utf-8",
    )
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys, until=_named)
    named = readings[-1]
    assert (named["next"], named["cause"]) == ("eject", "review"), named
    assert "acceptance checks failed" in named["reason"], named


@needs_uv
def test_autopilot_s_train_never_opens_a_round(tmp_path, capsys, monkeypatch) -> None:
    """581 R3: a train begun `--by autopilot` reads a red laid on a change as `eject` `cause`
    `gate`, and a landing round's kept lines as `eject` `cause` `review`, as before; `train
    --patch` refuses with `NO_PATCH_AUTOPILOT` and writes nothing; no round's ask appears."""
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    root, trees = _red_middle(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "autopilot")
    readings = drive_train(factory, root, capsys, until=_named)
    assert (readings[-1]["next"], readings[-1]["cause"]) == ("eject", "gate"), readings[-1]
    before = _state_file(root).read_bytes()
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    assert _state_file(root).read_bytes() == before, "nothing written"
    drive_train(factory, root, capsys)
    assert not list(_folder(trees[1]).glob("build/patch-*.ask.md"))

    other = tmp_path / "other"
    other.mkdir()
    root, trees = _three(other, check="true")
    _begin(root, capsys, "autopilot")
    review, arbitrate = _keeping(trees[1].name)
    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate, until=_named)
    assert (readings[-1]["next"], readings[-1]["cause"]) == ("eject", "review"), readings[-1]
    drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
    assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]


def _sensitive_bad(tmp_path: Path) -> tuple[Path, list[Path]]:
    """`_red_middle()`, its base branch naming `bad.txt` a sensitive path, so the terms the
    landing shows hold one: its own `[review]` list, in place of the light listing."""
    root = _repo(tmp_path, "test ! -f bad.txt", light=False)
    config = root / ".sdlc" / "config.toml"
    config.write_text(
        config.read_text(encoding="utf-8") + '\n[review]\nsensitive = ["bad.txt"]\n',
        encoding="utf-8",
    )
    _git(root, "commit", "-q", "-am", "bad.txt is sensitive")
    trees = [
        _ready(root, "aa", {"aa.txt": "aa\n"}),
        _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
    ]
    return root, trees


@needs_uv
def test_train_patch_opens_only_what_the_reading_names(tmp_path, capsys, monkeypatch) -> None:
    """581 R4: `train --patch` writes nothing until the reading names `patch` for the change, nor
    for another change; then it writes `build/patch-1.ask.md`, vouched, with `OPENED-BY: train
    <began>`, `CAUSE: gate`, the red's `GATE:` line, the terms as `TERMS:` lines and its
    `BASE-TREE:`; a second call refuses while the round is open, and the person's `patch` refuses
    a change the train holds."""
    root, trees = _sensitive_bad(tmp_path)
    names = [t.name for t in trees]
    folder = _folder(trees[1])
    began = _begin(root, capsys, "person")
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
    assert code == 1 and "names no patch round" in out["refusals"][0], out
    readings = drive_train(factory, root, capsys, until=_named)
    assert readings[-1]["next"] == "patch", readings[-1]
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[0])
    assert code == 1 and "names no patch round" in out["refusals"][0], out
    assert not list(folder.glob("build/patch-*"))
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
    assert code == 0 and out["round"] == 1, out
    ask = factory.patch_path(folder, 1, "ask")
    assert factory.vouched(trees[1], folder, ask)
    lines = ask.read_text(encoding="utf-8").splitlines()
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    assert lines[:2] == [f"OPENED-BY: train {state['began']}", "CAUSE: gate"], lines
    assert lines[2] == f"GATE: {names[1]}/build/land-1.gate.md attempt 1", "the tip's red"
    assert "TERMS: sensitive: bad.txt" in lines, lines
    assert any(line.startswith("BASE-TREE: ") for line in lines), lines
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
    assert code == 1, out
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's command
    code, out = _run(capsys, factory.patch_round.cmd_patch, trees[1], "002", None)
    assert code == 1 and "train" in out["refusals"][0], out
    assert began["by"] == "person"


@pytest.mark.portable
def test_a_train_round_gates_and_reviews_in_one_group(tmp_path) -> None:
    """581 R6: the loop's `patch-check` starts the round's gate and each reviewer it names in one
    group, so the landing waits on the longer of the two; with the gate already green on the build,
    the reviewers alone; R17: the step's commands are `RUN_STEPS`' own."""
    reading = {"next": "patch-check", "change": "002-bb", "worktree": str(tmp_path), "by": "auto",
               "round": 1, "roles": ["code", "test"], "gate": True}  # fmt: skip
    groups, stopped = factory.train._run_plan(tmp_path, reading)
    assert stopped is None and len(groups) == 1, groups
    assert [argv for argv, _ in groups[0]] == [
        ["gate", "002-bb", "--patch"],
        ["agent", "002-bb", "--task", "patch-review", "--role", "code"],
        ["agent", "002-bb", "--task", "patch-review", "--role", "test"],
    ]
    groups, _ = factory.train._run_plan(tmp_path, {**reading, "gate": False})
    assert [argv[0] for argv, _ in groups[0]] == ["agent", "agent"], groups


@needs_uv
def test_a_fix_after_a_red_round_gates_again(tmp_path, capsys) -> None:
    """581 R6: a round whose gate goes red sends the builder its record (`patch-fix`); the fix
    changes the build, so the next `patch-check` gates it afresh. A round opened for a red that
    builds no kept line names no reviewer (651 R7); a reply counting only for the build its
    session read is `test_a_train_round_is_reviewed_by_its_kept_roles`."""
    root, trees = _red_middle(tmp_path)
    calls: list[str] = []

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        calls.append(reading["next"])
        if reading["next"] == "patch-build":
            (tree / "bb.txt").write_text("bb, touched\n", encoding="utf-8")  # misses the cause
            return "Touched bb.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"
        return _fixing(tree, folder, k, reading)

    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys, builder=builder)
    assert readings[-1]["next"] == "done" and readings[-1]["ejected"] == [], readings[-1]
    steps = [r for r in readings if r["next"].startswith("patch-")]
    checks = [r for r in steps if r["next"] == "patch-check"]
    assert [r["next"] for r in steps[:4]] == ["patch-build", "patch-check", "patch-fix",
                                             "patch-check"], steps  # fmt: skip
    assert checks[0]["roles"] == checks[1]["roles"] == [], checks
    assert checks[1]["gate"] is True, "the fixed build gated afresh"
    assert calls == ["patch-build", "patch-fix"]


@needs_uv
def test_a_done_round_is_amended_then_the_stack_moves(tmp_path, capsys) -> None:
    """581 R9: while change 2's train round runs, or is done and not yet amended, every reading
    names change 2's round; `patch-end` amends it into the landing commit, change 3 restacks on
    the new commit next, and the tip's old red reads for no stacked commit: the new tip is gated
    afresh, green."""
    root, trees = _red_middle(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys, until=_named)
    before = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
    ending = drive_train(
        factory, root, capsys, builder=_fixing, until=lambda r: r["next"] == "patch-end"
    )
    # Its round recorded done but not yet amended in, as a loop killed between the two leaves it.
    code, done = _run(capsys, factory.patch_round.cmd_patch_verdicts, trees[1], "002", True)
    assert code == 0 and done["next"] == "done", done
    code, again = _run(capsys, factory.train.cmd_train, root)
    assert (again["next"], again["change"]) == ("patch-end", names[1]), again
    readings = ending[:-1] + drive_train(
        factory, root, capsys, builder=_fixing, until=lambda r: r["next"] == "stack"
    )
    steps = [r["next"] for r in readings]
    end = steps.index("patch-end")
    assert steps[: end + 1] == ["patch", "patch-build", "patch-check", "patch-end"], steps
    assert {r["change"] for r in readings[: end + 1]} == {names[1]}, readings
    assert (readings[end + 1]["next"], readings[end + 1]["change"]) == ("stack", names[2])
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    stacked = state["changes"][names[1]]["stacked"]
    assert stacked != before[names[1]]["stacked"], "the round amended into the landing commit"
    assert _git(trees[1], "rev-parse", "HEAD") == stacked
    assert "Patched (patch-1): " in _git(trees[1], "log", "-1", "--format=%B")
    readings = drive_train(factory, root, capsys, until=lambda r: r["next"] not in ("stack",))
    tip = readings[-1]
    assert (tip["next"], tip["change"]) == ("gate", names[2]), "the new tip gated afresh"
    assert _git(trees[2], "rev-parse", "HEAD~1") == stacked, "change 3 restacked on the patch"
    readings = drive_train(factory, root, capsys)
    assert readings[-1]["next"] == "done" and readings[-1]["ejected"] == [], readings[-1]


def _nothing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that finds nothing to fix, and changes nothing."""
    return "Found nothing to fix: the red didn't reproduce.\n\n## Evidence\n\n$ true\nexit: 0\n"


def _narrow(tmp_path: Path, check: str) -> Path:
    """A host whose base branch names `check` and a `round_check` that always passes, so a patch
    round's own gate is green and only the train's full check can find the red."""
    root = _repo(tmp_path, check)
    config = root / ".sdlc" / "config.toml"
    config.write_text(
        config.read_text(encoding="utf-8") + 'round_check = "true"\n', encoding="utf-8"
    )
    _git(root, "commit", "-q", "-am", "a narrow round check")
    return root


@needs_uv
def test_an_empty_gate_round_gates_again(tmp_path, capsys) -> None:
    """581 R10: a round opened for a red that ends `done` changing nothing outside the change
    folders gates the change's prefix once more before another round: a pass there (the red was
    flaky: here a flag outside the repo the builder sets) settles it and the batch lands; a red
    names the next round, which counts, and a second empty round halts the train, `eject` with
    `cause` `patch`."""
    flag = tmp_path / "flaky-passes"
    root = _narrow(tmp_path, f"test ! -f bad.txt || test -f {flag.as_posix()}")
    edits = (("aa", {"aa.txt": "aa\n"}), ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
             ("cc", {"cc.txt": "cc\n"}))  # fmt: skip
    names = [_ready(root, s, e).name for s, e in edits]

    def flaky(tree: Path, folder: Path, k: int, reading: dict) -> str:
        flag.write_text("", encoding="utf-8")
        return _nothing(tree, folder, k, reading)

    _begin(root, capsys, "person")
    readings = drive_train(factory, root, capsys, builder=flaky)
    steps = [(r["next"], r.get("change")) for r in readings]
    end = steps.index(("patch-end", names[1]))
    gates = [s for s in steps[end:] if s[0] == "gate"]
    assert gates[0] == ("gate", names[1]), steps  # its prefix, before the tip
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
    assert [s for s in steps if s[0] == "patch"] == [("patch", names[1])], "one round"

    other = tmp_path / "other"
    other.mkdir()
    root = _narrow(other, "test ! -f bad.txt")
    names = [_ready(root, s, e).name for s, e in (("aa", {"aa.txt": "aa\n"}),
             ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}))]  # fmt: skip
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_nothing, until=lambda r: r["next"] == "eject"
    )
    steps = [(r["next"], r.get("change")) for r in readings]
    ends = [i for i, s in enumerate(steps) if s == ("patch-end", names[1])]
    assert len(ends) == 2 and steps[ends[0] + 1] == ("gate", names[1]), steps
    last = readings[-1]
    assert (last["next"], last["change"], last["cause"]) == ("eject", names[1], "patch"), last
    assert "changed nothing for a red" in last["reason"], last
    tree = Path(last["worktree"])
    assert len(list(_folder(tree).glob("build/patch-*.ask.md"))) == 2


def _adding(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that adds a note each round and never reaches what the gate refuses."""
    (tree / f"note-{k}.txt").write_text(f"note {k}\n", encoding="utf-8")
    return f"Added note-{k}.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"


@needs_uv
def test_a_fourth_round_stops_the_train(tmp_path, capsys) -> None:
    """581 R11: three train rounds on a change that never fix its red (each changing something,
    gated green by a narrow round check) and the reading names `eject`, `cause` `patch`, its
    reason naming the change and its three rounds, before a fourth round's ask appears; the
    loop's plan halts there for the person rather than leave the change out itself."""
    root = _narrow(tmp_path, "test ! -f bad.txt")
    names = [_ready(root, s, e).name for s, e in (("aa", {"aa.txt": "aa\n"}),
             ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}))]  # fmt: skip
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_adding, until=lambda r: r["next"] == "eject"
    )
    last = readings[-1]
    assert (last["next"], last["change"], last["cause"]) == ("eject", names[1], "patch"), last
    assert "fourth patch round" in last["reason"], last
    assert "3 patch rounds in this train (patch-1, patch-2, patch-3)" in last["reason"], last
    tree = Path(last["worktree"])
    asks = sorted(p.name for p in _folder(tree).glob("build/patch-*.ask.md"))
    assert asks == ["patch-1.ask.md", "patch-2.ask.md", "patch-3.ask.md"], asks
    assert [r["next"] for r in readings].count("patch") == 3
    groups, stopped = factory.train._run_plan(root, last)
    assert groups is None and stopped["cause"] == "patch", (groups, stopped)
    assert stopped["way_on"].endswith(f"to leave 002 out and go on, or {factory.train.PUT_BACK}")


SAYS_FAIL = 'if test -f bad.txt; then echo "FAIL bad.txt"; exit 1; fi'


def _claiming(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that says it fixed what the gate printed, and didn't."""
    (tree / f"note-{k}.txt").write_text(f"note {k}\n", encoding="utf-8")
    return "Fixed it.\n\n- FIXED: `FAIL bad.txt`\n\n## Evidence\n\n$ true\nexit: 0\n"


def _undoing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder whose second round takes out the line its first added."""
    path = tree / "bb.txt"
    text = "bb\nalpha line\n" if k == 1 else "bb\n"
    path.write_text(text, encoding="utf-8")
    return f"Round {k}.\n\n## Evidence\n\n$ true\nexit: 0\n"


def _asking_again(folder: Path, k: int, role: str) -> None:
    """A patch round's reviewers: behaviour asks again for what the landing round kept."""
    asks = role == "behaviour"
    text = verdict(factory, role, "CHANGES", ("bb.txt:1: say more",)) if asks else None
    reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
    reply.write_text(text or verdict(factory, role), encoding="utf-8")


def _keeping_all(folder: Path, k: int, reviews: dict) -> None:
    """A patch round's arbiter that keeps every change asked."""
    lines = [f"- KEPT: {role}: {c}" for role, r in reviews.items() for c in r["changes"]
             if r["verdict"] == "CHANGES"]  # fmt: skip
    where = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
    where.write_text("\n".join(lines) + "\n", encoding="utf-8")


@needs_uv
def test_each_loop_stops_the_train(tmp_path, capsys) -> None:
    """581 R12: each loop the records show halts the train, `eject` `cause` `patch`, before
    another round opens, its reason naming the loop: (a) a red whose output holds what an earlier
    round's `- FIXED:` line said it fixed; (b) a train round's arbiter keeping a finding the
    landing round kept; (c) a round taking out a line an earlier round added."""
    ending = {"until": lambda r: r["next"] == "eject"}
    rows = []
    a = tmp_path / "a"
    a.mkdir()
    root = _narrow(a, SAYS_FAIL)
    for s, e in (("aa", {"aa.txt": "aa\n"}), ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})):
        _ready(root, s, e)
    _begin(root, capsys, "person")
    rows.append(drive_train(factory, root, capsys, builder=_claiming, **ending))

    b = tmp_path / "b"
    b.mkdir()
    root, trees = _three(b, check="true", n=2)
    _begin(root, capsys, "person")
    review, arbitrate = _keeping(trees[1].name)
    rows.append(drive_train(
        factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,
        patch_review=_asking_again, patch_arbitrate=_keeping_all, **ending,
    ))  # fmt: skip

    b2 = tmp_path / "b2"
    b2.mkdir()
    root, trees = _three(b2, check="true", n=2)
    _begin(root, capsys, "person")
    review, arbitrate = _keeping(trees[1].name)
    readings = drive_train(
        factory,
        root,
        capsys,
        review=review,
        arbitrate=arbitrate,
        builder=_saying_more,
        until=lambda r: r["next"] == "close",
    )
    # The base branch moves under the train: a fresh landing round keeps the same line again.
    (root / "base.txt").write_text("moved\n", encoding="utf-8")
    _git(root, "add", "base.txt")
    _git(root, "commit", "-q", "-m", "the base moves")
    rows.append(
        readings
        + drive_train(
            factory,
            root,
            capsys,
            review=review,
            arbitrate=arbitrate,
            builder=_saying_more,
            **ending,
        )
    )

    c = tmp_path / "c"
    c.mkdir()
    root = _narrow(c, "test ! -f bad.txt")
    for s, e in (("aa", {"aa.txt": "aa\n"}), ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})):
        _ready(root, s, e)
    _begin(root, capsys, "person")
    rows.append(drive_train(factory, root, capsys, builder=_undoing, **ending))

    said = ("loop: the same failure again in 002-bb/build/land-1.gate.md attempt",
            "patch round 1 stopped: loop: a finding kept again: behaviour: bb.txt:1: say more",
            "loop: a finding kept again: behaviour: bb.txt:1: say more; 1 patch round in",
            "loop: patch round 2 undoes patch round 1 in bb.txt: alpha line")  # fmt: skip
    rounds = (1, 1, 1, 2)
    for readings, words, n in zip(rows, said, rounds, strict=True):
        last = readings[-1]
        assert (last["next"], last["change"], last.get("cause")) == ("eject", "002-bb", "patch")
        assert words in last["reason"], last["reason"]
        asks = list(_folder(Path(last["worktree"])).glob("build/patch-*.ask.md"))
        assert len(asks) == n, (words, asks)


@needs_uv
@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
@pytest.mark.real_processes
def test_a_killed_round_resumes_from_its_records(tmp_path, capsys, monkeypatch) -> None:
    """581 R14: a `train --run` killed with its process group while a train round's reviewer
    blocks, after the round's builder reported, resumes from the round's records: the second run
    takes the round's next step, opens no second round and calls the builder no second time, and
    the batch lands whole. The round builds the line change 2's landing review kept, so its
    behaviour reviewer reads it (651 R6); reviewed at the light depth, so the landing runs its own
    behaviour review (651 R1)."""
    root = _repo(tmp_path, "true")
    trees = [_ready(root, "aa", {"aa.txt": "aa\n"}), _ready(root, "bb", {"bb.txt": "bb\n"})]
    name = trees[1].name
    # The build's builder session, which a patch round resumes, as a factory run leaves it.
    (_folder(trees[1]) / "runs").mkdir(exist_ok=True)
    (_folder(trees[1]) / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    flag = tmp_path / "blocked"
    asks = "VERDICT: CHANGES\n- CHANGE: bb.txt:1: say more\n\n## Evidence\n$ true\nexit: 0\n"
    passes = "VERDICT: PASS\n\n## Evidence\n$ true\nexit: 0\n"
    calls = fake_claude(tmp_path, monkeypatch, {
        f"{name}:builder": {"write": {"bb.txt": "bb, and more\n"}, "reply": FIXED_REPORT},
        f"{name}:reviewer-behaviour": {"replies": [asks, passes], "block": str(flag),
                                       "block_call": 2},
        f"{name}:arbiter": {"reply": "- KEPT: behaviour: bb.txt:1: say more\n"},
    })  # fmt: skip
    _begin(root, capsys, "person")
    said = tmp_path / "loop.out"
    loop = subprocess.Popen(
        [sys.executable, str(SCRIPT), "train", "--run"],
        cwd=root,
        start_new_session=True,
        stdout=said.open("w", encoding="utf-8"),
        stderr=subprocess.STDOUT,
    )
    started = Path(str(flag) + ".started")
    try:
        deadline = time.monotonic() + STARTED_WITHIN
        while not started.exists() and loop.poll() is None and time.monotonic() < deadline:
            time.sleep(0.05)
        assert started.exists(), said.read_text(encoding="utf-8")[-2000:]
    finally:
        with contextlib.suppress(OSError):
            os.killpg(loop.pid, signal.SIGKILL)
        loop.wait(30)
    folder = _folder(trees[1])
    assert factory.patch_state(trees[1], folder)["state"] == "running"
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert (out["next"], out["change"], out.get("round")) == ("patch-check", name, 1), out
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [t.name for t in trees] and out["ejected"] == [], out
    own = _closes(root)[name]
    built = _git(root, "ls-tree", "-r", "--name-only", own, f".sdlc/work/{name}/build/")
    asks = [p for p in built.splitlines() if p.endswith(".ask.md") and "/patch-" in p]
    assert asks == [f".sdlc/work/{name}/build/patch-1.ask.md"], "no second round"
    builders = [c for c in calls() if c["agent"] == "builder"]
    assert len(builders) == 1, builders
    assert (root / "bb.txt").read_text(encoding="utf-8") == "bb, and more\n"


def _fixing_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """`_fixing()`, and a line more in the change's own file."""
    (tree / "bb.txt").write_text("bb\nfixed\n", encoding="utf-8")
    return _fixing(tree, folder, k, reading)


@needs_uv
def test_a_put_back_keeps_the_train_s_patches(tmp_path, capsys) -> None:
    """581 R15: `train --stop` after change 2's round was amended in puts it back on its
    pre-train commit with the round's code carried onto it, its `Patched (patch-1):` paragraph
    kept, and nothing of change 1 below it brought along; a round still running is recorded
    stopped first, its edits left in the worktree."""
    root, trees = _red_middle(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    drive_train(factory, root, capsys, until=_named)
    pre = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][names[1]]["pre"]
    drive_train(factory, root, capsys, builder=_fixing_more, until=lambda r: r["next"] == "stack")
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and not out.get("problems"), out
    bb = trees[1]
    assert _git(bb, "rev-parse", "HEAD~1") == _git(bb, "rev-parse", f"{pre}~1"), "on its old base"
    assert "Patched (patch-1): " in _git(bb, "log", "-1", "--format=%B")
    files = _git(bb, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
    assert "bad.txt" not in files and "aa.txt" not in files, files
    assert _git(bb, "show", "HEAD:bb.txt") == "bb\nfixed"
    assert _git(bb, "status", "--porcelain") == "", "nothing left uncommitted"

    other = tmp_path / "running"
    other.mkdir()
    root, trees = _red_middle(other)
    _begin(root, capsys, "person")
    drive_train(factory, root, capsys, until=lambda r: r["next"] == "patch-check")
    bb = trees[1]
    pre = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][bb.name]["pre"]
    (bb / "bb.txt").write_text("bb\nmid-round\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0, out
    # 634 R2, R4, R8: back on its pre-train commit, the round's edit kept and never committed.
    assert not [p for p in out["problems"] if bb.name in p], out["problems"]
    folder = _folder(bb)
    now = factory.patch_state(bb, folder)
    assert (now["state"], now["why"]) == ("stopped", factory.train.PUT_BACK_WHY), now
    assert (bb / "bb.txt").read_text(encoding="utf-8") == "bb\nmid-round\n", "kept"
    assert _git(bb, "rev-parse", "HEAD~1") == _git(bb, "rev-parse", f"{pre}~1"), "on its old base"
    assert _git(bb, "show", "HEAD:bb.txt") == _git(bb, "show", f"{pre}:bb.txt")
    assert _git(bb, "status", "--porcelain") == "M bb.txt", "the round's edit alone, uncommitted"
    assert "Patched (patch-1): " not in _git(bb, "log", "-1", "--format=%B")
    entry = next(e for e in out["put_back"] if e["change"] == bb.name)
    assert entry["edits"]["paths"] == ["bb.txt"], entry
    assert _git(bb, "show", f"{entry['edits']['tree']}:bb.txt") == "bb\nmid-round"
    assert all(e["edits"] is None for e in out["put_back"] if e["change"] != bb.name), out


def _clashing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that rewrites the line change 1 changed, and claims a fix it didn't make."""
    (tree / "README.md").write_text("bb's one\ntwo\nthree\n", encoding="utf-8")
    return _claiming(tree, folder, k, reading)


@needs_uv
def test_a_put_back_that_cannot_carry_them_refuses(tmp_path, capsys) -> None:
    """581 R15: a train round whose diff won't apply to its change's pre-train commit (it rewrote
    a line the change below it changed) leaves the branch at its stacked commit: `--eject`
    refuses naming the rounds, and `--stop` reports it as a problem, nothing reset; each ends
    with its own caller's way on (640)."""
    root = _narrow(tmp_path, SAYS_FAIL)
    trees = [_ready(root, "aa", {"README.md": "aa's one\ntwo\nthree\n"}),
             _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})]  # fmt: skip
    name = trees[1].name
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_clashing, until=lambda r: r["next"] == "eject"
    )
    assert (readings[-1]["change"], readings[-1]["cause"]) == (name, "patch"), readings[-1]
    head = _git(trees[1], "rev-parse", "HEAD")
    back = _back_of(root, name)
    by_hand = f"git -C {trees[1]} reset --keep {back[:12]}"
    num = name[:3]
    code, out = _run(capsys, factory.train.cmd_train, root, eject=name)
    assert code == 1, out
    said = out["refusals"][0]
    assert "won't apply to its pre-train commit" in said and "(patch-1)" in said, out
    # 640: the eject's way on, the stacked commit named as what holds the rounds' code.
    assert by_hand in said and head[:12] in said, said
    assert f"train --eject {num} again" in said and f"/sdlc-factory:build {num}" in said, said
    assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    problem = next(p for p in out["problems"] if "won't apply" in p)
    # 640: the stop's way on, never an eject a stopped train can't run.
    assert by_hand in problem and head[:12] in problem, problem
    assert "train --eject" not in problem, problem
    assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"


# ------------------------------------------- a put-back keeps a stopped round's edits (634)


def _pre_of(root: Path, name: str) -> str:
    return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]["pre"]


def _back_of(root: Path, name: str) -> str:
    """The commit a put-back of change `name` returns it to, as the train's state has it."""
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    return factory.train._back_to(state["changes"][name])


@needs_uv
def test_a_put_back_reads_the_record_s_refusal(tmp_path, capsys, monkeypatch, ejecting) -> None:
    """634 R1: a refusal of the put-back's own amend of the records is its `why`, nothing reset:
    `--eject` exits 1 with its words, `--stop` lists it as a problem. One from the eject's or the
    stop's own amend after the move is in that command's `problems`."""
    refused = "uncommitted outside the change's folder: stand-in.txt"
    real = factory.landing._amend_record

    def refusing(*args, **kwargs):
        return refused

    root, trees = _red_middle(tmp_path)
    name = trees[1].name
    _begin(root, capsys, "person")
    drive_train(factory, root, capsys, until=lambda r: r["next"] == "eject")
    head = _git(trees[1], "rev-parse", "HEAD")
    monkeypatch.setattr(factory.landing, "_amend_record", refusing)
    code, out = _run(capsys, factory.train.cmd_train, root, eject=name)
    assert code == 1 and refused in out["refusals"][0], out
    assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert any(name in p and refused in p for p in out["problems"]), out
    assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"

    def after_the_move(*args, **kwargs):
        if sys._getframe(1).f_code.co_name != "_put_back":
            return refused
        return real(*args, **kwargs)

    for way in ("eject", "stop"):
        monkeypatch.setattr(factory.landing, "_amend_record", real)
        where = tmp_path / way
        where.mkdir()
        root, trees = _red_middle(where)
        name = trees[1].name
        _begin(root, capsys, "person")
        drive_train(factory, root, capsys, until=lambda r: r["next"] == "eject")
        monkeypatch.setattr(factory.landing, "_amend_record", after_the_move)
        kwargs = {"eject": name} if way == "eject" else {"stop": True}
        code, out = _run(capsys, factory.train.cmd_train, root, **kwargs)
        assert code == 0, out
        assert any(refused in p for p in out["problems"]), (way, out)
        pre = _pre_of(root, name) if way == "eject" else None
        if pre:
            assert _git(trees[1], "rev-parse", "HEAD~1") == _git(trees[1], "rev-parse", f"{pre}~1")


def _stopping_halfway(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that edits the change's own file, then raises a decision, so its round stops."""
    (tree / "bb.txt").write_text("bb\nhalf-made\n", encoding="utf-8")
    return "Can't.\n\n- DECISION: [blocking] Keep bad.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"


@needs_uv
def test_an_eject_carries_a_stopped_round_s_edits(tmp_path, capsys) -> None:
    """634 R3, R4, R8: `--eject` of a change whose train round stopped with an edit outside its
    folder puts it back on its pre-train commit, the edit kept uncommitted and never in a commit,
    its ejection records amended in, so the edit is the one path left dirty."""
    root, trees = _red_middle(tmp_path)
    bb = trees[1]
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_stopping_halfway, until=lambda r: r["next"] == "eject"
    )
    assert readings[-1]["change"] == bb.name, readings[-1]
    pre = _pre_of(root, bb.name)
    code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
    assert (code, out["state"]) == (0, "ejected"), out
    assert _git(bb, "rev-parse", "HEAD~1") == _git(bb, "rev-parse", f"{pre}~1"), "on its old base"
    assert _git(bb, "status", "--porcelain") == "M bb.txt", "the stopped round's edit alone"
    assert (bb / "bb.txt").read_text(encoding="utf-8") == "bb\nhalf-made\n"
    assert _git(bb, "show", "HEAD:bb.txt") == _git(bb, "show", f"{pre}:bb.txt")
    assert "Patched (patch-1): " not in _git(bb, "log", "-1", "--format=%B")
    rel = f".sdlc/work/{bb.name}"
    held = _git(bb, "ls-tree", "-r", "--name-only", "HEAD", f"{rel}/runs/").splitlines()
    for record in ("ejections.jsonl", "land-step.md", "land-train.md"):
        assert f"{rel}/runs/{record}" in held, (record, held)
    assert out["edits"]["paths"] == ["bb.txt"], out
    assert _git(bb, "show", f"{out['edits']['tree']}:bb.txt") == "bb\nhalf-made"


def _renaming_halfway(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that renames the change's own file with `git mv`, its round stopping."""
    if (tree / "bb.txt").exists():
        _git(tree, "mv", "bb.txt", "moved.txt")
    return "Can't.\n\n- DECISION: [blocking] Keep bad.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"


@needs_uv
def test_an_eject_never_commits_a_renamed_path_s_deletion(tmp_path, capsys) -> None:
    """634 R4, D2: a stopped round's `git mv bb.txt moved.txt` counts both paths as left edits,
    so `--eject` commits neither the old path's staged deletion nor the new path: both stay
    uncommitted on the pre-train commit, the stacked commit it would undo to still holds the old
    path, and the output's `edits` names both."""
    root, trees = _red_middle(tmp_path)
    bb = trees[1]
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_renaming_halfway, until=lambda r: r["next"] == "eject"
    )
    assert readings[-1]["change"] == bb.name, readings[-1]
    pre = _pre_of(root, bb.name)
    code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
    assert (code, out["state"]) == (0, "ejected"), out
    kept = out["undo"].split()[-1]
    assert "bb.txt" in _git(bb, "ls-tree", "--name-only", kept).splitlines(), "never committed"
    assert _git(bb, "show", "HEAD:bb.txt") == _git(bb, "show", f"{pre}:bb.txt")
    assert not (bb / "bb.txt").exists(), "the rename's deletion kept in the worktree"
    assert (bb / "moved.txt").read_text(encoding="utf-8") == "bb\n"
    status = sorted(_git(bb, "status", "--porcelain", "--untracked-files=all").splitlines())
    assert [s.strip() for s in status] == ["?? moved.txt", "D bb.txt"], status
    assert out["edits"]["paths"] == ["bb.txt", "moved.txt"], out


def _fixing_then_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """Round 1 adds a line to the change's own file and leaves what the gate refuses."""
    (tree / "bb.txt").write_text("bb\nfixed\n", encoding="utf-8")
    return None


@needs_uv
def test_a_put_back_carries_done_and_left_rounds_together(tmp_path, capsys) -> None:
    """634 R5, R4: a change with train round 1 done and amended in, and round 2 running with an
    edit to the same file, is put back with round 1's code amended into its pre-train commit under
    its `Patched (patch-1):` paragraph, and round 2's edit uncommitted on top."""
    root = _narrow(tmp_path, "test ! -f bad.txt")
    trees = [_ready(root, "aa", {"aa.txt": "aa\n"}),
             _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})]  # fmt: skip
    bb = trees[1]
    _begin(root, capsys, "person")
    drive_train(
        factory, root, capsys, builder=_fixing_then_more,
        until=lambda r: r["next"] == "patch-build" and r.get("round") == 2,
    )  # fmt: skip
    assert 1 in factory.patch_round.patch_amended(bb, _folder(bb))
    pre = _pre_of(root, bb.name)
    (bb / "bb.txt").write_text("bb\nfixed\nleft\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0 and not out["problems"], out
    assert _git(bb, "rev-parse", "HEAD~1") == _git(bb, "rev-parse", f"{pre}~1"), "on its old base"
    message = _git(bb, "log", "-1", "--format=%B")
    assert "Patched (patch-1): " in message and "Patched (patch-2): " not in message, message
    assert _git(bb, "show", "HEAD:bb.txt") == "bb\nfixed", "round 1 carried and committed"
    assert (bb / "bb.txt").read_text(encoding="utf-8") == "bb\nfixed\nleft\n", "round 2 kept"
    assert _git(bb, "status", "--porcelain") == "M bb.txt"
    entry = next(e for e in out["put_back"] if e["change"] == bb.name)
    assert entry["edits"]["paths"] == ["bb.txt"], entry


def _clashing_halfway(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that rewrites the line change 1 changed, then raises a decision: its round
    stops with the edit left."""
    (tree / "README.md").write_text("bb's one\ntwo\nthree\n", encoding="utf-8")
    return "Can't.\n\n- DECISION: [blocking] Keep bad.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"


@needs_uv
def test_left_edits_that_cannot_apply_refuse_naming_them(tmp_path, capsys) -> None:
    """634 R6: a stopped round's uncommitted edit that won't apply three-way to its change's
    pre-train commit (it rewrote a line the change below it changed) moves nothing: `--eject`
    exits 1 naming the path and the way on, `--stop` reports it as a problem with a stop's way on
    (640), HEAD and the edit as they were."""
    root = _narrow(tmp_path, SAYS_FAIL)
    trees = [_ready(root, "aa", {"README.md": "aa's one\ntwo\nthree\n"}),
             _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})]  # fmt: skip
    bb = trees[1]
    _begin(root, capsys, "person")
    readings = drive_train(
        factory, root, capsys, builder=_clashing_halfway, until=lambda r: r["next"] == "eject"
    )
    assert readings[-1]["change"] == bb.name, readings[-1]
    head = _git(bb, "rev-parse", "HEAD")
    by_hand = f"git -C {bb} reset --keep {_back_of(root, bb.name)[:12]}"
    code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
    assert code == 1, out
    said = out["refusals"][0]
    assert "README.md" in said and f"train --eject {bb.name[:3]} again" in said, said
    assert str(bb) in said and by_hand not in said, said
    assert _git(bb, "rev-parse", "HEAD") == head, "nothing reset"
    assert (bb / "README.md").read_text(encoding="utf-8") == "bb's one\ntwo\nthree\n"
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    problem = next(p for p in out["problems"] if bb.name in p and "README.md" in p)
    # 640: the stop's way on, the branch put back by hand, never an eject.
    assert by_hand in problem and "train --eject" not in problem, problem
    assert _git(bb, "rev-parse", "HEAD") == head, "nothing reset"
    assert (bb / "README.md").read_text(encoding="utf-8") == "bb's one\ntwo\nthree\n"


@needs_uv
def test_a_refused_reset_gives_the_edits_back(tmp_path, capsys, monkeypatch) -> None:
    """634 R7: the train state names the put-back's undo (`put_back_from`: the stacked commit, the
    worktree's tree, the left paths) before the branch moves; a reset git refuses after the left
    paths were cleared writes them back as they were, and the `why` names the tree and paths."""
    root, trees = _red_middle(tmp_path)
    bb = trees[1]
    _begin(root, capsys, "person")
    drive_train(factory, root, capsys, until=lambda r: r["next"] == "patch-check")
    (bb / "bb.txt").write_text("bb\nmid-round\n", encoding="utf-8")
    (bb / "new.txt").write_text("new\n", encoding="utf-8")
    before = {p: (bb / p).read_bytes() for p in ("bb.txt", "new.txt")}
    status = _git(bb, "status", "--porcelain", "--", "bb.txt", "new.txt")
    head = _git(bb, "rev-parse", "HEAD")
    seen = []
    real = factory.landing._git_run

    def refusing(tree, args, **kwargs):
        if args[:3] == ["reset", "-q", "--keep"]:
            state = json.loads(_state_file(root).read_text(encoding="utf-8"))
            seen.append(state["changes"][bb.name].get("put_back_from"))
            return subprocess.CompletedProcess(args, 1, "", "refused by the test")
        return real(tree, args, **kwargs)

    monkeypatch.setattr(factory.landing, "_git_run", refusing)
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    undo = seen[-1]
    assert undo and undo["commit"] == head and undo["paths"] == ["bb.txt", "new.txt"], seen
    problem = next(p for p in out["problems"] if bb.name in p)
    assert undo["tree"] in problem and "new.txt" in problem, problem
    after = {p: (bb / p).read_bytes() if (bb / p).exists() else None for p in before}
    assert after == before, "given back byte for byte"
    assert _git(bb, "status", "--porcelain", "--", "bb.txt", "new.txt") == status


def test_a_put_back_never_removes_through_a_symlinked_parent(tmp_path) -> None:
    """639: a left path the put-back's target lacks, under a parent that is a symlink out of the
    worktree, is never removed: `_clear()` refuses naming it before it removes any other path,
    `_give_back()` says it couldn't give them all back, and the file outside survives. A symlink
    at the left path itself is removed as a link, never followed."""
    root = _repo(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "b").write_text("outside\n", encoding="utf-8")
    (root / "a").symlink_to(outside, target_is_directory=True)
    _git(root, "add", "a")
    _git(root, "commit", "-q", "-m", "a symlink out")
    kept = _git(root, "rev-parse", "HEAD")
    (root / "0.txt").write_text("left\n", encoding="utf-8")
    why = factory.train._clear(root, kept, ["0.txt", "a/b"])
    assert why and "a/b" in why, why
    assert (outside / "b").read_text(encoding="utf-8") == "outside\n"
    assert (root / "0.txt").is_file(), "nothing removed before every path was checked"
    said = factory.train._give_back(root, f"{kept}^{{tree}}", ["a/b"], [], "refused")
    assert "couldn't give them all back" in said and "a/b" in said, said
    assert (outside / "b").is_file()
    (root / "l").symlink_to(outside, target_is_directory=True)
    assert factory.train._clear(root, kept, ["l"]) is None
    assert not (root / "l").is_symlink() and (outside / "b").is_file()


def test_a_left_path_turned_directory_gives_a_why_not_a_traceback(tmp_path) -> None:
    """639: a left path the put-back's target lacks that is a directory in the worktree is never
    removed: `_clear()` returns why naming it and `_give_back()` says it couldn't give them all
    back, rather than raising out of `unlink`."""
    root = _repo(tmp_path)
    kept = _git(root, "rev-parse", "HEAD")
    (root / "d").mkdir()
    (root / "d" / "f").write_text("f\n", encoding="utf-8")
    why = factory.train._clear(root, kept, ["d"])
    assert why and "d" in why.split(":")[-1], why
    said = factory.train._give_back(root, f"{kept}^{{tree}}", ["d"], [], "refused")
    assert "couldn't give them all back" in said, said
    assert (root / "d" / "f").is_file()


@needs_uv
def test_amend_record_leaves_what_it_is_told_to(tmp_path, capsys) -> None:
    """634 R9: a dirty path `leave` names is neither refused nor staged, and alone makes no amend;
    every other path outside the change's folder is refused as before."""
    root = _repo(tmp_path)
    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    folder = _folder(tree)
    amend = factory.landing._amend_record
    head = _git(tree, "rev-parse", "HEAD")
    (tree / "lone.txt").write_text("lone\nleft\n", encoding="utf-8")
    assert amend(tree, folder, leave=["lone.txt"]) is None
    assert _git(tree, "rev-parse", "HEAD") == head, "a left path alone makes no amend"
    (tree / "stray.txt").write_text("stray\n", encoding="utf-8")
    said = amend(tree, folder, leave=["lone.txt"])
    assert said and "stray.txt" in said and "lone.txt" not in said, said
    (tree / "stray.txt").unlink()
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "record.md").write_text("a record\n", encoding="utf-8")
    _git(tree, "add", "lone.txt")
    assert amend(tree, folder, leave=["lone.txt"]) is None
    assert _git(tree, "rev-parse", "HEAD") != head, "the record amended in"
    assert _git(tree, "show", "HEAD:lone.txt") == "lone", "the left path never committed"
    assert (tree / "lone.txt").read_text(encoding="utf-8") == "lone\nleft\n"
    assert _git(tree, "status", "--porcelain") == "M lone.txt", "left in the worktree, unstaged"
    assert "lone.txt" in amend(tree, folder), "unnamed, it is refused as before"


@pytest.mark.portable
def test_every_train_step_has_its_commands() -> None:
    """581 R17: a train round's steps (`patch` and each `ROUND_STEPS` names) are in `TRAIN_STEPS`,
    and `RUN_STEPS` pins each one's commands, every one a command of `factory.py`; each next
    `patch-verdicts` names is a `PATCH_STEPS` step with a train step of its own; `PATCH_STEPS`
    has `check` and `arbitrate`, and `run_records.LAND_STEPS` has `patch`."""
    rounds = {"patch", *factory.train.ROUND_STEPS.values()}
    assert rounds == {"patch", "patch-build", "patch-check", "patch-fix", "patch-arbitrate",
                      "patch-mend", "patch-end"}  # fmt: skip
    assert rounds <= set(factory.train.TRAIN_STEPS), rounds - set(factory.train.TRAIN_STEPS)
    for step in factory.train.TRAIN_STEPS:
        for argv in factory.train.RUN_STEPS.get(step, ()):
            assert argv[0] in factory.COMMANDS, (step, argv)
    assert rounds <= set(factory.train.RUN_STEPS), rounds - set(factory.train.RUN_STEPS)
    assert set(factory.train.ROUND_STEPS) <= set(factory.PATCH_STEPS)
    assert {"check", "arbitrate"} <= set(factory.PATCH_STEPS)
    assert "patch" in factory.run_records.LAND_STEPS


# ---------------------------------------------------------------- the marshal (596)


def test_the_marshal_runs_on_opus_unless_models_says(tmp_path) -> None:
    """596 R1: `marshal` is a role, on opus unless the base branch's `[models] marshal` names
    another, which no warning calls unknown."""
    assert "marshal" in factory.ROLES
    cfg, _ = factory.load_config(Path("/nonexistent"))
    assert factory.model_for("marshal", cfg, None, "land") == "opus"
    root = _repo(tmp_path)
    (root / ".sdlc" / "factory.toml").write_text('[models]\nmarshal = "sonnet"\n', "utf-8")
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "models")
    cfg, warnings = factory.load_config(root)
    assert not any("unknown" in w for w in warnings), warnings
    assert factory.model_for("marshal", cfg, None, "land") == "sonnet"


@pytest.mark.portable
def test_a_ruling_reads_in_the_shapes_agents_write() -> None:
    """596 R11: the reply's last `RULING:` line outside a fence is the ruling, read in the shapes
    agents write (backticks, bold, indented, a lowercase keyword, numbers or folder names, a
    trailing period), with its `WHY:` and `EVIDENCE:` lines; one that names no answer the train
    takes, or sits only in a fence, reads as none."""
    read = factory.run_records.read_ruling
    reads = {
        "RULING: CONTINUE\n": ("CONTINUE", []),
        "`RULING: PUT BACK 102-b`\nWHY: it broke 101 twice\n": ("PUT BACK", ["102-b"]),
        "**RULING: STOP**\nWHY: the person's call\n": ("STOP", []),
        "  ruling: order 102, 101.\n": ("ORDER", ["102", "101"]),
        "RULING: `FAULT 101-a`\nWHY: x\nEVIDENCE: `FAILED tests/a.py`\n": ("FAULT", ["101-a"]),
        "RULING: STOP\n\nthen\n\nRULING: put back 101-a.\nWHY: y\n": ("PUT BACK", ["101-a"]),
    }
    for text, (kind, changes) in reads.items():
        got = read(text)
        assert got is not None and (got["kind"], got["changes"]) == (kind, changes), (text, got)
    assert (
        read("`RULING: PUT BACK 102-b`\nWHY: it broke 101 twice\n")["why"] == "it broke 101 twice"
    )
    fault = read("RULING: `FAULT 101-a`\nWHY: x\nEVIDENCE: `FAILED tests/a.py`\n")
    assert fault["evidence"] == ["FAILED tests/a.py"], fault
    for text in (
        "RULING: MAYBE\n",
        "RULING: PUT BACK\n",
        "```\nRULING: CONTINUE\n```\n",
        "The ruling is to continue.\n",
    ):
        assert read(text) is None, text


@pytest.mark.portable
def test_read_ruling_reads_add_lines_in_every_shape() -> None:
    """604 R1: every `ADD:` line outside a fence is read into `adds`, in order and without repeats,
    in the shapes a ruling reads in; one naming something that is no change is kept as unread,
    with its text, and the ruling still reads; a reply with no ruling that reads takes none."""
    read = factory.run_records.read_ruling
    text = (
        "RULING: CONTINUE\nWHY: as planned\n"
        "ADD: 004\n"
        "`ADD: 005-ee`\n"
        "  - **add: 006, 007-gg.**\n"
        "ADD: 008 009\n"
        "ADD: 004\n"
        "ADD: the small one\n"
        "```\nADD: 010\n```\n"
    )
    got = read(text)
    assert got is not None and got["kind"] == "CONTINUE", got
    assert got["adds"] == [
        "004",
        "005-ee",
        "006",
        "007-gg",
        "008",
        "009",
        {"unread": "the small one"},
    ], got
    assert read("RULING: CONTINUE\n")["adds"] == []
    assert read("ADD: 004\n") is None, "no ruling, so none of its additions"
    assert read("RULING: MAYBE\nADD: 004\n") is None


def _ruling(**by_why):
    """A stand-in marshal: its reply to each call by the call's `why` (`RULING: CONTINUE` for any
    other), each reading it answered kept in `.seen`. A value that is a list answers each call of
    that why in turn, its last again after."""
    seen: list[dict] = []

    def marshal(reading: dict) -> str | None:
        seen.append(reading)
        said = by_why.get(reading["why"], "RULING: CONTINUE\nWHY: as the rule says\n")
        if isinstance(said, list):
            k = sum(r["why"] == reading["why"] for r in seen)
            said = said[min(k, len(said)) - 1]
        return said

    marshal.seen = seen
    return marshal


def _checked(root: Path, name: str, k: int) -> str:
    """Call `k`'s checked record in change `name`'s folder (596 R14), vouched, from its worktree
    while it has one, else from its landed commit."""
    rel = factory.run_records.marshal_path(k, checked=True).as_posix()
    tree = root / ".claude" / "worktrees" / name
    if tree.is_dir():
        text = (_folder(tree) / rel).read_text(encoding="utf-8")
    else:
        text = _git(root, "show", f"{_closes(root)[name]}:.sdlc/work/{name}/{rel}") + "\n"
    assert factory.vouched_text(root, root / ".sdlc" / "work" / name, rel, text), text
    return text


def _removing(path: str):
    """A patch builder that deletes `path` from the change's worktree: the red's fix."""

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        (tree / path).unlink(missing_ok=True)
        return f"Removed {path}.\n\n## Evidence\n\n$ true\nexit: 0\n"

    return builder


def _depends(tree: Path, on: str) -> None:
    """Change `tree`'s intent says it depends on change `on`."""
    intent = _folder(tree) / "intent.md"
    text = re.sub(r"(?m)^depends_on:.*$", f"depends_on: [{on}]", intent.read_text("utf-8"), count=1)
    intent.write_text(text, encoding="utf-8", newline="\n")


@needs_uv
def test_a_train_of_one_never_calls_the_marshal(tmp_path, capsys, monkeypatch) -> None:
    """596 R5: a train of one lands as today, its plan never due and no marshal session started;
    nor does one where begin left all but one change out."""
    root, trees = _three(tmp_path, check="true", n=1)
    calls = fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    assert factory.read_train(root)["marshal"]["plan"] is None
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done"), out["landed"]) == (0, True, [trees[0].name]), out
    assert not [c for c in calls() if c["agent"] == "marshal"], calls()
    assert out["marshal"] == [], out


@needs_uv
def test_the_marshals_plan_sets_the_stack_order(tmp_path, capsys) -> None:
    """596 R6: the first reading of a train of three names `marshal` (`why: plan`) on its first
    live change, before any commit or stack; an `ORDER` that passes the checks becomes the
    train's order, and the changes stack, gate and close in it."""
    root, trees = _three(tmp_path, check="true")
    names = [t.name for t in trees]
    _begin(root, capsys)
    marshal = _ruling(plan="RULING: ORDER 003, 001-aa, 2\nWHY: cc is smallest\n")
    readings = drive_train(factory, root, capsys, marshal=marshal)
    first = readings[0]
    assert (first["next"], first["change"], first["why"]) == ("marshal", names[0], "plan")
    assert [r["why"] for r in marshal.seen] == ["plan"], "the plan alone: nothing failed"
    assert readings[1]["marshal"][0]["outcome"] == "acted", readings[1]
    assert readings[1]["order"] == [names[2], names[0], names[1]], readings[1]
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [
        names[2],
        names[0],
        names[1],
    ], readings[-1]
    closes = [s for s in _first_parent(root) if s.startswith("Close ")]
    assert closes == [f"Close {n}" for n in (names[1], names[0], names[2])], closes
    checked = _checked(root, names[0], 1)
    assert "RULING: ORDER 003, 001-aa, 2\n" in checked and "OUTCOME: acted\n" in checked


def _plan_refused(tmp_path: Path, capsys, ruling: str, n: int = 3) -> tuple[list[dict], list[Path]]:
    root, trees = _three(tmp_path, check="true", n=n)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=ruling),
                           until=lambda r: r["next"] == "commit")  # fmt: skip
    return readings, trees


@needs_uv
def test_a_plan_that_breaks_a_dependency_is_refused(tmp_path, capsys, monkeypatch) -> None:
    """596 R7: an `ORDER` putting a change before the live change it depends on keeps
    `land-check`'s order, its reason in the reading's `marshal` field, in the loop's exit JSON and
    in the call's checked record, and the train goes on and lands."""
    root, trees = _three(tmp_path, check="true", n=2)
    _depends(trees[1], "001")
    calls = fake_claude(tmp_path, monkeypatch, {
        "marshal": {"reply": "RULING: ORDER 002, 001\nWHY: bb first\n"},
    })  # fmt: skip
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [trees[0].name, trees[1].name], "land-check's order"
    [said] = out["marshal"]
    why = f"ORDER puts {trees[1].name} before {trees[0].name}, which it depends on"
    assert (said["why"], said["outcome"]) == ("plan", f"fell back: {why}"), said
    assert [c["agent"] for c in calls()].count("marshal") == 1
    shown = _git(root, "show", f"{_closes(root)[trees[0].name]}:.sdlc/work/{trees[0].name}/"
                 "runs/marshal-1.checked.md")  # fmt: skip
    assert f"OUTCOME: fell back: {why}" in shown, shown


@needs_uv
def test_a_plan_that_adds_or_drops_a_change_is_refused(tmp_path, capsys) -> None:
    """596 R7: an `ORDER` naming a change outside the batch the yes covered, leaving a live change
    out, or naming one twice, keeps `land-check`'s order and says why."""
    readings, trees = _plan_refused(tmp_path, capsys, "RULING: ORDER 003, 001, 004\nWHY: x\n")
    said = readings[1]["marshal"][0]
    assert said["outcome"] == "fell back: ORDER names 004, which isn't a change the yes covered"
    assert readings[1]["order"] == [t.name for t in trees], readings[1]
    state = factory.read_train(trees[0].parents[2])
    refusal = factory.train.order_refusal
    cfg = factory.load_config(trees[0].parents[2])[0]
    assert refusal(cfg, state, ["001", "002"]) == f"ORDER leaves out {trees[2].name}, which is live"
    assert refusal(cfg, state, ["1", "2", "3", "001"]) == f"ORDER names {trees[0].name} twice"
    assert refusal(cfg, state, ["3", "1", "2"]) is None


@needs_uv
def test_a_plan_past_the_batch_limit_is_refused(tmp_path, capsys) -> None:
    """596 R7: an `ORDER` holding more changes than the base branch's `[land] batch` is refused,
    and the train lands in `land-check`'s order."""
    root, trees = _three(tmp_path, check="true", n=2)
    (root / ".sdlc" / "factory.toml").write_text("[land]\nbatch = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a batch of one")
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan="RULING: ORDER 2, 1\n"))
    said = readings[1]["marshal"][0]
    assert said["outcome"] == "fell back: ORDER holds 2 changes, past [land] batch = 1", said
    assert readings[-1]["landed"] == [t.name for t in trees], readings[-1]


@needs_uv
def test_a_train_from_before_the_marshal_lands_as_before(tmp_path, capsys) -> None:
    """596 R19: a train state written before the marshal, with no `marshal`, `failures` or
    `depends_on` keys, reads as nothing pending: no call is made, even on a red tip, and it lands
    as before."""
    root, trees = _three(tmp_path, check="test ! -f bb.txt")
    _begin(root, capsys)
    _strip_marshal(root)
    marshal = _ruling()
    readings = drive_train(factory, root, capsys, marshal=marshal, builder=_removing("bb.txt"))
    assert not marshal.seen and not any(r["next"] == "marshal" for r in readings)
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
    assert "marshal" not in json.dumps(readings[-1]["changes"])

    # 604 R7: a state from 596 on, but begun before 604 (no `ready_at_begin`), takes no addition.
    other = tmp_path / "before-604"
    other.mkdir()
    root, trees, names = _of_two(other, capsys)
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state.pop("ready_at_begin")
    path.write_text(json.dumps(state), encoding="utf-8")
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    assert _adds(readings) == [
        {"change": names[2], "outcome": f"refused: {factory.train.NO_ADDITION_BEFORE}"}
    ]
    assert readings[-1]["landed"] == names[:2], readings[-1]


def _marshal_called(tmp_path: Path, capsys, n: int = 2) -> tuple[Path, list[Path], dict]:
    """A train of `n` begun and read to its plan's call, the marshal not yet run."""
    root, trees = _three(tmp_path, check="true", n=n)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")
    return root, trees, readings[-1]


@needs_uv
def test_the_marshal_runs_fresh_and_files_a_vouched_reply(tmp_path, capsys, monkeypatch) -> None:
    """596 R3: `agent <NNN> --task marshal` runs the marshal in a fresh session (`--session-id`,
    never `--resume`) on its own model, files the reply at `runs/marshal-<k>.md` in that change's
    folder, vouched, its session in `runs/marshal.sessions` and its figures in `runs/costs.jsonl`
    with purpose `land`."""
    root, trees, reading = _marshal_called(tmp_path, capsys)
    assert reading["reply"] == "runs/marshal-1.md", reading
    folder = _folder(trees[0])
    calls: list[list[str]] = []
    reply = "RULING: CONTINUE\nWHY: as planned\n"

    def fake(argv: list[str], cwd: Path):
        calls.append(argv)
        return 0, [reply], None, {"usd": 0.5, "duration_ms": 700, "turns": 1}, []

    monkeypatch.setattr(factory, "_claude", fake)
    code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
    assert code == 0 and out["role"] == "marshal" and out["model"] == "opus", out
    [argv] = calls
    assert "--session-id" in argv and "--resume" not in argv, "never a resumed session"
    assert argv[argv.index("--agent") + 1] == "sdlc-factory:marshal", argv
    target = folder / "runs" / "marshal-1.md"
    assert target.read_text(encoding="utf-8").startswith(reply)
    assert factory.vouched(trees[0], folder, target), "vouched before it is written"
    runs = folder / "runs"
    assert (runs / "marshal.sessions").read_text(encoding="utf-8").split() == [out["session"]]
    rows = [json.loads(r) for r in (runs / "costs.jsonl").read_text("utf-8").splitlines()]
    mine = [r for r in rows if r["role"] == "marshal"]
    assert [(r["purpose"], r["task"], r["session"]) for r in mine] == [
        ("land", "marshal", out["session"])
    ], mine
    readings = drive_train(factory, root, capsys)
    assert readings[0]["marshal"][0]["outcome"] == "acted", readings[0]
    assert readings[-1]["next"] == "done", readings[-1]


@needs_uv
def test_the_marshal_task_is_refused_unless_the_train_named_it(tmp_path, capsys, monkeypatch):
    """596 R3: `agent --task marshal` is refused, starting no session and writing nothing, with no
    train under way, with no call on that change waiting for a reply, once that call has its
    reply, and with `--role` naming anyone but the marshal."""
    calls: list[list[str]] = []
    monkeypatch.setattr(
        factory, "_claude", lambda argv, cwd: calls.append(argv) or (1, "", "x", None)
    )
    root, trees = _three(tmp_path, check="true", n=2)
    code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
    assert code == 1 and "no train is under way" in out["refusals"][0], out
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")
    runs = _folder(trees[1]) / "runs"
    before = sorted(p.name for p in runs.glob("*")) if runs.is_dir() else []
    code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "marshal", None, None)
    assert code == 1 and "names no call on" in out["refusals"][0], out
    assert (sorted(p.name for p in runs.glob("*")) if runs.is_dir() else []) == before
    for role in ("builder", "approver", "resolver"):
        code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", role, None)
        assert code == 1 and "never the" in out["refusals"][0], out
    folder = _folder(trees[0])
    file_ruling(factory, root, folder, "runs/marshal-1.md", "RULING: CONTINUE\n")
    sessions = folder / "runs" / "marshal.sessions"
    code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
    assert code == 1 and "already has its reply" in out["refusals"][0], out
    assert not calls and not sessions.exists(), "no session started"


@needs_uv
def test_the_marshal_prompt_carries_the_trains_records(tmp_path, capsys, monkeypatch) -> None:
    """596 R4: the prompt the marshal receives says why it is called and on what; the train's
    order with each change's place; each live change's title, size, paths, overlaps, dependencies
    and sensitive paths; every earlier call with its ruling and outcome; every failure with who
    broke whom; and the open instruction lines."""
    root = _repo(tmp_path, "true", light=False)
    # Its own `[review]` table, naming the sensitive path the prompt must carry, is the listing's.
    body = '[commands]\ncheck = "true"\n\n[review]\nsensitive = ["bb.txt"]\n'
    (root / ".sdlc" / "config.toml").write_text(_config(body, light=False), encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "bb is sensitive")
    trees = [
        _ready(root, "aa", {"aa.txt": "aa\n"}),
        _ready(root, "bb", {"bb.txt": "bb\n"}),
        _ready(root, "cc", {"cc.txt": "cc\n", "aa.txt": "cc's aa\n"}),
    ]
    _depends(trees[2], "001")
    _begin(root, capsys)
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["failures"] = [{"key": "gate 002-bb/build/land-1.gate.md#1", "cause": "gate",
                          "hit": trees[1].name, "after": trees[0].name}]  # fmt: skip
    state["marshal"]["calls"] = [{"k": 7, "why": "round", "change": trees[1].name,
                                  "failure": "kept 002-bb patch-1", "ruling": "CONTINUE",
                                  "outcome": "acted", "kind": "CONTINUE"}]  # fmt: skip
    path.write_text(json.dumps(state), encoding="utf-8")
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
    (root / factory.INSTRUCTION_FILE).parent.mkdir(parents=True, exist_ok=True)
    (root / factory.INSTRUCTION_FILE).write_text("land the smallest first\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_instruct, root, None, None)
    assert code == 0, out
    calls = fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": "RULING: CONTINUE\n"}})
    readings = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")
    reading = readings[-1]
    code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
    assert code == 0, out
    [call] = [c for c in calls() if c["agent"] == "marshal"]
    prompt = call["prompt"]
    names = [t.name for t in trees]
    assert reading["why"] == "plan" and "plan" in prompt and names[0] in prompt
    assert f"{names[0]} (live), {names[1]} (live), {names[2]} (live)" in prompt, prompt
    for tree in trees:
        intent = (_folder(tree) / "intent.md").read_text(encoding="utf-8")
        title = next(ln[2:] for ln in intent.splitlines() if ln.startswith("# "))
        assert f"- {tree.name}: {title}. Size: +" in prompt, (title, prompt)
    assert "Paths: aa.txt." in prompt and "Paths: aa.txt, cc.txt." in prompt, prompt
    assert f"Overlaps: {names[2]}." in prompt and f"Overlaps: {names[0]}." in prompt, prompt
    assert "Paths: bb.txt. Overlaps: none." in prompt, (
        "the counter every change edits is no overlap"
    )
    assert f"Depends on: {names[0]}. " in prompt, prompt
    assert "Sensitive: bb.txt." in prompt, prompt
    assert "call 7 (round on" in prompt and "ruling CONTINUE, acted" in prompt, prompt
    assert f"gate hit {names[1]}, after {names[0]}" in prompt, prompt
    assert "land the smallest first" in prompt, prompt


def _keeping_once(name: str):
    """`_keeping()`'s landing round, its behaviour check asking only in the first landing round
    of the change's that it reads: a later round passes."""
    review, arbitrate = _keeping(name)
    first: list[int] = []

    def once(folder: Path, n: int, role: str) -> None:
        if folder.name == name and not first:
            first.append(n)
        if folder.name != name or n == first[0]:
            return review(folder, n, role)
        text = verdict(factory, role)
        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

    return once, arbitrate


def _asking_more(folder: Path, k: int, role: str) -> None:
    """A patch round's reviewers: behaviour asks for something new each round, never what an
    earlier round asked, so no loop of 581's halts the train."""
    asks = role == "behaviour"
    text = (
        verdict(factory, role, "CHANGES", (f"bb.txt:1: say more, part {k + 1}",)) if asks else None
    )
    reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
    reply.write_text(text or verdict(factory, role), encoding="utf-8")


def _adding_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that makes each round's kept change as a line of its own in `bb.txt`, so every
    round has code for its reviewers to read (651 R7)."""
    with (tree / "bb.txt").open("a", encoding="utf-8", newline="\n") as f:
        f.write(f"more, part {k}\n")
    return "Said more in bb.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"


def _round_called(tmp_path: Path, capsys, marshal, n: int = 3, **more) -> tuple[Path, list, list]:
    """A person's train of `n` whose change 2's landing round keeps a line, and whose patch round
    for it keeps a new one: the reading asks the marshal (`round`) before a second round."""
    root, trees = _three(tmp_path, check="true", n=n)
    _begin(root, capsys, "person")
    review, arbitrate = _keeping_once(trees[1].name)
    readings = drive_train(
        factory, root, capsys, review=review, arbitrate=arbitrate, builder=_adding_more,
        patch_review=_asking_more, patch_arbitrate=_keeping_all, marshal=marshal, **more,
    )  # fmt: skip
    return root, trees, readings


def _after_round_call(readings: list[dict]) -> tuple[int, dict]:
    """The index of the reading that named the `round` call, and the reading after it."""
    at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "round")
    return at, readings[at + 1]


@needs_uv
def test_a_continue_ruling_takes_the_rules_step(tmp_path, capsys) -> None:
    """596 R10, R8 (a): a change whose train round kept a line asks the marshal (`round`) before
    the train opens its second round, never before its first; `CONTINUE` takes the rule's step,
    that second round, recorded `acted`."""
    marshal = _ruling(round="RULING: CONTINUE\nWHY: one more round should do it\n")
    patches: list[dict] = []

    def second(r: dict) -> bool:
        patches.extend([r] if r["next"] == "patch" else [])
        return len(patches) == 2

    root, trees, readings = _round_called(tmp_path, capsys, marshal, until=second)
    name = trees[1].name
    steps = [(r["next"], r.get("why")) for r in readings]
    first = steps.index(("patch", None))
    assert ("marshal", "round") not in steps[:first], "never before its first round"
    at, after = _after_round_call(readings)
    assert readings[at]["change"] == name and readings[at]["failure"] == f"kept {name} patch-1"
    assert (after["next"], after["change"]) == ("patch", name), after
    [said] = after["marshal"]
    assert (said["why"], said["ruling"], said["outcome"]) == ("round", "CONTINUE", "acted"), said
    assert "OUTCOME: acted" in _checked(root, name, said["call"])


@needs_uv
def test_a_put_back_lands_the_rest_without_it(tmp_path, capsys, monkeypatch) -> None:
    """596 R10, R14, R15: `PUT BACK 002` at a `round` call ejects change 2, `cause` `marshal`, its
    reason the marshal's `WHY` naming `/sdlc-factory:build 002` then `/sdlc-factory:land 002`; the
    loop takes that ejection itself; the rest re-stack and are gated again before any close and
    land; the call's checked record says it acted; the change's `eject` record and its
    `ejections.jsonl` row (`cause` `marshal`) are amended in, and `status` puts it under Needs
    you."""
    why = "its review keeps asking for more, and it holds the others up"
    marshal = _ruling(round=f"RULING: PUT BACK 002\nWHY: {why}\n")
    root, trees, readings = _round_called(tmp_path, capsys, marshal)
    names = [t.name for t in trees]
    at, after = _after_round_call(readings)
    reason = factory.train.MARSHAL_PUT_BACK.format(why=why, num="002")
    assert (after["next"], after["change"], after["cause"]) == ("eject", names[1], "marshal")
    assert (
        after["reason"] == reason
        and "/sdlc-factory:build 002, then /sdlc-factory:land 002" in reason
    )
    groups, stopped = factory.train._run_plan(root, after)
    assert stopped is None and groups == [[(["train", "--eject", names[1]], root)]], groups
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [names[0], names[2]], last
    assert last["ejected"] == [{"change": names[1], "reason": reason, "cause": "marshal"}], last
    steps = [(r["next"], r.get("change")) for r in readings]
    rest = steps[at + 2 :]
    assert rest.index(("gate", names[2])) < rest.index(("close", names[0])), "gated again first"
    checked = _checked(root, names[1], after["marshal"][0]["call"])
    assert f"RULING: PUT BACK 002\nWHY: {why}\n" in checked and "OUTCOME: acted" in checked
    rel = f".sdlc/work/{names[1]}"
    step = factory.run_records.read_land_step(
        _git(trees[1], "show", f"HEAD:{rel}/{factory.run_records.LAND_STEP.as_posix()}")
    )
    assert step["step"] == "eject" and step["problems"] == [f"ejected from the train: {reason}"]
    rows = [
        json.loads(x)
        for x in _git(trees[1], "show", f"HEAD:{rel}/runs/ejections.jsonl").splitlines()
    ]
    assert [r["cause"] for r in rows] == ["marshal"], rows
    monkeypatch.chdir(root)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "status"])
    capsys.readouterr()
    assert sdlc.main() == 0
    said = capsys.readouterr().out
    needs = said.split("■ Needs you", 1)[1].split("■ ", 1)[0]
    assert re.search(r"(?m)^    002  ", needs), said


@needs_uv
def test_a_stop_ruling_stops_for_the_person(tmp_path, capsys) -> None:
    """596 R10: `STOP` at a `round` call stops the train for the person, its reason the marshal's
    `WHY`, and the loop's plan halts there; nothing more lands."""
    marshal = _ruling(round="RULING: STOP\nWHY: the person should say whether bb is worth it\n")
    root, trees, readings = _round_called(tmp_path, capsys, marshal)
    at, after = _after_round_call(readings)
    why = "the marshal stopped the train: the person should say whether bb is worth it"
    assert (after["next"], after.get("reason")) == ("stop", why), after
    assert not any(r.get("next") == "close" for r in readings) and after["landed"] == [], after
    groups, stopped = factory.train._run_plan(root, after)
    assert groups is None and stopped["reason"] == why, stopped


@needs_uv
def test_an_order_ruling_restacks_and_gates_again(tmp_path, capsys) -> None:
    """596 R10: `ORDER 002, 001, 003` at a `round` call replaces the live order; the round the
    rule named is never opened, the changes re-stack in the new order and are gated again before
    any close, and land in it."""
    marshal = _ruling(round="RULING: ORDER 002, 001, 003\nWHY: land bb first, alone\n")
    root, trees, readings = _round_called(tmp_path, capsys, marshal)
    names = [t.name for t in trees]
    at, after = _after_round_call(readings)
    assert after["order"] == [names[1], names[0], names[2]], after
    assert after["marshal"][0]["outcome"] == "acted", after
    steps = [(r["next"], r.get("change")) for r in readings]
    rest = steps[at + 1 :]
    assert ("patch", names[1]) not in rest, "the rule's step dropped"
    first_close = next(i for i, s in enumerate(rest) if s[0] == "close")
    assert ("stack", names[0]) in rest[:first_close], rest
    assert any(s[0] == "gate" for s in rest[:first_close]), rest
    assert readings[-1]["landed"] == [names[1], names[0], names[2]], readings[-1]


def _strip_marshal(root: Path) -> None:
    """The train under way as a state from before the marshal holds it: no `marshal`, `failures`
    or `depends_on` keys (596 R19)."""
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state.pop("marshal")
    state.pop("failures")
    for mine in state["changes"].values():
        mine.pop("depends_on")
    path.write_text(json.dumps(state), encoding="utf-8")


@needs_uv
def test_with_no_marshal_reply_the_train_lands_as_today(tmp_path, capsys, monkeypatch) -> None:
    """596 R12: a marshal whose session fails (the fake `claude` exiting 1) never stops the loop:
    the next reading records the call answered by nobody and takes the rule's step, and the batch
    lands in the order a train with no marshal lands it; with no reply to a red tip's fault call
    either, a red middle change is bisected and patched, and lands as with no marshal."""
    root, trees = _three(tmp_path, check="true")
    calls = fake_claude(tmp_path, monkeypatch, {"marshal": {"exit": 1}})
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [t.name for t in trees], "land-check's order"
    assert [(m["why"], m["outcome"]) for m in out["marshal"]] == [("plan", "fell back: no reply")]
    assert [c["agent"] for c in calls()].count("marshal") == 1, "never asked again"

    landed = {}
    for side in ("none", "before"):
        where = tmp_path / side
        where.mkdir()
        root, trees = _red_middle(where)
        _begin(root, capsys, "person")
        if side == "before":
            _strip_marshal(root)
        readings = drive_train(factory, root, capsys, builder=_fixing, marshal=lambda r: None)
        assert readings[-1]["next"] == "done", readings[-1]
        landed[side] = (readings[-1]["landed"], readings[-1]["ejected"])
        said = [m for r in readings for m in r["marshal"]]
        assert all(m["outcome"] == "fell back: no reply" for m in said), said
        if side == "none":
            assert {m["why"] for m in said} == {"plan", "fault"}, said
    assert landed["none"] == landed["before"] and landed["none"][0] == [t.name for t in trees]


@needs_uv
def test_an_unvouched_ruling_stops_the_train(tmp_path, capsys) -> None:
    """596 R13: a reply at the call's path that the records ledger doesn't vouch for is never
    read: the train stops, naming the file, and the call is recorded stopped."""
    root, trees, reading = _marshal_called(tmp_path, capsys)
    folder = _folder(trees[0])
    reply = folder / reading["reply"]
    reply.parent.mkdir(parents=True, exist_ok=True)
    reply.write_text("RULING: ORDER 002, 001\nWHY: forged\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_train, root)
    rel = f"{trees[0].name}/runs/marshal-1.md"
    assert out["next"] == "stop" and out["reason"].startswith(f"{rel} isn't a record"), out
    assert out["order"] == [t.name for t in trees], "never acted on"
    [said] = out["marshal"]
    assert said["ruling"] is None and said["outcome"].startswith(f"stopped: {rel}"), said


def _crafted(root: Path, failures: list[dict], last_patch: str | None) -> None:
    """The train's state given earlier failure rows and the change patched last, as a train whose
    rounds ran before would hold them."""
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state.update(failures=failures, last_patch=last_patch)
    path.write_text(json.dumps(state), encoding="utf-8")


@needs_uv
def test_a_repeated_patcher_and_broken_pair_calls_the_marshal(tmp_path, capsys) -> None:
    """596 R8 (b): a failure whose pair (the change patched last, the change it hit) the train
    recorded before, two different changes, asks the marshal (`loop`) before the rule's step, here
    once A's patch broke B and B's broke A, then A's breaks B again; the same failure with no such
    pair earlier, or a pair of one change with itself, asks nothing and patches."""
    rows = {}
    for side, (earlier, last) in {
        "loop": (["001-aa", "002-bb"], "001-aa"),
        "none": ([], "001-aa"),
        "self": (["002-bb", "002-bb"], "002-bb"),
    }.items():
        where = tmp_path / side
        where.mkdir()
        root, trees = _three(where, check="true", n=2)
        _begin(root, capsys, "person")
        drive_train(factory, root, capsys, until=lambda r: r["next"] == "commit")
        a, b = (t.name for t in trees)
        failures = [
            {"key": "gate 002-bb/build/land-1.gate.md attempt 1", "cause": "gate",
             "hit": earlier[1], "after": earlier[0]},
            {"key": "gate 001-aa/build/land-1.gate.md attempt 2", "cause": "gate",
             "hit": a, "after": b},
        ] if side == "loop" else ([{"key": "k", "cause": "gate", "hit": b, "after": b}]
                                  if side == "self" else [])  # fmt: skip
        _crafted(root, failures, last)
        review, arbitrate = _keeping_once(b)
        readings = drive_train(
            factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,
            marshal=_ruling(loop="RULING: CONTINUE\nWHY: once more\n"),
            until=lambda r: r["next"] == "patch",
        )  # fmt: skip
        rows[side] = [(r["next"], r.get("why"), r.get("failure")) for r in readings]
    asked = [s for s in rows["loop"] if s[0] == "marshal" and s[1] != "plan"]
    assert asked == [("marshal", "loop", "review 002-bb land-1")], rows["loop"]
    for side in ("none", "self"):
        assert not [s for s in rows[side] if s[0] == "marshal"], (side, rows[side])


@needs_uv
def test_a_second_resolution_calls_the_marshal(tmp_path, capsys) -> None:
    """596 R8 (c): a change whose stack conflict the resolver already resolved in this train,
    which conflicts again once the base moves under the train, asks the marshal (`resolution`)
    before the resolver runs a second time; its first resolution, and the first change's own
    first, ask nothing; `CONTINUE` takes the rule's step, the resolver, and the batch lands."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    marshal = _ruling(resolution="RULING: CONTINUE\nWHY: resolve it again\n")

    def resolve(tree: Path, files: list[str]) -> None:
        assert files == ["README.md"], files
        own = "first's" if tree == trees[0] else "second's"
        (tree / "README.md").write_text(f"base's one, {own}\ntwo\nthree\n", encoding="utf-8")

    readings = drive_train(factory, root, capsys, resolve=_resolving, marshal=marshal,
                           until=lambda r: r["next"] == "close")  # fmt: skip
    assert [r["why"] for r in marshal.seen] == ["plan"], "a first resolution asks nothing"
    (root / "README.md").write_text("base's one\ntwo\nthree\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "the base moves under the train")
    readings += drive_train(factory, root, capsys, resolve=resolve, marshal=marshal)
    steps = [(r["next"], r.get("change"), r.get("why")) for r in readings]
    second = trees[1].name
    assert ("marshal", second, "resolution") in steps, steps
    at = steps.index(("marshal", second, "resolution"))
    assert steps[at + 1] == ("resolve", second, None), steps
    assert [s for s in steps if s[2] == "resolution"] == [steps[at]], "once"
    assert readings[at]["failure"].startswith(f"conflict {second} land-"), readings[at]
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]


@needs_uv
def test_each_failure_records_who_broke_whom(tmp_path, capsys) -> None:
    """596 R9: each failure is recorded once, keyed so a rereading adds nothing: a red the bisect
    lays on a change (`gate`), a landing round that stops with kept lines (`review`) and a stack
    conflict the resolver must resolve (`conflict`), each with the change it hit and the train
    round amended most recently before it (`after`, none before any); a replayed conflict is no
    failure."""
    root, trees = _red_middle(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    review, arbitrate = _keeping_once(names[2])
    patches: list[str] = []

    def second(r: dict) -> bool:
        patches.extend([r["change"]] if r["next"] == "patch" else [])
        return len(patches) == 2

    drive_train(factory, root, capsys, builder=_fixing, review=review, arbitrate=arbitrate,
                until=second)  # fmt: skip
    rows = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
    assert [(r["cause"], r["hit"], r["after"]) for r in rows] == [
        ("gate", names[1], None),
        ("review", names[2], names[1]),
    ], rows
    assert rows[0]["key"].startswith(f"gate {names[2]}/build/land-1.gate.md"), rows
    assert rows[1]["key"] == f"review {names[2]} land-2", "its round as re-stacked on the patch"
    for _ in range(2):
        _run(capsys, factory.train.cmd_train, root)
    again = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
    assert again == rows, "a rereading records nothing twice"

    other = tmp_path / "conflict"
    other.mkdir()
    flag = other / "red"
    flag.write_text("red\n", encoding="utf-8")
    root, trees = _conflicting(other, check=_red_while(flag))
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(factory.train, "TRAIN_PATCHERS", ())  # ejects a gate's fault, as autopilot's
        _begin(root, capsys)
        drive_train(factory, root, capsys, resolve=_resolving,
                    until=lambda r: r["next"] == "gate")  # fmt: skip
        rows = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
        assert [(r["key"], r["cause"], r["hit"], r["after"]) for r in rows] == [
            (f"conflict {trees[1].name} land-1", "conflict", trees[1].name, None)
        ], rows
        drive_train(factory, root, capsys, resolve=_resolving)
    flag.unlink()
    _begin(root, capsys, "person", trees[1].name)
    readings = drive_train(factory, root, capsys, resolve=_no_resolver,
                           until=lambda r: r["next"] == "review")  # fmt: skip
    assert [r["replayed"] for r in readings if r["next"] == "resolve"] == [True], readings
    assert json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"] == []


def _red_saying(where: Path, cc: dict | None = None) -> tuple[Path, list[Path]]:
    """`_red_middle()` with a check that says what it refuses (`FAIL bad.txt`), the red tip's
    output the marshal quotes; `cc` is what change 3 writes."""
    root = _repo(where, SAYS_FAIL)
    trees = [
        _ready(root, "aa", {"aa.txt": "aa\n"}),
        _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
        _ready(root, "cc", cc or {"cc.txt": "cc\n"}),
    ]
    return root, trees


FAULT_BB = (
    "RULING: FAULT 002\nWHY: bb adds bad.txt, which the check refuses\nEVIDENCE: FAIL bad.txt\n"
)


def _bisect_gates(readings: list[dict], upto: int) -> list[dict]:
    """The gates of a prefix below the tip among `readings[:upto]`: the bisect's."""
    return [
        r for r in readings[:upto] if r["next"] == "gate" and r.get("prefix", 0) < r.get("of", 0)
    ]


@needs_uv
def test_a_quoted_fault_skips_the_bisect(tmp_path, capsys) -> None:
    """596 R24: a red tip with three live changes asks the marshal (`fault`) before any bisect; a
    `FAULT 002` whose evidence is a line of the red output naming a path only change 2 edits is
    accepted: change 2's patch round opens on the tip's red, no bisect gate runs, the failure is
    recorded on change 2, the patch prompt names the red where it is, the call's record says the
    bisect was skipped, and the tip is gated again before any close."""
    root, trees = _red_saying(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    marshal = _ruling(fault=FAULT_BB)
    readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal,
                           until=lambda r: r["next"] == "patch-build")  # fmt: skip
    at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
    call = readings[at]
    assert call["change"] == names[2] and call["failure"].startswith(f"gate {names[2]}/build/")
    patch = readings[at + 1]
    assert (patch["next"], patch["change"], patch.get("cause")) == ("patch", names[1], "gate"), (
        patch
    )
    assert not _bisect_gates(readings, len(readings)), "no bisect gate"
    rows = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
    assert [(r["key"], r["cause"], r["hit"]) for r in rows] == [(call["failure"], "gate", names[1])]
    prompt, _, _ = factory.patch_round._patch_task(trees[1], _folder(trees[1]), "patch", "builder")
    red = _folder(trees[2]) / patch["gate"]["file"].split("/", 1)[1]
    assert f"read {red.as_posix()}, fix" in prompt, prompt
    checked = _checked(root, names[2], call["call"])
    assert "EVIDENCE: FAIL bad.txt\n" in checked and "OUTCOME: acted, bisect skipped" in checked
    rest = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal)
    steps = [(r["next"], r.get("change")) for r in rest]
    first_close = next(i for i, s in enumerate(steps) if s[0] == "close")
    assert ("gate", names[2]) in steps[:first_close], "the tip gated again"
    assert rest[-1]["next"] == "done" and rest[-1]["landed"] == names, rest[-1]


@pytest.mark.portable
def test_fault_evidence_is_a_whole_line_of_its_length(monkeypatch) -> None:
    """596 R24, as D3 answered: each `EVIDENCE:` line must be a whole line of the red output,
    stripped, and no shorter than `EVIDENCE_MIN`, in `_fault_refusal()` and `_fault_said()` alike:
    a short line (`FAIL`), or a part of a longer one, is refused even though the output holds it;
    the whole line, indented in the output or not, is taken. 614 R19: so in a two-change `FAULT`'s
    proof of each change (`_fault_proof()`) and in a pair's rerun (`_pair_rerun()`)."""
    train = factory.train
    whole = "FAIL tests/test_bad.py::test_it - assert 1 == 2"
    tail = ["FAIL", f"   {whole}  ", "Error: tests/test_bad.py"]
    monkeypatch.setattr(train, "_red_tail", lambda *a: tail)
    monkeypatch.setattr(train, "_own_reds", lambda *a: [])
    monkeypatch.setattr(train, "train_live", lambda state: ["001-aa", "002-bb"])
    edits = {"001-aa": {"aa.txt"}, "002-bb": {"tests/test_bad.py"}}
    monkeypatch.setattr(train, "_own_paths", lambda state, trees, n: edits[n])
    call = {"red": {"file": "002-bb/build/land-1.gate.md", "attempt": 1}}

    def refused(line: str) -> str | None:
        return train._fault_refusal({}, {}, call, "002-bb", [line])

    def said(line: str) -> bool:
        state = {"marshal": {"calls": [
            {"outcome": "acted", "kind": "FAULT", "evidence": [line]},
        ]}}  # fmt: skip
        return train._fault_said(state, {}, call["red"])

    assert refused(whole) is None and said(whole)
    assert refused(f"  {whole} ") is None and said(f"  {whole} ")
    assert refused("FAIL") == (
        f"EVIDENCE 'FAIL' is shorter than {train.EVIDENCE_MIN} characters: quote a whole line"
    )
    assert not said("FAIL")
    part = "FAIL tests/test_bad.py"
    assert refused(part) == (
        f"EVIDENCE {part!r} isn't a whole line of the red output of "
        "002-bb/build/land-1.gate.md attempt 1"
    )
    assert not said(part)

    # 614 R19: a two-change `FAULT`'s proof (R2) and the pair's rerun (R9) read lines the same way.
    both = ["001-aa", "002-bb"]
    assert train._fault_proof({}, {}, call, both, [whole]) == ({"002-bb": [whole]}, None)
    assert "shorter than" in train._fault_proof({}, {}, call, both, ["FAIL"])[1]
    assert "isn't a whole line" in train._fault_proof({}, {}, call, both, [part])[1]
    trees = {"002-bb": Path("002-bb")}
    paired = {1: {"paired_below": "001-aa"}}
    monkeypatch.setattr(factory.patch_round, "train_rounds", lambda *a: paired)
    monkeypatch.setattr(factory.patch_round, "patch_amended", lambda *a: {1: "x"})
    monkeypatch.setattr(factory, "work_rel", lambda tree: Path(".sdlc/work"))

    def rerun(line: str) -> str | None:
        state = {"by": "person", "marshal": {"calls": [
            {"outcome": "acted", "kind": "FAULT", "evidence": [line], "faults": both},
        ]}}  # fmt: skip
        return train._pair_rerun(state, trees, call["red"], both)

    assert rerun(whole) == "002-bb" and rerun(f"  {whole} ") == "002-bb"
    assert rerun("FAIL") is None and rerun(part) is None


@needs_uv
def test_a_fault_quoting_a_line_not_in_the_red_still_bisects(tmp_path, capsys) -> None:
    """596 R24: a `FAULT` whose `EVIDENCE:` line isn't word for word in the red attempt's output
    is refused, its reason recorded, and the red tip is bisected as today."""
    root, trees = _red_saying(tmp_path)
    _begin(root, capsys, "person")
    marshal = _ruling(fault="RULING: FAULT 002\nWHY: bb\nEVIDENCE: FAIL tests/bb.txt\n")
    readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal,
                           until=lambda r: r["next"] == "patch")  # fmt: skip
    at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
    said = readings[at + 1]["marshal"][0]
    assert said["outcome"].startswith(
        "fell back: EVIDENCE 'FAIL tests/bb.txt' isn't a whole line of the red output"
    )
    assert _bisect_gates(readings, len(readings)), "bisected"
    assert readings[-1]["change"] == trees[1].name


@needs_uv
def test_a_fault_on_a_path_another_live_change_edits_still_bisects(tmp_path, capsys) -> None:
    """596 R24: a `FAULT 002` quoting a red line that names a path another live change edits too
    (README.md, which changes 1 and 2 both edit), and that no vouched red of change 2's own holds,
    is refused and the tip bisected; the same line held by a vouched red in change 2's own folder,
    from an earlier train, is accepted."""
    for side in ("shared", "own"):
        where = tmp_path / side
        where.mkdir()
        root = _repo(where, 'if test -f bad.txt; then echo "FAIL README.md"; exit 1; fi')
        trees = [
            _ready(root, "aa", {"aa.txt": "aa\n", "README.md": "aa's one\ntwo\nthree\n"}),
            _ready(root, "bb", {"bad.txt": "bad\n", "README.md": "one\ntwo\nbb's three\n"}),
            _ready(root, "cc", {"cc.txt": "cc\n"}),
        ]
        if side == "own":
            folder = _folder(trees[1])
            text = (
                "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: check\nExit: 1\n\n"
                "Last 20 lines of its output:\n\n    FAIL README.md\n"
            )  # an earlier train's
            record = folder / "build" / "land-0.gate.md"
            factory._vouch(trees[1], folder, record, text)
            record.write_text(text, encoding="utf-8")
        _begin(root, capsys, "person")
        fault = "RULING: FAULT 002\nWHY: bb's README\nEVIDENCE: FAIL README.md\n"
        readings = drive_train(factory, root, capsys, builder=_fixing, marshal=_ruling(fault=fault),
                               until=lambda r: r["next"] == "patch")  # fmt: skip
        at = next(i for i, r in enumerate(readings) if r.get("why") == "fault")
        said = readings[at + 1]["marshal"][0]
        if side == "shared":
            assert said["outcome"] == (
                f"fell back: EVIDENCE 'FAIL README.md' is in no red gate of {trees[1].name}'s own "
                f"and names no path only {trees[1].name} edits"
            ), said
            assert _bisect_gates(readings, len(readings)), "bisected"
        else:
            assert said["outcome"] == "acted", said
            assert not _bisect_gates(readings, len(readings)), "not bisected"
            assert readings[-1]["change"] == trees[1].name


@needs_uv
def test_the_same_evidence_red_after_the_round_bisects(tmp_path, capsys) -> None:
    """596 R24: a red after the accepted fault's round that still holds a line given as evidence
    for it gets no second `fault` call: it is bisected as today."""
    root, trees = _red_saying(tmp_path)
    config = root / ".sdlc" / "config.toml"
    config.write_text(config.read_text("utf-8") + 'round_check = "true"\n', encoding="utf-8")
    _git(root, "commit", "-q", "-am", "a narrow round check: only the train's gate sees the red")
    _begin(root, capsys, "person")
    marshal = _ruling(fault=FAULT_BB)
    patches: list[dict] = []

    def second(r: dict) -> bool:
        patches.extend([r] if r["next"] == "patch" else [])
        return len(patches) == 2

    readings = drive_train(factory, root, capsys, builder=_adding, marshal=marshal, until=second)
    assert [r["why"] for r in marshal.seen].count("fault") == 1, "no second fault call"
    end = next(i for i, r in enumerate(readings) if r["next"] == "patch-end")
    assert _bisect_gates(readings[end:], len(readings) - end), "the second red bisected"
    assert patches[1]["change"] == trees[1].name, patches[1]


@needs_uv
def test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun(tmp_path, capsys, monkeypatch):
    """596 R18: a `train --cancel` asked while the marshal's step runs lets it finish and file its
    reply, then the loop exits `cancel` with the ruling unread; the rerun reads it, acts on it
    (here an `ORDER`) and lands the batch in that order, never asking the marshal again."""
    root, trees = _three(tmp_path, check="true", n=2)
    cancel = [sys.executable, str(SCRIPT), "train", "--cancel"]
    calls = fake_claude(tmp_path, monkeypatch, {
        "marshal": {"run": cancel, "reply": "RULING: ORDER 002, 001\nWHY: bb first\n"},
    })  # fmt: skip
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "cancel", out
    assert (_folder(trees[0]) / "runs" / "marshal-1.md").is_file(), "its reply filed"
    [call] = factory.read_train(root)["marshal"]["calls"]
    assert call["outcome"] is None, "the ruling unread"
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert [(m["ruling"], m["outcome"]) for m in out["marshal"]] == [("ORDER 002, 001", "acted")]
    assert out["landed"] == [trees[1].name, trees[0].name], out
    assert [c["agent"] for c in calls()].count("marshal") == 1, "never asked again"


@needs_uv
def test_autopilots_train_meets_the_marshals_checks(tmp_path, capsys, monkeypatch) -> None:
    """596 R20: in a train `--by autopilot` the plan is checked as any other, a refused one
    keeping `land-check`'s order; a red tip asks the marshal (`fault`) before any bisect, and an
    accepted fault ejects the change (`cause` `gate`) with no patch round; a landing round's kept
    lines eject as before, with no call; no patch round's ask appears anywhere."""
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    root, trees = _red_saying(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "autopilot")
    marshal = _ruling(plan="RULING: ORDER 003, 002\nWHY: leave aa out\n", fault=FAULT_BB)
    readings = drive_train(factory, root, capsys, marshal=marshal)
    plan = readings[1]["marshal"][0]
    assert plan["outcome"] == f"fell back: ORDER leaves out {names[0]}, which is live", plan
    at = next(i for i, r in enumerate(readings) if r.get("why") == "fault")
    after = readings[at + 1]
    assert (after["next"], after["change"], after["cause"]) == ("eject", names[1], "gate"), after
    assert "the marshal laid it on" in after["reason"], after
    assert not _bisect_gates(readings, at + 1), "no bisect before the eject"
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [names[0], names[2]], last
    assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]

    other = tmp_path / "other"
    other.mkdir()
    root, trees = _three(other, check="true")
    _begin(root, capsys, "autopilot")
    review, arbitrate = _keeping(trees[1].name)
    marshal = _ruling()
    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate,
                           marshal=marshal)  # fmt: skip
    assert [r["why"] for r in marshal.seen] == ["plan"], "no call on a kept line"
    assert [(e["change"], e["cause"]) for e in readings[-1]["ejected"]] == [
        (trees[1].name, "review")
    ]
    assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]


# ---------------------------------------------------------------- 604: the marshal adds a change


def _ruling_adding(*idents: str, ruling: str = "RULING: CONTINUE\nWHY: as planned\n") -> str:
    """A marshal's reply that takes `ruling` and adds each of `idents`."""
    return ruling + "".join(f"ADD: {i}\n" for i in idents)


def _of_two(
    tmp_path: Path, capsys, by: str = "person", config: str | None = None, light: bool = True
) -> tuple:
    """A train of two begun `by`, with the base branch's `config` appended to its own first,
    then a third change, 003, become ready since: the root, the three worktrees, their names; a
    `config` with a `[review]` table of its own passes `light=False`."""
    root, trees = _three(tmp_path, check="true", n=2, light=light)
    if config:
        path = root / ".sdlc" / "config.toml"
        path.write_text(path.read_text(encoding="utf-8") + config, encoding="utf-8")
        _git(root, "commit", "-qam", "the base's config")
    _begin(root, capsys, by)
    trees.append(_ready(root, "cc", {"cc.txt": "cc\n"}))
    return root, trees, [t.name for t in trees]


def _adds(readings: list[dict]) -> list[dict]:
    """Every addition the readings settled, as `{change, outcome}`."""
    return [a for r in readings for m in r.get("marshal") or [] for a in m.get("adds") or []]


def _landed_line(root: Path, name: str) -> str:
    """The `Sdlc-Landed:` line of change `name`'s own commit on the base branch."""
    body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    return next(ln for ln in body.splitlines() if ln.startswith("Sdlc-Landed:"))


@needs_uv
def test_the_marshal_adds_a_change_that_became_ready(tmp_path, capsys, monkeypatch) -> None:
    """604 R9, R11, R12: a person's train of two, a third change ready since it began, and the
    plan's `ADD: 003`: 003 joins on top, the next reading names its `commit` `by: auto`, 001 and
    002 never stack again, the tip is gated with 003 on it, all three land in order, 001's and
    002's commits say `by=person` and 003's `by=auto joined=mid-train`; the checked record, the
    reading's `adds` and the loop's exit JSON say it joined."""
    root, trees, names = _of_two(tmp_path, capsys)
    marshal = _ruling(plan=_ruling_adding("003"))
    at_commit = lambda r: (r["next"], r["change"]) == ("commit", names[2])  # noqa: E731
    readings = drive_train(factory, root, capsys, marshal=marshal, until=at_commit)
    settled = next(r for r in readings if r["marshal"])
    assert settled["marshal"][0]["adds"] == [{"change": names[2], "outcome": "joined"}], settled
    assert settled["order"] == names, settled
    commit = readings[-1]
    assert commit["by"] == "auto", commit
    groups, stopped = factory.train._run_plan(root, commit)
    assert stopped is None and groups == [[(["land", names[2], "--by", "auto"], trees[2])]]
    mine = factory.read_train(root)["changes"][names[2]]
    assert (mine["by"], mine["joined"]) == ("auto", {"call": 1, "on": names[0]}), mine
    assert f"ADD: {names[2]}: joined\n" in _checked(root, names[0], 1)
    fake_claude(tmp_path, monkeypatch)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == names and out["joined"] == [names[2]] and out["next"] == [], out
    steps = [r["next"] + " " + (r["change"] or "") for r in readings] + [
        ln.removeprefix("train: ") for ln in err.splitlines() if ln.startswith("train: ")
    ]
    for name in names[:2]:
        assert steps.count(f"stack {name}") <= 1, (name, steps)
    assert f"gate {names[2]}" in steps, steps
    assert [_landed_line(root, n).split()[1] for n in names[:2]] == ["by=person", "by=person"]
    assert _landed_line(root, names[2]).startswith("Sdlc-Landed: by=auto joined=mid-train"), (
        _landed_line(root, names[2])
    )


@needs_uv
def test_an_addition_outside_the_newly_ready_is_refused(tmp_path, capsys, monkeypatch) -> None:
    """604 R2: an addition is refused, each with its own reason, when it names a change the
    person's batch left out at begin, one in the train already (ejected earlier), one committed to
    land outside the train, one an open instruction names, or one not ready; the train lands its
    batch unchanged."""
    root = _repo(tmp_path, "true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb", "cc", "dd")]
    _begin(root, capsys, "person", "001", "002", "003")
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["changes"][trees[2].name]["ejected"] = "its gate is red"
    state["ejections"].append({"change": trees[2].name, "reason": "its gate is red",
                               "cause": "gate", "first": False})  # fmt: skip
    path.write_text(json.dumps(state), encoding="utf-8")
    landed = _ready(root, "ee", {"ee.txt": "ee\n"})
    assert _run(capsys, factory.landing.cmd_land, landed, "005", "auto")[0] == 0
    held = _ready(root, "ff", {"ff.txt": "ff\n"})
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
    (root / factory.INSTRUCTION_FILE).parent.mkdir(parents=True, exist_ok=True)
    (root / factory.INSTRUCTION_FILE).write_text("hold 006 until Monday\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_instruct, root, "006", None)
    assert code == 0, out
    assert sdlc.cmd_new(root, "gg", 1, None, worktree=True) == 0
    marshal = _ruling(plan=_ruling_adding("004, 003", "005", "006", "007"))
    readings = drive_train(factory, root, capsys, marshal=marshal)
    names = [t.name for t in trees]
    assert _adds(readings) == [
        {"change": names[3], "outcome": f"refused: {names[3]} was ready when the train began, "
                                        "and the person's yes left it out"},
        {"change": names[2], "outcome": f"refused: {names[2]} is in this train already (ejected)"},
        {"change": landed.name, "outcome": f"refused: {landed.name} was committed to land "
                                           "outside this train"},
        {"change": held.name, "outcome": f"refused: an open instruction names {held.name} "
                                         f"({out['id']})"},
        {"change": "007", "outcome": "refused: 007 isn't ready to land"},
    ]  # fmt: skip
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == names[:2], last
    assert all(r["order"] == names[:3] for r in readings), "the order never grew"


def test_a_join_check_reads_a_state_with_no_ready_at_begin(tmp_path) -> None:
    """623: `_join_refusal()` on a state with no `ready_at_begin` gives its own answer, here that
    the ready change may be checked, never a `TypeError`."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    ready = factory.parking.ready(root)
    r, why = factory.train._join_refusal({"order": []}, ready, [], "001")
    assert why is None and r["change"] == tree.name, (r, why)


@needs_uv
def test_an_addition_with_a_signal_is_proposed_for_the_next_landing(
    tmp_path, capsys, monkeypatch
) -> None:
    """604 R3, R12: a change that became ready and touches a sensitive path is never added: it is
    proposed for the next landing with its signal, in the call's checked record, the loop's
    progress line and its exit JSON's `next`, and nothing is written in its folder; the train
    lands its batch."""
    root, trees, names = _of_two(
        tmp_path, capsys, config='\n[review]\nsensitive = ["cc.txt"]\n', light=False
    )
    fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": _ruling_adding("003")}})
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == names[:2] and out["joined"] == [], out
    why = "touches sensitive paths: cc.txt"
    assert out["next"] == [{"change": names[2], "why": why}], out
    said = f"proposed for the next landing: {why}"
    assert out["marshal"][0]["adds"] == [{"change": names[2], "outcome": said}], out
    assert f"train: ADD {names[2]}: {said}" in err, err
    assert f"ADD: {names[2]}: {said}\n" in _checked(root, names[0], 1)
    assert not (_folder(trees[2]) / "runs" / "land-step.md").exists()


@needs_uv
def test_with_land_auto_off_nothing_joins(tmp_path, capsys) -> None:
    """604 R4: with `[land] auto` off on the base branch, every addition is proposed for the next
    landing, its reason the `auto_off` signal, and the train's order never grows."""
    root, trees, names = _of_two(tmp_path, capsys)
    (root / ".sdlc" / "factory.toml").write_text("[land]\nauto = false\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "auto off")
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    assert _adds(readings) == [{
        "change": names[2],
        "outcome": "proposed for the next landing: land.auto is off on the base branch",
    }]  # fmt: skip
    assert all(names[2] not in r["order"] for r in readings), "the order never grew"
    assert readings[-1]["landed"] == names[:2], readings[-1]


@needs_uv
def test_an_addition_whose_dependency_is_still_open_is_refused(tmp_path, capsys) -> None:
    """604 R5: an addition whose `depends_on:` names a change neither in this train nor closed on
    the base branch is refused, naming it; one depending on a live change of the train joins."""
    root, trees, names = _of_two(tmp_path, capsys)
    assert sdlc.cmd_new(root, "dd", 1, None, worktree=True) == 0
    _depends(trees[2], "004")
    after = _ready(root, "ee", {"ee.txt": "ee\n"})
    _depends(after, "001")
    readings = drive_train(
        factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003", "005"))
    )
    assert _adds(readings) == [
        {"change": names[2], "outcome": f"refused: {names[2]} depends on 004, which is neither in "
                                        "this train nor closed on main"},
        {"change": after.name, "outcome": "joined"},
    ]  # fmt: skip
    assert readings[-1]["landed"] == [*names[:2], after.name], readings[-1]


@needs_uv
def test_an_addition_past_the_batch_limit_is_refused(tmp_path, capsys) -> None:
    """604 R6: with `[land] batch = 2` and a train of two, an addition is refused, past the
    limit."""
    root, trees, names = _of_two(tmp_path, capsys)
    (root / ".sdlc" / "factory.toml").write_text("[land]\nbatch = 2\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a batch of two")
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    assert _adds(readings) == [{"change": names[2], "outcome": "refused: past [land] batch = 2"}]
    assert readings[-1]["landed"] == names[:2], readings[-1]


@needs_uv
def test_autopilots_train_takes_no_addition(tmp_path, capsys, monkeypatch) -> None:
    """604 R7: a train begun `--by autopilot` refuses every addition, and lands its batch."""
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    root, trees, names = _of_two(tmp_path, capsys, by="autopilot")
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    assert _adds(readings) == [
        {"change": names[2], "outcome": "refused: autopilot's train takes no addition"}
    ]
    assert readings[-1]["landed"] == names[:2], readings[-1]


@needs_uv
def test_a_stop_takes_no_addition(tmp_path, capsys) -> None:
    """604 R8: a call that ends in a stop takes none of its additions: a `STOP` ruling the train
    acts on, and a reply the records ledger doesn't vouch for."""
    made: list[Path] = []

    def marshal(reading: dict) -> str:
        if reading["why"] != "round":
            return "RULING: CONTINUE\nWHY: as planned\n"
        if not made:
            made.append(_ready(Path(reading["worktree"]).parents[2], "dd", {"dd.txt": "dd\n"}))
        return _ruling_adding(made[0].name, ruling="RULING: STOP\nWHY: the person's call\n")

    root, trees, readings = _round_called(tmp_path, capsys, marshal)
    at, after = _after_round_call(readings)
    assert after["next"] == "stop" and after["marshal"][0]["outcome"] == "acted", after
    assert after["marshal"][0]["adds"] == [] and made[0].name not in after["order"], after

    other = tmp_path / "unvouched"
    other.mkdir()
    root, trees, names = _of_two(other, capsys)
    reading = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")[-1]
    reply = _folder(trees[0]) / reading["reply"]
    reply.parent.mkdir(parents=True, exist_ok=True)
    reply.write_text(_ruling_adding("003"), encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert out["next"] == "stop" and out["marshal"][0]["adds"] == [], out
    assert names[2] not in factory.read_train(root)["order"]


@needs_uv
def test_an_addition_rides_on_a_fault_call(tmp_path, capsys) -> None:
    """604 R8, R9: at a red tip's `fault` call, a `FAULT 002` and an `ADD:` of a change that
    became ready while the train ran are both acted on: 002's patch round opens with no bisect,
    and the newcomer joins on top, committed `by=auto` and landed after the batch."""
    root, trees = _red_saying(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    made: list[Path] = []

    def marshal(reading: dict) -> str:
        if reading["why"] != "fault":
            return "RULING: CONTINUE\nWHY: as planned\n"
        if not made:
            made.append(_ready(root, "dd", {"dd.txt": "dd\n"}))
        return _ruling_adding(made[0].name.split("-")[0], ruling=FAULT_BB)

    readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal)
    at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
    said = readings[at + 1]["marshal"][0]
    assert said["outcome"] == "acted" and said["adds"] == [
        {"change": made[0].name, "outcome": "joined"}
    ], said
    steps = [(r["next"], r["change"]) for r in readings]
    assert steps[at + 1] == ("commit", made[0].name), "committed first, on top"
    patch = steps.index(("patch", names[1]))
    assert at < patch and not _bisect_gates(readings, patch), "patched with no bisect"
    assert readings[-1]["landed"] == [*names, made[0].name], readings[-1]
    assert _landed_line(root, made[0].name).startswith("Sdlc-Landed: by=auto joined=mid-train")


@needs_uv
def test_a_joined_change_refused_at_its_commit_leaves_the_train(tmp_path, capsys) -> None:
    """604 R10: a change that joined clear, then touched a sensitive path before its commit, is
    refused by its `land --by auto` readiness check: the reading takes it out of the train, with
    nothing of it committed, records it as proposed for the next landing with the refusal as the
    reason, and the train lands its batch, never ejecting it."""
    root, trees, names = _of_two(
        tmp_path, capsys, config='\n[review]\nsensitive = ["dd.txt"]\n', light=False
    )
    head = _git(trees[2], "rev-parse", "HEAD")
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")),
                           until=lambda r: bool(r["marshal"]))  # fmt: skip
    assert _adds(readings) == [{"change": names[2], "outcome": "joined"}]
    (trees[2] / "dd.txt").write_text("dd\n", encoding="utf-8")
    rest = drive_train(factory, root, capsys)
    assert not any(r["next"] == "eject" for r in rest), "never ejected"
    left = next(r for r in rest if names[2] not in r["order"])
    [proposed] = left["next_landing"]
    assert proposed["change"] == names[2], proposed
    assert proposed["why"].startswith("the gate is the person's: touches sensitive paths: dd.txt")
    assert rest[-1]["landed"] == names[:2] and rest[-1]["next"] == "done", rest[-1]
    assert _git(trees[2], "rev-parse", "HEAD") == head, "nothing of it committed"


@needs_uv
def test_the_marshal_prompt_lists_the_changes_that_may_join(tmp_path, capsys) -> None:
    """604 R15: the marshal's prompt lists, as a live change's line, each change that became ready
    since the train began and may join (here 004: not 003, which the person left out at begin),
    and its plan part says an `ADD:` line may follow the ruling; with none it says `none` and why,
    a train autopilot began or one begun before 604 saying so."""
    root = _repo(tmp_path, "true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb", "cc")]
    _begin(root, capsys, "person", "001", "002")
    folder = _folder(trees[0])
    reading = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")[-1]
    assert reading["why"] == "plan", reading
    prompt, _ = factory.train.marshal_prompt(root, folder)
    assert "ADD: <change>" in prompt, prompt
    none = "its sensitive paths: none: no change has become ready since the train began."
    assert none in prompt, prompt
    later = _ready(root, "dd", {"dd.txt": "dd\n", "aa.txt": "dd's aa\n"})
    _depends(later, "001")
    prompt, _ = factory.train.marshal_prompt(root, folder)
    title = next(ln[2:] for ln in (_folder(later) / "intent.md").read_text("utf-8").splitlines()
                 if ln.startswith("# "))  # fmt: skip
    assert (
        f"- {later.name}: {title}. Paths: aa.txt, dd.txt. Overlaps: {trees[0].name}. "
        f"Depends on: 001. Sensitive: none." in prompt
    ), prompt
    assert f"- {trees[2].name}:" not in prompt, "left out at begin: never offered"
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state.pop("ready_at_begin")
    path.write_text(json.dumps(state), encoding="utf-8")
    prompt, _ = factory.train.marshal_prompt(root, folder)
    assert f"sensitive paths: none: {factory.train.NO_ADDITION_BEFORE}." in prompt, prompt


# ---------------------------------------------------------------- 614: two faults patched together

# A check that names each file it refuses on a line of its own.
SAYS_EACH = (
    'f=0; for x in bad-a.txt bad-b.txt; do if test -f "$x"; then echo "FAIL $x"; f=1; fi; done; '
    "exit $f"
)
FAULT_PAIR = (
    "RULING: FAULT 001, 003\nWHY: each adds a file the check refuses\n"
    "EVIDENCE: FAIL bad-a.txt\nEVIDENCE: FAIL bad-b.txt\n"
)


def _two_faults(where: Path, check: str = SAYS_EACH, **edits) -> tuple[Path, list[Path]]:
    """Three ready changes: 001-aa adds bad-a.txt and 003-cc bad-b.txt, each a file the check
    refuses on a line of its own; 002-bb touches neither. `edits` replaces a slug's files."""
    root = _repo(where, check)
    files = {
        "aa": {"aa.txt": "aa\n", "bad-a.txt": "bad\n"},
        "bb": {"bb.txt": "bb\n"},
        "cc": {"cc.txt": "cc\n", "bad-b.txt": "bad\n"},
    } | edits
    return root, [_ready(root, slug, files[slug]) for slug in ("aa", "bb", "cc")]


def _own_fix(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that removes the one file its own change added, and says it fixed it."""
    own = {"001-aa": "bad-a.txt", "003-cc": "bad-b.txt"}[tree.name]
    (tree / own).unlink(missing_ok=True)
    return f"Removed {own}.\n\n- FIXED: `FAIL {own}`\n\n## Evidence\n\n$ true\nexit: 0\n"


def _paired_at(root: Path, capsys, marshal=None, **more) -> list[dict]:
    """A person's train over `_two_faults()`, driven to the reading that names `patch`."""
    _begin(root, capsys, "person")
    return drive_train(factory, root, capsys, marshal=marshal or _ruling(fault=FAULT_PAIR),
                       until=lambda r: r["next"] == "patch", **more)  # fmt: skip


def _ask_lines(tree: Path, k: int = 1) -> list[str]:
    return factory.patch_path(_folder(tree), k, "ask").read_text(encoding="utf-8").splitlines()


@pytest.mark.portable
def test_a_two_change_fault_proves_each_change_alone(monkeypatch) -> None:
    """614 R2, R19: each `EVIDENCE:` line of a two-change `FAULT` is given to the one named change
    it proves, by that change's own vouched reds or a path only it edits: both proven, the pair;
    one proven, that change alone, the other `unproven`; a line both would claim proves neither,
    and refuses the ruling; a line in neither refuses it; a short line, or part of a longer one,
    proves nothing."""
    train = factory.train
    tail = ["FAIL bad-a.txt", "FAIL bad-b.txt", "FAIL shared.txt", "FAIL a test both broke"]
    monkeypatch.setattr(train, "_red_tail", lambda *a: tail)
    reds = {"001-aa": ["FAIL a test both broke"], "003-cc": ["FAIL a test both broke"]}
    monkeypatch.setattr(train, "_own_reds", lambda trees, n, red: reds[n])
    monkeypatch.setattr(train, "train_live", lambda state: ["001-aa", "002-bb", "003-cc"])
    edits = {"001-aa": {"bad-a.txt", "shared.txt"}, "002-bb": {"bb.txt"},
             "003-cc": {"bad-b.txt", "shared.txt"}}  # fmt: skip
    monkeypatch.setattr(train, "_own_paths", lambda state, trees, n: edits[n])
    call = {"red": {"file": "003-cc/build/land-1.gate.md", "attempt": 1}}
    both = ["001-aa", "003-cc"]

    def proof(*lines: str):
        return train._fault_proof({}, {}, call, both, list(lines))

    assert proof("FAIL bad-a.txt", "FAIL bad-b.txt") == (
        {"001-aa": ["FAIL bad-a.txt"], "003-cc": ["FAIL bad-b.txt"]},
        None,
    )
    assert proof("FAIL bad-b.txt") == ({"003-cc": ["FAIL bad-b.txt"]}, None), "001 unproven"
    proofs, why = proof("FAIL bad-a.txt", "FAIL a test both broke")
    assert proofs == {} and "would prove both 001-aa and 003-cc, so it proves neither" in why, why
    proofs, why = proof("FAIL bad-a.txt", "FAIL shared.txt")
    assert proofs == {} and "names no path only one of them edits" in why, why
    proofs, why = proof("FAIL bad-a.txt", "FAIL bad-b.txt", "FAIL bb.txt..")
    assert proofs == {} and "isn't a whole line of the red output" in why, why
    proofs, why = proof("FAIL bad-a.tx")
    assert proofs == {} and "isn't a whole line" in why, why
    assert "shorter than" in proof("FAIL a")[1]
    state = {"marshal": {"calls": []}}
    ruling = {
        "kind": "FAULT",
        "changes": ["001", "003"],
        "why": "x",
        "evidence": ["FAIL bad-b.txt"],
        "proofs": {"003-cc": ["FAIL bad-b.txt"]},
    }
    acted = {}
    train._act(state, acted, ruling)
    assert (acted["fault"], acted["faults"], acted["unproven"]) == ("003-cc", ["003-cc"],
                                                                   ["001-aa"])  # fmt: skip


@needs_uv
def test_a_fault_naming_three_changes_falls_back(tmp_path, capsys) -> None:
    """614 R1: a `FAULT` naming three changes, or one change twice, is refused with its reason in
    the checked record, nothing is laid on any change it names, and the red tip bisects."""
    for name, ruling in {
        "three": "RULING: FAULT 001, 002, 003\nWHY: all\nEVIDENCE: FAIL bad-a.txt\n",
        "twice": "RULING: FAULT 001, 001-aa\nWHY: aa\nEVIDENCE: FAIL bad-a.txt\n",
    }.items():
        where = tmp_path / name
        where.mkdir()
        root, trees = _two_faults(where)
        readings = _paired_at(root, capsys, _ruling(fault=ruling))
        at = next(i for i, r in enumerate(readings) if r.get("why") == "fault")
        said = readings[at + 1]["marshal"][0]
        why = ("FAULT names 3 changes, past the 2 one ruling may lay a red on" if name == "three"
               else "FAULT names 001-aa twice")  # fmt: skip
        assert said["outcome"] == f"fell back: {why}", said
        assert _bisect_gates(readings, len(readings)), "bisected"
        assert "with" not in readings[-1] or readings[-1]["with"] is None, readings[-1]
        assert f"OUTCOME: fell back: {why}" in _checked(root, trees[2].name, said["call"])


@needs_uv
def test_a_proven_pair_opens_both_rounds_at_once(tmp_path, capsys, monkeypatch) -> None:
    """614 R3: a `FAULT` proving 001 and 003 names `patch` on 001 `with` 003, before any bisect;
    `train --patch 001` opens both rounds, each ask vouched with its `PAIRED-` line and the tip's
    red; refused for either, it opens neither."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    readings = _paired_at(root, capsys)
    named = readings[-1]
    assert (named["next"], named["change"], named["with"]) == ("patch", names[0], names[2])
    assert not _bisect_gates(readings, len(readings)), "no bisect"
    real = factory.patch_round.terms_reading
    monkeypatch.setattr(factory.patch_round, "terms_reading", lambda root, folder: (
        (None, "no terms") if folder.name == names[2] else real(root, folder)))  # fmt: skip
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[0])
    assert code == 1 and out["refusals"] == [f"{names[2]}: no terms"], out
    assert not [p for t in trees for p in _folder(t).glob("build/patch-*")], "neither opened"
    monkeypatch.setattr(factory.patch_round, "terms_reading", real)
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[0])
    assert code == 0 and (out["change"], out["with"]["change"]) == (names[0], names[2]), out
    low, up = _ask_lines(trees[0]), _ask_lines(trees[2])
    assert f"PAIRED-ABOVE: {names[2]}" in low and f"PAIRED-BELOW: {names[0]}" in up
    assert [x for x in low if x.startswith("GATE:")] == [x for x in up if x.startswith("GATE:")]
    for tree in (trees[0], trees[2]):
        assert factory.vouched(tree, _folder(tree), factory.patch_path(_folder(tree), 1, "ask"))
        assert factory.patch_asks(tree, _folder(tree))[1]["opened"] is not None


@needs_uv
@pytest.mark.parametrize("why", ["cap", "loop", "round"])
def test_a_pair_that_would_halt_takes_the_serial_path(tmp_path, capsys, monkeypatch, why) -> None:
    """614 R3: a pair whose upper round would halt at its cap, whose failure loops, or where a
    marshal `round` call would be due (the upper had a round in this train) opens the lower's
    round alone, as today."""
    root, trees = _two_faults(tmp_path)
    upper = trees[2].name
    train = factory.train
    if why == "cap":
        real = train._patch_halt
        monkeypatch.setattr(train, "_patch_halt", lambda tree, folder, *a: (
            "a fourth round" if folder.name == upper else real(tree, folder, *a)))  # fmt: skip
    elif why == "loop":
        monkeypatch.setattr(train, "_loops", lambda state, row: True)
    else:
        real = factory.patch_round.train_rounds
        earlier = {1: {"cause": "review", "kept": [], "base": "0" * 40, "gate": None,
                       "paired_above": None, "paired_below": None}}  # fmt: skip
        monkeypatch.setattr(factory.patch_round, "train_rounds", lambda root, folder, began: (
            earlier if folder.name == upper else real(root, folder, began)))  # fmt: skip
    named = _paired_at(root, capsys)[-1]
    assert (named["next"], named["change"]) == ("patch", trees[0].name), named
    assert named.get("with") is None, named


@needs_uv
def test_a_pair_builds_each_round_on_its_own_stack(tmp_path, capsys) -> None:
    """614 R4: the lower round's `BASE-TREE` is its own stacked commit outside the change folders,
    holding nothing of the upper change; the upper's is the upper's stacked commit, holding the
    lower change as it was before its patch."""
    root, trees = _two_faults(tmp_path)
    _paired_at(root, capsys)
    assert _run(capsys, factory.train.cmd_train, root, patch=trees[0].name)[0] == 0
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    for tree in (trees[0], trees[2]):
        base = factory.patch_asks(tree, _folder(tree))[1]["base"]
        stacked = state["changes"][tree.name]["stacked"]
        diff = _git(tree, "diff", "--name-only", base, stacked, "--", ".", ":(exclude).sdlc/work")
        assert diff == "", (tree.name, diff)
    low = factory.patch_asks(trees[0], _folder(trees[0]))[1]["base"]
    up = factory.patch_asks(trees[2], _folder(trees[2]))[1]["base"]
    assert not _git(trees[0], "ls-tree", "--name-only", low, "cc.txt", "bad-b.txt")
    assert _git(trees[2], "ls-tree", "--name-only", up, "bad-a.txt") == "bad-a.txt"


@pytest.mark.portable
def test_a_pairs_run_plan_joins_its_groups(tmp_path) -> None:
    """614 R5: a reading naming the lower round's step and the upper's under `with` plans each in
    its own worktree and joins them group by group, so `train --run` starts both together."""
    low, up = tmp_path / "001-aa", tmp_path / "003-cc"
    reading = {"next": "patch-check", "change": "001-aa", "worktree": str(low), "by": "person",
               "round": 1, "roles": ["test"], "gate": True,
               "with": {"change": "003-cc", "worktree": str(up), "next": "patch-check",
                        "round": 1, "roles": ["code", "test"], "gate": False}}  # fmt: skip
    groups, stopped = factory.train._run_plan(tmp_path, reading)
    assert stopped is None and len(groups) == 1, groups
    assert groups[0] == [
        (["gate", "001-aa", "--patch"], low),
        (["agent", "001-aa", "--task", "patch-review", "--role", "test"], low),
        (["agent", "003-cc", "--task", "patch-review", "--role", "code"], up),
        (["agent", "003-cc", "--task", "patch-review", "--role", "test"], up),
    ]
    built = {**reading, "next": "patch-build", "with": {**reading["with"], "next": "patch-build"}}
    groups, _ = factory.train._run_plan(tmp_path, built)
    assert groups == [[(["agent", "001-aa", "--task", "patch"], low),
                       (["agent", "003-cc", "--task", "patch"], up)]]  # fmt: skip


@needs_uv
@pytest.mark.real_processes
def test_the_loop_runs_a_pairs_steps_in_one_group(tmp_path, capsys, monkeypatch) -> None:
    """614 R5: `train --run` over two proven faults starts the two builders' sessions together,
    each in its own worktree, and lands the batch. Its pool fits both, whatever this machine's
    cores (355)."""
    root, trees = _two_faults(tmp_path)
    (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 24\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "machine.slots = 24")
    names = [t.name for t in trees]
    for tree in (trees[0], trees[2]):
        (_folder(tree) / "runs").mkdir(exist_ok=True)
        (_folder(tree) / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    reply = "Removed it.\n\n## Evidence\n\n$ true\nexit: 0\n"
    both = meet(tmp_path / "met", 2)
    calls = fake_claude(tmp_path, monkeypatch, {
        "marshal": {"reply": FAULT_PAIR},
        f"{names[0]}:builder": {"run": ["rm", "-f", "bad-a.txt"], "reply": reply, "meet": both},
        f"{names[2]}:builder": {"run": ["rm", "-f", "bad-b.txt"], "reply": reply, "meet": both},
    })  # fmt: skip
    _begin(root, capsys, "person")
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == names and out["ejected"] == [], out
    assert f"train: patch-build {names[0]}\n" in err, err
    builders = [c for c in calls() if c["agent"] == "builder"]
    assert sorted(c["change"] for c in builders) == [names[0], names[2]], builders
    assert all(c["met"] for c in builders), ("together", builders)


@needs_uv
def test_independent_faults_are_patched_together_and_gated_once(tmp_path, capsys) -> None:
    """614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither
    is amended until both are done, then the lower's `patch-end`, then the upper's, with no gate
    between; the changes above restack and the tip is gated once, green, and the batch lands. Each
    answers a red and builds no kept line, so neither is reviewed (651 R7)."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    readings = _paired_at(root, capsys)
    readings += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
    steps = [(r["next"], r.get("change")) for r in readings]
    builds = [r for r in readings if r["next"] == "patch-build"]
    assert len(builds) == 1 and builds[0]["with"]["change"] == names[2], builds
    ends = [i for i, s in enumerate(steps) if s[0] == "patch-end"]
    assert [steps[i][1] for i in ends] == [names[0], names[2]], steps
    assert ends[1] == ends[0] + 1, "no gate between the two amends"
    reviewed = [s for s in steps if s[0] in ("patch-review", "patch-arbitrate")]
    assert reviewed == [], ("a red alone is reviewed by none", steps)
    gates = [s for s in steps[ends[1] :] if s[0] == "gate"]
    assert gates == [("gate", names[2])], gates
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
    for name in (names[0], names[2]):
        assert "Patched (patch-1): " in _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    assert not (root / "bad-a.txt").exists() and not (root / "bad-b.txt").exists()


@needs_uv
def test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again(tmp_path, capsys) -> None:
    """614 R8: an upper round that also changed the lower's path is set aside once both are done:
    `patch-aside` on it, `train --aside` writing the vouched aside record and putting its code back
    as its `BASE-TREE` held it; the lower is amended, the upper restacks, and a new round opens on
    it for the same red, gated itself, with no marshal call and no bisect; the set-aside round is
    never amended, and the batch lands."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    seen: dict[int, bool] = {}

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        if tree.name == names[2]:
            seen[k] = (tree / "bad-b.txt").is_file()
            if k == 1:
                (tree / "bad-a.txt").unlink(missing_ok=True)  # the lower's own path
        return _own_fix(tree, folder, k, reading)

    marshal = _ruling(fault=FAULT_PAIR)
    readings = _paired_at(root, capsys, marshal)
    readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal,
                            until=lambda r: r["next"] == "patch-end")  # fmt: skip
    asides = [i for i, r in enumerate(readings) if r["next"] == "patch-aside"]
    assert asides, [(r["next"], r.get("change")) for r in readings]
    at = asides[0]
    aside = readings[at]
    assert (aside["change"], aside["shared"]) == (names[2], ["bad-a.txt"]), aside
    assert aside["did"]["undo"] == "rm -f -- bad-a.txt bad-b.txt", "it put both deletions back"
    folder = _folder(trees[2])
    record = factory.patch_path(folder, 1, "aside")
    assert factory.vouched(trees[2], folder, record)
    assert "SHARED: bad-a.txt" in record.read_text(encoding="utf-8").splitlines()
    assert (trees[2] / "bad-b.txt").is_file(), "its code was put back"
    red = factory.patch_asks(trees[2], folder)[1]["gate"]
    readings = readings[:-1] + drive_train(factory, root, capsys, builder=builder, marshal=marshal)
    rest = [(r["next"], r.get("change")) for r in readings[at + 1 :]]
    assert rest[0] == ("patch-end", names[0]), rest
    reopened = next(r for r in readings[at:] if r["next"] == "patch" and r["change"] == names[2])
    assert reopened["gate"] == red, (reopened, red)
    assert seen == {1: True, 2: True}, "the set-aside round's code was gone before round 2 built"
    checks = [r for r in readings[at:] if r["next"] == "patch-check" and r["change"] == names[2]]
    assert checks and checks[0]["gate"] is True, "the new round gated itself"
    assert [r["why"] for r in marshal.seen].count("fault") == 1, "no second marshal call"
    assert not _bisect_gates(readings, len(readings)), "no bisect"
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
    message = _git(root, "log", "-1", "--format=%B", _closes(root)[names[2]])
    assert "Patched (patch-2): " in message and "(patch-1)" not in message, message


def _taking_the_lowers(names: list[str], seen: dict[int, bool] | None = None):
    """A builder whose upper (003) first round also removes the lower's file, `bad-a.txt`, so the
    two rounds share a path; `seen` records, by round, whether its own `bad-b.txt` was there."""

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        if tree.name == names[2]:
            if seen is not None:
                seen[k] = (tree / "bad-b.txt").is_file()
            if k == 1:
                (tree / "bad-a.txt").unlink(missing_ok=True)
        return _own_fix(tree, folder, k, reading)

    return builder


def _set_aside_now(tmp_path: Path, capsys) -> tuple[Path, list[Path], Path]:
    """`_two_faults()` driven until the upper's first round is set aside, the lower's `patch-end`
    next: the root, the worktrees, the upper's folder."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    marshal = _ruling(fault=FAULT_PAIR)
    _paired_at(root, capsys, marshal)
    readings = drive_train(factory, root, capsys, builder=_taking_the_lowers(names),
                           marshal=marshal, until=lambda r: r["next"] == "patch-end")  # fmt: skip
    assert [r for r in readings if r["next"] == "patch-aside"], readings
    folder = _folder(trees[2])
    assert factory.patch_state(trees[2], folder)["state"] == "aside"
    return root, trees, folder


@needs_uv
def test_train_aside_is_refused_unless_the_reading_named_it(tmp_path, capsys, monkeypatch) -> None:
    """614 R8: `train --aside` on the upper change of a pair whose rounds still run, with no
    `patch-aside` reading, is refused, writing no aside record and leaving the worktree as it was;
    and under autopilot it is refused even where the reading named it."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    _paired_at(root, capsys)
    drive_train(factory, root, capsys, builder=_taking_the_lowers(names),
                until=lambda r: r["next"] == "patch-check")  # fmt: skip
    folder = _folder(trees[2])
    before = (_git(trees[2], "rev-parse", "HEAD"), _git(trees[2], "status", "--porcelain"))
    code, out = _run(capsys, factory.train.cmd_train, root, aside=names[2])
    assert code == 1 and "sets no patch round of 003-cc aside" in out["refusals"][0], out
    assert not factory.patch_path(folder, 1, "aside").exists()
    assert (_git(trees[2], "rev-parse", "HEAD"), _git(trees[2], "status", "--porcelain")) == before
    assert factory.patch_state(trees[2], folder)["state"] == "running"

    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    state["changes"][names[2]]["aside"] = ["bad-a.txt"]  # as a `patch-aside` reading leaves it
    _state_file(root).write_text(json.dumps(state), encoding="utf-8")
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    code, out = _run(capsys, factory.train.cmd_train, root, aside=names[2])
    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    code, out = _run(capsys, factory.train._train_aside, root, state, names[2])
    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    assert not factory.patch_path(folder, 1, "aside").exists()
    assert (_git(trees[2], "rev-parse", "HEAD"), _git(trees[2], "status", "--porcelain")) == before


@needs_uv
def test_setting_aside_reads_each_path_literally(tmp_path, capsys) -> None:
    """614 D2: `_set_aside()` puts back and removes each path the round changed as itself, never
    as a pathspec: a round's edit of `app/[id]/page.tsx` is put back, and the path it added,
    `app/*.tsx`, is removed alone, though as a glob it names every `.tsx` under `app/`: the
    index and the worktree hold the base's `app/` after, nothing staged."""
    cc = {"cc.txt": "cc\n", "bad-b.txt": "bad\n", "app/[id]/page.tsx": "id\n",
          "app/i/page.tsx": "i\n", "app/d/page.tsx": "d\n"}  # fmt: skip
    root, trees = _two_faults(tmp_path, cc=cc)
    _paired_at(root, capsys)
    drive_train(factory, root, capsys, builder=_own_fix,
                until=lambda r: r["next"] == "patch-check")  # fmt: skip
    tree = trees[2]
    folder = _folder(tree)
    (tree / "app" / "[id]" / "page.tsx").write_text("the round's\n", encoding="utf-8")
    (tree / "app" / "*.tsx").write_text("added\n", encoding="utf-8")
    did, why = factory.train._set_aside(tree, folder, ["app/[id]/page.tsx"])
    assert did is not None and did["problems"] == [], (did, why)
    assert (tree / "app" / "[id]" / "page.tsx").read_text(encoding="utf-8") == "id\n"
    assert not (tree / "app" / "*.tsx").exists(), "the added path was removed"
    assert (tree / "app" / "d" / "page.tsx").read_text(encoding="utf-8") == "d\n"
    assert _git(tree, "status", "--porcelain", "--", "app") == "", "nothing in app/ moved"
    assert (tree / "bad-b.txt").is_file(), "its own fix was put back too"


@needs_uv
def test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop(
    tmp_path, capsys, monkeypatch
) -> None:
    """614 R8: a round set aside counts towards `TRAIN_PATCHES` (`_patch_halt()`), is never a
    done round to amend (`patch_unamended()`) or to carry when its change is put back
    (`_round_diffs()`), and is never read as a stop: no `eject`, and `--stop` leaves it aside."""
    root, trees, folder = _set_aside_now(tmp_path, capsys)
    tree, name = trees[2], trees[2].name
    state = factory.read_train(root)
    need = {"cause": "review", "kept": []}
    assert factory.train._patch_halt(tree, folder, state, need) is None
    monkeypatch.setattr(factory, "TRAIN_PATCHES", 1)
    halt = factory.train._patch_halt(tree, folder, state, need)
    assert halt and "1 patch round in this train (patch-1)" in halt, halt
    monkeypatch.undo()
    assert 1 not in factory.patch_round.patch_unamended(tree, folder)
    rounds = factory.patch_round.train_rounds(tree, folder, state["began"])
    back = factory.train._back_to(state["changes"][name])
    got = factory.train._round_diffs(tree, folder, rounds, back, tmp_path, caller="stop", head="")
    assert got == ([], None)
    step = factory.train._round_step(tree, folder, state, factory.load_config(tree)[0])
    assert step is None, step  # waiting to restack, never an `eject`
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0, out
    now = factory.patch_state(tree, folder)
    assert (now["round"], now["state"]) == (1, "aside"), now


@needs_uv
def test_a_red_tip_after_a_pair_with_none_of_its_lines_takes_todays_path(tmp_path, capsys) -> None:
    """614 R9: after both paired rounds are amended, a tip red with a line the pair's `FAULT`
    never quoted is no rerun: the marshal is asked about it and the tip is bisected."""
    check = SAYS_EACH.replace("bad-b.txt;", "bad-b.txt bad-c.txt;")
    root, trees = _two_faults(tmp_path, check=check)
    names = [t.name for t in trees]

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        if tree.name == names[2] and k == 1:
            (tree / "bad-c.txt").write_text("bad\n", encoding="utf-8")  # a new red, its own
        return _own_fix(tree, folder, k, reading)

    marshal = _ruling(fault=[FAULT_PAIR, "RULING: CONTINUE\nWHY: bisect it\n"])
    patches: list[dict] = []

    def second(r: dict) -> bool:
        patches.extend([r] if r["next"] == "patch" else [])
        return len(patches) == 2 or r["next"] in ("eject", "stop")

    readings = _paired_at(root, capsys, marshal)  # its `patch` is read again, the drive's first
    readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal, until=second)
    ends = [i for i, r in enumerate(readings) if r["next"] == "patch-end"]
    assert len(ends) == 2, [(r["next"], r.get("change")) for r in readings]
    assert len(patches) == 2 and patches[1]["change"] == names[2], patches[-1:]
    at = readings.index(patches[1])
    assert [r["why"] for r in marshal.seen].count("fault") == 2, "asked about the new red"
    assert _bisect_gates(readings[ends[1] :], at - ends[1]), "the new red was bisected"
    assert not [x for x in readings if x is not patches[1] and x["next"] == "eject"]


@needs_uv
def test_a_red_tip_after_a_pair_runs_the_upper_round_again(tmp_path, capsys) -> None:
    """614 R9: a tip still red with a line the pair's `FAULT` quoted, after both rounds are
    amended, opens a round on the upper change for the new red at once: no marshal call, no
    bisect, and no loop halt for the paired round's ungated `- FIXED:` line; the rerun is a
    plain round, and a red after it holding the same line is bisected, never rerun again."""
    root, trees = _two_faults(tmp_path)
    config = root / ".sdlc" / "config.toml"
    config.write_text(config.read_text("utf-8") + 'round_check = "true"\n', encoding="utf-8")
    _git(root, "commit", "-q", "-am", "a narrow round check: only the train's gate sees the red")
    names = [t.name for t in trees]

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        if tree.name == names[2] and k == 1:
            return _claiming(tree, folder, k, reading).replace("bad.txt", "bad-b.txt")
        if tree.name == names[2]:  # the rerun claims nothing, so a loop can't halt what follows
            return _undoing(tree, folder, k, reading)
        return _own_fix(tree, folder, k, reading)

    marshal = _ruling(fault=FAULT_PAIR)
    patches: list[dict] = []

    def third(r: dict) -> bool:
        patches.extend([r] if r["next"] == "patch" else [])
        return len(patches) == 3 or r["next"] in ("eject", "stop")

    readings = _paired_at(root, capsys, marshal)  # its `patch` is read again, the drive's first
    readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal, until=third)
    rerun = patches[1]
    assert (rerun["change"], rerun.get("with")) == (names[2], None), rerun
    at = readings.index(rerun)
    assert (readings[at - 1]["next"], readings[at - 1]["change"]) == ("gate", names[2])
    assert [r["why"] for r in marshal.seen].count("fault") == 1, "no marshal call for the rerun"
    assert not _bisect_gates(readings, at), "no bisect before the rerun"
    assert not [r for r in readings if r["next"] == "eject"], "no loop halt"
    ask = _ask_lines(trees[2], 2)
    assert not [x for x in ask if x.startswith("PAIRED-")], "a plain round"
    assert _bisect_gates(readings[at:], len(readings) - at), "the next red bisects"


@needs_uv
def test_a_restack_conflict_after_a_pair_resolves_as_serial(tmp_path, capsys) -> None:
    """614 R10: the lower round's code clashing with the upper change's own (not its round's)
    meets the upper's restack after both amends as a conflict, which `resolve` takes as today,
    and the batch lands."""
    readme = {"README.md": "cc's one\ntwo\nthree\n"}
    root, trees = _two_faults(tmp_path, cc={"cc.txt": "cc\n", "bad-b.txt": "bad\n", **readme})
    names = [t.name for t in trees]

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        if tree.name == names[0]:
            (tree / "README.md").write_text("aa's one\ntwo\nthree\n", encoding="utf-8")
        return _own_fix(tree, folder, k, reading)

    def resolve(tree: Path, files: list[str]) -> None:
        (tree / "README.md").write_text("aa's and cc's one\ntwo\nthree\n", encoding="utf-8")

    readings = _paired_at(root, capsys)
    readings += drive_train(factory, root, capsys, builder=builder, resolve=resolve,
                            marshal=_ruling())  # fmt: skip
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("patch-aside", names[2]) not in steps, "the rounds shared no path"
    resolving = [r for r in readings if r["next"] == "resolve"]
    assert [(r["change"], r["files"]) for r in resolving] == [(names[2], ["README.md"])]
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
    assert (root / "README.md").read_text(encoding="utf-8").startswith("aa's and cc's one")


def _raising(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """The lower's builder fixes nothing and raises a decision, so its round stops; the upper
    fixes its own."""
    if tree.name == "001-aa":
        return (
            "Can't.\n\n- DECISION: [blocking] Keep bad-a.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"
        )
    return _own_fix(tree, folder, k, reading)


@needs_uv
@pytest.mark.parametrize("way", ["stop", "eject", "put back", "--stop"])
def test_a_pair_ends_on_every_way_out(tmp_path, capsys, way) -> None:
    """614 R11: a round that stops leaves the other read alone, a done one amended first and the
    stop halting the train; a change ejected or put back leaves the other's round read alone, gated
    at the tip if it was the upper; `train --stop` records each running round stopped. After any of
    these no reading names a `with` step or holds back a `patch-end`. Each way is taken at the
    pair's `patch-build`, the one step both share now that neither, answering a red alone, is
    reviewed (651 R7): an ejection leaves neither round edits to carry (634 covers a put-back that
    does)."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    _paired_at(root, capsys)
    readings = drive_train(factory, root, capsys, builder=_raising if way == "stop" else _own_fix,
                           until=lambda r: r["next"] == "patch-build")  # fmt: skip
    assert readings[-1].get("with"), readings[-1]
    if way == "stop":
        after = drive_train(factory, root, capsys, builder=_raising,
                            until=lambda r: r["next"] == "eject")  # fmt: skip
        steps = [(r["next"], r.get("change")) for r in after]
        assert ("patch-end", names[2]) in steps, ("the done round is amended first", steps)
        upper_end = steps.index(("patch-end", names[2]))
        assert steps[-1] == ("eject", names[0]) and upper_end < len(steps) - 1, steps
        assert after[-1]["reason"].startswith(f"{names[0]}'s patch round 1 stopped: "), after[-1]
        assert 1 in factory.patch_round.patch_amended(trees[2], _folder(trees[2]))
        after = after[upper_end:]
    elif way == "--stop":
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0, out
        for tree in (trees[0], trees[2]):
            now = factory.patch_state(tree, _folder(tree))
            assert (now["state"], now["why"]) == ("stopped", factory.train.PUT_BACK_WHY), now
        return
    else:
        gone = names[2] if way == "eject" else names[0]
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        cause = "refusal" if way == "eject" else "marshal"
        state["changes"][gone].update(fault=f"{way} in a test", fault_cause=cause)
        _state_file(root).write_text(json.dumps(state), encoding="utf-8")
        code, out = _run(capsys, factory.train.cmd_train, root, eject=gone)
        assert code == 0, out["refusals"]
        after = []
        if gone == names[0]:
            after = drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling(),
                                until=lambda r: r["next"] == "patch-end")  # fmt: skip
            assert after[-1]["change"] == names[2], after[-1]
            kept = factory.patch_asks(trees[2], _folder(trees[2]))[1]
            gated = factory.patch_path(_folder(trees[2]), 1, "gate").exists()
            assert kept["paired_below"] == names[0] and not gated, "its gate stays at the tip"
            after = after[:-1]
        after += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
        assert after[-1]["next"] == "done", after[-1]
        assert gone not in after[-1]["landed"], after[-1]
    assert not [r for r in after if isinstance(r.get("with"), dict)], "no with after the way out"


# ------------------------------------------------- the landing runs once on the yes (632)


FAILED_NOTE = "Skill evals: ran, 0 of 1; failed: reopen-drafts; run: .sdlc/reports/cases-1"


def _behind_one(root: Path) -> None:
    """The base branch's `[land] behind` at 1, so a change one commit behind is far behind."""
    (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 1\n", "utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "land.behind = 1")


def _cases_for(monkeypatch, *slugs: str) -> None:
    """`sdlc.py` as it is, but for `preflight`'s cases part, which says the diff of each change
    named by its slug reaches a skill's case: a scratch repo has none."""
    real = factory._sdlc

    def fake(args: list[str], cwd: Path, **kw):
        code, data, out = real(args, cwd, **kw)
        if args[0] == "preflight" and data is not None and args[1].endswith(slugs):
            data["cases"] = {"available": True, "scope": ["reopen-drafts"]}
        return code, data, out

    monkeypatch.setattr(factory, "_sdlc", fake)


def _asked(root: Path, capsys) -> dict:
    """The land skill's Step 2 `land-check --asking` over every ready change, as the person's
    session runs it."""
    with pytest.MonkeyPatch.context() as patched:
        patched.delenv(factory.AGENT_SESSION_ENV, raising=False)
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [], asking=True)
    assert code == 0 and not out.get("refusals"), out
    return out


def _begun(root: Path, capsys, *trees: Path) -> tuple[int, dict]:
    return _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by="person")


def _shown_record(root: Path) -> Path:
    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    return Path(common) / factory.landing.LAND_SHOWN


@needs_uv
@pytest.mark.parametrize("when", ["after", "before", "passing", "skipped", "unrecorded"])
def test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed(
    tmp_path, capsys, monkeypatch, when
) -> None:
    """632 R6: a far-behind change whose skills' cases failed after `land-check --asking` (or
    were skipped by `cases --skip`, or failed with no record of the question at all) is left out
    by `--begin` before anything moves, its HEAD where it was, with the result and its way on,
    `/sdlc-factory:land <NNN>`, recorded as a refusal; one whose failure the question showed, or
    whose run passed, stays live and is brought up to date."""
    root = _repo(tmp_path)
    _behind_one(root)
    cased = _ready(root, "aa", {"aa.txt": "aa\n"})
    plain = _ready(root, "bb", {"bb.txt": "bb\n"})
    _cases_for(monkeypatch, "-aa")
    folder = _folder(cased)
    if when == "before":
        factory._note_line(folder, factory.CASES_RE, FAILED_NOTE)
    if when != "unrecorded":
        _asked(root, capsys)
    _move(root, 1)
    if when in ("after", "unrecorded"):
        factory._note_line(folder, factory.CASES_RE, FAILED_NOTE)
    elif when == "passing":
        factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 1")
    elif when == "skipped":
        code, out = _run(capsys, factory.cmd_cases, cased, "001", "declined at landing")
        assert code == 0, out
    assert not _shown_record(root).exists() or when != "unrecorded"
    head = _git(cased, "rev-parse", "HEAD")
    code, out = _begun(root, capsys, cased, plain)
    assert code == 0 and out["state"] == "begun", out
    if when in ("before", "passing"):
        assert sorted(out["brought_up"]) == sorted([cased.name, plain.name]), out
        assert out["left_out"] == [], out
        return
    assert [o["change"] for o in out["left_out"]] == [cased.name], out
    reason = out["left_out"][0]["reason"]
    result = "skipped: declined at landing" if when == "skipped" else "failed: reopen-drafts"
    assert result in reason and "/sdlc-factory:land 001" in reason, reason
    assert list(out["brought_up"]) == [plain.name], "the rest is brought up and lands"
    assert _git(cased, "rev-parse", "HEAD") == head, "never moved, though behind"
    state = factory.read_train(root)
    assert state["changes"][cased.name].get("moved") is None, state["changes"][cased.name]
    assert state["changes"][cased.name]["ejected"] == reason
    stop = factory.run_records.read_land_stop(folder)
    said = stop["problems"][0]
    assert said.startswith("left out of the train: its skills' cases"), said
    assert said.endswith("/sdlc-factory:land 001 shows the result and asks"), said
    assert "/sdlc:ship" not in said, "the bring-up's way on is not this one's"
    rows = (folder / factory.run_records.EJECTIONS).read_text(encoding="utf-8").splitlines()
    assert [json.loads(r)["cause"] for r in rows] == ["refusal"]


@needs_uv
def test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result(
    tmp_path, capsys, monkeypatch
) -> None:
    """632 R6: when every change is left out over its cases, no train begins, nothing moves, and
    the refusal names each change with its way on."""
    root = _repo(tmp_path)
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    _cases_for(monkeypatch, "-aa", "-bb")
    _asked(root, capsys)
    for tree in trees:
        factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
    code, out = _begun(root, capsys, *trees)
    assert code == 1 and factory.read_train(root) is None, out
    for tree, said in zip(trees, out["refusals"], strict=True):
        num = tree.name.split("-")[0]
        assert said.startswith(f"{tree.name}: its skills' cases failed: reopen-drafts"), said
        assert said.endswith(f"/sdlc-factory:land {num} shows the result and asks"), said


@needs_uv
def test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out(
    tmp_path, capsys
) -> None:
    """632 R6: only a result under the change's cases counts: a note left from a run before its
    diff stopped reaching a case, which no question shows, never leaves it out."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
    code, out = _begun(root, capsys, tree)
    assert code == 0 and out["state"] == "begun" and not out.get("left_out"), out


@needs_uv
def test_a_cases_failure_after_begin_is_ejected_never_committed(
    tmp_path, capsys, monkeypatch
) -> None:
    """632 R7: cases the skill ran only after `--begin`, failing, are a refusal at the commit
    step: the reading ejects the change with the result and `/sdlc-factory:land <NNN>`, never
    naming `commit`, and `land` itself refuses it."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    _cases_for(monkeypatch, "-aa")
    _asked(root, capsys)
    code, out = _begun(root, capsys, tree)
    assert code == 0 and out["state"] == "begun", out
    factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] != "commit", reading
    assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
    assert "failed: reopen-drafts" in reading["reason"], reading
    assert "/sdlc-factory:land 001" in reading["reason"], reading
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "failed: reopen-drafts" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing committed"
    assert "stage: test" in (_folder(tree) / "intent.md").read_text(encoding="utf-8")


def _checked_behind(root: Path) -> Path:
    """A ready change editing README.md's first line, with a check reading it, whose checks
    passed (`factory.py accept`), then the base edits README.md's last line: one commit behind
    at `[land] behind = 1`, so `--begin` brings it up and the build its `PASS` named is gone."""
    _behind_one(root)
    tree = _ready(root, "aa", {"README.md": "mine\ntwo\nthree\n"})
    _checks(tree, ("It reads", "grep -q mine README.md"))
    return tree


def _passed(capsys, tree: Path) -> None:
    code, out = _run(capsys, factory.cmd_accept, tree, tree.name.split("-")[0])
    assert code == 0 and out.get("verdict", "PASS") == "PASS", out
    assert factory.landing._accept_state(tree, _folder(tree)) == "PASS"


def _main_edits_readme(root: Path, line: str = "three, said main") -> None:
    (root / "README.md").write_text(f"one\ntwo\n{line}\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main edits README")


@needs_uv
def test_begin_names_the_checks_still_to_run_after_the_bring_up(tmp_path, capsys) -> None:
    """632 R3: `--begin`'s `accept` lists each live change with checks, no landing commit, and no
    `PASS` on its tree once brought up: a far-behind one whose checks passed before is listed;
    one not behind whose checks passed is not; one with no passing attempt is."""
    root = _repo(tmp_path)
    moved = _checked_behind(root)
    _passed(capsys, moved)
    _main_edits_readme(root)
    still = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(still, ("Its file", "test -f bb.txt"))
    _passed(capsys, still)
    never = _ready(root, "cc", {"cc.txt": "cc\n"})
    _checks(never, ("Its file", "test -f cc.txt"))
    plain = _ready(root, "dd", {"dd.txt": "dd\n"})
    code, out = _begun(root, capsys, moved, still, never, plain)
    assert code == 0 and list(out["brought_up"]) == [moved.name], out
    assert out["accept"] == [moved.name, never.name], out


@needs_uv
def test_begin_lists_no_check_for_a_change_kept_to_resolve_or_left_out(
    tmp_path, capsys, monkeypatch
) -> None:
    """632 R3: a far-behind change git can't bring up keeps its earlier `PASS`, never moved, and
    isn't listed; a change left out isn't either, whatever its checks."""
    root = _repo(tmp_path)
    kept = _checked_behind(root)
    _passed(capsys, kept)
    _main_edits_readme(root)
    (root / "README.md").write_text("main's one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main edits the line aa edits")
    left = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(left, ("Its file", "test -f bb.txt"))
    _cases_for(monkeypatch, "-bb")
    _asked(root, capsys)
    factory._note_line(_folder(left), factory.CASES_RE, FAILED_NOTE)
    with monkeypatch.context() as patched:
        patched.setattr(factory, "cmd_agent", lambda *a, **k: pytest.fail("no agent at begin"))
        code, out = _begun(root, capsys, kept, left)
    assert code == 0 and [o["change"] for o in out["to_resolve"]] == [kept.name], out
    assert [o["change"] for o in out["left_out"]] == [left.name], out
    assert out["accept"] == [], out


@needs_uv
def test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing(
    tmp_path, capsys
) -> None:
    """632 R4 (bug 2026-12-27-21): the checks of a far-behind change, passed before the landing,
    run once after `--begin` brings it up, for each change its `accept` names; the reading then
    names `commit` with nothing `before` it, never `accept` again."""
    root = _repo(tmp_path)
    tree = _checked_behind(root)
    _passed(capsys, tree)
    _main_edits_readme(root)
    code, out = _begun(root, capsys, tree)
    assert code == 0 and list(out["brought_up"]) == [tree.name], out
    assert out["accept"] == [tree.name], out
    _passed(capsys, tree)
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
    assert reading["before"] == [], reading


def _timed_out_on(tree: Path) -> None:
    """An accept attempt on the change's build as it stands that ran out of time, as `precheck`
    or `accept` records one."""
    folder = _folder(tree)
    build = factory.accept_build(tree, folder)
    path = factory.accept_path(folder)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: {build}\nBy: autopilot\n"
        "Timed out: Its file (300s)\n\n- Its file: timed out after 300s\n",
        encoding="utf-8",
        newline="\n",
    )


EJECT_ON_CHECKS = {
    "failed": "its acceptance checks failed on its tree as it stands",
    "timed_out": "its acceptance checks timed out on its tree as it stands",
    "none": "its acceptance checks haven't passed on its tree as it stands",
}


@needs_uv
@pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
def test_eject_takes_checks_still_due_as_the_fault(tmp_path, capsys, attempt) -> None:
    """635 R5, R6: with no other fault named, a live change whose checks are still due before its
    commit (`accept_due()`) is ejected, cause `refusal`, the reason worded from its newest attempt,
    its branch never moved, recorded as begin records a change it leaves out: an `eject` after
    `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
    still refused."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
    code, out = _begun(root, capsys, tree)
    assert code == 0 and out["accept"] == [tree.name], out
    folder = _folder(tree)
    if attempt in ("failed", "passed"):
        _run(capsys, factory.cmd_accept, tree, "001")
        verdict = factory.landing._accept_state(tree, folder)
        assert verdict == ("PASS" if attempt == "passed" else "FAIL"), verdict
    elif attempt == "timed_out":
        _timed_out_on(tree)
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing moves"
    if attempt == "passed":
        assert code == 1 and "the train names no fault in" in out["refusals"][0], out
        return
    assert code == 0 and out["state"] == "ejected", out
    assert (out["reason"], out["cause"]) == (EJECT_ON_CHECKS[attempt], "refusal"), out
    stop = factory.run_records.read_land_stop(folder)
    assert stop["after"] == factory.run_records.BEGIN_AFTER, stop
    said = stop["problems"][0]
    assert EJECT_ON_CHECKS[attempt] in said, said
    assert said.endswith(
        "fix what they say, then /sdlc-factory:land 001, which runs them again after its yes"
    ), said
    rows = (folder / factory.run_records.EJECTIONS).read_text(encoding="utf-8").splitlines()
    assert [json.loads(r)["cause"] for r in rows] == ["refusal"], rows


@needs_uv
def test_a_bring_up_that_pulled_begins_on_the_pulled_tip(tmp_path, capsys) -> None:
    """681 R17: a far-behind change's `base` pulls the remote's tip in, and the train begins on
    that tip, `moves` 0, the pull listed in begin's JSON."""
    root = _repo(tmp_path)
    _behind_one(root)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    _move(root, 1)
    bare, mate = tmp_path / "origin.git", tmp_path / "mate"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "origin", "main")
    _git(tmp_path, "clone", "-q", str(bare), str(mate))
    _move(mate, 2)
    _git(mate, "push", "-q", "origin", "main")
    tip = _git(mate, "rev-parse", "HEAD")
    code, out = _begun(root, capsys, tree)
    assert code == 0 and list(out["brought_up"]) == [tree.name], out
    assert _git(root, "rev-parse", "main") == tip == out["tip"]
    state = factory.read_train(root)
    assert (state["base_tip"], state["expected"], state["moves"]) == (tip, tip, 0), state
    assert [p["state"] for p in out["pull"]] == ["pulled"], out


@needs_uv
def test_an_ejected_brought_up_change_offers_its_bring_up_undo(tmp_path, capsys) -> None:
    """635 R7: a far-behind change `--begin` brought up, ejected on its checks still due, which
    the eject can't undo, offers the bring-up's recorded undo as `moved_undo`, by `--stop`'s
    rule."""
    root = _repo(tmp_path)
    tree = _checked_behind(root)
    _passed(capsys, tree)
    _main_edits_readme(root)
    code, out = _begun(root, capsys, tree)
    assert code == 0 and list(out["brought_up"]) == [tree.name], out
    moved = factory.read_train(root)["changes"][tree.name]["moved"]
    code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
    assert code == 0 and out["reason"] == EJECT_ON_CHECKS["none"], out
    assert moved["undo"] and out.get("moved_undo") == moved["undo"], out


@needs_uv
def test_a_train_whose_every_change_left_on_its_checks_ends_done(tmp_path, capsys) -> None:
    """635 R8: once every change has left on its checks, the train's reading says `done` with
    nothing landed, and no train state is left."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    _checks(tree, ("Its file", "test -f aa.txt"))
    code, out = _begun(root, capsys, tree)
    assert code == 0, out
    code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
    assert code == 0, out
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] == "done", reading
    assert factory.read_train(root) is None


@needs_uv
def test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up(
    tmp_path, capsys, monkeypatch
) -> None:
    """635 R11 (nit 2026-12-27-24): when `fresh` refuses every far-behind change, no train begins
    and each refusal names its change, the reason, and the bring-up's way on, the one text
    `_record_left_out()` writes too."""
    root = _repo(tmp_path)
    _behind_one(root)
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
    _move(root, 1)
    monkeypatch.setattr(
        factory, "fresh_branch", lambda tree, name, base: ("refused", None, "it is dirty", None)
    )
    code, out = _begun(root, capsys, *trees)
    assert code == 1 and factory.read_train(root) is None, out
    for tree, said in zip(trees, out["refusals"], strict=True):
        way = factory.train.BRING_UP_WAY.format(num=tree.name.split("-")[0])
        assert said.startswith(f"{tree.name}: couldn't be brought up to date"), said
        assert said.endswith(f": {way}"), said


@needs_uv
@pytest.mark.parametrize("due", [True, False])
def test_one_rule_says_whether_a_changes_checks_are_due(tmp_path, capsys, monkeypatch, due) -> None:
    """632 R5: `landing.accept_due()` is the one rule: `--begin`'s `accept` and the commit step's
    `before` both follow it, a change with no checks listed when it says so, and one whose checks
    never ran not listed when it says not."""
    root = _repo(tmp_path)
    plain = _ready(root, "aa", {"aa.txt": "aa\n"})
    checked = _ready(root, "bb", {"bb.txt": "bb\n"})
    _checks(checked, ("Its file", "test -f bb.txt"))
    monkeypatch.setattr(factory.landing, "accept_due", lambda *a, **k: due)
    code, out = _begun(root, capsys, plain, checked)
    assert out["accept"] == ([plain.name, checked.name] if due else []), out
    for tree in (plain, checked):
        before = factory.landing._land_readiness(tree, _folder(tree), "person")["before"]
        assert ("accept" in before) is due, before


def test_a_printed_reset_quotes_a_tree_holding_a_space(tmp_path, monkeypatch) -> None:
    """647: each printed command that names a change's worktree, the way-on's `reset --keep` for
    `--stop` and `--eject` and a brought-up change's recorded undo, quotes the path, so a person
    pasting one into a shell runs it on that tree when the path holds a space."""
    L, tree, back = factory.train, tmp_path / "my trees" / "001-aa", "a" * 40
    reset = shlex.join(["git", "-C", str(tree), "reset", "--keep", back[:12]])
    for said in (L._left_way_on("stop", tree, "001", back),
                 L._rounds_way_on("stop", tree, "001", back, "b" * 40),
                 L._rounds_way_on("eject", tree, "001", back, "b" * 40)):  # fmt: skip
        assert reset in said, said
    monkeypatch.setattr(factory.landing, "_behind_count", lambda worktree, base: 99)
    monkeypatch.setattr(factory, "_git", lambda *args: back)
    monkeypatch.setattr(L, "write_train", lambda main, state: None)

    def killed(*args):
        raise KeyboardInterrupt("killed before the move")

    monkeypatch.setattr(factory, "fresh_branch", killed)
    state = {"changes": {tree.name: {}}}
    picked = [{"change": tree.name, "worktree": str(tree)}]
    with pytest.raises(KeyboardInterrupt):
        L._bring_up_behind(tmp_path, {"land": {"behind": 1}}, state, picked, "main")
    undo = state["changes"][tree.name]["moved"]["undo"]
    assert shlex.split(undo) == ["git", "-C", str(tree), "reset", "--keep", back], undo
