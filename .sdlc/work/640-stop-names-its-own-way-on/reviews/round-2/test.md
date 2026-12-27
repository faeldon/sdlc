VERDICT: PASS

The `tests/test_train.py` rework is sound. The README sentence kept from round 1 is now fixed.

- **Kept README change (made):** `plugins/factory/README.md:360-364` now ties the `git -C <worktree> reset --keep <sha>` to the case where a round's code won't apply. That matches `_rounds_way_on`. The left-edits refusal is now described as "change or discard before running `--eject` again, or, after `--stop`, to set aside or discard before that same reset by hand." That matches `_left_way_on`.
- **Round-1 nit (made):** `_round_diffs` now takes `caller` and `head` as required keyword-only arguments, so the eject-wording default is gone.

## Notes
- The gate's record for this round, `build/round-2.gate.md`, reads `GATE: PASS` (Attempt 1, `Scope: round`, `Exit: 0`).
- I ran `uv run --group dev pytest tests/test_train.py -q -n 2 -k "way_on or eject or stop or put_back"`: 77 passed.
- This change has no `checks.md` to review.
