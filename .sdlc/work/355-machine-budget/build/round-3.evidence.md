# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4da979a8-ef95-487b-96a3-4658c96dc6ad
Task: rework

### Call 1

Command:
    grep -n "mine & set(free)\|mine = set(" plugins/factory/scripts/factory.py scripts/sdlc.py && sed -n 3925,3950p scripts/sdlc.py
Exit: 0
Output:
            token, ticket_fd = _take_ticket(where, change, _hand_dependents(home, change), need)
            said = short_said = False
            told = None
            while taken is None:
                queue = _queue_at(where, token, clear=True)
                place = next(i for i, t in enumerate(queue) if t["token"] == token)
                taken, free = _take_place(fds, queue, token, machine)
                if taken is None and not said and time.monotonic() - start < SLOT_GRACE:
                    time.sleep(SLOT_GRACE_POLL)
                    continue
                # Behind the head, a free slot means memory is read too (317), as `machine_slots()`.
                if (taken is not None or mine & set(free)) and _short_of_memory():
                    for k in taken or []:
                        _slot_unlock(fds[k])
                    taken = None
                    if time.monotonic() - start >= wait:
                        raise MemoryTimeout
                    if not short_said:
                        print(f"{change}: waiting for memory (the machine reports memory pressure), "
                              f"up to {_wait_text(wait)}", file=sys.stderr, flush=True)  # fmt: skip

### Call 2

Command:
    grep -n "_short_of_memory\|MemoryTimeout\|SlotTimeout\|def test_.*memory\|HAND_ONE =\|HAND_TWO =\|^sdlc = \|^SDLC\b\|_hand_slot(" tests/test_hand_gate.py | head -30
Exit: 0
Output:
    614:# The same through `sdlc._hand_slot()`, holding slot 0 for 60 seconds.
    619:sdlc = importlib.util.module_from_spec(spec)
    622:with sdlc._hand_slot(Path(sys.argv[2]), one, "008-reopen-drafts", 60) as (slot, waited):
    1160:def test_a_hand_gate_waits_while_memory_is_short(repo, capsys, monkeypatch, tmp_path, factory_on):
    1184:def test_a_hand_gate_past_its_memory_wait_refuses(repo, capsys, monkeypatch, tmp_path) -> None:
    1201:    assert issubclass(sdlc.MemoryTimeout, sdlc.SlotTimeout)
    1205:def test_the_memory_copies_are_the_factorys() -> None:
    1251:# `sdlc._hand_slot()` when `argv[3]` is `hand`, saying when it got it and holding it a moment.
    1260:    slot = mod._hand_slot(Path(sys.argv[2]), one, "008-reopen-drafts", 60)
    1384:        with pytest.raises(sdlc.SlotTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
    1393:    with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
    1401:    """317, for 309 R12: `_hand_slot()` as `machine_slots()`: two slots, one held, a live ticket
    1417:        with sdlc._hand_slot(repo, HAND_TWO, NAME, 60) as (slot, waited):
    1426:def test_a_hand_gate_behind_the_head_waits_on_memory(repo, capsys, monkeypatch) -> None:
    1427:    """317: `_hand_slot()` as `machine_slots()`: under pressure, behind the head with a slot free,
    1428:    it says, and gives up on, memory (`MemoryTimeout`), never a busy slot; with every slot held it
    1436:        with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
    1444:                pytest.raises(sdlc.SlotTimeout) as raised,
    1445:                sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5),
    1450:        assert not isinstance(raised.value, sdlc.MemoryTimeout)

### Call 3

Command:
    sed -n 1370,1455p tests/test_hand_gate.py
Exit: 0
Output:
            with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
                pass
            err = capsys.readouterr().err.splitlines()
            assert err == [HAND_MEMORY_LINE + "0.5 seconds"], err
            taken = os.open(where / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
            try:
                assert sdlc._try_lock(taken)
                with (
                    pytest.raises(sdlc.SlotTimeout) as raised,
                    sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5),
                ):
                    pass
            finally:
                os.close(taken)
            assert not isinstance(raised.value, sdlc.MemoryTimeout)
            err = capsys.readouterr().err.splitlines()
            assert err[0] == slot_line and not any("memory" in line for line in err), err
        finally:
            factory._drop_ticket(where, token, fd)
        assert _ticket_count(repo) == 0

### Call 4

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_a_gate_with_no_turn_free_never_reads_memory tests/test_hand_gate.py::test_a_hand_gate_with_no_turn_free_never_reads_memory tests/test_machine.py::test_a_heavy_step_is_not_starved_by_light_ones 2>&1 | grep -E "passed|failed|FAILED"
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_gate_with_no_turn_free_never_reads_memory
    FAILED tests/test_hand_gate.py::test_a_hand_gate_with_no_turn_free_never_reads_memory
    2 failed, 2 passed in 1.28s

### Call 5

Command:
    sed -n 5236,5242p plugins/factory/scripts/factory.py
Exit: 0
Output:
                if taken is None and not said and time.monotonic() - start < SLOT_GRACE:
                    time.sleep(SLOT_GRACE_POLL)
                    continue
                # A step behind the head reads memory too while a slot of its own is free (317):
                # under pressure the head lets its slots go, and the true reason to wait is memory.
                if (taken is not None or mine & set(free)) and _short_of_memory():
                    for k in taken or []:

### Call 6

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    427 files already formatted

### Call 7

Command:
    uv run --group dev pytest -q -n auto tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/test_factory_park.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 26%]
    ........................................................................ [ 53%]
    ........................................................................ [ 80%]
    ...................................................                      [100%]
    267 passed in 14.71s

### Call 8

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/355-machine-budget/plan.md"); t = p.read_text(encoding="utf-8")
    old = "- `tests/test_round_tests.py`'s `_resolve_trunk` cap rose"
    new = """- Round 2: a step behind the head reads memory only while `slot_pick()` gives it something of
      what is free, not while any slot of its range is free: with the whole pool a gate's range, a
      second gate with no turn free would otherwise wait, and park, on memory. The same in the hand
      gate's `_hand_slot()`. Tests: `test_a_gate_with_no_turn_free_never_reads_memory` (both copies),
      and a turnless gate ahead letting an agent and an accept start.
    - `tests/test_round_tests.py`'s `_resolve_trunk` cap rose"""
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    git status --short | grep -v "^ M" 
Exit: 0
Output:
    ?? .sdlc/work/355-machine-budget/
    ?? tests/test_machine.py

### Call 9

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 355 2>&1 | grep -E "passed|failed|FAILED|error|All checks|formatted|Validation"
Exit: 0
Output:
    All checks passed!
    427 files already formatted
    Command did not complete within its 600s timeout and was moved to the background (ID: bhnr3yunr). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-355-machine-budget/4da979a8-ef95

### Call 10

Command:
    F=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-355-machine-budget/4da979a8-ef95-487b-96a3-4658c96dc6ad/tasks/bhnr3yunr.output; for i in $(seq 55); do grep -qE "Validation passed|failed|error" "$F" && break; sleep 10; done; cat "$F"
Exit: 0
Output:
    All checks passed!
    427 files already formatted
    5717 passed, 61 skipped in 611.80s (0:10:11)
    ✔ Validation passed
    ✔ Validation passed

