VERDICT: PASS

I found no change to raise. The kept change was a README fix: the text must not say the left-edits eject refusal names a `reset --keep`. The rework made it, and the README now matches `train.py`.

## Notes
- **`checks.md`:** the change has no `checks.md`, so there are no acceptance checks to read.
- **Spec:** the change has no `spec.md`. I used the intent and the code as the reference.
- **Gate:** I read `build/round-2.gate.md` and did not rerun the gate. Its tail shows `Validation passed`.
- **Kept change from round 1:** it is now met.
  - `README.md` lines 360–364 attach the reset by hand and the "names `--eject` again" clause to "where a round's code won't apply". That is the patch-rounds refusal.
  - `_rounds_way_on` does this. It names `reset --keep` for both callers. For eject it adds "then run train --eject NNN again" and the build advice.
  - For the left edits, the README says the refusal names each path to "change or discard before running `--eject` again, or, after `--stop`, to set aside or discard before that same reset by hand."
  - `_left_way_on` does this. Eject gets "discard or change them in <tree>, then run train --eject NNN again", with no reset. Stop gets "set them aside or discard them… then reset --keep".

## Evidence
I read the README passage and compared it with `_left_way_on` and `_rounds_way_on` in `plugins/factory/scripts/train.py`. I ran `uv run --group dev pytest tests/test_train.py -k "way_on or eject or stop or apply or left" -n 2`, which finished with 75 passed. That is the named-test run beside the path; I did not run the whole suite.
