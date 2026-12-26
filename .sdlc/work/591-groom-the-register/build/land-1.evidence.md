# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 38a94b3d-ac5b-4b44-b937-6cff8c00c388
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' scripts/sdlc.py
Exit: 0
Output:
    17409:<<<<<<< HEAD
    17412:=======
    17415:>>>>>>> da209b6e (Groom the register against the code as it is now)
    17668:<<<<<<< HEAD
    17670:=======
    17673:>>>>>>> da209b6e (Groom the register against the code as it is now)

### Call 2

Command:
    grep -c '^<<<<<<<\|^>>>>>>>' scripts/sdlc.py; python3 -m py_compile scripts/sdlc.py && echo ok; grep -n "^def groom_due\|^def record_said" scripts/sdlc.py
Exit: 0
Output:
    0
    ok
    5848:def record_said(home: Path, trunk: str | None, kind: str) -> dict | None:
    13275:def groom_due(home: Path, cfg: dict) -> dict:

