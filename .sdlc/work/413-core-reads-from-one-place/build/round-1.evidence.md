# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 086c57dd-0656-4f9e-8e33-384880261640
Task: build

### Call 1

Command:
    ls .sdlc/work/413-core-reads-from-one-place && cat .sdlc/work/413-core-reads-from-one-place/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/413-core-reads-from-one-place && cat .sdlc/work/413-core-reads-from-one-place/*.md
Exit: 0
Output:
      the one a change can't steer (367).

    ## Constraints

    - The lock file's path is unchanged, in git and outside it.
    - No test's assertion is loosened.

    ## Open questions

    None.

    ## Approach

    In `cmd_context()`, default the base from `load_config(main_root(root))`, as 367's commands do.
    In `_lock_path()` and `board.py`'s read, call `sdlc.git_common_dir(home)` and keep the existing
    fallback when it returns None. In `tests/conftest.py`'s fixture, write empty ignore and attributes
    files and point `core.excludesFile` and `core.attributesFile` at them in the config it writes. Add a
    test for each.

    Nits taken in: 2026-12-15-13, 2026-12-13-9.

### Call 3

Command:
    grep -n "def cmd_context" -A40 scripts/sdlc.py | head -60; grep -n "def git_common_dir" -A30 scripts/sdlc.py; grep -n "def _lock_path" -A25 scripts/closing.py; grep -n "git-common-dir" -B10 -A12 scripts/board.py; sed -n 1,80p tests/conftest.py
Exit: 0
Output:
            and args
            and args[0] == "git"
            and type(args[0]) is str
            and _FORKS.isdisjoint(kwargs)
        ):
            env = kwargs.get("env")
            path = (os.environ if env is None else env).get("PATH")
            git = _find_git(path) if isinstance(path, str) else None
            if git:
                kwargs = {**kwargs, "executable": git, "close_fds": False}
        _REAL_INIT(self, args, *rest, **kwargs)


    _spawn_git.__wrapped__ = _REAL_INIT


    def _install(platform: str, environ) -> None:
        """Wrap `Popen.__init__` on macOS unless `SDLC_TESTS_FORK_GIT=1`, once however often the
        module is imported; anywhere else it stays the interpreter's own."""
        if platform != "darwin" or environ.get("SDLC_TESTS_FORK_GIT") == "1":

### Call 4

Command:
    grep -n "GIT_CONFIG\|excludes\|attributesFile\|XDG\|gitconfig" tests/conftest.py; grep -rn "_lock_path\|_common_dir" scripts tests | grep -v "^scripts/closing.py:10[2-7]" | head -40
Exit: 0
Output:
    scripts/sdlc.py:4046:    where = git_common_dir(home)
    scripts/sdlc.py:4136:    return git_common_dir(root)
    tests/test_git_reads.py:109:    """Every string constant `name` in `sdlc.py` outside `git_common_dir()`."""
    tests/test_git_reads.py:114:        if isinstance(f, ast.FunctionDef) and f.name == "git_common_dir"
    tests/test_git_reads.py:125:def test_the_common_dir_is_read_in_one_place(tmp_path, monkeypatch) -> None:
    tests/test_git_reads.py:126:    """385 R9: `sdlc.py` asks git for a checkout's common dir in `git_common_dir()` alone, once
    tests/test_git_reads.py:129:    assert outside == [], f"`--git-common-dir` read outside git_common_dir(), lines {outside}"
    tests/test_git_reads.py:133:    common = sdlc.git_common_dir(root)
    tests/test_git_reads.py:135:    assert sdlc.git_common_dir(root) == common
    tests/test_git_reads.py:140:    assert sdlc.git_common_dir(later) is None and sdlc.main_root(later) == later
    tests/test_git_reads.py:142:    assert sdlc.git_common_dir(later).resolve() == (later / ".git").resolve()
    tests/test_train.py:277:    lock = str(sdlc.closing._lock_path(root))
    tests/test_gate_queue.py:625:def test_urgent_is_set_in_the_common_dir_alone(tmp_path, capsys) -> None:
    tests/test_board.py:2698:def _run_lock_path(root: Path) -> Path:
    tests/test_board.py:2706:    fd = os.open(_run_lock_path(root), os.O_RDWR | os.O_CREAT, 0o644)
    tests/test_board.py:2757:    assert not _run_lock_path(repo).exists()
    tests/test_board.py:2760:    assert _run_lock_path(repo).exists()
    tests/test_board.py:2769:    lock = _run_lock_path(repo)
    tests/test_modules.py:42:    "_lock_path",
    tests/test_windows.py:173:    assert sdlc.closing._lock_path(bare) == bare / ".sdlc" / "lock"

### Call 5

Command:
    sed -n 85,130p tests/conftest.py; sed -n 100,145p tests/test_git_reads.py; sed -n 260,290p scripts/board.py; sed -n 160,180p tests/test_windows.py
Exit: 0
Output:
            os.close(fd)


    def test_the_lock_is_a_file_in_the_git_dir_that_git_status_never_shows(tmp_path: Path) -> None:
        """R2, R4: inside git the lock is `sdlc.lock` beside the objects; outside, `.sdlc/lock`."""
        root = _repo(tmp_path)
        with sdlc.closing._main_lock(root):
            pass
        assert (root / ".git" / "sdlc.lock").is_file()
        assert _git(root, "status", "--porcelain") == ""
        bare = tmp_path / "bare"
        bare.mkdir()
        assert sdlc.closing._lock_path(bare) == bare / ".sdlc" / "lock"


    @pytest.mark.skipif(os.name == "nt", reason="the flock pair; Windows has its own")
    def test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open(tmp_path: Path) -> None:
        """317: `closing._unlock()` releases a flock itself, never leaving it to the descriptor's
        close: once it returns, another descriptor takes the lock without waiting."""
        path = tmp_path / "lock"

### Call 6

Command:
    grep -n "def test.*context" tests/*.py | head -20; grep -n "def git_calls" -A15 tests/*.py | head -20; grep -n "^def _repo\|^def _git\|^from\|^import" tests/test_git_reads.py
Exit: 0
Output:
    tests/factory_helpers.py-67-
    tests/factory_helpers.py-68-    def run(argv, *args, **kwargs):
    tests/factory_helpers.py-69-        mine = children or not in_process.inside()
    tests/factory_helpers.py-70-        if mine and isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
    tests/factory_helpers.py-71-            calls.append(tuple(str(a) for a in argv[1:]))
    tests/factory_helpers.py-72-        return real(argv, *args, **kwargs)
    tests/factory_helpers.py-73-
    6:from __future__ import annotations
    8:import ast
    9:import importlib.util
    10:import os
    11:import subprocess
    12:import threading
    13:import types
    14:from pathlib import Path
    16:import in_process
    17:import pytest
    18:from factory_helpers import git_calls
    43:def _git(root: Path, *args: str) -> str:
    50:def _repo(tmp_path: Path) -> Path:

### Call 7

Command:
    sed -n 1610,1660p tests/test_sdlc.py; sed -n 1830,1925p tests/test_sdlc.py; sed -n 20,60p tests/test_git_reads.py
Exit: 0
Output:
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

### Call 8

Command:
    grep -n "^def _repo\b\|^def _repo(\|^def _opened\|^def _context\|^def _with_docs\|^def _commit_on_main" -A16 tests/test_sdlc.py | head -100
Exit: 0
Output:
    1815-    return code, (json.loads(out) if out else {})
    1816-
    1817-
    1818:def _with_docs(tmp_path: Path) -> Path:
    1819-    """A repo with a root CLAUDE.md, one above src/api/ and one above an untouched folder."""
    1820-    root = _repo(tmp_path)
    1821-    for rel, text in {
    1822-        "CLAUDE.md": "# ctx\nRun `make check`. The entry point is src/api/old.py.\n",
    1823-        "src/api/CLAUDE.md": "# api\nHandlers live in src/api/handlers.py.\n",
    1824-        "src/api/handlers.py": "x = 1\n",
    1825-        "src/api/old.py": "y = 1\n",
    1826-        "lib/CLAUDE.md": "# lib\n",
    1827-        "lib/util.py": "z = 1\n",
    1828-    }.items():
    1829-        (root / rel).parent.mkdir(parents=True, exist_ok=True)
    1830-        (root / rel).write_text(text, encoding="utf-8")
    1831-    _git(root, "add", "-A")
    1832-    _git(root, "commit", "-q", "-m", "docs")
    1833-    _git(root, "checkout", "-q", "-b", "001-change")
    1834-    return root

### Call 9

Command:
    uv run --group dev pytest tests/test_sdlc.py::test_context_takes_its_base_from_the_main_checkout -q 2>&1 | tail -8
Exit: 0
Output:
    E
    E         - main
    E         + other

    tests/test_sdlc.py:1647: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_context_takes_its_base_from_the_main_checkout
    1 failed in 1.01s

### Call 10

Command:
    uv run --group dev pytest tests/test_sdlc.py -q -k "context" 2>&1 | tail -3
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 326 deselected in 1.50s

### Call 11

Command:
    grep -n "board =\|_board()\|def _load_board\|load_board" scripts/sdlc.py tests/test_board.py | head
Exit: 0
Output:
    scripts/sdlc.py:8652:def _load_board():
    scripts/sdlc.py:8712:    return _load_board().cmd_board(root, args.port)
    tests/test_board.py:39:board = sdlc._load_board()
    tests/test_board.py:1772:    return scripts, copy._load_board()
    tests/test_board.py:3585:    calls = re.findall(r"(?<!def )_load_board\(\)", source)
    tests/test_board.py:3586:    assert len(calls) == 1 and "return _load_board().cmd_board(root, args.port)" in source
    tests/test_board.py:3592:    monkeypatch.setattr(sdlc, "_load_board", refuse)

### Call 12

Command:
    uv run --group dev pytest tests/test_git_reads.py::test_closing_and_the_board_read_the_common_dir_through_sdlc -q 2>&1 | tail -6
Exit: 0
Output:
    E             ...Full output truncated (1467 lines hidden), use '-vv' to show

    tests/test_git_reads.py:152: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_closing_and_the_board_read_the_common_dir_through_sdlc
    1 failed in 0.39s

### Call 13

Command:
    uv run --group dev pytest tests/test_git_reads.py::test_closing_and_the_board_read_the_common_dir_through_sdlc -q 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.27s

### Call 14

Command:
    grep -rn "GIT_CONFIG_GLOBAL\|gpgsign\|353" tests/*.py | grep -v conftest | head
Exit: 0
Output:
    tests/test_suite_shape.py:74:    """A person's `commit.gpgsign` (here with a `gpg.program` that doesn't exist, in a stand-in
    tests/test_suite_shape.py:76:    `GIT_CONFIG_GLOBAL` at an empty file and sets `GIT_CONFIG_NOSYSTEM` for every test, and each
    tests/test_suite_shape.py:79:    hostile = "[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = /nonexistent/gpg\n"
    tests/test_suite_shape.py:93:    monkeypatch.delenv("GIT_CONFIG_GLOBAL", raising=False)
    tests/test_suite_shape.py:96:    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "no-such-config"))
    tests/test_suite_shape.py:106:    (353): both sit beneath the test's own patches, where its `undo()` can't take them away."""
    tests/test_suite_shape.py:109:    assert os.environ.get("GIT_CONFIG_GLOBAL")

### Call 15

Command:
    sed -n 1,125p tests/test_suite_shape.py
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 16

Command:
    uv run --group dev pytest tests/test_suite_shape.py::test_a_global_ignore_never_reaches_a_test -q 2>&1 | tail -12
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 17

Command:
    uv run --group dev pytest tests/test_suite_shape.py::test_a_global_ignore_never_reaches_a_test -q 2>&1 | tail -12
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 18

Command:
    uv run --group dev pytest tests/test_suite_shape.py::test_a_global_ignore_never_reaches_a_test -q 2>&1 | tail -12
Exit: 0
Output:
            _git_out(root, "init", "-q")
            (root / "x.hidden").write_text("x\n", encoding="utf-8", newline="\n")
            (root / "y.txt").write_text("y\n", encoding="utf-8", newline="\n")

    >       assert "x.hidden" in _git_out(root, "status", "--porcelain")
    E       AssertionError: assert 'x.hidden' in '?? y.txt\n'
    E        +  where '?? y.txt\n' = _git_out(PosixPath('<tmp>/pytest-of-<user>/pytest-1447/test_a_global_ignore_never_rea0/repo'), 'status', '--porcelain')

    tests/test_suite_shape.py:128: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_a_global_ignore_never_reaches_a_test
    1 failed in 36.18s

### Call 19

Command:
    uv run --group dev pytest tests/test_suite_shape.py -q 2>&1 | tail -4
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 20

Command:
    uv run --group dev pytest tests/test_suite_shape.py -q 2>&1 | tail -4
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 1.62s

### Call 21

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_git_reads.py tests/test_modules.py tests/test_windows.py tests/test_board.py tests/test_suite_shape.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 90%]
    ........................................................................ [ 97%]
    .....................                                                    [100%]
    889 passed, 68 skipped in 179.95s (0:02:59)

### Call 22

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/closing.py scripts/board.py tests/conftest.py tests/test_sdlc.py tests/test_git_reads.py tests/test_suite_shape.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/closing.py scripts/board.py tests/conftest.py tests/test_sdlc.py tests/test_git_reads.py tests/test_suite_shape.py
Exit: 0
Output:
    All checks passed!
    7 files already formatted

### Call 23

Command:
    uv run --group dev pytest tests/test_sdlc.py::test_context_takes_its_base_from_the_main_checkout tests/test_sdlc.py::test_status_context_and_nits_read_a_trunk_that_isnt_main -q
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 3.65s

### Call 24

Command:
    git status --short && git log --oneline -1
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301s, so the command didn't run

## Run 2

Session: 086c57dd-0656-4f9e-8e33-384880261640
Task: mend
Replaced: 53f5e98bb1318f0c

### Call 1

Command:
    uv run --group dev pytest tests/test_suite_shape.py -q
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 2

Command:
    uv run --group dev pytest tests/test_suite_shape.py -q
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 3

Command:
    uv run --group dev pytest tests/test_suite_shape.py -q
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 4

Command:
    uv run --group dev pytest tests/test_suite_shape.py -q
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 5

Command:
    uv run --group dev pytest tests/test_suite_shape.py -q
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 6

Command:
    uv run --group dev pytest tests/test_suite_shape.py -q
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 1.42s

### Call 7

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_git_reads.py tests/test_modules.py tests/test_windows.py tests/test_board.py tests/test_suite_shape.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 15%]
    ........................................................................ [ 22%]
    ........................................................................ [ 30%]
    ........................................................................ [ 37%]
    ........................................................................ [ 45%]
    ................................................................sss..... [ 52%]
    ....ss..................................s.sssssssss..s.................. [ 60%]
    .....s......................................ss.........ss.....s......... [ 67%]
    ss..............ss......sssssssss..s................sssss.ss..s......sss [ 75%]
    ..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s..................... [ 82%]
    ........................................................................ [ 90%]
    ........................................................................ [ 97%]
    .....................                                                    [100%]
    889 passed, 68 skipped in 137.12s (0:02:17)

