# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cee79ebe-9982-4ac4-9bf4-68184c8442a2
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' docs/CONTRIBUTING.md
Exit: 0
Output:
    441:<<<<<<< HEAD
    443:=======
    445:>>>>>>> bbf524f0 (Grill an unclear idea before filing it, and split one into several seeds)

