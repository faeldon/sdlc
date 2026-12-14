# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f22e027f-95f8-456d-af38-3de294c4e335
Task: build

### Call 1

Command:
    ls .sdlc/work/370-gates-share-the-turn && cat .sdlc/work/370-gates-share-the-turn/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Verification

    Run unattended:
    - `./check.sh` is green: ruff check, `ruff format --check`, pytest across the machine's cores, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py -n auto` passes. This includes the new tests in R1–R10 and the unchanged R4, R6, R7 and R9 tests.
    - `uv run --group dev pytest -q -m portable` passes. The pure `slot_pick` / `take_plan` / `read_ticket` tests are marked `portable`.
    - The `checks.md` section for R11 passes through `sdlc.py accept`.

    The person's, on a real run:
    1. Start two factory builds whose gates have at least 5 measured runs each, on a machine with a CPU reading, with the default `gate_jobs`. Healthy:
       - the second gate starts while the first runs, with no `waiting for a gate slot` line (a `waiting for cores` line is fine);
       - `status`'s `Machine:` line shows both under `by measured fit`.

       This is 366's Verification step 2, "Gates sometimes run two at once".
    2. While a factory gate admitted by fit runs, start `sdlc.py gate` by hand. Healthy: it takes its turn and the rest of its fixed weight once those slots are free, and never waits past its 30 minutes while slots are free.

    ?? .sdlc/work/370-gates-share-the-turn/
    149c7b8d Close 368-undone-wrapped-lines
    78d04383 Read a wrapped `- UNDONE:` line's disposition, as a wrapped `- RECOVER:` is read
    735c44c0 Close 366-admit-by-measured-fit

### Call 2

Command:
    F=plugins/factory/scripts/factory.py; wc -l $F scripts/factory_records.py; grep -n "def gate_turns\|def slot_pick\|def slot_range\|def take_plan\|def machine_slots\|def read_ticket\|def _take_ticket\|def _note_ticket\|def _gate_jobs_warning\|def queue_order" $F scripts/factory_records.py scripts/sdlc.py
Exit: 0
Output:
       11412 plugins/factory/scripts/factory.py
        2328 scripts/factory_records.py
       13740 total
    scripts/factory_records.py:1825:def read_ticket(text: str) -> dict | None:
    scripts/factory_records.py:1865:def gate_turns(slots: int, gate_jobs: int) -> range:
    scripts/factory_records.py:1870:def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
    scripts/factory_records.py:1877:def slot_pick(kind: str, weight: int, left: set[int], slots: int, gate_jobs: int) -> list[int]:
    scripts/factory_records.py:1892:def take_plan(
    scripts/factory_records.py:1917:def queue_order(tickets: list[dict], urgent: set[str], now: float) -> list[dict]:
    plugins/factory/scripts/factory.py:1002:def _gate_jobs_warning(root: Path, value: object) -> str:
    plugins/factory/scripts/factory.py:4883:def read_ticket(text: str) -> dict | None:
    plugins/factory/scripts/factory.py:4925:def queue_order(tickets: list[dict], urgent: set[str], now: float) -> list[dict]:
    plugins/factory/scripts/factory.py:4946:def gate_turns(slots: int, gate_jobs: int) -> range:
    plugins/factory/scripts/factory.py:4952:def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
    plugins/factory/scripts/factory.py:4962:def slot_pick(kind: str, weight: int, left: set[int], slots: int, gate_jobs: int) -> list[int]:
    plugins/factory/scripts/factory.py:4980:def take_plan(
    plugins/factory/scripts/factory.py:5037:def _take_ticket(
    plugins/factory/scripts/factory.py:5162:def _note_ticket(where: Path, token: <redacted>, **fields: object) -> None:
    plugins/factory/scripts/factory.py:5509:def machine_slots(
    scripts/sdlc.py:3904:def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; sed -n 995,1025p $F; echo ----; sed -n 4860,5200p $F
Exit: 0
Output:
        _READING.clear()
        short = _short_of_memory()
        pressure = _READING.pop("pressure", short)
        with suppress(OSError):
            _record_write(where / MACHINE_READING, json.dumps({"pressure": pressure, "at": _utc_now()}))
        return short


    def _take_hold(where: Path, hold: dict) -> tuple[str | None, int | None]:
        """Keep `hold` beside the slots (359 R4): its lock taken first, then its content written.
        Its token and the lock's descriptor, or `(None, None)` when it couldn't be kept."""
        token = <redacted>
        lock = where / HOLD_LOCK.format(token)
        try:
            fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
        except OSError:
            return None, None
        try:
            _try_lock(fd)
            _record_write(where / HOLD_NAME.format(token), json.dumps(hold))

### Call 4

Command:
    F=plugins/factory/scripts/factory.py; sed -n 5500,5760p $F
Exit: 0
Output:
        load, stalled = reading.get("load"), reading.get("stalled")
        if isinstance(load, bool) or not isinstance(load, int | float) or load != load:
            return None
        if load in (float("inf"), float("-inf")) or not isinstance(stalled, bool):
            return None
        return {"load": float(load), "stalled": stalled}


    def _cpu_busy(where: Path, reading: dict, slots: int) -> float | None:
        """The cores in use now, for a step admitted by fit (366 R6, R7): the larger of the load and
        the cores every other live hold declares (`read_hold()`'s, an older writer's estimated from
        its weight, R12). None while no other live hold exists: a lone step waits on CPU only behind a
        step ahead in line waiting for cores (`_waiting_cores()`)."""
        head, tail = HOLD_NAME.split("{}")
        total, found = 0.0, False
        try:
            paths = sorted(where.glob(HOLD_GLOB))
        except OSError:
            paths = []
        for path in paths:

### Call 5

Command:
    F=plugins/factory/scripts/factory.py; sed -n 5440,5507p $F; grep -n "slot_pick\|take_plan\|read_ticket\|gate_turns" $F scripts/*.py | grep -v "^.*def "
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4993:        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs)
    plugins/factory/scripts/factory.py:5351:            ticket = read_ticket(path.read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py:5497:    """The slots `take_plan()` gives ticket `mine` now, held, and every slot found free: each slot
    plugins/factory/scripts/factory.py:5501:    plan = take_plan(queue, mine, set(free), slots, gate_jobs, strict)
    plugins/factory/scripts/factory.py:5520:    the dependents `gate_dependents()` counts once, and takes its slots only when `take_plan()`
    plugins/factory/scripts/factory.py:5623:            mine = slot_pick(kind, need, set(free), slots, jobs)
    scripts/factory_records.py:1806:# locks, under `factory.py`'s names; `read_ticket()`, `read_urgent()` and `queue_order()` are
    scripts/factory_records.py:1808:# `take_plan()`, which slots a step takes from the machine's pool (355), by
    scripts/factory_records.py:1826:    """`factory.py`'s `read_ticket()`: a ticket's fields, or None for one that won't read; one
    scripts/factory_records.py:1866:    """`factory.py`'s `gate_turns()`: the slots one of which every gate holds."""
    scripts/factory_records.py:1878:    """`factory.py`'s `slot_pick()`: the slots of `left` a ticket of `kind` would take."""
    scripts/factory_records.py:1881:    turns = gate_turns(slots, gate_jobs)
    scripts/factory_records.py:1895:    """`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits."""
    scripts/factory_records.py:1898:        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs)
    scripts/sdlc.py:3455:# (`step_weight()`, `slot_range()`, `take_plan()`). The wait's limit is the hand gate's own: the
    scripts/sdlc.py:3813:            ticket = records.read_ticket(path.read_text(encoding="utf-8"))
    scripts/sdlc.py:3935:    """`factory.py`'s `_take_place()`: the slots `factory_records.take_plan()` gives ticket `mine`
    scripts/sdlc.py:3938:    plan = factory_records.take_plan(queue, mine, set(free), machine["slots"], machine["gate_jobs"])
    scripts/sdlc.py:3953:    only when `factory_records.take_plan()` gives them, its ticket gone once it holds them and on
    scripts/sdlc.py:3983:            mine = factory_records.slot_pick("gate", need, set(free), slots, machine["gate_jobs"])

### Call 6

Command:
    sed -n 1800,1915p scripts/factory_records.py; sed -n 5335,5365p plugins/factory/scripts/factory.py
Exit: 0
Output:
            token = <redacted> : -len(tail)]
            if token != mine and not _ticket_alive(where / TICKET_LOCK.format(token)):
                _drop_ticket(where, token, None)
                continue
            try:
                ticket = read_ticket(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                ticket = None
            if ticket is not None:
                out.append({**ticket, "token": <redacted>
        return out


    def gate_queue_at(where: Path, mine: str | None = None) -> list[dict]:
        """The queue now, in order: every live ticket, the person's urgent marks, the clock."""
        try:
            urgent = read_urgent((where / URGENT_FILE).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            urgent = set()
        return queue_order(_live_tickets(where, mine), urgent, time.time())

### Call 7

Command:
    grep -n "^def \|^@pytest\|^    monkeypatch\|^[A-Z_]* = " tests/test_machine.py | head -150; wc -l tests/test_machine.py
Exit: 0
Output:
    837:def _stage(folder: Path, stage: str) -> None:
    844:def _step_change(tmp_path: Path, monkeypatch, kind: str, slots: int = 6) -> tuple[Path, list, Path]:
    868:    monkeypatch.setattr(factory, "_sdlc", sdlc)
    869:    monkeypatch.setattr(factory, "_claude", _claude_told(told))
    873:def _claude_told(told: list):
    884:STEPS = {
    895:def _ran(told: list, seen: Path) -> list[str]:
    900:@pytest.mark.parametrize("kind", list(STEPS))
    901:def test_each_kind_of_step_waits_for_its_weight(tmp_path, capfd, monkeypatch, kind) -> None:
    905:    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    906:    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    917:SHARES = {"gate": "12", "land": "12", "land-build": "12", "check": "12", "accept": "12",
    921:@pytest.mark.parametrize("kind", list(STEPS))
    922:def test_each_step_is_told_its_share(tmp_path, capfd, monkeypatch, kind) -> None:
    926:    monkeypatch.setattr(factory, "usable_cores", lambda: 18)
    927:    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    928:    monkeypatch.setenv("SDLC_CPUS", "77")
    933:def test_the_agents_session_is_told_its_share(tmp_path, monkeypatch) -> None:
    937:    monkeypatch.setattr(factory, "usable_cores", lambda: 18)
        2823 tests/test_machine.py

### Call 8

Command:
    sed -n 1,43p tests/test_machine.py; sed -n 200,470p tests/test_machine.py
Exit: 0
Output:
        out = subprocess.run(
            ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root,
            capture_output=True, encoding="utf-8", check=True,
        )  # fmt: skip
        return Path(out.stdout.strip())


    # ---------------------------------------------------------------- agents (R4, R7, R8, R9, R11)


    def _hold_all(stack: ExitStack, root: Path, slots: int) -> None:
        """Hold every slot of a pool of `slots` from this process, as steps elsewhere would."""
        for k in range(slots):
            fd = os.open(_common(root) / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)
            stack.callback(factory._unlock, fd)


    def _files(folder: Path) -> dict[str, bytes]:

### Call 9

Command:
    grep -n "measured_cores\|cpu_reading\|_read_cpu\|admitted\|by_admission\|machine_use\|def test_.*fit\|def _fit\|def _hist" tests/test_machine.py | head -80
Exit: 0
Output:
    2593:def test_a_step_admitted_by_fit_is_told_its_fixed_share(tmp_path, capfd, monkeypatch, kind):
    2594:    """366 R10: a step admitted by fit is told the fixed weight's share in `SDLC_CPUS`, as one
    2595:    admitted by weight is."""
    2605:    assert [h["admitted"] for h in holds] == ["fit"], holds
    2608:def test_a_hold_says_how_it_was_admitted(tmp_path, monkeypatch) -> None:
    2609:    """366 R12: a hold carries `admitted` and `cores` (the measure under fit, the share under
    2610:    weight); a use row carries `admitted`; a hold an older writer left reads `by weight`, its
    2621:    assert (fit["admitted"], fit["cores"], fit["weight"]) == ("fit", 3.0, 3), fit
    2622:    assert (by_weight["admitted"], by_weight["cores"]) == ("weight", 1), by_weight
    2624:        assert [r["admitted"] for r in _use_rows(record)] == ["fit", "weight"]
    2629:        assert (got["admitted"], got["cores"]) == ("weight", None), got
    2630:        odd = mod.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))
    2631:        assert (odd["admitted"], odd["cores"]) == ("weight", None), odd
    2661:    assert factory.cpu_reading() == {"load": 1.0, "stalled": stalled}
    2684:            "since": 1.0, "admitted": "fit", "cores": cores}  # fmt: skip
    2714:    """366 R6, R7: a check inside an agent's session (`held > 0`) admitted by fit takes its fit
    2729:    assert waited == 0.0 and hold["admitted"] == "fit", hold
    2747:            assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"
    2760:        assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"
    2799:            assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"

### Call 10

Command:
    sed -n 2320,2823p tests/test_machine.py
Exit: 0
Output:
    def test_a_step_waiting_for_cores_puts_them_in_its_ticket(tmp_path, monkeypatch) -> None:
        """366 R6: a step that begins to wait for cores writes the cores it waits for into its
        ticket beside its `cpu` cause, for the steps behind it to count."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, 0.0, 9.5)
        seen, real = [], factory._note_cause

        def note(where, token, cause):
            real(where, token, cause)
            seen.append(json.loads((where / factory.TICKET_NAME.format(token)).read_text()))

        monkeypatch.setattr(factory, "_note_cause", note)
        with (
            _declared(root, {"1-a": _held_by("001-a", 1.0)}),
            pytest.raises(factory.SlotWaitExpired),
            factory.machine_slots(root, machine, "008-x"),
        ):
            raise AssertionError("it ran")
        assert [(t["cause"], t["cores"]) for t in seen] == [("cpu", 2.0)], seen

### Call 11

Command:
    grep -n "def test_the_queue_copies_are_the_factorys" -A30 tests/test_gate_queue.py; grep -n "def test_the_hand_gate_waits_its_turn" -A40 tests/test_hand_gate.py; grep -n "def machine_use" -A50 scripts/sdlc.py | head -70
Exit: 0
Output:
    3880-    with suppress(OSError, UnicodeDecodeError):
    3881-        out["reading"] = records.read_reading(
    3882-            (where / records.MACHINE_READING).read_text(encoding="utf-8")
    3883-        )
    3884-    return out
    3885-
    3886-
    3887-def _hand_dependents(home: Path, change: str) -> int:
    3888-    """How many open changes wait on `change` (309 R14): each change folder `change_dirs()` finds,
    3889-    not `stage: dropped` and not `change` itself, whose `depends_on:` or `runs/held.md` names it,
    3890-    matched by `names_change()`, each counted once."""
    3891-    count = 0
    3892-    for folder in change_dirs(home):
    3893-        if folder.name == change or _stage(folder) == "dropped":
    3894-            continue
    3895-        try:
    3896-            text = (folder / "intent.md").read_text(encoding="utf-8")
    3897-        except (OSError, UnicodeDecodeError):
    3898-            continue
    3899-        ids = [*depends_on(text), *(factory_records.held(folder) or [])]

### Call 12

Command:
    sed -n 100,134p tests/test_gate_queue.py; grep -n "turn\|gates at once\|gate_jobs" plugins/factory/README.md docs/REFERENCE.md | head -40; grep -n "machine_use(" tests/*.py | head
Exit: 0
Output:
    docs/REFERENCE.md:1273:assignee, nothing more. Its frontmatter turns on the fields it names, and says where each one's
    docs/REFERENCE.md:1287:them. `sdlc.py vet` reports a field the doc doesn't turn on, and a value outside a fixed list;
    docs/REFERENCE.md:1290:A field the doc turns on is mirrored **exactly**: the intent decides it, and the issue is made to
    docs/REFERENCE.md:1292:turn on is never read or written. Each field is set in an edit of its own, so one GitHub refuses
    docs/REFERENCE.md:1350:a change closed `release.due_after_days` days ago or more (14 by default); 0 turns either count
    docs/REFERENCE.md:1725:`seen_share`. `overturned` has no count: no record holds an approver's settled call the person
    docs/REFERENCE.md:1726:overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is.
    docs/REFERENCE.md:1727:`autopilot_overturned` counts autopilot's calls, each `D<n>` its change's `runs/autopilot.md`
    docs/REFERENCE.md:1730:answer, `overturned` by the person's `→ decided:` with another, and `unread` for anything else (the
    docs/REFERENCE.md:1731:line gone, open, or another mark); `rate` is overturned over `n`, stood and overturned, and
    tests/test_board.py:4538:    assert sdlc.machine_use(repo) == {**got, **nothing}
    tests/test_board.py:4564:        used = sdlc.machine_use(repo)
    tests/test_board.py:4572:    """359 R7, R16: reading the machine tries the holds' locks alone: neither `machine_use()` nor
    tests/test_board.py:4585:            used = sdlc.machine_use(repo)
    tests/test_gate_queue.py:846:    session did: `machine_use()` counts it under `agent`, and a command waiting for its slot is
    tests/test_gate_queue.py:851:        assert sdlc.machine_use(root)["by_kind"] == {"agent": 1}
    tests/test_gate_queue.py:852:    assert sdlc.machine_use(root)["by_kind"] == {}
    tests/test_gate_queue.py:908:    """366 R13: `machine_use()` gives the slots live holds take by how each was admitted, an
    tests/test_gate_queue.py:911:    assert sdlc.machine_use(root)["by_admission"] == {"fit": 0, "weight": 0}
    tests/test_gate_queue.py:914:        used = sdlc.machine_use(root)

### Call 13

Command:
    sed -n 300,335p plugins/factory/README.md; sed -n 848,858p plugins/factory/README.md; sed -n 296,340p docs/REFERENCE.md; sed -n 895,930p tests/test_gate_queue.py
Exit: 0
Output:
        assert sdlc.machine_use(root)["by_admission"] == {"fit": 0, "weight": 0}
        fds = _live_holds(root, HELD)
        try:
            used = sdlc.machine_use(root)
        finally:
            for fd in fds:
                os.close(fd)
        assert used["by_admission"] == {"fit": 2, "weight": 1}, used
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        line = re.search(r"function machineLine\(m\) \{(.*?)\n\}", page, re.S).group(1)
        assert "by_admission" in line and "by measured fit" in line and "by fixed weight" in line


    def test_status_says_how_each_held_step_was_admitted(tmp_path, capsys, monkeypatch) -> None:
        """366 R13: while a hold is live, `status` prints the slots in use, by kind, and how many
        were admitted by measured fit and by fixed weight."""
        root = _change(tmp_path)
        fds = _live_holds(root, HELD)
        try:
            lines = _status(root, capsys, monkeypatch)

### Call 14

Command:
    grep -n "def fit_weight" -A15 plugins/factory/scripts/factory.py; grep -n "def _holds\|def _use_rows\|def _rows" -A8 tests/test_machine.py; grep -n "def _machine_at" -A25 scripts/sdlc.py | head -40
Exit: 0
Output:
    3598-    text = _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") or ""
    3599-    try:
    3600-        data = tomllib.loads(text)
    3601-    except tomllib.TOMLDecodeError:
    3602-        data = {}
    3603-    jobs = data.get("gate_jobs", GATE_JOBS_DEFAULT)
    3604-    if not isinstance(jobs, int) or isinstance(jobs, bool) or jobs < 1:
    3605-        jobs = GATE_JOBS_DEFAULT
    3606-    table = data.get("machine")
    3607-    slots = table.get("slots") if isinstance(table, dict) else None
    3608-    if not isinstance(slots, int) or isinstance(slots, bool) or slots < 1:
    3609-        slots = usable_cores()
    3610-    slots = max(1, slots)
    3611-    weight = factory_records.step_weight("gate", slots, jobs)
    3612-    return {"slots": slots, "gate_jobs": jobs, "gate_weight": weight}
    3613-
    3614-
    3615-# The minutes a park may last, as `parking.py`'s `_park()` takes `[park] deadline`: its default and
    3616-# its bounds, pinned to it by `tests/test_hand_gate.py`.
    3617-PARK_DEADLINE_DEFAULT = 60

### Call 15

Command:
    sed -n 1,40p tests/test_gate_queue.py; sed -n 128,134p tests/test_gate_queue.py
Exit: 0
Output:
        _git,
        factory,
        sdlc,
    )

    RECORDS_PY = ROOT / "scripts" / "factory_records.py"


    def _load(name: str, path: Path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
            '"cause": "slots"}',
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, "cause": 3}',
            "[1, 2]",
            "not json",
            "",
        ],
    )

### Call 16

Command:
    grep -n "^records = \|^records=" tests/test_gate_queue.py
Exit: 0
Output:
    43:records = _load("factory_records_queue", RECORDS_PY)

### Call 17

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py -k "needs_a_turn or queue_copies" 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_gate_queue.py::test_a_ticket_needs_a_turn_unless_it_says_false[, "turn": 0-True-factory]
    FAILED tests/test_gate_queue.py::test_a_ticket_needs_a_turn_unless_it_says_false[, "turn": 0-True-records]
    FAILED tests/test_gate_queue.py::test_a_ticket_needs_a_turn_unless_it_says_false[-True-factory]
    FAILED tests/test_gate_queue.py::test_a_ticket_needs_a_turn_unless_it_says_false[-True-records]
    10 failed, 16 passed, 37 deselected in 0.84s

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for p in ["plugins/factory/scripts/factory.py", "scripts/factory_records.py"]:
        f = Path(p); t = f.read_text()
        old = '''    cause = data.get("cause")
        return {**{k: data[k] for k in fields}, "cause": cause if cause in TICKET_CAUSES else None}
    '''
        new = '''    cause = data.get("cause")
        return {
            **{k: data[k] for k in fields},
            "cause": cause if cause in TICKET_CAUSES else None,
            "turn": data.get("turn") is not False,
        }
    '''
        assert t.count(old) == 1, p
        f.write_text(t.replace(old, new))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_machine.py"); t = f.read_text()
    old = '''        "kind": "gate", "weight": 1, "cause": None,
        }  # fmt: skip'''
    new = '''        "kind": "gate", "weight": 1, "cause": None, "turn": True,
        }  # fmt: skip'''
    assert t.count(old) == 1
    f.write_text(t.replace(old, new))
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    old = '''def _take_ticket(
        where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1
    ) -> tuple[str, int]:
        """Put a ticket in line: its lock taken first, then its content written, so a ticket is never
        readable without a live holder. Returns its token and the lock's descriptor."""'''
    new = '''def _take_ticket(
        where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1,
        turn: bool = True,
    ) -> tuple[str, int]:
        """Put a ticket in line: its lock taken first, then its content written, so a ticket is never
        readable without a live holder. `turn` False for a gate that needs no turn (370 R1). Returns
        its token and the lock's descriptor."""'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''                  "pid": os.getpid(), "since": time.time(), "kind": kind,
                      "weight": weight}  # fmt: skip'''
    new = '''                  "pid": os.getpid(), "since": time.time(), "kind": kind,
                      "weight": weight, "turn": turn}  # fmt: skip'''
    assert t.count(old) == 1
    f.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_machine.py -k "needs_a_turn or queue_copies or without_a_weight" 2>&1 | tail -3
Exit: 0
Output:
    ............................                                             [100%]
    28 passed, 305 deselected in 27.39s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "no_turn_takes or ticket_ahead_claims or weight_copies" 2>&1 | tail -4
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_gate_with_no_turn_takes_slots_past_the_turns[16-3-records]
    FAILED tests/test_machine.py::test_a_fit_gate_never_takes_what_a_ticket_ahead_claims[factory]
    FAILED tests/test_machine.py::test_a_fit_gate_never_takes_what_a_ticket_ahead_claims[records]
    13 failed, 265 deselected in 0.71s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for p in ["plugins/factory/scripts/factory.py", "scripts/factory_records.py"]:
        f = Path(p); t = f.read_text()
        reps = [
            ('def slot_pick(kind: str, weight: int, left: set[int], slots: int, gate_jobs: int) -> list[int]:',
             'def slot_pick(\n    kind: str, weight: int, left: set[int], slots: int, gate_jobs: int, *, turn: bool = True\n) -> list[int]:'),
            ('''    first = []
        if kind == "gate":
            first = [k for k in turns if k in left][:1]''',
             '''    first = []
        if kind == "gate" and turn:
            first = [k for k in turns if k in left][:1]'''),
            ('''        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs)''',
             '''        turn = ticket.get("turn", True)
            avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)'''),
        ]
        for old, new in reps:
            assert t.count(old) == 1, (p, old)
            t = t.replace(old, new)
        f.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "no_turn_takes or ticket_ahead_claims or weight_copies" 2>&1 | tail -4
Exit: 0
Output:
    .............                                                            [100%]
    13 passed, 265 deselected in 0.20s

### Call 22

Command:
    grep -n "def gate_turns" -A4 plugins/factory/scripts/factory.py; grep -n "def slot_pick" -A8 plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
    4955-    return range(0, min(slots, max(1, gate_jobs)))
    4956-
    scripts/factory_records.py:1882:def slot_pick(
    scripts/factory_records.py-1883-    kind: str, weight: int, left: set[int], slots: int, gate_jobs: int, *, turn: bool = True
    scripts/factory_records.py-1884-) -> list[int]:
    scripts/factory_records.py-1885-    """`factory.py`'s `slot_pick()`: the slots of `left` a ticket of `kind` would take."""
    scripts/factory_records.py-1886-    if kind == "agent":
    scripts/factory_records.py-1887-        return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]
    scripts/factory_records.py-1888-    turns = gate_turns(slots, gate_jobs)
    scripts/factory_records.py-1889-    first = []
    scripts/factory_records.py-1890-    if kind == "gate" and turn:
    plugins/factory/scripts/factory.py:4968:def slot_pick(
    plugins/factory/scripts/factory.py-4969-    kind: str, weight: int, left: set[int], slots: int, gate_jobs: int, *, turn: bool = True
    plugins/factory/scripts/factory.py-4970-) -> list[int]:
    plugins/factory/scripts/factory.py-4971-    """The slots of `left` a ticket of `kind` would take, at most `weight`, best first: an agent
    plugins/factory/scripts/factory.py-4972-    the highest of its range; a gate the lowest free turn, none without one, and then the lowest
    plugins/factory/scripts/factory.py-4973-    slots that are no turn before another gate's turn; an accept the same order, with no turn of
    plugins/factory/scripts/factory.py-4974-    its own. Pure; `factory_records.py` keeps a copy, pinned."""
    plugins/factory/scripts/factory.py-4975-    if kind == "agent":
    plugins/factory/scripts/factory.py-4976-        return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    reps = [
    ('''    """The gates' turns (355 R2): the first `gate_jobs` slots, one of which every gate holds, so
        one gate more than `gate_jobs` never starts. Pure; `factory_records.py` keeps a copy, pinned."""''',
    '''    """The gates' turns (355 R2): the first `gate_jobs` slots, one of which every gate on its fixed
        weight holds, so one such gate more than `gate_jobs` never starts. A gate admitted by fit takes
        no turn (370): its cores already bound it. Pure; `factory_records.py` keeps a copy, pinned."""'''),
    ('''    """The slots of `left` a ticket of `kind` would take, at most `weight`, best first: an agent
        the highest of its range; a gate the lowest free turn, none without one, and then the lowest
        slots that are no turn before another gate's turn; an accept the same order, with no turn of
        its own. Pure; `factory_records.py` keeps a copy, pinned."""''',
    '''    """The slots of `left` a ticket of `kind` would take, at most `weight`, best first: an agent
        the highest of its range; a gate the lowest free turn, none without one, and then the lowest
        slots that are no turn before another gate's turn; an accept the same order, with no turn of
        its own, and so a gate with `turn` False, admitted by fit, which takes no turn (370 R2). Pure;
        `factory_records.py` keeps a copy, pinned."""'''),
    ('''    `queue_order()`'s order, each ticket with its `kind` and `weight`; `free`, the slots free now.''',
    '''    `queue_order()`'s order, each ticket with its `kind`, `weight` and `turn` (True when absent,
        370 R2); `free`, the slots free now.'''),
    ]
    for old, new in reps:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    f.write_text(t)
    f = Path("scripts/factory_records.py"); t = f.read_text()
    old = '''    """`factory.py`'s `gate_turns()`: the slots one of which every gate holds."""'''
    new = '''    """`factory.py`'s `gate_turns()`: the slots one of which every gate on its fixed weight
        holds; a gate admitted by fit takes no turn."""'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''    """`factory.py`'s `slot_pick()`: the slots of `left` a ticket of `kind` would take."""'''
    new = '''    """`factory.py`'s `slot_pick()`: the slots of `left` a ticket of `kind` would take; a gate
        with `turn` False, admitted by fit, takes no turn first, as an accept."""'''
    assert t.count(old) == 1
    f.write_text(t.replace(old, new))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 24

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- 370: a fit gate in the pool


    def test_two_gates_admitted_by_fit_run_at_once(tmp_path, monkeypatch, capsys) -> None:
        """370 R3: under `gate_jobs = 1`, two gates admitted by fit whose cores fit together both
        start at once, neither waiting nor holding the turn, each held `fit`."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, 0.0)
        with (
            factory.machine_slots(root, machine, "001-a", "gate") as (_, first),
            factory.machine_slots(root, machine, "002-b", "gate") as (_, second),
        ):
            holds = _holds(root)
        assert first == second == 0.0
        assert [h["admitted"] for h in holds] == ["fit", "fit"], holds
        assert not any(0 in h["slots"] for h in holds), holds
        assert "waiting for" not in capsys.readouterr().err


    def test_a_gate_on_its_fixed_weight_still_waits_for_a_turn(tmp_path, monkeypatch, capsys) -> None:
        """370 R4: in a pool of 10 under `gate_jobs = 3` (turns 0 to 2, a fixed gate 2 slots), a
        fixed gate, a fit gate and two more fixed gates all start, the fit gate on no turn; a fourth
        gate on its fixed weight (no history at its level) waits for a turn though three slots are
        free."""
        root, _ = _fit_pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(10, 3)
        _seed(root, "gate", "normal", 0.5)
        _readings(monkeypatch, 0.0)
        with ExitStack() as stack:
            for change, level in (("001-a", "land"), ("002-f", "normal"), ("003-b", "land"),
                                  ("004-c", "land")):  # fmt: skip
                _, waited = stack.enter_context(
                    factory.machine_slots(root, machine, change, "gate", level)
                )
                assert waited == 0.0, change
            assert _mine(root, "002-f")["slots"] == [4] and _mine(root, "002-f")["admitted"] == "fit"
            assert len(_holds(root)) == 4
            _full(root, {**machine}, "gate", "009-d")
        assert "009-d: waiting for 2 gate slots (7 of 10 in use)" in capsys.readouterr().err


    def test_a_fit_gate_that_falls_back_needs_a_turn_again(tmp_path, monkeypatch, capsys) -> None:
        """370 R5: a fit gate whose reading fails while it waits rewrites its ticket's `turn` to
        true with its fixed weight, and from then on waits on the turn, held elsewhere."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, 1.0, None)
        turns, real = [], factory.gate_queue_at

        def queue(where, mine=None):
            got = real(where, mine)
            turns.extend(t["turn"] for t in got if t["change"] == "008-x")
            return got

        monkeypatch.setattr(factory, "gate_queue_at", queue)
        with ExitStack() as stack:
            fd = os.open(_common(root) / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT)
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)
            with (
                pytest.raises(factory.SlotWaitExpired),
                factory.machine_slots(root, machine, "008-x", "gate"),
            ):
                raise AssertionError("it ran without a turn on its fixed weight")
        assert turns[0] is False and turns[-1] is True, turns
        assert "008-x: waiting for 7 gate slots" in capsys.readouterr().err


    def test_a_check_inside_an_agent_keeps_its_turn(tmp_path, monkeypatch) -> None:
        """370 R6: a check inside an agent's session admitted by fit writes `turn: true` and picks
        with a turn: its first slot is the turn."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "check", "normal", 3.0)
        _readings(monkeypatch, 0.0)
        took, real = [], factory._take_ticket

        def take(where, *args, **kwargs):
            token, fd = real(where, *args, **kwargs)
            took.append(json.loads((where / factory.TICKET_NAME.format(token)).read_text())["turn"])
            return token, fd

        monkeypatch.setattr(factory, "_take_ticket", take)
        with factory.machine_slots(root, machine, "008-x", "gate", held=1, step="check") as (
            slot,
            waited,
        ):
            [hold] = [h for h in _holds(root) if h["step"] == "check"]
        assert took == [True] and (slot, waited) == (0, 0.0), (took, slot)
        assert hold["admitted"] == "fit", hold


    def test_a_fit_gate_with_no_room_gives_up_at_the_slot_wait(tmp_path, monkeypatch) -> None:
        """370 R8: with the pool full, a fit gate waits on the same `SLOT_WAIT` clock and past it
        raises `SlotWaitExpired`, holding nothing."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, 0.0)
        with ExitStack() as stack:
            _hold_all(stack, root, 10)
            with (
                pytest.raises(factory.SlotWaitExpired) as e,
                factory.machine_slots(root, machine, "008-x", "gate"),
            ):
                raise AssertionError("a fit gate ran on a full pool")
        assert not isinstance(e.value, factory.MemoryWaitExpired)
        assert _holds(root) == []


    def test_two_fit_gates_show_as_fit_on_the_machine_line(tmp_path, monkeypatch) -> None:
        """370 R10: with two fit gates held, `machine_use()` counts both under `fit`."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, 0.0)
        with (
            factory.machine_slots(root, machine, "001-a", "gate"),
            factory.machine_slots(root, machine, "002-b", "gate"),
        ):
            used = SDLC.machine_use(root, "main")
        assert used["by_admission"] == {"fit": 4, "weight": 0}, used
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "run_at_once or fixed_weight_still or falls_back_needs or keeps_its_turn or no_room_gives_up or show_as_fit" 2>&1 | tail -8
Exit: 0
Output:
    002-b: waiting for 2 gate slots (2 of 10 in use)
    002-b: place 1 in line for 2 gate slots (normal; 0 open changes wait on it; waited 0s)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_two_gates_admitted_by_fit_run_at_once - fa...
    FAILED tests/test_machine.py::test_a_gate_on_its_fixed_weight_still_waits_for_a_turn
    FAILED tests/test_machine.py::test_a_fit_gate_that_falls_back_needs_a_turn_again
    FAILED tests/test_machine.py::test_two_fit_gates_show_as_fit_on_the_machine_line
    4 failed, 2 passed, 278 deselected in 3.89s

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    reps = [
    ('''    kind = "agent" if kind == "ui-agent" else kind
        what = _slots_text(kind, need)
        start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None''',
    '''    kind = "agent" if kind == "ui-agent" else kind
        what = _slots_text(kind, need)
        # A gate whose start the cores check governs takes no turn (370 R1, R2): its cores bound it.
        turn = not (cores is not None and held == 0)
        start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None'''),
    ('''        token, ticket_fd = _take_ticket(where, change, level, dependents, kind, need)''',
    '''        token, ticket_fd = _take_ticket(where, change, level, dependents, kind, need, turn)'''),
    ('''            mine = slot_pick(kind, need, set(free), slots, jobs)''',
    '''            mine = slot_pick(kind, need, set(free), slots, jobs, turn=turn)'''),
    ('''                    taken, cores, need = None, None, fixed_need
                        used.update(weight=need, admitted="weight")
                        what = _slots_text(kind, need)
                        _note_ticket(where, token, weight=need)''',
    '''                    taken, cores, need, turn = None, None, fixed_need, True
                        used.update(weight=need, admitted="weight")
                        what = _slots_text(kind, need)
                        _note_ticket(where, token, weight=need, turn=True)'''),
    ]
    for old, new in reps:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    f.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "run_at_once or fixed_weight_still or falls_back_needs or keeps_its_turn or no_room_gives_up or show_as_fit" 2>&1 | tail -8
Exit: 0
Output:
            with pytest.raises(factory.SlotWaitExpired), factory.machine_slots(root, machine, change, kind):
    >           raise AssertionError(f"a {kind} found room")
    E           AssertionError: a gate found room

    tests/test_machine.py:413: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_gate_on_its_fixed_weight_still_waits_for_a_turn
    1 failed, 5 passed, 278 deselected in 1.70s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "run_at_once or fixed_weight_still or falls_back_needs or keeps_its_turn or no_room_gives_up or show_as_fit" 2>&1 | tail -4
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 278 deselected in 2.19s

### Call 27

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 28

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py
Exit: 1
Output:
            read = _readings(monkeypatch, 1.0, 9.5, stalled, 9.5, 1.0)
            noted, real = [], factory._note_cause
            monkeypatch.setattr(factory, "_note_cause",
                                lambda w, t, c: noted.append(c) or real(w, t, c))  # fmt: skip
            with (
                factory.machine_slots(root, machine, "001-other", "agent"),
                factory.machine_slots(root, machine, "008-x", "gate") as (slot, waited),
            ):
                hold = _mine(root, "008-x")
    >       assert waited > 0 and slot == 0 and hold["admitted"] == "fit", hold
    E       AssertionError: {'change': '008-x', 'kind': 'gate', 'step': 'gate', 'weight': 2, ...}
    E       assert (0.2 > 0 and 1 == 0)

    tests/test_machine.py:2546: AssertionError
    ----------------------------- Captured stderr call -----------------------------
    008-x: waiting for cores (9.5 of 10 in use, this step needs 2.0)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_step_starts_when_its_cores_fit - assert ...
    FAILED tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit - As...
    2 failed, 431 passed in 132.52s (0:02:12)

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("tests/test_machine.py"); t = f.read_text()
    reps = [
    ('''        hold = _mine(root, "008-x")
        assert waited == 0.0 and slot == 0
        assert (hold["weight"], hold["admitted"], hold["cores"]) == (2, "fit", 2.0), hold''',
    '''        hold = _mine(root, "008-x")
        # 370 R2: a gate admitted by fit takes the slots past the turn first.
        assert waited == 0.0 and slot == 1
        assert (hold["weight"], hold["admitted"], hold["cores"]) == (2, "fit", 2.0), hold'''),
    ('''    assert waited > 0 and slot == 0 and hold["admitted"] == "fit", hold''',
    '''    assert waited > 0 and slot == 1 and hold["admitted"] == "fit", hold'''),
    ]
    for old, new in reps:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    f.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 30

Command:
    grep -rn "read_ticket\|gate_queue(" tests/ scripts/*.py | grep -v "^tests/test_machine.py\|^tests/test_gate_queue.py:1[34]" | head -30
Exit: 0
Output:
    tests/test_gate_queue.py:889:        _until(lambda: sdlc.gate_queue(root))
    tests/test_gate_queue.py:890:        assert [(q["change"], q["kind"], q["weight"]) for q in sdlc.gate_queue(root)] == [
    tests/test_gate_queue.py:896:        assert done == ["held"] and sdlc.gate_queue(root) == []
    tests/test_gate_queue.py:977:        assert [q["cause"] for q in sdlc.gate_queue(root)] == ["cpu"]
    tests/test_board.py:4459:def test_the_board_shows_the_gate_queue(repo) -> None:
    tests/test_board.py:4478:        shown = [(q["change"], q["level"]) for q in sdlc.gate_queue(repo)]
    tests/test_hand_gate.py:1322:        ticket = sdlc.factory_records.read_ticket(path.read_text(encoding="utf-8"))
    tests/test_hand_gate.py:1381:        assert [q["change"] for q in sdlc.gate_queue(repo)] == ["009-older", NAME]
    tests/test_hand_gate.py:1385:        queue = sdlc.gate_queue(repo)
    scripts/factory_records.py:1806:# locks, under `factory.py`'s names; `read_ticket()`, `read_urgent()` and `queue_order()` are
    scripts/factory_records.py:1809:# `tests/test_machine.py`. `sdlc.py` tries the ticket locks itself (`gate_queue()`,
    scripts/factory_records.py:1825:def read_ticket(text: str) -> dict | None:
    scripts/factory_records.py:1826:    """`factory.py`'s `read_ticket()`: a ticket's fields, or None for one that won't read; one
    scripts/factory_records.py:1951:# `gate_queue()` tries a ticket's, never removing one), the last memory reading
    scripts/sdlc.py:3458:# (`tests/test_gate_queue.py`), and `gate_queue()` shows that queue to `status` and the board.
    scripts/sdlc.py:3813:            ticket = records.read_ticket(path.read_text(encoding="utf-8"))
    scripts/sdlc.py:3831:def gate_queue(home: Path) -> list[dict]:
    scripts/sdlc.py:3856:    and never created, as `gate_queue()` tries a ticket's; no slot lock is opened, and no file is
    scripts/sdlc.py:12627:    a["gate_queue"] = gate_queue(home)
    scripts/board.py:35:(`sdlc.gate_queue()`): each ticket lock opened read-only, and no ticket made or removed (309).

### Call 31

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_a_step_starts_when_its_cores_fit tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.55s

### Call 32

Command:
    sed -n 334,352p plugins/factory/README.md; grep -n "gate_jobs still bounds\|gates at once" -r plugins/ scripts/ docs/ tests/ AGENTS.md README.md | grep -v "\.sdlc/work"
Exit: 0
Output:
      and a landing's apart), whether or not the change has a `runs/`. A step whose step and level have
      5 runs there, on a machine that gives a CPU reading (the load average, and on Linux CPU pressure
      from `/proc/pressure/cpu` as a veto), takes only the slots the 90th percentile of its last 20
      runs needs, never more than its fixed weight, and starts once that many cores fit under the
      usable cores beside what the other live steps use (the larger of the load and the cores their
      holds declare). Otherwise it waits on the same `SLOT_WAIT` clock, printing `NNN-slug: waiting
      for cores (9.5 of 10 in use, this step needs 2.0)` once, and past it gives up as a slot wait
      does. A step alone in the pool never waits on cores unless a step ahead of it in line is waiting
      for them, nor does a check inside an agent's session (its session holds slots for it), and the
      cores a step ahead in line waits for count as in use for every step behind it, so a light step
      never overtakes a heavy one on CPU. With no history, too little, no reading
      (Windows has none) or a reading that fails, even mid-wait, it falls back to its fixed weight
      exactly as before. Either way it is told its fixed weight's share in `SDLC_CPUS`, so a check
      given fewer slots never measures itself lighter and lighter. `[machine] slots` stays the bound,
      and the hand gate always takes a gate's fixed weight.
    - **Per-command slots.** With the trial on, `factory.py agent` starts each session with
    plugins/factory/README.md:852:# gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
    plugins/factory/scripts/factory.py:1021:            "plugin's; gate_jobs still bounds the gates at once"
    tests/test_hand_gate.py:596:# A pool of one slot, or of two with two gates at once, each gate weighing one, as
    tests/test_machine.py:87:    """R2: `gate_jobs` still sets the most gates at once, inside the pool, and is warned of as

### Call 33

Command:
    sed -n 86,118p tests/test_machine.py; sed -n 850,856p plugins/factory/README.md
Exit: 0
Output:
        monkeypatch.setattr(factory, "usable_cores", lambda: 12)
        _on_main(root, "# the budget\ngate_jobs = 3   # two gates swapped\n\n[machine]\nslots = 8\n")
        (root / ".sdlc" / "factory.toml").unlink(missing_ok=True)
        (warning,) = [w for w in factory.load_config(root)[1] if "gate_jobs is deprecated" in w]
        assert ".sdlc/factory.toml on main" in warning, warning
        assert "line 2: gate_jobs = 3   # two gates swapped" in warning, warning
        assert "[machine] slots" in warning and "1.16.0" in warning, warning
        _on_main(root, "\ngate_jobs = 1\n")
        (warning,) = [w for w in factory.load_config(root)[1] if "gate_jobs is deprecated" in w]
        assert "line 2: gate_jobs = 1" in warning, "a leading blank line still counts"
        assert "remove the line: 1 is the default" in warning, warning


                                               # the base branch; one of acceptEdits, auto,
                                               # bypassPermissions, manual, dontAsk, plan
    # gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
                                               # still read until 1.16.0, a top-level key, kept above
                                               # [machine]; its warning names the line, and
                                               # /sdlc:setup proposes removing it
    [machine]                                  # the machine's budget, read from the base branch

### Call 34

Command:
    git grep -n "most gates\|its turn, and takes\|gate holds one of" -- . ':!.sdlc/work' ':!CHANGELOG.md'
Exit: 0
Output:
    plugins/factory/README.md:311:  slots*, below). The weights are the plugin's; no key sets one. A gate holds one of the pool's
    plugins/factory/README.md:312:  first `gate_jobs` slots, its turn, and takes the rest of its weight from any slot, so one gate
    plugins/factory/README.md:852:# gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
    tests/test_machine.py:87:    """R2: `gate_jobs` still sets the most gates at once, inside the pool, and is warned of as
    tests/test_machine.py:301:    """R2: each gate holds one of the first `gate_jobs` slots, its turn, so `gate_jobs` gates

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/README.md"); t = f.read_text()
    reps = [
    ('''  slots*, below). The weights are the plugin's; no key sets one. A gate holds one of the pool's
      first `gate_jobs` slots, its turn, and takes the rest of its weight from any slot, so one gate
      more than `gate_jobs` waits, and an agent left anywhere in the pool never holds a gate back from
      the rest of it.''',
    '''  slots*, below). The weights are the plugin's; no key sets one. A gate on its fixed weight holds
      one of the pool's first `gate_jobs` slots, its turn, and takes the rest of its weight from any
      slot, so one such gate more than `gate_jobs` waits, and an agent left anywhere in the pool never
      holds a gate back from the rest of it.'''),
    ('''  never overtakes a heavy one on CPU. With no history, too little, no reading''',
    '''  never overtakes a heavy one on CPU. A gate admitted by fit takes no turn: its cores already
      bound it, so two gates whose cores fit together run at once under the default `gate_jobs`; it
      takes the slots past the turns first, as an accept does, and a check inside an agent's session
      keeps its turn. With no history, too little, no reading'''),
    ('''# gate_jobs = 1                            # deprecated: the most gates at once inside the pool,
                                               # still read until 1.16.0,''',
    '''# gate_jobs = 1                            # deprecated: the most gates on their fixed weight at
                                               # once inside the pool, still read until 1.16.0,'''),
    ]
    for old, new in reps:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    f.write_text(t)

    f = Path("docs/REFERENCE.md"); t = f.read_text()
    old = '''steps, reading the load average (and on Linux CPU pressure) with no subprocess. With no history,
    no reading or a reading that fails, it falls back to its fixed weight.'''
    new = '''steps, reading the load average (and on Linux CPU pressure) with no subprocess. A gate admitted
    by fit takes no turn, so two gates whose cores fit together run at once; a gate on its fixed
    weight still holds one of the first `gate_jobs` slots, its turn. With no history, no reading or a
    reading that fails, it falls back to its fixed weight.'''
    assert t.count(old) == 1
    f.write_text(t.replace(old, new))

    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    old = '''            "plugin's; gate_jobs still bounds the gates at once"'''
    new = '''            "plugin's; gate_jobs still bounds the gates admitted by fixed weight at once"'''
    assert t.count(old) == 1
    f.write_text(t.replace(old, new))
    EOF
    sed -n 352,366p plugins/factory/README.md
Exit: 0
Output:
      exactly as before. Either way it is told its fixed weight's share in `SDLC_CPUS`, so a check
      given fewer slots never measures itself lighter and lighter. `[machine] slots` stays the bound,
      and the hand gate always takes a gate's fixed weight.
    - **Per-command slots.** With the trial on, `factory.py agent` starts each session with
      `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own in the git common dir
      (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
      to `factory.py command-run`. A Bash call takes the agent's slot for as long as it runs: it prints
      nothing of its wait, its output and exit pass through unchanged, and it runs in the shell the
      Bash tool uses, so a `cd` still carries to the next call. Anything else the harness runs that way
      (a host's hook, an MCP server) runs as it would, holding nothing, as the session itself holds
      nothing while it thinks. So a gate waits only behind commands that are running, never behind a
      session thinking. The prefix is applied as the command runs, so the host's permission rules still
      match the agent's own command. A command whose slot doesn't come free in 5 minutes never runs: it
      exits 75, with one line on stderr naming the machine's slots or memory, and the session's Bash
      timeouts (`BASH_DEFAULT_TIMEOUT_MS`, `BASH_MAX_TIMEOUT_MS`, the host's own or the tool's

### Call 36

Command:
    mkdir -p /tmp/sdlc-370 && awk '/^```sh$/{f=1;next} /^```$/{f=0} f' .sdlc/work/370-gates-share-the-turn/checks.md > /tmp/sdlc-370/check-r11.sh && cat /tmp/sdlc-370/check-r11.sh | head -3
Exit: 0
Output:
    j() { tr -s '[:space:]' ' ' < "$1"; }
    R=plugins/factory/README.md
    F=plugins/factory/scripts/factory.py

### Call 37

Command:
    sh /tmp/sdlc-370/check-r11.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 38

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> plugins/factory/scripts/factory.py:5050:17
         |
    5049 | def _take_ticket(
         -     where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1,
    5050 +     where: Path,
    5051 +     change: str,
    5052 +     level: str,
    5053 +     dependents: int,
    5054 +     kind: str = "gate",
    5055 +     weight: int = 1,
    5056 |     turn: bool = True,
         |

    1 file would be reformatted, 4 files already formatted

### Call 39

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py
Exit: 0
Output:
    5 files already formatted
    All checks passed!

### Call 40

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 370
Exit: 0
Output:
    ........................................................................ [ 71%]
    ........................................................................ [ 72%]
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 78%]
    ........................................................................ [ 79%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 85%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ......................................................................s. [ 91%]
    .................................
    Command did not complete within its 600s timeout and was moved to the background (ID: bxt89osw6). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-370-gates-share-the-turn/f22e027

### Call 41

Command:
    O=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-370-gates-share-the-turn/f22e027f-95f8-456d-af38-3de294c4e335/tasks/bxt89osw6.output; for i in $(seq 110); do grep -qE "passed|failed|error" "$O" && break; sleep 5; done; tail -25 "$O"
Exit: 0
Output:
    ........................................................................ [ 70%]
    ........................................................................ [ 71%]
    ........................................................................ [ 72%]
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 78%]
    ........................................................................ [ 79%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 85%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ......................................................................s. [ 91%]
    ...................................

### Call 42

Command:
    ps -eo pid,ppid,etime,pcpu,command | grep -E "pytest|check.sh|factory.py" | grep -v grep | cut -c1-250 | head -20
Exit: 0
Output:
    13752 52596       10:08   0.0 /bin/zsh -c source <home>/.claude/shell-snapshots/snapshot-zsh-1797212136147-ghdp6i.sh 2>/dev/null || true && \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC
    13753 13752       10:08   0.0 uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 370
    13754 13753       10:08   0.0 <home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin/python3 <path-to-clone>/plugins/factory/scripts/factory.py check 370
    13778 13754       10:07   0.0 bash ./check.sh
    13840 13778       10:07   0.0 uv run --quiet --group dev pytest -q -n 7
    13842 13840       10:07   0.0 <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.venv/bin/python <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.venv/bin/pytest -q -n 7
    52464 52449       17:58   0.0 uv run --quiet --script plugins/factory/scripts/factory.py agent 370 --task build
    52466 52464       17:58   0.0 <home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin/python3 plugins/factory/scripts/factory.py agent 370 --task build
    52596 52466       17:58   0.3 claude -p Change folder: .sdlc/work/370-gates-share-the-turn. Worktree: <path-to-clone>/.claude/worktrees/370-gates-share-the-turn. Build it: plan.md first (Tier 2), then the code, test
    57405 41259       02:31   0.0 /bin/zsh -c source <home>/.claude/shell-snapshots/snapshot-zsh-1797066250569-yxld5w.sh 2>/dev/null || true && \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC
    57415 57405       02:31   0.0 uv run --quiet --script plugins/factory/scripts/factory.py agent 371 --task build
    57421 57415       02:31   0.0 <home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin/python3 plugins/factory/scripts/factory.py agent 371 --task build
    57712 57421       02:30   0.8 claude -p Change folder: .sdlc/work/371-undone-notes-as-nits. Worktree: <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits. Build it: plan.md first (Tier 2), then the code, test

### Call 43

Command:
    pgrep -P 13842 | while read p; do ps -o pid,etime,pcpu,command -p $p | tail -1 | cut -c1-160; pgrep -P $p | while read c; do ps -o pid,etime,pcpu,command -p $c | tail -1 | cut -c1-300; done; done
Exit: 0
Output:
    13863   10:10  45.3 <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.rea
    13868   10:10  46.8 <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.rea
    13873   10:10  49.0 <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.rea
    13877   10:10  54.0 <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.rea
    13884   10:10  51.1 <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.rea
    13891   10:11  44.8 <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.rea
    13897   10:11  39.2 <path-to-clone>/.claude/worktrees/370-gates-share-the-turn/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.rea
      PID ELAPSED  %CPU COMMAND

### Call 44

Command:
    O=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-370-gates-share-the-turn/f22e027f-95f8-456d-af38-3de294c4e335/tasks/bxt89osw6.output; wc -c "$O"; for i in $(seq 24); do grep -qE "passed|failed|error" "$O" && break; sleep 5; done; wc -c "$O"; tail -c 400 "$O"; uptime
Exit: 0
Output:
        6314 /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-370-gates-share-the-turn/f22e027f-95f8-456d-af38-3de294c4e335/tasks/bxt89osw6.output
        6314 /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-370-gates-share-the-turn/f22e027f-95f8-456d-af38-3de294c4e335/tasks/bxt89osw6.output
    ........ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ......................................................................s. [ 91%]
    ................................................................ 9:53  up 4 days,  3:51, 2 users, load averages: 16.58 14.69 11.66

### Call 45

Command:
    O=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-370-gates-share-the-turn/f22e027f-95f8-456d-af38-3de294c4e335/tasks/bxt89osw6.output; for i in $(seq 110); do grep -qE "passed|failed|error|Timeout" "$O" && break; sleep 5; done; tail -c 3000 "$O"
Exit: 0
Output:
    ........................................................................ [ 71%]
    ........................................................................ [ 72%]
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 78%]
    ........................................................................ [ 79%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 85%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ......................................................................s. [ 91%]
    ........................................................................ [ 92%]
    .........

### Call 46

Command:
    O=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-370-gates-share-the-turn/f22e027f-95f8-456d-af38-3de294c4e335/tasks/bxt89osw6.output; for i in $(seq 110); do grep -qE "passed|failed|error|Timeout" "$O" && break; pgrep -f "factory.py check 370" >/dev/null || break; sleep 5; done; tail -c 1500 "$O"; pgrep -f "factory.py check 370" || echo "check gone"
Exit: 0
Output:
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 78%]
    ........................................................................ [ 79%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 85%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ......................................................................s. [ 91%]
    ........................................................................ [ 92%]
    ...................13752
    13753
    13754

### Call 47

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py
Exit: 0
Output:
    ........................................................................ [ 16%]
    ........................................................................ [ 33%]
    ........................................................................ [ 49%]
    ........................................................................ [ 66%]
    ........................................................................ [ 83%]
    ........................................................................ [ 99%]
    .                                                                        [100%]
    433 passed in 144.67s (0:02:24)

### Call 48

Command:
    tail -c 600 /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-370-gates-share-the-turn/f22e027f-95f8-456d-af38-3de294c4e335/tasks/bxt89osw6.output
Exit: 0
Output:
    .
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

### Call 49

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/370-gates-share-the-turn/
    149c7b8d Close 368-undone-wrapped-lines

