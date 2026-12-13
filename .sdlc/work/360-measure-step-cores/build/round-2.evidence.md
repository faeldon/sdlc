# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 46fc17aa-f0a7-4ae1-9fcf-edd0c79674bb
Task: rework

### Call 1

Command:
    grep -n "def test_no_accounting" -A22 tests/test_machine.py; grep -n "def test_a_check_inside_an_agent" -A10 tests/test_machine.py; grep -n "def test_measuring_never_changes_a_step" -A25 tests/test_machine.py
Exit: 0
Output:
    1395-    assert STEPS["gate"](root) == 0
    1396-    assert "Verdict: PASS" in (folder / "build" / "round-1.gate.md").read_text(encoding="utf-8")
    1397-    assert not (folder / factory.MACHINE_USE).exists()
    1398-    monkeypatch.undo()
    1399-    root = _burning_change(tmp_path / "raising", monkeypatch, "check")
    1400-    _fake_resource(monkeypatch, [OSError("no accounting"), RuntimeError("odd")])
    1401-    assert STEPS["check"](root) == 0
    1402-    capfd.readouterr()
    1403-    assert not (root / ".sdlc" / "work" / NAME / factory.MACHINE_USE).exists()
    1404-    machine = factory.machine_of(6)
    1405-    with factory.machine_slots(root, machine, "009-y", "ui-agent") as (slot, _):
    1406-        assert slot is not None, "the slots weren't let go"
    1407-
    1408-
    1409-def _refusing(real):
    1410-    """`_record_write()`, refusing the use record alone."""
    1411-
    1412-    def write(path, text, append=False):
    1413-        if path.name == factory.MACHINE_USE.name:
    1414-            raise PermissionError(path)

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    old='''    record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        with factory.machine_slots(tmp_path, factory.machine_of(4), "008-x", "agent", record=record):
            pass
        assert (record / factory.MACHINE_USE).is_file(), "with the accounting, a row"
        (record / factory.MACHINE_USE).unlink()
        monkeypatch.setitem(sys.modules, "resource", None)'''
    new='''    record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        # The control: with an accounting (a stand-in, so it holds on Windows too), a row.
        _fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(2.0, 2)])
        with factory.machine_slots(tmp_path, factory.machine_of(4), "008-x", "agent", record=record):
            pass
        assert (record / factory.MACHINE_USE).is_file(), "with the accounting, a row"
        (record / factory.MACHINE_USE).unlink()
        monkeypatch.setitem(sys.modules, "resource", None)'''
    assert old in s; s=s.replace(old,new)
    old='''    root = _burning_change(tmp_path, monkeypatch, "check")
        monkeypatch.setenv(factory.MACHINE_HELD, "1")
        assert STEPS["check"](root) == 0
        [row] = _use_rows(root / ".sdlc" / "work" / NAME)
        assert (row["step"], row["weight"], row["nested"]) == ("check", 3, 1), row'''
    new='''    root = _burning_change(tmp_path, monkeypatch, "check")
        monkeypatch.setattr(factory, "usable_cores", lambda: 18)
        monkeypatch.setenv(factory.MACHINE_HELD, "1")
        assert STEPS["check"](root) == 0
        [row] = _use_rows(root / ".sdlc" / "work" / NAME)
        assert (row["step"], row["weight"], row["nested"]) == ("check", 3, 1), row
        assert row["share"] == 12, "the share is the gate's whole weight's, as the check is told"'''
    assert old in s; s=s.replace(old,new)
    old='''    assert not (folder / factory.MACHINE_USE).exists()
        monkeypatch.undo()
        root = _burning_change(tmp_path / "raising", monkeypatch, "check")
        _fake_resource(monkeypatch, [OSError("no accounting"), RuntimeError("odd")])
        assert STEPS["check"](root) == 0
        capfd.readouterr()
        assert not (root / ".sdlc" / "work" / NAME / factory.MACHINE_USE).exists()
        machine = factory.machine_of(6)
        with factory.machine_slots(root, machine, "009-y", "ui-agent") as (slot, _):
            assert slot is not None, "the slots weren't let go"
    '''
    new='''    assert not (folder / factory.MACHINE_USE).exists()
        _every_slot_free(root, 6)
        monkeypatch.undo()
        root = _burning_change(tmp_path / "raising", monkeypatch, "check")
        _fake_resource(monkeypatch, [OSError("no accounting"), RuntimeError("odd")])
        assert STEPS["check"](root) == 0
        capfd.readouterr()
        assert not (root / ".sdlc" / "work" / NAME / factory.MACHINE_USE).exists()
        _every_slot_free(root, 6)


    def _every_slot_free(root: Path, slots: int) -> None:
        """Assert every slot of the pool can be taken now: none was kept by a step gone."""
        with ExitStack() as stack:
            _hold_all(stack, root, slots)


    @pytest.mark.parametrize("pooled", [True, False])
    def test_a_step_that_raises_is_still_measured(tmp_path, monkeypatch, pooled) -> None:
        """360 R3: an exception leaving the block still writes its row, on the pooled path and on the
        path that takes nothing (a check inside an agent whose weight covers it), and is raised as
        it was."""
        root = _repo(tmp_path)
        record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        _fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(3.0, 1)])
        machine = factory.machine_of(4)
        held = 0 if pooled else machine["gate_weight"]
        with (
            pytest.raises(RuntimeError, match="the step failed"),
            factory.machine_slots(root, machine, "008-x", "gate", held=held, record=record) as got,
        ):
            assert (got[0] is not None) is pooled
            raise RuntimeError("the step failed")
        [row] = _use_rows(record)
        assert (row["cpu"], row["weight"], row["nested"]) == (2.0, 3 if pooled else 0, held), row
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  Once such a step held its slots, it also adds a row to the change's `runs/machine-use.jsonl`
      as it lets them go, failed or timed out included:'''
    new='''  Every step with a change folder, whether it waited or not, also adds a row to the change's
      `runs/machine-use.jsonl` as it lets its slots go, failed or timed out included:'''
    assert old in s; s=s.replace(old,new)
    old='''  commands it ran. Where the platform has no such accounting (Windows) no row is written, nor in
      a change with no `runs/` folder (a `check` on a change built by hand leaves it as it was). Close'''
    new='''  commands it ran. Where the platform has no such accounting (Windows) no row is written, nor in
      a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was, unless
      it had to wait for the machine, when its wait row has already made `runs/`. Close'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)

    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''covers the session and the commands it ran. A step that never held its slots writes none, a
    change with no `runs/` folder (one built by hand) gets none, and where the platform has no such
    accounting (Windows) none is written.'''
    new='''covers the session and the commands it ran. A step that never held its slots writes none, a
    change with no `runs/` folder gets none (a `check` on a change built by hand leaves it as it was,
    unless it had to wait for the machine, when its wait row has already made `runs/`), and where the
    platform has no such accounting (Windows) none is written.'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "Writes$\|Writes nothing" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    1478:    round whose build left the docs, makes the run full before any reviewer has read it. Writes
    2802:    is refused. Writes nothing."""
    5756:    the command's: an agent's full run of the suite, waiting its turn with the gates. Writes
    6159:    decision said so: refused unless `verdicts` names `upgrade`. Writes

### Call 3

Command:
    sed -n 5753,5762p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """Run the base branch's `[commands] check` in the change's worktree, as `gate` does, holding
        a gate's weight in the machine's pool while it runs, less what the agent session that runs it
        already holds (`MACHINE_HELD`, 355 R7), its output straight through and its exit code
        the command's: an agent's full run of the suite, waiting its turn with the gates. Writes
        nothing and proves nothing to the script: the gate's record stays the one proof of a build.
        With the base branch's `[park] exit` set, the output is caught and printed once the command
        ends, so a busy answer's lines can be read: its code is returned unchanged, with one
        `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12)."""
        folder, refusal = find_change(root, ident)
        if refusal:

### Call 4

Command:
    grep -n "_use_end(record, measured, used)" -B4 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5431-        measured = _use_start()
    5432-        try:
    5433-            yield None, 0.0
    5434-        finally:
    5435:            _use_end(record, measured, used)
    --
    5523-        measured = _use_start()
    5524-        try:
    5525-            yield taken[0], waited
    5526-        finally:
    5527:            _use_end(record, measured, used)

### Call 5

Command:
    cp plugins/factory/scripts/factory.py /tmp/factory-360.bak && python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    s=s.replace('''        try:
                yield None, 0.0
            finally:
                _use_end(record, measured, used)''','''        yield None, 0.0
            _use_end(record, measured, used)''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 0 "tests/test_machine.py::test_a_step_that_raises_is_still_measured" 2>&1 | tail -3; cp /tmp/factory-360.bak plugins/factory/scripts/factory.py && git diff --stat plugins/factory/scripts/factory.py
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_step_that_raises_is_still_measured[False]
    1 failed, 1 passed in 0.34s
     plugins/factory/scripts/factory.py | 93 ++++++++++++++++++++++++++++++++++----
     1 file changed, 83 insertions(+), 10 deletions(-)

### Call 6

Command:
    uv run --group dev ruff format tests/test_machine.py plugins/factory/scripts/factory.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    2 files left unchanged
    All checks passed!
    411 files already formatted

### Call 7

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py::test_no_accounting_writes_no_row_and_the_step_runs tests/test_machine.py::test_a_check_inside_an_agent_names_what_its_caller_held tests/test_machine.py::test_measuring_never_changes_a_step tests/test_machine.py::test_a_step_that_raises_is_still_measured tests/test_machine.py::test_a_failed_or_timed_out_step_is_measured tests/test_metrics.py::test_docs_name_the_use_record
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 5.51s

### Call 8

Command:
    python3 - <<'EOF'
    p='.sdlc/work/360-measure-step-cores/plan.md'
    s=open(p).read()
    i=s.index("- R3:")
    j=s.index("\n- R4:")
    s=s[:i]+'''- R3: `test_a_failed_or_timed_out_step_is_measured`: a check exiting 1, one past a patched
      `GATE_TIMEOUT`, and `cmd_check()`'s `return 1` on a timeout; and
      `test_a_step_that_raises_is_still_measured`, an exception leaving the block on the pooled path
      and on the path that takes nothing.'''+s[j:]
    open(p,'w').write(s)
    EOF
    grep -n "R3:" -A4 .sdlc/work/360-measure-step-cores/plan.md
Exit: 0
Output:
    70:- R3: `test_a_failed_or_timed_out_step_is_measured`: a check exiting 1, one past a patched
    71-  `GATE_TIMEOUT`, and `cmd_check()`'s `return 1` on a timeout; and
    72-  `test_a_step_that_raises_is_still_measured`, an exception leaving the block on the pooled path
    73-  and on the path that takes nothing.
    74-- R4: `test_a_wait_that_runs_out_writes_no_use_row`.

### Call 9

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 44%]
    ........................................................................ [ 89%]
    .................                                                        [100%]
    161 passed in 49.14s

