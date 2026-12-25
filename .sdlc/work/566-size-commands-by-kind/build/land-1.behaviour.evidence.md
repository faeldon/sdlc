# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: baeed56f-5426-4c40-be31-54e5a208cc88
Task: land-review

### Call 1

Command:
    ls .sdlc/work/566-size-commands-by-kind .sdlc/work/566-size-commands-by-kind/build; cat .sdlc/work/566-size-commands-by-kind/intent.md; git diff dcde3ee16fbb6489bd957b42c41e864453ee0a01...HEAD --stat
Exit: 0
Output:
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/resolver.sessions                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-ui.sessions                      |    2 +
     .../runs/reviewer-ux.sessions                      |    2 +
     .../runs/session-start.jsonl                       |   13 +
     .sdlc/work/566-size-commands-by-kind/runs/step.md  |    6 +
     docs/REFERENCE.md                                  |    2 +-
     plugins/factory/MACHINE.md                         |   27 +-
     plugins/factory/README.md                          |   11 +-
     plugins/factory/scripts/factory.py                 |   93 +-
     plugins/factory/scripts/machine_pool.py            |   81 +-
     scripts/board.html                                 |    2 +-
     scripts/sdlc.py                                    |    2 +-
     tests/test_gate_queue.py                           |    5 +-
     tests/test_machine.py                              |  146 +-
     tests/test_modules.py                              |    2 +-
     60 files changed, 3550 insertions(+), 63 deletions(-)

### Call 2

Command:
    cat .sdlc/work/566-size-commands-by-kind/build/land-1.md; head -30 .sdlc/work/566-size-commands-by-kind/build/land-1.gate.md; git diff dcde3ee16fbb6489bd957b42c41e864453ee0a01...HEAD -- plugins/factory/scripts scripts/sdlc.py scripts/board.html
Exit: 0
Output:
    @@ -1400,7 +1400,7 @@ function remoteSection(theirs, note) {
     }

     // Why a step waits for the machine (359), in the words `status` says (`sdlc.py`'s `CAUSE_WORDS`).
    -const CAUSE_WORDS = { slots: "slots full", memory: "memory pressure", cpu: "cores busy", unknown: "cause unknown" };
    +const CAUSE_WORDS = { slots: "slots full", memory: "memory pressure", cpu: "cores reserved", unknown: "cause unknown" };

     // A card's wait for the machine (359 R8, 455 R21), from `c.machine_wait` alone, on one line: an
     // hourglass, its place in the gate queue and the slots it waits to take, why, by its icon, and
    diff --git a/scripts/sdlc.py b/scripts/sdlc.py
    index 8fce77a6..4d0a0f3a 100644
    --- a/scripts/sdlc.py
    +++ b/scripts/sdlc.py
    @@ -8352,7 +8352,7 @@ MENDING_WAYS = ("mend", "reask")


     # Why a step waits for the machine (359 R6, R8), in the words `status` and the board's card say.
    -CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores busy",
    +CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores reserved",
                    "unknown": "cause unknown"}  # fmt: skip

### Call 3

Command:
    cat > /tmp/k566.py <<'E'
    import importlib.util,sys
    sys.path.insert(0,"scripts")
    s=importlib.util.spec_from_file_location("factory","plugins/factory/scripts/factory.py");m=importlib.util.module_from_spec(s);sys.modules["factory"]=m;s.loader.exec_module(m)
    for c in ["./check.sh","uv run factory.py check","pytest","pytest -n auto tests/a.py","pytest -n 4 tests/a.py","pytest -n 1 tests/a.py","pytest tests/a.py::t","ruff check .","git status","cd x && pytest -q","pytest -k foo tests/a.py"]:
        print(c,"->",m.command_kind(c))
    E
    uv run --quiet --script plugins/factory/scripts/factory.py --help >/dev/null 2>&1; python3 -I /tmp/k566.py 2>&1 | tail -15; grep -n "566\|reserved" plugins/factory/MACHINE.md | head
Exit: 0
Output:
    ./check.sh -> suite
    uv run factory.py check -> suite
    pytest -> suite
    pytest -n auto tests/a.py -> suite
    pytest -n 4 tests/a.py -> suite
    pytest -n 1 tests/a.py -> small
    pytest tests/a.py::t -> small
    ruff check . -> small
    git status -> small
    cd x && pytest -q -> suite
    pytest -k foo tests/a.py -> small
    69:     other live holds declare (`_reserved_cores()`). Cores owed to a step ahead of it in the queue are
    175:- `cores reserved`: its slots are free, but it was admitted by measured fit and its cores don't
    177:  It says *reserved* because the reservation, not load you could find in `top`, is what usually
    187:- `NNN-slug: waiting for cores (1.0 of 10 reserved, load 9.5; this step needs 2.0)`: cores.
    188:  `reserved` is the cores the other live holds declare plus those owed to steps ahead in line,
    206:wait with `cores reserved`. This is correct. The commands were admitted by measured fit, so each needs
    257:  Long `cores reserved` waits with low slot use point to load the factory doesn't book.

