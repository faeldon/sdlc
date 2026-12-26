I merged both files, kept what each change built, and the begin-related tests pass (8 passed). I didn't run the full suite.

**`plugins/factory/scripts/train.py`**: both sides added lines in `train_begin`'s output block, so I kept both.
- From 580: `out["to_resolve"]`. A far-behind change whose conflict git can't settle stays in the train, and its first stack meets the conflict.
- From 583: `out["problems"] = _record_left_out(state, left)`. It records a change left out at begin as an ejection, so it shows under Needs you.
- The two fit together because `_record_left_out` only reads `left`, which is the refusals other than conflicts. The changes 580 keeps in the train (`kept`) aren't recorded as stops.

**`plugins/factory/README.md`**: the sentence about a far-behind change at `train --begin` now keeps 580's text and adds 583's.
- 580's text stays: a change whose conflict git can't settle stays in the train, and the landing agent resolves it at its first stack.
- 583's part now applies only to changes `fresh` refuses for another reason. Those are left out and shown under Needs you as `landing stopped at begin: …`.

I left 583's original wording ("a conflict git can't settle is left out") out, because 580 supersedes it.

Nothing is left unkept from either spec, and I noticed nothing else to report.

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py -k "begin or kept_to_resolve or left_out or far_behind" -p no:cacheprovider -n 0
$ ! grep -n '^<<<<<<<\|^>>>>>>>' plugins/factory/README.md plugins/factory/scripts/train.py
```
