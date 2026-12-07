# 296 — Plan

> Tier 1, written because the Approach reaches four test files. No code outside `tests/` changes.

## Files to change

- `tests/test_factory_loop.py`: a new test beside `test_person_steps_read_the_run_s_builder_reports`
  for the upgrade cutoff in `person_steps()`, reusing `_tier1_run()` and `_upgraded()` from
  `factory_helpers.py`.
- `tests/test_train.py`: a unit test of `landing._met_lock()` beside the 268 lock tests, reusing
  `LOCKED`; and a test beside `test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on`
  that ejects the change before its `resolve --continue`, reusing `_conflicting()`, `_begin()`,
  `drive_train()`, `_resolving()` and `_failed()`.
- `tests/test_prompts.py`: a test beside `test_a_version_mismatch_reaches_one_reviewer_as_a_change`
  whose state carries `answered` with reviewers narrower than the state's, reusing `Case`,
  `_review_versions()`'s fixture (`VERSIONED`) and `_state()`.
- `tests/test_board.py`: `test_a_handback_step_fills_the_track` drops its `decision.md`.

## Work order

Each slice is one test, independent of the others:

1. Upgrade cutoff in `person_steps()` (nit 2026-12-04-35).
2. `_met_lock()`: a gate's or accept's failed output is never the lock; the `problem` branch is
   (nit 2026-12-04-58).
3. `answered`'s reviewers pick who is told a version mismatch (nit 2026-12-04-62).
4. Handback track driven by the step record alone (nit 2026-12-04-63).
5. An ejection survives a later `resolve --continue` (nit 2026-12-05-4), as two tests sharing
   `_refused_resolution()`: the person's real `train --eject` (which puts the rebase back, so
   the `--continue` after it refuses and must not record a refusal on the ejected change), and a
   change marked ejected in the train's state by hand while its rebase is still under way, the
   refusal kept, so a `--continue` that finishes reaches `_train_cleared()`'s guard. The real
   commands can't reach that second path: `train --eject` clears `failed` and aborts the rebase.

## Tests

Each test proves its nit's rule; each is checked to fail with the guarded code reverted by hand
(the revert then undone), as the report says.

## Rollback

Nothing outside the repo: `git revert` undoes it all.
