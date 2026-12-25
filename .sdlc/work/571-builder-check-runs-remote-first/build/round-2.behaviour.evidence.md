# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 02742629-670e-47d1-a5aa-6c97c508afb1
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/571-builder-check-runs-remote-first; ls .sdlc/work/571-*/ .sdlc/work/571-*/build; cat .sdlc/work/571-*/build/round-2.gate.md 2>/dev/null | head -20; sed -n 85,96p docs/CONTRIBUTING.md; sed -n 132,148p docs/CONTRIBUTING.md; git diff --stat
Exit: 75
Output:
    571-builder-check-runs-remote-first: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/571-builder-check-runs-remote-first; ls .sdlc/work/571-*/ .sdlc/work/571-*/build; cat .sdlc/work/571-*/build/round-2.gate.md 2>/dev/null | head -20; sed -n 85,96p docs/CONTRIBUTING.md; sed -n 132,148p docs/CONTRIBUTING.md
Exit: 0
Output:
    slots`), else one per core, scheduled by xdist's `worksteal`: a worker that runs out takes queued
    tests from a busy one, so none sits idle while the last finish. No test reads this machine's memory
    pressure:
    A factory build round in this repo gates on `./check.sh --round --remote`, its `[commands]
    round_remote`, which runs `./check.sh --round` off this machine (565, *The round gate off this
    machine* below), and, when that couldn't run, on `./check.sh --round` here, its `[commands]
    round_check` (567). `./check.sh --round` (445) is the same steps, with pytest told `--round`, under
    which `tests/conftest.py` leaves out the
    `tmp_path` tests of `tests/test_train.py`, `tests/test_land.py` and `tests/test_retro.py`. They
    build scratch repos and run real trains and retrospectives, about 800 tests and 160 s of a 400 s
    gate, for code most rounds never touch. A file's tests come back when the round's changed paths
    (`SDLC_CHANGED`) hold one of its triggers, the file itself and the code its slow tests cover:
    `TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    `./check.sh` run plainly (CI, the landing's gate, ship, the hand gate and `factory.py check`, which
    first tries the remote round gate) leaves nothing out, so a fault only those tests find is found
    at the landing, never missed. This repo sets no `[commands] land_rest`, so no landing stands on a
    round's gate: every one runs `./check.sh` in full on this machine, since a round's gate ran most
    of the suite on Linux alone.
    `./check.sh --rest` (484), run by hand, is pytest alone, told `--rest`, which keeps exactly what
    `--round` left out for the same `SDLC_CHANGED` (an empty set exits 0).

