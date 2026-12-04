The nit still holds (status asserted only after both runs).

VERDICT: PASS

## Notes
- The kept change was made. `autopilot_state()` now validates the `pushed` and `stacked` weights and each change's `signals` (a list of 2-item lists). `_autopilot_running()` is wrapped so any exception becomes `{"problem": …}`.
- Test coverage for it:
  - `test_an_unreadable_autopilot_state_is_the_bands_problem` has the new cases `signals not pairs`, `signals not a list`, `no pushed weight` and `no stacked weight`.
  - `test_a_figure_that_raises_is_the_bands_problem` patches `change_risk` to raise while the run lock is held. It asserts the band is only `{"problem"}`.
  - Each case can fail: it would raise or return a figure without the validation.
- Gate record `build/round-2.gate.md`: `GATE: PASS`, attempt 1, `./check.sh`, exit 0, tree unchanged. I did not run any test myself. I read the code and the test diff only. The gate record's test count is not in the lines I read.
- No `checks.md` was reviewed.
- NIT: tests/test_ship_marker.py:132: the R4 test asserts `git status` is empty only after both runs, so it can't say which of the two runs would dirty a checkout {tests S low}
