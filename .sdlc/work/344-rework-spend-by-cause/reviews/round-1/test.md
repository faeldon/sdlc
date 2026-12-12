VERDICT: CHANGES

- CHANGE: tests/test_retro.py: R3 has no test with a sender outside the `rework` part, such as a first-round `decided` or `direct` run, which `ROUND_PURPOSE` records as `build`; limiting `senders` in `rework_causes()` to `rework`-part rows would still pass every test, so add rows `build` round 1, `decided` round 1 with purpose `build`, `review` round 2 with purpose `rework`, assert the review is wholly `answer` with `sent` 1, and add a later-round `build` follower, which R3 names and no test covers
- CHANGE: tests/test_retro.py: R7's `rounds` and `changes` are 1 for every cause in `_rework_window`, so `rounds = changes`, or either fixed at 1, passes; add a case where one cause has two rounds sent back in one change and also appears in a second change, and assert `rounds` 3 and `changes` 2
- CHANGE: tests/test_retro.py: R9's "`other` and `unattributed` last" cannot fail, because `unattributed` ($0.5) already sorts last by dollars (tied with `test`, after it in insertion order) and `other` is absent; deleting `rank` in `_rework_text()` still passes, so render a block where `other` and `unattributed` have the most dollars and assert they print last
- CHANGE: tests/test_retro.py: R5's "leftover units go to the largest remainders" has no test that would fail without it, because every leftover in the tests also goes to the cause first in `REWORK_CAUSES`; add KEPT one `code` and two `test` on a $0.10 run and assert `code` 0.033333, `test` 0.066667
- CHANGE: tests/test_retro.py: R7's "the block covers the same changes as `waste`" is untested, because no fixture has a change left out of `waste` that has a `rework`-part row; passing `read` instead of the weighed changes to `_rework_causes()` still passes, so add to the window a change with one row with no purpose and one `rework` run, and assert `causes`, `n` and the sums against `parts.rework` don't move

## Notes

- NIT: tests/test_retro.py:4576: no change has two different `unattributed` reasons, so the `REWORK_MISSING` priority order the design states is untested {tests S low}

**Well covered:**
- R1: counting KEPT lines and ignoring DROPPED ones.
- R2: `answer` and `direction`.
- R4: all four unattributed cases and `other`. The `why` assertions catch an unknown task being treated as a follower.
- R6: the dropped, rerun, gate-fix and mend parts.
- R8: `cost` compared with and without `verified.md`. The one edit to an existing test only adds the new coverage line's name.
- R10, R11 and R12.

**checks.md:** the change has none.

**Gate record** (`build/round-1.gate.md`, `GATE: PASS`, `Scope: round`):
- Attempt 1 failed with `FAILED tests/test_retro.py::test_the_report_greys_a_thin_headline` and `1 failed, 5275 passed, 61 skipped in 1340.95s (0:22:20)`.
- Attempt 2 passed with `Exit: 0`. Its last 80 lines show only plugin validation, so the record gives no test count for the passing run.

**Tests I ran:** `uv run --group dev pytest -q` with the ten new tests in `tests/test_retro.py`, each named: `10 passed in 15.78s`.

The wrong implementations described above come from reading the code and fixtures. I didn't run them as mutations, since this review edits no files.
