VERDICT: PASS

I found nothing that needs rework. I read the diff, `spec.md`, `notes.md`, `decisions.md`, `checks.md`'s header and the gate record. I ran no tests myself.

The gate's record, `build/round-1.gate.md`, is green.

**Requirements**
- **R1 and R2:** `notes.md` holds the before and after profiles, one row per reading, and a `## Cuts` section. Each cut names its `Rows:`.
- **R3:** The after count is 242, under the 316 ceiling. `READING_GIT_BOUND` is 255, which is 242 plus 5%, rounded up. The comment gives the figures.
- **R4:** `TRAIN_GIT_BOUND` is 515, which is 468 plus 10%, rounded up, and under 559. The steps' count stayed at 142, so `STEP_GIT_BOUND` stays at 156 with a comment saying so.
- **R5:** The only removed lines in `tests/test_train.py` are the old bound constants and the comment line just above them.
- **R6:**
  - The diff adds no module-level assignment or state key.
  - Every read still goes through `_git` or `_git_call`.
  - Cut A (`_landing_commit`) and cut C (`_rebasing`) each merge two reads into one git process and parse the result as before.
  - Cut B (`_change_checkouts`) takes the branch from the same memoised `worktree list` that `_all_checkouts` already reads. It falls back to `current_branch()` only for a detached checkout, which `worktrees()` leaves out. A checkout whose folder is gone is skipped, as git run in it failed before. This follows what `sdlc.py`'s `_change_trees()` already does.
- **R7:** `notes.md` has `## Test durations` with the before and after totals, 600.18s and 555.28s, and names the machine.
- **R8:** `test_a_carried_fix_already_made_is_done_with` drives the train to `done` and asserts the file is absent from the worktree, the change's own commit and the `Close` commit's tree.

## Notes
- NIT: plugins/factory/scripts/landing.py:3027: The `_landing_commit` docstring should say that a failed combined `show` can mean the commit exists but the intent file is missing, and that this still returns None. A later reader may take the early return for an error path. {docs S low}
- Done well: each cut is chosen from a measured profile row and names its rows. The "Not cut" section says why kinds 1 and 2 saved nothing, as the spec required.
- Done well: `notes.md` gives the 329 baseline against 310's 352 and says why they differ, since 385 and 388 landed in between.
- I ran nothing. The gate's record was my evidence.
