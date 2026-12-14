# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 78f80b63-8457-4d5e-b799-3c8bea4e48e4
Task: build

### Call 1

Command:
    ls .sdlc/work/375-checks-count-and-quiet-history/ && cat .sdlc/work/375-checks-count-and-quiet-history/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - What floor? A gate's command that never started returns in well under a second; the shortest
      real step (a quick `check`) takes several. The build proposes one from the history it has, as a
      default.

    ## Approach

    Copy `guide/review.md`'s exemption clause into `reviewer-code.md`'s Correctness pass and its
    verdict rule's "a requirement with no code or no test", and into both of `approver.md`'s "a
    requirement with no test" lines, as "a requirement with neither a test that would fail without it
    nor a `checks.md` check that proves it (only a revert could fail it)". In `_use_end()`, add the
    history row only when `wall` is at or above a new `HISTORY_MIN_WALL` (seconds), leaving the
    `MACHINE_USE` row unchanged; test both sides of the floor and that instant rows don't move
    `measured_cores()`. If the README describes the history's rows, say they skip blocks under the
    floor.
    ?? .sdlc/work/375-checks-count-and-quiet-history/
    3cbb8aa1 Close 374-machine-holds-by-default
    fff6b36f Hold machine slots per command by default, and close the gaps the trial would have found
    f74603be File 2026-12-14-25

### Call 2

Command:
    grep -n "HISTORY_ROWS\|def _use_end\|MACHINE_HISTORY\|def measured_cores\|def fit_weight" plugins/factory/scripts/factory.py | head -40; grep -n "revert" guide/review.md; grep -n "no test\|test that would fail" plugins/factory/agents/reviewer-code.md plugins/factory/agents/approver.md; grep -n -i "history" plugins/factory/README.md | head
Exit: 0
Output:
    5860:# nearest rank of its last `HISTORY_ROWS` runs, once `HISTORY_MIN` exist (R1). High on purpose:
    5863:HISTORY_ROWS = 20
    5866:# Past this size the history is rewritten keeping the last `HISTORY_ROWS` rows of each key (R4).
    5868:MACHINE_HISTORY = "sdlc-factory-machine-history.jsonl"
    5889:def measured_cores(rows: list, step: str, level: str) -> float | None:
    5891:    whose cores read (`_row_cores()`), the last `HISTORY_ROWS`, and their `HISTORY_PERCENTILE`th
    5899:    found = found[-HISTORY_ROWS:]
    5907:def fit_weight(cores: float, slots: int, fixed: int) -> int:
    58:- **recovery**: how to undo what a revert can't. Ship: `How to recover:`. Factory: the approver's
    65:requirement with code but no test that would fail without it is one too, unless only a revert
    82:- **A test only a revert can fail.** A test in the suite that checks a file moved, a key renamed or
    plugins/factory/agents/reviewer-code.md:45:not the gate's command, not the test runner with no test named, not `factory.py
    plugins/factory/agents/reviewer-code.md:67:   with no code is a finding; so is one with code but no test that would fail without it. Then
    plugins/factory/agents/reviewer-code.md:100:with no code or no test, a wrong abstraction, poor error handling); PASS otherwise.
    plugins/factory/agents/approver.md:55:finding still open, a disagreement, a departure from the spec, a requirement with no test, a
    plugins/factory/agents/approver.md:112:    with no test, or what touches a destructive operation, a secret or a published interface the
    170:  base branch's history reads as a one-at-a-time landing. When the base branch moves under the
    340:  `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level (a round's gate
    356:  on its fixed weight never starts ahead of it. With no history, too little, no reading
    834:All of it is committed with the change, at `/sdlc-factory:land` or `/sdlc:ship`, so history keeps

### Call 3

Command:
    sed -n 5265,5340p plugins/factory/scripts/factory.py; sed -n 5855,5910p plugins/factory/scripts/factory.py; sed -n 62,68p guide/review.md; sed -n 60,72p plugins/factory/agents/reviewer-code.md; sed -n 95,102p plugins/factory/agents/reviewer-code.md; sed -n 50,58p plugins/factory/agents/approver.md; sed -n 108,115p plugins/factory/agents/approver.md; sed -n 336,360p plugins/factory/README.md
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
      for them, nor does a check inside an agent's session (its session, or per command the command that runs
      it, holds a slot for it), and the
      cores a step ahead in line waits for count as in use for every step behind it, so a light step
      never overtakes a heavy one on CPU. A gate admitted by fit takes no turn: its cores already
      bound it, so two gates whose cores fit together run at once under the default `gate_jobs`; it
      takes the slots past the turns first, as an accept does, and a check inside an agent's session
      keeps its turn. While it waits for cores it keeps a free turn from the steps behind it, so a gate
      on its fixed weight never starts ahead of it. With no history, too little, no reading
      (Windows has none) or a reading that fails, even mid-wait, it falls back to its fixed weight
      exactly as before. Either way it is told its fixed weight's share in `SDLC_CPUS`, so a check
      given fewer slots never measures itself lighter and lighter. `[machine] slots` stays the bound,
      and the hand gate always takes a gate's fixed weight.

### Call 4

Command:
    grep -rn "_use_end\|HISTORY_ROWS\|_append_history" --include=*.py . | grep -v "^./plugins/factory/scripts/factory.py" | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5240:    already has, as `_use_end()` writes (374 R13): core reads that folder as the mark of a factory
    plugins/factory/scripts/factory.py:5269:    """What `_use_end()` measures a block from: the children's usage, the clock and the stamp."""
    plugins/factory/scripts/factory.py:5273:def _use_end(record: Path | None, start: tuple, fields: dict, where: Path | None = None) -> None:
    plugins/factory/scripts/factory.py:5293:            _append_history(where, {"step": fields["step"], "level": fields["level"],
    plugins/factory/scripts/factory.py:5306:def _append_history(where: Path, row: dict) -> None:
    plugins/factory/scripts/factory.py:5308:    atomically, keeping the last `HISTORY_ROWS` rows of each `(step, level)` in order. A trim that
    plugins/factory/scripts/factory.py:5322:            if counts[key] <= HISTORY_ROWS:
    plugins/factory/scripts/factory.py:5559:    R3), by `_use_end()`: a wait that ran out held nothing and writes none (R4). Measuring adds
    plugins/factory/scripts/factory.py:5604:            _use_end(record, measured, used, where)
    plugins/factory/scripts/factory.py:5746:            _use_end(record, measured, used, where)
    plugins/factory/scripts/factory.py:5860:# nearest rank of its last `HISTORY_ROWS` runs, once `HISTORY_MIN` exist (R1). High on purpose:
    plugins/factory/scripts/factory.py:5863:HISTORY_ROWS = 20
    plugins/factory/scripts/factory.py:5866:# Past this size the history is rewritten keeping the last `HISTORY_ROWS` rows of each key (R4).
    plugins/factory/scripts/factory.py:5891:    whose cores read (`_row_cores()`), the last `HISTORY_ROWS`, and their `HISTORY_PERCENTILE`th
    plugins/factory/scripts/factory.py:5899:    found = found[-HISTORY_ROWS:]
    tests/test_machine.py:2595:    """366 R1: the 90th percentile, by nearest rank, of the last `HISTORY_ROWS` rows of the
    tests/test_machine.py:2598:    assert (factory.HISTORY_ROWS, factory.HISTORY_MIN) == (20, 5)
    tests/test_machine.py:2728:    """366 R4: past `HISTORY_BYTES` the history is rewritten keeping the last `HISTORY_ROWS`
    tests/test_machine.py:2737:    factory._append_history(where, _hist("agent", "normal", [9.0])[0])

### Call 5

Command:
    grep -n "MACHINE_HISTORY\|_use_start\|monotonic\|_children_usage\|def _hist" tests/test_machine.py | head -40
Exit: 0
Output:
    1431:    assert factory._children_usage() is None
    2589:def _hist(step: str, level: str, cores: list[float]) -> list[dict]:
    2694:def _history(root: Path) -> list[dict]:
    2695:    path = _common(root) / factory.MACHINE_HISTORY
    2711:    real = factory.time.monotonic
    2712:    monkeypatch.setattr(factory, "_use_start", lambda: (factory._children_usage(), next(clock),
    2714:    monkeypatch.setattr(factory.time, "monotonic", lambda: real())
    2718:        monkeypatch.setattr(factory.time, "monotonic", lambda: next(clock))
    2719:    monkeypatch.setattr(factory.time, "monotonic", real)
    2735:    (where / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\n" for r in rows))
    2758:        if Path(path).name == factory.MACHINE_HISTORY:
    2773:    path = _common(root) / factory.MACHINE_HISTORY
    2995:    if factory._children_usage() is not None:  # no accounting writes no row (360 R5)

### Call 6

Command:
    sed -n 2585,2600p tests/test_machine.py; sed -n 2690,2790p tests/test_machine.py
Exit: 0
Output:
    def _seed(root: Path, step: str, level: str, cores: float, n: int = 6) -> None:
        """Give `(step, level)` `n` runs of `cores` each in the machine's history."""
        path = _common(root) / factory.MACHINE_HISTORY
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.writelines(json.dumps(r) + "\n" for r in _hist(step, level, [cores] * n))


    def _readings(monkeypatch, *values) -> list:
        """Stand `cpu_reading()` in with `values` in turn, the last kept; a load, None, an exception
        (raised) or a whole reading. What was read, one item a reading."""
        read: list = []
        queue = list(values)

        def reading():
            value = queue.pop(0) if len(queue) > 1 else queue[0]
            read.append(value)
            if isinstance(value, Exception):
                raise value
            if isinstance(value, int | float):
                return {"load": float(value), "stalled": False}

### Call 7

Command:
    grep -n "_history(\|MACHINE_HISTORY" tests/*.py | grep -v "def _history"
Exit: 0
Output:
    tests/test_adoption.py:136:def test_a_repo_moved_off_the_old_folder_numbers_on_from_its_history(tmp_path: Path) -> None:
    tests/test_archive.py:1369:def test_a_missing_counter_carries_on_from_the_closes_in_history(tmp_path) -> None:
    tests/test_board.py:1199:def test_the_estimate_is_capped_and_absent_without_history(repo) -> None:
    tests/test_factory_decisions.py:924:def test_restart_keeps_the_decision_as_history(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1716:def test_a_restart_makes_a_look_line_history(tmp_path, capsys) -> None:
    tests/test_factory_eval.py:89:    root = _history(tmp_path)
    tests/test_factory_eval.py:109:    root = _history(tmp_path)
    tests/test_hand_gate.py:762:    (common / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\n" for r in rows))
    tests/test_hand_gate.py:774:        assert factory.MACHINE_HISTORY not in text and "getloadavg" not in text, path.name
    tests/test_inbox.py:166:def test_the_next_id_counts_every_checkout_and_history(tmp_path: Path) -> None:
    tests/test_machine.py:2695:    path = _common(root) / factory.MACHINE_HISTORY
    tests/test_machine.py:2702:def test_a_measured_block_adds_to_the_machine_history(tmp_path, monkeypatch, recorded) -> None:
    tests/test_machine.py:2720:    [row] = _history(root)
    tests/test_machine.py:2735:    (where / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\n" for r in rows))
    tests/test_machine.py:2737:    factory._append_history(where, _hist("agent", "normal", [9.0])[0])
    tests/test_machine.py:2738:    kept = _history(root)
    tests/test_machine.py:2758:        if Path(path).name == factory.MACHINE_HISTORY:
    tests/test_machine.py:2766:    assert ran and _history(root) == []
    tests/test_machine.py:2773:    path = _common(root) / factory.MACHINE_HISTORY
    tests/test_retro.py:3914:def test_spec_view_reads_a_hand_specs_drift_from_history(tmp_path: Path) -> None:

### Call 8

Command:
    grep -n "def _fake_resource\|class _Usage\|def _use_rows\|def _repo\|def _common" tests/test_machine.py && sed -n "$(grep -n 'def _fake_resource' tests/test_machine.py | cut -d: -f1),+20p" tests/test_machine.py
Exit: 0
Output:
        """A stand-in `resource` module whose `getrusage` gives `readings` in turn."""
        import types

        mod = types.ModuleType("resource")
        mod.RUSAGE_CHILDREN = -1

        def getrusage(who):
            assert who == -1
            reading = readings.pop(0)
            if isinstance(reading, Exception):
                raise reading
            return reading

        mod.getrusage = getrusage
        monkeypatch.setitem(sys.modules, "resource", mod)


    @pytest.mark.parametrize(("platform", "kb"), [("darwin", 2048), ("linux", 2 * 1024 * 1024)])
    def test_use_row_reads_rusage_across_the_block(tmp_path, monkeypatch, platform, kb) -> None:
        """360 R2: `cpu` is user plus system time's difference across the block; `peak_kb` is

### Call 9

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks" 2>&1 | tail -15
Exit: 0
Output:
            before = factory.measured_cores(_history(root), "gate", "normal")
            assert before == 6.0
            for _ in range(factory.HISTORY_ROWS):
                _end_block(monkeypatch, root, tmp_path / "none", "gate", 0.2, 0.0)
    >       assert factory.measured_cores(_history(root), "gate", "normal") == before
    E       AssertionError: assert 0.0 == 6.0
    E        +  where 0.0 = <function measured_cores at 0x10829e0c0>([{'step': 'gate', 'level': 'normal', 'cores': 6.0, 'at': '2026-12-14T00:00:00Z'}, {'step': 'gate', 'level': 'normal', ...0, 'at': '2026-12-14T00:00:00Z'}, {'step': 'gate', 'le
    E        +    where <function measured_cores at 0x10829e0c0> = factory.measured_cores
    E        +    and   [{'step': 'gate', 'level': 'normal', 'cores': 6.0, 'at': '2026-12-14T00:00:00Z'}, {'step': 'gate', 'level': 'normal', ...0, 'at': '2026-12-14T00:00:00Z'}, {'step': 'gate', 'level': 'normal', 'cores': 6.0, 'at': '2026-12-

    tests/test_machine.py:2762: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_block_under_the_floor_adds_no_history_row
    FAILED tests/test_machine.py::test_instant_blocks_leave_the_measured_cores_as_they_were
    2 failed, 333 deselected in 1.59s

### Call 10

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''        if where is not None and wall > 0:'''
    b='''        if where is not None and wall >= HISTORY_MIN_WALL:  # a block that barely ran teaches nothing'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''HISTORY_MIN = 5
    '''
    b='''HISTORY_MIN = 5
    # A held block shorter than this, in seconds, adds no history row (375): a command that never
    # started or failed at once would pull its step's measure, and so its fit weight, down to 1.
    HISTORY_MIN_WALL = 2.0
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    was. And, with `where`, the git common dir, its cores added to `MACHINE_HISTORY` first, with
        or without a `record` (366 R4), so a `check` by hand teaches the history too."""'''
    b='''    was. And, with `where`, the git common dir, its cores added to `MACHINE_HISTORY` first, with
        or without a `record` (366 R4), so a `check` by hand teaches the history too, but only for a
        block that held `HISTORY_MIN_WALL` or longer (375)."""'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "HISTORY_MIN_WALL" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5282:    block that held `HISTORY_MIN_WALL` or longer (375)."""
    5293:        if where is not None and wall >= HISTORY_MIN_WALL:  # a block that barely ran teaches nothing
    5868:HISTORY_MIN_WALL = 2.0

### Call 11

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    s=s.replace("wall >= HISTORY_MIN_WALL:  # a block that barely ran teaches nothing","wall >= HISTORY_MIN_WALL:")
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 2785,2800p tests/test_machine.py
Exit: 0
Output:
    def test_a_history_that_cannot_be_written_never_stops_a_step(tmp_path, monkeypatch) -> None:
        """366 R4: a history write that fails writes nothing and raises nothing: the step runs and
        its change's use row is written exactly as before."""
        root = _repo(tmp_path)
        record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        _fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(3.0, 1)])
        real = factory._record_write

        def write(path, text, append=False):
            if Path(path).name == factory.MACHINE_HISTORY:
                raise PermissionError(path)
            return real(path, text, append)

        monkeypatch.setattr(factory, "_record_write", write)

### Call 12

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    a='''    _fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(3.0, 1)])
        real = factory._record_write

        def write(path, text, append=False):
            if Path(path).name == factory.MACHINE_HISTORY:
                raise PermissionError(path)
            return real(path, text, append)

        monkeypatch.setattr(factory, "_record_write", write)
        ran = []
        with factory.machine_slots(root, factory.machine_of(4), "008-x", "gate", record=record):
            ran.append(1)
        assert ran and _history(root) == []
    '''
    b='''    _fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(3.0, 1)])
        real = factory._record_write
        tried = []

        def write(path, text, append=False):
            if Path(path).name == factory.MACHINE_HISTORY:
                tried.append(path)
                raise PermissionError(path)
            return real(path, text, append)

        monkeypatch.setattr(factory, "_record_write", write)
        clock = iter([100.0, 110.0])  # past `HISTORY_MIN_WALL`, so the history write is tried (375)
        real_clock = factory.time.monotonic
        monkeypatch.setattr(factory, "_use_start", lambda: (factory._children_usage(), next(clock),
                                                            factory._utc_now()))  # fmt: skip
        ran = []
        with factory.machine_slots(root, factory.machine_of(4), "008-x", "gate", record=record):
            ran.append(1)
            monkeypatch.setattr(factory.time, "monotonic", lambda: next(clock))
        monkeypatch.setattr(factory.time, "monotonic", real_clock)
        assert ran and tried and _history(root) == []
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks or cannot_be_written or adds_to_the_machine_history or trim_keeps" 2>&1 | tail -5
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 329 deselected in 1.08s

### Call 14

Command:
    python3 - <<'EOF'
    import re
    def rep(p,a,b):
        s=open(p).read(); assert s.count(a)==1,(p,a); s=s.replace(a,b); open(p,'w',newline='\n').write(s)
    rep('plugins/factory/README.md','''  and a landing's apart), whether or not the change has a `runs/`. A step whose step and level have''','''  and a landing's apart), whether or not the change has a `runs/`; a block that held under 2
      seconds (a command that never started, an instant failure) adds none, so it can't pull its
      step's measure down. A step whose step and level have''')
    rep('plugins/factory/agents/reviewer-code.md','''   with no code is a finding; so is one with code but no test that would fail without it. Then''','''   with no code is a finding; so is one with code but no test that would fail without it, unless
       only a revert could fail it and the change's `checks.md` holds the check that proves it: then
       it is covered, and you never ask for a suite test for it. Then''')
    rep('plugins/factory/agents/reviewer-code.md','''with no code or no test, a wrong abstraction, poor error handling); PASS otherwise.''','''with no code, or with neither a test that would fail without it nor a `checks.md` check that
    proves it (only a revert could fail it), a wrong abstraction, poor error handling); PASS otherwise.''')
    rep('plugins/factory/agents/approver.md','''finding still open, a disagreement, a departure from the spec, a requirement with no test, a
    destructive operation and a secret stay looks, whatever the spec says.''','''finding still open, a disagreement, a departure from the spec, a requirement with neither a test
    that would fail without it nor a `checks.md` check that proves it (only a revert could fail it), a
    destructive operation and a secret stay looks, whatever the spec says. A requirement a sound
    `checks.md` section proves has its test: no look and no ESCALATE on that ground.''')
    rep('plugins/factory/agents/approver.md','''    Critical or High finding still open, a disagreement, a departure from the spec, a requirement
        with no test, or what touches''','''    Critical or High finding still open, a disagreement, a departure from the spec, a requirement
        with neither a test that would fail without it nor a `checks.md` check that proves it (only a
        revert could fail it), or what touches''')
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/README.md               |  4 ++-
     plugins/factory/agents/approver.md      |  9 ++++---
     plugins/factory/agents/reviewer-code.md |  7 +++--
     plugins/factory/scripts/factory.py      |  8 ++++--
     tests/test_machine.py                   | 48 ++++++++++++++++++++++++++++++++-
     5 files changed, 67 insertions(+), 9 deletions(-)

### Call 15

Command:
    grep -rln "reviewer-code.md\|approver.md" tests/ ; grep -rn "with no test\|no code or no test" tests/ | head
Exit: 0
Output:
    tests/test_factory_docs.py
    tests/test_archive.py
    tests/test_factory_decisions.py
    tests/test_skills.py
    tests/test_land.py
    tests/test_skills.py:1712:        "never a bare `[commands] check` or the test runner with no test named",
    tests/test_skills.py:1733:            "with no test named, not `factory.py check`" in flat
    tests/test_skills.py:2119:        "requirement with no test, a destructive operation and a secret stay looks" in flat

### Call 16

Command:
    sed -n 2100,2125p tests/test_skills.py
Exit: 0
Output:
        assert "Every reason you escalate for is a line of its own" in flat
        assert "a green `[commands] check` on the change would show is fixed" in flat


    def test_the_approver_raises_a_look_only_for_what_no_one_approved() -> None:
        """182: a published interface the approved spec's Contracts touched or the person's answers
        already cover is named for ship, not filed as a look; the kinds that stay looks stay; each
        look's reason starts with what to look at."""
        flat = " ".join((FACTORY / "agents" / "approver.md").read_text(encoding="utf-8").split())
        assert "*Contracts touched*" in flat and "under *For the person at ship*" in flat
        assert "no ledger line and no ESCALATE on that ground alone" in flat
        assert (
            "A Critical or High finding still open, a disagreement, a departure from the spec, a "
            "requirement with no test, a destructive operation and a secret stay looks" in flat
        )
        assert "`- ESCALATED: look: <what to look at> — <why>`" in flat


    def test_decide_names_what_a_look_asks_to_see() -> None:
        """182: decide's look question names the look's target and says what each answer records."""

### Call 17

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py 2>&1 | tail -5
Exit: 0
Output:
    tests/test_skills.py:1805: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_no_agent_but_the_builder_runs_checks - Asse...
    1 failed, 552 passed in 34.98s

### Call 18

Command:
    sed -n 1780,1810p tests/test_skills.py
Exit: 0
Output:
        "resolver": "**Never run a `checks.md` section**",
    }


    def test_no_agent_but_the_builder_runs_checks() -> None:
        """An agent wrote checks.md's commands, so only `accept` runs them, under a person's prompt:
        every agent with Bash but the builder, which writes them, that names checks.md is told never
        to run one, and none is told to run a section."""
        for name, tools in AGENT_TOOLS.items():
            if "Bash" not in tools or name == "builder":
                continue
            text = " ".join((FACTORY / "agents" / f"{name}.md").read_text(encoding="utf-8").split())
            assert "run each section" not in text, name
            if "checks.md" in text or name in NEVER_RUNS_CHECKS:
                assert NEVER_RUNS_CHECKS.get(name, "\0") in text, name
                assert "accept" in text, name


    def test_the_eval_and_the_review_write_reports_and_never_the_register() -> None:
        """Both write only under `.sdlc/reports/`, after one WAIT stating the agent runs; the eval

### Call 19

Command:
    grep -n -B2 -A3 "Never run a check yourself" plugins/factory/agents/reviewer-test.md; sed -n 60,75p plugins/factory/agents/reviewer-code.md
Exit: 0
Output:
    66:  that test (the process doc's *Acceptance*). **Never run a check yourself**, nor anything copied
    67-  from one: an agent may have written them, and the landing runs them (`factory.py accept` at
    68-  `/sdlc-factory:land`, `sdlc.py accept` at `/sdlc:ship` for a change shipped by hand) after a
    69-  person has seen each one. Read each `## ` section and judge it as you would a test: would it
    `for ($i = 0; $i -lt 30 -and -not (Test-Path out.log); $i++) { Start-Sleep 2 }`, and never echo
    `$?`, which PowerShell prints as `True` or `False`, never an exit. Cite each command exactly as it
    ran, in either shell.

    ## The passes

    1. **Correctness.** Walk the requirements one at a time and find the code for each. A requirement
       with no code is a finding; so is one with code but no test that would fail without it, unless
       only a revert could fail it and the change's `checks.md` holds the check that proves it: then
       it is covered, and you never ask for a suite test for it. Then
       look for what doesn't announce itself: an error swallowed, an edge case the spec names and the
       code doesn't handle (empty input, a missing file, a second run), a test that can't fail,
       behaviour changed where the diff doesn't say so.
    2. **Contract.** Every invariant in the policy doc the diff comes near.
    3. **Readability and architecture.** Names, control flow, existing patterns followed or a new one
       justified, module boundaries, abstraction at the level of its neighbours.

### Call 20

Command:
    python3 - <<'EOF'
    def rep(p,a,b):
        s=open(p).read(); assert s.count(a)==1,(p,a); s=s.replace(a,b); open(p,'w',newline='\n').write(s)
    rep('plugins/factory/agents/reviewer-code.md','''   only a revert could fail it and the change's `checks.md` holds the check that proves it: then
       it is covered, and you never ask for a suite test for it. Then
       look for what doesn't announce itself:''','''   only a revert could fail it and the change's `checks.md` holds the check that proves it: then
       it is covered, and you never ask for a suite test for it. Read the check; **never run a
       `checks.md` section yourself**: an agent may have written it, and the landing runs it
       (`factory.py accept`) after a person has seen it. Then look for what doesn't announce itself:''')
    rep('tests/test_skills.py','''    "reviewer-test": "**Never run a check yourself**",''','''    "reviewer-test": "**Never run a check yourself**",
        "reviewer-code": "**never run a `checks.md` section yourself**",''')
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 91%]
    .................................................                        [100%]
    553 passed in 6.83s

### Call 21

Command:
    tr -s '[:space:]' ' ' < plugins/factory/agents/reviewer-code.md | grep -qF "unless only a revert could fail it and the change's \`checks.md\` holds the check that proves it: then it is covered, and you never ask for a suite test for it" && tr -s '[:space:]' ' ' < plugins/factory/agents/reviewer-code.md | grep -qF 'Required one (a requirement with no code, or with neither a test that would fail without it nor a `checks.md` check that proves it (only a revert could fail it)'
Exit: 0
Output:
    (Bash completed with no output)

### Call 22

Command:
    test "$(tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -oF 'a requirement with neither a test that would fail without it nor a `checks.md` check that proves it (only a revert could fail it)' | wc -l | tr -d ' ')" = 2 && tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A requirement a sound `checks.md` section proves has its test: no look and no ESCALATE on that ground.' && ! tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'a requirement with no test'
Exit: 0
Output:
    (Bash completed with no output)

### Call 23

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_skills.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 24

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_machine.py tests/test_skills.py tests/test_factory_docs.py tests/test_hand_gate.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 14%]
    ........................................................................ [ 22%]
    ........................................................................ [ 29%]
    ........................................................................ [ 36%]
    ........................................................................ [ 44%]
    ........................................................................ [ 51%]
    ........................................................................ [ 58%]
    ........................................................................ [ 66%]
    ........................................................................ [ 73%]
    ........................................................................ [ 80%]
    ........................................................................ [ 88%]
    ........................................................................ [ 95%]
    .....................
    Command did not complete within its 120s timeout and was moved to the background (ID: bwagqfskv). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-375-checks-count-and-quiet-histo

### Call 25

Command:
    for i in $(seq 60); do grep -q "passed\|failed" /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-375-checks-count-and-quiet-history/78f80b63-8457-4d5e-b799-3c8bea4e48e4/tasks/bwagqfskv.output && break; sleep 5; done; tail -3 /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-375-checks-count-and-quiet-history/78f80b63-8457-4d5e-b799-3c8bea4e48e4/tasks/bwagqfskv.output
Exit: 0
Output:
    979 passed in 131.45s (0:02:11)

    [exited with code 0]

### Call 26

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks or cannot_be_written or adds_to_the_machine_history or trim_keeps or measured_cores" && uv run --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 328 deselected in 0.78s
    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 39%]
    ........................................................................ [ 52%]
    ........................................................................ [ 65%]
    ........................................................................ [ 78%]
    ........................................................................ [ 91%]
    .................................................                        [100%]
    553 passed in 6.54s

