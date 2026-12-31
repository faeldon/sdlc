"""385: git's repeated reads asked once. A factory command keeps git's read-only answers for its
whole run (`git_memo()`, opened by `main()`), emptied at every boundary it can't see across: a
child process, a lock taken, a wait; the two long-running loops keep nothing; and each script
reads a checkout's common dir (and the factory its main checkout) once a process."""

from __future__ import annotations

import ast
import importlib.util
import json
import os
import subprocess
import threading
import types
from pathlib import Path

import in_process
import pytest
from factory_helpers import git_calls

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "plugins" / "factory" / "scripts"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


factory = _load("factory_git_reads", SCRIPTS / "factory.py")
sdlc = _load("sdlc_git_reads", ROOT / "scripts" / "sdlc.py")
# The real `_run_group()`, before the in-process fixture stands in for it.
RUN_GROUP = factory.train._run_group


@pytest.fixture(autouse=True)
def _in_process(monkeypatch) -> None:
    """349: every `sdlc.py` call and loop step runs in this process."""
    in_process.in_process(monkeypatch, factory, sdlc)


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    (root / "a.txt").write_text("a\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _change(root: Path, name: str, files: dict[str, str] | None = None) -> Path:
    """A worktree on branch `name` at `.claude/worktrees/<name>`, its folder committed there."""
    tree = root / ".claude" / "worktrees" / name
    _git(root, "worktree", "add", "-q", "-b", name, str(tree))
    folder = tree / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(f"# {name}\n", encoding="utf-8", newline="\n")
    for path, text in (files or {}).items():
        (tree / path).write_text(text, encoding="utf-8", newline="\n")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", name)
    return tree


def _counted(calls: list[tuple[str, ...]], *args: str) -> list[tuple[str, ...]]:
    """The calls whose argv after `-C <root>` starts with `args`."""
    return [c for c in calls if tuple(c[2 : 2 + len(args)]) == args]


# ---------------------------------------------------------------- per-process constants (R7, R9)


@pytest.mark.portable
def test_the_factory_keeps_a_checkouts_constants(tmp_path, monkeypatch) -> None:
    """385 R7: `_slot_dir()` and `main_checkout()` ask git once for a checkout, from the main
    checkout and from a worktree alike; a read outside git is never kept, so a repo made there
    later is seen."""
    root = _repo(tmp_path)
    tree = _change(root, "001-aa")
    common = Path(_git(root, "rev-parse", "--absolute-git-dir"))
    calls = git_calls(monkeypatch)
    for where in (root, tree):
        for _ in range(3):
            assert factory._slot_dir(where) == common
            assert factory.main_checkout(where).resolve() == root.resolve()
    assert len(_counted(calls, "rev-parse", "--path-format=absolute", "--git-common-dir")) == 2
    assert len(_counted(calls, "worktree", "list", "--porcelain")) == 2, calls
    outside = tmp_path / "later"
    outside.mkdir()
    assert factory._slot_dir(outside) is None
    assert factory.main_checkout(outside) == outside
    _git(outside, "init", "-q", "-b", "main")
    assert factory._slot_dir(outside).resolve() == (outside / ".git").resolve()
    _git(outside, "commit", "-q", "--allow-empty", "-m", "init")
    assert factory.main_checkout(outside).resolve() == outside.resolve()


def _constants(name: str) -> list[ast.AST]:
    """Every string constant `name` in `sdlc.py` outside `git_common_dir()`."""
    tree = ast.parse((ROOT / "scripts" / "sdlc.py").read_text(encoding="utf-8"))
    own = {
        id(n)
        for f in ast.walk(tree)
        if isinstance(f, ast.FunctionDef) and f.name == "git_common_dir"
        for n in ast.walk(f)
    }
    return [
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and n.value == name and id(n) not in own
    ]


@pytest.mark.portable
def test_the_common_dir_is_read_in_one_place(tmp_path, monkeypatch) -> None:
    """385 R9: `sdlc.py` asks git for a checkout's common dir in `git_common_dir()` alone, once
    for a checkout, `main_root()` included; a read outside git is never kept."""
    outside = [n.lineno for n in _constants("--git-common-dir")]
    assert outside == [], f"`--git-common-dir` read outside git_common_dir(), lines {outside}"
    root = _repo(tmp_path)
    want = Path(_git(root, "rev-parse", "--absolute-git-dir"))
    calls = git_calls(monkeypatch)
    common = sdlc.git_common_dir(root)
    assert common == want
    assert sdlc.git_common_dir(root) == common
    assert sdlc.main_root(root) == common.parent
    assert len(calls) == 1, calls
    later = tmp_path / "later"
    later.mkdir()
    assert sdlc.git_common_dir(later) is None and sdlc.main_root(later) == later
    _git(later, "init", "-q", "-b", "main")
    assert sdlc.git_common_dir(later).resolve() == (later / ".git").resolve()


@pytest.mark.portable
def test_closing_and_the_board_read_the_common_dir_through_sdlc(tmp_path, monkeypatch) -> None:
    """413: `closing.py`'s lock path and `board.py` ask `sdlc.git_common_dir()`, never git
    themselves, with the same answers: `sdlc.lock` in the common dir from any worktree, and
    `.sdlc/lock` outside git."""
    for name in ("closing.py", "board.py"):
        text = (ROOT / "scripts" / name).read_text(encoding="utf-8")
        assert "--git-common-dir" not in text, f"{name} reads the common dir itself"
    board = sdlc._load_board()
    root = _repo(tmp_path)
    tree = tmp_path / "tree"
    _git(root, "worktree", "add", "-q", "-b", "001-thing", str(tree))
    common = sdlc.git_common_dir(root)
    calls = git_calls(monkeypatch)
    assert sdlc.closing._lock_path(tree) == sdlc.git_common_dir(tree) / "sdlc.lock"
    assert sdlc.git_common_dir(tree).resolve() == common.resolve()
    assert board._common_dir(tree) == sdlc.git_common_dir(tree)
    assert board._common_dir(root) == common
    assert sdlc.closing._lock_path(root) == common / "sdlc.lock"
    assert len(calls) == 1, calls
    bare = tmp_path / "bare"
    bare.mkdir()
    assert sdlc.closing._lock_path(bare) == bare / ".sdlc" / "lock"
    assert board._common_dir(bare) is None


# ---------------------------------------------------------------- sdlc.py's change folders (R8)


@pytest.mark.portable
def test_change_dirs_lists_worktrees_once(tmp_path, monkeypatch) -> None:
    """385 R8: from the main checkout, `change_dirs()` finds two change worktrees and a third
    stopped mid-rebase (its HEAD detached), by one `worktree list`, probing for a rebase only in
    the detached checkout."""
    root = _repo(tmp_path)
    trees = [_change(root, name) for name in ("001-aa", "002-bb")]
    stopped = _change(root, "003-cc", {"a.txt": "cc\n"})
    (root / "a.txt").write_text("main\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main edits a")
    rebase = subprocess.run(
        ["git", "-C", str(stopped), "rebase", "-q", "main"], capture_output=True, encoding="utf-8"
    )
    assert rebase.returncode != 0 and _git(stopped, "branch", "--show-current") == "", rebase
    calls = git_calls(monkeypatch)
    found = sdlc.change_dirs(root)
    want = [t / ".sdlc" / "work" / t.name for t in (*trees, stopped)]
    assert [p.resolve() for p in found] == [p.resolve() for p in want], found
    assert len(_counted(calls, "worktree", "list", "--porcelain")) == 1, calls
    probed = {Path(c[1]).resolve() for c in _counted(calls, "rev-parse", "--git-path")}
    assert probed == {stopped.resolve()}, f"probed for a rebase in {probed}"


# ---------------------------------------------------------------- the memo's boundaries (R2, R3)

# The functions that start a process and empty no memo, by design: the memo's own runners, git
# reads and writes each classed by `_git_class()` (326), and the landing probe's throwaway-index
# reads (365 R12).
RUNNERS = {("factory.py", "_git_call"), ("landing.py", "_git_run"), ("landing.py", "_git_env")}
# The functions that start a process that can't move a ref, each with why (385 R2).
NO_REF_MOVES = {
    ("factory.py", "_claude_version"): "`claude --version` prints a number",
    ("factory.py", "live_sessions"): "`claude agents --json` lists the machine's sessions, no git",
    ("factory.py", "_shell_parses"): "`<shell> -n` reads an agent's command and runs nothing",
    ("machine_pool.py", "memory_pressure"): "the platform's memory-pressure reader, no git",
    ("machine_pool.py", "memory_figures"): "the platform's memory figures (464), no git",
    ("machine_pool.py", "process_list"): "`ps`, the process list under pressure (468), no git",
    ("factory.py", "_stop"): "`taskkill`, ending the dev server `shots` started",
    ("landing.py", "_kill_group"): "`taskkill`, ending a timed-out probe",
    ("factory.py", "_kill_group"): "`taskkill`, ending a timed-out check or setup (458)",
    ("factory.py", "_hand_digests"): "`hash-object --stdin-paths`, no `-w`: writes no object",
    ("factory.py", "_conflicted"): "`diff --diff-filter=U`, a read of the index",
    ("factory.py", "deleted_sides"): "`ls-files --stage`, a read of the index",
    ("factory.py", "_lines_moved"): "`git show` of a commit, a read (761)",
}


def _own_calls(fn: ast.AST) -> set[str]:
    """The calls in `fn`'s own body, as written (`subprocess.run`, `factory._git_forget`), never
    those of a function defined inside it, which is checked as one of its own."""
    found: set[str] = set()
    todo = list(ast.iter_child_nodes(fn))
    while todo:
        node = todo.pop()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        if isinstance(node, ast.Call):
            found.add(ast.unparse(node.func))
        todo.extend(ast.iter_child_nodes(node))
    return found


def _functions() -> dict[tuple[str, str], set[str]]:
    """Every function in the factory's scripts, `(file, name)`, with its own calls."""
    found = {}
    for path in sorted(SCRIPTS.glob("*.py")):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                found[(path.name, node.name)] = _own_calls(node)
    return found


FORGETS = {"_git_forget", "factory._git_forget"}


def _forgets(calls: set[str]) -> bool:
    return bool(calls & FORGETS)


def _is_call(node: ast.AST, names: set[str]) -> bool:
    return isinstance(node, ast.Call) and ast.unparse(node.func) in names


def _unfollowed(names: set[str]) -> list[str]:
    """Each call to one of `names` in the factory's scripts that is not a statement of its own
    with a `_git_forget()` statement right after it in the same block, as `file:line`."""
    wrong = []
    for path in sorted(SCRIPTS.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        followed: set[int] = set()
        for node in ast.walk(tree):
            for field in ("body", "orelse", "finalbody"):
                block = getattr(node, field, None)
                if not isinstance(block, list):
                    continue
                for i, stmt in enumerate(block):
                    after = block[i + 1] if i + 1 < len(block) else None
                    if (
                        isinstance(stmt, ast.Expr)
                        and _is_call(stmt.value, names)
                        and isinstance(after, ast.Expr)
                        and _is_call(after.value, FORGETS)
                    ):
                        followed.add(id(stmt.value))
        wrong += [
            f"{path.name}:{n.lineno}"
            for n in ast.walk(tree)
            if _is_call(n, names) and id(n) not in followed
        ]
    return wrong


def _forget_after_popen() -> list[str]:
    """Each function in the factory's scripts with a `subprocess.Popen` call and no
    `_git_forget()` call after it, by line: a child that runs beside this process empties the
    memo again once it has ended."""
    wrong = []
    for path in sorted(SCRIPTS.glob("*.py")):
        for fn in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            calls = [n for n in ast.walk(fn) if isinstance(n, ast.Call)]
            starts = [n.lineno for n in calls if _is_call(n, {"subprocess.Popen"})]
            forgets = [n.lineno for n in calls if _is_call(n, FORGETS)]
            if starts and not (forgets and max(forgets) > max(starts)):
                wrong.append(f"{path.name}:{fn.name}")
    return wrong


@pytest.mark.portable
def test_every_child_process_empties_the_memo() -> None:
    """385 R2: every function in the factory's scripts that starts a process empties the memo,
    but the memo's runners and those `NO_REF_MOVES` names with the reason its process can't move
    a ref; each of those still starts one."""
    functions = _functions()
    starts = {"subprocess.run", "subprocess.Popen"}
    wrong = [
        f"{file}:{name}"
        for (file, name), calls in functions.items()
        if calls & starts
        and not _forgets(calls)
        and (file, name) not in RUNNERS | set(NO_REF_MOVES)
    ]
    assert wrong == [], f"a child process the memo isn't emptied for: {wrong}"
    stale = [k for k in RUNNERS | set(NO_REF_MOVES) if not functions.get(k, set()) & starts]
    assert stale == [], f"named, but starts no process: {stale}"
    # A child that runs beside this process (`Popen`) empties it again once it has ended: a forget
    # after the start in the same function, and right after each `_stop()` of `shots`' server.
    late = _forget_after_popen()
    assert late == [], f"a Popen child the memo isn't emptied after: {late}"
    stopped = _unfollowed({"_stop"})
    assert stopped == [], f"a server stopped with no forget right after: {stopped}"


@pytest.mark.portable
def test_a_lock_or_a_wait_empties_the_memo(tmp_path) -> None:
    """385 R3: a lock taken through `_try_lock()` empties the memo, so a tip another process moved
    while it waited is read anew; and every function in the factory's scripts that sleeps empties
    it too."""
    root = _repo(tmp_path)
    fd = os.open(tmp_path / "a.lock", os.O_RDWR | os.O_CREAT, 0o644)
    try:
        with factory.git_memo():
            old = factory._git(root, "rev-parse", "HEAD")
            _git(root, "commit", "-q", "--allow-empty", "-m", "moved")
            assert factory._git(root, "rev-parse", "HEAD") == old, "the memo's, as yet"
            assert factory._try_lock(fd)
            new = factory._git(root, "rev-parse", "HEAD")
            factory._unlock(fd)
    finally:
        os.close(fd)
    assert new == _git(root, "rev-parse", "HEAD") != old
    sleeps = _unfollowed({"time.sleep"})
    assert sleeps == [], f"a sleep with no forget right after it: {sleeps}"


class _Child:
    """A stand-in for a `Popen` child that runs beside the parent: while it "runs" (`wait()`,
    `communicate()`), the parent reads `HEAD` under its memo and the child then commits, moving
    it. `moved` holds the tip before and after."""

    def __init__(self, root: Path) -> None:
        self.root, self.pid, self.returncode, self.moved = root, 1, None, []

    def _run(self) -> None:
        if self.returncode is None:
            old = factory._git(self.root, "rev-parse", "HEAD")
            _git(self.root, "commit", "-q", "--allow-empty", "-m", "the child moved it")
            self.moved = [old, _git(self.root, "rev-parse", "HEAD")]
            self.returncode = 0

    def wait(self, timeout=None) -> int:
        self._run()
        return 0

    def communicate(self, timeout=None) -> tuple[str, str]:
        self._run()
        return "SDLC-PROBE: pass\n", ""


def _stand_in_children(monkeypatch, root: Path) -> list[_Child]:
    """`subprocess.Popen` standing in a `_Child` for every process but git, which still runs."""
    real, children = subprocess.Popen, []

    def popen(args, *rest, **kwargs):
        if isinstance(args, (list, tuple)) and args and args[0] == "git":
            return real(args, *rest, **kwargs)
        children.append(_Child(root))
        return children[-1]

    monkeypatch.setattr(subprocess, "Popen", popen)
    return children


@pytest.mark.portable
def test_a_read_after_a_popen_child_ends_is_gits(tmp_path, monkeypatch) -> None:
    """385 R2: a `Popen` child runs beside the parent, so the memo is emptied again once it has
    ended: a tip the parent read while `_run_group()`'s or `run_probe()`'s child ran, and the child
    then moved, is read anew once the call returns."""
    root = _repo(tmp_path)
    tree = _change(root, "001-aa")
    children = _stand_in_children(monkeypatch, root)
    for call in (
        lambda: RUN_GROUP(root, [(["train"], root)]),
        lambda: factory.landing.run_probe(tree, "probe {checkout}"),
    ):
        with factory.git_memo():
            call()
            child = children[-1]
            assert child.moved and child.moved[0] != child.moved[1], "the child moved HEAD"
            assert factory._git(root, "rev-parse", "HEAD") == child.moved[1], "the memo's tip"


# ---------------------------------------------------------------- the in-process harness (R6)


@pytest.mark.portable
def test_an_in_process_step_gets_a_fresh_memo_and_empties_the_parents(tmp_path, monkeypatch):
    """385 R6: an in-process step starts as a child would, with no memo, opening its own; once it
    returns the parent's memo is the same object, emptied, so a tip the step moved is read anew."""
    root = _repo(tmp_path)
    seen: list[object] = []

    def main() -> int:
        seen.append(factory._GIT_MEMO)
        with factory.git_memo():
            factory._git(root, "rev-parse", "HEAD")
            seen.append(factory._GIT_MEMO)
        _git(root, "commit", "-q", "--allow-empty", "-m", "the step moved it")
        print("{}")
        return 0

    monkeypatch.setattr(factory, "main", main)
    with factory.git_memo():
        parent = factory._GIT_MEMO
        old = factory._git(root, "rev-parse", "HEAD")
        assert parent, "the parent's memo holds the tip"
        code, _, _ = factory.train._run_one(root, ["train"], root)
        assert code == 0
        assert seen[0] is None, "the step started with the parent's memo"
        assert seen[1] is not None and seen[1] is not parent, "the step's memo is its own"
        assert factory._GIT_MEMO is parent and parent == {}, "the parent's, emptied"
        new = factory._git(root, "rev-parse", "HEAD")
    assert new == _git(root, "rev-parse", "HEAD") != old


@pytest.mark.portable
def test_an_in_process_step_that_raises_still_empties_the_parents_memo(tmp_path, monkeypatch):
    """385 R6, an exception included: a step that moves `HEAD` and then raises leaves the parent's
    memo the same object, emptied, so the moved tip is read anew."""
    root = _repo(tmp_path)

    def main() -> int:
        _git(root, "commit", "-q", "--allow-empty", "-m", "the step moved it")
        raise RuntimeError("the step failed")

    monkeypatch.setattr(factory, "main", main)
    with factory.git_memo():
        parent = factory._GIT_MEMO
        old = factory._git(root, "rev-parse", "HEAD")
        assert parent, "the parent's memo holds the tip"
        with pytest.raises(RuntimeError, match="the step failed"):
            factory.train._run_one(root, ["train"], root)
        assert factory._GIT_MEMO is parent and parent == {}, "the parent's, emptied"
        new = factory._git(root, "rev-parse", "HEAD")
    assert new == _git(root, "rev-parse", "HEAD") != old


# ---------------------------------------------------------------- a command's memo (R1)

INTENT = """---
id: 001
slug: aa
tier: 1
impact: none
stage: build
---

# 001 — AA

## Approach

It does what it says.
"""


@pytest.mark.portable
def test_a_factory_command_asks_each_read_once(tmp_path, capsys, monkeypatch) -> None:
    """385 R1: `factory.main()`, run in process from the main checkout on a read-only command
    about a change in its worktree (`verdicts 001`, which finds the change's checkout, reads the
    config and its base more than once), asks git each `keep`-class question once for a root;
    and leaves no memo once it returns."""
    root = _repo(tmp_path)
    tree = _change(root, "001-aa")
    (tree / ".sdlc" / "work" / "001-aa" / "intent.md").write_text(INTENT, "utf-8", newline="\n")
    _git(tree, "commit", "-q", "-am", "intent")
    calls = git_calls(monkeypatch, children=True)
    monkeypatch.setattr("sys.argv", ["factory.py", "verdicts", "001"])
    monkeypatch.chdir(root)
    assert factory.main() == 0, capsys.readouterr()
    assert '"next"' in capsys.readouterr().out
    kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
    twice = sorted({c for c in kept if kept.count(c) > 1})
    assert kept and twice == [], f"asked again: {twice}"
    assert factory._GIT_MEMO is None, "the memo outlived its command"


# ---------------------------------------------------------------- a direct call's memo (388)


def _command_functions() -> dict[str, object]:
    """Every `cmd_*` reachable as `factory.cmd_*` or `factory.<module>.cmd_*`, a module being one
    the factory loads by path and binds (`factory` set to its `_Names`), by that dotted name."""
    found = {f"factory.{n}": f for n, f in vars(factory).items() if n.startswith("cmd_")}
    for owner, mod in vars(factory).items():
        if isinstance(mod, types.ModuleType) and isinstance(
            getattr(mod, "factory", None), factory._Names
        ):
            found |= {
                f"factory.{owner}.{n}": f for n, f in vars(mod).items() if n.startswith("cmd_")
            }
    return {name: fn for name, fn in found.items() if callable(fn)}


@pytest.mark.portable
def test_every_command_function_opens_the_memo() -> None:
    """388 R1: every command function, `factory.py`'s and each loaded module's, carries the mark
    `memo_call` sets, so a `cmd_*` added later without it fails here."""
    found = _command_functions()
    for module in ("landing", "autopilot", "holding", "parking", "train", "patch_round"):
        assert any(n.startswith(f"factory.{module}.cmd_") for n in found), module
    assert len(found) >= 48, sorted(found)
    bare = sorted(n for n, fn in found.items() if not getattr(fn, "_memo_call", False))
    assert bare == [], f"a command function that opens no memo: {bare}"


@pytest.mark.portable
def test_a_command_called_directly_asks_each_read_once(tmp_path, capsys, monkeypatch) -> None:
    """388 R2: `cmd_verdicts()` called directly, with no `main()`, from the main checkout on a
    change in its worktree (the checkout `change_root()` finds for it, as `main()` passes),
    asks git each `keep`-class question once for a root; and leaves no memo once it returns."""
    root = _repo(tmp_path)
    tree = _change(root, "001-aa")
    (tree / ".sdlc" / "work" / "001-aa" / "intent.md").write_text(INTENT, "utf-8", newline="\n")
    _git(tree, "commit", "-q", "-am", "intent")
    monkeypatch.chdir(root)
    where = factory.change_root(root, "001")
    assert where.resolve() == tree.resolve()
    calls = git_calls(monkeypatch, children=True)
    assert factory.cmd_verdicts(where, "001", None) == 0, capsys.readouterr()
    assert '"next"' in capsys.readouterr().out
    kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
    twice = sorted({c for c in kept if kept.count(c) > 1})
    assert kept and twice == [], f"asked again: {twice}"
    assert factory._GIT_MEMO is None, "the memo outlived its command"


@pytest.mark.portable
def test_a_command_memo_nests_and_ends_with_its_call(tmp_path) -> None:
    """388 R3: a command called inside an open memo shares it and leaves it open; one that raises
    leaves no memo it opened; one called inside `git_memo_off()` opens its own, which ends with
    the call, so the loops keep nothing across steps."""
    root = _repo(tmp_path)
    seen: list[object] = []

    @factory.memo_call
    def command(fail: bool = False) -> int:
        seen.append(factory._GIT_MEMO)
        factory._git(root, "rev-parse", "HEAD")
        if fail:
            raise RuntimeError("the command failed")
        return 0

    with factory.git_memo():
        outer = factory._GIT_MEMO
        assert command() == 0
        assert seen[-1] is outer and factory._GIT_MEMO is outer and outer, "the outer, shared"
    assert factory._GIT_MEMO is None
    with pytest.raises(RuntimeError, match="the command failed"):
        command(fail=True)
    assert seen[-1] is not None and factory._GIT_MEMO is None, "a raising call's memo outlived it"
    with factory.git_memo():
        outer = factory._GIT_MEMO
        with factory.git_memo_off():
            assert command() == 0
            assert seen[-1] is not None and seen[-1] is not outer, "its own, inside the loop"
            assert factory._GIT_MEMO is None, "the step's memo outlived it in the loop"
        assert factory._GIT_MEMO is outer


@pytest.mark.portable
def test_a_write_inside_a_command_memo_is_seen(tmp_path) -> None:
    """388 R4: a function wrapped as the commands are reads a branch tip, commits through
    `factory._git`, and reads again: the second read is git's new tip, never the memo's."""
    root = _repo(tmp_path)

    @factory.memo_call
    def command() -> tuple[str, str]:
        old = factory._git(root, "rev-parse", "main")
        assert factory._GIT_MEMO, "the read is kept"
        factory._git(root, "commit", "-q", "--allow-empty", "-m", "a write inside")
        return old, factory._git(root, "rev-parse", "main")

    old, new = command()
    assert new == _git(root, "rev-parse", "main") != old


def _toml(root: Path, text: str) -> None:
    (root / ".sdlc" / "factory.toml").write_text(text, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "factory.toml")


@pytest.mark.portable
def test_the_base_factory_is_read_once_a_commit(tmp_path, monkeypatch) -> None:
    """388 R5: with no memo open, `_base_factory()` called three times starts one `show` for the
    base's tip; each call gets a dict of its own; and after a commit to the base branch that
    changes `factory.toml`, the next call returns the new table. A base with no file is kept as
    none."""
    root = _repo(tmp_path)
    calls = git_calls(monkeypatch)
    assert [factory._base_factory(root) for _ in range(3)] == [{}, {}, {}]
    assert len(_counted(calls, "show")) == 1, calls
    _toml(root, 'mode = "auto"\n')
    del calls[:]
    first = factory._base_factory(root)
    assert first == {"mode": "auto"}
    first["mode"] = "changed by a caller"
    assert factory._base_factory(root) == factory._base_factory(root) == {"mode": "auto"}
    assert len(_counted(calls, "show")) == 1, calls
    _toml(root, 'mode = "default"\n')
    assert factory._base_factory(root) == {"mode": "default"}, "the old table, after a move"


@pytest.mark.portable
def test_a_worker_thread_never_opens_or_reads_the_memo(tmp_path) -> None:
    """388 R7: on a thread other than the main one, `load_config()` and a function wrapped as the
    commands are open no memo, leave the main thread's in place, never get its kept answer and
    add nothing to it."""
    root = _repo(tmp_path)
    key = (str(root), "text", ("rev-parse", "main"))
    seen: dict[str, object] = {}

    @factory.memo_call
    def command() -> str | None:
        seen["inside"] = factory._GIT_MEMO
        return factory._git(root, "rev-parse", "main")

    def work() -> None:
        seen["config"] = factory.load_config(root)
        seen["tip"] = command()

    with factory.git_memo():
        memo = factory._GIT_MEMO
        memo[key] = (0, "the main thread's kept answer\n")
        before = dict(memo)
        worker = threading.Thread(target=work)
        worker.start()
        worker.join()
        assert factory._GIT_MEMO is memo and seen["inside"] is memo, "the memo was replaced"
        assert memo == before, f"the worker added to the memo: {set(memo) - set(before)}"
    assert seen["tip"] == _git(root, "rev-parse", "main"), "the main thread's answer"
    assert "config" in seen


def test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8(tmp_path) -> None:
    """620: git's error quotes a name's raw bytes, which `_git_call()` never reads: it returns
    the failing exit rather than raise on decoding them."""
    root = _repo(tmp_path)
    exit_, out = factory._git_call(
        root, ("ls-files", "--error-unmatch", "--", "caf\udce9.lock"), "text"
    )
    assert exit_ != 0 and out == ""
    assert factory._git(root, "rev-parse", "--abbrev-ref", "HEAD") == "main"


def test_git_z_keeps_a_carriage_return_in_a_path(tmp_path) -> None:
    """753: a `-z` listing is read as git printed it, so a path holding `\\r` keeps it, where a
    text reading would turn it into `\\n`; a `text` reading still translates."""
    root = _repo(tmp_path)
    (root / "odd\rname.txt").write_text("x\n", encoding="utf-8", newline="\n")
    assert "odd\rname.txt" in factory._git_z(root, "ls-files", "-z", "--others")
    assert factory._git_call(root, ("ls-files", "-z", "--others"), "text")[1] == "odd\nname.txt\0"


# ---------------------------------------------------------------- one sdlc.py command (671)


def _config(root: Path, text: str) -> None:
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "config.toml")


@pytest.mark.portable
def test_config_at_shows_first_and_probes_only_on_failure(tmp_path, monkeypatch) -> None:
    """671 R1: `_config_at()` runs the `show` first and asks `rev-parse` only when it fails: one
    process for a ref whose config is there, parsed or not, two for a ref with none and for a
    missing ref, each answering as before; `_host_cases()` starts two on a base whose commit holds
    a config; and a read after a commit that changes the config is the new one."""
    root = _repo(tmp_path)
    calls = git_calls(monkeypatch)
    bare = sdlc._config_at(root, "refs/heads/main")
    assert bare == {s: dict(k) for s, k in sdlc.CONFIG_KEYS.items()}, "no config: the defaults"
    assert len(calls) == 2, calls
    del calls[:]
    assert sdlc._config_at(root, "refs/heads/nowhere") is None
    assert len(calls) == 2, calls
    _config(root, '[cases]\nscope = "true"\nrun = "true"\n')
    del calls[:]
    held = sdlc._config_at(root, "refs/heads/main")
    assert held["cases"] == {**sdlc.CONFIG_KEYS["cases"], "scope": "true", "run": "true"}
    assert len(calls) == 1, calls
    tip = _git(root, "rev-parse", "main")
    del calls[:]
    cases = sdlc._host_cases(root, "main")
    assert len(calls) == 2, calls
    assert cases == {"scope": "true", "run": "true", "commit": tip}
    _config(root, '[cases]\nscope = "false"\nrun = "true"\n')
    assert sdlc._config_at(root, "refs/heads/main")["cases"]["scope"] == "false", "a fresh read"
    _config(root, "[cases\n")
    del calls[:]
    assert sdlc._config_at(root, "refs/heads/main") is None, "a config that won't parse"
    assert len(calls) == 1, calls


@pytest.mark.portable
@pytest.mark.parametrize("argv", [["preflight", "001"], ["status"]])
def test_main_asks_for_the_root_once(tmp_path, capsys, monkeypatch, argv) -> None:
    """671 R2: `main()`, run in process, asks `rev-parse --show-toplevel` (the form with no `-C`)
    once a command, for one in `OWN_SCRIPT_CMDS` and one outside it alike."""
    assert ("preflight" in sdlc.OWN_SCRIPT_CMDS) and ("status" not in sdlc.OWN_SCRIPT_CMDS)
    root = _repo(tmp_path)
    _change(root, "001-aa")
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", *argv])
    calls = git_calls(monkeypatch)
    sdlc.main()
    capsys.readouterr()
    assert len([c for c in calls if c[:2] == ("rev-parse", "--show-toplevel")]) == 1, calls


def _on(calls: list[tuple[str, ...]], tree: Path, *words: str) -> list[tuple[str, ...]]:
    """The calls run in checkout `tree` (`-C <tree>`) whose argv holds every one of `words`."""
    return [
        c
        for c in calls
        if "-C" in c
        and Path(c[c.index("-C") + 1]).resolve() == tree.resolve()
        and all(w in c for w in words)
    ]


def _diff_trio(calls: list[tuple[str, ...]], tree: Path) -> list[int]:
    """How many `merge-base`, `diff --name-status` and `ls-files --others` ran in `tree`, the
    last as `changed_paths()` asks it: the docs pass's listing of the tracked files
    (`--cached`) is another question."""
    others = [c for c in _on(calls, tree, "ls-files", "--others") if "--cached" not in c]
    return [
        len(_on(calls, tree, "merge-base")),
        len(_on(calls, tree, "diff", "--name-status")),
        len(others),
    ]


def _own_layout(root: Path) -> None:
    """The files `_own_repo()` reads this plugin's repo by, and a case in `evals/`."""
    (root / ".claude-plugin").mkdir()
    manifest = root / ".claude-plugin" / "plugin.json"
    manifest.write_text('{"name": "sdlc"}', encoding="utf-8", newline="\n")
    (root / "scripts").mkdir()
    (root / "scripts" / "sdlc.py").write_text("x = 1\n", encoding="utf-8", newline="\n")
    (root / "evals" / "a-case").mkdir(parents=True)
    (root / "evals" / "a-case" / "prompt.md").write_text("Do it.\n", "utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the plugin's layout")


@pytest.mark.portable
@pytest.mark.parametrize("own", [False, True], ids=["host", "plugin"])
def test_preflight_reads_the_diff_once(tmp_path, capsys, monkeypatch, own) -> None:
    """671 R3: `preflight` runs one `merge-base`, one `diff --name-status` and one `ls-files
    --others` in the change's checkout, its one diff feeding `nits`, `risk`, `context`, `passes`
    and, in the plugin's own repo, `cases`."""
    root = _repo(tmp_path)
    if own:
        _own_layout(root)
    tree = _change(root, "001-aa", {"a.txt": "changed\n"})
    calls = git_calls(monkeypatch)
    sdlc.cmd_preflight(root, "001")
    out = capsys.readouterr().out
    assert '"risk"' in out and ('"cases": [' in out or '"scope": [' in out) == own
    assert _diff_trio(calls, tree) == [1, 1, 1], calls


def _listings(calls: list[tuple[str, ...]], tree: Path) -> tuple[int, int]:
    """How many `ls-files` in `tree` asked for the untracked files, and how many for the tracked."""
    listed = _on(calls, tree, "ls-files")
    return (
        len([c for c in listed if "--others" in c]),
        len([c for c in listed if "--cached" in c]),
    )


def _docs_pass(out: str) -> dict:
    return json.loads(out)["passes"]["docs"]


def _tests_only(root: Path, doc: str | None) -> Path:
    """Change 001-aa, whose diff adds `tests/test_a.py` alone, over a main that holds
    `.claude/CLAUDE.md` saying `doc`, when given."""
    if doc is not None:
        (root / ".claude").mkdir()
        (root / ".claude" / "CLAUDE.md").write_text(doc, encoding="utf-8", newline="\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a doc")
    tree = _change(root, "001-aa")
    (tree / "tests").mkdir()
    (tree / "tests" / "test_a.py").write_text("x = 1\n", encoding="utf-8", newline="\n")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "a test")
    return tree


@pytest.mark.portable
@pytest.mark.parametrize("doc", [None, "Run the suite.\n", "Run test_a.py.\n"])
def test_preflight_lists_the_untracked_files_once(tmp_path, capsys, monkeypatch, doc) -> None:
    """677: on a tests-only diff, `preflight` lists the checkout's untracked files once, in the
    diff's reading, and its tracked files once, for the docs pass, which applies as before: only
    when a doc names the changed test. A diff outside `tests/` settles the pass with no listing
    at all."""
    root = _repo(tmp_path)
    tree = _tests_only(root, doc)
    calls = git_calls(monkeypatch)
    sdlc.cmd_preflight(root, "001")
    assert _docs_pass(capsys.readouterr().out)["applies"] == bool(doc and "test_a" in doc)
    assert _listings(calls, tree) == (1, 1), calls
    (tree / "b.txt").write_text("b\n", encoding="utf-8", newline="\n")
    del calls[:]
    sdlc.cmd_preflight(root, "001")
    assert _docs_pass(capsys.readouterr().out)["applies"], "a path outside tests/"
    assert _listings(calls, tree) == (1, 0), calls


@pytest.mark.portable
def test_the_docs_pass_reads_untracked_docs_from_the_diff(tmp_path) -> None:
    """677: `_docs_applies()` asks git for the tracked files alone, and reads an untracked doc
    from the paths the caller's diff already listed (`diffed`)."""
    root = _repo(tmp_path)
    tree = _tests_only(root, None)
    (tree / ".claude").mkdir()
    (tree / ".claude" / "CLAUDE.md").write_text("Run test_a.py.\n", "utf-8", newline="\n")
    listed = sdlc._docs_list_at(root, "main")
    changed = ["tests/test_a.py"]
    assert sdlc._docs_applies(tree, listed, changed, diffed=[".claude/CLAUDE.md"]) is None
    assert sdlc._docs_applies(tree, listed, changed) is not None, "git lists the tracked alone"


def _statuses(monkeypatch, intent: Path) -> list[bool]:
    """For each `git status --porcelain` started from now on, whether `intent` then read
    `stage: shipped`."""
    seen: list[bool] = []
    real = subprocess.run

    def run(argv, *args, **kwargs):
        listed = isinstance(argv, (list, tuple)) and argv[:1] == ["git"]
        if listed and "status" in argv and "--porcelain" in argv:
            seen.append("stage: shipped" in intent.read_text(encoding="utf-8"))
        return real(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", run)
    return seen


@pytest.mark.portable
def test_ship_reads_the_diff_once_and_status_twice(tmp_path, capsys, monkeypatch) -> None:
    """671 R5: a `ship` that stages runs the diff's `merge-base`, `diff --name-status` and
    `ls-files --others` once each in the change's checkout, and `git status --porcelain` twice:
    once before the stamp, and once after `intent.md` reads `stage: shipped`, the one it stages
    from."""
    import intents

    root = _repo(tmp_path)
    head = "---\nid: 001\nslug: aa\ntier: 1\nimpact: patch\nstage: build\nupdated: 2026-10-01\n"
    text = intents.written(head + "---\n\n# 001 — AA\n")
    tree = _change(root, "001-aa", {".sdlc/work/001-aa/intent.md": text})
    (tree / "a.txt").write_text("changed\n", encoding="utf-8", newline="\n")
    intent = tree / ".sdlc" / "work" / "001-aa" / "intent.md"
    statuses = _statuses(monkeypatch, intent)
    calls = git_calls(monkeypatch)
    assert sdlc.cmd_ship(root, "001") == 0, capsys.readouterr()
    assert "staged a.txt" in capsys.readouterr().out
    assert _diff_trio(calls, tree) == [1, 1, 1], calls
    assert statuses == [False, True], statuses


def _ignores(calls: list[tuple[str, ...]]) -> list[tuple[str, ...]]:
    return [c for c in calls if "check-ignore" in c]


@pytest.mark.portable
def test_one_check_ignore_reads_the_folder_and_its_parts(tmp_path, monkeypatch) -> None:
    """671 R6: one `check-ignore --stdin` says both whether `.sdlc/work/` itself is ignored and
    which of a change folder's parts are: a folder that isn't on disk yet is still reported, by
    its slash; `!.sdlc/work/` after that rule ignores nothing; outside git both are None."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").rmdir()
    assert not (root / ".sdlc" / "work").exists()
    (root / ".gitignore").write_text(".sdlc/work/\n", encoding="utf-8", newline="\n")
    calls = git_calls(monkeypatch)
    whole, hits = sdlc.ignore_reading(root)
    assert whole is True and hits, hits
    assert all(h["path"] != ".sdlc/work/" for h in hits), hits
    assert len(_ignores(calls)) == 1 and "--stdin" in _ignores(calls)[0], calls
    (root / ".gitignore").write_text(".sdlc/work/\n!.sdlc/work/\n", encoding="utf-8", newline="\n")
    assert sdlc.ignore_reading(root) == (False, [])
    outside = tmp_path / "outside"
    outside.mkdir()
    assert sdlc.ignore_reading(outside) == (None, None)


@pytest.mark.portable
@pytest.mark.parametrize("command", ["config", "vet", "analyze", "new", "readiness", "seeds"])
def test_each_command_asks_check_ignore_once(tmp_path, capsys, monkeypatch, command) -> None:
    """671 R6: `config`, `vet`, `status`'s `analyze()`, `new`, `readiness` and `seed_context()`
    each start one `check-ignore`, the whole folder's rule and its parts' read together."""
    root = _repo(tmp_path)
    monkeypatch.chdir(root)
    run = {
        "config": lambda: sdlc.cmd_config(root),
        "vet": lambda: sdlc.cli_vet(root, root, types.SimpleNamespace(strict=False)),
        "analyze": lambda: sdlc.analyze(root),
        "new": lambda: sdlc.cmd_new(root, "reopen-drafts", 1, None),
        "readiness": lambda: sdlc.cmd_readiness(root),
        "seeds": lambda: sdlc.seed_context(root),
    }[command]
    calls = git_calls(monkeypatch)
    run()
    capsys.readouterr()
    assert len(_ignores(calls)) == 1, _ignores(calls)


@pytest.mark.portable
def test_status_asks_check_ignore_once_from_the_main_checkout(tmp_path, capsys, monkeypatch):
    """671 R7: an in-process `status` from the main checkout asks `check-ignore` once, `next_up()`
    taking `analyze()`'s answer; from a change's worktree, whose `.gitignore` may differ, twice."""
    root = _repo(tmp_path)
    tree = _change(root, "001-aa")
    for where, want in ((root, 1), (tree, 2)):
        monkeypatch.chdir(where)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        calls = git_calls(monkeypatch)
        sdlc.main()
        capsys.readouterr()
        assert len(_ignores(calls)) == want, (where, _ignores(calls))


def _three_changes(root: Path) -> list[Path]:
    """Two change worktrees, and a third stopped mid-rebase (its HEAD detached)."""
    trees = [_change(root, name) for name in ("001-aa", "002-bb")]
    stopped = _change(root, "003-cc", {"a.txt": "cc\n"})
    (root / "a.txt").write_text("main\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main edits a")
    rebase = subprocess.run(
        ["git", "-C", str(stopped), "rebase", "-q", "main"], capture_output=True, encoding="utf-8"
    )
    assert rebase.returncode != 0 and _git(stopped, "branch", "--show-current") == "", rebase
    return [*trees, stopped]


@pytest.mark.portable
@pytest.mark.parametrize("command", ["preflight", "status", "status --json", "board", "next_id"])
def test_each_command_lists_the_worktrees_once(tmp_path, capsys, monkeypatch, command) -> None:
    """671 R8: `preflight`, `status` in text and with `--json`, one board `state()` and
    `next_id()` (inside `claim()`'s lock) each start one `git worktree list --porcelain`, in a
    layout with two change worktrees and a third stopped mid-rebase."""
    root = _repo(tmp_path)
    _three_changes(root)
    monkeypatch.chdir(root)
    board = sdlc._load_board()
    run = {
        "preflight": lambda: sdlc.cmd_preflight(root, "001"),
        "status": lambda: sdlc.cli_status(root, root, types.SimpleNamespace(all=False, json=False)),
        "status --json": lambda: sdlc.cli_status(
            root, root, types.SimpleNamespace(all=False, json=True)
        ),
        "board": lambda: board.state(root),
        "next_id": lambda: sdlc.next_id(root),
    }[command]
    calls = git_calls(monkeypatch)
    run()
    capsys.readouterr()
    listings = _counted(calls, "worktree", "list", "--porcelain")
    assert len(listings) == 1, len(listings)


def _reading(command: str, root: Path):
    """One in-process `status`, or one board `state()`, of the checkout `root`."""
    if command == "board":
        board = sdlc._load_board()
        return lambda: board.state(root)
    return lambda: sdlc.cli_status(root, root, types.SimpleNamespace(all=False, json=False))


@pytest.mark.portable
@pytest.mark.parametrize("command", ["status", "board"])
def test_the_base_factory_toml_is_shown_once_a_reading(tmp_path, capsys, monkeypatch, command):
    """671 R9: one `status` run, and one board `state()` with two factory cards at `build`, each
    show the base branch's `.sdlc/factory.toml` once, its text read by the park deadline and the
    machine's budget alike."""
    root = _repo(tmp_path)
    _toml(root, "[park]\ndeadline = 30\n")
    for name in ("001-aa", "002-bb"):
        tree = _change(root, name)
        intent = INTENT.replace("id: 001", f"id: {name[:3]}").replace(
            "slug: aa", f"slug: {name[4:]}"
        )
        (tree / ".sdlc" / "work" / name / "intent.md").write_text(intent, "utf-8", newline="\n")
        (tree / ".sdlc" / "work" / name / "runs").mkdir()
        _git(tree, "commit", "-q", "-am", "intent")
    monkeypatch.chdir(root)
    run = _reading(command, root)
    calls = git_calls(monkeypatch)
    run()
    capsys.readouterr()
    shown = _counted(calls, "show", "refs/heads/main:.sdlc/factory.toml")
    assert len(shown) == 1, shown


@pytest.mark.portable
@pytest.mark.parametrize("command", ["status", "board"])
def test_a_checkout_s_status_is_read_once_a_reading(tmp_path, capsys, monkeypatch, command):
    """671 R10: two open changes whose folders are in the main checkout cost one `git status` of
    it, in one `status` run and in one board `state()`, each keeping the `touched_ago` and `quiet`
    it had."""
    root = _repo(tmp_path)
    for n, name in enumerate(("001-aa", "002-bb"), start=1):
        folder = root / ".sdlc" / "work" / name
        folder.mkdir()
        intent = INTENT.replace("id: 001", f"id: 00{n}").replace("slug: aa", f"slug: {name[4:]}")
        (folder / "intent.md").write_text(intent, encoding="utf-8", newline="\n")
    monkeypatch.chdir(root)
    run = _reading(command, root)
    calls = git_calls(monkeypatch)
    run()
    out = capsys.readouterr().out
    statuses = [c for c in calls if "status" in c and "--porcelain" in c and "-z" in c
                and Path(c[c.index("-C") + 1]).resolve() == root.resolve()]  # fmt: skip
    assert len(statuses) == 1, statuses
    if command == "status":
        assert "001-aa" in out and "002-bb" in out
    # Each change's time is what its own read gives, the main checkout's other edits left out.
    (root / "a.txt").write_text("edited\n", encoding="utf-8", newline="\n")
    open_ = sdlc.analyze(root)["open"]
    shared: dict = {}
    alone = [sdlc.last_touched(root, rec, "main") for rec in open_]
    assert [sdlc.last_touched(root, rec, "main", shared) for rec in open_] == alone
    assert len(open_) == 2 and None not in alone and len(shared) == 1
