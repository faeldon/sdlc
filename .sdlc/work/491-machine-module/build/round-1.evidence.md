# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 909dc5f6-e2bb-470e-a02d-ad2772d4d1cb
Task: build

### Call 1

Command:
    ls .sdlc/work/491-machine-module && cat .sdlc/work/491-machine-module/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    491-machine-module: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/491-machine-module
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md

### Call 3

Command:
    wc -l plugins/factory/scripts/*.py tests/test_modules.py && grep -n "_load_holding\|_load_parking\|^class _Names\|^holding = \|^parking = \|_memo_commands" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
       15611 plugins/factory/scripts/factory.py
         886 plugins/factory/scripts/holding.py
        5737 plugins/factory/scripts/landing.py
         446 plugins/factory/scripts/parking.py
         670 plugins/factory/scripts/run_state.py
        2756 tests/test_modules.py
       29736 total
    141:class _Names:
    682:    `factory.py`'s as a decorator and each loaded module's by `_memo_commands()` as it is bound,
    697:def _memo_commands(mod) -> None:
    706:_memo_commands(evidence)  # loaded before `memo_call` was defined
    15393:    _memo_commands(mod)
    15410:    _memo_commands(mod)
    15417:def _load_parking():
    15428:    _memo_commands(mod)
    15432:parking = _load_parking()
    15435:def _load_holding():
    15446:    _memo_commands(mod)
    15450:holding = _load_holding()
    15463:    _memo_commands(mod)

### Call 4

Command:
    sed -n 130,175p plugins/factory/scripts/factory.py; echo ----; sed -n 670,715p plugins/factory/scripts/factory.py; echo ----; sed -n 15370,15480p plugins/factory/scripts/factory.py
Exit: 0
Output:
        spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        _memo_commands(mod)
        return mod


    autopilot = _load_autopilot()


    @command(
        "autopilot",
        "run the factory from seed to landing, unattended, within bounds",
        exclusive(
            arg("--preview", dest="mode", action="store_const", const="preview"),
            arg("--begin", dest="mode", action="store_const", const="begin"),
            arg("--run", dest="mode", action="store_const", const="run"),
            arg("--cancel", dest="mode", action="store_const", const="cancel"),
            arg("--summary", dest="mode", action="store_const", const="summary"),
            required=True,
        ),

### Call 5

Command:
    sed -n 1,80p plugins/factory/scripts/holding.py | head -120; grep -n "^factory\|^import\|^from" plugins/factory/scripts/holding.py
Exit: 0
Output:
        elif o["named"]:
            kind = f"names {factory._listed(o['named'])}, untouched"
        else:
            kind = "mentioned only"
        sensitive = "; sensitive" if o["sensitive"] else ""
        return f"{o['path']} +{o['added']} -{o['removed']} of {o['lines']} lines, {kind}{sensitive}"


    def wait_text(w: dict) -> str:
        """A wait as the question and preview show it (302 R7): its `why`, then each shared path's
        measure, `+<added> -<removed> of <lines> lines` and whether it is the same code, layout only,
        mentioned only or names symbols the open change leaves untouched, `; sensitive` where the base
        branch's `[review] sensitive` names it; `why` alone with no `overlap`."""
        if not w.get("overlap"):
    49:from __future__ import annotations
    51:import keyword
    52:import re
    53:import time
    54:from pathlib import Path
    56:factory = None

### Call 6

Command:
    grep -n "HOLD_NAMES\|HOLD_STAYS\|HOLD_PY\|PARK_\|PAIRS\|^def test_\|holding" tests/test_modules.py | head -150
Exit: 0
Output:
    2435:def test_the_held_record_is_one_name(tmp_path, text) -> None:
    2441:    assert records.held(tmp_path) is None and factory.holding.held(tmp_path) is None
    2444:    assert records.held(tmp_path) == factory.holding.held(tmp_path)
    2446:    assert records.held_approves(tmp_path) == factory.holding.held_approves(tmp_path)
    2448:    assert factory.holding.held_approves(tmp_path) == want, text
    2453:def test_held_since_reads_as_the_hold_does(tmp_path, text) -> None:
    2454:    """455 R8: core's `held_since()` reads `runs/held.md`'s `SINCE:` as `holding.held_record()`
    2461:    theirs = factory.holding.held_record(tmp_path)
    2466:def test_held_step_names_an_approved_run() -> None:
    2520:def test_core_and_factory_agree_on_what_waits(tmp_path) -> None:
    2528:    theirs = [i for i, state, _ in factory.holding.dep_states(root, "main", ids,
    2539:def test_a_stray_byte_in_the_ledger_reads_past_it(tmp_path) -> None:
    2540:    """315: a ledger holding a byte UTF-8 can't decode (a `—` saved as cp1252's 0x97) reads as
    2559:def test_factory_records_reads_file_or_empty_through_one_helper() -> None:
    2607:def test_decide_waits_are_the_gaps_before_an_answered_run() -> None:
    2632:def test_round_gates_count_only_rounds_up_to_ready() -> None:
    2667:def test_unbuilt_copies_agree_on_a_look_fix(tmp_path, capsys) -> None:
    2683:def test_core_reads_a_slow_gate_step_as_the_factory_does(tmp_path, capsys) -> None:
    2700:def test_answer_tasks_are_the_factorys() -> None:
    2708:def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:

### Call 7

Command:
    sed -n 1,60p tests/test_modules.py; echo -----; sed -n 230,460p tests/test_modules.py
Exit: 0
Output:
            pytest.param(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES, id="run_state"),
            pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
            pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
            pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
            pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
        ],
    )
    def test_the_named_code_lives_in_its_module(script: Path, module: Path, names: set[str]) -> None:
        """R1, R2: each named entry is defined in the module and not in the script, so the module's
        path in `[review] sensitive` names the code."""
        assert module.exists(), f"{module.name} is missing"
        in_script = names & _defined(_tree(script))
        missing = names - _defined(_tree(module))
        assert not in_script, f"{script.name} still defines {sorted(in_script)}"
        assert not missing, f"{module.name} lacks {sorted(missing)}"


    def test_close_push_and_the_lock_live_in_closing() -> None:
        """R1, by its own name."""
        test_the_named_code_lives_in_its_module(SDLC_PY, CLOSING_PY, CLOSING_NAMES)

### Call 8

Command:
    sed -n 620,900p tests/test_modules.py
Exit: 0
Output:
        script's names."""
        source = module.read_text(encoding="utf-8")
        tree = ast.parse(source)
        assert "# /// script" not in source
        assert "__file__" not in _named(tree)
        assert "__name__" not in _named(tree)
        early = sorted(
            f"line {node.lineno}: {binding}.{node.attr}"
            for node in _at_load(tree)
            if isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id == binding
        )
        assert not early, f"{module.name} reads {binding} while loading: {early}"


    def test_close_keys_are_config_keys() -> None:
        """452 R5: each close key `landing.py` compares is a key `sdlc.py` reads, under the same
        section, so a rename or a typo fails here rather than naming nothing. D2: `release.remote`,
        where close's push goes, is one, last."""

### Call 9

Command:
    mkdir -p /tmp/b491 && cat > /tmp/b491/names.py <<'EOF'
    MOVE = """_machine machine_of step_weight
    read_ticket read_urgent queue_order gate_turns slot_range slot_pick take_plan gate_dependents _take_ticket _drop_ticket _drop_pair _live_tickets gate_queue_at _take_place _slots_text _use_text _place_line machine_slots
    _whole read_hold _note_cause _note_ticket _take_hold _clear_dead_holds _append_wait _children_usage _use_start _use_end _append_history _history_rows
    usable_cores machine_share held_weight _row_cores measured_cores fit_weight _read_cpu _cpu_busy _waiting_cores
    _read_memory _short_of_memory pressure_of memory_pressure figures_of memory_figures processes_of memory_split outside_pressure process_list _factory_roots cpu_of cpu_reading""".split()
    EOF
    cd /tmp/b491 && python3 -c "
    from names import MOVE; print(len(MOVE), len(set(MOVE)))
    import ast
    src=open('<path-to-clone>/.claude/worktrees/491-machine-module/plugins/factory/scripts/factory.py').read()
    t=ast.parse(src)
    top={}
    for n in t.body:
        if isinstance(n,(ast.FunctionDef,ast.ClassDef)): top[n.name]=n
    for m in MOVE:
        n=top.get(m)
        print(m, n and (n.lineno, n.end_lineno, [ast.unparse(d) for d in n.decorator_list]))
    "
Exit: 0
Output:
    _row_cores (7578, 7593, [])
    measured_cores (7596, 7611, [])
    fit_weight (7614, 7619, [])
    _read_cpu (7463, 7477, [])
    _cpu_busy (7480, 7504, [])
    _waiting_cores (7507, 7522, [])
    _read_memory (6800, 6837, [])
    _short_of_memory (7174, 7182, [])
    pressure_of (7639, 7667, [])
    memory_pressure (7670, 7708, [])
    figures_of (7725, 7778, [])
    memory_figures (7781, 7821, [])
    processes_of (7832, 7847, [])
    memory_split (7850, 7869, [])
    outside_pressure (7872, 7886, [])
    process_list (7889, 7904, [])
    _factory_roots (7907, 7928, [])
    cpu_of (7943, 7953, [])
    cpu_reading (7956, 7979, [])
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/491-machine-module

### Call 10

Command:
    cd plugins/factory/scripts && for f in landing autopilot parking holding run_state evidence; do echo "== $f"; grep -noE "factory\.(_machine|machine_of|step_weight|read_ticket|read_urgent|queue_order|gate_turns|slot_range|slot_pick|take_plan|gate_dependents|_take_ticket|_drop_ticket|_drop_pair|_live_tickets|gate_queue_at|_take_place|_slots_text|_use_text|_place_line|machine_slots|_whole|read_hold|_note_cause|_note_ticket|_take_hold|_clear_dead_holds|_append_wait|_children_usage|_use_start|_use_end|_append_history|_history_rows|usable_cores|machine_share|held_weight|_row_cores|measured_cores|fit_weight|_read_cpu|_cpu_busy|_waiting_cores|_read_memory|_short_of_memory|pressure_of|memory_pressure|figures_of|memory_figures|processes_of|memory_split|outside_pressure|process_list|_factory_roots|cpu_of|cpu_reading)\b" $f.py; done
Exit: 1
Output:
    == landing
    2116:factory.machine_slots
    == autopilot
    == parking
    == holding
    == run_state
    == evidence

### Call 11

Command:
    cat > /tmp/b491/analyse.py <<'EOF'
    import ast, symtable, sys, builtins
    sys.path.insert(0, '/tmp/b491')
    from names import MOVE
    P='<path-to-clone>/.claude/worktrees/491-machine-module/plugins/factory/scripts/factory.py'
    src=open(P).read()
    t=ast.parse(src)
    imported=set()
    for n in t.body:
        if isinstance(n,(ast.Import,ast.ImportFrom)):
            for a in n.names: imported.add((a.asname or a.name).split('.')[0])
    st=symtable.symtable(src,P,'exec')
    tops={c.get_name():c for c in st.get_children()}
    def globals_of(tab):
        out=set(); glob_decl=set()
        for s in tab.get_symbols():
            if s.is_global() and (s.is_referenced() or s.is_assigned()):
                out.add(s.get_name())
            if s.is_declared_global(): glob_decl.add(s.get_name())
        for c in tab.get_children():
            o,g=globals_of(c); out|=o; glob_decl|=g
        return out,glob_decl
    B=set(dir(builtins))
    shared=set(); imps=set(); decl={}
    for m in MOVE:
        g,d=globals_of(tops[m])
        if d: decl[m]=d
        for x in g:
            if x in MOVE or x in B: continue
            (imps if x in imported else shared).add(x)
    print('imports used:',sorted(imps))
    print('shared:',sorted(shared))
    print('global decl:',decl)
    # defaults referencing globals
    for n in t.body:
        if isinstance(n,ast.FunctionDef) and n.name in MOVE:
            for d in n.args.defaults+[k for k in n.args.kw_defaults if k]:
                print('default',n.name,ast.unparse(d))
    # staying code calling moved
    callers={}
    for n in t.body:
        nm=getattr(n,'name',None)
        if nm in MOVE: continue
        used={x.id for x in ast.walk(n) if isinstance(x,ast.Name)} & set(MOVE)
        if used: callers[nm or f'<stmt line {n.lineno}>']=sorted(used)
    for k,v in callers.items(): print('caller',k,v)
    EOF
    python3 /tmp/b491/analyse.py
Exit: 0
Output:
    default _use_end None
    default _live_tickets None
    default gate_queue_at None
    default machine_slots 'gate'
    default machine_slots 'normal'
    default machine_slots 0
    default machine_slots None
    default machine_slots None
    default machine_slots None
    caller _load_config ['_machine']
    caller cmd_check ['held_weight', 'machine_share', 'machine_slots']
    caller _gate_step ['machine_share', 'machine_slots']
    caller _claude ['machine_share']
    caller agent_hold ['machine_slots', 'step_weight']
    caller _agent_reading ['_read_memory']
    caller command_hold ['machine_slots']
    caller cmd_command_run ['machine_share', 'outside_pressure', 'step_weight']
    caller cmd_agent ['machine_slots', 'outside_pressure']
    caller cmd_accept ['machine_slots']
    caller accept_share ['machine_share', 'step_weight']

### Call 12

Command:
    grep -n "def test_the_machine_copies_are_the_factorys\|def test_the_memory_copies\|def test_the_share_copies\|def test_the_hold_copies" -A25 tests/test_hand_gate.py | head -120
Exit: 0
Output:
    1608-    with factory.machine_slots(repo, factory.machine_of(4), "009-other", "gate"):
    1609-        [path] = common.glob(factory.HOLD_GLOB)
    1610-        theirs = json.loads(path.read_text(encoding="utf-8"))
    1611-    with sdlc._hand_slot(repo, HAND_FOUR, NAME, 60):
    1612-        [path] = common.glob(factory.HOLD_GLOB)
    1613-        hold = json.loads(path.read_text(encoding="utf-8"))
    1614-    assert set(hold) == set(theirs), "the hand gate's hold has the factory's fields"
    1615-    token, fd = sdlc._take_hold(common, hold)
    1616-    assert token is not None
    1617-    read = factory.read_hold((common / factory.HOLD_NAME.format(token)).read_text("utf-8"))
    1618-    assert read == sdlc.factory_records.read_hold(json.dumps(hold)) and read["weight"] == 3
    1619-    assert (read["kind"], read["step"], read["admitted"]) == ("gate", "gate", "weight")
    1620-    factory._clear_dead_holds(common)
    1621-    assert (common / factory.HOLD_NAME.format(token)).exists(), "a live hold was cleared"
    1622-    sdlc._slot_unlock(fd)
    1623-    os.close(fd)
    1624-    factory._clear_dead_holds(common)
    1625-    assert not list(common.glob("sdlc-factory-gate-hold-*")), "a dead hold stayed"
    1626-    ticket, ticket_fd = sdlc._take_ticket(common, NAME, 2, 3)
    1627-    try:

### Call 13

Command:
    sed -n 7670,7710p plugins/factory/scripts/factory.py; grep -n "^def memory_pressure" -A40 scripts/sdlc.py | head -45
Exit: 0
Output:
    4089-            import ctypes
    4090-
    4091-            class Status(ctypes.Structure):
    4092-                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong)] + [
    4093-                    (name, ctypes.c_ulonglong) for name in (
    4094-                        "ullTotalPhys", "ullAvailPhys", "ullTotalPageFile", "ullAvailPageFile",
    4095-                        "ullTotalVirtual", "ullAvailVirtual", "ullAvailExtendedVirtual",
    4096-                    )
    4097-                ]  # fmt: skip
    4098-
    4099-            status = Status()
    4100-            status.dwLength = ctypes.sizeof(Status)
    4101-            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
    4102-                return None
    4103-            return pressure_of("win32", str(status.dwMemoryLoad))
    4104-    except Exception:  # any failure to read is no reading, never a failed gate
    4105-        return None
    4106-    return None
    4107-
    4108-

### Call 14

Command:
    grep -n "def test_the_weight_copies_are_the_factorys\|def test_no_slot_function_takes_gate_jobs" -A30 tests/test_machine.py; grep -n "def test_the_queue_copies_are_the_factorys" -A30 tests/test_gate_queue.py
Exit: 0
Output:
    152-
    153-
    154-@pytest.mark.portable
    155-@pytest.mark.parametrize("mod", [factory, records], ids=["factory", "records"])
    156-@pytest.mark.parametrize(("extra", "turn"), [
    157-    (', "turn": false', False), (', "turn": true', True), (', "turn": "no"', True),
    158-    (', "turn": 0', True), ("", True),
    159-])  # fmt: skip
    160-def test_a_ticket_needs_a_turn_unless_it_says_false(mod, extra, turn) -> None:
    161-    """370 R1: a ticket needs a gate's turn unless it holds the JSON boolean `false`: a missing
    162-    field, an older writer's or the hand gate's, and any other value need one."""
    163-    text = f'{{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1{extra}}}'
    164-    assert mod.read_ticket(text)["turn"] is turn
    165-
    166-
    167-# ---------------------------------------------------------------- the factory's wait (R1, R4–R13)
    168-
    169-# A child that holds slot 0 through `gate_slot()`, says so, and holds it `argv[3]` seconds (or
    170-# until killed), stamping when it lets go into `argv[4]`.
    171-HOLD = """\

### Call 15

Command:
    grep -rn "get_source_segment\|getsource\|_source_of(\|ast.dump(" tests/*.py | grep -v "^tests/test_modules.py.*def " | head -40
Exit: 0
Output:
    tests/test_factory_sweep.py:261:                source[node.name] = source.get(node.name, "") + ast.get_source_segment(text, node)
    tests/test_factory_loop.py:1736:    source = inspect.getsource(factory.run_state.loop_state)
    tests/test_hand_gate.py:1255:    assert _source_of("memory_pressure", sdlc) == _source_of("memory_pressure", factory)
    tests/test_hand_gate.py:1258:def _source_of(name: str, module) -> str:
    tests/test_hand_gate.py:1263:    return ast.get_source_segment(text, node)
    tests/test_machine.py:4316:    for source in (inspect.getsource(factory._take_hold), inspect.getsource(SDLC._take_hold)):
    tests/test_modules.py:2016:        assert _source_of(RECORDS_PY, name) == _source_of(FACTORY_PY, name), name
    tests/test_modules.py:2020:        assert _source_of(RECORDS_PY, name) == _source_of(FACTORY_PY, name), name
    tests/test_modules.py:2272:            return ast.get_source_segment(text, node)
    tests/test_modules.py:2280:        assert _source_of(SDLC_PY, name) == _source_of(FACTORY_PY, name), name
    tests/test_modules.py:2288:    theirs = _source_of(LANDING_PY, "landed_tip").replace("factory.", "")
    tests/test_modules.py:2289:    assert _source_of(RECORDS_PY, "landed_tip") == theirs
    tests/test_modules.py:2290:    assert _source_of(RECORDS_PY, "frontmatter") == _source_of(FACTORY_PY, "frontmatter")
    tests/test_nits.py:215:        source = inspect.getsource(fn)
    tests/test_land.py:5598:    source = inspect.getsource(factory.landing._ship_args)
    tests/test_land.py:6525:        ln for ln in inspect.getsource(L.cmd_resolve).splitlines() if '"a second conflict' in ln
    tests/test_retro.py:7719:    assert "git_memo" not in inspect.getsource(sdlc.retro.cmd_retro_commit)
    tests/test_train.py:2767:        re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.landing._train_reading))
    tests/test_train.py:2770:        emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
    tests/test_train.py:2772:    verdicts = inspect.getsource(factory.landing.land_verdict)

### Call 16

Command:
    sed -n 1995,2025p tests/test_modules.py; sed -n 2262,2282p tests/test_modules.py; sed -n 4305,4325p tests/test_machine.py; sed -n 250,270p tests/test_factory_sweep.py
Exit: 0
Output:
                        if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Store)
                    }
                    for sub in ast.walk(node):
                        if isinstance(sub, ast.Call):
                            fn = sub.func
                            called.add(fn.id if isinstance(fn, ast.Name) else getattr(fn, "attr", ""))
                        # A function passed by name, as `map(fn, …)` takes one.
                        elif isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load):
                            called.add(sub.id)
                    graph.setdefault(node.name, set()).update(called - local)
                    source[node.name] = source.get(node.name, "") + ast.get_source_segment(text, node)
        return graph, source


    def test_the_loop_never_reads_owed() -> None:
        """435 R4: no loop step reads the owed record: `run_state.py` never names it, nor does any
        function `cmd_verdicts` or `cmd_agent` reaches."""
        run_state = (SCRIPTS / "run_state.py").read_text(encoding="utf-8")
        assert "OWED" not in run_state and "owed.md" not in run_state
        graph, source = _calls(sorted(SCRIPTS.glob("*.py")))

### Call 17

Command:
    cat >> /tmp/b491/analyse.py <<'EOF'
    print('----')
    for m in ('read_hold','_whole','memory_pressure','_take_hold'):
        g,_=globals_of(tops[m]); print(m, sorted(x for x in g if x not in MOVE and x not in B and x not in imported))
    EOF
    python3 /tmp/b491/analyse.py | sed -n '/----/,$p'
Exit: 0
Output:
    ----
    read_hold ['ADMISSIONS', 'TICKET_KINDS']
    _whole []
    memory_pressure ['MACOS_PRESSURE', 'NO_MEMORY_READING']
    _take_hold ['HOLD_LOCK', 'HOLD_NAME', '_record_write', '_try_lock']

### Call 18

Command:
    grep -n "requires-python" pyproject.toml; grep -n "SCRIPTS" tests/test_windows.py | head -5; grep -n "UNTRIGGERED" -A3 tests/round_gate.py | head -30; grep -n "NO_REF_MOVES" -A3 tests/test_git_reads.py | head; grep -n "FILES\|^TOP" .sdlc/function-heat.py | head; grep -n "factory.py" plugins/factory/MACHINE.md
Exit: 0
Output:
    32:UNTRIGGERED: dict[str, str] = {
    33-    "scripts/sdlc.py": "loaded by nearly every test file",
    34-    "plugins/factory/scripts/factory.py": "loaded by every factory test file",
    35-    "tests/factory_helpers.py": "the factory tests' shared helpers",
    204:NO_REF_MOVES = {
    205-    ("factory.py", "_claude_version"): "`claude --version` prints a number",
    206-    ("factory.py", "memory_pressure"): "the platform's memory-pressure reader, no git",
    207-    ("factory.py", "memory_figures"): "the platform's memory figures (464), no git",
    --
    303:    but the memo's runners and those `NO_REF_MOVES` names with the reason its process can't move
    304-    a ref; each of those still starts one."""
    305-    functions = _functions()
    306-    starts = {"subprocess.run", "subprocess.Popen"}
    --
    33:FILES = [
    46:TOP = 11
    176:    files = argv or FILES
    21:`factory.py check`, a `precheck` and an `accept` weigh a large share of the pool. An agent weighs
    72:`plugins/factory/scripts/factory.py`.
    80:   `factory.py urgent`, or a `normal` step that has waited long enough), then `normal`;

### Call 19

Command:
    sed -n 20,45p tests/test_windows.py; sed -n 530,545p tests/test_windows.py; sed -n 28,60p tests/round_gate.py; sed -n 200,215p tests/test_git_reads.py; sed -n 30,48p .sdlc/function-heat.py; sed -n 66,74p plugins/factory/MACHINE.md
Exit: 0
Output:
        "plugins/factory/scripts/evidence.py",
        "plugins/factory/scripts/parking.py",
        "plugins/factory/scripts/holding.py",
        "plugins/factory/scripts/run_state.py",
        "plugins/factory/scripts/autopilot.py",
    ]
    # Each file's top, cut so every file's rows at their widest stay under the retrospective's
    # `EVIDENCE_LIMIT` (pinned by `tests/test_function_heat.py`).
    TOP = 11
    DEFAULT_BASE = "main"
    RETRO_RE = re.compile(r"^Retrospective (\d{4}-\d{2}-\d{2})$")
       pool never waits on cores, unless a step ahead of it in line is waiting for them. Neither does
       a check run from inside an agent's session, since the agent's slot already covers it.

    All three checks share one clock, `SLOT_WAIT`, shown as an hour in the README. An agent's single
    command has its own shorter clock, `COMMAND_WAIT`. What happens when a wait runs out depends on
    the step: README, *One machine budget*. The code is `machine_slots()` in
    `plugins/factory/scripts/factory.py`.

    ## The queue

### Call 20

Command:
    cat > /tmp/b491/shadow.py <<'EOF'
    import ast, symtable, sys, builtins
    sys.path.insert(0, '/tmp/b491')
    from names import MOVE
    P=sys.argv[1]
    src=open(P).read()
    st=symtable.symtable(src,P,'exec')
    tops={c.get_name():c for c in st.get_children()}
    def walk(tab):
        yield tab
        for c in tab.get_children(): yield from walk(c)
    moved=set(MOVE)
    for name,tab in tops.items():
        glob=set(); loc=set()
        for t in walk(tab):
            if t is tab and t.get_type()=='class': pass
            for s in t.get_symbols():
                if s.is_global(): glob.add(s.get_name())
                elif s.is_local() or s.is_parameter() or s.is_free(): loc.add(s.get_name())
        both=glob&loc
        if name in moved and both: print('moved',name,both)
        if name not in moved and (loc & moved): print('staying local shadows moved',name,loc&moved)
    EOF
    python3 /tmp/b491/shadow.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 21

Command:
    grep -n "def _beside" -A15 tests/test_modules.py; sed -n 1915,1945p tests/test_modules.py; grep -n "_comparable" tests/test_modules.py | head -3
Exit: 0
Output:
        }
        assert {"LEDGER_RE", "STOPPED", "LAND_STEPS", "NO_DECISION", "REVIEWERS", "RENAMED",
                "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES",
                "ROUND_PURPOSE"} <= shared, shared  # fmt: skip
        assert _shape(re.compile("a")) != _shape(re.compile("a", re.I)), "flags count"
        drift = sorted(
            name for name in shared if _shape(getattr(records, name)) != _shape(getattr(factory, name))
        )
        assert not drift, f"these differ from factory.py's: {drift}"


    def test_the_park_records_names_stay_pinned() -> None:
        """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`
        compares, so none of `factory_records.py`'s copies drops out of the pin."""
        records = _load("factory_records_park_pins", RECORDS_PY)
        factory = _load("factory_park_pins_theirs", FACTORY_PY)
        shared = {
    1898:def _comparable(value) -> bool:
    1902:        return all(_comparable(v) for v in value)
    1904:        return all(_comparable(k) and _comparable(v) for k, v in value.items())

### Call 22

Command:
    sed -n 2025,2042p tests/test_modules.py; sed -n 520,545p tests/test_modules.py
Exit: 0
Output:
        names none of their functions but those `sdlc.py` calls into; CONTRIBUTING.md's Layout has a
        row for each."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        para = agents[agents.index("**Modules loaded by path.**") :]
        para = para[: para.index("\n\n")]
        script = _tree(SDLC_PY)
        layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
        for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
                             ("upstream", UPSTREAM_PY)):  # fmt: skip
            assert path.name in para, f"*Modules loaded by path* doesn't name {path.name}"
            assert f"| `scripts/{path.name}` |" in layout, f"CONTRIBUTING.md has no row for {path.name}"
            functions = set(_functions(_tree(path))) - _reached(script, modvar)
            named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", agents))
            assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"


    def test_close_is_a_sequence_of_named_steps() -> None:
        """172 R1, R2: `cmd_close` is a short run of named steps, with no step nested inside it, and
        no function in `closing.py` is long enough to make a review of it a long read."""
        functions = _functions(_tree(CLOSING_PY))

### Call 23

Command:
    cat > /tmp/b491/edit_tm1.py <<'EOF'
    import re,sys
    p='tests/test_modules.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count,(old,s.count(old))
        s=s.replace(old,new)
    rep('HOLDING_PY = ROOT / "plugins" / "factory" / "scripts" / "holding.py"\n',
        'HOLDING_PY = ROOT / "plugins" / "factory" / "scripts" / "holding.py"\nMACHINE_PY = ROOT / "plugins" / "factory" / "scripts" / "machine_pool.py"\n')
    rep('''HOLD_STAYS = {
        "cli_hold", "depends_ids", "cmd_start", "_start_out", "run_digest", "gate_dependents",
        "build_preview",
    }  # fmt: skip
    ''','''HOLD_STAYS = {
        "cli_hold", "depends_ids", "cmd_start", "_start_out", "run_digest", "build_preview",
    }  # fmt: skip

    # 491 R1: the machine's pool: the budget and weights, the gate queue and its slots, the holds and
    # their records, the fit, and the memory and CPU readings.
    MACHINE_NAMES = {
        "_machine", "machine_of", "step_weight",
        "read_ticket", "read_urgent", "queue_order", "gate_turns", "slot_range", "slot_pick",
        "take_plan", "gate_dependents", "_take_ticket", "_drop_ticket", "_drop_pair", "_live_tickets",
        "gate_queue_at", "_take_place", "_slots_text", "_use_text", "_place_line", "machine_slots",
        "_whole", "read_hold", "_note_cause", "_note_ticket", "_take_hold", "_clear_dead_holds",
        "_append_wait", "_children_usage", "_use_start", "_use_end", "_append_history",
        "_history_rows",
        "usable_cores", "machine_share", "held_weight", "_row_cores", "measured_cores", "fit_weight",
        "_read_cpu", "_cpu_busy", "_waiting_cores",
        "_read_memory", "_short_of_memory", "pressure_of", "memory_pressure", "figures_of",
        "memory_figures", "processes_of", "memory_split", "outside_pressure", "process_list",
        "_factory_roots", "cpu_of", "cpu_reading",
    }  # fmt: skip

    # 491 R2: the pool's neighbours that stay in `factory.py`, each serving more than the pool.
    MACHINE_STAYS = {
        "_slot_dir", "_try_lock", "_unlock", "_write_atomic", "_record_write", "_ticket_alive",
        "_busy", "SlotWaitExpired", "MemoryWaitExpired", "agent_hold", "command_hold",
        "command_slots", "_agent_reading", "accept_share", "cmd_urgent", "child_env", "_run_check",
        "autopilot_running",
    }  # fmt: skip
    ''')
    # PAIRS sibling lists and new row
    rep('''        LANDING_NAMES,
            [RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],''','''        LANDING_NAMES,
            [RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY, MACHINE_PY],''')
    rep('''        RUN_STATE_NAMES,
            [LANDING_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],''','''        RUN_STATE_NAMES,
            [LANDING_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY, MACHINE_PY],''')
    rep('''        AUTOPILOT_NAMES,
            [LANDING_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],''','''        AUTOPILOT_NAMES,
            [LANDING_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY, MACHINE_PY],''')
    rep('''        EVIDENCE_NAMES,
            [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, PARKING_PY, HOLDING_PY],''','''        EVIDENCE_NAMES,
            [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, PARKING_PY, HOLDING_PY, MACHINE_PY],''')
    rep('''        PARKING_NAMES,
            [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, HOLDING_PY],''','''        PARKING_NAMES,
            [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, HOLDING_PY, MACHINE_PY],''')
    rep('''        HOLDING_NAMES,
            [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY],
            id="holding",
        ),
    ]''','''        HOLDING_NAMES,
            [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, MACHINE_PY],
            id="holding",
        ),
        pytest.param(
            FACTORY_PY,
            MACHINE_PY,
            "machine_pool",
            "factory",
            MACHINE_NAMES,
            [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],
            id="machine_pool",
        ),
    ]''')
    rep('''        pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
        ],''','''        pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
            pytest.param(FACTORY_PY, MACHINE_PY, MACHINE_NAMES, id="machine_pool"),
        ],''')
    rep('''    assert factory.holding.factory.__dict__ is vars(factory)
    ''','''    assert factory.holding.factory.__dict__ is vars(factory)
        assert factory.machine_pool.factory.__dict__ is vars(factory)
    ''')
    rep('''        pytest.param(HOLDING_PY, "factory", id="holding"),
        ],''','''        pytest.param(HOLDING_PY, "factory", id="holding"),
            pytest.param(MACHINE_PY, "factory", id="machine_pool"),
        ],''')
    open(p,'w',newline='\n').write(s)
    EOF
    python3 /tmp/b491/edit_tm1.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 24

Command:
    cat > /tmp/b491/edit_tm2.py <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count,(old,s.count(old))
        s=s.replace(old,new)
    rep('''    taken = HOLD_STAYS & _defined(_tree(HOLDING_PY))
        assert not taken, f"holding.py took {sorted(taken)}"
    ''','''    taken = (HOLD_STAYS | {"gate_dependents"}) & _defined(_tree(HOLDING_PY))
        assert not taken, f"holding.py took {sorted(taken)}"
    ''')
    anchor='''def test_run_state_defines_no_constant() -> None:'''
    new='''def test_the_machine_pool_lives_in_machine_pool() -> None:
        """491 R1, by its own name: every function of the machine's pool is `machine_pool.py`'s, and
        `factory.py` keeps none of them."""
        test_the_named_code_lives_in_its_module(FACTORY_PY, MACHINE_PY, MACHINE_NAMES)


    def test_the_machine_pools_neighbours_stay_in_factory() -> None:
        """491 R2: the lock and write primitives, the busy locks, the wait's exceptions and the
        per-command slots serve more than the pool, so they stay in `factory.py`."""
        left = MACHINE_STAYS - _defined(_tree(FACTORY_PY))
        assert not left, f"factory.py no longer defines {sorted(left)}"
        taken = MACHINE_STAYS & _defined(_tree(MACHINE_PY))
        assert not taken, f"machine_pool.py took {sorted(taken)}"


    def test_machine_pool_defines_no_constant() -> None:
        """491 R3: every constant the pool reads stays in `factory.py`, where
        `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
        one top-level assignment is its binding."""
        assigned = [
            ast.unparse(node)
            for node in _tree(MACHINE_PY).body
            if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
        ]
        assert assigned == ["factory = None"], assigned


    def test_no_name_is_defined_in_factory_and_machine_pool() -> None:
        """491 R3: no top-level name is defined in both, so a test's stand-in can't reach one copy
        while the real callers use the other."""
        both = (_defined(_tree(FACTORY_PY)) & _defined(_tree(MACHINE_PY))) - {"factory"}
        assert not both, f"defined in both: {sorted(both)}"


    def test_the_machine_pool_docstring_holds_the_rules() -> None:
        """491 R10: the module's docstring is the machine's contract: slots, weights, the queue's
        order, holds, readings and pressure."""
        doc = " ".join((ast.get_docstring(_tree(MACHINE_PY)) or "").split())
        rules = ("[machine] slots", "step_weight()", "fit_weight()", "MACHINE_HISTORY",
                 "queue_order()", "take_plan()", "URGENT_AFTER", "HOLD_NAME", "MACHINE_READING",
                 "memory_pressure()", "cpu_reading()", "outside_pressure()", "SDLC_CPUS",
                 "factory_records.py", "tests/test_modules.py", "live view")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc]
        assert not missing, f"machine_pool.py's docstring lacks {missing}"


    # 491 R11: the module's functions the docs already name, `_note_cause()` and `_take_hold()` as
    # AGENTS.md's names for core's copies.
    MACHINE_DOC_NAMES = {
        "machine_slots", "step_weight", "measured_cores", "queue_order", "take_plan",
        "outside_pressure", "_note_cause", "_take_hold",
    }  # fmt: skip


    def test_the_docs_point_to_the_machine_pool_module() -> None:
        """491 R11: the factory README and AGENTS.md name `machine_pool.py` and leave the machine's
        rules to its docstring: neither names a function it defines but the eight they named before."""
        functions = set(_functions(_tree(MACHINE_PY))) - MACHINE_DOC_NAMES
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
            text = path.read_text(encoding="utf-8")
            assert "machine_pool.py" in text, f"{path.name} doesn't name machine_pool.py"
            named = sorted(f for f in functions if re.search(rf"(?<![\\w.]){re.escape(f)}\\(\\)", text))
            assert not named, f"{path.name} names {named}: leave them to machine_pool.py's docstring"


    '''
    rep(anchor, new+anchor)
    rep('''    machine = {"HOLD_NAME", "HOLD_LOCK", "HOLD_GLOB", "MACHINE_READING", "MACHINE_WAITS",
                   "MACHINE_USE", "TICKET_CAUSES", "ADMISSIONS"}  # fmt: skip
        # 366 R12: `read_hold()` is the factory's own source, so a hold reads the same in both.
        for name in ("read_hold", "_whole"):
            assert _source_of(RECORDS_PY, name) == _source_of(FACTORY_PY, name), name
    ''','''    machine = {"HOLD_NAME", "HOLD_LOCK", "HOLD_GLOB", "MACHINE_READING", "MACHINE_WAITS",
                   "MACHINE_USE", "TICKET_CAUSES", "ADMISSIONS"}  # fmt: skip
        # 491 R6: the gate queue's, the busy locks' and the weights' names stay pinned too.
        machine |= {"BUSY_NAME", "BUSY_GLOB", "TICKET_NAME", "TICKET_LOCK", "TICKET_GLOB",
                    "URGENT_FILE", "URGENT_AFTER", "QUEUE_LEVELS", "TICKET_KINDS", "GATE_SHARE",
                    "STEP_KINDS"}  # fmt: skip
        # 366 R12: `read_hold()` is the factory's own source, so a hold reads the same in both; 491:
        # `machine_pool.py`'s, read with its `factory.` reach dropped, as `landed_tip()`'s is.
        for name in ("read_hold", "_whole"):
            theirs = _source_of(MACHINE_PY, name).replace("factory.", "")
            assert _source_of(RECORDS_PY, name) == theirs, name
    ''')
    rep('''    with factory.machine_slots(root, factory.machine_of(4), "008-x", "agent", step="agent"):''',
        '''    pool = factory.machine_pool
        with pool.machine_slots(root, pool.machine_of(4), "008-x", "agent", step="agent"):''')
    open(p,'w',newline='\n').write(s)
    EOF
    python3 /tmp/b491/edit_tm2.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    sed -n 6705,6750p plugins/factory/scripts/factory.py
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

### Call 26

Command:
    cat > /tmp/b491/edit_tm3.py <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count,(old,s.count(old))
        s=s.replace(old,new)
    rep('''        theirs = _source_of(MACHINE_PY, name).replace("factory.", "")
            assert _source_of(RECORDS_PY, name) == theirs, name
    ''','''        assert _source_of(RECORDS_PY, name) == _unbound(_source_of(MACHINE_PY, name)), name
    ''')
    rep('''def test_preview_cut_is_a_pinned_copy() -> None:''','''def _unbound(source: str) -> str:
        """`source` with each `factory.<name>` read as the bare `<name>`, as a function moved into a
        module reads the script's names (491): `factory.py` itself, a file's name, is left alone."""
        return re.sub(r"(?<![\\w.])factory\\.(?!py\\b)", "", source)


    def test_preview_cut_is_a_pinned_copy() -> None:''')
    open(p,'w',newline='\n').write(s)
    EOF
    python3 /tmp/b491/edit_tm3.py && uv run --group dev pytest -q tests/test_modules.py -k "machine_pool or machine_records or hold_command" -p no:randomly 2>&1 | tail -25
Exit: 0
Output:
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/491-machine-module/plugins/factory/scripts/machine_pool.py'

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_named_code_lives_in_its_module[machine_pool]
    FAILED tests/test_modules.py::test_the_machine_pool_lives_in_machine_pool - A...
    FAILED tests/test_modules.py::test_the_machine_pools_neighbours_stay_in_factory
    FAILED tests/test_modules.py::test_machine_pool_defines_no_constant - FileNot...
    FAILED tests/test_modules.py::test_no_name_is_defined_in_factory_and_machine_pool
    FAILED tests/test_modules.py::test_the_machine_pool_docstring_holds_the_rules
    FAILED tests/test_modules.py::test_the_docs_point_to_the_machine_pool_module
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[machine_pool]
    FAILED tests/test_modules.py::test_the_modules_are_loaded_by_path[machine_pool]
    FAILED tests/test_modules.py::test_the_modules_read_nothing_while_loading[machine_pool]
    FAILED tests/test_modules.py::test_the_machine_records_names_stay_pinned - Fi...
    11 failed, 1 passed, 175 deselected in 2.10s

### Call 27

Command:
    grep -n "ruff" -A12 pyproject.toml | head -30; grep -n "^# ---\|^# ===" plugins/factory/scripts/factory.py | awk -F: '$1>6300 && $1<8000'
Exit: 0
Output:
    24-[tool.uv]
    25-package = false
    26-
    27:[tool.ruff]
    28-line-length = 100
    29-target-version = "py311"
    30-
    31:[tool.ruff.lint]
    32-select = ["E", "F", "I", "UP", "B", "SIM"]
    33-
    34-[tool.pytest.ini_options]
    35-testpaths = ["tests"]
    36-# The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    37-# reach is written down rather than implied.
    38-markers = [
    39-  "portable: must pass on Windows too; the Windows CI job runs only these",
    40-  "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
    41-  "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
    42-  "real_cpu: reads this machine's CPU, which every other test turns off (conftest.py)",
    43-  "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",

### Call 28

Command:
    grep -n "^# " plugins/factory/scripts/factory.py | awk -F: '$1>6370 && $1<7990' | head -80
Exit: 0
Output:
    7095:# or autopilot. Three values, never folded into one another (216 R4).
    7099:# The loops' markers this process was started with (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`),
    7100:# taken out of its own environment as it starts (`take_markers()`, 216 R2), so no process it
    7101:# starts inherits one: not the host's check, `sdlc.py` (and the acceptance checks it runs), git
    7102:# and any hook, a dev server, nor an agent session. Only a loop's own children are given one,
    7103:# by `loop_env()`, which `autopilot.run_step()` and the train's `_run_env()` build on.
    7525:# The machine's share each step is given (237, 355 R11), by `child_env()`: `SDLC_CPUS`, the
    7526:# usable cores times the step's weight over the pool (`machine_share()`), so the steps holding the
    7527:# pool, each running one worker per core it is given, fill the machine once. A host's check may
    7528:# read it (`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it; an agent is asked to keep within it.
    7529:# Set by the script over any value already in the environment. `sdlc.py`'s hand gate keeps
    7530:# copies, pinned by `tests/test_hand_gate.py`.
    7532:# The weight an agent session holds (355 R7), in its environment alone: a `factory.py check` it
    7533:# runs waits only for the gate's weight less this. A scheduling hint, not a boundary: an agent
    7534:# that forged it would only jump its own check's wait. `child_env()` strips it from every host
    7535:# command.
    7562:# Admission by measured fit (366): what a step's `(step, level)` has used, from the history every
    7563:# measured block adds to (`MACHINE_HISTORY`, in the git common dir, R4): the 90th percentile by
    7564:# nearest rank of its last `HISTORY_ROWS` runs, once `HISTORY_MIN` exist (R1). High on purpose:
    7565:# 360's CPU figure is a lower bound. A measure, never a verdict: it is not vouched, and a fit weight

### Call 29

Command:
    cat > /tmp/b491/move.py <<'EOF'
    """One-off: move MOVE from factory.py into machine_pool.py, rewriting reach. Run from worktree."""
    import ast, builtins, sys
    sys.path.insert(0, '/tmp/b491')
    from names import MOVE
    MOVED = set(MOVE)
    P = 'plugins/factory/scripts/factory.py'
    OUT = 'plugins/factory/scripts/machine_pool.py'
    src = open(P, encoding='utf-8').read()
    lines = src.split('\n')
    tree = ast.parse(src)
    imports = {}  # bound name -> import stmt text
    for n in tree.body:
        if isinstance(n, ast.Import):
            for a in n.names:
                imports[(a.asname or a.name).split('.')[0]] = ('import', a.name, a.asname)
        elif isinstance(n, ast.ImportFrom):
            for a in n.names:
                imports[a.asname or a.name] = ('from', n.module, a.name, a.asname)
    toplevel = set()
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            toplevel.add(n.name)
        elif isinstance(n, (ast.Assign, ast.AnnAssign)):
            for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                for x in ast.walk(t):
                    if isinstance(x, ast.Name):
                        toplevel.add(x.id)
    B = set(dir(builtins))

    def col(lineno, byte_col):
        return len(lines[lineno - 1].encode('utf-8')[:byte_col].decode('utf-8'))

    def ann_nodes(fn):
        out = set()
        for x in ast.walk(fn):
            if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef)):
                a = x.args
                for arg in a.posonlyargs + a.args + a.kwonlyargs + [a.vararg, a.kwarg]:
                    if arg is not None and arg.annotation is not None:
                        out |= {id(y) for y in ast.walk(arg.annotation)}
                if x.returns is not None:
                    out |= {id(y) for y in ast.walk(x.returns)}
            if isinstance(x, ast.AnnAssign):
                out |= {id(y) for y in ast.walk(x.annotation)}
        return out

    inserts = {}  # lineno -> list of (char col, text)
    ranges = []
    used_imports = set()
    problems = []
    for n in tree.body:
        name = getattr(n, 'name', None)
        if name in MOVED:
            start = min([n.lineno] + [d.lineno for d in n.decorator_list])
            while start > 1 and lines[start - 2].startswith('#'):
                start -= 1
            ranges.append((name, start, n.end_lineno))
            anns = ann_nodes(n)
            for x in ast.walk(n):
                if not isinstance(x, ast.Name):
                    continue
                if x.id in imports:
                    used_imports.add(x.id)
                    continue
                if x.id in MOVED or x.id not in toplevel:
                    if x.id not in MOVED and x.id not in B and id(x) not in anns:
                        pass  # local
                    continue
                if id(x) in anns:
                    problems.append(f'annotation {name}: {x.id}')
                    continue
                if not isinstance(x.ctx, ast.Load):
                    problems.append(f'store {name}: {x.id}')
                inserts.setdefault(x.lineno, []).append((col(x.lineno, x.col_offset), 'factory.'))
        else:
            for x in ast.walk(n):
                if isinstance(x, ast.Name) and x.id in MOVED:
                    inserts.setdefault(x.lineno, []).append((col(x.lineno, x.col_offset), 'machine_pool.'))
    if problems:
        print('\n'.join(problems)); sys.exit(1)
    new = list(lines)
    for ln, ins in inserts.items():
        s = new[ln - 1]
        for c, t in sorted(ins, reverse=True):
            s = s[:c] + t + s[c:]
        new[ln - 1] = s
    chunks = ['\n'.join(new[a - 1:b]) for _, a, b in ranges]
    drop = set()
    for _, a, b in ranges:
        drop |= set(range(a, b + 1))
    kept = [l for i, l in enumerate(new, 1) if i not in drop]
    open(P, 'w', encoding='utf-8', newline='\n').write('\n'.join(kept))
    imp_lines = []
    froms = {}
    for nm in sorted(used_imports | {'contextmanager'}):
        spec = imports[nm]
        if spec[0] == 'import':
            imp_lines.append(f'import {spec[1]}' + (f' as {spec[2]}' if spec[2] else ''))
        else:
            froms.setdefault(spec[1], []).append(spec[2] + (f' as {spec[3]}' if spec[3] else ''))
    for m, ns in sorted(froms.items()):
        imp_lines.append(f'from {m} import {", ".join(sorted(ns))}')
    body = '\n\n\n'.join(chunks)
    out = '"""DOCSTRING"""\n\nfrom __future__ import annotations\n\n' + '\n'.join(imp_lines) + '\n\nfactory = None\n\n\n' + body + '\n'
    open(OUT, 'w', encoding='utf-8', newline='\n').write(out)
    print('moved', len(ranges), 'imports', sorted(used_imports))
    EOF
    uv run --quiet python /tmp/b491/move.py
Exit: 1
Output:
    store machine_slots: stalled
    store machine_slots: stalled
    store _read_cpu: stalled
    store cpu_reading: stalled
    store cpu_reading: stalled

### Call 30

Command:
    cd /tmp/b491 && python3 - <<'EOF'
    s=open('move.py').read()
    s=s.replace("B = set(dir(builtins))\n","""B = set(dir(builtins))
    import symtable
    _st = {c.get_name(): c for c in symtable.symtable(src, P, 'exec').get_children()}
    def _globals(name):
        out = set(); stack = [_st[name]]
        while stack:
            t = stack.pop(); stack.extend(t.get_children())
            out |= {s.get_name() for s in t.get_symbols() if s.is_global()}
        return out
    """,1)
    s=s.replace("""        anns = ann_nodes(n)
    ""","""        anns = ann_nodes(n)
            gl = _globals(name)
    """,1)
    s=s.replace("""            if x.id in MOVED or x.id not in toplevel:""","""            if x.id in MOVED or x.id not in toplevel or x.id not in gl:""",1)
    open('move.py','w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/491-machine-module && uv run --quiet python /tmp/b491/move.py && wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/machine_pool.py && git diff --stat
Exit: 0
Output:
    moved 55 imports ['Iterator', 'Path', 'contextmanager', 'json', 'os', 're', 'subprocess', 'suppress', 'sys', 'time']
       14470 plugins/factory/scripts/factory.py
        1266 plugins/factory/scripts/machine_pool.py
       15736 total
     plugins/factory/scripts/factory.py | 1201 +-----------------------------------
     tests/test_modules.py              |  138 ++++-
     2 files changed, 156 insertions(+), 1183 deletions(-)

### Call 31

Command:
    git diff -U0 plugins/factory/scripts/factory.py | grep "^[+]" | grep -v "^+++"
Exit: 0
Output:
    +
    +
    +    cpus = machine_pool.machine_share(machine["gate_weight"], machine["slots"])
    +        with machine_pool.machine_slots(
    +            machine_pool.held_weight(),
    +    cpus = machine_pool.machine_share(machine["gate_weight"], machine["slots"])
    +            with machine_pool.machine_slots(
    +            env={**child_env(machine_pool.machine_share(weight, slots)), **told},
    +    weight = machine_pool.step_weight(kind, machine["slots"])
    +    with machine_pool.machine_slots(
    +        machine_pool._read_memory(where)
    +    with machine_pool.machine_slots(
    +    weight = machine_pool.step_weight("agent", machine["slots"])
    +                    env={**child_env(machine_pool.machine_share(weight, machine["slots"])),
    +            what = ROOM_WHAT[2] if machine_pool.outside_pressure(e.reading) else ROOM_WHAT[1]
    +    if task in TASK_STEP and machine_pool.outside_pressure(_agent_reading(root)):
    +                    machine_pool.machine_slots(
    +        with machine_pool.machine_slots(
    +    weight = machine_pool.step_weight("accept", machine["slots"])
    +    return machine_pool.machine_share(weight, machine["slots"])

### Call 32

Command:
    cat > /tmp/b491/edit_f1.py <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count,(old,s.count(old))
        s=s.replace(old,new)
    rep('''    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py,
        parking.py or holding.py uses them, so a test's stand-in reaches it.''','''    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py,
        parking.py, holding.py or machine_pool.py uses them, so a test's stand-in reaches it.''')
    rep('''holding = _load_holding()
    ''','''holding = _load_holding()


    def _load_machine_pool():
        """`machine_pool.py`, beside this file: the machine's slots and admission (355 to 475): the
        budget and weights, the gate queue, the holds and their records, the fit, and the memory and
        CPU readings, its docstring their rules, kept apart so a change to them needn't reopen this
        whole file. Loaded by path, never imported, and bound to a live view of this module's globals
        as `factory`."""
        spec = importlib.util.spec_from_file_location(
            "factory_machine_pool", Path(__file__).resolve().parent / "machine_pool.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        _memo_commands(mod)
        return mod


    machine_pool = _load_machine_pool()
    ''')
    open(p,'w',newline='\n').write(s)
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    rep('factory.machine_slots(','factory.machine_pool.machine_slots(')
    open(p,'w',newline='\n').write(s)
    EOF
    python3 /tmp/b491/edit_f1.py && sed -n 6360,6400p plugins/factory/scripts/factory.py
Exit: 0
Output:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return False
        if forget:
            _git_forget()
        return True


    def _unlock(fd: int) -> None:
        """Let go of `_try_lock()`'s lock on `fd`, which stays open: a gate waiting its turn lets a
        slot go and tries it again on the same descriptor (309), so a flock is unlocked here too, not
        left to the descriptor's close."""
        if os.name == "nt":
            import msvcrt

            os.lseek(fd, 0, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
            return

### Call 33

Command:
    grep -n "SLOT_NAME = \|^# The machine\|^# ---" plugins/factory/scripts/factory.py | head; sed -n 6315,6345p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The machine's pool (355): each of `[machine] slots` is a lock on a file of its own in the git
    # common dir, which every worktree shares and no `git status` shows; never `sdlc.py`'s
    # `sdlc.lock`, which `new` claims numbers under. A lock held on an open descriptor, never a file
    # whose existence is the lock, so the OS frees it when its step ends, however it ends. The files
    # stay, under the names `gate_jobs` slots had, so a process of an older version shares the pool;
    # the gates' turns, which `gate_jobs` once counted, are fixed at one (475).
    # `sdlc.py gate`, the gate run by hand, takes the same slots through copies of these, pinned by
    # `tests/test_hand_gate.py`.
    SLOT_NAME = "sdlc-factory-gate-{}.lock"
    SLOT_POLL = 0.25
    # How long a gate that finds too few slots free tries again, every `SLOT_GRACE_POLL`, before it
    # counts as waiting (309 R12): a gate ahead that has just taken its slot still holds its ticket for
    # a moment, and a gate with a slot to spare would otherwise say it waits behind it.
    SLOT_GRACE = 0.25
    SLOT_GRACE_POLL = 0.01


    # A checkout's git common dir, by the checkout resolved: it can't change while a process runs, so
    # it is asked once a process (385 R7). A failed read is never kept: `git init` can still make it a
    # repo.

### Call 34

Command:
    cat > /tmp/b491/edit_f2.py <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''# The machine's pool (355): each of `[machine] slots` is a lock on a file of its own in the git
    '''
    assert s.count(old)==1
    s=s.replace(old,'''# ---------------------------------------------------------------- the machine's pool (355)
    # The code is `machine_pool.py`'s, its docstring the rules; its constants stay here, for the pins.

    '''+old)
    open(p,'w',newline='\n').write(s)
    EOF
    python3 /tmp/b491/edit_f2.py && sed -n 1215,1260p plugins/factory/scripts/factory.py
Exit: 0
Output:
                return None
            if pattern.match(stripped):
                return n
        return None


    def _removed_warnings(root: Path, data: dict | None, text: str) -> list[str]:
        """One warning for each of `REMOVED_KEYS` a `factory.toml` still sets (475 R3), naming the
        file and the key's line as written, so a host that never runs setup knows what to edit. With
        `data` None, the base branch's file, its text read only when it sets one; else this
        checkout's, parsed as `data` from `text`."""
        on_base = data is None
        set_keys = [key for key in REMOVED_KEYS if key in (_base_factory(root) if on_base else data)]
        if not set_keys:
            return []
        if on_base:
            base = _base(root)
            code, text = _git_call(root, ("show", f"{base}:{CONFIG_FILE.as_posix()}"), "text")
            text, file = (text if code == 0 else ""), f"{CONFIG_FILE.as_posix()} on {base}"
        else:

### Call 35

Command:
    git diff plugins/factory/scripts/factory.py | sed -n 1,140p
Exit: 0
Output:
    -        or data["dependents"] < 0
    -        or data["weight"] < 1
    -        or data["kind"] not in TICKET_KINDS
    -        or isinstance(data.get("since"), bool)
    -        or not isinstance(data.get("since"), int | float)
    -    ):
    -        return None
    -    fields = ("change", "level", "dependents", "pid", "since", "kind", "weight")
    -    cause = data.get("cause")
    -    return {
    -        **{k: data[k] for k in fields},
    -        "cause": cause if cause in TICKET_CAUSES else None,
    -        "turn": data.get("turn") is not False,
    -    }


    -def read_urgent(text: str) -> set[str]:
    -    """The changes `URGENT_FILE` marks urgent: the keys of its `changes` object. A file that
    -    won't read marks none: never an error a gate stops on."""
    -    try:

### Call 36

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/machine_pool.py tests/test_modules.py && uv run --group dev ruff check plugins/factory/scripts/ tests/test_modules.py 2>&1 | tail -30
Exit: 0
Output:
    466 |             _append_history(where, {"step": fields["step"], "level": fields["level"],
    467 |                                     "cores": round(cpu / wall, 3), "at": factory._utc_now()})  # fmt: skip
        |                                                                                                     ^^^^^^
    468 |         if not keep:
    469 |             return
        |

    E501 Line too long (102 > 100)
        --> plugins/factory/scripts/machine_pool.py:1008:101
         |
    1006 |         if sys.platform == "darwin":
    1007 |             done = subprocess.run(
    1008 |                 list(factory.MACOS_PRESSURE), capture_output=True, encoding="utf-8", errors="replace",
         |                                                                                                     ^^
    1009 |                 stdin=subprocess.DEVNULL, timeout=10,
    1010 |             )  # fmt: skip
         |

    Found 2 errors.
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 37

Command:
    cat > /tmp/b491/edit_m1.py <<'EOF'
    p='plugins/factory/scripts/machine_pool.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1,old
        s=s.replace(old,new)
    rep('''            _append_history(where, {"step": fields["step"], "level": fields["level"],
                                        "cores": round(cpu / wall, 3), "at": factory._utc_now()})  # fmt: skip''',
    '''            _append_history(where, {"step": fields["step"], "level": fields["level"],
                                        "cores": round(cpu / wall, 3),
                                        "at": factory._utc_now()})  # fmt: skip''')
    rep('''                list(factory.MACOS_PRESSURE), capture_output=True, encoding="utf-8", errors="replace",
                    stdin=subprocess.DEVNULL, timeout=10,''','''                list(factory.MACOS_PRESSURE), capture_output=True, encoding="utf-8",
                    errors="replace", stdin=subprocess.DEVNULL, timeout=10,''')
    open(p,'w',newline='\n').write(s)
    EOF
    python3 /tmp/b491/edit_m1.py && uv run --group dev ruff check plugins/factory/scripts/ tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/
Exit: 0
Output:
    All checks passed!
    8 files already formatted

### Call 38

Command:
    uv run --group dev pytest -q tests/test_modules.py -n 4 2>&1 | tail -25
Exit: 0
Output:
        def test_the_docs_point_to_the_machine_pool_module() -> None:
            """491 R11: the factory README and AGENTS.md name `machine_pool.py` and leave the machine's
            rules to its docstring: neither names a function it defines but the eight they named before."""
            functions = set(_functions(_tree(MACHINE_PY))) - MACHINE_DOC_NAMES
            for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
                text = path.read_text(encoding="utf-8")
    >           assert "machine_pool.py" in text, f"{path.name} doesn't name machine_pool.py"
    E           AssertionError: README.md doesn't name machine_pool.py
    E           assert 'machine_pool.py' in '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of it

    tests/test_modules.py:848: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_machine_pool_docstring_holds_the_rules
    FAILED tests/test_modules.py::test_the_docs_point_to_the_machine_pool_module
    ERROR tests/test_modules.py::test_a_stray_byte_in_the_ledger_reads_past_it - ...
    ERROR tests/test_modules.py::test_answer_tasks_are_the_factorys - AttributeEr...
    ERROR tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does
    ERROR tests/test_modules.py::test_core_reads_a_slow_gate_step_as_the_factory_does
    2 failed, 181 passed, 4 errors in 9.95s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_answer_tasks_are_the_factorys 2>&1 | grep -E "Error|error|conftest" | head -20
Exit: 75
Output:
    491-machine-module: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 40

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_answer_tasks_are_the_factorys 2>&1 | grep -E "Error|error|conftest" | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 41

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_answer_tasks_are_the_factorys 2>&1 | tail -30
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.08s

### Call 42

Command:
    cat > /tmp/b491/scan_tests.py <<'EOF'
    import re,sys,glob
    sys.path.insert(0,'/tmp/b491')
    from names import MOVE
    alt='|'.join(sorted(MOVE,key=len,reverse=True))
    pat=re.compile(rf'(?<![\w.])(\w+)\.({alt})\b')
    spat=re.compile(rf'setattr\(\s*(\w+(?:\.\w+)*)\s*,\s*"({alt})"')
    gpat=re.compile(rf'"({alt})"')
    from collections import Counter
    c=Counter()
    for f in sorted(glob.glob('tests/*.py')):
        if f.endswith('test_modules.py'): continue
        t=open(f).read()
        for m in pat.finditer(t): c[(f,'attr',m.group(1))]+=1
        for m in spat.finditer(t): c[(f,'setattr',m.group(1))]+=1
        n=len(gpat.findall(t)); 
        if n: c[(f,'string','')]+=n
    for k,v in sorted(c.items()): print(k,v)
    EOF
    python3 /tmp/b491/scan_tests.py
Exit: 0
Output:
    ('tests/test_hand_gate.py', 'attr', 'sdlc') 16
    ('tests/test_hand_gate.py', 'setattr', 'factory') 3
    ('tests/test_hand_gate.py', 'setattr', 'sdlc') 8
    ('tests/test_hand_gate.py', 'string', '') 13
    ('tests/test_machine.py', 'attr', 'RECORDS') 4
    ('tests/test_machine.py', 'attr', 'SDLC') 1
    ('tests/test_machine.py', 'attr', 'factory') 202
    ('tests/test_machine.py', 'attr', 'mod') 47
    ('tests/test_machine.py', 'setattr', 'factory') 49
    ('tests/test_machine.py', 'string', '') 57
    ('tests/test_metrics.py', 'setattr', 'factory') 4
    ('tests/test_metrics.py', 'string', '') 4
    ('tests/test_suite_shape.py', 'attr', 'factory') 1
    ('tests/test_suite_shape.py', 'attr', 'sdlc') 1
    ('tests/test_train.py', 'attr', 'factory') 2
    ('tests/test_train.py', 'setattr', 'factory') 2
    ('tests/test_train.py', 'string', '') 2
    ('tests/test_unrun.py', 'attr', 'factory') 3
    ('tests/test_unrun.py', 'setattr', 'factory') 5
    ('tests/test_unrun.py', 'string', '') 5

### Call 43

Command:
    grep -n "memory_pressure\|cpu_reading\|setattr(script\|script =\|script in\|def \(_\)\?no_" tests/conftest.py | head -30; grep -n "^factory =\|^from\|^import\|factory = " tests/test_board.py tests/test_metrics.py tests/test_suite_shape.py tests/test_board_browser.py | head
Exit: 0
Output:
    245:def no_command_slots(monkeypatch) -> None:
    252:    for script in _factory_scripts():
    253:        monkeypatch.setattr(script, "_claude_version", lambda: None)
    258:    some module in `sys.modules`, never one itself): those with a `memory_pressure()`."""
    268:def no_memory_reading(request, monkeypatch) -> None:
    270:    otherwise stall its own gates for up to `SLOT_WAIT`. Each loaded script's `memory_pressure()`
    278:    for script in _scripts_that_read_memory():
    279:        monkeypatch.setattr(script, "memory_pressure", lambda: None)
    283:def no_cpu_reading(request, monkeypatch) -> None:
    285:    factory's `NO_CPU_READING`) makes `cpu_reading()` give none, in this process and every child,
    tests/test_board.py:7:from __future__ import annotations
    tests/test_board.py:9:import argparse
    tests/test_board.py:10:import importlib.util
    tests/test_board.py:11:import json
    tests/test_board.py:12:import os
    tests/test_board.py:13:import re
    tests/test_board.py:14:import shutil
    tests/test_board.py:15:import subprocess
    tests/test_board.py:16:import sys
    tests/test_board.py:17:import threading

### Call 44

Command:
    sed -n 180,300p tests/conftest.py
Exit: 0
Output:
    @pytest.fixture(autouse=True)
    def no_cpu_reading(request, monkeypatch) -> None:
        """A step in a test never reads this machine's CPU (366 R15): `SDLC_NO_CPU_READING=1` (the
        factory's `NO_CPU_READING`) makes `cpu_reading()` give none, in this process and every child,
        so every step admits by its fixed weight unless a test stands a reading in; a test marked
        `real_cpu` reads the machine."""
        if request.node.get_closest_marker("real_cpu"):
            monkeypatch.delenv("SDLC_NO_CPU_READING", raising=False)
            return
        monkeypatch.setenv("SDLC_NO_CPU_READING", "1")


    # GitHub, as a fake `gh` on PATH that keeps its issues in a JSON file, so the tests that
    # reach the tracker run offline: test_archive.py's, and the adoption test that closes one.
    FAKE_GH = r"""#!/usr/bin/env python3
    import json, os, sys

    path = os.environ["FAKE_GH_STATE"]
    fail = os.environ.get("FAKE_GH_FAIL", "")

### Call 45

Command:
    grep -n "^factory\b\|^FACTORY\|factory = \|^    factory = " tests/test_board.py tests/test_metrics.py tests/test_suite_shape.py tests/test_board_browser.py tests/test_train.py tests/test_unrun.py tests/test_factory_ui.py tests/test_factory_loop.py | head -20; grep -n "parametrize(\"mod\"\|parametrize(.mod" tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py
Exit: 0
Output:
    tests/test_machine.py:252:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    tests/test_machine.py:277:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    tests/test_machine.py:291:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    tests/test_machine.py:302:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    tests/test_machine.py:314:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    tests/test_machine.py:372:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    tests/test_machine.py:393:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    tests/test_machine.py:2210:@pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    tests/test_machine.py:2291:@pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    tests/test_machine.py:2302:@pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    tests/test_machine.py:2392:@pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    tests/test_machine.py:2404:@pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    tests/test_machine.py:3924:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    tests/test_machine.py:3945:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    tests/test_gate_queue.py:80:@pytest.mark.parametrize("mod", [factory, records], ids=["factory", "records"])
    tests/test_gate_queue.py:93:@pytest.mark.parametrize("mod", [factory, records], ids=["factory", "records"])
    tests/test_gate_queue.py:155:@pytest.mark.parametrize("mod", [factory, records], ids=["factory", "records"])
    tests/test_gate_queue.py:730:@pytest.mark.parametrize("mod", [factory, records], ids=["factory", "records"])
    tests/test_hand_gate.py:1038:@pytest.mark.parametrize("mod", [sdlc, factory], ids=["sdlc", "factory"])
    tests/test_hand_gate.py:1051:@pytest.mark.parametrize("mod", [sdlc, factory], ids=["sdlc", "factory"])

### Call 46

Command:
    cat > /tmp/b491/retest.py <<'EOF'
    import re,sys,glob,ast
    sys.path.insert(0,'/tmp/b491')
    from names import MOVE
    alt='|'.join(sorted(MOVE,key=len,reverse=True))
    attr=re.compile(rf'(?<![\w.])factory\.({alt})\b')
    sat=re.compile(rf'(setattr\(\s*)factory(\s*,\s*"(?:{alt})")')
    SKIP={'tests/test_modules.py','tests/conftest.py','tests/test_git_reads.py'}
    for f in sorted(glob.glob('tests/*.py')):
        if f in SKIP: continue
        t=open(f).read()
        n=attr.sub(r'factory.machine_pool.\1',t)
        n=sat.sub(r'\1factory.machine_pool\2',n)
        if n!=t:
            open(f,'w',newline='\n').write(n); print('rewrote',f)
    # report mod-parametrized tests' mod.X names
    for f in ('tests/test_machine.py','tests/test_gate_queue.py','tests/test_hand_gate.py'):
        t=ast.parse(open(f).read())
        for fn in t.body:
            if not isinstance(fn,ast.FunctionDef): continue
            if not any('"mod"' in ast.unparse(d) for d in fn.decorator_list): continue
            used={x.attr for x in ast.walk(fn) if isinstance(x,ast.Attribute) and isinstance(x.value,ast.Name) and x.value.id=='mod'}
            print(f,fn.name,'moved:',sorted(used&set(MOVE)),'other:',sorted(used-set(MOVE)))
    EOF
    python3 /tmp/b491/retest.py
Exit: 0
Output:
    rewrote tests/test_board.py
    rewrote tests/test_board_browser.py
    rewrote tests/test_factory_gate.py
    rewrote tests/test_factory_loop.py
    rewrote tests/test_factory_park.py
    rewrote tests/test_factory_ui.py
    rewrote tests/test_gate_queue.py
    rewrote tests/test_hand_gate.py
    rewrote tests/test_machine.py
    rewrote tests/test_metrics.py
    rewrote tests/test_suite_shape.py
    rewrote tests/test_train.py
    rewrote tests/test_unrun.py

### Call 47

Command:
    cd /tmp/b491 && sed -i '' "s/if not any('\"mod\"' in/if not any(\"'mod'\" in/" retest.py && grep -n "'mod'" retest.py && cd - >/dev/null && python3 /tmp/b491/retest.py
Exit: 0
Output:
    20:        if not any("'mod'" in ast.unparse(d) for d in fn.decorator_list): continue
    21:        used={x.attr for x in ast.walk(fn) if isinstance(x,ast.Attribute) and isinstance(x.value,ast.Name) and x.value.id=='mod'}
    tests/test_machine.py test_a_ticket_without_a_weight_reads_as_one_gate_slot moved: ['read_ticket'] other: []
    tests/test_machine.py test_a_ticket_with_a_bad_weight_is_refused moved: ['read_ticket'] other: []
    tests/test_machine.py test_a_heavy_step_is_not_starved_by_light_ones moved: ['take_plan'] other: []
    tests/test_machine.py test_a_step_does_not_wait_behind_one_that_cannot_start moved: ['take_plan'] other: []
    tests/test_machine.py test_a_nested_check_counts_only_what_could_start moved: ['take_plan'] other: []
    tests/test_machine.py test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back moved: ['step_weight', 'take_plan'] other: []
    tests/test_machine.py test_one_gate_fits_and_one_more_waits moved: ['step_weight', 'take_plan'] other: []
    tests/test_machine.py test_a_gate_with_no_turn_takes_slots_past_the_turns moved: ['gate_turns', 'slot_pick', 'take_plan'] other: []
    tests/test_machine.py test_a_fit_gate_never_takes_what_a_ticket_ahead_claims moved: ['take_plan'] other: []
    tests/test_machine.py test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind moved: ['take_plan'] other: []
    tests/test_machine.py test_a_nested_check_passes_a_gate_waiting_on_cores moved: ['take_plan'] other: []
    tests/test_gate_queue.py test_the_queue_orders_by_level_then_dependents_then_wait moved: ['queue_order'] other: []
    tests/test_gate_queue.py test_a_long_wait_counts_as_urgent moved: ['queue_order'] other: ['URGENT_AFTER']
    tests/test_gate_queue.py test_a_ticket_needs_a_turn_unless_it_says_false moved: ['read_ticket'] other: []
    tests/test_gate_queue.py test_a_ticket_without_a_cause_still_reads moved: ['read_ticket'] other: []
    tests/test_hand_gate.py test_a_path_no_line_can_hold_is_hashed_by_its_bytes moved: [] other: ['_hand_digests']
    tests/test_hand_gate.py test_a_failed_hash_object_falls_back_to_the_bytes moved: [] other: ['_hand_digests', 'subprocess']

### Call 48

Command:
    sed -n 90,110p tests/test_gate_queue.py
Exit: 75
Output:
    491-machine-module: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 49

Command:
    cat > /tmp/b491/edit_t2.py <<'EOF'
    def edit(p, pairs):
        s=open(p).read()
        for old,new,count in pairs:
            assert s.count(old)==count,(p,old,s.count(old))
            s=s.replace(old,new)
        open(p,'w',newline='\n').write(s)
    edit('tests/test_machine.py',[('@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])',
         '@pytest.mark.parametrize("mod", [factory.machine_pool, RECORDS], ids=["factory", "records"])',11)])
    edit('tests/test_gate_queue.py',[('@pytest.mark.parametrize("mod", [factory, records], ids=["factory", "records"])',
         '@pytest.mark.parametrize("mod", [factory.machine_pool, records], ids=["factory", "records"])',4),
        ('''    old = _ticket("o", "001-old", ago=mod.URGENT_AFTER)
        young = _ticket("y", "002-young", dependents=5, ago=mod.URGENT_AFTER - 1)''','''    old = _ticket("o", "001-old", ago=factory.URGENT_AFTER)
        young = _ticket("y", "002-young", dependents=5, ago=factory.URGENT_AFTER - 1)''',1)])
    edit('tests/test_hand_gate.py',[('''    assert _source_of("memory_pressure", sdlc) == _source_of("memory_pressure", factory)
    ''','''    theirs = _source_of("memory_pressure", factory.machine_pool)
        theirs = re.sub(r"(?<![\\w.])factory\\.(?!py\\b)", "", theirs)  # 491: the module's reach
        assert _source_of("memory_pressure", sdlc).split() == theirs.split()
    ''',1)])
    edit('tests/conftest.py',[('''    for script in _scripts_that_read_memory():
            monkeypatch.setattr(script, "memory_pressure", lambda: None)
    ''','''    for script in _scripts_that_read_memory():
            # 491: a `factory.py`'s reading is its `machine_pool.py`'s.
            monkeypatch.setattr(getattr(script, "machine_pool", script), "memory_pressure", lambda: None)
    ''',1)])
    EOF
    python3 /tmp/b491/edit_t2.py && grep -n "^import re\|^import" tests/test_hand_gate.py | head
Exit: 75
Output:
    491-machine-module: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 50

Command:
    python3 /tmp/b491/edit_t2.py && grep -n "^import re\|^import" tests/test_hand_gate.py | head
Exit: 2
Output:
    python3: can't open file '/tmp/b491/edit_t2.py': [Errno 2] No such file or directory

### Call 51

Command:
    python3 /tmp/b491/edit_t2.py && grep -n "^import" tests/test_hand_gate.py | head
Exit: 0
Output:
    9:import ast
    10:import hashlib
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import subprocess
    16:import sys
    17:import tempfile
    18:import threading

### Call 52

Command:
    echo "cpus=$SDLC_CPUS"; uv run --group dev ruff format tests/ && uv run --group dev ruff check tests/ plugins/ scripts/
Exit: 1
Output:
    3224 |     clock = iter([100.0, 102.0])
    3225 |     real = factory.time.monotonic
    3226 |     monkeypatch.setattr(factory.machine_pool, "_use_start", lambda: (factory.machine_pool._children_usage(), next(clock),
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^
    3227 |                                                         factory._utc_now()))  # fmt: skip
    3228 |     monkeypatch.setattr(factory.time, "monotonic", lambda: real())
         |

    E501 Line too long (121 > 100)
        --> tests/test_machine.py:3319:101
         |
    3317 |     clock = iter([100.0, 110.0])  # past `HISTORY_MIN_WALL`, so the history write is tried (375)
    3318 |     real_clock = factory.time.monotonic
    3319 |     monkeypatch.setattr(factory.machine_pool, "_use_start", lambda: (factory.machine_pool._children_usage(), next(clock),
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^
    3320 |                                                         factory._utc_now()))  # fmt: skip
    3321 |     ran = []
         |

    Found 14 errors.

### Call 53

Command:
    sed -n 4842,4846p tests/test_board.py; sed -n 4869,4873p tests/test_board.py; sed -n 960,980p tests/test_factory_gate.py; sed -n 185,200p tests/test_gate_queue.py
Exit: 75
Output:
    491-machine-module: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 54

Command:
    grep -n 'time.sleep(60)' -A1 tests/test_factory_gate.py
Exit: 0
Output:
    972:    time.sleep(60)
    973-"""
    --
    1021:    time.sleep(60)
    1022-"""

### Call 55

Command:
    uv run --group dev ruff format tests/ && uv run --group dev ruff check tests/ plugins/ scripts/
Exit: 75
Output:
    491-machine-module: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 56

Command:
    uv run --group dev ruff format tests/ && uv run --group dev ruff check tests/ plugins/ scripts/
Exit: 0
Output:
    179 files left unchanged
    All checks passed!

### Call 57

Command:
    uv run --group dev pytest -q -x tests/test_modules.py tests/test_gate_queue.py 2>&1 | tail -15
Exit: 75
Output:
    491-machine-module: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 58

Command:
    grep -n "^def \|^    \"\"\"" plugins/factory/scripts/machine_pool.py | head -120
Exit: 0
Output:
    1000:def memory_pressure() -> bool | None:
    1001:    """This machine's memory pressure (`pressure_of()`), None where it has no reading or reading
    1041:def figures_of(system: str, *texts: str) -> dict | None:
    1042:    """Memory `wanted` and `has`, in whole bytes, the `parts` of wanted and whether the kernel says
    1097:def memory_figures() -> dict | None:
    1098:    """This machine's memory wanted and has (`figures_of()`, 464 R2): None where it has no
    1140:def processes_of(text: str) -> list[dict] | None:
    1141:    """`PROCESS_LIST`'s output as `{pid, ppid, bytes, name}` a process (468 R1): `bytes` its rss
    1160:def memory_split(processes: list[dict], roots: set[int]) -> dict:
    1161:    """The factory's own share and the largest process outside it (468 R2): `own`, the bytes of
    1182:def outside_pressure(reading: dict | None) -> bool:
    1183:    """Whether a reading's memory pressure is outside the factory's own (468 R5): the one rule by
    1199:def process_list() -> list[dict] | None:
    1200:    """Every process now (`processes_of()` of one `PROCESS_LIST`, 468 R4), on macOS and Linux
    1217:def _factory_roots(where: Path) -> set[int]:
    1218:    """The pids of the factory's live steps (468 R3), each read only while its lock is held
    1241:def cpu_of(text: str) -> bool | None:
    1242:    """Whether `/proc/pressure/cpu`'s `text` says CPU is stalled: its `some avg10` of `CPU_PSI` or
    1254:def cpu_reading() -> dict | None:
    1255:    """This machine's CPU now (366 R3): `{"load": float, "stalled": bool}`, `load` from

### Call 59

Command:
    cat > /tmp/b491/r12.py <<'EOF'
    import re,sys
    sys.path.insert(0,'/tmp/b491')
    from names import MOVE
    alt='|'.join(sorted(MOVE,key=len,reverse=True))
    for p in ('scripts/sdlc.py','scripts/factory_records.py','scripts/board.py'):
        t=open(p).read().split('\n')
        for i,l in enumerate(t,1):
            if 'factory.py' in l and (re.search(rf'\b({alt})\b',l) or re.search(rf'\b({alt})\b',t[i] if i<len(t) else '') or re.search(rf'\b({alt})\b',t[i-2])):
                print(p,i,l.strip())
    EOF
    python3 /tmp/b491/r12.py
Exit: 0
Output:
    scripts/sdlc.py 4016 """`factory.py`'s `machine_share()`: the usable cores times `weight` over `slots`, never
    scripts/sdlc.py 4022 # does (237 R10): copies of `factory.py`'s (`MEMORY_POLL`, `MEMORY_PSI`, `MEMORY_FREE`,
    scripts/sdlc.py 4128 `factory.py`'s `_machine()` reads it (355 R14): `slots`, `[machine] slots` else the usable
    scripts/sdlc.py 4382 """`factory.py`'s `_drop_pair()`: a ticket's or a hold's `content` first, then its `lock` let
    scripts/sdlc.py 4398 """`factory.py`'s `_drop_ticket()`: the ticket's content first, then its lock let go and its
    scripts/sdlc.py 4576 """`factory.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,
    scripts/sdlc.py 4597 """`factory.py`'s `_note_cause()`: rewrite ticket `token` with why it waits (`slots` or
    scripts/sdlc.py 4610 """`factory.py`'s `_take_hold()`: keep `hold` beside the hand gate's slots (374 R14), in the
    scripts/sdlc.py 4635 """`factory.py`'s `_take_place()`: the slots `factory_records.take_plan()` gives ticket `mine`
    scripts/sdlc.py 4650 block, as `factory.py`'s `machine_slots()` does for a gate, and yield the first slot held (`k`)
    scripts/factory_records.py 2691 # locks, under `factory.py`'s names; `read_ticket()`, `read_urgent()` and `queue_order()` are
    scripts/factory_records.py 2711 """`factory.py`'s `read_ticket()`: a ticket's fields, or None for one that won't read; one
    scripts/factory_records.py 2743 """`factory.py`'s `step_weight()`: the slots a step of `kind` takes from a pool of `slots`."""
    scripts/factory_records.py 2756 """`factory.py`'s `gate_turns()`: the one slot every gate on its fixed weight holds; a gate
    scripts/factory_records.py 2762 """`factory.py`'s `slot_range()`: the slots a ticket of `kind` may lock."""
    scripts/factory_records.py 2771 """`factory.py`'s `slot_pick()`: the slots of `left` a ticket of `kind` would take; a gate
    scripts/factory_records.py 2789 """`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits;
    scripts/factory_records.py 2807 """`factory.py`'s `read_urgent()`: the changes marked urgent; none when it won't read."""
    scripts/factory_records.py 2817 """`factory.py`'s `queue_order()`: the tickets in the order a freed slot goes to them, each a
    scripts/factory_records.py 2958 # The parts of memory wanted a reading may name (464 R4), as `factory.py`'s `figures_of()` names

### Call 60

Command:
    cat > /tmp/b491/r12fix.py <<'EOF'
    import re,sys
    sys.path.insert(0,'/tmp/b491')
    from names import MOVE
    alt='|'.join(sorted(MOVE,key=len,reverse=True))
    pat=re.compile(rf"`factory\.py`'s(\s+(?:#\s*)?)`({alt})\(\)`")
    for p in ('scripts/sdlc.py','scripts/factory_records.py'):
        s=open(p).read()
        n,k=pat.subn(r"`machine_pool.py`'s\1`\2()`",s)
        print(p,k)
        open(p,'w',newline='\n').write(n)
    old="""    or more as written, else None, which an older writer's hold is. `factory.py` and
        `factory_records.py` hold the same source, pinned by `tests/test_modules.py`.\"\"\""""
    new="""    or more as written, else None, which an older writer's hold is. `machine_pool.py` and
        `factory_records.py` hold the same source, pinned by `tests/test_modules.py`.\"\"\""""
    for p in ('scripts/factory_records.py','plugins/factory/scripts/machine_pool.py'):
        s=open(p).read(); assert s.count(old)==1,p; open(p,'w',newline='\n').write(s.replace(old,new))
    EOF
    python3 /tmp/b491/r12fix.py && python3 /tmp/b491/r12.py && uv run --group dev ruff check scripts/ plugins/
Exit: 1
Output:
    4633 |     fds: list[int], queue: list[dict], mine: str, machine: dict
    4634 | ) -> tuple[list[int] | None, list[int]]:
    4635 |     """`machine_pool.py`'s `_take_place()`: the slots `factory_records.take_plan()` gives ticket `mine`
         |                                                                                                     ^^^
    4636 |     now, held, and every slot found free; the rest let go."""
    4637 |     free = [k for k, fd in enumerate(fds) if _try_lock(fd)]
         |

    E501 Line too long (104 > 100)
        --> scripts/sdlc.py:4650:101
         |
    4648 | ) -> Iterator[tuple[int | None, float]]:
    4649 |     """Hold a gate's weight in the machine's pool (`machine`, `_machine_at()`'s) for the `with`
    4650 |     block, as `machine_pool.py`'s `machine_slots()` does for a gate, and yield the first slot held (`k`)
         |                                                                                                     ^^^^
    4651 |     and the seconds waited (0.0 for none). It waits its turn in the gate queue (309 R14): a
    4652 |     `normal` gate ticket of its weight with its dependents (`_hand_dependents()`), its slots taken
         |

    Found 8 errors.

### Call 61

Command:
    python3 /tmp/b491/rewrap.py && uv run --group dev ruff check scripts/ plugins/ tests/ && uv run --group dev ruff format --check scripts/ plugins/ tests/
Exit: 1
Output:
    E501 Line too long (101 > 100)
        --> scripts/sdlc.py:4611:101
         |
    4609 | def _take_hold(common: Path, hold: dict) -> tuple[str | None, int | None]:
    4610 |     """`machine_pool.py`'s `_take_hold()`: keep `hold` beside the hand gate's slots (374 R14), in
    4611 |     the factory's shape, so the board counts them in `used`: its lock (`HOLD_LOCK`) taken first, then
         |                                                                                                     ^
    4612 |     its content (`HOLD_NAME`) written. Its token and the lock's descriptor, or `(None, None)`,
    4613 |     having removed what it made, when it couldn't be kept: no hold is never a failed gate. Only
         |

    Found 1 error.

### Call 62

Command:
    uv run --group dev ruff check scripts/ plugins/ tests/ && uv run --group dev ruff format --check scripts/ plugins/ tests/ && uv run --group dev pytest -q -x tests/test_modules.py tests/test_gate_queue.py
Exit: 1
Output:
    242 files already formatted
    ........................................F
    =================================== FAILURES ===================================
    ________________ test_the_docs_point_to_the_machine_pool_module ________________

        def test_the_docs_point_to_the_machine_pool_module() -> None:
            """491 R11: the factory README and AGENTS.md name `machine_pool.py` and leave the machine's
            rules to its docstring: neither names a function it defines but the eight they named before."""
            functions = set(_functions(_tree(MACHINE_PY))) - MACHINE_DOC_NAMES
            for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
                text = path.read_text(encoding="utf-8")
    >           assert "machine_pool.py" in text, f"{path.name} doesn't name machine_pool.py"
    E           AssertionError: README.md doesn't name machine_pool.py
    E           assert 'machine_pool.py' in '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of it

    tests/test_modules.py:848: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_docs_point_to_the_machine_pool_module
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 40 passed in 5.45s

### Call 63

Command:
    grep -n "holding.py" plugins/factory/README.md AGENTS.md docs/CONTRIBUTING.md | cut -c1-260
Exit: 0
Output:
    plugins/factory/README.md:1536:in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    AGENTS.md:494:`plugins/factory/scripts/holding.py`, its docstring their rules, loaded and bound the same way;

### Call 64

Command:
    sed -n 1525,1545p plugins/factory/README.md; grep -n "machine_slots()\|One machine budget\|^## \|^### " plugins/factory/README.md | head -60
Exit: 75
Output:
    491-machine-module: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 65

Command:
    grep -n "factory\.py" plugins/factory/MACHINE.md; uv run --group dev pytest -q tests/test_modules.py tests/test_gate_queue.py 2>&1 | tail -5
Exit: 0
Output:
    21:`factory.py check`, a `precheck` and an `accept` weigh a large share of the pool. An agent weighs
    80:   `factory.py urgent`, or a `normal` step that has waited long enough), then `normal`;

    <path-to-clone>/.claude/worktrees/491-machine-module/tests/test_gate_queue.py:1072: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints
    1 failed, 284 passed in 49.14s

### Call 66

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_machine.py tests/test_hand_gate.py 2>&1 | tail -15
Exit: 0
Output:
        def _until(what) -> None:
            end = time.monotonic() + 20
            while not what():
    >           assert time.monotonic() < end, "timed out waiting"
    E           AssertionError: timed out waiting
    E           assert 782539.551339958 < 782539.500366583
    E            +  where 782539.551339958 = <built-in function monotonic>()
    E            +    where <built-in function monotonic> = time.monotonic

    tests/test_hand_gate.py:1332: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_no_slot_function_takes_gate_jobs - Attribu...
    FAILED tests/test_machine.py::test_a_hold_says_how_it_was_admitted - Attribut...
    FAILED tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn - Assertion...
    3 failed, 519 passed in 146.87s (0:02:26)

### Call 67

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_no_slot_function_takes_gate_jobs tests/test_machine.py::test_a_hold_says_how_it_was_admitted 2>&1 | grep -E "^E |test_machine.py:[0-9]+" | head -20
Exit: 0
Output:
    E               AttributeError: module 'factory_under_test' has no attribute 'step_weight'
    tests/test_machine.py:185: AttributeError
    E           AttributeError: module 'factory_under_test' has no attribute 'read_hold'
    tests/test_machine.py:3610: AttributeError

### Call 68

Command:
    sed -n 170,190p tests/test_machine.py; sed -n 3600,3615p tests/test_machine.py
Exit: 0
Output:
            assert "gate_jobs" not in inspect.signature(getattr(factory, name)).parameters, name
        assert factory.machine_pool.machine_of(12) == {"slots": 12, "gate_weight": 9}
        assert list(factory.machine_pool.gate_turns(12)) == [0] and list(
            factory.machine_pool.gate_turns(1)
            fit = _mine(root, "008-x")
        with factory.machine_pool.machine_slots(root, machine, "008-x", "agent", record=record):
            by_weight = _mine(root, "008-x")
        assert (fit["admitted"], fit["cores"], fit["weight"]) == ("fit", 3.0, 3), fit
        assert (by_weight["admitted"], by_weight["cores"]) == ("weight", 1), by_weight
        if factory.machine_pool._children_usage() is not None:  # no accounting writes no row (360 R5)
            assert [r["admitted"] for r in _use_rows(record)] == ["fit", "weight"]
        old = {"change": "009-old", "kind": "gate", "step": "gate", "weight": 4, "slots": [0, 1, 2, 3],
               "since": 1.0}  # fmt: skip
        for mod in (factory, RECORDS):
            got = mod.read_hold(json.dumps(old))
            assert (got["admitted"], got["cores"]) == ("weight", None), got
            odd = mod.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))
            assert (odd["admitted"], odd["cores"]) == ("weight", None), odd
        where = _common(root)
        (where / factory.HOLD_NAME.format("1-old")).write_text(json.dumps(old))

### Call 69

Command:
    grep -n "in (factory, \|getattr(factory, name)\|in \[factory, " tests/*.py | grep -v test_modules.py
Exit: 0
Output:
    tests/test_board.py:515:        assert getattr(sdlc.factory_records, name).pattern == getattr(factory, name).pattern, name
    tests/test_board.py:1131:        assert getattr(sdlc.factory_records, name).pattern == getattr(factory, name).pattern, name
    tests/test_board.py:2806:        assert getattr(sdlc.factory_records, name).pattern == getattr(factory, name).pattern, name
    tests/test_gate_queue.py:146:        assert getattr(records, name) == getattr(factory, name), name
    tests/test_hand_gate.py:351:        assert getattr(sdlc.factory_records, name).pattern == getattr(factory, name).pattern, name
    tests/test_hand_gate.py:353:        assert getattr(sdlc, name) == getattr(factory, name), name
    tests/test_hand_gate.py:355:        assert getattr(sdlc.factory_records, name) == getattr(factory, name), name
    tests/test_hand_gate.py:1262:        assert getattr(sdlc, name) == getattr(factory, name), name
    tests/test_land.py:2426:        assert getattr(sdlc, name) == getattr(factory, name), name
    tests/test_land.py:5621:    for mod in (factory, sdlc):
    tests/test_machine.py:183:    for mod in (factory, RECORDS):
    tests/test_machine.py:187:        assert "gate_jobs" not in inspect.signature(getattr(factory, name)).parameters, name
    tests/test_machine.py:354:        assert getattr(RECORDS, name) == getattr(factory, name), name
    tests/test_machine.py:698:        monkeypatch.setattr(factory, name, _spy(records, name, getattr(factory, name)))
    tests/test_machine.py:3609:    for mod in (factory, RECORDS):
    tests/test_metrics.py:1332:        assert getattr(sdlc.factory_records, name).pattern == getattr(factory, name).pattern, name
    tests/test_metrics.py:1340:        assert getattr(sdlc.factory_records, name).pattern == getattr(factory, name).pattern, name
    tests/test_windows.py:649:    for path in (factory, SDLC_PY):
    tests/test_windows.py:752:    for copy in (factory, tracker):

### Call 70

Command:
    sed -n 690,702p tests/test_machine.py; sed -n 5615,5625p tests/test_land.py
Exit: 0
Output:
        monkeypatch.setattr(
            factory, "_claude", lambda argv, cwd: ran.append(argv) or (0, [BUILT], None, None)
        )
        for name in ("_record_land", "_record_mend"):
            monkeypatch.setattr(factory, name, _spy(records, name, getattr(factory, name)))
        before = _files(folder)
        with ExitStack() as stack:
            _hold_all(stack, root, 4)
            code, out = _run(capsys, factory.cmd_agent, root, "008", task, role, None)
        run = "<" * 7
        quoted = f'## [2026-11-17-51] [bug] A resolve refuses "{run}"\n\nif "{run}" in text:\n'
        sources = [Path(sdlc.__file__), Path(factory.__file__)]
        sources += [Path(sdlc.__file__), Path(factory.__file__)]
        texts = [quoted, "a heading\n========\n", *(p.read_text(encoding="utf-8") for p in sources)]
        real = [f"{run} HEAD\nours\n", "ours\n=======\ntheirs\n", f"theirs\n{'>' * 7} abc1234\n"]
        for mod in (factory, sdlc):
            for text in texts:
                assert not mod.CONFLICT_MARKER_RE.search(text), (mod.__name__, text[:60])
            for text in real:
                assert mod.CONFLICT_MARKER_RE.search(text), (mod.__name__, text)

### Call 71

Command:
    uv run --group dev ruff format tests/test_machine.py && uv run --group dev pytest -q tests/test_machine.py::test_no_slot_function_takes_gate_jobs tests/test_machine.py::test_a_hold_says_how_it_was_admitted tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn 2>&1 | tail -5
Exit: 0
Output:
    1 file left unchanged

    tests/test_hand_gate.py:1332: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn - Assertion...
    1 failed, 2 passed in 21.78s

### Call 72

Command:
    uv run --group dev ruff check tests/ && uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn 2>&1 | tail -3
Exit: 0
Output:
    All checks passed!
    .                                                                        [100%]
    1 passed in 3.27s

### Call 73

Command:
    grep -n "def test_every_core_module_is_a_windows_script" -A12 tests/test_windows.py; grep -n "FILES\|def test_" tests/test_function_heat.py | head -20; grep -n "def test_\|UNTRIGGERED\|def loads" tests/test_round_gate.py | head -20
Exit: 0
Output:
    29:def test_left_out_with_no_changed_paths_given_is_nothing() -> None:
    34:def test_left_out_is_every_file_none_of_whose_triggers_changed() -> None:
    65:def test_left_out_matches_whole_paths_only() -> None:
    71:def test_deselect_drops_only_the_tmp_path_tests_of_a_left_out_file() -> None:
    113:def test_a_round_collects_a_files_tests_only_when_its_trigger_changed() -> None:
    136:def test_rest_and_round_split_the_suite(changed) -> None:
    146:def test_rest_with_nothing_left_out_exits_0() -> None:
    167:def test_check_rest_runs_pytest_alone(tmp_path: Path) -> None:
    175:def test_check_refuses_an_unknown_argument() -> None:
    223:def test_check_puts_the_suite_temp_files_under_sdlc_scratch(tmp_path: Path) -> None:
    233:def test_check_leaves_the_temp_folder_alone_without_sdlc_scratch(tmp_path: Path) -> None:
    242:def test_check_refuses_an_sdlc_scratch_that_is_no_folder(tmp_path: Path) -> None:
    254:def test_every_trigger_path_exists() -> None:
    257:    named = {*round_gate.TRIGGERS, *round_gate.UNTRIGGERED}
    280:def loads(path: Path, follow: tuple[str, ...] = (), tests: Path = TESTS) -> set[str]:
    323:def test_every_load_of_a_left_out_file_is_named() -> None:
    325:    triggers or named in `UNTRIGGERED` with its reason, so a new dependency is a choice made here,
    331:            if p not in triggers and p not in round_gate.UNTRIGGERED
    341:def test_the_load_scan_can_fail(tmp_path) -> None:
    351:        "def test_x():\n"

### Call 74

Command:
    sed -n 150,165p tests/test_function_heat.py; sed -n 1,28p tests/test_function_heat.py | grep -n "import\|^heat\|ROOT"
Exit: 0
Output:
        """299: every module split out of `factory.py` stays in the retrospective's heat indicator."""
        found = {
            p.relative_to(ROOT).as_posix()
            for p in (ROOT / "plugins" / "factory" / "scripts").glob("*.py")
        }
        assert not found - set(heat.FILES), sorted(found - set(heat.FILES))
    6:from __future__ import annotations
    8:import importlib.util
    9:import json
    10:import subprocess
    11:import sys
    12:from pathlib import Path
    14:import pytest
    16:ROOT = Path(__file__).resolve().parents[1]
    17:SCRIPT = ROOT / ".sdlc" / "function-heat.py"
    18:_spec = importlib.util.spec_from_file_location("sdlc_function_heat_test", SCRIPT)
    19:heat = importlib.util.module_from_spec(_spec)
    22:_retro_spec = importlib.util.spec_from_file_location(
    23:    "sdlc_retro_heat_test", ROOT / "scripts" / "retro.py"
    25:retro = importlib.util.module_from_spec(_retro_spec)

### Call 75

Command:
    uv run --group dev pytest -q tests/test_windows.py tests/test_function_heat.py tests/test_round_gate.py tests/test_git_reads.py 2>&1 | tail -12
Exit: 0
Output:
    E
    E         Left contains 3 more items, first extra item: 'machine_pool.py:memory_pressure'
    E         Use -v to get more diff

    tests/test_git_reads.py:314: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_every_script_is_a_windows_script - Asserti...
    FAILED tests/test_windows.py::test_every_factory_script_is_checked_for_windows
    FAILED tests/test_function_heat.py::test_heat_reads_every_factory_module - As...
    FAILED tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    5 failed, 330 passed in 23.77s

### Call 76

Command:
    python3 /tmp/b491/lists.py && uv run --group dev ruff check tests/ .sdlc/ && uv run --group dev pytest -q tests/test_windows.py tests/test_function_heat.py tests/test_round_gate.py tests/test_git_reads.py 2>&1 | tail -8
Exit: 1
Output:
    E501 Line too long (102 > 100)
       --> tests/test_git_reads.py:208:101
        |
    206 |     ("machine_pool.py", "memory_pressure"): "the platform's memory-pressure reader, no git",
    207 |     ("machine_pool.py", "memory_figures"): "the platform's memory figures (464), no git",
    208 |     ("machine_pool.py", "process_list"): "`ps`, the process list under memory pressure (468), no git",
        |                                                                                                     ^^
    209 |     ("factory.py", "_stop"): "`taskkill`, ending the dev server `shots` started",
    210 |     ("landing.py", "_kill_group"): "`taskkill`, ending a timed-out probe",
        |

    Found 1 error.

### Call 77

Command:
    uv run --group dev ruff check tests/ .sdlc/ && uv run --group dev pytest -q tests/test_windows.py tests/test_function_heat.py tests/test_round_gate.py tests/test_git_reads.py 2>&1 | tail -8
Exit: 0
Output:
    All checks passed!
    E       assert (21619 + 1) < 20000
    E        +  where 21619 = len('{"name": "scripts/sdlc.py::_findings_from_text", "value": 1000000, "unit": "commits"}\n{"name": "scripts/sdlc.py::_fi...it": "commits"}\n{"name": "plugins/factory/scripts/autopilot.py::unbuilt_defaults", "valu
    E        +  and   20000 = retro.EVIDENCE_LIMIT

    tests/test_function_heat.py:133: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit
    1 failed, 337 passed in 23.57s

### Call 78

Command:
    uv run --group dev pytest -q tests/test_function_heat.py 2>&1 | tail -3
Exit: 75
Output:
    491-machine-module: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 79

Command:
    uv run --group dev pytest -q tests/test_function_heat.py 2>&1 | tail -3
Exit: 0
Output:
    .........                                                                [100%]
    9 passed in 0.81s

### Call 80

Command:
    grep -rn "TOP\b.*11\|11 functions\|top 11\|top eleven" --include=*.py --include=*.md --include=*.toml . 2>/dev/null | grep -v "^./.venv\|^./.sdlc/work/491-machine-module" | head
Exit: 0
Output:
    .sdlc/work/491-machine-module/runs/spec-questions.md:11:- **Left open: the heat indicator's `TOP`.** If ten files no longer fit `EVIDENCE_LIMIT`, `TOP` drops below 11. That changes which rows the next retrospective compares.
    .sdlc/work/491-machine-module/spec.md:113:`.sdlc/function-heat.py` prints `TOP` = 11 functions per file. If `test_this_repos_rows_stay_under_the_evidence_limit` fails once the module is a tenth file, `TOP` drops to the largest value that pa
    .sdlc/work/491-machine-module/runs/spec-draft.md:113:`.sdlc/function-heat.py` prints `TOP` = 11 functions per file. If `test_this_repos_rows_stay_under_the_evidence_limit` fails once the module is a tenth file, `TOP` drops to the largest va

### Call 81

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_gate.py tests/test_factory_park.py tests/test_unrun.py tests/test_factory_ui.py tests/test_suite_shape.py tests/test_metrics.py tests/test_factory_sweep.py tests/test_board_browser.py 2>&1 | tail -8
Exit: 75
Output:
    491-machine-module: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 82

Command:
    uv run --quiet python .sdlc/work/491-machine-module/move_check.py
Exit: 0
Output:
    against HEAD: 671 definitions, 0 problems

### Call 83

Command:
    uv run --quiet python .sdlc/work/491-machine-module/reach_check.py
Exit: 0
Output:
    against HEAD: 93 files, 0 problems

### Call 84

Command:
    uv run --quiet python -B -c "
    import sys; sys.path.insert(0, '.sdlc/work/491-machine-module')
    import reach_check as r
    r.EXEMPT.clear()
    sys.exit(r.main())
    "
Exit: 1
Output:
    tests/conftest.py: no_memory_reading changed
    tests/test_gate_queue.py: test_a_long_wait_counts_as_urgent, test_the_machine_doc_quotes_what_the_code_prints changed
    tests/test_hand_gate.py: WAIT_TURN, test_the_memory_copies_are_the_factorys changed
    against HEAD: 93 files, 3 problems

### Call 85

Command:
    grep -qF 'plugins/factory/scripts/machine_pool.py' plugins/factory/MACHINE.md && ! grep -qF 'plugins/factory/scripts/factory.py' plugins/factory/MACHINE.md && ! cat scripts/sdlc.py scripts/factory_records.py | tr -s '[:space:]' ' ' | grep -qE '`factory\.py`.s `(_machine|machine_of|step_weight|read_ticket|read_urgent|queue_order|gate_turns|slot_range|slot_pick|take_plan|gate_dependents|_take_ticket|_drop_ticket|_drop_pair|_live_tickets|gate_queue_at|_take_place|_slots_text|_use_text|_place_line|machine_slots|_whole|read_hold|_note_cause|_note_ticket|_take_hold|_clear_dead_holds|_append_wait|_children_usage|_use_start|_use_end|_append_history|_history_rows|usable_cores|machine_share|held_weight|_row_cores|measured_cores|fit_weight|_read_cpu|_cpu_busy|_waiting_cores|_read_memory|_short_of_memory|pressure_of|memory_pressure|figures_of|memory_figures|processes_of|memory_split|outside_pressure|process_list|_factory_roots|cpu_of|cpu_reading)\(\)`'
Exit: 0
Output:
    (Bash completed with no output)

### Call 86

Command:
    git show HEAD:scripts/sdlc.py | tr -s '[:space:]' ' ' | grep -cE '`factory\.py`.s `(machine_slots|_take_hold|usable_cores|_drop_pair)\(\)`'
Exit: 0
Output:
    1

### Call 87

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_gate.py tests/test_factory_park.py tests/test_unrun.py tests/test_factory_ui.py tests/test_suite_shape.py tests/test_metrics.py tests/test_factory_sweep.py tests/test_board_browser.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 26%]
    ........................................................................ [ 40%]
    ........................................................................ [ 53%]
    ........................................................................ [ 66%]
    ........................................................................ [ 80%]
    ........................................................................ [ 93%]
    ....................................                                     [100%]
    540 passed in 445.24s (0:07:25)

### Call 88

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 491
Exit: 1
Output:
    unformatted: File would be reformatted
      --> .sdlc/work/491-machine-module/reach_check.py:49:13
       |
    48 |     tree = undoc(ast.parse(text.replace("factory.machine_pool", "factory")))
       -     return [
       -         (key(n), ast.dump(n)) for n in tree.body if (name, key(n)) not in EXEMPT
       -     ]
    49 +     return [(key(n), ast.dump(n)) for n in tree.body if (name, key(n)) not in EXEMPT]
    50 |
    --------------------------------------------------------------------------------
    65 |         olds, news = dict(a), dict(b)
       -         changed = sorted(
       -             str(k) for k in set(olds) | set(news) if olds.get(k) != news.get(k)
       -         )
    66 +         changed = sorted(str(k) for k in set(olds) | set(news) if olds.get(k) != news.get(k))
    67 |         problems.append(f"tests/{name}: {', '.join(changed) or 'order'} changed")
       |

    2 files would be reformatted, 431 files already formatted

### Call 89

Command:
    uv run --group dev ruff format .sdlc/work/491-machine-module/ && uv run --group dev ruff check .sdlc/work/491-machine-module/
Exit: 0
Output:
    2 files reformatted, 7 files left unchanged
    All checks passed!
    [This command modified 2 files you've previously read: .sdlc/work/491-machine-module/move_check.py, .sdlc/work/491-machine-module/reach_check.py. Call Read before editing.]

### Call 90

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 491
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/491-machine-module/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 91

Command:
    git status --short && wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
     M tests/test_board_browser.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_park.py
     M tests/test_factory_ui.py
     M tests/test_gate_queue.py
     M tests/test_git_reads.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_suite_shape.py
     M tests/test_train.py
     M tests/test_unrun.py
     M tests/test_windows.py
    ?? .sdlc/work/491-machine-module/
    ?? plugins/factory/scripts/machine_pool.py
       14382 plugins/factory/scripts/factory.py
        1328 plugins/factory/scripts/machine_pool.py
       15710 total

## Run 2

Session: 909dc5f6-e2bb-470e-a02d-ad2772d4d1cb
Task: mend
Replaced: a422fb45f324b267

### Call 1

Command:
    uv run --group dev pytest -q tests/test_function_heat.py
Exit: 0
Output:
    .........                                                                [100%]
    9 passed in 0.76s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 3.22s

### Call 3

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_gate.py tests/test_factory_park.py tests/test_unrun.py tests/test_factory_ui.py tests/test_suite_shape.py tests/test_metrics.py tests/test_factory_sweep.py tests/test_board_browser.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 40%]
    ........................................................................ [ 53%]
    ........................................................................ [ 66%]
    ........................................................................ [ 80%]
    ........................................................................ [ 93%]
    ....................................                                     [100%]
    540 passed in 174.73s (0:02:54)

