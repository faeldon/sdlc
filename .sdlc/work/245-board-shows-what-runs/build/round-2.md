I fixed the one kept change: a malformed autopilot state can no longer crash `/state.json`. The board, modules and ship-marker test files pass (442 passed, 29 skipped); I did not rerun the full gate this round.

- KEPT code [correctness] `scripts/factory_records.py` `change_risk()` could raise on a state the parser accepted. Fixed in both places the reviewer named:
  - **The parser.** `autopilot_state()` now also requires `risk_weights` to hold numeric `pushed` and `stacked`. A change's `signals`, when present, must be a list of two-item lists. Anything else becomes the band's `problem`, naming the change.
  - **The figures.** `autopilot_band()` now wraps `_autopilot_running()`, so any exception from a figure becomes `{"problem": "autopilot's figures couldn't be read (<type>: <msg>)"}` instead of an error for the whole `/state.json`.
  - **Tests.** The R15 test (`test_an_unreadable_autopilot_state_is_the_bands_problem`) has four new cases: signals not pairs, signals not a list, no `pushed` weight and no `stacked` weight. A new test, `test_a_figure_that_raises_is_the_bands_problem`, holds the run lock and makes `change_risk` raise. It checks the band comes back as `{"problem"}` naming the error. All five failed before the fix and pass after.

`plan.md` is unchanged: this tightens functions it already lists. `notes.md` has nothing added. No decisions were raised this round.

- UNTESTABLE: none

## Evidence

$ python3 /tmp/sdlc245/rework_tests.py && uv run --group dev pytest -q tests/test_board.py -k "bands_problem" 2>&1 | tail -7; echo "exit: ${pipestatus[1]}"
FAILED tests/test_board.py::test_an_unreadable_autopilot_state_is_the_bands_problem[signals not pairs]
FAILED tests/test_board.py::test_an_unreadable_autopilot_state_is_the_bands_problem[signals not a list]
FAILED tests/test_board.py::test_an_unreadable_autopilot_state_is_the_bands_problem[no pushed weight]
FAILED tests/test_board.py::test_an_unreadable_autopilot_state_is_the_bands_problem[no stacked weight]
FAILED tests/test_board.py::test_a_figure_that_raises_is_the_bands_problem - ...
5 failed, 7 passed, 383 deselected in 63.02s (0:01:03)
exit: 1

$ python3 /tmp/sdlc245/rework_code.py && uv run --group dev ruff format -q scripts tests 2>/dev/null; uv run --group dev ruff check . --output-format concise 2>&1 | tail -1; uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_modules.py -k "autopilot or bands" 2>&1 | tail -1; echo "exit: ${pipestatus[1]}"
All checks passed!
26 passed in 6.42s
exit: 0

$ uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_modules.py tests/test_ship_marker.py 2>&1 | tail -1; echo "exit: ${pipestatus[1]}"; git log --oneline -1
442 passed, 29 skipped in 66.09s (0:01:06)
exit: 0
a9d3dbd File 2026-12-04-11
