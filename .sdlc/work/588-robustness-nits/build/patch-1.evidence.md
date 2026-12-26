# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 69c9f3da-e673-471a-9cdb-a2ea08f5b844
Task: patch

### Call 1

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "resumed_stale or killed_train"
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 22 deselected in 15.72s

