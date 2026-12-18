The cause was git's own background housekeeping, not pytest's shared temp folders, and change 420 had already switched it off. The four failures that prompted this change all ran on code that didn't yet have 420's fix. So the only code change is two new tests: one pins the real cause, and one pins why the suspected cause can't happen. The work is uncommitted, and the gate's result goes in `build/round-1.gate.md`.

**What actually happened.** Before 420, every test commit started a background `git maintenance run --auto --detach`. I traced `test_the_architecture_block_stays_small_however_large_the_repo` on a copy of the code from just before 420. Between changes 4 and 6 of its loop, those background runs started four `git repack -d` processes. `repack -d` deletes loose objects and their folders under `objects/`. If it does that while the test's next `add` or `commit` is writing there, git exits 128 with "unable to create temporary file: No such file or directory". The failures in 403 and 421 broke at exactly that step (change 5). They only show up on a busy machine, where the repack is still running when the next command starts.

**Why "even after 420" doesn't hold.** 403 and 414 were built before 420 landed. 421's failing gate started 35 s after 420 closed, inside the same run. `fresh` (which updates a branch to the base) only runs when a run starts, so that run never picked up 420. No gate record since 420 shows the error.

**420's fix works.** On the current code, that test starts 314 git processes and none of them is gc, maintenance, repack or prune. The same holds across `tests/test_retro.py` and `tests/test_factory_seed.py` together: 471 tests, 32,519 traced git processes. That test also now takes 6 s instead of 43 s.

**Shared temp folders, ruled out.** pytest 9.1 clears old session folders only when a session ends, never when one starts. It skips any folder holding a `.lock` less than three days old, and a running session keeps its lock until it exits.

**Tests added** (no `plan.md`: this is Tier 1 and touches only test files):
- `test_no_commit_in_a_scratch_repo_starts_gc_maintenance_or_repack` in `tests/test_git_harness.py`: makes three commits with git tracing on and checks that no gc, maintenance, repack or prune process starts. It is marked `portable`. Run against the pre-420 code it failed for the expected reason: six `git maintenance run --auto --quiet --detach`. On this code it passes.
- `test_a_finishing_session_never_removes_a_live_sessions_temp_folder` in the new `tests/test_session_temp.py`: runs a real pytest session next to a running session's locked folder and a finished session's unlocked one. The finished one is removed and the running one is kept. With the `.lock` taken out, the same test failed because the running folder was removed.

Named runs: `test_git_harness.py` and `test_session_temp.py`, 6 passed; `test_suite_shape.py`, `test_nothing_local.py` and `test_windows.py`, 291 passed; ruff check and format clean on both files. The pre-420 and no-lock red runs and the traces were in scratch copies I've since deleted, so the Evidence below doesn't cite them. `notes.md` records the cause and its evidence, and has one unticked item: folders left by killed sessions stay for three days, which is harmless.

- DECISION: [default] Don't give each gate its own temp folder, even though the Outcome lists it, since pytest's lock already keeps a running gate's folders safe and the cause was elsewhere. Going ahead without it unless told otherwise.
  - OPTION: no isolation, pin the lock with a test — `check.sh` stays as it is; relies on pytest keeping its lock rule
  - OPTION: add `--basetemp` per gate in `check.sh` — belt and braces; changes the gate command and its cleanup for no failure seen
  - WHY: the intent's Approach says that if the cause is different, fix that cause instead
- FINDING: The register entry's premise "even after 420" doesn't hold. Every recorded failure, 421's included, ran on code without 420's fix, which already removed the cause. A failure with this message after today would be a new fault.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_git_harness.py tests/test_session_temp.py
$ uv run --group dev ruff check tests/test_git_harness.py tests/test_session_temp.py && uv run --group dev ruff format --check tests/test_git_harness.py tests/test_session_temp.py
$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_nothing_local.py tests/test_windows.py
```
