# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2b588b8c-044b-467a-b50e-17d1a006cdfd
Task: patch

### Call 1

Command:
    grep -rn "factory_records" plugins scripts tests docs AGENTS.md README.md --include="*" | grep -v "tests/fixtures"
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    ls plugins/factory/scripts/; grep -rln "machine_pool" plugins tests scripts | head
Exit: 0
Output:
    __pycache__
    autopilot.py
    evidence.py
    factory.py
    holding.py
    landing.py
    parking.py
    run_state.py

### Call 3

Command:
    ls <path-to-clone>/plugins/factory/scripts/; grep -n "factory_records\|run_records" <path-to-clone>/plugins/factory/scripts/machine_pool.py; grep -rn "machine_pool_docstring" <path-to-clone>/tests | head
Exit: 0
Output:
    __pycache__
    autopilot.py
    evidence.py
    factory.py
    holding.py
    landing.py
    machine_pool.py
    parking.py
    run_state.py
    39:every constant, regex and path this code reads (`factory_records.py`'s copies are pinned against
    107:    history or CPU reading (366). Pure; `factory_records.py` keeps a copy, pinned."""
    193:    fit takes no turn (370): its cores already bound it. Pure; `factory_records.py` keeps a copy,
    201:    any, a gate's turn among them (`gate_turns()`). Pure; `factory_records.py` keeps a copy,
    215:    `factory_records.py` keeps a copy, pinned."""
    243:    (370 D1). Pure; `factory_records.py` keeps a copy, pinned."""
    336:    `factory_records.py` hold the same source, pinned by `tests/test_modules.py`."""
    <path-to-clone>/tests/test_modules.py:826:def test_the_machine_pool_docstring_holds_the_rules() -> None:

### Call 4

Command:
    cd <path-to-clone> && sed -n 800,870p tests/test_modules.py; sed -n 30,50p plugins/factory/scripts/machine_pool.py; sed -n 325,340p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    so a test's stand-in on the loaded `factory` module (its `SLOT_WAIT`, its `_record_write`) reaches
    it; `factory.py` calls `machine_pool.<name>`, its modules and the tests
    `factory.machine_pool.<name>`. `factory` is unbound while this file loads, so nothing evaluated at

    def _whole(value: object) -> bool:
        return isinstance(value, int) and not isinstance(value, bool)


    def read_hold(text: str) -> dict | None:
        """A hold's fields from its JSON, or None for one that won't read: `change` and `step`
        strings, `kind` one of `TICKET_KINDS`, `weight` a whole number of 1 or more, `slots` a list
        of whole numbers and `since` a number of seconds. And how it was admitted (366 R12):
        `admitted`, one of `ADMISSIONS` as written, else `weight`, and `cores`, a finite number of 0
        or more as written, else None, which an older writer's hold is. `machine_pool.py` and
        `factory_records.py` hold the same source, pinned by `tests/test_modules.py`."""
        try:
            data = json.loads(text)
        except ValueError:
            return None
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/495-one-record-reader

### Call 5

Command:
    ls .sdlc/work/495-one-record-reader/ .sdlc/work/495-one-record-reader/build; cat .sdlc/work/495-one-record-reader/build/patch-1.md 2>/dev/null; grep -n "495\|patch" .sdlc/work/495-one-record-reader/decisions.md | tail -20
Exit: 0
Output:
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/495-one-record-reader/build:
    land-1.evidence.md
    land-1.gate.md
    land-1.md
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    3:- [x] R1 (person, patch): rename factory_records.py to run_records.py in plugins/factory/scripts/machine_pool.py, which 491 added after this change was built: the landing gate failed on test_the_machine_pool_docstring_holds_the_rules

### Call 6

Command:
    cd .sdlc/work/495-one-record-reader/build && cat patch-1.ask.md; head -60 land-1.gate.md; grep -n "FAILED\|Error\|assert" land-1.gate.md | head -20
Exit: 0
Output:
        ........................................................................ [ 73%]
        ........................................................................ [ 74%]
        ........................................................................ [ 75%]
        ........................................................................ [ 76%]
        ........................................................................ [ 77%]
        ........................................................................ [ 78%]
        ........................................................................ [ 79%]
        ........................................................................ [ 80%]
        ........................................................................ [ 81%]
        ........................................................................ [ 82%]
        ........................................................................ [ 83%]
        ........................................................................ [ 84%]
        ........................................................................ [ 85%]
        ........................................................................ [ 86%]
        ........................................................................ [ 86%]
    88:    >       assert not missing, f"machine_pool.py's docstring lacks {missing}"
    89:    E       AssertionError: machine_pool.py's docstring lacks ['run_records.py']
    90:    E       assert not ['run_records.py']
    92:    tests/test_modules.py:831: AssertionError
    94:    FAILED tests/test_modules.py::test_the_machine_pool_docstring_holds_the_rules

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader && uv run --group dev python -c "
    import ast,pathlib
    d=lambda p:{n.name for n in ast.parse(pathlib.Path(p).read_text()).body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
    print(sorted(d('<path-to-clone>/plugins/factory/scripts/machine_pool.py') & d('scripts/run_records.py')))
    "
Exit: 0
Output:
    ['_whole', 'gate_turns', 'queue_order', 'read_hold', 'read_ticket', 'read_urgent', 'slot_pick', 'slot_range', 'step_weight', 'take_plan']

### Call 8

Command:
    test ! -e plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    (Bash completed with no output)

