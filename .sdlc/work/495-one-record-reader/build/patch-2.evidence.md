# Evidence: build/patch-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2b588b8c-044b-467a-b50e-17d1a006cdfd
Task: patch

### Call 1

Command:
    ls plugins/factory/scripts/; grep -rn "factory_records" plugins scripts tests docs AGENTS.md README.md | grep -v tests/fixtures | head -30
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
    patch_round.py
    run_state.py
    train.py

### Call 2

Command:
    wc -l plugins/factory/scripts/machine_pool.py; grep -n "^def \|^class \|^[A-Za-z_]* = \|run_records\|pinned\|copy\|copies" plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    992:def _row_cores(row: object) -> float | None:
    1010:def measured_cores(rows: list, step: str, level: str) -> float | None:
    1028:def fit_weight(cores: float, slots: int, fixed: int) -> int:
    1036:def pressure_of(system: str, text: str) -> bool | None:
    1067:def memory_pressure() -> bool | None:
    1108:def figures_of(system: str, *texts: str) -> dict | None:
    1164:def memory_figures() -> dict | None:
    1207:def processes_of(text: str) -> list[dict] | None:
    1218:        name = factory.run_records.CONTROL_RE.sub("", parts[3].strip().rsplit("/", 1)[-1])[
    1219:            : factory.run_records.PROCESS_NAME_CUT
    1227:def memory_split(processes: list[dict], roots: set[int]) -> dict:
    1249:def outside_pressure(reading: dict | None) -> bool:
    1266:def process_list() -> list[dict] | None:
    1284:def _factory_roots(where: Path) -> set[int]:
    1290:    head, tail = factory.run_records.HOLD_NAME.split("{}")
    1292:        for path in where.glob(factory.run_records.HOLD_GLOB):
    1296:                where / factory.run_records.HOLD_LOCK.format(token)
    1300:        for path in where.glob(factory.run_records.BUSY_GLOB.format("*")):
    1310:def cpu_of(text: str) -> bool | None:
    1323:def cpu_reading() -> dict | None:

### Call 3

Command:
    mkdir -p /tmp/b495 && cat > /tmp/b495/cmp10.py <<'EOF'
    import ast, pathlib, sys
    NAMES = ["_whole","gate_turns","queue_order","read_hold","read_ticket","read_urgent","slot_pick","slot_range","step_weight","take_plan"]
    class Bare(ast.NodeTransformer):
        def visit_Attribute(self, node):
            self.generic_visit(node)
            if isinstance(node.value, ast.Attribute) and isinstance(node.value.value, ast.Name) and node.value.value.id == "factory" and node.value.attr == "run_records":
                return ast.copy_location(ast.Name(id=node.attr, ctx=node.ctx), node)
            if isinstance(node.value, ast.Name) and node.value.id == "factory":
                return ast.copy_location(ast.Name(id=node.attr, ctx=node.ctx), node)
            return node
    def defs(p):
        out = {}
        for n in ast.parse(pathlib.Path(p).read_text()).body:
            if isinstance(n, ast.FunctionDef) and n.name in NAMES:
                if ast.get_docstring(n): n.body = n.body[1:]
                out[n.name] = ast.unparse(Bare().visit(n))
        return out
    a = defs("plugins/factory/scripts/machine_pool.py"); b = defs("scripts/run_records.py")
    for k in NAMES:
        print(k, "same" if a.get(k) == b.get(k) else "DIFF")
        if a.get(k) != b.get(k) and "-v" in sys.argv:
            print(a.get(k)); print("----"); print(b.get(k))
    EOF
    uv run --group dev python /tmp/b495/cmp10.py -v
Exit: 0
Output:
        elif kind == 'agent':
            weight = 1
        elif kind == 'ui-agent':
            weight = 2
        else:
            kinds = ', '.join(run_records.STEP_KINDS)
            raise ValueError(f'no weight for a step of kind {kind!r}: one of {kinds}')
        return max(1, min(weight, slots))
    ----
    def step_weight(kind: str, slots: int) -> int:
        if kind in ('gate', 'accept'):
            weight = max(1, slots * GATE_SHARE[0] // GATE_SHARE[1])
        elif kind == 'agent':
            weight = 1
        elif kind == 'ui-agent':
            weight = 2
        else:
            raise ValueError(f"no weight for a step of kind {kind!r}: one of {', '.join(STEP_KINDS)}")
        return max(1, min(weight, slots))
    take_plan same

### Call 4

Command:
    grep -rnE "\b(_whole|gate_turns|queue_order|read_hold|read_ticket|read_urgent|slot_pick|slot_range|step_weight|take_plan)\b" plugins scripts/sdlc.py scripts/board.py scripts/closing.py tests --include=*.py | grep -v "^scripts/run_records.py" | grep -vE "^\S+:[0-9]+:def " | awk -F: '{print $1}' | sort | uniq -c
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 5

Command:
    grep -rnE "\b(_whole|gate_turns|queue_order|read_hold|read_ticket|read_urgent|slot_pick|slot_range|step_weight|take_plan)\b" plugins scripts tests --include='*.py' | grep -v "^scripts/run_records.py" | grep -vE "^\S+:[0-9]+:def " | awk -F: '{print $1}' | sort | uniq -c
Exit: 0
Output:
       1 plugins/factory/scripts/autopilot.py
       4 plugins/factory/scripts/factory.py
      31 plugins/factory/scripts/machine_pool.py
      11 scripts/sdlc.py
       2 tests/test_factory_ui.py
      17 tests/test_gate_queue.py
       9 tests/test_hand_gate.py
      60 tests/test_machine.py
       8 tests/test_modules.py

### Call 6

Command:
    grep -nE "\b(_whole|gate_turns|queue_order|read_hold|read_ticket|read_urgent|slot_pick|slot_range|step_weight|take_plan)\b" plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py plugins/factory/scripts/machine_pool.py tests/test_factory_ui.py tests/test_gate_queue.py tests/test_modules.py tests/test_hand_gate.py | grep -vE ":[0-9]+:def "
Exit: 0
Output:
    tests/test_gate_queue.py:767:    assert records.read_ticket(json.dumps(TICKET))["cause"] is None
    tests/test_gate_queue.py:769:        found = records.read_ticket(json.dumps({**TICKET, "cause": odd}))
    tests/test_gate_queue.py:1136:        # Each figure checked alone, as `read_hold()` checks `cores`.
    tests/test_modules.py:332:    "_machine", "machine_of", "step_weight",
    tests/test_modules.py:333:    "read_ticket", "read_urgent", "queue_order", "gate_turns", "slot_range", "slot_pick",
    tests/test_modules.py:334:    "take_plan", "gate_dependents", "_take_ticket", "_drop_ticket", "_drop_pair", "_live_tickets",
    tests/test_modules.py:336:    "_whole", "read_hold", "_note_cause", "_note_ticket", "_take_hold", "_clear_dead_holds",
    tests/test_modules.py:1058:    rules = ("[machine] slots", "step_weight()", "fit_weight()", "MACHINE_HISTORY",
    tests/test_modules.py:1059:             "queue_order()", "take_plan()", "URGENT_AFTER", "HOLD_NAME", "MACHINE_READING",
    tests/test_modules.py:1069:    "machine_slots", "step_weight", "measured_cores", "queue_order", "take_plan",
    tests/test_modules.py:2027:    ("autopilot.py", "_whole"): "autopilot's whole number is above 0, for its bounds; the "
    tests/test_hand_gate.py:727:    the weight it takes is `run_records`' copy of `step_weight()`, pinned to the factory's in
    tests/test_hand_gate.py:734:        assert sdlc.run_records.step_weight("gate", slots) == theirs
    tests/test_hand_gate.py:1333:        ticket = sdlc.run_records.read_ticket(path.read_text(encoding="utf-8"))
    tests/test_hand_gate.py:1534:        hold = factory.machine_pool.read_hold(path.read_text(encoding="utf-8"))
    tests/test_hand_gate.py:1596:    """374 R16: a hold core writes reads through `factory.machine_pool.read_hold()` as one
    tests/test_hand_gate.py:1599:    through `factory.machine_pool.read_ticket()` with that cause, every other field kept."""
    tests/test_hand_gate.py:1612:    read = factory.machine_pool.read_hold(
    tests/test_hand_gate.py:1615:    assert read == sdlc.run_records.read_hold(json.dumps(hold)) and read["weight"] == 3
    tests/test_hand_gate.py:1635:            assert factory.machine_pool.read_ticket(text)["cause"] == cause

### Call 7

Command:
    sed -n 320,345p tests/test_modules.py; grep -n "FACTORY_SIDE\|KEPT_APART = \|MACHINE_PY\|MACHINE_NAMES\|MACHINE_STAYS" tests/test_modules.py | head -30
Exit: 0
Output:
    35:MACHINE_PY = ROOT / "plugins" / "factory" / "scripts" / "machine_pool.py"
    331:MACHINE_NAMES = {
    347:MACHINE_STAYS = {
    373:    "machine_pool": MACHINE_PY,
    384:    "machine_pool": MACHINE_NAMES,
    503:        pytest.param(FACTORY_PY, MACHINE_PY, MACHINE_NAMES, id="machine_pool"),
    1024:    test_the_named_code_lives_in_its_module(FACTORY_PY, MACHINE_PY, MACHINE_NAMES)
    1030:    left = MACHINE_STAYS - _defined(_tree(FACTORY_PY))
    1032:    taken = MACHINE_STAYS & _defined(_tree(MACHINE_PY))
    1041:        for node in _tree(MACHINE_PY).body
    1050:    both = (_defined(_tree(FACTORY_PY)) & _defined(_tree(MACHINE_PY))) - {"factory"}
    1057:    doc = " ".join((ast.get_docstring(_tree(MACHINE_PY)) or "").split())
    1077:    functions = set(_functions(_tree(MACHINE_PY))) - MACHINE_DOC_NAMES
    1210:        pytest.param(MACHINE_PY, "factory", id="machine_pool"),
    2015:FACTORY_SIDE = [
    2022:KEPT_APART = {
    2104:    scripts = {p.name: p.read_text(encoding="utf-8") for p in FACTORY_SIDE}
    2159:             TRAIN_PY, PATCH_PY, MACHINE_PY}  # fmt: skip
    2163:        *FACTORY_SIDE,
    2164:        MACHINE_PY,

### Call 8

Command:
    grep -nE "\b(_whole|gate_turns|queue_order|read_hold|read_ticket|read_urgent|slot_pick|slot_range|step_weight|take_plan)\b|parametrize|RECORDS|copies|copy|pinned" tests/test_machine.py | head -90
Exit: 0
Output:
    415:    assert RECORDS.take_plan(queue, "g", {0, 8, 9}, 10) == [0, 8, 9]
    416:    assert RECORDS.take_plan(queue, "f", {0, 8, 9}, 10) is None
    438:@pytest.mark.parametrize("slots", [4, 8, 10])
    459:@pytest.mark.parametrize("slots", [1, 4, 10, 16])
    483:@pytest.mark.parametrize("kind", KINDS)
    562:@pytest.mark.parametrize(("ratio", "pressure"), [(5.0, None), (5.0, False), (0.5, True)])
    686:@pytest.mark.parametrize("task", ["build", "land-review", "mend"])
    769:@pytest.mark.parametrize("which", list(ENTRIES))
    787:@pytest.mark.parametrize("which", list(ENTRIES))
    948:@pytest.mark.parametrize("step", list(LEVELS))
    1029:    def sdlc(args, cwd, *, pinned=False, cpus=None):
    1069:@pytest.mark.parametrize("kind", list(STEPS))
    1090:@pytest.mark.parametrize("kind", list(STEPS))
    1195:RECORDS = _load("run_records_machine", ROOT / "scripts" / "run_records.py")
    1253:@pytest.mark.parametrize(("raw", "kept"), [(None, None), (False, False), (True, True)])
    1281:@pytest.mark.parametrize("stalled", [False, True])
    1316:@pytest.mark.parametrize("case", ["no history", "no reading", "raises", "nan"])
    1361:@pytest.mark.parametrize("kind", list(WAIT_STEPS))
    1424:    found = RECORDS.machine_waits(rows)
    1431:    spans = RECORDS.machine_spans(found)

### Call 9

Command:
    sed -n 2005,2030p tests/test_modules.py; sed -n 2095,2200p tests/test_modules.py
Exit: 0
Output:
        for path in (BOARD_PY, CLOSING_PY, RETRO_PY):
            tree = _tree(path)
            assert not _loads_of(tree, "run_records"), f"{path.name} loads the module"
            assert "run_records" not in _named(tree), f"{path.name} names it bare"
            assert "run_records" in _reached(tree, "sdlc"), f"{path.name} reads no record"
        sdlc = _load("sdlc_records_bound_test", SDLC_PY)
        assert sdlc.run_records is sdlc._load_board().sdlc.run_records
        assert sdlc.run_records is sdlc.closing.sdlc.run_records
        assert sdlc.run_records is sdlc.retro.sdlc.run_records


    def test_the_record_readers_live_in_run_records() -> None:
        """163 R3, R4: every copy is defined in the module and nowhere else, under no old name, and
        core's own rules over the records stay in `sdlc.py`."""
        defined = _defined(_tree(RECORDS_PY))
        assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
        for path in (SDLC_PY, CLOSING_PY, BOARD_PY, RETRO_PY):
            left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
            left -= {name for script, name in UNRELATED if script == path.name}
            assert not left, f"{path.name} still defines {sorted(left)}"

### Call 10

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py -k "defined_twice"
Exit: 1
Output:
    [gw0] darwin -- Python 3.12.10 <path-to-clone>/.claude/worktrees/495-one-record-reader/.venv/bin/python

        def test_no_record_reader_is_defined_twice() -> None:
            """495 R5: no factory script defines a name the module defines, but the pairs `KEPT_APART`
            lists, each still defined on both sides and still differing once both are read bare; the
            checker is shown to catch a sample first, and an import to be no definition."""
            records = RECORDS_PY.read_text(encoding="utf-8")
            sample = {"sample.py": 'LEDGER_RE = re.compile("x")\nfrom x import VERDICT_RE\n'}
            assert _defined_twice(records, sample) == {("sample.py", "LEDGER_RE")}
            scripts = {p.name: p.read_text(encoding="utf-8") for p in FACTORY_SIDE}
            twice = _defined_twice(records, scripts)
            unlisted = sorted(twice - set(KEPT_APART))
    >       assert not unlisted, f"defined in run_records.py and again in a factory script: {unlisted}"
    E       AssertionError: defined in run_records.py and again in a factory script: [('machine_pool.py', '_whole'), ('machine_pool.py', 'gate_turns'), ('machine_pool.py', 'queue_order'), ('machine_pool.py', 'read_hold'), ('machine_pool.py', 'r
    E       assert not [('machine_pool.py', '_whole'), ('machine_pool.py', 'gate_turns'), ('machine_pool.py', 'queue_order'), ('machine_pool.py', 'read_hold'), ('machine_pool.py', 'read_ticket'), ('machine_pool.py', 'read_urgent'), ...]

    tests/test_modules.py:2107: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_no_record_reader_is_defined_twice - Assert...
    1 failed, 1 passed in 1.14s

### Call 11

Command:
    sed -n 1,66p plugins/factory/scripts/machine_pool.py; echo ======; sed -n 95,260p plugins/factory/scripts/machine_pool.py; echo =====; sed -n 318,376p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
            or not _whole(data.get("weight"))
            or data["weight"] < 1
            or not isinstance(slots, list)
            or not all(_whole(k) for k in slots)
            or isinstance(data.get("since"), bool)
            or not isinstance(data.get("since"), int | float)
        ):
            return None
        cores = data.get("cores")
        if isinstance(cores, bool) or not isinstance(cores, int | float) or not 0 <= cores < 1e9:
            cores = None
        admitted = data.get("admitted")
        return {
            **{k: data[k] for k in ("change", "kind", "step", "weight", "slots", "since")},
            "admitted": admitted if admitted in factory.run_records.ADMISSIONS else "weight",
            "cores": cores,
        }


    def _note_cause(where: Path, token: <redacted>, cause: str) -> None:

### Call 12

Command:
    grep -nE "^def (_whole|gate_turns|queue_order|read_hold|read_ticket|read_urgent|slot_pick|slot_range|step_weight|take_plan)\b" scripts/run_records.py; grep -n "machine_pool\|pinned by a test\|factory's copy\|a copy of" scripts/run_records.py | head -40
Exit: 0
Output:
    2877:def step_weight(kind: str, slots: int) -> int:
    2891:def gate_turns(slots: int) -> range:
    2897:def slot_range(kind: str, slots: int) -> range:
    2904:def slot_pick(
    2922:def take_plan(
    2942:def read_urgent(text: str) -> set[str]:
    2952:def queue_order(tickets: list[dict], urgent: set[str], now: float) -> list[dict]:
    3007:def _whole(value: object) -> bool:
    3011:def read_hold(text: str) -> dict | None:
    146:# `- <stamp> decided by autopilot: D<n> (<kind>): <answer>`, pinned by a test that renders one.
    1183:    """The decided lines whose answer the build doesn't follow: a copy of `factory.py`'s
    1271:    line that raised it: a copy of `factory.py`'s `built_after_raise()` (456 R28), pinned."""
    2846:    """`machine_pool.py`'s `read_ticket()`: a ticket's fields, or None for one that won't read; one
    2878:    """`machine_pool.py`'s `step_weight()`: the slots a step of `kind` takes from a pool of
    2892:    """`machine_pool.py`'s `gate_turns()`: the one slot every gate on its fixed weight holds; a gate
    2898:    """`machine_pool.py`'s `slot_range()`: the slots a ticket of `kind` may lock."""
    2907:    """`machine_pool.py`'s `slot_pick()`: the slots of `left` a ticket of `kind` would take; a gate
    2925:    """`machine_pool.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits;
    2943:    """`machine_pool.py`'s `read_urgent()`: the changes marked urgent; none when it won't read."""
    3103:# The parts of memory wanted a reading may name (464 R4), as `machine_pool.py`'s `figures_of()`

### Call 13

Command:
    sed -n 2830,3045p scripts/run_records.py
Exit: 0
Output:
            not isinstance(data.get("change"), str)
            or not isinstance(data.get("step"), str)
            or data.get("kind") not in TICKET_KINDS
            or not _whole(data.get("weight"))
            or data["weight"] < 1
            or not isinstance(slots, list)
            or not all(_whole(k) for k in slots)
            or isinstance(data.get("since"), bool)
            or not isinstance(data.get("since"), int | float)
        ):
            return None
        cores = data.get("cores")
        if isinstance(cores, bool) or not isinstance(cores, int | float) or not 0 <= cores < 1e9:
            cores = None
        admitted = data.get("admitted")
        return {
            **{k: data[k] for k in ("change", "kind", "step", "weight", "slots", "since")},
            "admitted": admitted if admitted in ADMISSIONS else "weight",
            "cores": cores,
        }

### Call 14

Command:
    cat > /tmp/b495/fold10.py <<'EOF'
    import ast, pathlib, re
    NAMES = {"_whole","gate_turns","queue_order","read_hold","read_ticket","read_urgent","slot_pick","slot_range","step_weight","take_plan"}
    MP = pathlib.Path("plugins/factory/scripts/machine_pool.py")
    RR = pathlib.Path("scripts/run_records.py")
    src = MP.read_text(encoding="utf-8"); lines = src.splitlines(keepends=True)
    tree = ast.parse(src)
    docs, ranges = {}, []
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name in NAMES:
            d = n.body[0]
            if isinstance(d, ast.Expr) and isinstance(d.value, ast.Constant) and isinstance(d.value.value, str):
                text = "".join(lines[d.lineno - 1 : d.end_lineno])
                text = re.sub(r"Pure; `run_records\.py` defines the\s+same,\s+pinned by a test\.", "Pure.", text)
                text = re.sub(r"\s+`run_records\.py` defines the\s+same,\s+pinned by a test\.", "", text)
                assert "pinned" not in text, (n.name, text)
                docs[n.name] = text
            end = n.end_lineno
            while end < len(lines) and lines[end].strip() == "":
                end += 1
            ranges.append((n.lineno - 1, end))
    inside = lambda ln: any(a <= ln - 1 < b for a, b in ranges)
    edits = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in NAMES and not inside(node.lineno):
            edits.setdefault(node.lineno - 1, []).append((node.col_offset, node.end_col_offset, "factory.run_records." + node.id))
    for ln, es in edits.items():
        s = lines[ln]
        for a, b, r in sorted(es, reverse=True):
            s = s[:a] + r + s[b:]
        lines[ln] = s
    for a, b in sorted(ranges, reverse=True):
        del lines[a:b]
    MP.write_text("".join(lines), encoding="utf-8", newline="\n")
    print("rewrote", sum(len(v) for v in edits.values()), "reads; removed", len(ranges), "defs")
    rsrc = RR.read_text(encoding="utf-8"); rl = rsrc.splitlines(keepends=True)
    reps = []
    for n in ast.parse(rsrc).body:
        if isinstance(n, ast.FunctionDef) and n.name in docs:
            d = n.body[0]
            assert isinstance(d, ast.Expr) and isinstance(d.value, ast.Constant)
            reps.append((d.lineno - 1, d.end_lineno, docs[n.name]))
    for a, b, t in sorted(reps, reverse=True):
        rl[a:b] = [t]
    RR.write_text("".join(rl), encoding="utf-8", newline="\n")
    print("docstrings carried:", len(reps))
    EOF
    uv run --group dev python /tmp/b495/fold10.py
Exit: 0
Output:
    rewrote 10 reads; removed 10 defs
    docstrings carried: 9

### Call 15

Command:
    uv run --group dev ruff check plugins/factory/scripts/machine_pool.py scripts/run_records.py && uv run --group dev ruff format --check plugins/factory/scripts/machine_pool.py scripts/run_records.py
Exit: 1
Output:
    407 |     """The queue now, in order: every live ticket, the person's urgent marks, the clock."""
    408 |     try:
    409 |         urgent = factory.run_records.read_urgent((where / factory.run_records.URGENT_FILE).read_text(encoding="utf-8"))
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    410 |     except (OSError, UnicodeDecodeError):
    411 |         urgent = set()
        |

    E501 Line too long (101 > 100)
        --> scripts/run_records.py:2923:101
         |
    2921 |     the highest of its range; a gate the lowest free turn, none without one, and then the lowest
    2922 |     slots that are no turn before another gate's turn; an accept the same order, with no turn of
    2923 |     its own, and so a gate with `turn` False, admitted by fit, which takes no turn (370 R2). Pure;"""
         |                                                                                                     ^
    2924 |     if kind == "agent":
    2925 |         return [k for k in reversed(slot_range(kind, slots)) if k in left][:weight]
         |

    Found 2 errors.

### Call 16

Command:
    grep -n 'Pure;' scripts/run_records.py | head; sed -n 400,415p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    2923:    its own, and so a gate with `turn` False, admitted by fit, which takes no turn (370 R2). Pure;"""
                ticket = None
            if ticket is not None:
                out.append({**ticket, "token": <redacted>
        return out


    def gate_queue_at(where: Path, mine: str | None = None) -> list[dict]:
        """The queue now, in order: every live ticket, the person's urgent marks, the clock."""
        try:
            urgent = factory.run_records.read_urgent((where / factory.run_records.URGENT_FILE).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            urgent = set()
        return factory.run_records.queue_order(_live_tickets(where, mine), urgent, time.time())


    def _short_of_memory() -> bool:

### Call 17

Command:
    cat > /tmp/b495/reads10.py <<'EOF'
    import pathlib, re, sys
    NAMES = "_whole|gate_turns|queue_order|read_hold|read_ticket|read_urgent|slot_pick|slot_range|step_weight|take_plan"
    for p in sys.argv[1:]:
        path = pathlib.Path(p); t = path.read_text(encoding="utf-8")
        # factory.machine_pool.X -> factory.run_records.X ; bare machine_pool.X (in factory.py) -> run_records.X
        new = re.sub(rf"\bfactory\.machine_pool\.({NAMES})\b", r"factory.run_records.\1", t)
        new = re.sub(rf"(?<![\w.])machine_pool\.({NAMES})\b", r"run_records.\1", new)
        if new != t:
            path.write_text(new, encoding="utf-8", newline="\n")
            print(p, len(re.findall(rf"machine_pool\.({NAMES})\b", t)))
    EOF
    uv run --group dev python /tmp/b495/reads10.py plugins/factory/scripts/*.py tests/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py 3
    tests/test_factory_ui.py 2
    tests/test_gate_queue.py 7
    tests/test_hand_gate.py 5
    tests/test_machine.py 12

### Call 18

Command:
    grep -nE "machine_pool[\"']?, *[\"'](_whole|gate_turns|queue_order|read_hold|read_ticket|read_urgent|slot_pick|slot_range|step_weight|take_plan)[\"']" tests/*.py; grep -nE "\bmp\.(_whole|gate_turns|queue_order|read_hold|read_ticket|read_urgent|slot_pick|slot_range|step_weight|take_plan)\b" tests/*.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    sed -n 170,240p tests/test_machine.py; sed -n 250,262p tests/test_machine.py; sed -n 330,400p tests/test_machine.py; sed -n 1190,1200p tests/test_machine.py
Exit: 0
Output:
            assert got == mod.slot_pick("accept", slots, set(range(slots)), slots), kind
        # Only the turns free: it takes one of them rather than never start.
        assert mod.slot_pick("gate", 1, turns, slots, turn=False) == [min(turns)]


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory.machine_pool, RECORDS], ids=["factory", "records"])
    def test_a_fit_gate_never_takes_what_a_ticket_ahead_claims(mod) -> None:
        """370 R7: a fit gate behind a ticket that can take what it needs (a fixed gate with its turn
            assert '-n "${SDLC_CPUS' not in path.read_text(encoding="utf-8"), path.name


    # ---------------------------------------------------------------- 359: what a step publishes

    RECORDS = _load("run_records_machine", ROOT / "scripts" / "run_records.py")


    def _holds(root: Path) -> list[dict]:
        return [json.loads(p.read_text(encoding="utf-8"))
                for p in sorted(_common(root).glob(factory.run_records.HOLD_GLOB))]  # fmt: skip

### Call 20

Command:
    grep -n "machine_pool\|RECORDS = \|records = \|\bmod\b" tests/test_gate_queue.py | head -40; sed -n 1,12p tests/test_gate_queue.py; sed -n 138,170p tests/test_gate_queue.py
Exit: 0
Output:
        )


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory.machine_pool, records], ids=["factory", "records"])
    @pytest.mark.parametrize(("extra", "turn"), [
        (', "turn": false', False), (', "turn": true', True), (', "turn": "no"', True),
        (', "turn": 0', True), ("", True),
    ])  # fmt: skip
    def test_a_ticket_needs_a_turn_unless_it_says_false(mod, extra, turn) -> None:
        """370 R1: a ticket needs a gate's turn unless it holds the JSON boolean `false`: a missing
        field, an older writer's or the hand gate's, and any other value need one."""
        text = f'{{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1{extra}}}'
        assert mod.read_ticket(text)["turn"] is turn


    # ---------------------------------------------------------------- the factory's wait (R1, R4–R13)

    # A child that holds slot 0 through `gate_slot()`, says so, and holds it `argv[3]` seconds (or
    # until killed), stamping when it lets go into `argv[4]`.

### Call 21

Command:
    sed -n 76,137p tests/test_gate_queue.py
Exit: 0
Output:
        [
            '{"change": "008-x", "level": "land", "dependents": 2, "pid": 7, "since": 12.5}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 12}',
            '{"change": "008-x", "level": "urgent", "dependents": 0, "pid": 7, "since": 12}',
            '{"change": "008-x", "level": "normal", "dependents": -1, "pid": 7, "since": 12}',
            '{"change": "008-x", "level": "normal", "dependents": true, "pid": 7, "since": 12}',
            '{"change": 8, "level": "normal", "dependents": 0, "pid": 7, "since": 12}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"cause": "memory"}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"cause": "slots"}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, "cause": 3}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"turn": false}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"turn": true}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"turn": "no"}',
            "[1, 2]",

### Call 22

Command:
    cat > /tmp/b495/qtab.py <<'EOF'
    import ast, importlib.util, pathlib
    spec = importlib.util.spec_from_file_location("rr", "scripts/run_records.py"); rr = importlib.util.module_from_spec(spec); spec.loader.exec_module(rr)
    tree = ast.parse(pathlib.Path("tests/test_gate_queue.py").read_text())
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name == "test_the_queue_copies_are_the_factorys":
            texts = ast.literal_eval(n.decorator_list[1].args[1])
            for t in texts:
                print(rr.read_ticket(t) is not None, rr.read_urgent(t), repr(t)[:60])
    EOF
    uv run --group dev python /tmp/b495/qtab.py
Exit: 0
Output:
    True set() '{"change": "008-x", "level": "land", "dependents": 2, "pid"
    True set() '{"change": "008-x", "level": "normal", "dependents": 0, "pi
    False set() '{"change": "008-x", "level": "urgent", "dependents": 0, "pi
    False set() '{"change": "008-x", "level": "normal", "dependents": -1, "p
    False set() '{"change": "008-x", "level": "normal", "dependents": true,
    False set() '{"change": 8, "level": "normal", "dependents": 0, "pid": 7,
    False set() '{"change": "008-x", "level": "normal", "dependents": 0, "pi
    True set() '{"change": "008-x", "level": "normal", "dependents": 0, "pi
    True set() '{"change": "008-x", "level": "normal", "dependents": 0, "pi
    True set() '{"change": "008-x", "level": "normal", "dependents": 0, "pi
    True set() '{"change": "008-x", "level": "normal", "dependents": 0, "pi
    True set() '{"change": "008-x", "level": "normal", "dependents": 0, "pi
    True set() '{"change": "008-x", "level": "normal", "dependents": 0, "pi
    False set() '[1, 2]'
    False set() 'not json'
    False set() ''

### Call 23

Command:
    cat > /tmp/b495/qedit.py <<'EOF'
    import pathlib
    p = pathlib.Path("tests/test_gate_queue.py"); lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
    # lines 116..151 (1-based) are the decorator through the body
    start, end = 115, 151
    block = lines[start:end]
    text = "".join(block)
    old_items = text[text.index("[\n") + 2 : text.index("    ],\n)")]
    # group the item lines into whole items: an item ends with "'," or '",' at line end
    items, cur = [], []
    for ln in old_items.splitlines(keepends=True):
        cur.append(ln)
        if ln.rstrip().endswith(","):
            items.append(cur); cur = []
    assert not cur and len(items) == 16, len(items)
    reads = [True, True, False, False, False, False, False, True, True, True, True, True, True, False, False, False]
    out = ['@pytest.mark.parametrize(\n', '    ("text", "reads"),\n', '    [\n']
    for it, r in zip(items, reads, strict=True):
        body = "".join(it).rstrip().rstrip(",")
        first, *rest = body.split("\n")
        if rest:
            out.append(f"        (\n            {first.strip()}\n")
            for x in rest:
                out.append(f"            {x.strip()},\n" if x is rest[-1] else f"            {x.strip()}\n")
            out.append(f"            {r},\n        ),\n")
        else:
            out.append(f"        ({first.strip()}, {r}),\n")
    out += [
        "    ],\n)\n",
        "def test_a_ticket_reads_only_when_every_field_holds(text: str, reads: bool) -> None:\n",
        '    """R14: a ticket reads only with each field as R1 has it, and no ticket is an urgent mark;\n',
        "    the urgent marks are the keys of `changes`, and `queue_order()` on R2's table is its order.\n",
        "    One reader, `run_records.py`'s, for the factory and core alike (495).\"\"\"\n",
        "    assert (records.read_ticket(text) is not None) is reads\n",
        "    assert records.read_urgent(text) == set()\n",
        "    urgent = '{\"changes\": {\"008-x\": \"2026-12-07T10:00:00Z\", \"9\": \"x\"}}'\n",
        '    assert records.read_urgent(urgent) == {"008-x", "9"}\n',
        '    assert [t["token"] for t in records.queue_order(TABLE, URGENT, NOW)] == ORDER\n',
    ]
    lines[start:end] = out
    p.write_text("".join(lines), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/b495/qedit.py && sed -n 112,175p tests/test_gate_queue.py
Exit: 0
Output:
    )
    def test_a_ticket_reads_only_when_every_field_holds(text: str, reads: bool) -> None:
        """R14: a ticket reads only with each field as R1 has it, and no ticket is an urgent mark;
        the urgent marks are the keys of `changes`, and `queue_order()` on R2's table is its order.
        One reader, `run_records.py`'s, for the factory and core alike (495)."""
        assert (records.read_ticket(text) is not None) is reads
        assert records.read_urgent(text) == set()
        urgent = '{"changes": {"008-x": "2026-12-07T10:00:00Z", "9": "x"}}'
        assert records.read_urgent(urgent) == {"008-x", "9"}
        assert [t["token"] for t in records.queue_order(TABLE, URGENT, NOW)] == ORDER


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory.machine_pool, records], ids=["factory", "records"])
    @pytest.mark.parametrize(("extra", "turn"), [
        (', "turn": false', False), (', "turn": true', True), (', "turn": "no"', True),
        (', "turn": 0', True), ("", True),
    ])  # fmt: skip
    def test_a_ticket_needs_a_turn_unless_it_says_false(mod, extra, turn) -> None:
        """370 R1: a ticket needs a gate's turn unless it holds the JSON boolean `false`: a missing

### Call 24

Command:
    cat > /tmp/b495/unmod.py <<'EOF'
    import ast, pathlib, re, sys
    for p, var in (("tests/test_machine.py", "RECORDS"), ("tests/test_gate_queue.py", "records")):
        path = pathlib.Path(p); src = path.read_text(encoding="utf-8"); lines = src.splitlines(keepends=True)
        tree = ast.parse(src)
        drop, edits = set(), []
        for n in tree.body:
            if not isinstance(n, ast.FunctionDef): continue
            decs = [d for d in n.decorator_list if "machine_pool" in ast.unparse(d) and "'mod'" in ast.unparse(d)]
            if not decs: continue
            for d in decs:
                assert d.lineno == d.end_lineno
                drop.add(d.lineno - 1)
            for node in ast.walk(n):
                if isinstance(node, ast.Name) and node.id == "mod":
                    edits.append((node.lineno - 1, node.col_offset, node.end_col_offset, var))
            # the parameter
            a = [x for x in n.args.args if x.arg == "mod"][0]
            edits.append((a.lineno - 1, a.col_offset, a.end_col_offset, None))
        by = {}
        for e in edits: by.setdefault(e[0], []).append(e)
        for ln, es in by.items():
            s = lines[ln]
            for _, a, b, r in sorted(es, key=lambda e: -e[1]):
                if r is None:
                    # remove "mod" and a following ", " or a preceding ", "
                    if s[b:b+2] == ", ": s = s[:a] + s[b+2:]
                    elif s[a-2:a] == ", ": s = s[:a-2] + s[b:]
                    else: s = s[:a] + s[b:]
                else:
                    s = s[:a] + r + s[b:]
            lines[ln] = s
        for ln in sorted(drop, reverse=True): del lines[ln]
        path.write_text("".join(lines), encoding="utf-8", newline="\n")
        print(p, "dropped", len(drop))
    EOF
    uv run --group dev python /tmp/b495/unmod.py && grep -n "\bmod\b\|machine_pool, RECORDS\|machine_pool, records" tests/test_machine.py tests/test_gate_queue.py
Exit: 0
Output:
    tests/test_machine.py dropped 11
    tests/test_gate_queue.py dropped 4
    tests/test_machine.py:39:    mod = importlib.util.module_from_spec(spec)
    tests/test_machine.py:40:    spec.loader.exec_module(mod)
    tests/test_machine.py:41:    return mod
    tests/test_machine.py:183:    for mod in (factory.machine_pool, RECORDS):
    tests/test_machine.py:185:            assert "gate_jobs" not in inspect.signature(getattr(mod, name)).parameters, name
    tests/test_machine.py:1534:    mod = types.ModuleType("resource")
    tests/test_machine.py:1535:    mod.RUSAGE_CHILDREN = -1
    tests/test_machine.py:1544:    mod.getrusage = getrusage
    tests/test_machine.py:1545:    monkeypatch.setitem(sys.modules, "resource", mod)
    tests/test_machine.py:3620:    for mod in (factory.machine_pool, RECORDS):
    tests/test_machine.py:3621:        got = mod.read_hold(json.dumps(old))
    tests/test_machine.py:3623:        odd = mod.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))
    tests/test_gate_queue.py:39:    mod = importlib.util.module_from_spec(spec)
    tests/test_gate_queue.py:40:    spec.loader.exec_module(mod)
    tests/test_gate_queue.py:41:    return mod

### Call 25

Command:
    sed -n 3605,3635p tests/test_machine.py
Exit: 0
Output:
        assert (fit["admitted"], fit["cores"], fit["weight"]) == ("fit", 3.0, 3), fit
        assert (by_weight["admitted"], by_weight["cores"]) == ("weight", 1), by_weight
        if factory.machine_pool._children_usage() is not None:  # no accounting writes no row (360 R5)
            assert [r["admitted"] for r in _use_rows(record)] == ["fit", "weight"]
        old = {"change": "009-old", "kind": "gate", "step": "gate", "weight": 4, "slots": [0, 1, 2, 3],
               "since": 1.0}  # fmt: skip
        for mod in (factory.machine_pool, RECORDS):
            got = mod.read_hold(json.dumps(old))
            assert (got["admitted"], got["cores"]) == ("weight", None), got
            odd = mod.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))
            assert (odd["admitted"], odd["cores"]) == ("weight", None), odd
        where = _common(root)
        (where / factory.run_records.HOLD_NAME.format("1-old")).write_text(json.dumps(old))
        fd = os.open(where / factory.run_records.HOLD_LOCK.format("1-old"), os.O_RDWR | os.O_CREAT)
        try:
            assert factory._try_lock(fd)
            # 10 cores times 4 of 10 slots: 4.0, over a load of 1.0.
            assert factory.machine_pool._cpu_busy(where, {"load": 1.0, "stalled": False}, 10) == 4.0
        finally:
            os.close(fd)

### Call 26

Command:
    sed -n 722,740p tests/test_hand_gate.py; sed -n 1528,1540p tests/test_hand_gate.py; sed -n 1592,1640p tests/test_hand_gate.py
Exit: 0
Output:
        )
        sdlc._slot_unlock(fd)
        os.close(fd)
        factory.machine_pool._clear_dead_holds(common)
        assert not list(common.glob("sdlc-factory-gate-hold-*")), "a dead hold stayed"
        ticket, ticket_fd = sdlc._take_ticket(common, NAME, 2, 3)
        try:
            before = json.loads(
                (common / factory.run_records.TICKET_NAME.format(ticket)).read_text("utf-8")
            )
            for cause in factory.run_records.TICKET_CAUSES:
                sdlc._note_cause(common, ticket, cause)
                text = (common / factory.run_records.TICKET_NAME.format(ticket)).read_text(
                    encoding="utf-8"
                )
                assert factory.run_records.read_ticket(text)["cause"] == cause
                assert json.loads(text) == {**before, "cause": cause}
        finally:
            sdlc._drop_ticket(common, ticket, ticket_fd)
        assert not list(common.glob(".sdlc-factory-tmp-*")), "a temp file stayed"

### Call 27

Command:
    grep -rnE "(machine_pool|machine pool|the pool)[^\n]{0,80}(cop(y|ies)|pinned)|(cop(y|ies)|pinned)[^\n]{0,80}(machine_pool|step_weight|queue_order|take_plan|slot_pick|slot_range|gate_turns|read_hold|read_ticket|read_urgent)" scripts plugins tests docs AGENTS.md README.md --include='*.py' --include='*.md' | grep -v tests/fixtures
Exit: 0
Output:
    (Bash completed with no output)

### Call 28

Command:
    grep -rnE "\b(step_weight|queue_order|take_plan|slot_pick|slot_range|gate_turns|read_hold|read_ticket|read_urgent)\b" AGENTS.md docs plugins/factory/README.md README.md scripts/sdlc.py scripts/board.py; grep -n "copies\|copy" tests/test_gate_queue.py | head; grep -n "machine_pool" scripts/run_records.py scripts/sdlc.py | head -20
Exit: 0
Output:
    scripts/sdlc.py:4433:    urgent = run_records.read_urgent(text)
    scripts/sdlc.py:4434:    return run_records.queue_order(_queue_tickets(common, mine, clear), urgent, time.time())
    scripts/sdlc.py:4534:            hold = records.read_hold(path.read_text(encoding="utf-8"))
    scripts/sdlc.py:4640:    """`machine_pool.py`'s `_take_place()`: the slots `run_records.take_plan()` gives ticket
    scripts/sdlc.py:4643:    plan = run_records.take_plan(queue, mine, set(free), machine["slots"])
    scripts/sdlc.py:4658:    only when `run_records.take_plan()` gives them, its ticket gone once it holds them and on
    scripts/sdlc.py:4699:            mine = run_records.slot_pick("gate", need, set(free), slots)
    2:given in (`queue_order()`), the person's `urgent`, and core's copies for the hand gate, `status`
    1296:    """366 R13: a ticket waiting on the cores reads `cpu` in both copies, and `status` says
    scripts/run_records.py:3131:# The parts of memory wanted a reading may name (464 R4), as `machine_pool.py`'s `figures_of()`
    scripts/sdlc.py:4006:    """`machine_pool.py`'s `usable_cores()`: `process_cpu_count()` where Python has it, else the
    scripts/sdlc.py:4016:    """`machine_pool.py`'s `machine_share()`: the usable cores times `weight` over `slots`, never
    scripts/sdlc.py:4128:    `machine_pool.py`'s `_machine()` reads it (355 R14): `slots`, `[machine] slots` else the usable
    scripts/sdlc.py:4382:    """`machine_pool.py`'s `_drop_pair()`: a ticket's or a hold's `content` first, then its
    scripts/sdlc.py:4398:    """`machine_pool.py`'s `_drop_ticket()`: the ticket's content first, then its lock let go
    scripts/sdlc.py:4581:    """`machine_pool.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,
    scripts/sdlc.py:4602:    """`machine_pool.py`'s `_note_cause()`: rewrite ticket `token` with why it waits (`slots` or
    scripts/sdlc.py:4615:    """`machine_pool.py`'s `_take_hold()`: keep `hold` beside the hand gate's slots (374 R14), in
    scripts/sdlc.py:4640:    """`machine_pool.py`'s `_take_place()`: the slots `run_records.take_plan()` gives ticket
    scripts/sdlc.py:4655:    block, as `machine_pool.py`'s `machine_slots()` does for a gate, and yield the first slot held

### Call 29

Command:
    sed -n 3984,3995p scripts/sdlc.py; sed -n 1,6p tests/test_gate_queue.py; sed -n 1290,1300p tests/test_gate_queue.py; sed -n 448,460p AGENTS.md
Exit: 0
Output:
    def test_status_names_a_cpu_wait(tmp_path, capsys, monkeypatch) -> None:
        """366 R13: a ticket waiting on the cores reads `cpu` in both copies, and `status` says
        `cores busy`."""
        assert "cpu" in factory.run_records.TICKET_CAUSES and "cpu" in records.TICKET_CAUSES
        root = _change(tmp_path)
        where = _common(root)
    `accept`, or an agent's each Bash call, per command by default, through the
    `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and `command-run`, a call's own
    timeout raised by its wait by a `PreToolUse` hook, `command-timeout`, the session whole wherever
    that can't be relied on, `command_slots()`, 363, 374) holds
    its measured fit weight, capped by its plugin-defined weight and falling back to that weight with
    no history or CPU reading (`sdlc-factory-machine-history.jsonl`, `measured_cores()`, 366), of the
    base branch's `[machine] slots` (`step_weight()`, `machine_slots()`), locks in the git common dir,
    never `sdlc.lock`, given in the gate queue's order (`queue_order()`: landings, then urgent, then
    dependents and the longest wait; `take_plan()`), and is told its share in `SDLC_CPUS`; a gate,
    build or accept
    record is read as a verdict only while the records ledger in the git common dir vouches for it
    (`vouched()`, `RECORDS_LEDGER`), which its writer
    appends to before it writes, so a record written in a worktree is never one; its WAIT approves

### Call 30

Command:
    uv run --group dev ruff format tests/test_gate_queue.py tests/test_machine.py tests/test_hand_gate.py tests/test_modules.py tests/test_factory_ui.py plugins/factory/scripts/machine_pool.py plugins/factory/scripts/factory.py scripts/run_records.py scripts/sdlc.py && uv run --group dev ruff check .
Exit: 1
Output:
    2 files reformatted, 7 files left unchanged
    E501 Line too long (104 > 100)
       --> tests/test_gate_queue.py:138:101
        |
    136 |         ),
    137 |         (
    138 |             '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, "cause": 3}',
        |                                                                                                     ^^^^
    139 |             True,
    140 |         ),
        |

    Found 1 error.

### Call 31

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    465 files already formatted

### Call 32

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_gate_queue.py tests/test_machine.py tests/test_hand_gate.py tests/test_factory_ui.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 27%]
    ........................................................................ [ 36%]
    ........................................................................ [ 45%]
    ........................................................................ [ 54%]
    ........................................................................ [ 64%]
    ........................................................................ [ 73%]
    ........................................................................ [ 82%]
    ........................................................................ [ 91%]
    ..................................................................       [100%]
    786 passed in 198.17s (0:03:18)

### Call 33

Command:
    uv run --group dev pytest -q -n 1 tests/test_gate_queue.py -k "reads_only_when_every_field_holds"
Exit: 1
Output:
                    True,
                ),
                ("[1, 2]", False),
                ("not json", False),
                ("", False),
            ],
        )
        def test_a_ticket_reads_only_when_every_field_holds(text: str, reads: bool) -> None:
            """R14: a ticket reads only with each field as R1 has it, and no ticket is an urgent mark;
            the urgent marks are the keys of `changes`, and `queue_order()` on R2's table is its order.
            One reader, `run_records.py`'s, for the factory and core alike (495)."""
    >       assert (records.read_ticket(text) is not None) is reads
    E       assert ({'change': '008-x', 'level': 'urgent', 'dependents': 0, 'pid': 7, ...} is not None) is False
    E        +  where {'change': '008-x', 'level': 'urgent', 'dependents': 0, 'pid': 7, ...} = <function read_ticket at 0x1099acfe0>('{"change": "008-x", "level": "urgent", "dependents": 0, "pid": 7, "since": 12}')
    E        +    where <function read_ticket at 0x1099acfe0> = records.read_ticket

    tests/test_gate_queue.py:166: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_a_ticket_reads_only_when_every_field_holds[{"change": "008-x", "level": "urgent", "dependents": 0, "pid": 7, "since": 12}-False]
    1 failed, 15 passed in 0.34s

### Call 34

Command:
    uv run --group dev pytest -q -n 1 tests/test_gate_queue.py tests/test_modules.py -k "reads_only_when_every_field_holds or defined_twice or bound_record_name"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...................                                                      [100%]
    19 passed in 2.16s

### Call 35

Command:
    grep -n "^## \|^### " .sdlc/work/495-one-record-reader/plan.md
Exit: 0
Output:
    15:## Files to change
    69:## Work order
    83:### Where the build went past this plan
    107:## Tests
    119:## Rollback

### Call 36

Command:
    ! grep -rnE "run_records[^\n]*(keeps a copy|keeps copies|copies)" plugins/factory/scripts --include='*.py'
Exit: 0
Output:
    (Bash completed with no output)

### Call 37

Command:
    ! grep -rn factory_records scripts plugins tests docs AGENTS.md README.md --include='*.py' --include='*.md' --exclude-dir=fixtures --exclude-dir=__pycache__
Exit: 0
Output:
    (Bash completed with no output)

### Call 38

Command:
    ! grep -rnE "test_every_shared_name_is_the_factorys|test_the_park_records_names_stay_pinned|test_the_hold_records_names_stay_pinned|test_the_stall_records_names_stay_pinned|test_the_machine_records_names_stay_pinned|test_the_ready_wait_records_names_stay_pinned|test_the_weight_copies_are_the_factorys|test_the_queue_copies_are_the_factorys" tests
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 495
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/495-one-record-reader/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 40

Command:
    grep -n "R2\|R1 (person\|^- \[" .sdlc/work/495-one-record-reader/decisions.md | head -20
Exit: 0
Output:
    3:- [x] R1 (person, patch): rename factory_records.py to run_records.py in plugins/factory/scripts/machine_pool.py, which 491 added after this change was built: the landing gate failed on test_the_machine_pool_docstring_holds_the_rules
    4:- [x] R2 (person, patch): Fold machine_pool.py's ten copies of what run_records.py defines (`_whole`, `gate_turns`, `queue_order`, `read_hold`, `read_ticket`, `read_urgent`, `slot_pick`, `slot_range`, `step_weight`, `take_plan`) into run_

