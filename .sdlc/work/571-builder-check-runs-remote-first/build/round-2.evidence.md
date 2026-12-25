# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6500e9dc-680a-42ec-9886-40df6049de95
Task: rework

### Call 1

Command:
    sed -n 88,94p docs/CONTRIBUTING.md; sed -n 136,144p docs/CONTRIBUTING.md
Exit: 0
Output:
    `tests/test_adoption.py` runs a change from `new` to `close` in a bare scratch repo through
    `uv run --script`, which is the test that the plugin works in a repo that isn't the one it came
    from. A run that collects no tests is a failure. The tests run in parallel (`pytest-xdist`), so
    none may depend on running alone or in order. `check.sh` runs as many workers as `SDLC_CPUS` when
    a gate gives it one (the factory's gate, `factory.py check`, `sdlc.py gate`: a gate's share of
    the machine's pool, `[machine] slots`), else one per core, scheduled by xdist's `worksteal`: a
    worker that runs out takes queued tests from a busy one, so none sits idle while the last finish. No test reads this machine's memory pressure:
    build scratch repos and run real trains and retrospectives, about 800 tests and 160 s of a 400 s
    gate, for code most rounds never touch. A file's tests come back when the round's changed paths
    (`SDLC_CHANGED`) hold one of its triggers, the file itself and the code its slow tests cover:
    `TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    `./check.sh` run plainly (CI, the landing's gate, ship, the hand gate, and `factory.py check` once
    `./check.sh --round --remote` exits 75, which it runs first since 571) leaves nothing out, so a fault only those tests find is found at the landing, never missed. This repo
    sets no `[commands] land_rest`, so no landing stands on a round's gate: every one runs
    `./check.sh` in full on this machine, since a round's gate ran most of the suite on Linux alone.
    `./check.sh --rest` (484), run by hand, is pytest alone, told `--rest`, which keeps exactly what

### Call 2

Command:
    sed -n 88,96p docs/CONTRIBUTING.md && sed -n 137,145p docs/CONTRIBUTING.md
Exit: 0
Output:
    `tests/test_adoption.py` runs a change from `new` to `close` in a bare scratch repo through
    `uv run --script`, which is the test that the plugin works in a repo that isn't the one it came
    from. A run that collects no tests is a failure. The tests run in parallel (`pytest-xdist`), so
    none may depend on running alone or in order. `check.sh` runs as many workers as `SDLC_CPUS` when
    a gate gives it one (the factory's gate, `sdlc.py gate`, and `factory.py check` when it runs
    `check` here, after `round_remote` exits 75: a gate's share of the machine's pool, `[machine]
    slots`), else one per core, scheduled by xdist's `worksteal`: a
    worker that runs out takes queued tests from a busy one, so none sits idle while the last finish. No test reads this machine's memory pressure:
    `conftest.py` stands in a reading of none for every copy of the scripts a test module loaded,
    build scratch repos and run real trains and retrospectives, about 800 tests and 160 s of a 400 s
    gate, for code most rounds never touch. A file's tests come back when the round's changed paths
    (`SDLC_CHANGED`) hold one of its triggers, the file itself and the code its slow tests cover:
    `TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    `./check.sh` run plainly (CI, the landing's gate, ship, the hand gate and `factory.py check`, which
    first tries the remote round gate) leaves nothing out, so a fault only those tests find is found
    at the landing, never missed. This repo
    sets no `[commands] land_rest`, so no landing stands on a round's gate: every one runs
    `./check.sh` in full on this machine, since a round's gate ran most of the suite on Linux alone.

### Call 3

Command:
    awk 'length > 100 {print FILENAME": "FNR": "length}' docs/CONTRIBUTING.md
Exit: 0
Output:
    docs/CONTRIBUTING.md: 456: 166
    docs/CONTRIBUTING.md: 457: 242
    docs/CONTRIBUTING.md: 458: 192
    docs/CONTRIBUTING.md: 459: 299
    docs/CONTRIBUTING.md: 460: 158
    docs/CONTRIBUTING.md: 461: 221
    docs/CONTRIBUTING.md: 462: 207
    docs/CONTRIBUTING.md: 463: 187
    docs/CONTRIBUTING.md: 464: 178
    docs/CONTRIBUTING.md: 465: 151
    docs/CONTRIBUTING.md: 466: 177
    docs/CONTRIBUTING.md: 467: 117
    docs/CONTRIBUTING.md: 468: 114
    docs/CONTRIBUTING.md: 469: 150
    docs/CONTRIBUTING.md: 509: 127
    docs/CONTRIBUTING.md: 522: 101
    docs/CONTRIBUTING.md: 523: 101
    docs/CONTRIBUTING.md: 527: 101
    docs/CONTRIBUTING.md: 595: 148
    docs/CONTRIBUTING.md: 597: 108

### Call 4

Command:
    git grep -n "factory.py check" -- docs/CONTRIBUTING.md
Exit: 0
Output:
    docs/CONTRIBUTING.md:92:a gate gives it one (the factory's gate, `sdlc.py gate`, and `factory.py check` when it runs
    docs/CONTRIBUTING.md:142:`./check.sh` run plainly (CI, the landing's gate, ship, the hand gate and `factory.py check`, which

### Call 5

Command:
    sed -n 94,102p docs/CONTRIBUTING.md; git diff -U0 docs/CONTRIBUTING.md | awk 'length > 101'
Exit: 0
Output:
    slots`), else one per core, scheduled by xdist's `worksteal`: a worker that runs out takes queued
    tests from a busy one, so none sits idle while the last finish. No test reads this machine's memory
    pressure:
    `conftest.py` stands in a reading of none for every copy of the scripts a test module loaded,
    and sets `SDLC_NO_MEMORY_READING=1`, which turns the reading off in any gate a test starts as a
    child process, unless the test is marked `real_memory`. It sets `SDLC_NO_CPU_READING=1` the
    same way, so no step a test starts reads this machine's CPU and each admits by its fixed weight,
    unless the test stands a reading in or is marked `real_cpu`. That variable is the suite's own switch,
    not a host's: a real gate never has it set. Agents hold per command by default (363, 374), so
    -worker that runs out takes queued tests from a busy one, so none sits idle while the last finish. No test reads this machine's memory pressure:

### Call 6

Command:
    git grep -ln "CONTRIBUTING" -- tests
Exit: 0
Output:
    tests/fixtures/evidence-561-behaviour.evidence.md
    tests/fixtures/evidence-561-behaviour.md
    tests/remote_gate.py
    tests/test_archive.py
    tests/test_board_browser.py
    tests/test_modules.py
    tests/test_registry.py
    tests/test_remote_gate.py
    tests/test_round_gate.py

### Call 7

Command:
    uv run --group dev pytest -q -n 4 tests/test_round_gate.py tests/test_remote_gate.py tests/test_registry.py tests/test_modules.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 69%]
    ........................................................................ [ 92%]
    .........................                                                [100%]
    313 passed in 19.60s

