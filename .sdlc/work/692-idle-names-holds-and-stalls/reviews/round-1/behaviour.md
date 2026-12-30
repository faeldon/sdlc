VERDICT: PASS

The new idle split behaves as the intent says, on the tests I ran and on the 135-change history run. The spec names no end-to-end command, so I used the closest paths: the new tests and the builder's measurement script over this repo's history.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- `Sdlc-Lead` gains `idle_hold` and `idle_stall`, claimed after every existing cause. Hold comes before stall, and rest stays last. The fields still add up to `idle`.
- When the hold or stall can't be read, `idle_split` leaves that field out instead of writing 0. That matches the Constraints.
- The `idle_split` docstring says an older `Close` commit stays unsplit for these two causes, never 0. I read this from the docstring and the diff, and the test run exercised it.
- FINDING: the builder's reconstruction leaves out dialog waits (`asked`), so some dialog time may be counted as stall in the 5,648-minute figure.
- FINDING: the hold total is 3,209 minutes, not the intent's 4,060. Most holds were released before the change's first run, so that time falls in `queued`, not `idle`. The builder reported this.
- The Outcome target holds: rest falls to 4% of today's, against a target of under a quarter.
- I didn't run the full suite or the gate, as instructed. The gate record is `build/round-1.gate.md`, `Verdict: PASS` (attempt 1, `Scope: round`).

## Evidence
- The gate record shows a PASS, `./check.sh --round --remote`, exit 0.
- I ran `pytest tests/test_metrics.py tests/test_retro.py -k "hold or stall"`. 18 tests passed.
- I ran the builder's `/tmp/692-measure/measure.py` over this repo's history. It printed `changes 135 … old rest 9252 min; new rest 394 min (4% of old); hold 3209 min over 12; stall 5648 min over 33`. This reproduces the builder's report.
- I read the diff of `scripts/metrics.py`. The claim order is decide, asked, pool, memory, then gate and slot, then hold, then stall, then rest, and each late cause is capped at what is left. A stall needs a gap longer than 10 minutes (`> stall_after`) after the other causes and the busy spans are taken out.
- The diff matches the intent's Approach.
