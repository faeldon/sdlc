VERDICT: PASS

## Notes
- Every outcome and approach point is met. `autopilot.risk_defaults()` is now the single source for the accepted risk keys and their defaults. `autopilot_config()` and `tuning._settings()` both read it, and the second, shorter copy in `tuning.py` is gone. The order is fixed: signal kinds, then `RISK_WEIGHTS` over them, then the factors.
- The new test, `test_tune_lists_every_risk_weight_autopilot_reads`, would fail without the change. It checks four things:
  - Each signal kind and factor appears once.
  - No `RETIRED_RISK` key is listed.
  - Each default equals what `autopilot_config()` resolves for an empty table.
  - A host setting `deploy` or `stacked` shows its value, `set` and `guards_review: true`.
  - `_expected_keys()` is built from the same `risk_defaults()`.
- Only the `README.md` line on `[autopilot.risk_weights]` changed.
- NIT: tests/test_factory_tune.py:176: the `names` check and the `defaults` dict comparison cover the same ground, so one of them could go. {tests S low}
- NIT: The test hard-codes the expected value of `deploy` as `RISK_OTHER`. That's fine while `deploy` isn't in `RISK_WEIGHTS`, but it would break silently if someone added it there. {tests S low}
- I ran no tests and read the gate's record instead. It shows `GATE: PASS` for round 1 (`./check.sh --round --remote`, scope round, exit 0).
