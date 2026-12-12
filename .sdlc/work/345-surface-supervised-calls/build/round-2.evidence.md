# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bc8ccdf4-cb96-4f20-a257-bd214137ee3d
Task: rework

### Call 1

Command:
    uv run --group dev pytest -q tests/test_surface.py::test_an_idle_window_is_passed_over_in_the_retire_walk 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_surface.py::test_an_idle_window_is_passed_over_in_the_retire_walk
    1 failed in 2.61s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_surface.py tests/test_feature_map.py
Exit: 0
Output:
    ..............................................                           [100%]
    46 passed in 15.06s

### Call 3

Command:
    uv run --group dev ruff check tests/test_surface.py scripts/retro.py && uv run --group dev ruff format --check tests/test_surface.py scripts/retro.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

