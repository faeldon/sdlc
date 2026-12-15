## Report — round 2 (rework)

All three kept changes and both nits are done, all in tests; the factory scripts are as round 1 left them. Each new check fails when the line it guards is removed: I took each line out, saw its test go red, put it back, and the stats of `git diff --stat` match round 1's exactly.

- **C1 (code, missing check):** `test_every_child_process_empties_the_memo` now has two more rules:
  - Every function that calls `subprocess.Popen` must call `_git_forget()` after it, by line.
  - Every `_stop(...)` must be followed by a `_git_forget()` statement in the same block.

  With the end-of-run forgets taken out of `_run_group`, `run_probe` and `_serve`, the test named all three. With only the forget after `shots`' `_stop` taken out, it named that line (`factory.py:11729`).
- **C2 (test, behaviour):** new `test_a_read_after_a_popen_child_ends_is_gits`. It replaces `subprocess.Popen` with a fake child; git calls still run for real. While the child "runs", the parent reads `HEAD` under an open memo, then the child commits. After `_run_group()` and after `run_probe()`, the next read must be git's new tip. It failed with each of those two end-of-run forgets removed. `_serve` and `shots` are covered by C1's rules, as the reviewer allowed.
- **C3 (test, exception path):** new `test_an_in_process_step_that_raises_still_empties_the_parents_memo`. The fake step moves `HEAD` and then raises. The test asserts `factory._GIT_MEMO is parent and parent == {}`, and that the next read gets the new tip. It failed with the restore moved out of `_as_a_child()`'s `finally`.
- **Nits, sleep check (code and test):** the sleep check now requires a `_git_forget()` as the statement right after each `time.sleep`, in the same block. It used to be satisfied by one forget anywhere in the function. With one of `machine_slots()`' four forgets removed, it named `factory.py:5885`.

**Tests run:** `tests/test_git_reads.py`, `test_land.py::test_every_module_cache_is_reset_or_named` and `test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded`: 11 passed. Ruff is clean on both edited test files.

I didn't run the full suite this round, since only tests changed; the gate runs on the rework.

**`plan.md`:** its Tests section now lists the new rules for R2 and R3, the new R2 test, and the R6 test for a step that raises. **`notes.md`:** no change.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_git_reads.py tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
$ uv run --group dev ruff check tests/test_git_reads.py tests/in_process.py && uv run --group dev ruff format --check tests/test_git_reads.py tests/in_process.py
