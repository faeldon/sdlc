VERDICT: PASS

I read the diff and the gate record. I ran no test myself. The gate record `build/round-1.gate.md` shows `./check.sh` passing with exit 0. It names no test count, only the tail of the plugin-validation output.

## Notes

- **R1/R2/R7:** `notes.md` holds all three sections (`## Reading profile (before)`, `## Cuts`, `## Reading profile (after)` and `## Test durations`). The before profile has 12 rows, and each cut has a `Rows:` line. The 329 total differs from 310's 352, and `notes.md` says why (385 and 388 landed between). The test durations are 600.18s before and 555.28s after, both summed.
- **R3:** the after count is 242. The 5% margin rounds up to 255, which matches `READING_GIT_BOUND = 255`. The comment gives the new figure. The bound is checked by `test_a_driven_train_reads_git_within_its_bound`, so a later change that gives back what was cut would fail it.
- **R4:** 468 plus 10% rounds up to 515, which matches `TRAIN_GIT_BOUND = 515` (it was 559). `STEP_GIT_BOUND` stays at 156. The steps still measure 142, and the comment says so and points to `notes.md`.
- **R5:** the diff removes no lines from `tests/test_train.py` except the bound constants and their comments. Cut A (`_landing_commit()`), cut B (`_change_checkouts()`) and cut C (`_rebasing()`) each keep their old fallbacks. A tip with no intent returns None, as before. A listed checkout whose folder is gone is skipped, as before. A detached checkout still falls back to `current_branch()`.
- **R6:** the diff adds no top-level assignment and no new state key. Every new read still goes through `_git_call`.
- **R8:** `test_a_carried_fix_already_made_is_done_with` drives a person's train over `_carries()` with `ALREADY_MADE_REPLY`. It asserts the file is gone from the worktree and from the tree of the change's own commit and of the `Close` commit, so it fails if line 2647's removal stops.
- **Checks (`checks.md`):** all five are shaped as acceptance checks, and I did not run them.
  - **Reading profile** and **Cuts named** grep the headings, the 12 table rows and a `Rows:` line. I expect them to pass.
  - **Train tests unchanged** diffs `tests/test_train.py` against the merge base and allows only the bound constants and the comments above them. I expect it to pass.
  - **Nothing kept** greps the factory scripts' diff for an added top-level assignment or a new state key. I expect it to pass, since the added assignments are all indented.
  - **Test durations** greps for the heading and two `s summed` figures. I expect it to pass.
  - None of them touches the tree.
- NIT: tests/test_train.py:5105: the R8 test asserts on the `Close` commit found by `log --first-parent -1 main`. It would read the wrong commit if another change landed after this one in the same train. That can't happen in this one-change fixture. {tests S low}
