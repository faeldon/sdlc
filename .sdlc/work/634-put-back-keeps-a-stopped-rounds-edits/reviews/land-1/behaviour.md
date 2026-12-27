VERDICT: PASS

## Notes

- **`checks.md`**: it has one check, *A put-back's account names a stopped round's edits*. I expect it to exit 0. I didn't run it. Its three greps, run separately against the README and `tests/test_train.py`, gave counts of 1, 1 and 0. That matches what the check needs: both README phrases are present and the old "never put back" wording is gone.
- **Landing gate**: `build/land-1.gate.md` is PASS (`./check.sh --remote`, exit 0) on build 4b2c60b4. HEAD is that commit. I didn't run the gate or the whole suite.
- **Not run**: the spec's optional scratch-host walk-through.

## Evidence

I read the intent, `checks.md` and the landing gate record. The spec's end-to-end path is `train --eject` and `train --stop` on a change whose round left code edits outside its folder. I ran only the named train tests, with 2 workers:

`pytest tests/test_train.py -k "put_back or left_edits or amend_record_leaves or refused_reset or stopped_round or refusal"`

All 20 passed in 39 seconds. These tests drive eject and stop in scratch repos. They cover the put-back carrying a stopped round's edits, a done round and left edits together, a refusal that names the paths when the edits can't apply, and a refused reset giving the edits back. They also cover `_amend_record`'s `leave` argument.

I used a narrower `-k` filter than the previous round's, so 20 tests ran here against 24 there. Both runs passed.
