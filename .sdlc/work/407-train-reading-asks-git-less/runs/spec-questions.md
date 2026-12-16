
Open questions resolved from the code:
- Which questions does a reading ask about every change when only the next step's change needs them? Candidates from the code, listed in Design under *Where a reading's git calls come from*: `_landing_commit()` and `_rebasing()` for every live change, `build_due()` for every live change in `_train_build()`, `land_verdict()` and `checks_clearance()` in step 4, `_train_waits()`'s `_rebasing()` and `_record_land()` for every later change, and `_change_checkouts()`'s `branch --show-current` for every checkout in the repo. R1's profile decides which of them are cut.
- Which answers can't change between two readings with no step between them? Anything keyed by a commit id (`log -1 <sha>`, `show <sha>:<path>`, `diff <sha> <sha>`, `merge-base <sha> <sha>`). Refs, the index, worktrees and `--git-path` state can change. Reusing an answer across readings would need disk, which is ruled out. Within one reading the memo already reuses answers until a boundary, and cut kind 2 moves only commit-keyed reads ahead of a boundary, leaving the memo's rule alone.
- The current margins, read from the comments in `tests/test_train.py`: `READING_GIT_BOUND` is 370 over 352 measured (about 5%), and `STEP_GIT_BOUND` (156 over 142) and `TRAIN_GIT_BOUND` (559 over 508) are 10%. R3 and R4 keep those margins.
- How the review tells the cuts apart: by their `## Cuts` entries in `notes.md` (R2), since the factory lands one commit.

Open questions left for you:
- How much the readings must fall. R3 sets at least 10% (352 → 316 or fewer) as "measurably fewer". If you raise it (say 25%), the change may have to stop and come back after the profile. If you lower it, a small cut would land as this change.
- Whether `STEP_GIT_BOUND` must fall. The intent asks for all three bounds to be lowered, but cutting the readings needn't change the steps' own calls. R4 keeps it at 156, with the figure in `notes.md`, when its count doesn't fall. Requiring it to fall would bring the steps' code into scope.
- Whether the train's state may stand in for git's answer. For example, skipping `_landing_commit()`'s `log` and `show` when the branch tip equals a commit the state already records as `pre` or `stacked`. It would likely save the most, but it means reading something kept on disk between processes as git's answer, which the intent rules out. The spec rejects it. Allowing it would be a decision about the memo's contract.

Nits:
- Taken: 2026-12-16-15 (S, tests, on `tests/test_train.py`, which this change edits for the bounds), as R8.
- Left: none.
