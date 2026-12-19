# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 37883e54-ced7-4e17-9112-0cd86c48d65e
Task: patch

### Call 1

Command:
    cat .sdlc/work/476-nested-check-never-waits-on-its-gate/decisions.md; ls .sdlc/work/476-nested-check-never-waits-on-its-gate/build
Exit: 75
Output:
    476-nested-check-never-waits-on-its-gate: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 2

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_a_nested_check_passes_a_gate_waiting_on_cores
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.48s

### Call 3

Command:
    uv run --group dev ruff check tests/test_machine.py && uv run --group dev ruff format --check tests/test_machine.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

