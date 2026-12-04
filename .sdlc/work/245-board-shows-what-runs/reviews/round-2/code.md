VERDICT: PASS

The kept change was made in full, and nothing else in the rework breaks it. I did not run any tests; I read the diff and the test names.

- **Validation:** `autopilot_state()` in `scripts/factory_records.py` now checks that `signals` is a list of 2-item lists and that the `pushed` and `stacked` risk weights are numbers. A bad state gives the band's `problem` instead of an exception.
- **Guard:** `autopilot_band()` in `scripts/board.py` wraps `_autopilot_running()` in a `try/except`, so any other failure in the figures becomes `{"problem": …}`. `/state.json` no longer errors on a bad state file.
- **Tests:** `tests/test_board.py` has a case for each of "signals not pairs", "signals not a list", "no pushed weight" and "no stacked weight". It also has `test_a_figure_that_raises_is_the_bands_problem` for the guard.

## Notes
- NIT: scripts/board.py:241: `limit = bounds.get("hours") if isinstance(…, int | float)` also accepts a bool. `True` would read as 1 hour. {robustness S low}
- Well done: each unreadable-state case in `tests/test_board.py` is its own parametrised case, so a failure names the shape that broke.
- Ran: no tests.
