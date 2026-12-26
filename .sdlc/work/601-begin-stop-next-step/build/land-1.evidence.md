# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 443e4514-0dba-412b-97af-bb2ba0541232
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' docs/REFERENCE.md
Exit: 0
Output:
    1750:<<<<<<< HEAD
    1765:=======
    1773:>>>>>>> b6fa0f6f (The board's next step for a change left out at begin names its own way on)

### Call 2

Command:
    grep -c '^<<<<<<<\|^=======\|^>>>>>>>' docs/REFERENCE.md
Exit: 0
Output:
    0

