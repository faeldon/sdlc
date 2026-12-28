# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9ed0d5dd-ecc4-4ca9-ba83-e6a3c08384ab
Task: rework

### Call 1

Command:
    cat .sdlc/work/665-gate-queue-says-which-wait/reviews/round-1/verified.md | head -40; sed -n 2028,2040p docs/REFERENCE.md
Exit: 0
Output:
    MACHINE.md kept the same example, so I'll keep the shorthand.

    - KEPT: docs: C1: docs/REFERENCE.md:2033: the Machine-strip row description still says "kind, cause and wait", but the diff changed the row to kind and step, then which wait it is. This is the same row MACHINE.md and the `status` text (~199

    ## Notes
    I read the REFERENCE.md and MACHINE.md diffs and ran nothing. The example `1. 003 gate · memory pressure · waited 2m` is the same in MACHINE.md, which keeps it as shorthand. So that part of the change can stay as it is, and the fix is the p
    slots, each filled by the kind of step holding it, from the holds the running steps keep, a hand
    gate's among them, read as `8 of 10 slots used`, the split by measured fit and fixed weight on
    hover; one bar exactly as wide as the meter, filled to the higher ratio and coloured by the
    resource that binds, its hover saying the meter is what the factory handed out and the bar what
    the machine carries; and a legend of the kinds holding slots (`gate 7`, `agent 1`), then the agents' room as `status` words it (`agents 1 of 4`). Gate queue is one line per waiting step, `1. 003 gate · memory pressure · waited 2m`:
    its place, change number, kind, cause and wait, its weight, level, dependents and folder on hover.
    Waiting on others, shown only while a change waits on another, is one row per such change: `018
    waits on 005`, then why in plain words (`paused · starts when they land` for a build held on an
    approving yes, `paused · asks when they land` for any other hold, `lands after` for a
    `depends_on:` alone), then how long it has waited, since its hold, else since it was opened. A
    card whose change has a step in the line says so on one line, an hourglass, `#2 · 1 slot ·`,
    the cause's icon and the wait, its hover `waiting for the machine: place 2 · agent · 3m · slots
    full`. The board and `status` only read the queue, the

### Call 2

Command:
    git grep -n 'kind, cause and wait\|place 2 · agent · 3m' -- docs/ plugins/ tests/ | head; timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "doc or reference" tests/test_gate_queue.py -k "machine_doc or doc" 2>&1 | tail -1; sh -ec "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/665-gate-queue-says-which-wait/checks.md)" && echo CHECK-OK
Exit: 0
Output:
    docs/REFERENCE.md:2040:the cause's icon and the wait, its hover `waiting for the machine: place 2 · agent · 3m · slots
    2 passed, 957 deselected in 0.31s
    CHECK-OK

### Call 3

Command:
    files=$(grep -l 'REFERENCE.md' tests/*.py | grep -v -E 'test_machine|test_board.py|test_factory_gate' | tr '\n' ' '); echo $files; timeout 900 uv run --group dev pytest -q -p no:randomly $files 2>&1 | tail -1
Exit: 0
Output:
    tests/test_config_resolution.py tests/test_defaults.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_feature_map.py tests/test_findings.py tests/test_holding.py tests/test_host_cases.py tests/test_impact_gate.py tests/tes
    no tests ran in 0.00s

### Call 4

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_factory_docs.py tests/test_defaults.py tests/test_feature_map.py tests/test_surface.py tests/test_modules.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    436 passed in 50.24s

