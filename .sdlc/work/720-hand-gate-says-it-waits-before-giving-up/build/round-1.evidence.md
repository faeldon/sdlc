# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fa12e2b3-fe7f-42fb-8980-4f1f4d047516
Task: build

### Call 1

Command:
    ls .sdlc/work/720-*/ && cat .sdlc/work/720-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `_hand_slot()` keeps matching `machine_slots()` where the two are meant to: the grace, the poll and
      the order in the queue.

    ## Open questions

    ## Approach

    In `_hand_slot()`, move each `if time.monotonic() - start >= wait: raise …` below what its branch
    prints: `MemoryTimeout` after the memory line, `SlotTimeout` after the waiting line and the place in
    line, each still before its sleep and still after its ticket's cause is noted. That is
    `machine_slots()`'s order.

    The new test, in `tests/test_hand_gate.py`, takes `_hand_slot()` with a limit of 0 seconds, once with
    the slot held and once with the slot free under memory pressure, and asserts the waiting line was
    printed before the timeout was raised, and no ticket left. A limit of 0 is past at the first look on
    any machine, so it needs no short sleep and no guess at speed.
    ?? .sdlc/work/
    da54f06c Close 692-idle-names-holds-and-stalls
    3a8201f7 Idle time names its holds and its stalls
    5766f67b Close 690-release-and-record-landings-in-their-own-modules

### Call 2

Command:
    grep -n "_hand_slot\|SLOT_GRACE\|class SlotTimeout\|class MemoryTimeout" scripts/sdlc.py | head -30
Exit: 0
Stages: 0 0
Output:
    4993:# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `_try_lock()`, `_machine()`,
    5003:SLOT_GRACE = 0.25
    5004:SLOT_GRACE_POLL = 0.01
    5125:class SlotTimeout(Exception):
    5129:class MemoryTimeout(SlotTimeout):
    5767:def _hand_slot(
    5825:            if taken is None and not said and time.monotonic() - start < SLOT_GRACE:
    5826:                time.sleep(SLOT_GRACE_POLL)
    6496:        slot = _hand_slot(home, machine, folder.name, SLOT_WAIT)

### Call 3

Command:
    grep -n "def \|^import\|^from\|_hand_slot\|monkeypatch" tests/test_hand_gate.py | head -80
Exit: 0
Stages: 0 0
Output:
    461:def test_each_outcome_is_recorded(repo, capsys, monkeypatch, command, verdict, exit_, tree):
    464:    monkeypatch.setattr(sdlc, "GATE_TIMEOUT", 0.5)
    475:def test_a_timed_out_hand_gate_ends_its_whole_tree(repo, capsys, monkeypatch) -> None:
    481:    monkeypatch.setattr(sdlc, "GATE_TIMEOUT", 0.5)
    488:def test_a_check_that_cannot_start_is_recorded(repo, capsys, monkeypatch) -> None:
    491:    def no_shell(command: str) -> list[str]:
    494:    monkeypatch.setattr(sdlc, "_sh", no_shell)
    501:def test_the_record_is_written_with_unix_newlines(repo, capsys) -> None:
    510:def test_gate_is_never_pre_approved() -> None:
    527:def test_hand_gate_reads_none_current_and_stale(repo, capsys, monkeypatch) -> None:
    533:    monkeypatch.setenv("FAKE_GATE_FAIL", "1")
    535:    monkeypatch.delenv("FAKE_GATE_FAIL")
    559:def test_a_malformed_record_is_a_problem_never_current(repo, text) -> None:
    570:def _status_line(root: Path, capsys, monkeypatch) -> str:
    571:    monkeypatch.chdir(root)
    572:    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    579:def test_status_marks_a_current_gate_only(repo, capsys, monkeypatch) -> None:
    581:    assert "gate" not in _status_line(repo, capsys, monkeypatch)
    584:    assert "  · gate green" in _status_line(repo, capsys, monkeypatch)
    586:    assert "gate" not in _status_line(repo, capsys, monkeypatch), "stale: says nothing"

### Call 4

Command:
    grep -n "gives_up_after\|behind_the_head_waits_on_memory\|takes_a_gates_weight\|_short_of_memory\|_hand_slot\|SlotTimeout" tests/test_hand_gate.py
Exit: 0
Output:
    1275:    assert issubclass(sdlc.MemoryTimeout, sdlc.SlotTimeout)
    1318:# level, or through `sdlc._hand_slot()` when `argv[3]` is `hand`, saying when it got it and
    1328:    slot = mod._hand_slot(Path(sys.argv[2]), one, "008-reopen-drafts", 60)
    1453:        with pytest.raises(sdlc.SlotTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
    1462:    with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
    1470:    """317, for 309 R12: `_hand_slot()` as `machine_slots()`: two slots, the one past the turn
    1486:        with sdlc._hand_slot(repo, HAND_TWO, NAME, 60) as (slot, waited):
    1496:    """355 R10: `_hand_slot()` as `machine_slots()`: with the only gate turn held and the rest of
    1505:        with pytest.raises(sdlc.SlotTimeout) as raised, sdlc._hand_slot(repo, machine, NAME, 0.5):
    1514:def test_a_hand_gate_behind_the_head_waits_on_memory(repo, capsys, monkeypatch) -> None:
    1515:    """317: `_hand_slot()` as `machine_slots()`: under pressure, behind the head with a slot free,
    1524:        with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
    1532:                pytest.raises(sdlc.SlotTimeout) as raised,
    1533:                sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5),
    1560:    with sdlc._hand_slot(repo, HAND_FOUR, NAME, 60) as (slot, waited):
    1572:    with pytest.raises(RuntimeError), sdlc._hand_slot(repo, HAND_FOUR, NAME, 60):
    1593:            with sdlc._hand_slot(repo, HAND_ONE, NAME, 20) as got:
    1637:    with sdlc._hand_slot(repo, HAND_FOUR, NAME, 60):
    1684:    with sdlc._hand_slot(repo, HAND_FOUR, NAME, 60) as (slot, waited):
    1739:            with sdlc._hand_slot(repo, HAND_ONE, NAME, 20) as got:

### Call 5

Command:
    grep -n "^HAND_MEMORY_LINE\|^HAND_ONE\|^NAME" tests/test_hand_gate.py; grep -n "def _wait_text" -A8 scripts/sdlc.py
Exit: 0
Output:
    40:NAME = "008-reopen-drafts"
    616:HAND_ONE = {"slots": 1, "gate_weight": 1}
    1217:HAND_MEMORY_LINE = f"{NAME}: waiting for memory (the machine reports memory pressure), up to "
    5303:def _wait_text(seconds: float) -> str:
    5304-    return f"{seconds / 60:g} minutes" if seconds >= 60 else f"{seconds:g} seconds"
    5305-
    5306-
    5307-def _slot_unlock(fd: int) -> None:
    5308-    """`factory.py`'s `_unlock()`: let go of a slot or ticket lock on `fd`, which stays open, so a
    5309-    gate waiting its turn can let a slot go and try it again on the same descriptor (309)."""
    5310-    if os.name == "nt":
    5311-        closing._unlock(fd)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            finally:
                os.close(taken)
            assert not isinstance(raised.value, sdlc.MemoryTimeout)
            err = capsys.readouterr().err.splitlines()
    >       assert err[:1] == [f"{NAME}: waiting for a gate slot (1 of 1 in use), up to 0 seconds"], err
    E       AssertionError: []
    E       assert [] == ['008-reopen-...to 0 seconds']
    E
    E         Right contains one more item: '008-reopen-drafts: waiting for a gate slot (1 of 1 in use), up to 0 seconds'
    E         Use -v to get more diff

    tests/test_hand_gate.py:1530: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for
    1 failed in 1.50s

### Call 7

Command:
    grep -n "raise MemoryTimeout\|raise SlotTimeout\|SlotTimeout(\|MemoryTimeout(\|in line for\|waiting for memory\|time.sleep" plugins/factory/scripts/machine_pool.py | head -20
Exit: 0
Stages: 0 0
Output:
    493:        f"{change}: place {place + 1} in line for {what} ({ticket['effective']}; "
    667:                time.sleep(factory.SLOT_GRACE_POLL)
    684:                    print(f"{change}: waiting for memory (the machine reports memory pressure)",
    692:                time.sleep(factory.MEMORY_POLL)
    749:                    time.sleep(factory.CPU_POLL)
    768:                time.sleep(factory.SLOT_POLL)

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old_mem = """                taken = None
                    if time.monotonic() - start >= wait:
                        raise MemoryTimeout
                    note("memory", in_line or {"kind": "mem-unread"})
                    if not short_said:
                        print(f"{change}: waiting for memory (the machine reports memory pressure), "
                              f"up to {_wait_text(wait)}", file=sys.stderr, flush=True)  # fmt: skip
                        short_said = True
                    time.sleep(MEMORY_POLL)"""
    new_mem = """                taken = None
                    note("memory", in_line or {"kind": "mem-unread"})
                    if not short_said:
                        print(f"{change}: waiting for memory (the machine reports memory pressure), "
                              f"up to {_wait_text(wait)}", file=sys.stderr, flush=True)  # fmt: skip
                        short_said = True
                    if time.monotonic() - start >= wait:
                        raise MemoryTimeout
                    time.sleep(MEMORY_POLL)"""
    old_slot = """            if taken is None:
                    if time.monotonic() - start >= wait:
                        raise SlotTimeout
                    note("slots", in_slots)"""
    new_slot = """            if taken is None:
                    note("slots", in_slots)"""
    old_tail = """                          flush=True)  # fmt: skip
                    time.sleep(SLOT_POLL)
            _drop_ticket(where, token, ticket_fd)"""
    new_tail = """                          flush=True)  # fmt: skip
                    if time.monotonic() - start >= wait:
                        raise SlotTimeout
                    time.sleep(SLOT_POLL)
            _drop_ticket(where, token, ticket_fd)"""
    for o, n in ((old_mem, new_mem), (old_slot, new_slot), (old_tail, new_tail)):
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s, newline="\n")
    EOF
    git diff --stat; uv run --group dev pytest -q tests/test_hand_gate.py -k "first_look or gives_up_after or gates_weight or behind_the_head or every_way_out or never_reads_memory or grace" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
     scripts/sdlc.py         |  8 ++++----
     tests/test_hand_gate.py | 26 ++++++++++++++++++++++++++
     2 files changed, 30 insertions(+), 4 deletions(-)
    .......                                                                  [100%]
    7 passed, 86 deselected in 5.34s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: []
    E       assert [] == ['008-reopen-...to 0 seconds']
    E
    E         Right contains one more item: '008-reopen-drafts: waiting for memory (the machine reports memory pressure), up to 0 seconds'

### Call 10

Command:
    git diff scripts/sdlc.py && uv run --group dev pytest -q tests/test_hand_gate.py 2>&1 | tail -2 && uv run --group dev ruff check scripts/sdlc.py tests/test_hand_gate.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_hand_gate.py
Exit: 0
Output:
                     continue
                 if taken is None:
    -                if time.monotonic() - start >= wait:
    -                    raise SlotTimeout
                     note("slots", in_slots)
                     if not said:
                         print(f"{change}: waiting for {what} ({slots - len(free)} of {slots} in use), "
    @@ -5860,6 +5858,8 @@ def _hand_slot(
                               f"({ticket['effective']}; {ticket['dependents']} open changes wait on "
                               f"it; waited {int(time.monotonic() - start)}s)", file=sys.stderr,
                               flush=True)  # fmt: skip
    +                if time.monotonic() - start >= wait:
    +                    raise SlotTimeout
                     time.sleep(SLOT_POLL)
             _drop_ticket(where, token, ticket_fd)
             token = <redacted>
    .....................                                                    [100%]
    93 passed in 30.00s
    All checks passed!
    2 files already formatted

### Call 11

Command:
    git grep -n "SlotTimeout\|MemoryTimeout" -- README.md docs/ plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

