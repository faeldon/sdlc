# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e0f078c6-1da2-49fd-915a-37a66c5fc57b
Task: rework

### Call 1

Command:
    cat .sdlc/work/385-git-reads-memo/reviews/round-1/verified.md | head -60; sed -n 990,1060p plugins/factory/scripts/landing.py; sed -n 3770,3805p plugins/factory/scripts/landing.py; grep -n "_stop(\|_kill_group(" plugins/factory/scripts/*.py
Exit: 0
Output:
    def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
        """The groups of commands the reading's step takes, each group started together; or, for a
        step that is the person's (R4), the stop: `next`, `change`, `cause`, `reason`, `way_on`."""
    plugins/factory/scripts/factory.py:1777:    untestable (`run_state.early_stop()`). `built` once round `n`'s report exists; `light` while
    plugins/factory/scripts/factory.py:1789:    stuck, untestable = run_state.early_stop(folder, [r for r in rounds if r["round"] < n], first)
    plugins/factory/scripts/factory.py:2615:    changes still kept, or that stopped early (`early_stop()`), only an ESCALATE that asks the
    plugins/factory/scripts/factory.py:3718:    """The lines a record carries for a run stopped early (`early_stop()`): `- STUCK:` for each
    plugins/factory/scripts/factory.py:3953:      `build/round-<round+1>.md`. Never when the round stopped the run early (`early_stop()`):
    plugins/factory/scripts/factory.py:7086:# A run stopped early (`early_stop()`): each `- STUCK:` line a change kept two rounds running;
    plugins/factory/scripts/factory.py:11497:def _stop(proc: subprocess.Popen) -> None:
    plugins/factory/scripts/factory.py:11667:        _stop(proc)
    plugins/factory/scripts/factory.py:11730:                _stop(proc)
    plugins/factory/scripts/landing.py:951:def _kill_group(proc: subprocess.Popen) -> None:
    plugins/factory/scripts/landing.py:1041:            _kill_group(proc)
    plugins/factory/scripts/landing.py:1046:            _kill_group(proc)
    plugins/factory/scripts/landing.py:3083:        return _train_stop(main, state)
    plugins/factory/scripts/landing.py:3601:def _train_stop(main: Path, state: dict) -> int:
    plugins/factory/scripts/run_state.py:4:`agent` builds its prompt from, and the helpers only it calls: the early stop (`early_stop()`),
    plugins/factory/scripts/run_state.py:170:    stuck, untestable = early_stop(folder, rounds, first)
    plugins/factory/scripts/run_state.py:495:def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:

### Call 2

Command:
    grep -n "setattr\|def in_process\|_REAL_POPEN\|def _base_tree" tests/in_process.py plugins/factory/scripts/landing.py | head -30; sed -n 11490,11510p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _page_name(page: str) -> str:
        return re.sub(r"[^A-Za-z0-9._-]+", "-", page.strip("/")).strip("-") or "index"


    def _stop(proc: subprocess.Popen) -> None:
        """Stop the process group `shots` started, and only it: its children with it, whatever they
        are, and never anything found by name or port."""
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/T", "/F", "/PID", str(proc.pid)],
                capture_output=True, encoding="utf-8", errors="replace",
            )  # fmt: skip
            with suppress(subprocess.TimeoutExpired):
                proc.wait(timeout=STOP_GRACE)
            return
        import signal

        with suppress(ProcessLookupError, PermissionError):

### Call 3

Command:
    sed -n 66,104p tests/in_process.py; sed -n 925,950p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """A fresh checkout of `commit`'s tracked files under the system temp dir, from a throwaway
        index, LFS unfetched, removed when the block ends: nothing written into a checkout, an index
        or the worktree list. A copy of `sdlc.py`'s, pinned by a test. None when git couldn't."""
        tmp = Path(tempfile.mkdtemp(prefix="sdlc-cases-"))
        try:
            tree = tmp / "tree"
            tree.mkdir()
            env = {"GIT_INDEX_FILE": str(tmp / "index"), "GIT_LFS_SKIP_SMUDGE": "1"}
            made = _git_env(home, env, "read-tree", commit) is not None and _git_env(
                home, env, "checkout-index", "-a", f"--prefix={tree.as_posix()}/"
            ) is not None  # fmt: skip
            yield tree if made else None
        finally:
            _remove_workspace(tmp)


    def _their_words(line: str) -> str:
        """A host command's own last line, cut to 200 characters and quoted, so none poses as the
        plugin's words in a question. A copy of `sdlc.py`'s, pinned by a test."""
        return json.dumps(line.strip()[:200], ensure_ascii=False)

### Call 4

Command:
    grep -n "sleep\|Popen(" plugins/factory/scripts/*.py | grep -v '^\s*#' | grep -v '"""' 
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:290:# The longest the loop sleeps at once while only parked changes are left (222 R15), so a cancel or
    plugins/factory/scripts/autopilot.py:298:    time.sleep(max(0.0, seconds))
    plugins/factory/scripts/autopilot.py:1559:    sleeps until its retry in slices of at most `PARK_SLICE` seconds, reading the cancel file
    plugins/factory/scripts/factory.py:621:    by `_try_lock()` on each lock it takes, and after every sleep, so another process's move
    plugins/factory/scripts/factory.py:4456:            time.sleep(0.05)
    plugins/factory/scripts/factory.py:5865:                time.sleep(SLOT_GRACE_POLL)
    plugins/factory/scripts/factory.py:5885:                time.sleep(MEMORY_POLL)
    plugins/factory/scripts/factory.py:5933:                    time.sleep(CPU_POLL)
    plugins/factory/scripts/factory.py:5952:                time.sleep(SLOT_POLL)
    plugins/factory/scripts/factory.py:11612:        time.sleep(0.2)
    plugins/factory/scripts/factory.py:11657:            proc = subprocess.Popen(
    plugins/factory/scripts/holding.py:680:    time.sleep(max(0.0, seconds))
    plugins/factory/scripts/landing.py:1031:            proc = subprocess.Popen(
    plugins/factory/scripts/landing.py:3782:            proc = subprocess.Popen(
    plugins/factory/scripts/landing.py:3937:            time.sleep(LOCK_WAIT)
    plugins/factory/scripts/parking.py:269:    time.sleep(max(0.0, seconds))

### Call 5

Command:
    uv run --group dev pytest -q tests/test_git_reads.py 2>&1 | tail -30
Exit: 0
Output:
    .........                                                                [100%]
    9 passed in 3.12s

### Call 6

Command:
    uv run --group dev pytest -q tests/test_git_reads.py 2>&1 | grep -E "^E +AssertionError|^FAILED|passed|failed"
Exit: 0
Output:
    E       AssertionError: a Popen child the memo isn't emptied after: ['factory.py:_serve', 'landing.py:run_probe', 'landing.py:_run_group']
    E       AssertionError: a sleep with no forget right after it: ['factory.py:5885']
    E               AssertionError: the memo's tip
                raise RuntimeError("the step failed")
                with pytest.raises(RuntimeError, match="the step failed"):
    E           AssertionError: the parent's, emptied
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    FAILED tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo - Asse...
    FAILED tests/test_git_reads.py::test_a_read_after_a_popen_child_ends_is_gits
    FAILED tests/test_git_reads.py::test_an_in_process_step_that_raises_still_empties_the_parents_memo
    4 failed, 5 passed in 2.71s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_git_reads.py 2>&1 | grep -E "^E +AssertionError|^FAILED|passed|failed"
Exit: 0
Output:
    E       AssertionError: a Popen child the memo isn't emptied after: ['landing.py:run_probe']
    E       AssertionError: a sleep with no forget right after it: ['factory.py:5885']
    E               AssertionError: the memo's tip
                raise RuntimeError("the step failed")
                with pytest.raises(RuntimeError, match="the step failed"):
    E           AssertionError: the parent's, emptied
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    FAILED tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo - Asse...
    FAILED tests/test_git_reads.py::test_a_read_after_a_popen_child_ends_is_gits
    FAILED tests/test_git_reads.py::test_an_in_process_step_that_raises_still_empties_the_parents_memo
    4 failed, 5 passed in 2.91s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_git_reads.py 2>&1 | grep -E "^E +AssertionError|^FAILED|passed|failed"
Exit: 0
Output:
    E       AssertionError: a server stopped with no forget right after: ['factory.py:11729']
    E       AssertionError: a sleep with no forget right after it: ['factory.py:5885']
                raise RuntimeError("the step failed")
                with pytest.raises(RuntimeError, match="the step failed"):
    E           AssertionError: the parent's, emptied
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    FAILED tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo - Asse...
    FAILED tests/test_git_reads.py::test_an_in_process_step_that_raises_still_empties_the_parents_memo
    3 failed, 6 passed in 3.22s

### Call 9

Command:
    git diff --stat plugins/ && uv run --group dev pytest -q tests/test_git_reads.py tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
Exit: 0
Output:
     plugins/factory/scripts/autopilot.py |  25 ++++---
     plugins/factory/scripts/factory.py   | 122 ++++++++++++++++++++++++++++-------
     plugins/factory/scripts/holding.py   |   4 +-
     plugins/factory/scripts/landing.py   |  35 +++++++---
     plugins/factory/scripts/parking.py   |   4 +-
     5 files changed, 148 insertions(+), 42 deletions(-)
    ...........                                                              [100%]
    11 passed in 8.81s

### Call 10

Command:
    uv run --group dev ruff check tests/test_git_reads.py tests/in_process.py && uv run --group dev ruff format --check tests/test_git_reads.py tests/in_process.py
Exit: 1
Output:
       --> tests/test_git_reads.py:235:36
        |
    233 |                 if not isinstance(block, list):
    234 |                     continue
    235 |                 for stmt, after in zip(block, [*block[1:], None]):
        |                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    236 |                     if (
    237 |                         isinstance(stmt, ast.Expr)
        |
    help: Add explicit value for parameter `strict=`
        |
    234 |                     continue
        -                 for stmt, after in zip(block, [*block[1:], None]):
    235 +                 for stmt, after in zip(block, [*block[1:], None], strict=False):
    236 |                     if (
        |
    note: This is an unsafe fix and may change runtime behavior

    Found 1 error.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 11

Command:
    uv run --group dev ruff check tests/test_git_reads.py tests/in_process.py && uv run --group dev ruff format --check tests/test_git_reads.py tests/in_process.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 12

Command:
    uv run --group dev pytest -q tests/test_git_reads.py tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
Exit: 1
Output:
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
    >                   for stmt, after in zip(block, [*block[1:], None], strict=True):
                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E                   ValueError: zip() argument 2 is longer than argument 1

    tests/test_git_reads.py:235: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - V...
    FAILED tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo - Valu...
    2 failed, 9 passed in 8.18s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_git_reads.py tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
Exit: 0
Output:
    ...........                                                              [100%]
    11 passed in 8.65s

### Call 14

Command:
    uv run --group dev ruff check tests/test_git_reads.py tests/in_process.py && uv run --group dev ruff format --check tests/test_git_reads.py tests/in_process.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

