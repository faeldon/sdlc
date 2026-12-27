VERDICT: PASS

The spec names no end-to-end path beyond the put-back itself. The closest one is the change's own tests, and they pass.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- I didn't run `train --eject` or `train --stop` against a live train. The tests call `_clear()` and `_give_back()` directly.
- I didn't verify that the new tests fail against the old code. Reading the old code, they should: `unlink` followed the symlinked parent, and it raised on a directory.

## Evidence
- The gate record `build/round-1.gate.md` shows `GATE: PASS` for both attempts. I didn't run the gate again.
- I ran the put-back tests in `tests/test_train.py` that cover this change, plus the existing ones. That means `-k "put_back or symlinked_parent or turned_directory or gives_the_edits_back"`. The result was 9 passed, 0 failed.
- That selection includes the two new tests and 634's `test_a_refused_reset_gives_the_edits_back`.
- `test_a_put_back_never_removes_through_a_symlinked_parent` checks four things:
  - `_clear()` returns a why naming `a/b` when `a` is a symlink out of the worktree.
  - The outside file survives.
  - Nothing else is removed first, because `0.txt` is still there. `_clear()` checks every path before it removes any.
  - `_give_back()` says it "couldn't give them all back" and names `a/b`. A symlink at the left path itself is removed as a link, and its target survives.
- `test_a_left_path_turned_directory_gives_a_why_not_a_traceback` checks that a directory left path gives a why from `_clear()` and the "couldn't give them all back" message from `_give_back()`, with no exception. The directory's contents stay.
- I read the diff. `_left_refusal()` walks each parent below the worktree root and refuses a symlink or a non-directory. It also refuses a path whose resolved parent is outside `tree` and a real directory. `_remove_left()` catches `OSError`. Both `_clear()` and `_give_back()` call it in place of the old `unlink` loops.
- No git call in the diff names the base branch, and nothing else about the put-back changed.
