---
id: 385
slug: git-reads-memo
kind: plan
created: 2026-12-15
updated: 2026-12-15
---

# 385 — Cache repeated git reads per command · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `main()` opens `git_memo()` (looked up as the module
  global) from `repo_root()` on (R1); new `git_memo_off()` beside `git_memo()` (R4); `_slot_dir()`
  caches in `_COMMON_DIRS`, `main_checkout()` in `_MAIN_CHECKOUTS`, failures never cached (R7);
  `_try_lock()` calls `_git_forget()` on its shared success path (R3); `_git_forget()` before
  (and, for `Popen`, after) each child in `_claude()`, `_run_unheld()`, `cmd_command_run()`,
  `_run_setup()`, `_serve()`/`shots()` (R2); `_git_forget()` after the sleep in
  `_append_ledger()`, `machine_slots()` and `_up()` (R3). Docstrings of `git_memo()` and
  `_git_forget()` say the new openings and callers. Reuses `_git_forget()`, `_git_class()`,
  `_git_call()` unchanged.
- `plugins/factory/scripts/landing.py`: `_run_one()`, `_run_group()` (before each start, after
  the waits), `run_probe()` (before the `Popen`, after it ends) empty the memo (R2);
  `_run_retried()` empties after its sleep (R3); `_run_loop()` runs its body, now
  `_run_steps()`, under `factory.git_memo_off()` (R4). `run_lock(probe=True)`, used by
  `train_running()` alone, takes the lock through `_try_lock(fd, forget=False)`: a probe that
  lets the lock go at once spans no wait, and emptying there made a train reading ask `worktree
  list` twice, failing 310's `test_a_reading_asks_git_each_question_once` (a default in the
  report).
- `plugins/factory/scripts/autopilot.py`: `run_step()` empties before its child (R2); `pushed()`
  reads `merge-base --is-ancestor` through `factory._git_call()` instead of its own
  `subprocess.run` (a read, kept like any other, and no new exemption); `_pause()` empties after
  its sleep (R3); `run_loop()` runs its body, now `_run_loop()`, under `factory.git_memo_off()`
  (R4).
- `plugins/factory/scripts/holding.py`, `parking.py`: each `_pause()` empties after its sleep
  (R3).
- `scripts/sdlc.py`: new `git_common_dir(root)` caching in `_COMMON_DIRS` (failure never cached);
  `main_root()` = `git_common_dir(root).parent` (keeping `_MAIN_ROOTS` out: one cache, the common
  dir's), and `gate_queue()`, `machine_use()`, `_hand_slot()`, `_ledger_dir()` read through it
  (R9); `_change_trees()` reads the porcelain once through a private helper `_checkouts()` that
  yields each entry's path and branch (None without a `branch` line), probing `_rebase_branch()`
  only where the branch is None (R8). `worktrees()` keeps its signature and its pinned copy.
- `tests/in_process.py`: `_as_a_child(step=True)` saves the parent's memo, runs the step with
  `_GIT_MEMO = None`, restores the parent's emptied in its `finally` (R6); `RESET` gains
  `("factory", "_COMMON_DIRS")`, `("factory", "_MAIN_CHECKOUTS")`, `("sdlc", "_COMMON_DIRS")`;
  `_MAIN_ROOTS` leaves it (the name is gone); `_bound()` resolves `factory` (R7); `EXEMPT`'s
  `_GIT_MEMO` reason reworded.
- `tests/factory_helpers.py`: `git_calls(monkeypatch, children=True)` also counts calls inside an
  in-process call (R11).
- `tests/test_git_reads.py` (new, `factory` and `sdlc` loaded by path, in-process mode on): the
  tests of R1–R9 but R5's.
- `tests/test_train.py`: R5's real-process test; R10's reshaped
  `test_each_landing_step_opens_one_memo_for_its_call`; R11's `TRAIN_GIT_BOUND` test.
- `tests/test_land.py`: `test_an_in_process_call_refuses_under_a_held_lock` loses its memo half
  (R6's test replaces it); `test_every_module_cache_is_reset_or_named` seeds the new caches.
- `tests/in_process.py`'s `REAL_PROCESS_TESTS`: R5's test.
- `.sdlc/work/385-git-reads-memo/notes.md` (`## Measurements`, R12) and `checks.md` (R12's
  check).

## Work order

1. **Per-process constants (R7, R9).** Tests first: `test_the_factory_keeps_a_checkouts_constants`,
   `test_the_common_dir_is_read_in_one_place`; then `_COMMON_DIRS`/`_MAIN_CHECKOUTS` in
   `factory.py`, `git_common_dir()` in `sdlc.py`, and `in_process.RESET`/`_bound()`, with
   `test_every_module_cache_is_reset_or_named` seeding the new caches. Stands alone: no memo
   change.
2. **`_change_trees()` (R8).** `test_change_dirs_lists_worktrees_once` red, then the one-pass
   helper.
3. **Boundaries (R2, R3).** The AST test (`test_every_child_process_empties_the_memo`, with
   `NO_REF_MOVES`) and `test_a_lock_or_a_wait_empties_the_memo` red; then each call site. Still
   no command-long memo, so behaviour is unchanged but for a few no-op clears.
4. **The loops (R4).** `test_the_loops_run_with_no_memo` red; `git_memo_off()`, then each loop's
   body under it.
5. **The harness (R6).** `test_an_in_process_step_gets_a_fresh_memo_and_empties_the_parents` red
   (today it raises `InProcessRefused`); then `_as_a_child`.
6. **`main()`'s memo (R1, R10).** `test_a_factory_command_asks_each_read_once` red; then
   `main()`; then `test_each_landing_step_opens_one_memo_for_its_call`'s return check moves to
   `main()`, and `test_the_memo_changes_no_reading` / `test_the_step_memos_change_no_step` rerun.
7. **A child's write is seen (R5).** `test_a_read_after_a_child_is_gits`, real processes. Passes
   from step 3 on; to see it fail, run it once with `_run_one()`'s forget taken out.
8. **Figures (R11, R12).** `TRAIN_GIT_BOUND` from the measured count; `notes.md`'s
   `## Measurements`; `checks.md`.

## Tests

- R1: `test_a_factory_command_asks_each_read_once` (`test_git_reads.py`): `factory.main()` in
  process, `sys.argv` a read-only command from a change's worktree; no `keep`-class argv twice
  for one root.
- R2: `test_every_child_process_empties_the_memo` (AST over `plugins/factory/scripts/*.py`,
  `NO_REF_MOVES` with reasons; and, round 1's review, a forget after each `Popen` in its function
  and as the statement right after each `_stop()`); `test_a_read_after_a_popen_child_ends_is_gits`
  (a stood-in `Popen` child that moves `HEAD` while it runs, through `_run_group()` and
  `run_probe()`).
- R3: `test_a_lock_or_a_wait_empties_the_memo` (behaviour through `_try_lock()`, and the AST check
  that a forget is the statement right after each `time.sleep`).
- R4: two tests, each loop entered under an open memo as `main()` enters it:
  `test_the_loops_run_with_no_memo` (`test_train.py`): the train's loop writes no train itself
  (every `write_train` is a step's, inside its own `main()`), so it wraps the loop's own calls,
  `_run_one()`, `_run_retried()` and `_run_end()`; and `test_the_autopilot_loop_runs_with_no_memo`
  (`test_autopilot.py`, whose `Steps` harness it needs), wrapping `write_state`. Each also checks
  the outer memo comes back emptied.
- R5: `test_a_read_after_a_child_is_gits` (`test_train.py`, `real_processes`): the child is
  `fresh 001` on a change two commits behind `main`, which fast-forwards the branch.
- R6: `test_an_in_process_step_gets_a_fresh_memo_and_empties_the_parents` and, for a step that
  raises, `test_an_in_process_step_that_raises_still_empties_the_parents_memo`
  (`test_git_reads.py`).
- R7: `test_the_factory_keeps_a_checkouts_constants`; `test_every_module_cache_is_reset_or_named`.
- R8: `test_change_dirs_lists_worktrees_once`.
- R9: `test_the_common_dir_is_read_in_one_place`.
- R10: `test_the_memo_changes_no_reading`, `test_the_step_memos_change_no_step` (`git_memo`
  stood out reaches `main()` too, as it's looked up as a global),
  `test_each_landing_step_opens_one_memo_for_its_call` (reshaped: the driver never calls
  `main()`, so the train of one is driven to its close, `land-verdicts` runs through
  `factory.main()`, and `train --run` takes the rest, each step through `main()`; `main()` is
  wrapped to fail if a memo outlives it), and `./check.sh` through the factory's `check`.
- R11: `test_a_driven_train_of_two_starts_few_git_processes`, `train --begin` counted with the
  drive. Its bound is the measured count plus 10%, which is not half the base's (a blocking
  decision in the round's report).
- R12: `checks.md`'s `## The measurements are recorded`.

## Rollback

`git revert` undoes all of it: the memo and caches live in a process's memory only, and nothing
is written outside the repo. The measurements in `notes.md` go with the revert.
