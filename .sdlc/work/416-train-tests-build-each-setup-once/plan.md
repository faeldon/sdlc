# Plan

> Tier 1, written because the Approach touches many tests in one file: what changes, in what
> order, and how each step is proved.

## Files to change

- `tests/test_train.py` alone. No other file names a test merged or removed here (`git grep`:
  `tests/in_process.py`'s `REAL_PROCESS_TESTS` and `tests/test_records_ledger.py` name none of
  them, and no doc does); the register's seed text names them, and is history.
- Reuse the file's own helpers: `_three(..., n=)`, `_conflicting()`, `_moving()`, `drive_train()`,
  `git_calls()`, `_counted_readings()`, `_loop()`, `_closes()`, `_gate_attempts()`.

## Work order

Each slice is one group from the intent, and leaves the file green on its own.

1. **Green train of three, driven once**: `test_a_green_train_of_three_gates_once` takes
   `test_each_landed_change_records_its_place_in_the_train` (R17) and both git bounds (310 R2's
   reading spans, 326 R6's step counts), on one `git_calls()` list, driven `strict=True`.
2. **Three changes to the first close**: `test_a_train_stacks_each_change_on_the_one_before`
   takes 310 R1's one more reading, then `--stop` and the assertions of R11 and 180 R4/174 R4.
3. **Red tip of three**: `test_a_red_tip_ejects_the_change_at_fault` takes 174 R4's
   `costs.jsonl` and `ejections.jsonl` row; `test_an_ejection_that_cant_be_recorded_still_ejects`
   builds two changes.
4. **`resolve --continue` refusals in sequence**: the four staged-path cases in one repo, each
   undone and the status checked equal to what it was before the case, then one finish; the two
   sed suffixes the same way.
5. **Shrinks**: the two land-it-again tests and the unreadable-reply test on two changes;
   `test_no_build_runs_unless_a_change_calls_for_it` on one change a case.
6. **Folds**: R9 into the rerun test (the no-check train of three that lands to done); the
   gate-needs fix into the stored-fix test (its check red until the fix); the gate half of the
   resolution test into the replay test, the rest renamed
   `test_a_review_ejection_drops_its_resolution`; 385 R11's count onto the step-memo test's
   memo-on run; the staged modify/delete cases asserting a clean status, one driven to done.

## Tests

No requirement changes: every assertion moves into the test that now holds it, and every
requirement id the old docstrings cited is named in the new one. Each merged test is run by name
after its slice; the whole file at the end, `-n 0 --durations`, for `notes.md`.

## Rollback

Tests only: `git revert` undoes it all.
