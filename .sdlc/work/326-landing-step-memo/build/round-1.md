I've built 326 and left it uncommitted for the landing. The full suite hasn't passed in one run on the final code. The first full run had 5389 passed and 2 failed, and I fixed both. A second full run waited about 4 minutes for a gate slot, then was cut off at 11% by the 10-minute limit on background tasks. The script's own gate is the full run of record.

## Slices built
1. **The runner (R1, R2).** `landing._git_run()` is now the only way `landing.py` starts git. Before any command `factory._git_class()` classes as a `write`, it empties an open memo. Through it go:
   - the landing commit
   - both `rebase --onto` calls and both `rebase --continue` calls
   - `reset --keep`
   - `_replay()`'s two binary reads
   - `_relanded_by_person()`'s and `_say_fixed()`'s `commit --amend`. The nit didn't name these two, but R2 requires them.

   `_land_commit()` now checks the exit code instead of catching `CalledProcessError`, and its error words are the same.
2. **Host commands and the slot wait (R4).** `_run_check()` empties the memo before it runs the host's command. `cmd_gate()` empties it once it has its gate slot.
3. **Step memos (R3).** `cmd_land()`, `cmd_land_close()` and `cmd_land_verdicts()` now open `factory.git_memo()` around their old bodies, renamed `_land_step()`, `_land_close_step()` and `_land_verdicts_step()`. `cmd_gate()` opens one only with `land`. The docstrings of `git_memo()`, `_git_forget()` and `_GIT_MEMO`, and of the four steps, now say so.
4. **Output unchanged, and the count (R5, R6).** With the memo off, the steps make 395 git calls in process; with it on, 149. `STEP_GIT_BOUND` is set to 175, and both counts are in its comment and in `notes.md`.

## Tests added (`tests/test_train.py`)
- **R1** `test_the_landings_git_writes_empty_the_memo` (portable): after each of the commit, `reset --keep`, `rebase --onto` and `rebase --continue`, the next read gets git's new value. It failed before `_git_run` existed.
- **R2** `test_landing_starts_git_only_through_its_runner` (portable): it parses `landing.py` and fails on any git call outside `_git_run`. It failed on the old direct calls.
- **R3** `test_each_landing_step_opens_one_memo_for_its_call`: each of the four steps prints its result with a memo open, and no memo is left once it returns. A build round's gate opens none. It failed with every step reporting no memo.
- **R4** `test_a_hosts_check_empties_the_memo`, which failed showing a stale `HEAD`. `test_a_landing_gate_keeps_nothing_across_its_slot_wait` failed with no step memo. With the memo open but the slot's forget taken out for one run, it failed again, listing the answers kept across the wait.
- **R5** `test_the_step_memos_change_no_step`: the same train, run with the memo off and on, prints the same results. **It is a weak check.** It stayed green with `_git_run()`'s forget broken, and with `_sdlc()`'s, because on this train no step reads back an answer it kept before its own write. R1 and R4 are the tests that catch a missing forget. I added a check that it compares at least six steps' results.
- **R6** `test_a_driven_trains_steps_read_git_within_their_bound`.

## Problems the first full run found, now fixed
- **`test_modules.py::test_every_host_command_gets_child_env`:** it recognises a git call only by a list starting `"git"`. `_git_run` now writes the list out in each call.
- **`test_registry.py`:** `cli_gate` must sit right after its handler, so `_gate_step` now comes before `cmd_gate`.

Both tests pass by name now. I edited no existing test.

## plan.md
I replaced the scaffold. After it was first written I added two things the build turned up: the two fixes above, and that R5 stays green with a forget broken.

## notes.md
It records the two counts, and that the two `--amend` calls go through the runner beyond the nit's list. Nothing is left unticked.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_train.py -k "memo or git_writes or only_through_its_runner or hosts_check or slot_wait or read_git or reads_git or asks_git"
$ uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_windows.py
$ uv run --group dev pytest -q tests/test_registry.py tests/test_modules.py::test_every_host_command_gets_child_env
$ uv run --group dev pytest -q tests/test_train.py -k "test_the_landings_git_writes_empty_the_memo or test_landing_starts_git_only_through_its_runner or test_a_hosts_check_empties_the_memo"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
