# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 19a736c9-87d0-405e-8ce7-67ed8b54872a
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_board.py
Exit: 0
Output:
    4029:<<<<<<< HEAD
    4040:=======
    4265:>>>>>>> accb3b14 (The board shows the register and the seeds being drafted)

### Call 2

Command:
    uv run --group dev pytest -q tests/test_board.py -k "direct_step or seed or register"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 397 deselected in 2.64s

