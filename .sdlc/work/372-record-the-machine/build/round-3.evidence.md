# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 70bf862f-835f-4282-848a-c40c12f455b5
Task: rework

### Call 1

Command:
    grep -n "gates.mix" -A5 docs/REFERENCE.md | head -12
Exit: 0
Output:
    1811:span two or more. `gates.mix` holds a note per gate kind whose median moved 20% or more since the
    1812-last window while either spans two or more groups: the move, each class's own move, and, when no
    1813-class moved as far the same way, `mix` true and each window's shares, a trend the machine mix
    1814-made rather than the process. `round_check`, over the landed
    1815-changes whose round gate ran a round check (`changes`, `n`): those a landing's gate then ejected
    1816-(`missed`), their gate ejections (`ejections`) and `rate`. It is an upper bound on the round

### Call 2

Command:
    sh -c "$(awk '/^```sh$/{f=1;next} /^```$/{f=0} f' .sdlc/work/372-record-the-machine/checks.md)"
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    ..................                                                       [100%]
    18 passed in 0.69s

