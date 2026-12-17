# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2faf4aca-0821-4dd1-af8b-45c64b0b74d5
Task: rework

### Call 1

Command:
    uv run --group dev pytest -q tests/test_nothing_local.py tests/test_feature_map.py
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed in 34.49s

