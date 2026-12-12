# 350 — Plan

> How the Approach is built: the files, the order, the tests.

## Files to change

- `plugins/factory/scripts/landing.py`
  - `cmd_land_fix()`'s `--commit`: `fixed` also takes the change's own documents changed under its
    folder, tracked or new: `checks.md`, `spec.md`, `plan.md`, `intent.md` directly in the folder
    (a new constant, `FIX_DOCS`). Run records (`runs/`, `build/`, `reviews/`, `decisions.md`,
    anything else) never count. Reuses `_status_entries()`, and `_amend_record()`, which already
    stages the whole folder, so the documents need not be in its `also`; `_say_fixed()` then says
    the fix as for any other.
  - `_not_already_made()`'s wording: "changed nothing outside the change's folder" becomes "the
    builder changed nothing but the change's run records", kept under the 160-char line bound
    the tests pin.
  - The docstring of `cmd_land_fix()` says the documents count.
- No change to `checks_clearance()`: a fix that edits `checks.md` amends it into the commit, so its
  hash differs from the `checks_sha` the yes covered, and the train's existing `checks` step (the
  read-only list, the approver's `CHECKS: HARMLESS`) gates it before any `accept`.
- `plugins/factory/README.md` and `plugins/factory/skills/land/SKILL.md`: one sentence each on
  what counts as a fix. `spec.md` stays in `FIX_DOCS`, but a builder's edit to it is still the
  `runs/edited.md` stop (`WATCHED`), so the docs name only the other three.

## Work order

1. **The documents count, the records don't** (unit, `tests/test_land.py`): red with a fix that
   edits only `intent.md` (tracked) or adds `plan.md` (new), refused today; green with
   `FIX_DOCS`. Same test: only `runs/`, `build/` and `decisions.md` changed still refuses, with
   the new wording.
2. **A train whose fix removes a `checks.md` section lands** (`tests/test_train.py`, `train
   --run`): the fake builder rewrites `checks.md` with one section gone; the loop goes `fix`,
   then the gate, the approver's `checks`, the review, and lands; the change's own commit holds
   the shorter `checks.md` and `Fixed while landing`.

## Tests

- `test_a_fix_to_the_changes_own_documents_is_a_fix` (test_land.py): Outcome 1 (amended, `Fixed
  while landing`), Outcome 2 (run records alone still stop).
- `test_a_train_fix_that_removes_a_check_reaches_the_gate` (test_train.py): Outcome 3 (the
  approver's `checks` step before `accept`), Outcome 4 (reaches the gate, lands).

## Rollback

`git revert` undoes it all: nothing is written outside the code and tests.
