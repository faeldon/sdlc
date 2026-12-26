# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 91b33525-3862-4037-acb5-2f6694114587
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md
Exit: 0
Output:
    1363:<<<<<<< HEAD
    1366:=======
    1372:>>>>>>> 84b37d29 (A spike on a seed, run just before its spec)

### Call 2

Command:
    ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

