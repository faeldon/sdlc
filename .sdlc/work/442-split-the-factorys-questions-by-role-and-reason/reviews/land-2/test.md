VERDICT: PASS

The landing fix is what the person asked for. `test_a_reason_changes_no_stop_hold_or_signal` now drops `head` from each `_verdicts()` reading before the comparison, with a comment saying why. The test still compares the `decisions` output keys, every other `verdicts` field and the landing signals. It also asserts that `- REASON: spec` appears in the with-reasons ledger and `- REASON:` doesn't in the without-reasons one. So it still fails if a reason changes a stop, a hold or a signal, and it no longer depends on the two repos being made in the same second.

## Notes
- Requirements: I only re-checked R6 (a reason changes no stop, hold or signal), the one the fix touches. Round 1 already passed the whole diff, and the tests for the other requirements are unchanged.
- Gate: I read the gate's record in `build/land-1.gate.md`, which shows PASS. I didn't open a record for this fix's round.
- `checks.md`: I didn't run it, and the fix doesn't touch it.
- Command run: `uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_a_reason_changes_no_stop_hold_or_signal` gave 1 passed.
