# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c5f6ce11-85b5-48f7-9e00-d87a0a98ed6d
Task: land-fix

### Call 1

Command:
    ! grep -n "R10" .sdlc/work/349-train-tests-in-process/checks.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    grep -c "^## " .sdlc/work/349-train-tests-in-process/checks.md
Exit: 0
Output:
    2

