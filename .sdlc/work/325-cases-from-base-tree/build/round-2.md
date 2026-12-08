I made all five kept changes and both nits from round 1. Each new or tightened test failed with its fix removed and passes with it back: `test_host_cases.py` is 68 passed. I didn't run the full suite again; the gate does that.

- KEPT code, Windows pipe close: on a second timeout, `_kill_group()` now returns on Windows without closing the pipes, and leaves them to `communicate()`'s reader threads. POSIX still closes them. The docstring says why. The fake `Proc` in `test_a_timed_out_scope_on_windows_kills_the_tree` now has pipe objects, and the test asserts `close()` is never called on them.
- KEPT code, interrupt: `_host_scope()` now catches any other exception while it waits (`except BaseException: _kill_group(proc); raise`), so the scope's group is killed before the base tree is removed. New `portable` test `test_an_interrupted_scope_is_killed_with_its_group`: `communicate` raises `KeyboardInterrupt`, and the test asserts the group is killed once and the interrupt still reaches the caller.
- KEPT code, `READ_ONLY` comment: rewritten. The scope runs from a fresh checkout of the base branch's tip (`_base_tree()`, 325), gets the change's checkout as `{checkout}`, and the code it runs is the base branch's.
- KEPT test, R5 index check: a new `_stage()` helper stages `staged.txt` in the main checkout before the before-state is taken, in `test_the_base_tree_is_removed_after` and `test_a_host_run_removes_its_tree_too`. With `GIT_INDEX_FILE` taken out of `_base_tree()`, all 7 cases of those two tests fail.
- KEPT docs, untracked files: the REFERENCE text now uses the reviewer's wording. A runner's diff is `git -C {checkout} diff --name-only {base}` together with `git -C {checkout} ls-files --others --exclude-standard`, because `scope` runs before the change is committed.
- Nit, timeout for every outcome: `CASE_SCOPE_TIMEOUT` is now lowered to 0.5 s only for the `timeout` case.
- Nit, flaky pid file: `test_a_timed_out_scope_takes_its_children_with_it` now uses a 3 s timeout. That is still well under the fake's 30 s sleep and the test's 10 s bound.

To see the tests fail, I backed up `scripts/sdlc.py`, removed the three fixes, and ran them. Nine failed: the interrupt test, the Windows test, all six cases of `test_the_base_tree_is_removed_after` and `test_a_host_run_removes_its_tree_too`. I then restored the file from the backup.

Other runs: the portable tests in `test_windows.py` and `test_host_cases.py` (240 passed), and ruff check and format check on both changed Python files.

`plan.md` now lists the round-1 tests under R8. Nothing was added to `notes.md`. I raised no new decisions this round; the three defaults from round 1 still stand.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_host_cases.py -q -n auto
$ uv run --group dev pytest tests/test_windows.py tests/test_host_cases.py -q -m portable -n auto
$ uv run --group dev ruff check scripts/sdlc.py tests/test_host_cases.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_host_cases.py
