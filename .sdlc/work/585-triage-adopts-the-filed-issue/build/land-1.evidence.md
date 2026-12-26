# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5e3bac6f-15e9-4b2f-9497-f24f227817ec
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_land.py
Exit: 0
Output:
    8522:<<<<<<< HEAD
    8591:=======
    8613:>>>>>>> 9a602610 (Triage on the issue register adopts the filed issue, never copies it)

### Call 2

Command:
    uv run --quiet --group dev pytest -q tests/test_land.py -k "filed_own_issue or skipped_panel or shown_text_names" 2>&1 | tail -5
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 336 deselected in 2.30s

