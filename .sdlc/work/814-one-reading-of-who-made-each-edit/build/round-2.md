# Round 2: the one kept change is fixed

When a patch round's tree won't read, a change's first landing commit now refuses with the unread words. It no longer calls the round's own file a stray to remove. The full gate passed through `factory.py check 814` (remote run 53097682239), and no code has changed since. Nothing is committed or staged.

## What I did about the kept change

- KEPT code C2 (landing.py:3548):
  - **The fix.** In `_land_step()`, the landing reads `round_owners()` and refuses while it is `None`, before `_ship_args()` runs. It uses the unread words with no plain line, so the board isn't told "remove each". The rerun after a failed commit does the same. `round_owners()` is `None` only when there are rounds to read, so no separate `patch_unamended()` check is needed.
  - **One wording.** The words are now a constant, `ROUNDS_UNREAD`, which `_amend_patch()` and `unmade_refusal()` also use, so all three refuse the same way.
  - **`test_a_round_tree_git_cant_read_is_never_clean`** now runs at both landings. At `stage: test` it asserts three things: the refusal is exactly the unread words, no record in the folder holds the "remove each" line (`UNSNAPPED`), and the round's `kept.txt` is still there.
  - **The rerun path** had no test, so I added `test_a_rerun_after_a_failed_commit_refuses_rounds_it_cant_read`. A hook refuses the first commit. With the reading unread, the rerun refuses with the unread words and commits nothing. With the reading back, it commits.

`land-check` doesn't name an unreadable round at `stage: test`. It didn't before this change either, so its assertions in that test stay on the put-back only. Nothing lands unnamed, because the landing refuses. The line is in `notes.md`.

- FINDING: At `stage: test`, `land-check` gives no signal when a patch round's tree won't read, so the batch can read clear. The landing then refuses with the unread words, and the train ejects the change after it has begun. This predates 814. An `unread` signal at `stage: test` in `land_signals()` would say so before the yes.

## Proof the tests can fail

- **The first landing's refusal.** Before the fix, `[done-test]` and `[stop-test]` failed on their assertion, refused with "untracked outside the change's folder, not in the build's snapshot: kept.txt". I then removed the refusal at the first landing and `[done-test]` failed the same way. I put it back.
- **The rerun's refusal.** I removed it and `test_a_rerun_after_a_failed_commit_refuses_rounds_it_cant_read` failed: the rerun committed (`0` instead of `1`). I put it back.

- BUILT: D3: rounds that ended unfinished follow R6's "there before it opened" rule too, as D2 reads it. This was already built in round 1: `_rounds_made()` takes a stopped or set-aside round's edits out of what it hands on when its ask listed them as untracked.

## Evidence

- `test_a_round_tree_git_cant_read_is_never_clean`: 2 failed (both `test` cases, stray refusal) before the fix, then 4 passed.
- `test_a_rerun_after_a_failed_commit_refuses_rounds_it_cant_read`: 1 passed.
- Each broken run above went red on its assertion, and both tests passed again after I put the code back.
- The landing tests around the fix in `tests/test_land_base.py` and `tests/test_land.py`: 98 passed.
- `ruff check .`: all checks passed.
- `factory.py check 814`: remote gate passed (run 53097682239), and plugin validation passed. A second run said this code already passed (2027-01-01T06:08:31Z) and ran nothing.
- `git log -1` is still `29c46cf3`, and `git diff --cached` is empty.
