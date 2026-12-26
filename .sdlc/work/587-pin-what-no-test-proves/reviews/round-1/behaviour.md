VERDICT: PASS

- FINDING: D2 in `decisions.md` is a real behaviour gap, though it was there before this change. While GitHub's listing lags, a rerun resends the write that was stopped (an issue opened or a comment posted whose answer was lost). Writes before the stop are not resent.

## Notes
- `checks.md` doesn't exist for this change, so there is no check to read.
- The spec names no end-to-end command, so I ran the three new tests, which are the path the intent describes. All pass.
- The gate's record is `build/round-1.gate.md`: attempt 1 passed, and so did attempt 2, which ran `./check.sh --round --remote` through `round_remote`. I did not run the gate or the whole suite.
- D1 is a `[default: spec]` decision in `decisions.md`. Its default is to remove `_Run.once()`'s `sending` skip and keep `done`. I take it as sound: the intent says a skip that can't be made to fail goes.
- `notes.md` says `_post_once()` has its own `sending` skip that the builder didn't examine. That is out of scope here.

## Evidence
I ran three named tests from the worktree:
- `tests/test_pull_request.py -k test_prose_with_no_pair_is_sent_as_it_is`: 24 passed, in 0.62s. The long star-run case is among them and finishes fast.
- `tests/test_register_github.py -k "lagging_listing or reruns_once"`: 4 passed. That covers the two new lagging-listing cases and the two existing `reruns_once` tests.
- `tests/test_train.py -k test_a_remote_round_gate_taken_before_the_report_runs_land_rest`: 1 passed.

I did not repeat the builder's break-it proofs. I read the builder's report, which says each of those tests goes red when its guarded code is broken. The report says the `done` skip, the digest on both sides, and `*` back in `[-+]` each make a test fail.
