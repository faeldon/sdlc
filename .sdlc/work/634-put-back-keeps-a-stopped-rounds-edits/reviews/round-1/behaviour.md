VERDICT: PASS

## Notes

- `checks.md` has one check, *A put-back's account names a stopped round's edits*. I expect it to exit 0. The README sentence ("A running or stopped round's edits, … come back uncommitted on that commit, never committed") is present. So is "the refusal names each path for you to keep or discard". The old phrase "a change whose round left edits is never put back" is gone from `tests/test_train.py`. I did not run the check. I read it and ran its three greps separately, with counts 1, 1 and 0.
- Tests exist for R1 to R9: `test_a_put_back_reads_the_record_s_refusal`, `test_an_eject_carries_a_stopped_round_s_edits`, `test_a_put_back_carries_done_and_left_rounds_together`, `test_left_edits_that_cannot_apply_refuse_naming_them`, `test_a_refused_reset_gives_the_edits_back` and `test_amend_record_leaves_what_it_is_told_to`. R2's extended 581 running-round case sits in `test_a_put_back_keeps_the_train_s_patches`.
- I did not run the whole suite or `check.sh`. The round's gate record, `build/round-1.gate.md`, is PASS (exit 0).
- I did not run the spec's optional scratch-host walk-through. It is marked optional and is not a requirement's check.

## Evidence

I read the intent, spec, `checks.md` and the gate record. The gate record shows a PASS for `./check.sh --round --remote` at scope round.

I ran the spec's selected tests with 2 workers:

`pytest tests/test_train.py -k "put_back or left_edits or amend_record_leaves or refused_reset or pair_ends_on_every_way_out or stopped_round or refusal"`

All 24 passed in 87 seconds. They cover the eject and stop put-back paths, a done round combined with left edits, the clash refusal that names the paths, the refused reset giving the edits back, and `_amend_record`'s `leave` argument. The spec's end-to-end path is `train --eject` and `train --stop` on a change whose round left edits. These tests drive that path in scratch repos.
