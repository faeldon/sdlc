VERDICT: PASS

The kept change from round 1 was made, and the builder's nit about defaults was too. Both are checked below.

- **README (kept change):** The text now puts the `reset --keep` by hand with the patch-rounds refusal and with `--stop`. `--eject`'s patch-rounds refusal also names `--eject` again. The left-edits refusal says only to change or discard the edits and run `--eject` again. After `--stop`, it says to set them aside or discard them and then run the reset by hand. This matches `_left_way_on` and `_rounds_way_on` in `train.py`.
- **Defaults nit:** `caller` and `head` are now required. In `_round_diffs` they are keyword-only, and in `_put_back` `caller` is a required positional. Both real callers, `_train_eject` and `_train_stop`, pass `caller`. `_put_back` passes both on to `_round_diffs`.

## Notes
- NIT: plugins/factory/skills/land/resume.md:79: the added sentence runs past the file's wrapped width, which leaves one very long line {style S low}
- Well done: the way on is built by two small helpers, so the eject and stop wording each sit in one place. The new tests call `_round_diffs` directly with `caller="stop"`.
- Ran: `pytest tests/test_train.py -k "way_on or eject or stop"` with 2 workers. 70 passed. I did not run the gate.
