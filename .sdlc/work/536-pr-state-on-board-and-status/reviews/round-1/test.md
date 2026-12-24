VERDICT: PASS

## Notes

Every requirement, R1–R22, has a test or a check that would fail without the change.

**Nits**
- NIT: tests/test_pr_reading.py:356: `PR_EVERY == 300` is pinned, but the spec's `PR_TIMEOUT = 10` and newest-100 `PR_LIMIT` are not. Every test that depends on either patches it or passes its own value, so assert both beside `PR_EVERY` {tests S med}
- NIT: scripts/pr_reading.py:141: no test gives a reason longer than `WHY_MAX`, so the cut and its `…` are untested {tests S low}
- NIT: scripts/trackers/github.py:512: no test has `gh` exit 0 and print something that isn't JSON ("printed no JSON") {tests S low}
- NIT: .sdlc/work/536-pr-state-on-board-and-status/checks.md:30: the `approved` and `behind` greps of `docs/CONTRIBUTING.md` match words the file likely already held at HEAD (my count found three lines with one or the other). Grep the new signature, or the backticked `behind` phrase, instead {tests S low}

**Well covered**
- R1 reads both `status` and the card for every row of the table, and also compares the card's column and needs with no reading (R11).
- R2 covers each pair of facts, and R3 covers each case only close knows.
- R4–R6 count the fake's calls across the interval, a new head, each kind of failure and the shared time limit.
- R8 and R9 hold `gh` open while polling and poll concurrently.
- R13 has a row for each way a pull request is left out.
- R16's page count test would pass without the change, since it only guards against counting a teammate's card. The `status` and `/state.json` R16 tests fail without the change.
- The two edited older tests follow the design. In the release test, only the listing call is now allowed.

**`checks.md`, *The docs say GitHub is read*** (not run): I expect it to pass.
- It can fail: the old "never ask GitHub" and "read it alone, never the tracker" text is what its `never` lines reject, and most `says` phrases are new in the diff.
- It joins lines before matching, so a rewrap won't break it.
- It only reads files, so the tree is left unchanged.

**The run**
- The gate (`./check.sh --round`, `Scope: round`) passed on attempt 2. Attempt 1 ended `4 failed, 7952 passed, 108 skipped in 474.74s (0:07:54)`. The record's tail for attempt 2 doesn't show a pytest count.
- I ran `uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_pr_reading.py`: `97 passed in 103.07s (0:01:43)`.
