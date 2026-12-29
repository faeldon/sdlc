"""The gate queue (309): a waiting gate's ticket in the git common dir, the order a freed slot is
given in (`queue_order()`), the person's `urgent`, and the hand gate's, `status`'s and the board's
reading of it, each through `run_records.py`, the one reader (495).

`factory.py` is loaded by path, once, in `factory_helpers.py`; `run_records.py` by path here.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

import pytest
from factory_helpers import (
    FACTORY_PY,
    NAME,
    ROOT,
    _build_report,
    _change,
    _gate_config,
    _git,
    factory,
    sdlc,
)
from test_board import MACHINE, QUEUED, READ_AT, _cpu, _nodes, _run_cards, _text, needs_node

RECORDS_PY = ROOT / "scripts" / "run_records.py"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


records = _load("run_records_queue", RECORDS_PY)


@pytest.fixture(autouse=True)
def _one_slot(monkeypatch) -> None:
    """A pool of one slot unless a test sets `[machine] slots` (355): every gate here weighs 1, as
    before the machine's budget, whatever this machine's cores."""
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 1)


NOW = 1_000_000.0


def _ticket(token: str, change: str, level: str = "normal", dependents: int = 0,
            ago: float = 10.0) -> dict:  # fmt: skip
    return {"token": token, "change": change, "level": level, "dependents": dependents,
            "pid": 1, "since": NOW - ago}  # fmt: skip


# R2's table: each ticket, and the order it must come out in, by token.
TABLE = [
    _ticket("a", "001-a", ago=100),
    _ticket("b", "002-b", dependents=2, ago=5),
    _ticket("c", "003-c", level="land", ago=1),
    _ticket("d", "004-d", dependents=2, ago=50),
    _ticket("e", "005-e", ago=100),
    _ticket("f", "006-f", level="land", dependents=1, ago=0.5),
    _ticket("g", "007-g", ago=20),
]
URGENT = {"007-g", "003-c"}
ORDER = ["f", "c", "g", "d", "b", "a", "e"]


# ---------------------------------------------------------------- R2, R3: the order


@pytest.mark.portable
def test_the_queue_orders_by_level_then_dependents_then_wait() -> None:
    """R2: `land`, then `urgent`, then `normal`; within a level more dependents first; then the
    earlier `since`; then the token. A change marked urgent ranks `urgent` unless it is `land`."""
    got = records.queue_order(list(reversed(TABLE)), URGENT, NOW)
    assert [t["token"] for t in got] == ORDER
    levels = {t["token"]: t["effective"] for t in got}
    assert levels == {"f": "land", "c": "land", "g": "urgent", "d": "normal", "b": "normal",
                      "a": "normal", "e": "normal"}  # fmt: skip
    assert records.queue_order([], set(), NOW) == []


@pytest.mark.portable
def test_a_long_wait_counts_as_urgent() -> None:
    """R3: a `normal` ticket waiting `URGENT_AFTER` or more ranks `urgent`: above a fresh
    `normal`, even one with more dependents, and still below `land`."""
    old = _ticket("o", "001-old", ago=factory.run_records.URGENT_AFTER)
    young = _ticket("y", "002-young", dependents=5, ago=factory.run_records.URGENT_AFTER - 1)
    land = _ticket("l", "003-land", level="land", ago=1)
    got = records.queue_order([young, old, land], set(), NOW)
    assert [(t["token"], t["effective"]) for t in got] == [
        ("l", "land"),
        ("o", "urgent"),
        ("y", "normal"),
    ]


@pytest.mark.portable
def test_urgent_after_is_inside_the_slot_wait() -> None:
    """R3: a normal wait turns urgent before it would park."""
    assert 0 < factory.run_records.URGENT_AFTER < factory.SLOT_WAIT


@pytest.mark.portable
@pytest.mark.parametrize(
    ("text", "reads"),
    [
        ('{"change": "008-x", "level": "land", "dependents": 2, "pid": 7, "since": 12.5}', True),
        ('{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 12}', True),
        ('{"change": "008-x", "level": "urgent", "dependents": 0, "pid": 7, "since": 12}', False),
        ('{"change": "008-x", "level": "normal", "dependents": -1, "pid": 7, "since": 12}', False),
        (
            '{"change": "008-x", "level": "normal", "dependents": true, "pid": 7, "since": 12}',
            False,
        ),
        ('{"change": 8, "level": "normal", "dependents": 0, "pid": 7, "since": 12}', False),
        ('{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7}', False),
        (
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"cause": "memory"}',
            True,
        ),
        (
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"cause": "slots"}',
            True,
        ),
        (
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"cause": 3}',
            True,
        ),
        (
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"turn": false}',
            True,
        ),
        (
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"turn": true}',
            True,
        ),
        (
            '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
            '"turn": "no"}',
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
    assert (records.read_ticket(text) is not None) is reads
    assert records.read_urgent(text) == set()
    urgent = '{"changes": {"008-x": "2026-12-07T10:00:00Z", "9": "x"}}'
    assert records.read_urgent(urgent) == {"008-x", "9"}
    assert [t["token"] for t in records.queue_order(TABLE, URGENT, NOW)] == ORDER


@pytest.mark.portable
@pytest.mark.parametrize(("extra", "turn"), [
    (', "turn": false', False), (', "turn": true', True), (', "turn": "no"', True),
    (', "turn": 0', True), ("", True),
])  # fmt: skip
def test_a_ticket_needs_a_turn_unless_it_says_false(extra, turn) -> None:
    """370 R1: a ticket needs a gate's turn unless it holds the JSON boolean `false`: a missing
    field, an older writer's or the hand gate's, and any other value need one."""
    text = f'{{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1{extra}}}'
    assert records.read_ticket(text)["turn"] is turn


@pytest.mark.portable
@pytest.mark.parametrize(("extra", "wide"), [
    ("", False), (', "wide": true', True), (', "wide": false', False),
    (', "wide": "yes"', False), (', "wide": 1', False),
])  # fmt: skip
def test_a_ticket_is_wide_only_when_it_says_true(extra, wide) -> None:
    """598 R4: a ticket waits in the wide room only when it holds the JSON boolean `true`: an
    older writer's, the hand gate's, and any other value keep the agents' room."""
    text = f'{{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1{extra}}}'
    assert records.read_ticket(text)["wide"] is wide


# ---------------------------------------------------------------- the factory's wait (R1, R4–R13)

# A child that holds slot 0 through `gate_slot()`, says so, and holds it `argv[3]` seconds (or
# until killed), stamping when it lets go into `argv[4]`.
HOLD = """\
import importlib.util, sys, time
from pathlib import Path
spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
factory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(factory)
one = factory.machine_pool.machine_of(1)
with factory.machine_pool.machine_slots(Path(sys.argv[2]), one, "001-holder") as (slot, waited):
    print(f"held {slot}", flush=True)
    time.sleep(float(sys.argv[3]))
    Path(sys.argv[4]).write_text(repr(time.time()), encoding="utf-8")
"""
# A child that waits for one slot as change `argv[3]` at level `argv[4]`, with `argv[5]`
# dependents, says when it got it, and holds it `argv[6]` seconds.
WAIT = """\
import importlib.util, sys, time
from pathlib import Path
spec = importlib.util.spec_from_file_location("factory_child", sys.argv[1])
factory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(factory)
factory.machine_pool.gate_dependents = lambda root, change: int(sys.argv[5])
one = factory.machine_pool.machine_of(1)
with factory.machine_pool.machine_slots(Path(sys.argv[2]), one, sys.argv[3], "gate", sys.argv[4]) as (slot, _):
    print(f"got {sys.argv[3]} {time.time()!r}", flush=True)
    time.sleep(float(sys.argv[6]))
"""  # noqa: E501


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    return root


def _common(root: Path) -> Path:
    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))


def _tickets(root: Path) -> list[Path]:
    return sorted(_common(root).glob("sdlc-factory-gate-ticket-*"))


def _until(what, seconds: float = 20.0) -> None:
    """Poll `what()` until it is true, failing past `seconds`."""
    end = time.monotonic() + seconds
    while not what():
        assert time.monotonic() < end, "timed out waiting"
        time.sleep(0.05)


def _jsons(root: Path) -> int:
    return len(list(_common(root).glob(factory.run_records.TICKET_GLOB)))


def _holder(root: Path, tmp_path: Path, seconds: float = 120.0) -> subprocess.Popen:
    child = subprocess.Popen(
        [sys.executable, "-c", HOLD, str(FACTORY_PY), str(root), str(seconds),
         str(tmp_path / "released")],
        stdout=subprocess.PIPE, encoding="utf-8",
    )  # fmt: skip
    assert child.stdout.readline().strip() == "held 0"
    return child


def _waiter(root: Path, change: str, level: str, dependents: int = 0) -> subprocess.Popen:
    return subprocess.Popen(
        [sys.executable, "-c", WAIT, str(FACTORY_PY), str(root), change, level, str(dependents),
         "0.3"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
    )  # fmt: skip


def _kill(child: subprocess.Popen) -> None:
    child.kill()
    child.wait()


def _first_to_get(waiters: list[subprocess.Popen]) -> str:
    got = []
    for w in waiters:
        out, err = w.communicate(timeout=60)
        assert w.returncode == 0, (out, err)
        _, change, when = out.split()
        got.append((float(when), change))
    return min(got)[1]


def test_a_waiting_gate_leaves_a_ticket_and_takes_it_away(tmp_path, monkeypatch) -> None:
    """R1: a ticket while a gate waits, with its fields; none once it takes a slot, nor after a
    slot wait expires, a memory wait expires, or an exception."""
    root = _repo(tmp_path)
    holder = _holder(root, tmp_path)
    try:
        waiter = _waiter(root, "008-x", "land", 2)
        _until(lambda: _jsons(root) == 1)
        (path,) = _common(root).glob(factory.run_records.TICKET_GLOB)
        ticket = factory.run_records.read_ticket(path.read_text(encoding="utf-8"))
        assert ticket["change"] == "008-x" and ticket["level"] == "land", ticket
        assert ticket["dependents"] == 2 and ticket["pid"] == waiter.pid, ticket
        assert abs(ticket["since"] - time.time()) < 30, ticket
        token = path.name[len("sdlc-factory-gate-ticket-") : -len(".json")]
        assert (_common(root) / factory.run_records.TICKET_LOCK.format(token)).is_file()
    finally:
        _kill(holder)
    waiter.communicate(timeout=60)
    assert waiter.returncode == 0 and _tickets(root) == [], "the ticket outlived its wait"

    monkeypatch.setattr(factory, "SLOT_WAIT", 0.5)
    holder = _holder(root, tmp_path)
    try:
        with (
            pytest.raises(factory.SlotWaitExpired),
            factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
        ):
            pass
    finally:
        _kill(holder)
    assert _tickets(root) == [], "a slot wait that expired left its ticket"

    monkeypatch.setattr(factory, "MEMORY_POLL", 0.1)
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: True)
    with (
        pytest.raises(factory.MemoryWaitExpired),
        factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
    ):
        pass
    assert _tickets(root) == [], "a memory wait that expired left its ticket"

    def boom() -> bool:
        raise RuntimeError("boom")

    monkeypatch.setattr(factory.machine_pool, "_short_of_memory", boom)
    with (
        pytest.raises(RuntimeError),
        factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
    ):
        pass
    assert _tickets(root) == [], "an exception left its ticket"


def test_a_freed_slot_goes_to_the_landing_first(tmp_path) -> None:
    """R4: a `normal` waiter that came first and a `land` waiter that came later: the slot, once
    free, goes to the landing."""
    root = _repo(tmp_path)
    holder = _holder(root, tmp_path)
    try:
        build = _waiter(root, "001-build", "normal")
        _until(lambda: _jsons(root) == 1)
        land = _waiter(root, "002-land", "land")
        _until(lambda: _jsons(root) == 2)
    finally:
        _kill(holder)
    assert _first_to_get([build, land]) == "002-land"


def test_a_freed_slot_goes_to_the_change_others_wait_on(tmp_path) -> None:
    """R4: two `normal` waiters; the later one has more dependents, and gets the slot first."""
    root = _repo(tmp_path)
    holder = _holder(root, tmp_path)
    try:
        lone = _waiter(root, "001-lone", "normal", 0)
        _until(lambda: _jsons(root) == 1)
        awaited = _waiter(root, "002-awaited", "normal", 2)
        _until(lambda: _jsons(root) == 2)
    finally:
        _kill(holder)
    assert _first_to_get([lone, awaited]) == "002-awaited"


class _Asked(Exception):
    pass


@pytest.mark.parametrize(
    "how, level",
    [("gate", "normal"), ("check", "normal"), ("land", "land"), ("land-build", "land")],
)
def test_each_gate_asks_its_level(tmp_path, monkeypatch, how, level) -> None:
    """R5: a landing's gate, with or without `--build`, asks for `land`; a build round's gate and
    an agent's `check` for `normal`."""
    root = _change(tmp_path)
    _gate_config(root, "true", 'build = "true"\n')
    _build_report(root, 1)
    asked = []

    def slot(root, machine, change, kind="gate", level="normal", held=0, **_):
        asked.append((kind, level))
        raise _Asked

    monkeypatch.setattr(factory.machine_pool, "machine_slots", slot)
    if how.startswith("land"):
        monkeypatch.setattr(factory, "land_round", lambda folder: 1)
        monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
        monkeypatch.setattr(factory, "_record_land", lambda *a: None)
    with pytest.raises(_Asked):
        if how == "check":
            factory.cmd_check(root, "008")
        else:
            factory.cmd_gate(root, "008", how.startswith("land"), build=how == "land-build")
    assert asked == [("gate", level)]


def _worktree(root: Path, name: str, front: str, held: str | None = None) -> None:
    """A change worktree `name`, its intent's frontmatter holding `front`, and `held` as its
    `runs/held.md`'s ids."""
    tree = root / ".claude" / "worktrees" / name
    _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
    folder = tree / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(f"---\nid: {name[:3]}\n{front}---\n\n# {name}\n",
                                      encoding="utf-8")  # fmt: skip
    if held is not None:
        (folder / "runs").mkdir()
        (folder / "runs" / "held.md").write_text(f"HELD: {held}\nSINCE: 2026-12-07T10:00:00Z\n",
                                                 encoding="utf-8")  # fmt: skip


def test_dependents_count_open_changes_that_wait(tmp_path) -> None:
    """R6: each open change whose `depends_on:` or `runs/held.md` names the change, once; never a
    dropped one, the change itself, or one naming a number that only shares a prefix."""
    root = _change(tmp_path)
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("idea:\n", "idea:\n"
                      "depends_on: [008]\n"), encoding="utf-8")  # fmt: skip
    _worktree(root, "010-waits", "stage: build\ndepends_on: [008]\n")
    _worktree(root, "011-held", "stage: plan\n", held="8")
    _worktree(root, "012-both", "stage: plan\ndepends_on: [008-reopen-drafts]\n", held="008")
    _worktree(root, "013-dropped", "stage: dropped\ndepends_on: [008]\n")
    _worktree(root, "014-prefix", "stage: build\ndepends_on: [80, 0080]\n")
    _worktree(root, "015-block", "stage: build\ndepends_on:\n  - 8\n")
    assert factory.machine_pool.gate_dependents(root, NAME) == 4
    assert factory.machine_pool.gate_dependents(root, "010-waits") == 0


def test_an_unreadable_intent_elsewhere_never_stops_the_count(tmp_path) -> None:
    """C1: another worktree whose `intent.md` isn't UTF-8 is skipped, and the rest still count."""
    root = _change(tmp_path)
    _worktree(root, "010-waits", "stage: build\ndepends_on: [008]\n")
    _worktree(root, "011-garbled", "stage: build\ndepends_on: [008]\n")
    garbled = root / ".claude" / "worktrees" / "011-garbled" / ".sdlc" / "work" / "011-garbled"
    (garbled / "intent.md").write_bytes(b"---\nstage: build\ndepends_on: [008]\n---\n\xff\xfe\n")
    assert factory.machine_pool.gate_dependents(root, NAME) == 1


@pytest.mark.portable
def test_a_dead_ticket_is_ignored_and_cleared(tmp_path) -> None:
    """R9, the waiter's half: a ticket whose lock no process holds, ahead of a waiter at `land`,
    keeps no slot idle, and the waiter removes it, json and lock file both."""
    root = _repo(tmp_path)
    common = _common(root)
    ticket = {"change": "009-gone", "level": "land", "dependents": 9, "pid": 1, "since": 1.0}
    dead = common / factory.run_records.TICKET_NAME.format("1-deadbeef")
    dead.write_text(json.dumps(ticket), encoding="utf-8")
    (common / factory.run_records.TICKET_LOCK.format("1-deadbeef")).write_text("", encoding="utf-8")
    with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
        slot,
        waited,
    ):
        assert (slot, waited) == (0, 0.0)
    assert _tickets(root) == [], "the dead ticket was left"


def test_nothing_preempts_a_running_gate(tmp_path) -> None:
    """R10: a `land` waiter that comes while a `normal` gate holds the only slot waits until that
    gate lets it go on its own; the holder ends as it would."""
    root = _repo(tmp_path)
    holder = _holder(root, tmp_path, seconds=1.5)
    with factory.machine_pool.machine_slots(
        root, factory.machine_pool.machine_of(1), NAME, "gate", "land"
    ) as (
        slot,
        waited,
    ):
        got = time.time()
    holder.wait(timeout=30)
    assert holder.returncode == 0, "the running gate was stopped"
    assert got >= float((tmp_path / "released").read_text()) and waited >= 0.5, waited


def test_memory_pressure_holds_the_head_of_the_queue(tmp_path, monkeypatch) -> None:
    """R11: under pressure the head of the queue lets a free slot go, and the ticket behind it,
    reading no pressure, never takes it; past `SLOT_WAIT` the head gives up as before."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory, "SLOT_WAIT", 2.0)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.1)
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: True)
    raised = []

    def head() -> None:
        try:
            with factory.machine_pool.machine_slots(
                root, factory.machine_pool.machine_of(1), NAME, "gate", "land"
            ):
                pass
        except factory.MemoryWaitExpired:
            raised.append(time.time())

    thread = threading.Thread(target=head)
    thread.start()
    _until(lambda: _jsons(root) == 1)
    behind = _waiter(root, "009-behind", "normal")
    thread.join(timeout=30)
    out, err = behind.communicate(timeout=60)
    assert raised, "the head never gave up"
    assert float(out.split()[2]) >= raised[0], "a ticket behind took the head's slot"


def test_an_uncontested_gate_starts_as_before(tmp_path, capsys) -> None:
    """R12: alone with a free slot, or with a slot to spare for every ticket ahead (an agent's,
    which takes the top slot, leaving the turn, 481), a gate takes a slot with no wait and says
    nothing."""
    root = _repo(tmp_path)
    with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
        slot,
        waited,
    ):
        assert (slot, waited) == (0, 0.0)
    where = _common(root)
    token, fd = factory.machine_pool._take_ticket(where, "009-ahead", "land", 0, "agent")
    try:
        with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(2), NAME) as (
            slot,
            waited,
        ):
            assert (slot, waited) == (0, 0.0)
    finally:
        factory.machine_pool._drop_ticket(where, token, fd)
    assert capsys.readouterr().err == ""
    assert _tickets(root) == []


def test_the_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait(
    tmp_path, capsys, monkeypatch
) -> None:
    """317, for R12: two slots, the one past the turn held; a live ticket ahead, dropped just after
    the gate's own appears, as a gate ahead that has taken its slot drops its ticket a moment
    later. Within `SLOT_GRACE` the gate takes the free turn with no wait and says nothing; with no
    grace it would say it waits."""
    monkeypatch.setattr(factory, "SLOT_GRACE", 5.0)
    root = _repo(tmp_path)
    where = _common(root)
    taken = os.open(where / factory.SLOT_NAME.format(1), os.O_RDWR | os.O_CREAT, 0o644)
    token, fd = factory.machine_pool._take_ticket(where, "009-ahead", "land", 0)

    def drop() -> None:
        _until(lambda: _jsons(root) == 2)
        factory.machine_pool._drop_ticket(where, token, fd)

    thread = threading.Thread(target=drop)
    try:
        assert factory._try_lock(taken)
        thread.start()
        with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(2), NAME) as (
            slot,
            waited,
        ):
            assert (slot, waited) == (0, 0.0)
    finally:
        thread.join(timeout=30)
        os.close(taken)
    assert capsys.readouterr().err == ""
    assert _tickets(root) == []


SLOT_LINE = f"{NAME}: waiting for a gate slot (1 of 1 in use)"
MEMORY_LINE = f"{NAME}: waiting for memory (the machine reports memory pressure)"


def test_a_gate_behind_the_head_waits_on_memory(tmp_path, capsys, monkeypatch) -> None:
    """317: under pressure, a gate behind the head with a slot free says, and gives up on, memory
    (`MemoryWaitExpired`, which a build round parks on as `memory`), never a busy slot. With every
    slot held it still waits on the slot, as before."""
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.5)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: True)
    root = _repo(tmp_path)
    where = _common(root)
    token, fd = factory.machine_pool._take_ticket(where, "009-ahead", "land", 0)
    try:
        with (
            pytest.raises(factory.MemoryWaitExpired),
            factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
        ):
            pass
        err = capsys.readouterr().err.splitlines()
        assert err == [MEMORY_LINE], err
        taken = os.open(where / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
        try:
            assert factory._try_lock(taken)
            with (
                pytest.raises(factory.SlotWaitExpired) as raised,
                factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
            ):
                pass
        finally:
            os.close(taken)
        assert not isinstance(raised.value, factory.MemoryWaitExpired)
        err = capsys.readouterr().err.splitlines()
        assert err[0] == SLOT_LINE and MEMORY_LINE not in err, err
    finally:
        factory.machine_pool._drop_ticket(where, token, fd)
    assert _tickets(root) == []


PLACE_RE = re.compile(
    rf"^{NAME}: place (\d+) in line for a gate slot \((\w+); (\d+) open changes wait on it; "
    r"waited \d+s\)$"
)


def test_a_waiting_gate_says_its_place(tmp_path, capsys, monkeypatch) -> None:
    """R13: the place line once when the wait starts, after the unchanged waiting line, and again
    only when the place or the level changes: never repeated with nothing changed."""
    root = _repo(tmp_path)
    where = _common(root)
    holder = _holder(root, tmp_path)
    taken, err, polls = [], [], [0]
    real = factory.machine_pool._take_place

    def counted(*args, **kwargs):
        polls[0] += 1
        return real(*args, **kwargs)

    # Each step waits on what the gate said or how often it polled, never a sleep (670 R15).
    monkeypatch.setattr(factory.machine_pool, "_take_place", counted)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)

    def placed(n: int) -> bool:
        err.extend(capsys.readouterr().err.splitlines())
        return sum(bool(PLACE_RE.match(line)) for line in err) >= n

    def polled(more: int):
        at = polls[0]
        return lambda: polls[0] >= at + more

    def wait() -> None:
        with factory.machine_pool.machine_slots(
            root, factory.machine_pool.machine_of(1), NAME
        ) as got:
            taken.append(got)

    thread = threading.Thread(target=wait)
    try:
        thread.start()
        _until(lambda: _jsons(root) == 1 and placed(1))
        _until(polled(3))
        token, fd = factory.machine_pool._take_ticket(where, "009-land", "land", 0)
        _until(lambda: placed(2))
        _until(polled(3))
        # Marked urgent at the same place: its level alone changes.
        factory._write_atomic(
            where / factory.run_records.URGENT_FILE, json.dumps({"changes": {NAME: "x"}})
        )
        _until(lambda: placed(3))
        _until(polled(3))
    finally:
        _kill(holder)
    _until(polled(3))
    assert not taken, "it went ahead of a landing"
    factory.machine_pool._drop_ticket(where, token, fd)
    thread.join(timeout=30)
    assert taken and taken[0][0] == 0
    err.extend(capsys.readouterr().err.splitlines())
    assert err[0] == f"{NAME}: waiting for a gate slot (1 of 1 in use)", err
    places = [PLACE_RE.match(line) for line in err[1:]]
    assert all(places), err
    # Back at place 1 with the slot free, it takes the slot on that same poll: no wait to say.
    assert [(m.group(1), m.group(2), m.group(3)) for m in places] == [
        ("1", "normal", "0"),
        ("2", "normal", "0"),
        ("2", "urgent", "0"),
    ], err


# ---------------------------------------------------------------- the person's urgent (R7, R8)


def _urgent_file(root: Path) -> Path:
    return _common(root) / factory.run_records.URGENT_FILE


def _main_and_tree(tmp_path: Path) -> tuple[Path, Path]:
    """The main checkout on `main` and the change's worktree, both committed clean."""
    root = _change(tmp_path)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the change")
    _git(root, "checkout", "-q", "main")
    tree = root / ".claude" / "worktrees" / NAME
    _git(root, "worktree", "add", "-q", str(tree), NAME)
    (root / ".gitignore").write_text(".claude/\n", encoding="utf-8", newline="\n")
    _git(root, "add", ".gitignore")
    _git(root, "commit", "-q", "-m", "ignore worktrees")
    return root, tree


@pytest.mark.portable
def test_urgent_is_set_in_the_common_dir_alone(tmp_path, capsys) -> None:
    """R7: `urgent` marks the change in the git common dir, never in either tree; a ticket
    already waiting ranks `urgent` on its next read; `--clear` takes the mark away, and a clear of
    no mark changes nothing."""
    root, tree = _main_and_tree(tmp_path)
    where = _common(root)
    token, fd = factory.machine_pool._take_ticket(where, NAME, "normal", 0)
    try:
        assert factory.machine_pool.gate_queue_at(where)[0]["effective"] == "normal"
        code = factory.cmd_urgent(tree, "008")
        out = json.loads(capsys.readouterr().out)
        assert code == 0 and out == {"change": NAME, "urgent": True}, out
        assert factory.run_records.read_urgent(_urgent_file(root).read_text(encoding="utf-8")) == {
            NAME
        }
        assert factory.machine_pool.gate_queue_at(where)[0]["effective"] == "urgent"
        for checkout in (root, tree):
            assert _git(checkout, "status", "--porcelain") == "", checkout
        assert factory.cmd_urgent(tree, "8", clear=True) == 0
        assert json.loads(capsys.readouterr().out) == {"change": NAME, "urgent": False}
        assert (
            factory.run_records.read_urgent(_urgent_file(root).read_text(encoding="utf-8")) == set()
        )
        assert factory.machine_pool.gate_queue_at(where)[0]["effective"] == "normal"
        before = _urgent_file(root).read_bytes()
        assert factory.cmd_urgent(tree, "008", clear=True) == 0
        assert _urgent_file(root).read_bytes() == before
    finally:
        factory.machine_pool._drop_ticket(where, token, fd)


@pytest.mark.portable
def test_urgent_is_the_persons_alone(tmp_path, capsys, monkeypatch) -> None:
    """R8: refused, writing nothing, under a live autopilot run, and for an id naming no change."""
    root, tree = _main_and_tree(tmp_path)
    assert factory.cmd_urgent(tree, "008") == 0
    before = _urgent_file(root).read_bytes()
    capsys.readouterr()
    assert factory.cmd_urgent(tree, "009") == 1
    assert json.loads(capsys.readouterr().out)["refusals"], "no change was named"
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    assert factory.cmd_urgent(tree, "008", clear=True) == 1
    refusal = json.loads(capsys.readouterr().out)["refusals"][0]
    assert "autopilot" in refusal, refusal
    assert _urgent_file(root).read_bytes() == before


# ---------------------------------------------------------------- status shows the queue (R15)


def _dead_ticket(root: Path, token: str = "1-deadbeef") -> list[Path]:
    """A ticket whose lock no process holds, as a gate killed mid-wait leaves it."""
    common = _common(root)
    paths = [
        common / factory.run_records.TICKET_NAME.format(token),
        common / factory.run_records.TICKET_LOCK.format(token),
    ]
    paths[0].write_text(json.dumps({"change": "009-gone", "level": "land", "dependents": 9,
                                    "pid": 1, "since": 1.0}), encoding="utf-8")  # fmt: skip
    paths[1].write_text("", encoding="utf-8")
    return paths


def _status(root: Path, capsys, monkeypatch) -> list[str]:
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    capsys.readouterr()
    sdlc.main()
    return capsys.readouterr().out.splitlines()


def test_status_shows_each_kind_waiting(tmp_path, capsys, monkeypatch) -> None:
    """R15, R9, 355 R15: `status` lists each live ticket in order, with its kind and weight,
    effective level, dependents and wait; no section with none; a dead ticket is left out and
    left in place, and no file is made or removed."""
    root = _change(tmp_path)
    assert not any("Gate queue" in line for line in _status(root, capsys, monkeypatch))
    where = _common(root)
    dead = _dead_ticket(root)
    tickets = [factory.machine_pool._take_ticket(where, "010-build", "normal", 0, "agent", 1),
               factory.machine_pool._take_ticket(where, NAME, "land", 2, "gate", 7)]  # fmt: skip
    try:
        before = sorted(p.name for p in where.glob("sdlc-factory-gate-*"))
        assert [(q["change"], q["level"], q["dependents"]) for q in sdlc.gate_queue(root)] == [
            (NAME, "land", 2),
            ("010-build", "normal", 0),
        ]
        lines = _status(root, capsys, monkeypatch)
        at = lines.index("■ Gate queue: 2")
        assert lines[at + 1].split()[:5] == ["1.", NAME, "gate", "(7)", "land"], lines[at + 1]
        assert "2 open changes wait on it" in lines[at + 1] and re.search(
            r"waited \d+s", lines[at + 1]
        )
        assert lines[at + 2].split()[:5] == ["2.", "010-build", "agent", "(1)", "normal"]
        assert [(q["kind"], q["weight"]) for q in sdlc.gate_queue(root)] == [
            ("gate", 7), ("agent", 1)
        ]  # fmt: skip
        assert sorted(p.name for p in where.glob("sdlc-factory-gate-*")) == before
        assert all(p.exists() for p in dead), "status removed a dead ticket"
    finally:
        for token, fd in tickets:
            factory.machine_pool._drop_ticket(where, token, fd)


# ---------------------------------------------------------------- 359: why a step waits


TICKET = {"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1.0}


@pytest.mark.portable
def test_a_ticket_without_a_cause_still_reads() -> None:
    """359 R1: a ticket's `cause` reads as written when it is `slots` or `memory`; without one,
    or with any other value, the ticket still reads, its cause None."""
    for cause in ("slots", "memory"):
        assert records.read_ticket(json.dumps({**TICKET, "cause": cause}))["cause"] == cause
    assert records.read_ticket(json.dumps(TICKET))["cause"] is None
    for odd in ("pool", 1, None, ["slots"]):
        found = records.read_ticket(json.dumps({**TICKET, "cause": odd}))
        assert found is not None and found["cause"] is None, odd


def test_status_names_each_waits_cause(tmp_path, capsys, monkeypatch) -> None:
    """359 R6: `gate_queue()` gives each ticket's cause as `slots`, `memory` or `unknown`, and
    `status` prints it on the ticket's line."""
    root = _change(tmp_path)
    where = _common(root)
    tickets = [
        factory.machine_pool._take_ticket(where, f"01{n}-x", "normal", 0, "gate", 1)
        for n in range(3)
    ]
    try:
        # An older writer's tickets, with no `wait` (665 R3): the third names no cause either.
        for (token, _), cause in zip(tickets, ("slots", "memory", None), strict=True):
            path = where / factory.run_records.TICKET_NAME.format(token)
            data = {k: v for k, v in json.loads(path.read_text()).items() if k != "wait"}
            path.write_text(json.dumps({**data, **({"cause": cause} if cause else {})}))
        causes = {q["change"]: q["cause"] for q in sdlc.gate_queue(root)}
        assert causes == {"010-x": "slots", "011-x": "memory", "012-x": "unknown"}
        lines = _status(root, capsys, monkeypatch)
        at = lines.index("■ Gate queue: 3")
        said = {ln.split()[1]: ln for ln in lines[at + 1 : at + 4]}
        assert "slots full" in said["010-x"] and "memory pressure" in said["011-x"]
        assert "cause unknown" in said["012-x"]
    finally:
        for token, fd in tickets:
            factory.machine_pool._drop_ticket(where, token, fd)


def _ticket_causes(root: Path) -> list:
    out = []
    for path in _common(root).glob(factory.run_records.TICKET_GLOB):
        try:
            out.append(json.loads(path.read_text(encoding="utf-8")).get("cause"))
        except (OSError, ValueError):
            continue  # caught mid-replace
    return out


class _Clock:
    """`time` as `machine_pool` reads it, its `monotonic()` `ahead[0]` seconds ahead."""

    def __init__(self, ahead: list[float]) -> None:
        self.ahead = ahead

    def monotonic(self) -> float:
        return time.monotonic() + self.ahead[0]

    def __getattr__(self, name: str):
        return getattr(time, name)


@pytest.mark.parametrize("cause", ["slots", "memory"])
def test_a_waiting_ticket_names_its_cause(tmp_path, monkeypatch, cause) -> None:
    """359 R2: a step that waits rewrites its own ticket with why: `slots` while the slots it
    needs aren't free, `memory` while it could take them but the machine reports pressure."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory, "SLOT_WAIT", 3.0)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: cause == "memory")
    holder = _holder(root, tmp_path) if cause == "slots" else None
    raised = []
    # The pool's clock, moved past `SLOT_WAIT` once the cause is seen, so the wait runs out at its
    # next poll rather than in full (670 R19).
    ahead = [0.0]
    monkeypatch.setattr(factory.machine_pool, "time", _Clock(ahead))

    def wait() -> None:
        try:
            with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME):
                pass
        except factory.SlotWaitExpired as e:
            raised.append(e)

    thread = threading.Thread(target=wait)
    thread.start()
    try:
        _until(lambda: cause in _ticket_causes(root))
    finally:
        ahead[0] = factory.SLOT_WAIT
        thread.join(timeout=30)
        if holder:
            _kill(holder)
    assert raised, "it ran while it should have waited"
    assert raised[0].waited > 0, raised


def test_a_wait_that_cant_be_recorded_still_runs_its_step(tmp_path, monkeypatch) -> None:
    """359 R3: with every recording write raising (the ticket's cause, the hold, the memory
    reading, the wait's row), a step that waited still takes its slot, runs and returns as
    before."""
    root = _repo(tmp_path)
    folder = root / "folder"
    (folder / "runs").mkdir(parents=True)  # a factory run's (374 R13)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    reads = iter([True, True, True])
    monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: next(reads, False))
    tried = []

    def refuse(*a, **k):
        tried.append(a[0])
        raise OSError("read-only")

    monkeypatch.setattr(factory, "_record_write", refuse)
    with factory.machine_pool.machine_slots(
        root, factory.machine_pool.machine_of(1), NAME, step="gate", record=folder
    ) as (
        slot,
        waited,
    ):
        ran = (slot, waited)
    assert ran[0] == 0 and ran[1] > 0, ran
    names = {Path(p).name for p in tried}
    assert factory.run_records.MACHINE_READING in names and "machine-waits.jsonl" in names
    assert any(n.startswith("sdlc-factory-gate-ticket-") for n in names)
    assert any(n.startswith("sdlc-factory-gate-hold-") for n in names)
    assert not (folder / factory.run_records.MACHINE_WAITS).exists() and _tickets(root) == []
    assert not list(_common(root).glob("sdlc-factory-gate-hold-*"))


def test_a_wait_that_switches_cause_says_so_and_splits_its_seconds(tmp_path, monkeypatch) -> None:
    """359 R2, R10: a step that waits for a slot, then, once it is free, for memory, rewrites its
    ticket's cause each time it changes, and its row splits its seconds between the two."""
    root = _repo(tmp_path)
    folder = tmp_path / "folder"
    (folder / "runs").mkdir(parents=True)  # a factory run's (374 R13)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.1)
    reads = iter([True, True, True, True])
    monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: next(reads, False))
    noted, real = [], factory.machine_pool._note_cause

    def note(where, token, cause, wait=None):
        real(where, token, cause, wait)
        path = where / factory.run_records.TICKET_NAME.format(token)
        noted.append((cause, json.loads(path.read_text(encoding="utf-8"))["cause"]))

    monkeypatch.setattr(factory.machine_pool, "_note_cause", note)
    holder = _holder(root, tmp_path)

    def release() -> None:
        # The slot is let go once the waiter's ticket reads `slots`, never on a timer (408); a
        # waiter that never says so is let go at the deadline, and fails on `noted` below.
        try:
            _until(lambda: ("slots", "slots") in noted)
        finally:
            _kill(holder)

    releaser = threading.Thread(target=release)
    releaser.start()
    try:
        with factory.machine_pool.machine_slots(
            root, factory.machine_pool.machine_of(1), NAME, step="gate", record=folder
        ) as (slot, waited):
            assert slot == 0 and waited > 0
    finally:
        releaser.join(timeout=30)
        _kill(holder)
    assert noted == [("slots", "slots"), ("memory", "memory")], noted
    [row] = [
        json.loads(ln)
        for ln in (folder / factory.run_records.MACHINE_WAITS).read_text().splitlines()
    ]
    assert row["pool"] > 0 and row["memory"] > 0, row


# ---------------------------------------------------------------- 363: an agent's command


def test_the_board_counts_a_commands_hold(tmp_path) -> None:
    """363 R12: an agent's command, held by `command-run`'s hold, reads in core as an agent's
    session did: `machine_use()` counts it under `agent`, and a command waiting for its slot is
    a ticket of kind `agent`, weight 1, in `gate_queue()`."""
    root = _change(tmp_path)
    machine = factory.machine_pool.machine_of(4)
    with factory.command_hold(root, machine, NAME):
        assert sdlc.machine_use(root)["by_kind"] == {"agent": 1}
    assert sdlc.machine_use(root)["by_kind"] == {}
    where = _common(root)
    # A pool of 4: the agents' room is slots 2 and 3; both held, so a command waits.
    fds = [os.open(where / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT) for k in (2, 3)]
    try:
        for fd in fds:
            assert factory._try_lock(fd)
        done = []

        def waiter() -> None:
            try:
                with factory.command_hold(root, machine, "010-build", wait=20):
                    done.append("held")
            except factory.SlotWaitExpired:
                done.append("gave up")

        thread = threading.Thread(target=waiter)
        thread.start()
        _until(lambda: sdlc.gate_queue(root))
        assert [(q["change"], q["kind"], q["weight"]) for q in sdlc.gate_queue(root)] == [
            ("010-build", "agent", 1)
        ]
        for fd in fds:
            factory._unlock(fd)
        thread.join(30)
        assert done == ["held"] and sdlc.gate_queue(root) == []
    finally:
        for fd in fds:
            os.close(fd)


# ---------------------------------------------------------------- 366: how a held step was admitted


def _live_holds(root: Path, holds: dict[str, dict]) -> list[int]:
    """Write each of `holds` (token: content) beside the slots with its lock held, as a step
    holding its slots keeps it; the descriptors, for the caller to close."""
    where, fds = _common(root), []
    for token, hold in holds.items():
        (where / factory.run_records.HOLD_NAME.format(token)).write_text(
            json.dumps(hold), encoding="utf-8"
        )
        fd = os.open(where / factory.run_records.HOLD_LOCK.format(token), os.O_RDWR | os.O_CREAT)
        fds.append(fd)
        assert factory._try_lock(fd)
    return fds


HELD = {
    "1-a": {"change": "008-x", "kind": "gate", "step": "gate", "weight": 2, "slots": [0, 1],
            "since": 1.0, "admitted": "fit", "cores": 2.0},
    # An older writer's hold, with neither field: by weight.
    "1-b": {"change": "010-y", "kind": "agent", "step": "agent", "weight": 1, "slots": [3],
            "since": 1.0},
}  # fmt: skip


@needs_node
def test_the_board_counts_holds_by_admission(tmp_path) -> None:
    """366 R13: `machine_use()` gives the slots live holds take by how each was admitted, an
    older writer's by weight; the board's strip, built from that reading under node (502 R9),
    says the same split on its meter."""
    root = _change(tmp_path)
    assert sdlc.machine_use(root)["by_admission"] == {"fit": 0, "weight": 0}
    fds = _live_holds(root, HELD)
    try:
        used = sdlc.machine_use(root)
    finally:
        for fd in fds:
            os.close(fd)
    assert used["by_admission"] == {"fit": 2, "weight": 1}, used
    strip = _run_cards("machineLine(input, 0)", used)
    [meter] = [n for n in _nodes(strip, "div") if n["attrs"].get("class") == "meter"]
    assert meter["attrs"]["title"] == "slots by measured fit 2, by fixed weight 1", meter


def test_status_says_how_each_held_step_was_admitted(tmp_path, capsys, monkeypatch) -> None:
    """366 R13: while a hold is live, `status` prints the slots in use, by kind, and how many
    were admitted by measured fit and by fixed weight, named as slots (411), never steps; and
    the agents' room after the kinds (598 R8): on 4 slots, slots 2 and 3, the agent's on 3."""
    root = _change(tmp_path)
    monkeypatch.setattr(sdlc, "usable_cores", lambda: 4)
    fds = _live_holds(root, HELD)
    try:
        lines = _status(root, capsys, monkeypatch)
    finally:
        for fd in fds:
            os.close(fd)
    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    assert line == ("■ Machine: 3 of 4 slots in use (gate 2, agent 1); agents 1 of 2; "
                    "slots by measured fit 2, by fixed weight 1"), line  # fmt: skip


REMOTE_FIRST = 'round_check = "pytest -q tests"\nround_remote = "gh workflow run gate"\n'


def _agent_holds(slots: list[int]) -> dict[str, dict]:
    """An agent hold of one slot on each of `slots`, by fixed weight."""
    return {f"9-{k}": {"change": f"0{k:02}-x", "kind": "agent", "step": "command", "weight": 1,
                       "slots": [k], "since": 1.0} for k in slots}  # fmt: skip


def _rooms(tmp_path: Path, monkeypatch, remote: bool) -> Path:
    """A change on 18 slots whose base branch runs its round gates remotely first, or doesn't."""
    root = _change(tmp_path)
    monkeypatch.setattr(sdlc, "usable_cores", lambda: 18)
    _gate_config(root, "echo ok", REMOTE_FIRST if remote else "")
    return root


ROOM_LINES = {
    False: ("■ Machine: 6 of 18 slots in use (agent 6); agents 6 of 6; "
            "slots by measured fit 0, by fixed weight 6"),
    True: ("■ Machine: 9 of 18 slots in use (agent 9); agents 6 of 6, small commands 9 of 17; "
           "slots by measured fit 0, by fixed weight 9"),
}  # fmt: skip
# The slots each case's agent holds take: the agents' room, 12 to 17 of 18, and on a remote-first
# base branch three small commands below it.
ROOM_HOLDS = {False: list(range(12, 18)), True: list(range(9, 18))}


@pytest.mark.parametrize("remote", [False, True])
def test_status_names_the_agents_room(tmp_path, capsys, monkeypatch, remote) -> None:
    """598 R8: `status`'s machine line names the agents' room after the kinds, on one line, and
    on a remote-first base branch the small commands' room beside it, each counted from the live
    agent holds' slots."""
    root = _rooms(tmp_path, monkeypatch, remote)
    fds = _live_holds(root, _agent_holds(ROOM_HOLDS[remote]))
    try:
        lines = _status(root, capsys, monkeypatch)
    finally:
        for fd in fds:
            os.close(fd)
    [line] = [ln for ln in lines if ln.startswith("■ Machine")]
    assert line == ROOM_LINES[remote], line


@needs_node
@pytest.mark.parametrize("remote", [False, True])
def test_the_board_names_the_agents_room(tmp_path, monkeypatch, remote) -> None:
    """598 R9: `machine_use()` gives the agents' room and, on a remote-first base branch, the
    small commands', and the board's strip, built from that reading under node, names them in its
    legend as `status` words them."""
    root = _rooms(tmp_path, monkeypatch, remote)
    fds = _live_holds(root, _agent_holds(ROOM_HOLDS[remote]))
    try:
        used = sdlc.machine_use(root)
    finally:
        for fd in fds:
            os.close(fd)
    assert used["agents"] == {"used": 6, "size": 6}, used
    assert used["small"] == ({"used": 9, "size": 17} if remote else None), used
    strip = _run_cards("machineLine(input, 0)", used)
    legend = [_text(n) for n in _nodes(strip, "li")]
    said = ROOM_LINES[remote].split("); ")[1].split("; slots by")[0]
    assert legend == ["agent " + str(len(ROOM_HOLDS[remote])), said], legend


def test_the_machine_doc_quotes_what_the_code_prints(tmp_path, capsys, monkeypatch) -> None:
    """443: `plugins/factory/MACHINE.md` quotes `status`'s `Machine` line, the board's strip and
    each wait message as the code prints them, rendered here from the code's own helpers on the
    page's own numbers (a pool of 10, agents' room of 4, the agent's slot in it, 598 R10)."""
    page = (ROOT / "plugins" / "factory" / "MACHINE.md").read_text(encoding="utf-8")
    root = _change(tmp_path)
    monkeypatch.setattr(sdlc, "usable_cores", lambda: 10)
    held = {"1-a": {"change": "008-x", "kind": "agent", "step": "agent", "weight": 1,
                    "slots": [9], "since": 1.0, "admitted": "fit", "cores": 1.0}}  # fmt: skip
    fds = _live_holds(root, held)
    try:
        lines = _status(root, capsys, monkeypatch)
    finally:
        for fd in fds:
            os.close(fd)
    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    assert " of 10 slots" in line and "agents 1 of 4" in line, line
    assert f"\n{line}\n" in page, line
    # 455 R30: the board's strip is words at a glance, quoted as the page builds them
    # (`test_the_machine_doc_quotes_the_strip_as_the_board_builds_it`).
    assert "slots in use (agent 1); slots by measured fit 1, by fixed weight 0 · memory" not in page
    # 464 R10: `status`'s line with both figures, as its printer builds it.
    shown = " · cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago"
    assert f"\n{line}{shown}\n" in page, "the status line with its figures"
    sdlc_source = (ROOT / "scripts" / "sdlc.py").read_text(encoding="utf-8")
    for piece in ('f" · cpu {load / cores:.1f}× ({load:.1f} on {cores} cores{stalled})"',
                  'f" · mem {wanted / has:.1f}× ({_gb(wanted)} GB of {_gb(has, True)}{note})"',
                  'f" · {_ago(time.time() - taken.timestamp())} ago"'):  # fmt: skip
        assert piece in sdlc_source, piece
    gate = f"waiting for {factory.machine_pool._slots_text('gate', 7)} ({factory.machine_pool._use_text('gate', [0], 10)})"  # noqa: E501
    free = list(range(6))  # the agents' room, 6 to 9, full: 4 of the pool in use
    agent = f"waiting for {factory.machine_pool._slots_text('agent', 1)} ({factory.machine_pool._use_text('agent', free, 10)})"  # noqa: E501
    place = factory.machine_pool._place_line(
        "NNN-slug", 1, {"effective": "normal", "dependents": 1}, 40.0,
        factory.machine_pool._slots_text("agent", 1),
    )  # fmt: skip
    room = factory.ROOM_LINE.format(change="NNN-slug", what=factory.ROOM_WHAT[0], waited="301.4")
    memory = "waiting for memory (the machine reports memory pressure)"
    source = (ROOT / "plugins" / "factory" / "scripts" / "machine_pool.py").read_text("utf-8")
    assert f'{{change}}: {memory}"' in source
    flat = " ".join(page.split())
    hand = f"NNN-slug: {gate}, up to {sdlc._wait_text(sdlc.SLOT_WAIT)}"
    told = (f"NNN-slug: {gate}", f"NNN-slug: {agent}", place, room, f"NNN-slug: {memory}", hand)
    for said in told:
        assert f"`{said}`" in flat, said


def _span(tree, cls: str) -> dict:
    """The one span of `tree` whose class starts `cls`."""
    [found] = [n for n in _nodes(tree, "span") if n["attrs"].get("class", "").startswith(cls)]
    return found


@needs_node
def test_the_machine_doc_quotes_the_strip_as_the_board_builds_it() -> None:
    """443, 455 R30, 464 R11: each piece of the board's Machine strip that
    `plugins/factory/MACHINE.md` quotes is the text the page builds, rendered from its cards
    section under node on the doc's own numbers (a pool of 10, 8 used, gate 7), never fragments of
    its source (502 R9)."""
    page = " ".join((ROOT / "plugins" / "factory" / "MACHINE.md").read_text("utf-8").split())
    reading = MACHINE["reading"]
    states = {
        "loaded": {**reading, "load": 11.66, "cores": 10, "pressure": True, **MEM},
        "binds": {**reading, **_cpu(0.5), **MEM},
        "busy": {**reading, "load": 42.7, "cores": 10},
        "none": dict(reading),
    }
    machines = {k: {**MACHINE, "reading": r} for k, r in states.items()}
    each = "Object.entries(input.m).map(([k, m]) => [k, machineLine(m, input.at)])"
    got = _run_cards(
        f"Object.assign(Object.fromEntries({each}), {{"
        "stale: machineLine(input.m.loaded, input.old),"
        " queue: gateQueue(input.q, input.m.none, input.at)})",
        {"m": machines, "at": READ_AT + 180, "old": READ_AT + 7200, "q": QUEUED},
    )

    def headline(tree) -> str:
        [h2] = [n for n in _nodes(tree, "h2") if n["attrs"].get("class") == "m-head"]
        return f"{_text(h2)} {_text(_span(tree, 'm-figs'))}"

    [bar] = [n for n in _nodes(got["binds"], "div") if n["attrs"].get("class") == "machine-bar"]
    [meter] = [n for n in _nodes(got["none"], "div") if n["attrs"].get("class") == "meter"]
    [row] = [n for n in _nodes(got["queue"], "li") if n["attrs"].get("class") == "row"]
    built = {
        "Machine cpu 1.2× · mem 1.1×": headline(got["loaded"]),
        "cpu stale · mem stale · 2h 0m ago": _text(_span(got["stale"], "m-figs")),
        "mem –": _text(_span(got["none"], "m-mem")),
        "8 of 10 slots used": meter["attrs"]["aria-label"],
        "gate 7": _text(_nodes(got["none"], "li")[0]),
        "1. 003 gate · memory pressure · waited 2m": _text(row),
    }
    for quoted, text in built.items():
        assert text == quoted, (quoted, text)
        assert f"`{quoted}`" in page, quoted
    # The hovers the doc quotes, each the start of the title the page builds.
    titles = (
        bar["attrs"]["title"],
        _span(got["loaded"], "m-mem")["attrs"]["title"].split(" · read at ")[0],
        _span(got["busy"], "m-cpu")["attrs"]["title"].split(" · read at ")[0],
    )
    assert titles[0].startswith("memory binds at 1.1×: "), titles[0]
    assert titles[1] == "36.0 GB wanted of 32: 16.5 in use, 19.3 compressed into 10.5, 0.2 swapped"
    assert titles[2] == "42.7 threads runnable on 10 cores", titles[2]
    for title in titles:
        assert f"`{title}`" in page, title


AT = "2026-12-18T12:07:00Z"
CPU = {"load": 11.7, "cores": 10, "stalled": False}


@pytest.mark.parametrize(
    ("written", "got"),
    [
        (CPU, CPU),
        ({"load": 0, "cores": 1, "stalled": True}, {"load": 0, "cores": 1, "stalled": True}),
        # An older factory's reading: no CPU keys, still read.
        ({}, {"load": None, "cores": None, "stalled": None}),
        # Each figure checked alone, as `read_hold()` checks `cores`.
        ({"load": True, "cores": 10, "stalled": False}, {**CPU, "load": None}),
        ({"load": -1.0, "cores": 10, "stalled": False}, {**CPU, "load": None}),
        ({"load": "11.7", "cores": 10, "stalled": False}, {**CPU, "load": None}),
        ({"load": 1e9, "cores": 10, "stalled": False}, {**CPU, "load": None}),
        ({"load": 11.7, "cores": 0, "stalled": False}, {**CPU, "cores": None}),
        ({"load": 11.7, "cores": 10.0, "stalled": False}, {**CPU, "cores": None}),
        ({"load": 11.7, "cores": True, "stalled": False}, {**CPU, "cores": None}),
        ({"load": 11.7, "cores": 10, "stalled": "no"}, {**CPU, "stalled": None}),
    ],
)
def test_the_reading_gives_its_cpu_figures_when_well_formed(written, got) -> None:
    """449: `read_reading()` gives `load`, `cores` and `stalled` as written when each is
    well-formed (a finite number of 0 or more; a whole number of 1 or more; a bool), each None
    otherwise, and an older factory's file, with none of them, still reads."""
    text = json.dumps({"pressure": False, "at": AT, **written})
    assert records.read_reading(text) == {"pressure": False, "at": AT, **got, **NO_MEM}
    nan = text.replace(json.dumps(written.get("load")), "NaN", 1) if written == CPU else None
    if nan:
        assert records.read_reading(nan)["load"] is None, "NaN is no load"


# 464: a reading with no memory figures, as an older factory's reads; 468: nor whose it is.
NO_SHARE = {"mem_own": None, "mem_outside": None}
NO_MEM = {"mem_wanted": None, "mem_has": None, "mem_parts": None, "mem_critical": None,
          **NO_SHARE}  # fmt: skip
PARTS = {"in_use": 17711104000, "compressed": 20725760000, "compressor": 11272192000,
         "swapped": 214748365}  # fmt: skip
MEM = {"mem_wanted": 38651612365, "mem_has": 34359738368, "mem_parts": PARTS,
       "mem_critical": False}  # fmt: skip


@pytest.mark.parametrize(
    ("written", "got"),
    [
        (MEM, MEM),
        ({**MEM, "mem_wanted": 0, "mem_has": 1, "mem_critical": True},
         {**MEM, "mem_wanted": 0, "mem_has": 1, "mem_critical": True}),
        # An older factory's reading: none of the keys, still read.
        ({}, NO_MEM),
        # Each figure checked alone: whole numbers, never a bool, a float or text.
        ({**MEM, "mem_wanted": -1}, {**MEM, "mem_wanted": None}),
        ({**MEM, "mem_wanted": True}, {**MEM, "mem_wanted": None}),
        ({**MEM, "mem_wanted": 1.5}, {**MEM, "mem_wanted": None}),
        ({**MEM, "mem_wanted": "38651612365"}, {**MEM, "mem_wanted": None}),
        ({**MEM, "mem_has": 0}, {**MEM, "mem_has": None}),
        ({**MEM, "mem_has": True}, {**MEM, "mem_has": None}),
        ({**MEM, "mem_has": 32.0}, {**MEM, "mem_has": None}),
        ({**MEM, "mem_parts": [1, 2]}, {**MEM, "mem_parts": None}),
        # Only the four names are kept, each a whole number of 0 or more.
        ({**MEM, "mem_parts": {**PARTS, "other": 5}}, MEM),
        ({**MEM, "mem_parts": {"in_use": 3, "swapped": -1, "compressed": True,
                               "compressor": "9"}},
         {**MEM, "mem_parts": {"in_use": 3}}),
        ({**MEM, "mem_critical": "yes"}, {**MEM, "mem_critical": None}),
        ({**MEM, "mem_critical": 1}, {**MEM, "mem_critical": None}),
    ],
)  # fmt: skip
def test_the_reading_gives_its_memory_figures_when_well_formed(written, got) -> None:
    """464 R4: `read_reading()` gives `mem_wanted` (a whole number of 0 or more), `mem_has` (1 or
    more), `mem_parts` (an object of the four names, each a whole number of 0 or more) and
    `mem_critical` (a bool) as written when well formed, each None otherwise, a bool never a
    number; an older factory's reading, with none of them, still reads."""
    text = json.dumps({"pressure": True, "at": AT, **written})
    want = {"pressure": True, "at": AT, "load": None, "cores": None, "stalled": None, **NO_SHARE,
            **got}  # fmt: skip
    assert records.read_reading(text) == want


@pytest.mark.parametrize(
    ("written", "said"),
    [
        ({**CPU, **MEM}, " · cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago"),
        ({"load": 3, "cores": 8, "stalled": True},
         " · cpu 0.4× (3.0 on 8 cores, stalled) · 3m ago"),
        ({**MEM, "pressure": True}, " · mem 1.1× (36.0 GB of 32, pressure) · 3m ago"),
        ({**CPU, **MEM, "pressure": True, "mem_critical": True},
         " · cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32, critical) · 3m ago"),
        ({}, ""),
        ({"pressure": True}, ""),
        ({"load": 11.7, "cores": 0, "stalled": False}, ""),
    ],
)  # fmt: skip
def test_status_says_the_cpu_reading_beside_the_slots(
    tmp_path, capsys, monkeypatch, written, said
) -> None:
    """449, 464 R10: `machine_use()` passes the reading's figures through, and `status`'s
    `Machine` line ends with `cpu <r>× (<load> on <cores> cores)`, `, stalled` when PSI said so,
    and `mem <r>× (<wanted> GB of <has>)`, `, pressure` or `, critical` while the reading says
    so, each only when read, then the reading's age (459); with neither (an older factory's
    reading, or one that won't read), no words and no age; the agents' room before the
    admissions (598 R8), on 4 slots slots 2 and 3."""
    root = _change(tmp_path)
    monkeypatch.setattr(sdlc, "usable_cores", lambda: 4)
    # 459: read 3 minutes and a few seconds ago, so the age reads `3m` however slow the run.
    at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 185))
    reading = {"pressure": False, "at": at, **written}
    (_common(root) / factory.run_records.MACHINE_READING).write_text(
        json.dumps(reading), encoding="utf-8"
    )
    fds = _live_holds(root, HELD)
    try:
        got = sdlc.machine_use(root)["reading"]
        lines = _status(root, capsys, monkeypatch)
    finally:
        for fd in fds:
            os.close(fd)
    assert got == records.read_reading(json.dumps(reading)), got
    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    assert line == ("■ Machine: 3 of 4 slots in use (gate 2, agent 1); agents 1 of 2; "
                    f"slots by measured fit 2, by fixed weight 1{said}"), line  # fmt: skip


def test_status_prints_no_machine_line_with_nothing_held(tmp_path, capsys, monkeypatch) -> None:
    """366 R13: with no live hold, `status` prints no machine line; a dead hold is no hold."""
    root = _change(tmp_path)
    where = _common(root)
    (where / factory.run_records.HOLD_NAME.format("1-dead")).write_text(json.dumps(HELD["1-a"]))
    (where / factory.run_records.HOLD_LOCK.format("1-dead")).write_text("")
    assert not [ln for ln in _status(root, capsys, monkeypatch) if "Machine" in ln]


def test_status_names_a_newer_claude_beside_the_machine(tmp_path, capsys, monkeypatch) -> None:
    """425: a `claude` newer than the one whose rule matching was rechecked, as the last
    per-command session recorded it, is `machine_use()`'s `rules` and a line of `status`'s
    machine section, with nothing held or with holds; the confirmed one says nothing."""
    root = _change(tmp_path)
    seen = _common(root) / factory.run_records.CLAUDE_SEEN
    assert sdlc.machine_use(root)["rules"] is None
    confirmed = ".".join(map(str, factory.run_records.RULES_MATCH_CONFIRMED))
    seen.write_text(json.dumps({"version": confirmed}), encoding="utf-8")
    assert sdlc.machine_use(root)["rules"] is None
    assert not [ln for ln in _status(root, capsys, monkeypatch) if "Machine" in ln]
    newer = f"{confirmed}1"
    seen.write_text(json.dumps({"version": newer}), encoding="utf-8")
    said = factory.run_records.rules_note(newer)
    assert sdlc.machine_use(root)["rules"] == said and said
    lines = _status(root, capsys, monkeypatch)
    at = lines.index("■ Machine")
    assert lines[at + 1] == f"    ⚠  {said}", lines[at : at + 2]
    fds = _live_holds(root, HELD)
    try:
        lines = _status(root, capsys, monkeypatch)
    finally:
        for fd in fds:
            os.close(fd)
    [at] = [i for i, ln in enumerate(lines) if ln.startswith("■ Machine:")]
    assert lines[at + 1] == f"    ⚠  {said}", lines[at : at + 2]


def test_status_names_a_cpu_wait(tmp_path, capsys, monkeypatch) -> None:
    """366 R13: a ticket waiting on the cores reads `cpu`, and `status` says `cores reserved`
    (566), not load the person could look for in `top`."""
    assert "cpu" in records.TICKET_CAUSES
    root = _change(tmp_path)
    where = _common(root)
    token, fd = factory.machine_pool._take_ticket(where, "010-x", "normal", 0, "gate", 1)
    try:
        factory.machine_pool._note_cause(where, token, "cpu")
        assert [q["cause"] for q in sdlc.gate_queue(root)] == ["cpu"]
        lines = _status(root, capsys, monkeypatch)
    finally:
        factory.machine_pool._drop_ticket(where, token, fd)
    [line] = [ln for ln in lines if "010-x" in ln and "waited" in ln]
    assert line.endswith("cores reserved"), line


@pytest.mark.portable
def test_the_boards_cause_words_are_statuss() -> None:
    """366 R13: the board's `CAUSE_WORDS` are `status`'s, key for key and word for word."""
    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    body = re.search(r"const CAUSE_WORDS = \{(.*?)\};", page).group(1)
    theirs = dict(re.findall(r'(\w+): "([^"]*)"', body))
    assert theirs == sdlc.CAUSE_WORDS
    assert set(sdlc.CAUSE_WORDS) == {*factory.run_records.TICKET_CAUSES, "unknown"}


# ---------------------------------------------------------------- 602: a remote's warning


def _warning_note(root: Path, text: object, at: str) -> Path:
    path = _common(root) / records.REMOTE_WARNING
    path.write_text(json.dumps({"text": text, "remote": "round_remote", "at": at}),
                    encoding="utf-8")  # fmt: skip
    return path


def test_status_shows_the_remote_warning_with_its_age(tmp_path, capsys, monkeypatch) -> None:
    """602 R14: the last warning a host's remote printed is `machine_use()`'s `remote_warning`
    and a `⚠` line of `status`'s machine section, with its age, with nothing held or with holds;
    a missing file, or one that won't read, prints nothing; status writes nothing."""
    root = _change(tmp_path)
    assert sdlc.machine_use(root)["remote_warning"] is None
    assert not [ln for ln in _status(root, capsys, monkeypatch) if "Machine" in ln]
    three_hours = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 3 * 3600 - 60))
    path = _warning_note(root, "the budget runs low", three_hours)
    before = path.read_bytes()
    want = {"text": "the budget runs low", "remote": "round_remote", "at": three_hours}
    assert sdlc.machine_use(root)["remote_warning"] == want
    said = "    ⚠  [commands] round_remote warns: the budget runs low · 3h ago"
    lines = _status(root, capsys, monkeypatch)
    assert "■ Machine" in lines, "no machine section for a warning alone"
    at = lines.index("■ Machine")
    assert lines[at + 1] == said, lines[at : at + 2]
    fds = _live_holds(root, HELD)
    try:
        lines = _status(root, capsys, monkeypatch)
    finally:
        for fd in fds:
            os.close(fd)
    [at] = [i for i, ln in enumerate(lines) if ln.startswith("■ Machine:")]
    assert said in lines[at + 1 :], lines[at:]
    assert path.read_bytes() == before, "status is read-only"
    path.write_text("{not json", encoding="utf-8")
    assert sdlc.machine_use(root)["remote_warning"] is None
    assert not [ln for ln in _status(root, capsys, monkeypatch) if "Machine" in ln]


@pytest.mark.portable
@pytest.mark.parametrize(
    "note",
    [
        "{", "[]", "7",
        {"text": "", "remote": "round_remote", "at": "2026-12-26T10:00:00Z"},
        {"text": 7, "remote": "round_remote", "at": "2026-12-26T10:00:00Z"},
        {"text": "x" * (records.WARNING_CUT + 1), "remote": "round_remote",
         "at": "2026-12-26T10:00:00Z"},
        {"text": "low\x1b[31m", "remote": "round_remote", "at": "2026-12-26T10:00:00Z"},
        {"text": "low", "remote": "round remote; rm", "at": "2026-12-26T10:00:00Z"},
        {"text": "low", "remote": None, "at": "2026-12-26T10:00:00Z"},
        {"text": "low", "remote": "round_remote", "at": "yesterday"},
        {"text": "low", "remote": "round_remote"},
    ],
)  # fmt: skip
def test_read_remote_warning_refuses_bad_shapes(note) -> None:
    """602 R14: a note that isn't an object, or whose text is empty, too long or holds a control
    character, whose remote isn't a key's shape, or whose time won't read, is None."""
    text = note if isinstance(note, str) else json.dumps(note)
    assert records.read_remote_warning(text) is None
    good = {"text": "x" * records.WARNING_CUT, "remote": "round_remote",
            "at": "2026-12-26T10:00:00Z"}  # fmt: skip
    assert records.read_remote_warning(json.dumps(good)) == good


# ---------------------------------------------------------------- 665: which wait it is

GiB = 2**30


def _queued(token: str, kind: str = "gate", weight: int = 6, **more) -> dict:
    """A ticket in `take_plan()`'s queue: `change` from its token, its step a round check."""
    return {"token": token, "change": f"{token}-x", "kind": kind, "weight": weight,
            "turn": True, "wide": False, "cause": None, "step": "round-check", **more}  # fmt: skip


def _hold(change: str, slots: list[int], label: str | None = "round-check") -> dict:
    return {"change": change, "kind": "gate", "step": "gate", "weight": len(slots),
            "slots": slots, "since": 1.0, "admitted": "weight", "cores": None,
            "label": label}  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(
    ("extra", "field"),
    [
        ({"wait": "deciding"}, "wait"),
        ({"wait": {"kind": "nope"}}, "wait"),
        ({"wait": {}}, "wait"),
        ({"wait": {"kind": "short", "need": 3}}, "wait"),
        ({"wait": {"kind": "short", "need": -1, "free": 2}}, "wait"),
        ({"wait": {"kind": "short", "need": True, "free": 2}}, "wait"),
        ({"wait": {"kind": "short", "need": float("nan"), "free": 2}}, "wait"),
        ({"wait": {"kind": "short", "need": 3, "free": 2.5}}, "wait"),
        ({"wait": {"kind": "mem-outside", "name": "\x1b\x07", "bytes": 1, "own": 1}}, "wait"),
        ({"wait": {"kind": "mem-outside", "name": 7, "bytes": 1, "own": 1}}, "wait"),
        ({"wait": {"kind": "behind", "ahead": {"step": "round-check"}}}, "wait"),
        ({"wait": {"kind": "behind", "ahead": "661"}}, "wait"),
        ({"wait": {"kind": "mem-unread", "critical": "yes"}}, "wait"),
        ({"wait": {"kind": "pool-full", "slots": 8, "holders": "a", "others": 0}}, "wait"),
        ({"step": "nope"}, "step"),
        ({"step": 3}, "step"),
        ({"task": "Build"}, "task"),
        ({"task": "x" * 25}, "task"),
        ({"task": "two words"}, "task"),
        ({"task": 3}, "task"),
    ],
)
def test_a_wait_that_wont_read_leaves_the_ticket(extra, field) -> None:
    """665 R1: a `wait`, `step` or `task` that won't read, or a kind this reader doesn't know,
    leaves the ticket in the queue with that field None; a well-formed one reads, cleaned."""
    found = records.read_ticket(json.dumps({**TICKET, **extra}))
    assert found is not None, extra
    assert found[field] is None, found
    good = {
        "wait": {"kind": "mem-outside", "name": "fse\x1bvents" + "d" * 80, "bytes": 3, "own": 1,
                 "critical": True, "stray": 1},
        "step": "round-check", "task": "land-review",
    }  # fmt: skip
    read = records.read_ticket(json.dumps({**TICKET, **good}))
    assert read["step"] == "round-check" and read["task"] == "land-review", read
    assert read["wait"] == {"kind": "mem-outside", "name": ("fsevents" + "d" * 80)[:64],
                            "bytes": 3, "own": 1, "critical": True}  # fmt: skip
    assert records.read_ticket(json.dumps({**TICKET, "task": "x" * 24}))["task"] == "x" * 24


OLDER = [
    ({}, "cause unknown"),
    ({"cause": "slots"}, "slots full"),
    ({"cause": "memory"}, "memory pressure"),
    ({"cause": "cpu"}, "cores reserved"),
    ({"cause": "slots", "wait": "pool-full"}, "slots full"),
    ({"cause": "memory", "wait": {"kind": "mem-own"}}, "memory pressure"),
    ({"cause": "cpu", "wait": {"kind": "cpu-booked-later"}}, "cores reserved"),
    ({"cause": "slots", "wait": {"kind": "mem-own", "own": 1, "has": 2}}, "slots full"),
    ({"cause": "memory", "wait": {"kind": "cpu-busy", "need": 1, "load": 2, "cores": 4}},
     "memory pressure"),
    ({"cause": "cpu", "wait": {"kind": "short", "need": 3, "free": 1}}, "cores reserved"),
    ({"cause": "slots", "wait": {"kind": "deciding"}}, "slots full"),
    ({"wait": {"kind": "short", "need": 3, "free": 1}}, "cause unknown"),
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(("extra", "said"), OLDER)
def test_an_older_ticket_reads_as_its_cause(extra, said) -> None:
    """665 R2: a ticket with no wait, one that won't read or that this reader doesn't know, or one
    of another cause than the ticket's, shows its cause's words; the fields `read_ticket()`
    gave before read the same with the new ones beside them."""
    ticket = records.read_ticket(json.dumps({**TICKET, **extra}))
    assert sdlc.queue_said(ticket) == said, (extra, ticket)
    old = ("change", "level", "dependents", "pid", "since", "kind", "weight", "cause", "turn",
           "wide")  # fmt: skip
    bare = records.read_ticket(json.dumps({**TICKET, "cause": extra.get("cause")}))
    assert {k: ticket[k] for k in old} == {k: bare[k] for k in old}


@pytest.mark.portable
def test_behind_shows_under_any_cause_and_deciding_under_none() -> None:
    """665 R2: `behind` and `turn-kept` belong to every cause; `deciding` to none."""
    behind = {"kind": "behind", "ahead": {"change": "661-x", "step": "round-check"}}
    for cause in records.TICKET_CAUSES:
        ticket = records.read_ticket(json.dumps({**TICKET, "cause": cause, "wait": behind}))
        assert sdlc.queue_said(ticket) == "behind 661 in line", cause
    ticket = records.read_ticket(json.dumps({**TICKET, "wait": {"kind": "deciding"}}))
    assert sdlc.queue_said(ticket) == "deciding"


# R4's table: queues over a pool of 8 (a gate 6, the agents' room 5 to 7, the wide room 1 to 7).
PLAN_QUEUES = [
    [_queued("a")],
    [_queued("a", turn=False, weight=2)],
    [_queued("a", "accept")],
    [_queued("a", "agent", 1)],
    [_queued("a", "agent", 1, wide=True)],
    [_queued("g"), _queued("a", "agent", 1, wide=True), _queued("b", "agent", 1, wide=True)],
    [_queued("a", "agent", 1), _queued("g"), _queued("b", "agent", 1)],
    [_queued("f", turn=False, weight=2, cause="cpu"), _queued("g"), _queued("a", "agent", 1)],
    [_queued("g"), _queued("h"), _queued("i", "accept")],
    [_queued("c", "agent", 2, cause="cpu"), _queued("g", weight=3), _queued("a", "agent", 1)],
    [_queued("f", turn=False, weight=3, cause="memory"), _queued("g", turn=False, weight=4)],
]
FREE_SETS = [set(range(8)), set(range(1, 8)), {0, 1}, {5, 6, 7}, {7}, set(), {0, 3, 4, 7},
             set(range(5))]  # fmt: skip


@pytest.mark.portable
def test_slot_wait_agrees_with_take_plan() -> None:
    """665 R4: over every queue, free set, strictness and ticket, `slot_wait()` gives a wait
    exactly when `take_plan()` gives that ticket no slots."""
    tried = 0
    for queue in PLAN_QUEUES:
        for free in FREE_SETS:
            for strict in (False, True):
                for ticket in queue:
                    plan = records.take_plan(queue, ticket["token"], free, 8, strict)
                    wait = records.slot_wait(queue, ticket["token"], free, 8, strict, [])
                    assert (plan is None) == (wait is not None), (queue, free, strict, ticket)
                    tried += 1
    assert tried > 300, tried


HOLDS = [_hold("660-a", [1, 2, 3, 4], "remote-check"), _hold("657-b", [5, 6], "round-check"),
         _hold("659-c", [7], "session"), _hold("658-d", [0], None)]  # fmt: skip
SLOT_WAITS = [
    ("turn-held", [_queued("a")], "a", set(range(1, 8)), HOLDS,
     {"kind": "turn-held", "holder": {"change": "658-d", "step": None}}),
    ("turn-held, no hold", [_queued("a")], "a", set(range(1, 8)), [],
     {"kind": "turn-held"}),
    ("behind", [_queued("g", cause="memory"), _queued("a")], "a", set(range(8)), [],
     {"kind": "behind", "ahead": {"change": "g-x", "step": "round-check", "cause": "memory"}}),
    ("behind an agent", [_queued("b", "agent", 1), _queued("a", "agent", 1)], "a", {7}, [],
     {"kind": "behind", "ahead": {"change": "b-x", "step": "round-check", "cause": None}}),
    ("turn-kept", [_queued("f", turn=False, weight=2, cause="cpu"), _queued("a")], "a",
     set(range(8)), [],
     {"kind": "turn-kept", "ahead": {"change": "f-x", "step": "round-check", "cause": "cpu"}}),
    ("room-full", [_queued("a", "agent", 1)], "a", set(range(5)), [],
     {"kind": "room-full", "size": 3, "wide": False}),
    ("wide room-full", [_queued("a", "agent", 1, wide=True)], "a", {0}, [],
     {"kind": "room-full", "size": 7, "wide": True}),
    ("pool-full", [_queued("a", turn=False)], "a", set(), HOLDS,
     {"kind": "pool-full", "slots": 8, "others": 1,
      "holders": [{"change": "660-a", "step": "remote-check", "slots": 4},
                  {"change": "657-b", "step": "round-check", "slots": 2},
                  {"change": "658-d", "step": None, "slots": 1}]}),
    ("short", [_queued("a", "accept")], "a", {0, 1, 2}, [],
     {"kind": "short", "need": 6, "free": 3}),
    ("short on its turn", [_queued("a")], "a", {0, 6}, [],
     {"kind": "short", "need": 6, "free": 2}),
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(("case", "queue", "mine", "free", "holds", "want"), SLOT_WAITS,
                         ids=[c[0] for c in SLOT_WAITS])  # fmt: skip
def test_each_slots_wait_names_itself(case, queue, mine, free, holds, want) -> None:
    """665 R5: each slots wait is its kind, in R5's order, naming who holds it up."""
    got = records.slot_wait(queue, mine, free, 8, False, holds)
    assert got == want, (case, got)
    assert records.read_wait(want) == want, "a wait slot_wait() gives reads back as it is"


STEPS = [
    (("gate", "gate", "normal"), {}, "round-check"),
    (("gate", "gate", "land"), {}, "landing-gate"),
    (("gate", "build", "land"), {}, "slow-gate"),
    (("gate", "gate", "land"), {"fallback": True}, "fallback"),
    (("gate", "check", "normal"), {"fallback": True}, "fallback"),
    (("agent", "remote-gate", "normal"), {}, "remote-check"),
    (("gate", "check", "normal"), {}, "check"),
    (("accept", "precheck", "normal"), {}, "precheck"),
    (("accept", "accept", "land"), {}, "accept"),
    (("accept", None, "land"), {}, "accept"),
    (("agent", "agent", "normal"), {}, "session"),
    (("ui-agent", "agent", "land"), {}, "session"),
    (("ui-agent", "shots", "normal"), {}, "screenshots"),
    (("agent", "command", "normal"), {"size": "small"}, "small-command"),
    (("agent", "command", "normal"), {"size": "suite"}, "suite-command"),
    (("agent", "command", "normal"), {"size": "remote"}, "remote-command"),
    (("agent", "command", "normal"), {}, "command"),
    (("gate", "hand-gate", "normal"), {}, "hand-gate"),
    (("gate", None, "normal"), {}, "round-check"),
    (("gate", "something-new", "normal"), {}, None),
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(("args", "more", "key"), STEPS)
def test_each_step_names_itself(args, more, key) -> None:
    """665 R11: `step_label()` gives each step its key from what `machine_slots()` gets, and each
    key has its words."""
    assert records.step_label(*args, **more) == key
    if key is not None:
        assert records.STEP_LABELS[key]
    assert records.step_words("session", "land-review") == "land-review session"
    assert records.step_words("session", None) == "agent session"
    assert records.step_words("fallback", None) == "fallback after a remote"
    assert records.step_words(None, None) is None


@pytest.mark.portable
def test_urgent_says_marked_or_aged() -> None:
    """665 R12: `queue_order()` says why a ticket is urgent: `marked` (the mark wins over age),
    `aged` past `URGENT_AFTER`, else None, and orders as before."""
    late = records.URGENT_AFTER + 1
    table = [
        _ticket("m", "001-m", ago=5), _ticket("a", "002-a", ago=late),
        _ticket("b", "003-b", ago=late), _ticket("n", "004-n", ago=5),
        _ticket("l", "005-l", level="land", ago=late),
    ]  # fmt: skip
    got = records.queue_order(table, {"001-m", "003-b", "005-l"}, NOW)
    assert {t["token"]: t["urgent_by"] for t in got} == {
        "m": "marked", "a": "aged", "b": "marked", "n": None, "l": None,
    }  # fmt: skip
    assert [t["token"] for t in got] == ["l", "a", "b", "m", "n"]
    assert [t["token"] for t in records.queue_order(TABLE, URGENT, NOW)] == ORDER


WORDS = [
    ({"kind": "deciding"}, "deciding"),
    ({"kind": "pool-full", "slots": 18, "others": 2,
      "holders": [{"change": "660-x", "step": "remote-check", "slots": 10},
                  {"change": "657-y", "step": "round-check", "slots": 6}]},
     "slots full: 18 of 18 held by 660's remote check (10), 657's round check (6) and 2 more"),
    ({"kind": "pool-full", "slots": 4, "others": 0,
      "holders": [{"change": "hand", "step": None, "slots": 4}]},
     "slots full: 4 of 4 held by hand (4)"),
    ({"kind": "pool-full", "slots": 4, "others": 0, "holders": []}, "slots full: 4 of 4 held"),
    ({"kind": "short", "need": 13, "free": 5}, "needs 13 slots, 5 free"),
    ({"kind": "room-full", "size": 5, "wide": False}, "agents' room full: 5 of 5 held"),
    ({"kind": "room-full", "size": 17, "wide": True},
     "small commands' room full: 17 of 17 held"),
    ({"kind": "turn-held", "holder": {"change": "657-y", "step": "round-check"}},
     "gates' turn held by 657's round check"),
    ({"kind": "turn-held"}, "gates' turn held"),
    ({"kind": "behind", "ahead": {"change": "661-z", "step": "round-check", "cause": "slots"}},
     "behind 661 in line"),
    ({"kind": "behind", "ahead": {"change": "661-z", "step": None, "cause": "memory"}},
     "behind 661 in line, which waits for memory"),
    ({"kind": "behind", "ahead": {"change": "661-z", "step": None, "cause": "cpu"}},
     "behind 661 in line, which waits for cores"),
    ({"kind": "turn-kept", "ahead": {"change": "661-z", "step": "round-check", "cause": "cpu"}},
     "behind 661's round check, which waits for cores"),
    ({"kind": "mem-own", "own": int(22.1 * GiB), "has": 36 * GiB},
     "memory pressure: the factory's steps hold 22.1 of 36.0 GB"),
    ({"kind": "mem-outside", "name": "fseventsd", "bytes": int(16.7 * GiB), "own": 6 * GiB},
     "memory pressure from outside: fseventsd holds 16.7 GB (factory 6.0 GB)"),
    ({"kind": "mem-unread"}, "memory pressure (whose can't be read)"),
    ({"kind": "mem-unread", "critical": True}, "critical memory pressure (whose can't be read)"),
    ({"kind": "mem-own", "own": 1 * GiB, "has": 2 * GiB, "critical": True},
     "critical memory pressure: the factory's steps hold 1.0 of 2.0 GB"),
    ({"kind": "cpu-booked", "need": 10.2, "reserved": 10.2, "cores": 18, "load": 3.0,
      "owed": 0.0, "others": 0, "holder": {"change": "660-x", "step": "remote-check",
                                           "cores": 10.2}},
     "cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)"),
    ({"kind": "cpu-booked", "need": 10.2, "reserved": 14.0, "cores": 18, "load": 3.0,
      "owed": 0.9, "others": 2, "holder": {"change": "660-x", "step": "remote-check",
                                           "cores": 10.2}},
     "cores booked: needs 10.2, 14.0 of 18 booked, the most by 660's remote check (10.2) "
     "(load 3.0); 0.9 owed to steps ahead"),
    ({"kind": "cpu-booked", "need": 2.0, "reserved": 0.0, "cores": 8, "load": 0.0,
      "owed": 4.0, "others": 0},
     "cores booked: needs 2.0, 0.0 of 8 booked (load 0.0); 4.0 owed to steps ahead"),
    ({"kind": "cpu-busy", "need": 10.2, "load": 15.4, "cores": 18},
     "CPU busy: needs 10.2, load 15.4 of 18"),
    ({"kind": "cpu-stalled", "load": 17.9, "cores": 18}, "CPU stalled: load 17.9 of 18"),
    ({"kind": "cpu-behind", "ahead": {"change": "661-z", "step": "round-check", "cores": 0.9}},
     "behind 661, which waits for cores (needs 0.9)"),
]  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(("wait", "said"), WORDS, ids=[f"{w['kind']}-{i}" for i, (w, _) in
                                                       enumerate(WORDS)])  # fmt: skip
def test_each_wait_has_its_words(wait, said) -> None:
    """665 R13: `wait_words()` says each kind as the spec's table has it; every kind is said."""
    assert records.read_wait(wait) is not None, wait
    assert records.wait_words(wait) == said
    assert {w["kind"] for w, _ in WORDS} == set(records.WAIT_KINDS)


def test_a_new_ticket_says_deciding(tmp_path, monkeypatch) -> None:
    """665 R3: a step's ticket says `deciding` from its first write until its first check, in
    `status`'s words too; a ticket with neither wait nor cause still says `cause unknown`."""
    root = _change(tmp_path)
    where = _common(root)
    token, fd = factory.machine_pool._take_ticket(where, "010-x", "normal", 0, "gate", 1)
    try:
        path = where / factory.run_records.TICKET_NAME.format(token)
        assert json.loads(path.read_text()).get("wait") == {"kind": "deciding"}
        assert [q["said"] for q in sdlc.gate_queue(root)] == ["deciding"]
        path.write_text(json.dumps({k: v for k, v in json.loads(path.read_text()).items()
                                    if k != "wait"}))  # fmt: skip
        assert [q["said"] for q in sdlc.gate_queue(root)] == ["cause unknown"]
    finally:
        factory.machine_pool._drop_ticket(where, token, fd)
    # A step in its grace window, its slot held, reads `deciding` until the grace ends.
    monkeypatch.setattr(factory, "SLOT_GRACE", 60.0)
    taken = os.open(where / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
    done: list = []

    def run() -> None:
        with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME):
            done.append("ran")

    thread = threading.Thread(target=run)
    try:
        assert factory._try_lock(taken)
        thread.start()
        _until(lambda: [q["said"] for q in sdlc.gate_queue(root)] == ["deciding"])
    finally:
        factory._unlock(taken)
        os.close(taken)
        thread.join(timeout=30)
    assert done == ["ran"]


def test_status_says_which_wait(tmp_path, capsys, monkeypatch) -> None:
    """665 R13: `status` prints each waiting step's line as place and change, kind, weight and
    step, level with why it is urgent, its dependents and wait, then which wait it is."""
    root = _change(tmp_path)
    where = _common(root)
    take = factory.machine_pool._take_ticket
    tickets = [
        take(where, "010-x", "normal", 0, "gate", 7, True, False, "round-check"),
        take(where, "011-x", "normal", 1, "agent", 1, True, False, "session", "review"),
        take(where, "012-x", "normal", 0, "accept", 7, True, False, "accept"),
    ]
    (where / records.URGENT_FILE).write_text(json.dumps({"changes": {"010-x": "x"}}))
    try:
        ahead = {"change": "010-x", "step": "round-check", "cause": "memory"}
        notes = [("slots", {"kind": "turn-held", "holder": {"change": "657-y",
                                                           "step": "landing-gate"}}),
                 ("memory", {"kind": "behind", "ahead": ahead}),
                 ("cpu", {"kind": "cpu-busy", "need": 3.0, "load": 9.5, "cores": 10})]  # fmt: skip
        for (token, _), (cause, wait) in zip(tickets, notes, strict=True):
            factory.machine_pool._note_cause(where, token, cause, wait)
        old = time.time() - records.URGENT_AFTER - 5
        factory.machine_pool._note_ticket(where, tickets[1][0], since=old)
        rows = sdlc.gate_queue(root)
        assert [(q["step"], q["urgent_by"]) for q in rows] == [
            ("review session", "aged"), ("round check", "marked"), ("acceptance checks", None)
        ], rows  # fmt: skip
        lines = _status(root, capsys, monkeypatch)
    finally:
        for token, fd in tickets:
            factory.machine_pool._drop_ticket(where, token, fd)
    at = lines.index("■ Gate queue: 3")
    said = [re.sub(r"waited \d+s", "waited Ns", ln) for ln in lines[at + 1 : at + 4]]
    assert said == [
        "    1. 011-x  agent (1) review session  urgent (aged)  1 open changes wait on it  "
        "waited Ns  behind 010 in line, which waits for memory",
        "    2. 010-x  gate (7) round check  urgent (marked)  0 open changes wait on it  "
        "waited Ns  gates' turn held by 657's landing gate",
        "    3. 012-x  accept (7) acceptance checks  normal  0 open changes wait on it  "
        "waited Ns  CPU busy: needs 3.0, load 9.5 of 10",
    ], said
