VERDICT: PASS

The tests cover all three outcomes and each can fail. I read the diff, the plan, the builder's report and the gate record. I ran no tests myself, and I read no checks because there is no `checks.md`.

The gate's record is `build/round-1.gate.md`. It shows `GATE: PASS` from `./check.sh --round --remote`, with exit 0, scope `round`, in 433.9s. It carries no test count.

- **Digest (Approach 1):** `test_a_remote_round_gate_taken_before_the_report_runs_land_rest` builds the round with no report, runs `round_remote` through `cmd_check`, then writes the report and reviews, and lands on a host that sets `land_rest`.
  - It asserts that the train's `gate` step names `rest`, that the landing gate's record says `Scope: land_rest`, and that `land_rest` was told exactly the paths the round check was told.
  - It asserts that those paths hold no `.sdlc/work/` entry and that their digest equals the round's `Changed:`.
  - The builder broke each side in turn. Taking the change folder into either list turns the test red.
- **Lagging listing (Approach 2):** `test_a_lagging_listing_reruns_no_landed_write[filing|retirement]` runs on a fake `gh` that has a `FAKE_GH_LAG` setting.
  - It stops the run after each write in turn and reruns it under the lag. It asserts that no write which landed before the stop is sent again.
  - The builder turned off the `done` skip and both cases went red, while the two existing `reruns_once` tests stayed green. So the new test covers something they don't.
- **The `sending` skip:** removing it fits the intent's "or" clause. The builder could not make the branch matter, even when it made the branch raise, and the register file stays green.
  - Decision D1 and finding D2 are recorded, and D2 is noted in the report.
- **Star run (Approach 3):** the case `"Fix:\n" + "* " * 40 + "x"` runs in a child Python killed after 30s, so a regression fails the test instead of hanging the gate. The builder put `*` back into `[-+]` and the case failed with "took over 30s". The other 23 cases passed.

## Notes
- NIT: scripts/register_github.py: `_post_once()` has its own `sending` skip that the builder didn't examine (it is in `notes.md`). Check whether it is also unreachable. {robustness S low}
- NIT: tests/test_pull_request.py: the 30s limit costs 30s of gate time if the regression comes back. A shorter bound, such as 10s, would still fail the broken pattern clearly. {tests S low}
- The tests I'd run, if a claim needed one, are `tests/test_register_github.py -k lagging_listing`, `tests/test_pull_request.py -k test_prose_with_no_pair`, and `tests/test_train.py -k remote_round_gate_taken_before`.
