"""355: one machine budget for the factory. `[machine] slots`, the base branch's, is a pool of slot
locks in the git common dir; every heavy step the factory starts takes a plugin-defined weight
from it, through the gate queue, and is told its share of the machine in `SDLC_CPUS`."""

from __future__ import annotations

import importlib.util
import inspect
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import threading
import time
from contextlib import ExitStack, contextmanager, suppress
from datetime import datetime, timedelta
from pathlib import Path

import pytest
from factory_helpers import (
    NAME,
    ROOT,
    _build_report,
    _change,
    _gate_config,
    _on_main,
    _round,
    _run,
    _touch,
    factory,
    sdlc,
    session_through_run,
)


@pytest.fixture(autouse=True)
def _sessions_through_run(monkeypatch) -> None:
    """The pool's tests stand in `subprocess.run` for `claude`: each session runs through it."""
    session_through_run(monkeypatch)


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------- R1: the pool's size


def test_machine_slots_default_to_the_usable_cores(tmp_path, monkeypatch) -> None:
    """R1: unset, the pool is the usable cores, never below 1."""
    root = _change(tmp_path)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 12)
    cfg, warnings = factory.load_config(root)
    assert cfg["machine"]["slots"] == 12 and warnings == [], warnings
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 0)
    assert factory.load_config(root)[0]["machine"]["slots"] == 1


def test_machine_slots_are_read_from_the_base_branch(tmp_path, monkeypatch) -> None:
    """R1: the base branch's value runs; a checkout's own is a warning that applies once it
    lands, and an unknown `machine.*` key is named."""
    root = _change(tmp_path)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 12)
    _on_main(root, "[machine]\nslots = 6\n")
    (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 20\n", encoding="utf-8")
    cfg, warnings = factory.load_config(root)
    assert cfg["machine"]["slots"] == 6, "a change can't give itself more of the machine"
    assert any("machine is read from the base branch" in w for w in warnings), warnings
    (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 6\n", encoding="utf-8")
    assert factory.load_config(root)[1] == []
    (root / ".sdlc" / "factory.toml").unlink()
    _on_main(root, "[machine]\nslots = 6\ncores = 2\n")
    assert "unknown key machine.cores" in factory.load_config(root)[1]


@pytest.mark.parametrize("bad", ["0", "-2", "true", '"8"', "2.5"])
def test_a_bad_machine_slots_warns_and_keeps_the_default(tmp_path, monkeypatch, bad) -> None:
    """R1: a value that isn't a whole number of 1 or more leaves the default, with a warning."""
    root = _change(tmp_path)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 12)
    _on_main(root, f"[machine]\nslots = {bad}\n")
    (root / ".sdlc" / "factory.toml").unlink(missing_ok=True)
    cfg, warnings = factory.load_config(root)
    assert cfg["machine"]["slots"] == 12
    assert any("machine.slots must be a whole number of 1 or more" in w for w in warnings), warnings


# ---------------------------------------------------------------- R2: gate_jobs, removed (475)


@pytest.mark.parametrize(
    "base", [None, "gate_jobs = 3\n", "gate_jobs = 0\n", 'gate_jobs = "two"\n']
)
def test_a_set_gate_jobs_changes_no_budget(tmp_path, capsys, monkeypatch, base) -> None:
    """475 R1: no `factory.toml` sets the gates' turn count: the base branch's `gate_jobs`, any
    value, or a checkout's own leaves the machine at `machine_of(slots)`, one turn, and neither
    `load_config()` nor `start` gives a top-level `gate_jobs`."""
    root = _change(tmp_path)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 12)
    if base is not None:
        _on_main(root, base)
    (root / ".sdlc" / "factory.toml").write_text("gate_jobs = 8\n", encoding="utf-8")
    cfg, _ = factory.load_config(root)
    assert cfg["machine"] == {"slots": 12, "gate_weight": 9, "wide": False}, base
    assert "gate_jobs" not in cfg, "the factory reads no top-level gate_jobs"
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert "gate_jobs" not in out and "gate_jobs" not in out["machine"], out


REMOVED = "gate_jobs is no longer read"


def _removed(root: Path) -> list[str]:
    warnings = factory.load_config(root)[1]
    assert not [w for w in warnings if w == "unknown key gate_jobs"], warnings
    return [w for w in warnings if "gate_jobs" in w]


def test_a_removed_gate_jobs_is_named_once(tmp_path, monkeypatch) -> None:
    """475 R3: a `gate_jobs` the base branch still sets gives one warning naming the base
    branch's file and the line as written, `[machine] slots`, and to remove the line; one only
    this checkout sets gives the same one warning, naming this checkout's file; both, one; unset,
    none. Never `unknown key gate_jobs` beside it."""
    root = _change(tmp_path)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 12)
    here = root / ".sdlc" / "factory.toml"
    _on_main(root, "# the budget\ngate_jobs = 3   # two gates swapped\n\n[machine]\nslots = 8\n")
    (warning,) = _removed(root)
    assert warning.startswith(REMOVED), warning
    assert ".sdlc/factory.toml on main" in warning, warning
    assert "line 2: gate_jobs = 3   # two gates swapped" in warning, warning
    assert "[machine] slots" in warning and "remove the line" in warning, warning
    here.write_text("gate_jobs = 5\n", encoding="utf-8")
    (both,) = _removed(root)
    assert both == warning, "a key both set is named once, at the base branch's line"
    here.unlink()
    _on_main(root, "[machine]\nslots = 8\n")
    here.write_text("mode = 'auto'\ngate_jobs = 5\n", encoding="utf-8")
    (mine,) = _removed(root)
    assert mine.startswith(REMOVED) and "this checkout's .sdlc/factory.toml" in mine, mine
    assert "line 2: gate_jobs = 5" in mine and "on main" not in mine, mine
    assert "[machine] slots" in mine and "remove the line" in mine, mine
    here.unlink()
    assert _removed(root) == []


SDLC = _load("sdlc_machine_keys", ROOT / "scripts" / "sdlc.py")


def test_factory_keys_match_the_factorys() -> None:
    """357 R1, 475 R4: core's `FACTORY_KEYS` holds exactly the factory's `REMOVED_KEYS`, each with
    the same `now`, so a key the factory stops reading is never left out of setup's drift."""
    assert set(SDLC.FACTORY_KEYS) == set(factory.REMOVED_KEYS)
    for key, entry in factory.REMOVED_KEYS.items():
        assert SDLC.FACTORY_KEYS[key]["now"] == entry["now"], key


KEY_LINES = [
    ("gate_jobs = 3\n", 1),
    ("# a note\n   gate_jobs=3\n", 2),
    ("mode = 'auto'\ngate_jobs = 3  # two swapped\n", 2),
    ("[machine]\ngate_jobs = 3\n", None),
    ('"gate_jobs" = 3\n', None),
    ("# gate_jobs = 3\n", None),
    ("gate_jobs_more = 3\n", None),
    ("", None),
]


@pytest.mark.parametrize(("text", "line"), KEY_LINES)
def test_key_line_copies_agree(text, line) -> None:
    """357 R10: the factory's `key_line()` and `sdlc.py`'s copy give the same line, or None."""
    assert factory.key_line(text, "gate_jobs") == line
    assert SDLC.key_line(text, "gate_jobs") == line


SLOT_FUNCTIONS = ("step_weight", "gate_turns", "slot_range", "slot_pick", "take_plan")


@pytest.mark.portable
def test_no_slot_function_takes_gate_jobs() -> None:
    """481: the gates' turn count, one since no config sets it (475), is no parameter of any slot
    function, `run_records.py`'s, which the factory and the hand gate both read (495), and no key
    of the `machine` dict, the factory's or the hand gate's."""
    for name in SLOT_FUNCTIONS:
        assert "gate_jobs" not in inspect.signature(getattr(RECORDS, name)).parameters, name
    for name in ("_use_text", "_take_place", "machine_of"):
        assert (
            "gate_jobs" not in inspect.signature(getattr(factory.machine_pool, name)).parameters
        ), name
    assert factory.machine_pool.machine_of(12) == {"slots": 12, "gate_weight": 9, "wide": False}
    assert list(factory.run_records.gate_turns(12)) == [0] and list(
        factory.run_records.gate_turns(1)
    ) == [0]


# ---------------------------------------------------------------- R3: the weights

# Each pool size: the gate (and accept), agent and UI agent weights.
WEIGHTS = [
    (1, 1, 1, 1),
    (2, 1, 1, 2),
    (10, 7, 1, 2),
    (64, 48, 1, 2),
]


@pytest.mark.portable
@pytest.mark.parametrize(("slots", "gate", "agent", "ui"), WEIGHTS)
def test_step_weights_are_the_plugins(slots, gate, agent, ui) -> None:
    """R3: a pure function of the pool, each weight between 1 and the pool."""
    w = factory.run_records.step_weight
    assert w("gate", slots) == w("accept", slots) == gate
    assert w("agent", slots) == agent and w("ui-agent", slots) == ui
    with pytest.raises(ValueError):
        w("build", slots)


# ---------------------------------------------------------------- R13: the ticket's two fields

RECORDS = _load("run_records_machine", ROOT / "scripts" / "run_records.py")
OLD_TICKET = '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 12}'


@pytest.mark.portable
def test_a_ticket_without_a_weight_reads_as_one_gate_slot() -> None:
    """R13: an older writer's ticket is one gate slot; a new one reads its kind and weight."""
    assert RECORDS.read_ticket(OLD_TICKET) == {
        "change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 12,
        "kind": "gate", "weight": 1, "cause": None, "turn": True, "wide": False,
        "wait": None, "step": None, "task": None,
    }  # fmt: skip
    new = OLD_TICKET[:-1] + ', "kind": "agent", "weight": 2}'
    assert (RECORDS.read_ticket(new)["kind"], RECORDS.read_ticket(new)["weight"]) == ("agent", 2)


@pytest.mark.portable
@pytest.mark.parametrize(
    "extra",
    ['"weight": 0', '"weight": -1', '"weight": true', '"weight": 1.5', '"weight": "2"',
     '"kind": "build"', '"kind": 3', '"kind": "ui-agent"'],
)  # fmt: skip
def test_a_ticket_with_a_bad_weight_is_refused(extra) -> None:
    """R13: a bad kind or weight reads as no ticket, as any other bad field does."""
    assert RECORDS.read_ticket(OLD_TICKET[:-1] + f", {extra}}}") is None


# ---------------------------------------------------------------- R5, R6: which slots a step takes


def _t(token: str, kind: str, weight: int) -> dict:
    return {"token": token, "change": f"00{token}-x", "kind": kind, "weight": weight}


@pytest.mark.portable
def test_a_heavy_step_is_not_starved_by_light_ones() -> None:
    """R5: a gate ahead needing more than is free claims what it may take, so an agent behind it
    gets nothing until the gate has started; with the gate gone, the agent starts."""
    # A pool of 10, a gate weighing 7 with its turn on slot 0, the agents' room 6 to 9.
    queue = [_t("g", "gate", 7), _t("a", "agent", 1)]
    free = {0, 8, 9}
    assert RECORDS.take_plan(queue, "a", free, 10) is None, "slots 8 and 9 are the gate's, ahead"
    assert RECORDS.take_plan(queue, "g", free, 10) is None
    assert RECORDS.take_plan(queue[1:], "a", free, 10) == [9]
    assert RECORDS.take_plan(queue, "g", set(range(10)), 10) == list(range(7))
    # An accept may take any slot, so it holds back agents anywhere in the pool.
    queue = [_t("c", "accept", 7), _t("a", "agent", 1)]
    assert RECORDS.take_plan(queue, "a", {7, 8, 9}, 10) is None
    assert RECORDS.take_plan(queue[1:], "a", {7, 8, 9}, 10) == [9], "agents take from the top"
    # A gate ahead with no turn free (another gate holds slot 0) claims nothing: an agent behind
    # it starts, and so does an accept.
    free = set(range(1, 10))
    for step in (_t("a", "agent", 1), _t("c", "accept", 2)):
        queue = [_t("g", "gate", 7), step]
        assert RECORDS.take_plan(queue, "g", free, 10) is None
        assert RECORDS.take_plan(queue, step["token"], free, 10), step


@pytest.mark.portable
def test_a_step_does_not_wait_behind_one_that_cannot_start() -> None:
    """R5: an agent ahead whose room is full claims nothing, so a gate behind it starts on the
    slots below the agents' room."""
    # A pool of 10: the gate weighs 7, the agents' room is slots 6 to 9. With slot 6 free, the
    # agent ahead could start on it, so a gate behind waits its turn.
    queue = [_t("a", "agent", 1), _t("g", "gate", 7)]
    assert RECORDS.take_plan(queue, "g", set(range(7)), 10) is None, "slot 6 is the agent's"
    # With the room full, the agent ahead can't start, so a step of 6 behind it starts below.
    queue = [_t("a", "agent", 1), _t("g", "gate", 6)]
    assert RECORDS.take_plan(queue, "g", set(range(6)), 10) == list(range(6))


@pytest.mark.portable
def test_a_nested_check_counts_only_what_could_start() -> None:
    """A check inside an agent (`strict`) leaves out a ticket ahead whose whole weight doesn't fit
    now: never a deadlock behind a gate that waits on the agent running it."""
    queue = [_t("g", "gate", 7), _t("c", "gate", 6)]
    free = set(range(6))
    assert RECORDS.take_plan(queue, "c", free, 10) is None
    assert RECORDS.take_plan(queue, "c", free, 10, strict=True) == list(range(6))


@pytest.mark.portable
@pytest.mark.parametrize("slots", [10, 16])
def test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back(slots) -> None:
    """R2, R6: a gate may lock any slot, so one agent left on the lowest slot of the agents' room
    (the gate's weight less one) never keeps a gate from the rest of the pool."""
    gate = RECORDS.step_weight("gate", slots)
    free = set(range(slots)) - {gate - 1}
    plan = RECORDS.take_plan([_t("g", "gate", gate)], "g", free, slots)
    assert plan is not None and len(plan) == gate and gate - 1 not in plan, plan


@pytest.mark.portable
@pytest.mark.parametrize("slots", [4, 10, 64])
def test_one_gate_fits_and_one_more_waits(slots) -> None:
    """R2, 481: a gate on its fixed weight holds the one turn, slot 0, so a second waits in a pool
    with room for more; an accept, with no turn of its own, still starts."""
    gate, free = RECORDS.step_weight("gate", slots), set(range(slots))
    plan = RECORDS.take_plan([_t("g0", "gate", gate)], "g0", free, slots)
    assert plan is not None and plan[0] == 0, plan
    free -= set(plan)
    assert len(free) >= 1
    assert RECORDS.take_plan([_t("x", "gate", 1)], "x", free, slots) is None
    assert RECORDS.take_plan([_t("c", "accept", 1)], "c", free, slots) is not None


@pytest.mark.portable
@pytest.mark.parametrize("slots", [1, 2, 4, 10, 64])
def test_the_slot_ranges_keep_room_for_a_check(slots) -> None:
    """R6: agents lock only the top `slots - gate_weight + 1`, a gate or an accept any slot; so
    with every agent's slot held and no gate, a check inside one (needing the gate's weight less
    the one its agent holds) still finds its slots and its turn below them."""
    gate = factory.run_records.step_weight("gate", slots)
    agents = factory.run_records.slot_range("agent", slots)
    assert len(agents) == slots - gate + 1 and agents.stop == slots
    for kind in ("gate", "accept"):
        assert factory.run_records.slot_range(kind, slots) == range(slots)
    free = set(range(slots)) - set(agents)
    need = gate - 1
    if need:
        assert factory.run_records.take_plan([_t("c", "gate", need)], "c", free, slots, strict=True)


@pytest.mark.portable
@pytest.mark.parametrize("slots", [1, 2, 4, 10, 18, 64])
def test_the_wide_room_is_every_slot_but_the_turn(slots) -> None:
    """598 R1: the wide room is every slot but the gates' turn on a pool of 3 or more, never
    narrower than the agents' room, and the two are equal on 1 or 2 slots; `wide=False` is the
    agents' room as before, and a gate's or an accept's range is unchanged. An agent picks the
    highest of its room first, so a wide ticket fills the agents' room before going below it."""
    gate = RECORDS.step_weight("gate", slots)
    narrow = RECORDS.slot_range("agent", slots)
    wide = RECORDS.slot_range("agent", slots, wide=True)
    assert narrow == RECORDS.slot_range("agent", slots, wide=False) == range(gate - 1, slots)
    assert wide == range(min(1, gate - 1), slots), wide
    assert set(narrow) <= set(wide)
    if slots >= 3:
        assert 0 not in wide and set(RECORDS.gate_turns(slots)).isdisjoint(wide)
    else:
        assert wide == narrow
    if slots == 18:
        assert (len(wide), len(narrow)) == (17, 6)
    for kind in ("gate", "accept"):
        assert RECORDS.slot_range(kind, slots, wide=True) == range(slots)
    every = set(range(slots))
    assert RECORDS.slot_pick("agent", 1, every, slots, wide=True) == [slots - 1]
    below = set(wide) - set(narrow)
    if below:
        assert RECORDS.slot_pick("agent", 1, below, slots, wide=True) == [max(below)]
        assert RECORDS.slot_pick("agent", 1, below, slots) == []


def _wide(token: str) -> dict:
    return {**_t(token, "agent", 1), "wide": True}


@pytest.mark.portable
def test_a_waiting_gate_keeps_small_commands_in_the_agents_room() -> None:
    """598 R5: with a slot below the agents' room free and the room itself full, a wide ticket
    is given that slot only while no `gate` or `accept` ticket waits, ahead of it or behind it;
    a narrow agent's ticket is never given it."""
    slots, free = 18, {5}
    assert RECORDS.take_plan([_wide("s")], "s", free, slots) == [5]
    assert RECORDS.take_plan([_t("n", "agent", 1)], "n", free, slots) is None
    for kind in ("gate", "accept"):
        waiting = _t("g", kind, RECORDS.step_weight(kind, slots))
        assert RECORDS.take_plan([waiting, _wide("s")], "s", free, slots) is None, kind
        assert RECORDS.take_plan([_wide("s"), waiting], "s", free, slots) is None, kind
    # Inside the agents' room a wide ticket starts beside a waiting gate as any agent does.
    room = {15}
    assert RECORDS.take_plan([_wide("s"), _t("g", "gate", 13)], "s", room, slots) == [15]


# ---------------------------------------------------------------- 370: a fit gate takes no turn


def _tt(token: str, kind: str, weight: int, turn: bool) -> dict:
    return {**_t(token, kind, weight), "turn": turn}


@pytest.mark.portable
@pytest.mark.parametrize("slots", [10, 16])
def test_a_gate_with_no_turn_takes_slots_past_the_turns(slots) -> None:
    """370 R2: with every turn held and room past them, a gate with no turn gets its whole plan,
    none of it a turn, while a gate needing one gets nothing; with no room past the turns it takes
    a free turn last, as an accept does."""
    turns = set(RECORDS.gate_turns(slots))
    free = set(range(slots)) - turns
    need = 3
    plan = RECORDS.take_plan([_tt("f", "gate", need, False)], "f", free, slots)
    assert plan is not None and len(plan) == need and not set(plan) & turns, plan
    assert RECORDS.take_plan([_tt("g", "gate", need, True)], "g", free, slots) is None
    assert RECORDS.take_plan([_t("g", "gate", need)], "g", free, slots) is None, "no turn field"
    for kind in ("gate", "accept"):
        got = RECORDS.slot_pick(kind, slots, set(range(slots)), slots, turn=False)
        assert got == RECORDS.slot_pick("accept", slots, set(range(slots)), slots), kind
    # Only the turns free: it takes one of them rather than never start.
    assert RECORDS.slot_pick("gate", 1, turns, slots, turn=False) == [min(turns)]


@pytest.mark.portable
def test_a_fit_gate_never_takes_what_a_ticket_ahead_claims() -> None:
    """370 R7: a fit gate behind a ticket that can take what it needs (a fixed gate with its turn
    free, an accept, an agent) gets none of it; once a turn a fit gate held frees, a fixed gate
    ahead claims it before a fit gate behind."""
    fit = _tt("f", "gate", 2, False)
    # A fixed gate of 7 with its turn free claims 0 to 3 though it can't start; the fit gate
    # behind gets nothing, and with the gate gone it takes 1 and 2, never the turn.
    for ahead in (_tt("g", "gate", 7, True), _t("c", "accept", 7)):
        assert RECORDS.take_plan([ahead, fit], "f", {0, 1, 2, 3}, 10) is None, ahead
    assert RECORDS.take_plan([fit], "f", {0, 1, 2, 3}, 10) == [1, 2]
    # An agent ahead claims the top of its room; the fit gate takes from below it.
    assert RECORDS.take_plan([_t("a", "agent", 1), fit], "f", {8, 9}, 10) is None
    assert RECORDS.take_plan([_t("a", "agent", 1), fit], "f", {7, 8, 9}, 10) == [7, 8]
    # The turn a fit gate held frees beside two slots past it: the fixed gate ahead claims all
    # three, and a fit gate behind it gets none.
    queue = [_tt("g", "gate", 3, True), fit]
    assert RECORDS.take_plan(queue, "g", {0, 8, 9}, 10) == [0, 8, 9]
    assert RECORDS.take_plan(queue, "f", {0, 8, 9}, 10) is None


# ---------------------------------------------------------------- the pool, held (R2, R6, R10)


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
    return root


def _full(root: Path, machine: dict, kind: str, change: str) -> None:
    """Assert that a step of `kind` finds no room now: it gives up at the (short) `SLOT_WAIT`."""
    with (
        pytest.raises(factory.SlotWaitExpired),
        factory.machine_pool.machine_slots(root, machine, change, kind),
    ):
        raise AssertionError(f"a {kind} found room")


@pytest.mark.parametrize("slots", [4, 8, 10])
def test_one_turn_bounds_the_gates_at_once(tmp_path, monkeypatch, slots) -> None:
    """R2, 481: one gate on its fixed weight runs on the one turn, and one more waits, though the
    pool has slots to spare."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    machine = factory.machine_pool.machine_of(slots)
    with ExitStack() as stack:
        slot, waited = stack.enter_context(
            factory.machine_pool.machine_slots(root, machine, "000-gate", "gate")
        )
        assert waited == 0.0 and slot == 0, "a gate's first slot is its turn"
        _full(root, machine, "gate", "009-one-more")
        # An agent still finds room: the gates never fill the whole pool.
        with factory.machine_pool.machine_slots(root, machine, "010-agent", "agent") as (
            slot,
            waited,
        ):
            assert waited == 0.0 and slot == slots - 1


@pytest.mark.parametrize("slots", [1, 4, 10, 16])
def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots) -> None:
    """R6, R7: agent sessions together hold at most `slots - gate_weight + 1` slots; with them
    all held and no gate, a check inside one of them starts at once."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    machine = factory.machine_pool.machine_of(slots)
    room = slots - machine["gate_weight"] + 1
    with ExitStack() as stack:
        for n in range(room):
            stack.enter_context(
                factory.machine_pool.machine_slots(root, machine, f"0{n:02}-agent", "agent")
            )
        _full(root, machine, "agent", "099-agent")
        with factory.machine_pool.machine_slots(root, machine, "001-agent", "gate", held=1) as (
            _,
            waited,
        ):
            assert waited == 0.0, "a check inside an agent waited behind the agents"


# ---------------------------------------------------------------- 598: the wide room

REMOTE_FIRST = 'round_check = "pytest -q tests"\nround_remote = "gh workflow run gate"\n'


def _pool_of_18(tmp_path: Path, monkeypatch, base: str | None, checkout: str | None = None):
    """A change on 18 slots, the base branch's `[commands]` holding `check` and `base`'s keys
    (None: no config there), and its own checkout's `.sdlc/config.toml` `checkout` when given;
    the change's root and the machine `load_config()` reads."""
    root = _change(tmp_path)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    if base is not None:
        _gate_config(root, "echo ok", base)
    if checkout is not None:
        (root / ".sdlc" / "config.toml").write_text(checkout, encoding="utf-8")
    machine = factory.load_config(root)[0]["machine"]
    assert machine["slots"] == 18 and machine["gate_weight"] == 13, machine
    return root, machine


def _room_full(stack: ExitStack, root: Path, machine: dict) -> None:
    """The agents' room, slots 12 to 17 of 18, held by six whole-session agent holds."""
    for n in range(6):
        _, waited = stack.enter_context(
            factory.machine_pool.machine_slots(root, machine, f"02{n}-agent", "agent")
        )
        assert waited == 0.0


def _gives_up(hold) -> None:
    with pytest.raises(factory.SlotWaitExpired), hold:
        raise AssertionError("it took a slot below the agents' room")


def _below(root: Path) -> list[dict]:
    """The live holds on a slot below the agents' room of 18 slots."""
    return [h for h in _holds(root) if min(h["slots"]) < 12]


def test_only_a_small_command_takes_the_wide_room(tmp_path, monkeypatch) -> None:
    """598 R2: on a remote-first base branch, with six agent holds filling the agents' room of
    18 slots, eleven `small` commands taken through `command_hold()` all start with no wait (the
    2026-12-26 load), each below the room; while the room is full and the slots below it free, a
    `suite` command, a remote gate and a UI reviewer's screenshots each give up."""
    root, machine = _pool_of_18(tmp_path, monkeypatch, REMOTE_FIRST)
    assert machine["wide"] is True
    pool = factory.machine_pool
    with ExitStack() as stack:
        _room_full(stack, root, machine)
        _gives_up(factory.command_hold(root, machine, "030-cmd", wait=0.3, size="suite"))
        _gives_up(pool.machine_slots(root, machine, "031-gate", "agent", step="remote-gate"))
        _gives_up(pool.machine_slots(root, machine, "032-ui", "ui-agent", step="shots"))
        _gives_up(pool.machine_slots(root, machine, "033-agent", "agent"))
        assert _below(root) == [], "a hold other than a small command went below the room"
        taken = []
        for n in range(11):
            slot, waited = stack.enter_context(
                factory.command_hold(root, machine, f"04{n:02}-cmd", wait=0.3, size="small")
            )
            assert waited == 0.0, f"small command {n} waited"
            taken.append(slot)
        assert sorted(taken) == list(range(1, 12)), taken
        assert {h["change"] for h in _below(root)} == {f"04{n:02}-cmd" for n in range(11)}
        # Every slot but the gates' turn is held: a twelfth small command finds no room.
        _gives_up(factory.command_hold(root, machine, "050-cmd", wait=0.3, size="small"))


@pytest.mark.parametrize(
    ("base", "checkout"),
    [
        ("", None),
        ('round_remote = "gh workflow run gate"\n', None),
        ("", f'[commands]\ncheck = "echo ok"\n{REMOTE_FIRST}'),
    ],
    ids=["no-keys", "remote-alone", "checkout-alone"],
)
def test_a_host_without_a_remote_round_gate_keeps_the_agents_room(
    tmp_path, monkeypatch, base, checkout
) -> None:
    """598 R3: where the base branch doesn't name both `round_check` and `round_remote` (neither,
    `round_remote` alone, or both named only in the change's own checkout), a `small` command
    waits once the agents' room is full, as before: a change can't widen its own room."""
    root, machine = _pool_of_18(tmp_path, monkeypatch, base, checkout)
    assert machine["wide"] is False
    with ExitStack() as stack:
        _room_full(stack, root, machine)
        _gives_up(factory.command_hold(root, machine, "040-cmd", wait=0.3, size="small"))
    assert _below(root) == []


def test_a_check_inside_a_session_starts_once_the_small_commands_end(tmp_path, monkeypatch) -> None:
    """598 R6: with the agents' room full of `suite` commands and every other slot but the turn
    held by `small` commands, a check inside a session (`gate`, `held=1`) waits; while it waits a
    new `small` command can't take a freed slot below the room; once the small commands end, the
    check starts."""
    root, machine = _pool_of_18(tmp_path, monkeypatch, REMOTE_FIRST)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    where = _common(root)
    check: dict = {}

    def run_check() -> None:
        try:
            hold = factory.machine_pool.machine_slots(
                root, machine, "060-suite", "gate", held=1, step="check", wait=20
            )
            with hold as (slot, waited):
                check.update(slot=slot, waited=waited)
        except Exception as e:  # the assertions below say what went wrong
            check["error"] = e

    thread = threading.Thread(target=run_check)
    with ExitStack() as suites:
        for n in range(6):
            suites.enter_context(
                factory.command_hold(root, machine, f"06{n}-suite", wait=0.3, size="suite")
            )
        smalls = [ExitStack() for _ in range(11)]
        try:
            for n, small in enumerate(smalls):
                slot, _ = small.enter_context(
                    factory.command_hold(root, machine, f"07{n:02}-cmd", wait=0.3, size="small")
                )
                assert 0 < slot < 12, slot
            thread.start()
            for _ in range(500):
                queue = factory.machine_pool.gate_queue_at(where)
                if any(t["change"] == "060-suite" for t in queue):
                    break
                threading.Event().wait(0.01)
            else:
                raise AssertionError("the check never waited")
            assert "slot" not in check, "the check started beside the small commands"
            # One small command ends: the slot it frees below the room waits for the check,
            # never for a new small command, even a landing's, which ranks ahead of the check.
            smalls[0].close()
            _gives_up(factory.command_hold(
                root, machine, "080-cmd", level="land", wait=0.3, size="small"
            ))  # fmt: skip
            assert "slot" not in check, "the check started with a small command still running"
        finally:
            for small in smalls:
                small.close()
        thread.join(15)
    assert "error" not in check and check.get("slot") == 0, check


KINDS = ["gate", "accept", "agent", "ui-agent"]


@pytest.mark.parametrize("kind", KINDS)
def test_memory_pressure_holds_every_kind(tmp_path, monkeypatch, capsys, kind) -> None:
    """R10: a step of any kind that finds its weight free under pressure lets it go and waits on
    memory, past the wait `MemoryWaitExpired`, holding nothing; with nothing free, memory is
    never read, and the wait is a slot wait."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    reads = []
    monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: reads.append(1) or True)
    machine = factory.machine_pool.machine_of(4)
    with pytest.raises(factory.MemoryWaitExpired), factory.machine_pool.machine_slots(
        root, machine, "008-x", kind
    ):  # fmt: skip
        raise AssertionError("it ran under memory pressure")
    assert reads and "008-x: waiting for memory" in capsys.readouterr().err
    reads.clear()
    with ExitStack() as stack:
        for k in range(4):
            fd = os.open(_common(root) / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)
        with (
            pytest.raises(factory.SlotWaitExpired) as e,
            factory.machine_pool.machine_slots(root, machine, "008-x", kind),
        ):
            raise AssertionError("it ran on a full pool")
    assert not isinstance(e.value, factory.MemoryWaitExpired) and not reads


def _figures(ratio: float) -> dict:
    """Memory figures at `ratio`, wanted over has, as `figures_of()` gives them on macOS."""
    has = 32 * 2**30
    return {"wanted": round(has * ratio), "has": has, "critical": False,
            "parts": {"in_use": 1, "compressed": 2, "compressor": 3, "swapped": 4}}  # fmt: skip


def _kept(root: Path) -> dict:
    return json.loads(
        (_common(root) / factory.run_records.MACHINE_READING).read_text(encoding="utf-8")
    )


def test_the_reading_keeps_the_memory_figures(tmp_path, monkeypatch) -> None:
    """464 R3: `_read_memory()` keeps the figures beside `pressure` and `at`, as given."""
    root = _repo(tmp_path)
    given = _figures(1.17)
    monkeypatch.setattr(factory.machine_pool, "memory_figures", lambda: given)
    assert factory.machine_pool._read_memory(_common(root)) is False
    kept = _kept(root)
    assert {k: kept[k] for k in ("mem_wanted", "mem_has", "mem_parts", "mem_critical")} == {
        "mem_wanted": given["wanted"], "mem_has": given["has"], "mem_parts": given["parts"],
        "mem_critical": False,
    }, kept  # fmt: skip
    # A platform that names no level keeps no `mem_critical`.
    monkeypatch.setattr(factory.machine_pool, "memory_figures", lambda: {**given, "critical": None})
    factory.machine_pool._read_memory(_common(root))
    assert "mem_critical" not in _kept(root) and "mem_wanted" in _kept(root)


def test_a_failed_figure_reading_leaves_the_rest(tmp_path, monkeypatch) -> None:
    """464 R3: figures that raise, or none, leave every `mem_` key out and the rest of the reading
    as before; the step is still admitted."""

    def raises():
        raise OSError("no vm_stat")

    root = _repo(tmp_path)
    for stand_in in (raises, lambda: None):
        monkeypatch.setattr(factory.machine_pool, "memory_figures", stand_in)
        with factory.machine_pool.machine_slots(
            root, factory.machine_pool.machine_of(4), "008-x", "gate"
        ) as (_, waited):
            assert waited == 0.0
        kept = _kept(root)
        assert "pressure" in kept and "at" in kept, kept
        assert not [k for k in kept if k.startswith("mem_")], kept


@pytest.mark.parametrize(("ratio", "pressure"), [(5.0, None), (5.0, False), (0.5, True)])
def test_the_memory_ratio_never_admits_or_holds(tmp_path, monkeypatch, ratio, pressure) -> None:
    """464 R3: the kernel's pressure alone decides a memory wait: figures at 5× with no pressure
    admit a step at once, and at 0.5× under pressure it waits for memory."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    monkeypatch.setattr(factory.machine_pool, "memory_figures", lambda: _figures(ratio))
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: pressure)
    machine = factory.machine_pool.machine_of(4)
    if pressure:
        with (
            pytest.raises(factory.MemoryWaitExpired),
            factory.machine_pool.machine_slots(root, machine, "008-x"),
        ):
            raise AssertionError("it ran under memory pressure")
    else:
        with factory.machine_pool.machine_slots(root, machine, "008-x") as (_, waited):
            assert waited == 0.0, "the ratio held a step"
    assert _kept(root)["mem_wanted"] == _figures(ratio)["wanted"], "the figures were read"


def test_a_gate_with_no_turn_free_never_reads_memory(tmp_path, monkeypatch, capsys) -> None:
    """R10: a second gate, while the first holds the only turn, finds slots free that it can't
    take; it waits on the slot and gives up on it (`SlotWaitExpired`), never reading memory."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    machine = factory.machine_pool.machine_of(10)
    with factory.machine_pool.machine_slots(root, machine, "001-gate", "gate"):
        reads = []
        monkeypatch.setattr(
            factory.machine_pool, "_short_of_memory", lambda: reads.append(1) or True
        )
        with (
            pytest.raises(factory.SlotWaitExpired) as e,
            factory.machine_pool.machine_slots(root, machine, "002-gate", "gate"),
        ):
            raise AssertionError("a second gate ran")
    assert not isinstance(e.value, factory.MemoryWaitExpired) and not reads
    assert "memory" not in capsys.readouterr().err


def _common(root: Path) -> Path:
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
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in sorted(folder.rglob("*"))
            if p.is_file()}  # fmt: skip


WAITS_ROW = "runs/machine-waits.jsonl"


def _but_the_wait(folder: Path, before: dict[str, bytes]) -> list[dict]:
    """Assert the folder is as `before` but for the wait's row a step past its wait adds (359
    R10), and give that file's rows."""
    now = _files(folder)
    rows = [json.loads(ln) for ln in now.pop(WAITS_ROW, b"").decode().splitlines()]
    assert now == before
    return rows


BUILT = "Built it.\n\n## Evidence\n\n$ true\n"


def _agent_change(tmp_path: Path, monkeypatch, slots: int = 4) -> Path:
    """A factory run's change, with its `runs/` (374 R13: a wait row goes only into one), on a
    host whose base branch sets `[machine] slots`."""
    root = _change(tmp_path)
    _on_main(root, f"[machine]\nslots = {slots}\n")
    (root / ".sdlc" / "work" / NAME / "runs").mkdir()
    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    return root


DISAGREEING = "Both kept changes are in the code.\n\nVERDICT: CHANGES\n\nVERDICT: PASS\n"


def _agent_task(root: Path, monkeypatch, task: str) -> tuple[str, str | None]:
    """Ready the change for `task`'s session: a build; a landing's review, its prompt a stand-in;
    or the mend of a code review whose verdicts disagree. Its task and role."""
    folder = root / ".sdlc" / "work" / NAME
    if task == "land-review":
        _build_report(root, 1)
        (folder / "reviews" / "land-1").mkdir(parents=True)
        target = folder / "reviews" / "land-1" / "code.md"
        monkeypatch.setattr(factory, "_task", lambda *a, **k: ("Review it.", target, False))
        return task, "code"
    if task == "mend":
        _round(root, 1)
        (folder / "reviews" / "round-1" / "code.md").write_text(DISAGREEING, encoding="utf-8")
        (folder / "runs" / "reviewer-code.sessions").write_text("s-code\n", encoding="utf-8")
        return task, "code"
    return task, None


def _spy(records: list, name: str, real):
    """`real`, noting `name` in `records` at each call."""

    def spy(*a):
        records.append(name)
        return real(*a)

    return spy


@pytest.mark.parametrize("task", ["build", "land-review", "mend"])
def test_an_agent_past_the_wait_leaves_the_folder_as_it_was(tmp_path, capsys, monkeypatch, task):
    """R4, R8: with the pool full, no session starts; past the wait the agent reports a problem
    naming the machine's slots and leaves the change's folder as it found it: no sessions line, no
    landing or mend record, no cost row. Once the pool is free, the session runs and its record
    is made."""
    root = _agent_change(tmp_path, monkeypatch)
    folder = root / ".sdlc" / "work" / NAME
    task, role = _agent_task(root, monkeypatch, task)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    ran, records = [], []
    monkeypatch.setattr(
        factory, "_claude", lambda argv, cwd: ran.append(argv) or (0, [BUILT], None, None)
    )
    for name in ("_record_land", "_record_mend"):
        monkeypatch.setattr(factory, name, _spy(records, name, getattr(factory, name)))
    before = _files(folder)
    with ExitStack() as stack:
        _hold_all(stack, root, 4)
        code, out = _run(capsys, factory.cmd_agent, root, "008", task, role, None)
    assert code == 1 and "the machine's slots" in out["problem"], out
    assert not ran and not records
    [row] = _but_the_wait(folder, before)
    assert row["step"] == "agent" and row["took"] is False, row
    _run(capsys, factory.cmd_agent, root, "008", task, role, None)
    assert ran and records == {"build": [], "land-review": ["_record_land"],
                               "mend": ["_record_mend"]}[task]  # fmt: skip


def test_an_agent_past_a_memory_wait_names_the_memory(tmp_path, capsys, monkeypatch) -> None:
    """R8, R10: an agent whose slots were free but memory short reports a problem naming the
    memory, and runs no session."""
    root = _agent_change(tmp_path, monkeypatch)
    folder = root / ".sdlc" / "work" / NAME
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: True)
    ran = []
    monkeypatch.setattr(
        factory, "_claude", lambda argv, cwd: ran.append(argv) or (0, [BUILT], None, None)
    )
    before = _files(folder)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 1 and "memory" in out["problem"], out
    assert "slots" not in out["problem"] and not ran
    [row] = _but_the_wait(folder, before)
    assert row["memory"] > 0 and row["pool"] == 0 and row["took"] is False, row


IDEA = "2026-12-04-34"


def _entry(tmp_path: Path, monkeypatch, which: str, slots: int = 6) -> tuple[Path, list, Path]:
    """A host ready for one of the agent sessions run outside a change: autopilot's planner, in a
    live run's report folder, or the spec-writer on a seed's draft. The host, what each session
    was told of its share, and the folder the session writes in."""
    root = _agent_change(tmp_path, monkeypatch, slots)
    told: list = []
    monkeypatch.setattr(factory, "_claude", _claude_told(told))
    if which == "autopilot":
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        (_common(root) / factory.run_records.AUTOPILOT_STATE).write_text(
            '{"id": "run-1"}', encoding="utf-8"
        )
        folder = root / factory.run_records.REPORTS / "autopilot" / "run-1"
        (folder / "briefs").mkdir(parents=True)
        (folder / "briefs" / "wave.md").write_text("Plan a wave.\n", encoding="utf-8")
    else:
        folder = factory.seed_folder(root, IDEA)
        folder.mkdir(parents=True)
        draft = ("---\nid: NNN\nslug: keep-drafts\ntier: 2\nstage: plan\ndepends_on:\n"
                 f"serves: none\norigin: self\nidea: {IDEA}\n---\n\n# NNN — Keep drafts\n\n"
                 "## Problem\n\nThey vanish.\n\n## Outcome\n\n- They don't.\n")  # fmt: skip
        (folder / "intent.md").write_text(draft, encoding="utf-8")
    return root, told, folder


ENTRIES = {
    "autopilot": lambda root: factory.cmd_autopilot_agent(root, "wave", None),
    "seed": lambda root: factory.cmd_seed_spec(root, IDEA, None, False),
}


@pytest.mark.parametrize("which", list(ENTRIES))
def test_sessions_outside_a_change_wait_for_their_weight(tmp_path, capsys, monkeypatch, which):
    """R4, R8: autopilot's planner and a seed's spec-writer take an agent's weight too: with the
    pool full, no session starts and nothing is written, the problem naming the machine's slots;
    once the pool is free the session runs."""
    root, told, folder = _entry(tmp_path, monkeypatch, which)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    before = _files(folder)
    with ExitStack() as stack:
        _hold_all(stack, root, 6)
        code, out = _run(capsys, ENTRIES[which], root)
    assert code == 1 and "the machine's slots" in out["problem"], out
    assert not told and _files(folder) == before
    ENTRIES[which](root)
    capsys.readouterr()
    assert told


@pytest.mark.parametrize("which", list(ENTRIES))
def test_sessions_outside_a_change_are_told_their_share(tmp_path, capsys, monkeypatch, which):
    """R11: autopilot's planner and a seed's spec-writer are told an agent's share: 3 on 18
    cores in a pool of 6."""
    root, told, _ = _entry(tmp_path, monkeypatch, which)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    ENTRIES[which](root)
    capsys.readouterr()
    assert told == ["3"]


UI = '[ui]\nserve = "serve"\nshoot = "shoot {url} {out}"\npaths = ["web/"]\n'


def test_a_ui_review_holds_two_slots_before_its_screenshots(tmp_path, capsys, monkeypatch) -> None:
    """R4: a UI reviewer's hold weighs 2 and is taken before its screenshots: with one slot of
    the agents' room free it shoots nothing; once two are, it shoots while holding 2."""
    root = _change(tmp_path)
    _on_main(root, f"[machine]\nslots = 4\n\n{UI}")
    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    _touch(root, "web/page.html")
    _build_report(root, 1)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    shot = []

    def shots(root, folder, label, ui, role):
        shot.append(factory.AGENT_HOLD["weight"])
        return [], {"problem": None}

    monkeypatch.setattr(factory, "shots", shots)
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [BUILT], None, None))
    # A pool of 4: the gate weighs 3, the agents' room is slots 2 and 3; one of them held.
    with factory.machine_pool.machine_slots(
        root, factory.machine_pool.machine_of(4), "001-agent", "agent"
    ):
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
        assert code == 1 and "the machine's slots" in out["problem"], out
        assert not shot
    _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
    assert shot == [2]


def test_an_agents_wait_is_not_in_its_time(tmp_path, capsys, monkeypatch) -> None:
    """R9: an agent's cost row starts its clock once its hold is taken, never while it waited."""
    root = _agent_change(tmp_path, monkeypatch)
    folder = root / ".sdlc" / "work" / NAME
    taken = []
    real = factory.machine_pool.machine_slots

    @contextmanager
    def slots(*a, **k):
        with real(*a, **k) as got:
            taken.append(factory._utc_now())
            yield got

    def session(argv, cwd):
        return 0, [BUILT], None, {"cost": 0.1, "turns": 1, "tokens": {}}

    monkeypatch.setattr(factory.machine_pool, "machine_slots", slots)
    monkeypatch.setattr(factory, "_claude", session)
    monkeypatch.setattr(factory, "_utc_now", _ticking(factory._utc_now))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and taken, out
    rows = factory.cost_rows(folder)
    assert rows and rows[-1]["started"] >= taken[0], (rows, taken)


def _ticking(real):
    """`_utc_now()` a second later at each call, so an order of stamps can be read."""
    calls = []

    def now() -> str:
        calls.append(1)
        when = datetime.strptime(real(), "%Y-%m-%dT%H:%M:%SZ") + timedelta(seconds=len(calls))
        return when.strftime("%Y-%m-%dT%H:%M:%SZ")

    return now


def test_a_check_inside_an_agent_counts_the_agents_hold(tmp_path, capfd, monkeypatch) -> None:
    """R7: a `check` started with `SDLC_MACHINE_HELD` waits only for the gate's weight less what
    its agent holds; without it, the whole gate's weight."""
    root = _agent_change(tmp_path, monkeypatch)
    _gate_config(root, "echo checked")
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    machine = factory.machine_pool.machine_of(4)
    # A pool of 4: the gate weighs 3 on slots 0 to 2, the agents' room is 2 and 3, both held.
    with ExitStack() as stack:
        for n in range(2):
            stack.enter_context(
                factory.machine_pool.machine_slots(root, machine, f"00{n}-agent", "agent")
            )
        monkeypatch.delenv(factory.MACHINE_HELD, raising=False)
        assert factory.cmd_check(root, "008") == 1
        assert "no 3 gate slots came free" in capfd.readouterr().err
        monkeypatch.setenv(factory.MACHINE_HELD, "1")
        assert factory.cmd_check(root, "008") == 0
        assert "checked" in capfd.readouterr().out


def test_a_check_inside_an_agent_starts_past_a_gate_that_cannot(tmp_path, capfd, monkeypatch):
    """R6, R7: a `check` with `SDLC_MACHINE_HELD` set starts on what is free though a gate waits
    ahead of it in line, whose whole weight can't fit while the agents hold their room; without
    a plan made as for a check outside an agent's session, the same check waits behind it."""
    root = _agent_change(tmp_path, monkeypatch)
    _gate_config(root, "echo checked")
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    machine = factory.machine_pool.machine_of(4)
    where = _common(root)
    # A pool of 4: the gate weighs 3, the agents' room is slots 2 and 3, both held; a landing's
    # gate waits ahead at `land`, for 3 slots with 2 free.
    with ExitStack() as stack:
        for n in range(2):
            stack.enter_context(
                factory.machine_pool.machine_slots(root, machine, f"00{n}-agent", "agent")
            )
        token, fd = factory.machine_pool._take_ticket(where, "007-landing", "land", 0, "gate", 3)
        stack.callback(factory.machine_pool._drop_ticket, where, token, fd)
        monkeypatch.setenv(factory.MACHINE_HELD, "1")
        assert factory.cmd_check(root, "008") == 0
        assert "checked" in capfd.readouterr().out
        # The same check, its plan made as one outside an agent's makes it, waits behind the gate,
        # on code edited since (656: code already passed runs nothing).
        (root / "README.md").write_text("edited\n", encoding="utf-8")
        monkeypatch.setattr(
            factory.machine_pool, "_take_place", _not_strict(factory.machine_pool._take_place)
        )
        assert factory.cmd_check(root, "008") == 1
        assert "no 2 gate slots came free" in capfd.readouterr().err


def _not_strict(real):
    """`_take_place()` as a check outside any agent asks it, whatever it is told."""

    def place(fds, queue, mine, slots, strict):
        return real(fds, queue, mine, slots, False)

    return place


def test_the_acceptance_checks_are_told_their_share(tmp_path, monkeypatch) -> None:
    """R11: the real `_sdlc()` sets `SDLC_CPUS` to the share it is given, over any value set."""
    monkeypatch.setenv("SDLC_CPUS", "77")
    seen = []

    def run(argv, *a, **k):
        seen.append(k["env"].get("SDLC_CPUS"))
        return subprocess.CompletedProcess(argv, 0, "{}", "")

    monkeypatch.setattr(factory.subprocess, "run", run)
    factory._sdlc(["accept", "008"], tmp_path, cpus=12)
    factory._sdlc(["config"], tmp_path)
    assert seen == ["12", "77"]


class _Asked(Exception):
    pass


LEVELS = {"accept": ("accept", "land"), "precheck": ("accept", "normal"),
          "build": ("agent", "normal"), "land-review": ("agent", "land")}  # fmt: skip


@pytest.mark.parametrize("step", list(LEVELS))
def test_each_heavy_step_asks_its_level(tmp_path, monkeypatch, step) -> None:
    """R4: an `accept` and a landing's agent queue at `land`; a `precheck` and a build round's
    agent at `normal`."""
    if step in ("accept", "precheck"):
        root, _, _ = _step_change(tmp_path, monkeypatch, step)
        run = STEPS[step]
    else:
        root = _agent_change(tmp_path, monkeypatch)
        task, role = _agent_task(root, monkeypatch, step)

        def run(root):
            return factory.cmd_agent(root, "008", task, role, None)

    asked = []

    def slot(root, machine, change, kind="gate", level="normal", held=0, **_):
        asked.append((kind, level))
        raise _Asked

    monkeypatch.setattr(factory.machine_pool, "machine_slots", slot)
    with pytest.raises(_Asked):
        run(root)
    assert asked == [LEVELS[step]]


def test_no_host_command_sees_the_agents_hold(tmp_path, monkeypatch) -> None:
    """R7: the agent's session is told the weight it holds; `child_env()`, every host command's
    environment, never carries it, even when this process has it."""
    root = _agent_change(tmp_path, monkeypatch)
    monkeypatch.setenv(factory.MACHINE_HELD, "2")
    assert factory.MACHINE_HELD not in factory.child_env()
    assert factory.MACHINE_HELD not in factory.child_env(3)
    name = factory.MACHINE_HELD
    done = factory._run_check(tmp_path, f'printf %s "${{{name}-unset}}"', True, 1)
    assert done.stdout == "unset", done
    seen, real = [], factory.subprocess.run

    def run(argv, *a, **k):
        if argv[0] != "claude":
            return real(argv, *a, **k)
        seen.append(k.get("env"))
        return subprocess.CompletedProcess(argv, 0, "", "")

    monkeypatch.setattr(factory.subprocess, "run", run)
    with factory.agent_hold(root, factory.machine_pool.machine_of(4), NAME, "ui-agent"):
        factory._claude(["claude"], root)
    assert seen[-1][factory.MACHINE_HELD] == "2"


# ---------------------------------------------------------------- each kind (R4, R8, R9, R11)

CHECKS = "# Checks\n\n## It holds\n\nWhy.\n\n```sh\ntrue\n```\n"
PASSED = {"passed": True, "checks": [{"name": "It holds", "exit": 0, "passed": True}]}


def _stage(folder: Path, stage: str) -> None:
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8")
    now = next(ln for ln in text.splitlines() if ln.startswith("stage: "))
    intent.write_text(text.replace(now, f"stage: {stage}", 1), encoding="utf-8")


def _step_change(tmp_path: Path, monkeypatch, kind: str, slots: int = 6) -> tuple[Path, list, Path]:
    """A change ready for a step of `kind`, its pool `slots`; what each run of its session or
    `sdlc.py accept` told it of its share (`SDLC_CPUS`), one item a run; and the file its check
    or build command adds what it was told to."""
    root = _agent_change(tmp_path, monkeypatch, slots)
    folder = root / ".sdlc" / "work" / NAME
    told: list = []
    seen = tmp_path / "cpus"
    write = f'printf %s "$SDLC_CPUS" >> "{seen.as_posix()}"; printf " " >> "{seen.as_posix()}"'
    _gate_config(root, write, f"build = {json.dumps(write)}\n")
    if kind != "agent":
        _build_report(root, 1)
        (folder / "reviews" / "land-1").mkdir(parents=True)
    if kind in ("accept", "precheck"):
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        (folder / "decision.md").write_text("DECISION: READY\n\nIt holds.\n", encoding="utf-8")
    _stage(folder, "test" if kind == "accept" else "build")

    def sdlc(args, cwd, *, pinned=False, cpus=None, timeout=None):
        if args[0] == "preflight":
            return 0, {"checks": {"checks": [{"name": "It holds", "command": "true"}]}}, ""
        if args[0] == "checks":  # what the checks may take (529 R14), read before they run
            return 0, {"checks": [{"name": "It holds", "command": "true", "timeout": 300}]}, ""
        told.append(str(cpus))
        return 0, dict(PASSED), ""

    monkeypatch.setattr(factory, "_sdlc", sdlc)
    monkeypatch.setattr(factory, "_claude", _claude_told(told))
    return root, told, seen


def _claude_told(told: list):
    """A stand-in for `_claude()` that notes the share the real one would give its session."""

    def session(argv, cwd):
        slots = factory.load_config(cwd)[0]["machine"]["slots"]
        told.append(
            str(factory.machine_pool.machine_share(factory.AGENT_HOLD["weight"] or 1, slots))
        )
        return 0, [BUILT], None, None

    return session


STEPS = {
    "gate": lambda root: factory.cmd_gate(root, "008"),
    "land": lambda root: factory.cmd_gate(root, "008", True),
    "land-build": lambda root: factory.cmd_gate(root, "008", True, build=True),
    "check": lambda root: factory.cmd_check(root, "008"),
    "accept": lambda root: factory.cmd_accept(root, "008"),
    "precheck": lambda root: factory.landing.cmd_precheck(root, "008"),
    "agent": lambda root: factory.cmd_agent(root, "008", "build", None, None),
}


def _ran(told: list, seen: Path) -> list[str]:
    """Every share a step was told: from the stand-ins, or from its command's file."""
    return told + (seen.read_text(encoding="utf-8").split() if seen.is_file() else [])


@pytest.mark.parametrize("kind", list(STEPS))
def test_each_kind_of_step_waits_for_its_weight(tmp_path, capfd, monkeypatch, kind) -> None:
    """R4, R8: with the pool full, no step starts its command, session or checks; past the wait
    it runs nothing and fails or refuses, as its kind does; once the pool is free it runs."""
    root, told, seen = _step_change(tmp_path, monkeypatch, kind)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    with ExitStack() as stack:
        _hold_all(stack, root, 6)
        assert STEPS[kind](root) == 1
        assert _ran(told, seen) == [], "it started on a full pool"
    capfd.readouterr()
    STEPS[kind](root)
    assert _ran(told, seen), capfd.readouterr()


# A pool of 6 on 18 cores: a gate and an accept weigh 4 of it (12 cores), an agent 1 (3 cores).
SHARES = {"gate": "12", "land": "12", "land-build": "12", "check": "12", "accept": "12",
          "precheck": "12", "agent": "3"}  # fmt: skip


@pytest.mark.parametrize("kind", list(STEPS))
def test_each_step_is_told_its_share(tmp_path, capfd, monkeypatch, kind) -> None:
    """R11: each step's `SDLC_CPUS` is the usable cores times its weight over the pool, over any
    value already set."""
    root, told, seen = _step_change(tmp_path, monkeypatch, kind)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    monkeypatch.setenv("SDLC_CPUS", "77")
    STEPS[kind](root)
    assert _ran(told, seen) == [SHARES[kind]], capfd.readouterr()


def test_the_agents_session_is_told_its_share(tmp_path, monkeypatch) -> None:
    """R11: the real `_claude()` sets `SDLC_CPUS` from the weight its hold took: 3 for an agent
    and 6 for a UI reviewer, on 18 cores in a pool of 6."""
    root = _agent_change(tmp_path, monkeypatch, 6)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    monkeypatch.setenv("SDLC_CPUS", "77")
    seen, real = [], factory.subprocess.run

    def run(argv, *a, **k):
        if argv[0] != "claude":
            return real(argv, *a, **k)
        seen.append(k["env"]["SDLC_CPUS"])
        return subprocess.CompletedProcess(argv, 0, "", "")

    monkeypatch.setattr(factory.subprocess, "run", run)
    for kind in ("agent", "ui-agent"):
        with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME, kind):
            factory._claude(["claude"], root)
    assert seen == ["3", "6"]


def test_an_accept_past_the_wait_records_nothing(tmp_path, capfd, monkeypatch) -> None:
    """R8: `accept` and `precheck` past the wait refuse, with no attempt, landing step or ready
    wait recorded."""
    for kind in ("accept", "precheck"):
        root, told, seen = _step_change(tmp_path / kind, monkeypatch, kind)
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
        before = _files(folder)
        with ExitStack() as stack:
            _hold_all(stack, root, 6)
            capfd.readouterr()
            assert STEPS[kind](root) == 1
        out = json.loads(capfd.readouterr().out)
        assert "no attempt was recorded" in out["refusals"][0], out
        assert not told
        [row] = _but_the_wait(folder, before)
        assert row["step"] == kind and row["took"] is False, row


def test_a_prechecks_wait_is_not_in_its_ready_wait(tmp_path, capfd, monkeypatch) -> None:
    """R9: the ready wait `precheck` records starts once its hold is taken."""
    root, _, _ = _step_change(tmp_path, monkeypatch, "precheck")
    folder = root / ".sdlc" / "work" / NAME
    taken = []
    real = factory.machine_pool.machine_slots

    @contextmanager
    def slots(*a, **k):
        with real(*a, **k) as got:
            taken.append(factory._utc_now())
            yield got

    monkeypatch.setattr(factory.machine_pool, "machine_slots", slots)
    monkeypatch.setattr(factory, "_utc_now", _ticking(factory._utc_now))
    assert factory.landing.cmd_precheck(root, "008") == 0, capfd.readouterr()
    [row] = [
        json.loads(line)
        for line in (folder / factory.run_records.READY_WAITS).read_text().splitlines()
    ]
    assert row["since"] >= taken[0], (row, taken)


# ---------------------------------------------------------------- R12: the agents' words

AGENTS = ROOT / "plugins" / "factory" / "agents"
SHARE_WORDS = "`SDLC_CPUS`"
CHECK_WORDS = "the `check` command your prompt names"


def _runs_commands(path: Path) -> bool:
    """Whether an agent's frontmatter gives it `Bash`."""
    front = path.read_text(encoding="utf-8").split("---", 2)[1]
    tools = next((ln for ln in front.splitlines() if ln.startswith("tools:")), "")
    return "Bash" in [t.strip() for t in tools[len("tools:") :].split(",")]


@pytest.mark.portable
def test_agents_that_run_commands_are_asked_to_keep_their_share() -> None:
    """R12: every agent with `Bash` is asked in plain words to keep what it runs within
    `SDLC_CPUS` and to run the whole check only through its prompt's `check` command; none is
    handed a test runner's flag for it."""
    runners = [p for p in sorted(AGENTS.glob("*.md")) if _runs_commands(p)]
    assert {p.stem for p in runners} >= {"builder", "resolver", "reviewer-behaviour"}, runners
    for path in runners:
        text = " ".join(path.read_text(encoding="utf-8").split())
        assert SHARE_WORDS in text and CHECK_WORDS in text, path.name
    for path in AGENTS.glob("*.md"):
        assert '-n "${SDLC_CPUS' not in path.read_text(encoding="utf-8"), path.name


# ---------------------------------------------------------------- 359: what a step publishes

RECORDS = _load("run_records_machine", ROOT / "scripts" / "run_records.py")


def _holds(root: Path) -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8"))
            for p in sorted(_common(root).glob(factory.run_records.HOLD_GLOB))]  # fmt: skip


def test_a_step_holding_slots_says_so_and_clears_it(tmp_path) -> None:
    """359 R4: while a step holds its slots it keeps a hold in the git common dir (its change,
    kind, step, weight, slots and since) whose lock is held; the hold goes however the step
    ends."""
    root = _repo(tmp_path)
    machine = factory.machine_pool.machine_of(10)
    with factory.machine_pool.machine_slots(root, machine, "008-x", "ui-agent", step="agent") as (
        slot,
        _,
    ):
        [hold] = _holds(root)
        assert hold["change"] == "008-x" and hold["kind"] == "agent" and hold["step"] == "agent"
        assert hold["weight"] == 2 and len(hold["slots"]) == 2 and slot in hold["slots"]
        assert isinstance(hold["since"], int | float)
        [lock] = _common(root).glob("sdlc-factory-gate-hold-*.lock")
        assert factory._ticket_alive(lock), "the hold's lock isn't held"
    assert not list(_common(root).glob("sdlc-factory-gate-hold-*"))
    with (
        pytest.raises(RuntimeError),
        factory.machine_pool.machine_slots(root, machine, "008-x", "gate"),
    ):
        assert _holds(root)[0]["step"] == "gate", "a hold's step defaults to its kind"
        raise RuntimeError("the step failed")
    assert not list(_common(root).glob("sdlc-factory-gate-hold-*"))


def _dead_hold(root: Path) -> list[Path]:
    common = _common(root)
    paths = [
        common / factory.run_records.HOLD_NAME.format("1-dead"),
        common / factory.run_records.HOLD_LOCK.format("1-dead"),
    ]
    paths[0].write_text(json.dumps({"change": "009-gone", "kind": "gate", "step": "gate",
                                    "weight": 3, "slots": [0, 1, 2], "since": 1.0}))  # fmt: skip
    paths[1].write_text("")
    return paths


def test_a_dead_hold_is_cleared_by_the_factory_alone(tmp_path) -> None:
    """359 R4: a hold whose lock no process holds is a step gone; the next step to hold slots
    removes it, json first."""
    root = _repo(tmp_path)
    dead = _dead_hold(root)
    with factory.machine_pool.machine_slots(
        root, factory.machine_pool.machine_of(4), "008-x", "agent"
    ):
        assert [h["change"] for h in _holds(root)] == ["008-x"]
    assert not any(p.exists() for p in dead)


@pytest.mark.parametrize(("raw", "kept"), [(None, None), (False, False), (True, True)])
def test_each_memory_reading_is_kept_for_the_board(tmp_path, monkeypatch, raw, kept) -> None:
    """359 R5: each memory reading `machine_slots()` makes is kept in `MACHINE_READING`: the
    pressure (`null` for no reading) and when, as a UTC stamp."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.2)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: raw)
    try:
        with factory.machine_pool.machine_slots(
            root, factory.machine_pool.machine_of(4), "008-x", "agent"
        ):
            pass
    except factory.MemoryWaitExpired:
        assert raw is True
    data = json.loads(
        (_common(root) / factory.run_records.MACHINE_READING).read_text(encoding="utf-8")
    )
    assert data["pressure"] is kept
    datetime.strptime(data["at"], "%Y-%m-%dT%H:%M:%SZ")


def _kept(root: Path) -> dict:
    return json.loads(
        (_common(root) / factory.run_records.MACHINE_READING).read_text(encoding="utf-8")
    )


@pytest.mark.parametrize("stalled", [False, True])
def test_a_memory_reading_carries_the_cpu_reading_it_entered_on(
    tmp_path, monkeypatch, stalled
) -> None:
    """449: a step admitted by measured fit keeps, beside the memory reading's `pressure` and
    `at`, the CPU reading it entered on: the 1-minute load, the usable cores and whether PSI said
    stalled, as it read them, with no CPU read of its own."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: False)
    _seed(root, "gate", "normal", 2.0)
    read = _readings(monkeypatch, {"load": 1.5, "stalled": stalled})
    with factory.machine_pool.machine_slots(root, machine, "008-x", "gate"):
        assert _mine(root, "008-x")["admitted"] == "fit"
    kept = _kept(root)
    assert {k: kept[k] for k in ("pressure", "load", "cores", "stalled")} == {
        "pressure": False, "load": 1.5, "cores": 10, "stalled": stalled}  # fmt: skip
    assert len(read) == 2, "its entry's reading and its start's, and none for the record"


def test_a_memory_reading_carries_the_cpu_reading_a_wait_decided_on(tmp_path, monkeypatch) -> None:
    """449: a step waiting for cores keeps, with each memory reading, the CPU reading its last
    poll decided on, so the figure it waited on is the one shown."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: False)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, 3.0, 11.7, 11.7, 3.0)
    with (
        _declared(root, {"1-other": _held_by("009-y", 4.0, "agent")}),
        factory.machine_pool.machine_slots(root, machine, "008-x", "gate") as (_, waited),
    ):
        pass
    assert waited > 0, "it waited for cores"
    assert _kept(root)["load"] == 11.7, _kept(root)


@pytest.mark.parametrize("case", ["no history", "no reading", "raises", "nan"])
def test_a_memory_reading_with_no_cpu_reading_holds_no_cpu_figures(
    tmp_path, monkeypatch, case
) -> None:
    """449: with no CPU reading (a step admitted by its fixed weight, which reads none past its
    entry; none given; one that fails; one that won't read), the kept reading holds `pressure`
    and `at` alone, never a stand-in figure."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: False)
    if case != "no history":
        _seed(root, "gate", "normal", 2.0)
    value = {"no reading": None, "raises": OSError("no load average")}.get(case)
    read = _readings(monkeypatch, {"load": float("nan"), "stalled": False} if case == "nan"
                     else 9.0 if case == "no history" else value)  # fmt: skip
    with factory.machine_pool.machine_slots(root, machine, "008-x", "gate"):
        assert _mine(root, "008-x")["admitted"] == "weight"
    assert set(_kept(root)) == {"pressure", "at"}, _kept(root)
    assert len(read) == (0 if case == "no history" else 1), read


def _rows(folder: Path) -> list[dict]:
    path = folder / factory.run_records.MACHINE_WAITS
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]


# How long `_busy_for()` holds the pool when no step says it waits, in seconds: a bound on a
# fault, never a pause, since a step that waits says so once past the grace.
BUSY_WITHIN = 30


def _waits_said(root: Path) -> bool:
    """Whether a ticket in the pool says why its step waits, which it does once past the grace."""
    for path in _common(root).glob(factory.run_records.TICKET_GLOB):
        try:
            if "cause" in json.loads(path.read_text(encoding="utf-8")):
                return True
        except (OSError, ValueError):
            continue
    return False


@contextmanager
def _busy_for(root: Path, slots: int):
    """Hold every slot of the pool from this process until a step waiting on it says why, past
    the grace, never on a clock started before the step asks (670 R15); past `BUSY_WITHIN`
    anyway."""
    stack, stop = ExitStack(), threading.Event()
    _hold_all(stack, root, slots)

    def watch() -> None:
        until = time.monotonic() + BUSY_WITHIN
        while not stop.wait(0.02) and time.monotonic() < until:
            if _waits_said(root):
                break
        stack.close()

    watcher = threading.Thread(target=watch, daemon=True)
    watcher.start()
    try:
        yield
    finally:
        stop.set()
        watcher.join()
        stack.close()


WAIT_STEPS = {"gate": "gate", "check": "check", "accept": "accept", "precheck": "precheck",
              "agent": "agent"}  # fmt: skip


@pytest.mark.parametrize("kind", list(WAIT_STEPS))
def test_each_heavy_step_records_its_wait(tmp_path, monkeypatch, kind) -> None:
    """359 R10: a step that waited past the grace appends one row to its change's
    `runs/machine-waits.jsonl`: its step and kind, since and until, the seconds under each cause,
    and that it took its slots."""
    root, _, _ = _step_change(tmp_path, monkeypatch, kind)
    folder = root / ".sdlc" / "work" / NAME
    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    # The pool is let go once the step says why it waits, past the grace, never on a clock: a
    # step slow to reach its slots on a busy machine still waits (670 R15).
    with _busy_for(root, 6):
        STEPS[kind](root)
    [row] = _rows(folder)
    assert row["step"] == WAIT_STEPS[kind] and row["took"] is True, row
    kinds = {"agent": "agent", "accept": "accept", "precheck": "accept"}
    assert row["kind"] == kinds.get(kind, "gate"), row
    assert row["pool"] >= 0.2 and row["memory"] == 0, row
    since = datetime.strptime(row["since"], "%Y-%m-%dT%H:%M:%SZ")
    assert since <= datetime.strptime(row["until"], "%Y-%m-%dT%H:%M:%SZ")


def test_a_step_that_never_waited_records_nothing(tmp_path, monkeypatch) -> None:
    """359 R10: a step that took its slots at once writes no row; a step with no change folder
    (a seed's or autopilot's own session) writes none even when it waited."""
    root, _, _ = _step_change(tmp_path, monkeypatch, "check")
    folder = root / ".sdlc" / "work" / NAME
    STEPS["check"](root)
    assert not (folder / factory.run_records.MACHINE_WAITS).exists()
    machine = factory.machine_pool.machine_of(6)
    with _busy_for(root, 6), factory.machine_pool.machine_slots(
        root, machine, "seed-1", "agent", step="agent"
    ) as (_, waited):  # fmt: skip
        assert waited > 0
    assert not list(root.rglob("machine-waits.jsonl"))


def test_an_expired_wait_is_recorded(tmp_path, monkeypatch) -> None:
    """359 R10: a wait that ran out is recorded too, `took: false`, and the step still fails as
    before."""
    root, _, _ = _step_change(tmp_path, monkeypatch, "check")
    folder = root / ".sdlc" / "work" / NAME
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    with ExitStack() as stack:
        _hold_all(stack, root, 6)
        assert STEPS["check"](root) == 1
    [row] = _rows(folder)
    assert row["took"] is False and row["step"] == "check" and row["pool"] >= 0.2, row


def test_machine_wait_rows_read_old_and_odd_shapes() -> None:
    """359 R11: `machine_waits()` reads each row; one with neither `pool` nor `memory` is its
    whole span `unknown`; one without both times, or out of order, is passed over; it never
    raises. `machine_spans()` lays each row's span out by cause."""
    rows = "\n".join([
        json.dumps({"step": "gate", "kind": "gate", "since": "2026-12-13T10:00:00Z",
                    "until": "2026-12-13T10:01:40Z", "pool": 60, "memory": 40, "took": True}),
        json.dumps({"step": "agent", "since": "2026-12-13T11:00:00Z",
                    "until": "2026-12-13T11:00:30Z"}),
        json.dumps({"step": "gate", "since": "2026-12-13T12:00:00Z"}),
        json.dumps({"step": "gate", "since": "2026-12-13T12:00:10Z",
                    "until": "2026-12-13T12:00:00Z", "pool": 3}),
        json.dumps({"step": 7, "kind": None, "since": "2026-12-13T13:00:00Z",
                    "until": "2026-12-13T13:00:10Z", "pool": "x", "memory": -4, "took": "y"}),
        "not json", "[1]", "",
    ])  # fmt: skip
    found = RECORDS.machine_waits(rows)
    assert [(r["step"], r["pool"], r["memory"], r["unknown"]) for r in found] == [
        ("gate", 60.0, 40.0, 0.0),
        ("agent", 0.0, 0.0, 30.0),
        ("unknown", 0.0, 0.0, 10.0),
    ]
    assert found[0]["took"] is True and found[1]["took"] is None and found[0]["kind"] == "gate"
    spans = RECORDS.machine_spans(found)
    at = datetime(2026, 12, 13, 10, tzinfo=spans["pool"][0][0].tzinfo)
    assert spans["pool"] == [(at, at + timedelta(seconds=60))]
    assert spans["memory"] == [(at + timedelta(seconds=60), at + timedelta(seconds=100))]
    for text in ("", "{", "\x00"):
        assert RECORDS.machine_waits(text) == []


@pytest.mark.portable
def test_a_wait_row_written_mid_rebase_is_staged() -> None:
    """359 R10: a resolver's or builder's session during a landing's rebase may add a wait row; it
    is one of the records `resolve --continue` stages, as `LAND_TIMES` is, so the rebase never
    refuses on it."""
    assert factory.run_records.MACHINE_WAITS in factory.RESOLVE_RECORDS


def test_a_second_wait_adds_a_row_and_keeps_the_first(tmp_path, monkeypatch) -> None:
    """359 R10: each wait of a change's steps adds its own row; a later one never rewrites an
    earlier one."""
    root, _, _ = _step_change(tmp_path, monkeypatch, "check")
    folder = root / ".sdlc" / "work" / NAME
    with _busy_for(root, 6):
        STEPS["check"](root)
    first = (folder / factory.run_records.MACHINE_WAITS).read_text(encoding="utf-8")
    (root / "README.md").write_text("edited\n", encoding="utf-8")  # 656: or nothing runs
    with _busy_for(root, 6):
        STEPS["check"](root)
    text = (folder / factory.run_records.MACHINE_WAITS).read_text(encoding="utf-8")
    assert text.startswith(first) and len(_rows(folder)) == 2, text


# ---------------------------------------------------------------- 360: what a step used

# A child that burns a little CPU, so a step's `cpu` is never 0.
BURN = f'"{Path(sys.executable).as_posix()}" -c "sum(i * i for i in range(400000))"'


def _use_rows(folder: Path) -> list[dict]:
    path = folder / factory.run_records.MACHINE_USE
    if not path.is_file():
        return []
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]


def _burning_change(tmp_path: Path, monkeypatch, kind: str) -> Path:
    """`_step_change()`, its check and build commands, its agent's session and its `sdlc.py
    accept` each running `BURN` as a child of this process."""
    root, _, _ = _step_change(tmp_path, monkeypatch, kind)
    (root / ".sdlc" / "work" / NAME / "runs").mkdir(exist_ok=True)  # a factory run's
    _gate_config(root, BURN, f"build = {json.dumps(BURN)}\n")
    real_sdlc, real_claude = factory._sdlc, factory._claude

    def sdlc(args, cwd, **k):
        subprocess.run(factory._sh(BURN), check=True)
        return real_sdlc(args, cwd, **k)

    def claude(argv, cwd):
        subprocess.run(factory._sh(BURN), check=True)
        return real_claude(argv, cwd)

    monkeypatch.setattr(factory, "_sdlc", sdlc)
    monkeypatch.setattr(factory, "_claude", claude)
    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    return root


# The step each kind's row names, and the kind of weight it took.
USE_STEPS = {"gate": ("gate", "gate"), "land": ("gate", "gate"), "land-build": ("build", "gate"),
             "check": ("check", "gate"), "accept": ("accept", "accept"),
             "precheck": ("precheck", "accept"), "agent": ("agent", "agent")}  # fmt: skip


@pytest.mark.parametrize("kind", list(STEPS))
def test_each_step_kind_writes_one_use_row(tmp_path, capfd, monkeypatch, kind) -> None:
    """360 R1: each heavy step with a change folder adds one row to `runs/machine-use.jsonl`:
    its step and kind, level, since and until, the wall and CPU seconds of the block, the peak,
    its share, its weight, the weight its caller held and the pool."""
    root = _burning_change(tmp_path, monkeypatch, kind)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    STEPS[kind](root)
    capfd.readouterr()
    [row] = _use_rows(root / ".sdlc" / "work" / NAME)
    assert (row["step"], row["kind"]) == USE_STEPS[kind], row
    assert row["level"] == ("land" if kind in ("land", "land-build", "accept") else "normal")
    assert row["cpu"] > 0 and row["wall"] > 0, row
    assert row["share"] == int(SHARES[kind]) and row["pool"] == 6 and row["nested"] == 0, row
    assert row["weight"] == (1 if kind == "agent" else 4), row
    assert row["peak_kb"] is None or row["peak_kb"] > 0, row
    since = datetime.strptime(row["since"], "%Y-%m-%dT%H:%M:%SZ")
    assert since <= datetime.strptime(row["until"], "%Y-%m-%dT%H:%M:%SZ")


def test_a_check_inside_an_agent_names_what_its_caller_held(tmp_path, monkeypatch) -> None:
    """360 R1: a check run inside an agent's session takes the gate's weight less the agent's,
    and its row says both."""
    root = _burning_change(tmp_path, monkeypatch, "check")
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    monkeypatch.setenv(factory.MACHINE_HELD, "1")
    assert STEPS["check"](root) == 0
    [row] = _use_rows(root / ".sdlc" / "work" / NAME)
    assert (row["step"], row["weight"], row["nested"]) == ("check", 3, 1), row
    assert row["share"] == 12, "the share is the gate's whole weight's, as the check is told"


class _Usage:
    def __init__(self, cpu: float, maxrss: int) -> None:
        self.ru_utime, self.ru_stime, self.ru_maxrss = cpu * 0.75, cpu * 0.25, maxrss


def _fake_resource(monkeypatch, readings: list) -> None:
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
    `ru_maxrss` in KiB, from bytes on macOS, and null when the block didn't raise it."""
    root = _repo(tmp_path)
    record = tmp_path / "change"
    (record / "runs").mkdir(parents=True)
    monkeypatch.setattr(sys, "platform", platform)
    maxrss = 2 * 1024 * 1024
    _fake_resource(monkeypatch, [_Usage(10.0, 100), _Usage(13.5, maxrss),
                                 _Usage(20.0, maxrss), _Usage(21.0, maxrss)])  # fmt: skip
    machine = factory.machine_pool.machine_of(4)
    with factory.machine_pool.machine_slots(root, machine, "008-x", "gate", record=record):
        pass
    with factory.machine_pool.machine_slots(root, machine, "008-x", "gate", record=record):
        pass
    first, second = _use_rows(record)
    assert first["cpu"] == 3.5 and first["peak_kb"] == kb, first
    assert second["cpu"] == 1.0 and second["peak_kb"] is None, second


def test_a_failed_or_timed_out_step_is_measured(tmp_path, capfd, monkeypatch) -> None:
    """360 R3: a check that fails, one that runs past the timeout, and `check`'s early return on
    the timeout each still write their row."""
    root = _burning_change(tmp_path, monkeypatch, "check")
    folder = root / ".sdlc" / "work" / NAME
    _gate_config(root, f"{BURN}; exit 1")
    assert STEPS["check"](root) == 1
    STEPS["gate"](root)
    # The step's limit runs out as soon as its command has burnt its CPU, through the real kill
    # path, never after a fixed ceiling (670 R19).
    burnt, real = tmp_path / "burnt", factory._communicate_whole

    def once_burnt(proc, timeout):
        until = time.monotonic() + 30
        while not burnt.exists() and proc.poll() is None and time.monotonic() < until:
            time.sleep(0.02)
        return real(proc, 0.01)

    monkeypatch.setattr(factory, "_communicate_whole", once_burnt)
    _gate_config(root, f'{BURN}; touch "{burnt.as_posix()}"; sleep 5')
    assert STEPS["check"](root) == 1
    burnt.unlink()
    STEPS["gate"](root)
    capfd.readouterr()
    rows = _use_rows(folder)
    assert [r["step"] for r in rows] == ["check", "gate", "check", "gate"], rows
    assert all(r["cpu"] > 0 for r in rows), rows
    assert all(r["wall"] > 0 for r in rows[2:]), rows


def test_a_wait_that_runs_out_writes_no_use_row(tmp_path, monkeypatch) -> None:
    """360 R4: a step that never held its slots keeps its wait row and writes no use row."""
    root = _burning_change(tmp_path, monkeypatch, "check")
    folder = root / ".sdlc" / "work" / NAME
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    with ExitStack() as stack:
        _hold_all(stack, root, 6)
        assert STEPS["check"](root) == 1
    assert len(_rows(folder)) == 1 and not (folder / factory.run_records.MACHINE_USE).exists()


@pytest.mark.portable
def test_no_accounting_writes_no_row_and_the_step_runs(tmp_path, monkeypatch) -> None:
    """360 R5: with no `resource` module, as on Windows, measuring is None, no row is written
    and the block runs as it would; `resource` is never imported at the top of the script."""
    record = tmp_path / "change"
    (record / "runs").mkdir(parents=True)
    # The control: with an accounting (a stand-in, so it holds on Windows too), a row.
    _fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(2.0, 2)])
    with factory.machine_pool.machine_slots(
        tmp_path, factory.machine_pool.machine_of(4), "008-x", "agent", record=record
    ):
        pass
    assert (record / factory.run_records.MACHINE_USE).is_file(), "with the accounting, a row"
    (record / factory.run_records.MACHINE_USE).unlink()
    monkeypatch.setitem(sys.modules, "resource", None)
    assert factory.machine_pool._children_usage() is None
    ran = []
    with factory.machine_pool.machine_slots(
        tmp_path, factory.machine_pool.machine_of(4), "008-x", "agent", record=record
    ) as got:  # fmt: skip
        ran.append(got)
    assert ran and not (record / factory.run_records.MACHINE_USE).exists()


def test_a_use_row_never_makes_a_runs_folder(tmp_path, capfd, monkeypatch) -> None:
    """360 R1, D1: core reads a change's `runs/` as the mark of a factory run, so a `check` on a
    change with none (one built by hand) writes no row and leaves its folder as it was."""
    root = _burning_change(tmp_path, monkeypatch, "check")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").rmdir()
    before = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*"))
    assert STEPS["check"](root) == 0
    capfd.readouterr()
    assert sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*")) == before


def test_measuring_never_changes_a_step(tmp_path, capfd, monkeypatch) -> None:
    """360 R6: a row that can't be written, and an accounting that raises, change neither the
    step's exit, its gate record nor the slots it took and let go. The first half's patches are
    its own (`monkeypatch.context()`), never an `undo()`, which would take conftest's memory stub
    away too and let the second half wait on this machine's memory (458)."""
    with monkeypatch.context() as first:
        root = _burning_change(tmp_path, first, "gate")
        folder = root / ".sdlc" / "work" / NAME
        first.setattr(factory, "_record_write", _refusing(factory._record_write))
        assert STEPS["gate"](root) == 0
        record = folder / "build" / "round-1.gate.md"
        assert "Verdict: PASS" in record.read_text(encoding="utf-8")
        assert not (folder / factory.run_records.MACHINE_USE).exists()
        _every_slot_free(root, 6)
    assert factory.machine_pool.memory_pressure() is None, "the memory stub outlived the first half"
    root = _burning_change(tmp_path / "raising", monkeypatch, "check")
    _fake_resource(monkeypatch, [OSError("no accounting"), RuntimeError("odd")])
    assert STEPS["check"](root) == 0
    capfd.readouterr()
    assert not (root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_USE).exists()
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
    machine = factory.machine_pool.machine_of(4)
    held = 0 if pooled else machine["gate_weight"]
    with (
        pytest.raises(RuntimeError, match="the step failed"),
        factory.machine_pool.machine_slots(
            root, machine, "008-x", "gate", held=held, record=record
        ) as got,
    ):
        assert (got[0] is not None) is pooled
        raise RuntimeError("the step failed")
    [row] = _use_rows(record)
    assert (row["cpu"], row["weight"], row["nested"]) == (2.0, 3 if pooled else 0, held), row


def _refusing(real):
    """`_record_write()`, refusing the use record alone."""

    def write(path, text, append=False):
        if path.name == factory.run_records.MACHINE_USE.name:
            raise PermissionError(path)
        return real(path, text, append)

    return write


def test_a_landing_build_is_its_own_step(tmp_path, capfd, monkeypatch) -> None:
    """360 R7: `gate --land --build` names its rows `build`, its wait's and its use's; the
    retrospective names `build` right after `gate`."""
    root = _burning_change(tmp_path, monkeypatch, "land-build")
    folder = root / ".sdlc" / "work" / NAME
    with _busy_for(root, 6):
        STEPS["land-build"](root)
    capfd.readouterr()
    assert [r["step"] for r in _rows(folder)] == ["build"]
    assert [r["step"] for r in _use_rows(folder)] == ["build"]
    assert SDLC.retro.WAIT_STEPS[:2] == ("gate", "build")


@pytest.mark.portable
def test_resolve_records_hold_machine_use() -> None:
    """360 R8: a use row written mid-rebase is staged by `resolve --continue`."""
    assert factory.run_records.MACHINE_USE in factory.RESOLVE_RECORDS


# ---------------------------------------------------------------- 363: an agent's commands take
# its weight, not its session. A session `factory.py agent` starts is given
# `CLAUDE_CODE_SHELL_PREFIX`, naming a wrapper of its own that hands each script Claude Code runs
# to `command-run`, which holds one agent slot for a Bash call's life; where that can't be relied
# on, the session holds its weight for its whole life, as before.

STREAM = ROOT / "tests" / "fixtures" / "stream-bash-calls.jsonl"


def _pool(tmp_path: Path, monkeypatch, slots: int = 4, mode: str | None = None) -> Path:
    """A change on a host whose base branch sets `[machine] slots` (and `mode`, when given), with
    a `runs/` folder."""
    root = _change(tmp_path)
    top = f'mode = "{mode}"\n\n' if mode else ""
    _on_main(root, f"{top}[machine]\nslots = {slots}\n")
    (root / ".sdlc" / "work" / NAME / "runs").mkdir()
    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    return root


def _hold_slots(stack: ExitStack, root: Path, ks) -> list[int]:
    """Lock slots `ks` from this process, as steps elsewhere would; their descriptors."""
    fds = []
    for k in ks:
        fd = os.open(_common(root) / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
        stack.callback(os.close, fd)
        assert factory._try_lock(fd)
        fds.append(fd)
    return fds


def _tool(command: str, cwd_file: str = "/dev/null", redirect: bool = True) -> str:
    """`command` as Claude Code's Bash tool hands it to the shell prefix: `eval`'d, the shell's
    directory written after it; with no ` < /dev/null` for a command with a heredoc or a `<` of
    its own (`redirect` False, 374 R5)."""
    stdin = " < /dev/null" if redirect else ""
    return f"eval {shlex.quote(command)}{stdin} && pwd -P >| {cwd_file}"


def _command_run(root: Path, command: str, record: bool = True, log: Path | None = None) -> int:
    folder = root / ".sdlc" / "work" / NAME
    return factory.cmd_command_run(
        root, NAME, "normal", folder if record else None, _tool(command), log
    )


# ---------------------------------------------------------------- R5: command-run holds a slot


def test_a_command_holds_its_slot_while_it_runs(tmp_path, monkeypatch) -> None:
    """R5: while a Bash call's script runs, a hold for the change with step `command`, kind
    `agent`, weight 1 is in the pool, and the call is noted in the session's log; once it ends,
    no hold."""
    root = _pool(tmp_path, monkeypatch)
    seen, log = tmp_path / "seen.json", tmp_path / "log.txt"
    glob = shlex.quote(str(_common(root))) + "/" + factory.run_records.HOLD_GLOB
    assert _command_run(root, f"cat {glob} > {shlex.quote(str(seen))}", log=log) == 0
    held = json.loads(seen.read_text(encoding="utf-8"))
    assert (held["change"], held["kind"], held["step"], held["weight"]) == (
        NAME, "agent", "command", 1
    ), held  # fmt: skip
    assert _holds(root) == [] and len(log.read_text(encoding="utf-8").splitlines()) == 1


def test_a_held_command_keeps_the_agent_session_marker(tmp_path, monkeypatch) -> None:
    """378 R4: `child_env()` strips the agent-session marker, and `command-run` gives it back to
    the agent's own held command, so a `tell` run from an agent's Bash call is refused."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    seen = tmp_path / "seen.txt"
    marker = factory.AGENT_SESSION_ENV
    assert _command_run(root, f'printf %s "${marker}" > {shlex.quote(str(seen))}') == 0
    assert seen.read_text(encoding="utf-8") == "1"


@pytest.mark.parametrize("code", [0, 3])
def test_a_command_run_passes_its_exit_through(tmp_path, monkeypatch, code) -> None:
    """R5: `command-run` exits with the command's own exit code."""
    root = _pool(tmp_path, monkeypatch)
    assert _command_run(root, f"exit {code}") == code


def test_a_signalled_command_exits_128_and_the_signal(tmp_path, monkeypatch) -> None:
    """R5: a command killed by a signal exits `128 + n`, as a shell reports it."""
    root = _pool(tmp_path, monkeypatch)
    assert _command_run(root, "kill -TERM $$") == 128 + 15


def test_a_command_is_told_its_share(tmp_path, monkeypatch) -> None:
    """R5: the command's `SDLC_CPUS` is an agent's share, over any value set, and
    `SDLC_MACHINE_HELD` its weight, so a `check` it runs counts it."""
    root = _pool(tmp_path, monkeypatch, 6)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    monkeypatch.setenv("SDLC_CPUS", "77")
    out = tmp_path / "env.txt"
    told = f'printf "%s %s" "$SDLC_CPUS" "$SDLC_MACHINE_HELD" > {shlex.quote(str(out))}'
    assert _command_run(root, told) == 0
    assert out.read_text(encoding="utf-8") == "3 1"


def test_a_command_runs_where_it_is_started(tmp_path, monkeypatch) -> None:
    """R5: the script runs in `command-run`'s own working directory, the one Claude Code's shell
    is in, not the change's root."""
    root = _pool(tmp_path, monkeypatch)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    assert _command_run(root, "pwd > where.txt") == 0
    assert (elsewhere / "where.txt").read_text(encoding="utf-8").strip() == str(elsewhere.resolve())


def test_a_commands_use_is_recorded_as_a_command(tmp_path, monkeypatch) -> None:
    """R5: a command with a change folder adds its use row, step `command`, kind `agent`."""
    root = _pool(tmp_path, monkeypatch)
    assert _command_run(root, "true") == 0
    use = root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_USE
    rows = [json.loads(line) for line in use.read_text(encoding="utf-8").splitlines()]
    assert [(r["step"], r["kind"], r["weight"]) for r in rows] == [("command", "agent", 1)]


SHELLS = [
    ({"CLAUDE_CODE_SHELL": "/bin/zsh", "SHELL": "/bin/bash"}, "/bin/zsh"),
    ({"SHELL": "/usr/local/bin/zsh"}, "/usr/local/bin/zsh"),
    ({"SHELL": "/bin/bash"}, "/bin/bash"),
    ({"SHELL": "/usr/bin/fish"}, "bash"),
    ({"CLAUDE_CODE_SHELL": "/bin/tcsh", "SHELL": "/bin/sh"}, "bash"),
    ({}, "bash"),
]


@pytest.mark.parametrize(("env", "shell"), SHELLS)
def test_a_script_runs_in_the_bash_tools_shell(monkeypatch, env, shell) -> None:
    """R5: the script runs in the shell the Bash tool would use: `CLAUDE_CODE_SHELL`, else
    `SHELL`, each only when it is bash or zsh, else bash."""
    for name in ("CLAUDE_CODE_SHELL", "SHELL"):
        monkeypatch.delenv(name, raising=False)
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    assert factory._agent_shell("x") == [shell, "-c", "x"]


def test_a_fish_users_command_still_runs_in_bash(tmp_path, monkeypatch) -> None:
    """R5: with `SHELL` a fish, a command written for bash, with its `exit:` line, runs in bash."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.delenv("CLAUDE_CODE_SHELL", raising=False)
    monkeypatch.setenv("SHELL", "/usr/bin/fish")
    out = tmp_path / "out.txt"
    command = f'test -n "$BASH_VERSION"; echo "exit: $?" > {shlex.quote(str(out))}'
    assert _command_run(root, command) == 0
    assert out.read_text(encoding="utf-8") == "exit: 0\n"


def test_a_script_that_is_no_bash_call_runs_unheld(tmp_path, monkeypatch) -> None:
    """R5: a script the prefix hands over that isn't the Bash tool's (a host's hook, an MCP
    server) runs as it would, holding nothing and noting nothing, its exit passed through."""
    root = _pool(tmp_path, monkeypatch)
    folder = root / ".sdlc" / "work" / NAME
    seen, log = tmp_path / "seen.txt", tmp_path / "log.txt"
    hook = f"ls {shlex.quote(str(_common(root)))} > {shlex.quote(str(seen))}; exit 4"
    assert factory.cmd_command_run(root, NAME, "normal", folder, hook, log) == 4
    assert "sdlc-factory-gate-hold-" not in seen.read_text(encoding="utf-8")
    assert not log.exists()
    assert not (folder / factory.run_records.MACHINE_USE).exists()


def _held_and_logged(root: Path, script: str, capfd) -> str:
    """Run `script` through `command-run` as the prefix would, asserting it was held (374 R5):
    one line in the session's log and a use row with step `command`. Its stdout."""
    folder = root / ".sdlc" / "work" / NAME
    log = root.parent / "log.txt"
    log.unlink(missing_ok=True)
    capfd.readouterr()
    assert factory.cmd_command_run(root, NAME, "normal", folder, script, log) == 0
    assert len(log.read_text(encoding="utf-8").splitlines()) == 1
    rows = (folder / factory.run_records.MACHINE_USE).read_text(encoding="utf-8").splitlines()
    assert json.loads(rows[-1])["step"] == "command"
    return capfd.readouterr().out


def test_a_heredoc_command_holds_its_slot(tmp_path, capfd, monkeypatch) -> None:
    """374 R5: a heredoc call, which the Bash tool hands over with no ` < /dev/null`, holds its
    slot and is logged, its output its own."""
    root = _pool(tmp_path, monkeypatch)
    command = "cat <<'EOF'\nfrom a heredoc\nEOF"
    assert _held_and_logged(root, _tool(command, redirect=False), capfd) == "from a heredoc\n"


def test_a_redirected_command_holds_its_slot(tmp_path, capfd, monkeypatch) -> None:
    """374 R5: a call with its own `<` redirect, handed over with no ` < /dev/null`, holds its
    slot and is logged, its output its own."""
    root = _pool(tmp_path, monkeypatch)
    given = tmp_path / "input.txt"
    given.write_text("from a file\n", encoding="utf-8")
    command = f"cat < {shlex.quote(str(given))}"
    assert _held_and_logged(root, _tool(command, redirect=False), capfd) == "from a file\n"


# The scripts Claude Code handed a real `CLAUDE_CODE_SHELL_PREFIX` (374 R6), the harness's own
# paths swapped for placeholders; `captured.json` names the `claude` they came from.
CAPTURED = ROOT / "tests" / "fixtures" / "shell-prefix"
CAPTURED_OUT = {
    "plain": "captured\n",
    "heredoc": "from a heredoc\n",
    "redirect": "captured input\n",
}


@pytest.mark.parametrize("name", list(CAPTURED_OUT))
def test_the_captured_prefix_scripts_are_held(tmp_path, capfd, monkeypatch, name) -> None:
    """374 R6: each script captured from a real `claude` (a plain call, a heredoc, a `< file`)
    matches `BASH_TOOL_RE`, and `command-run` holds and logs it, its output its own."""
    captured = json.loads((CAPTURED / "captured.json").read_text(encoding="utf-8"))
    assert re.match(r"\d+(\.\d+)+$", captured.get("claude", "")) and captured.get("date")
    root = _pool(tmp_path, monkeypatch)
    snapshot, cwd_file = tmp_path / "snapshot.sh", tmp_path / "cwd"
    snapshot.write_text("", encoding="utf-8")
    text = (CAPTURED / f"{name}.txt").read_text(encoding="utf-8")
    assert "@SNAPSHOT@" in text and "@CWD_FILE@" in text
    script = text.replace("@SNAPSHOT@", str(snapshot)).replace("@CWD_FILE@", str(cwd_file))
    assert factory.BASH_TOOL_RE.search(script), name
    here = tmp_path / "here"
    here.mkdir()
    (here / "input.txt").write_text("captured input\n", encoding="utf-8")
    monkeypatch.chdir(here)
    assert _held_and_logged(root, script, capfd) == CAPTURED_OUT[name]
    assert cwd_file.read_text(encoding="utf-8").strip() == str(here.resolve())


# How a real `claude` matched Bash permission rules with a `CLAUDE_CODE_SHELL_PREFIX` set (376 R1).
PERMISSIONS = CAPTURED / "permissions.json"
RULE_MODES = ("default", "bypassPermissions")
RULE_COMMANDS = ("allowed", "denied", "asked", "plain")


@pytest.mark.portable
def test_the_permission_capture_is_well_formed() -> None:
    """376 R1: the capture names its `claude`, date and recipe, and for each mode and command
    whether it ran and whether it was refused, each a bool."""
    captured = json.loads(PERMISSIONS.read_text(encoding="utf-8"))
    assert re.match(r"\d+(\.\d+)+$", captured.get("claude", ""))
    assert captured.get("date") and captured.get("how")
    runs = captured.get("runs")
    assert isinstance(runs, dict) and set(RULE_MODES) <= set(runs)
    for mode in RULE_MODES:
        for command in RULE_COMMANDS:
            seen = runs[mode][command]
            assert isinstance(seen["ran"], bool), (mode, command)
            assert isinstance(seen["refused"], bool), (mode, command)


def _capture(default: dict, bypass: dict | None) -> dict:
    """A synthetic capture: each mode's commands as `(ran, refused)`; a mode of None is missing."""
    runs = {}
    for mode, seen in (("default", default), ("bypassPermissions", bypass)):
        if seen is not None:
            runs[mode] = {c: {"ran": r, "refused": f} for c, (r, f) in seen.items()}
    return {"claude": "2.1.346", "date": "2026-12-14", "how": "x", "runs": runs}


RAN, REFUSED = (True, False), (False, True)
AS_COMMAND = (
    {"allowed": RAN, "denied": REFUSED, "asked": REFUSED, "plain": REFUSED},
    {"allowed": RAN, "denied": REFUSED, "asked": REFUSED, "plain": RAN},
)
AS_WRAPPER = (
    {"allowed": REFUSED, "denied": REFUSED, "asked": REFUSED, "plain": REFUSED},
    {"allowed": RAN, "denied": RAN, "asked": RAN, "plain": RAN},
)
FINDINGS = {
    "command": (_capture(*AS_COMMAND), "command"),
    "wrapper": (_capture(*AS_WRAPPER), "wrapper"),
    "mixed default": (_capture(AS_WRAPPER[0], AS_COMMAND[1]), None),
    "mixed bypass": (_capture(AS_COMMAND[0], AS_WRAPPER[1]), None),
    "a missing mode": (_capture(AS_COMMAND[0], None), None),
    "a missing command": (
        _capture({k: v for k, v in AS_COMMAND[0].items() if k != "plain"}, AS_COMMAND[1]),
        None,
    ),
    # Each of the `command` finding's two `plain` conditions alone failing (403).
    "plain runs under default": (_capture({**AS_COMMAND[0], "plain": RAN}, AS_COMMAND[1]), None),
    "plain refused under bypass": (
        _capture(AS_COMMAND[0], {**AS_COMMAND[1], "plain": REFUSED}),
        None,
    ),
}


@pytest.mark.portable
@pytest.mark.parametrize("case", list(FINDINGS))
def test_a_capture_gives_its_finding(case) -> None:
    """376 R2: rules matching the model's command, or the wrapper, read as such; anything else
    (mixed results, a missing mode or command) reads as no finding."""
    capture, finding = FINDINGS[case]
    assert factory.rules_finding(capture) == finding


@pytest.mark.portable
def test_the_finding_is_the_captures() -> None:
    """376 R3: `RULES_MATCH` is what the recorded capture shows, from the version it ran on."""
    captured = json.loads(PERMISSIONS.read_text(encoding="utf-8"))
    assert factory.rules_finding(captured) == factory.RULES_MATCH
    assert tuple(int(n) for n in captured["claude"].split(".")) == factory.RULES_MATCH_FROM


# ---------------------------------------------------------------- R6, R7: its output, its wait


def test_a_held_command_prints_what_the_bare_command_prints(tmp_path, capfd, monkeypatch) -> None:
    """R6: a command that waited for its slot prints exactly what it prints run bare: nothing of
    the wait on stdout or stderr."""
    root = _pool(tmp_path, monkeypatch)
    command = "echo out; echo err >&2; printf 'no newline'"
    subprocess.run(["bash", "-c", _tool(command)], check=True)
    bare = capfd.readouterr()
    with ExitStack() as stack:
        # A pool of 4: the gate weighs 3, the agents' room is slots 2 and 3; both held, then let
        # go while the command waits.
        fds = _hold_slots(stack, root, [2, 3])
        timer = threading.Timer(0.6, lambda: [factory._unlock(fd) for fd in fds])
        timer.start()
        stack.callback(timer.cancel)
        assert _command_run(root, command) == 0
    held = capfd.readouterr()
    assert (held.out, held.err) == (bare.out, bare.err)
    rows = (root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_WAITS).read_text(
        encoding="utf-8"
    )
    assert json.loads(rows.splitlines()[-1])["step"] == "command", "it waited"


def test_a_check_on_a_hand_built_change_that_waits_makes_no_runs(
    tmp_path, capsys, monkeypatch
) -> None:
    """374 R13: a step that waits past the grace for a change built by hand (no `runs/`) writes
    no wait row and makes no `runs/`, so `sdlc.py`'s hand gate still takes the change as built
    by hand."""
    root = _change(tmp_path)
    _on_main(root, "[machine]\nslots = 4\n")
    _gate_config(root, "echo checked")
    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    folder = root / ".sdlc" / "work" / NAME
    with ExitStack() as stack:
        fds = _hold_slots(stack, root, [0])
        timer = threading.Timer(0.6, lambda: [factory._unlock(fd) for fd in fds])
        timer.start()
        stack.callback(timer.cancel)
        with factory.machine_pool.machine_slots(
            root, factory.machine_pool.machine_of(4), NAME, "gate", record=folder
        ) as (
            _,
            waited,
        ):
            assert waited > 0, "it waited past the grace"
    assert not (folder / "runs").exists()
    capsys.readouterr()
    assert sdlc.cmd_gate(root, "008") == 0, capsys.readouterr().out


def test_a_command_past_its_wait_never_runs(tmp_path, capfd, monkeypatch) -> None:
    """R7: with the agents' room full past `COMMAND_WAIT`, the command never runs: `command-run`
    exits `COMMAND_BUSY_EXIT` with one line on stderr naming the machine's slots; the call is
    still noted, since it went through the prefix."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "COMMAND_WAIT", 0.3)
    made, log = tmp_path / "made", tmp_path / "log.txt"
    with ExitStack() as stack:
        _hold_slots(stack, root, [2, 3])
        code = _command_run(root, f"touch {shlex.quote(str(made))}", log=log)
    assert code == factory.COMMAND_BUSY_EXIT and not made.exists()
    err = capfd.readouterr().err.strip().splitlines()
    assert len(err) == 1 and "the machine's slots" in err[0], err
    assert len(log.read_text(encoding="utf-8").splitlines()) == 1


def test_a_command_past_a_memory_wait_says_memory(tmp_path, capfd, monkeypatch) -> None:
    """R7: a command whose slot was free but the machine short of memory names the memory."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "COMMAND_WAIT", 0.3)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: True)
    assert _command_run(root, "true") == factory.COMMAND_BUSY_EXIT
    err = capfd.readouterr().err.strip().splitlines()
    assert len(err) == 1 and "memory" in err[0], err


def test_a_command_with_no_pool_runs_unlimited(tmp_path, monkeypatch) -> None:
    """R5: outside a git repo there is no pool, and the command runs as it would bare."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
    assert _command_run(root, "exit 4") == 4


# ---------------------------------------------------------------- 560: a slot-free read


@pytest.fixture
def outcome(tmp_path, monkeypatch):
    """How `command-run` takes a call, `free` or `held`, with nothing run: the checkout it judges
    from is `tmp_path / "checkout"`, holding a README, a `src/`, a link out and a link in, beside
    an `outside/`."""
    checkout = tmp_path / "checkout"
    (checkout / "src").mkdir(parents=True)
    (tmp_path / "outside").mkdir()
    for path in ("checkout/README.md", "checkout/src/a.py", "outside/secret"):
        (tmp_path / path).write_text("one\n", encoding="utf-8")
    (checkout / "out-link").symlink_to(tmp_path / "outside", target_is_directory=True)
    (checkout / "in-link").symlink_to(checkout / "src", target_is_directory=True)
    monkeypatch.setattr(factory, "_run_unheld", lambda command: 0)

    def held(*a, **k):
        raise factory.SlotWaitExpired(0)

    monkeypatch.setattr(factory, "command_hold", held)

    def take(command: str, here: Path | None = None, script: str | None = None) -> str:
        monkeypatch.chdir(here or checkout)
        code = factory.cmd_command_run(
            checkout, NAME, "normal", None, _tool(command) if script is None else script
        )
        return {0: "free", factory.COMMAND_BUSY_EXIT: "held"}[code]

    return take


def _pool_files(root: Path) -> list[str]:
    """What the pool left in the git common dir (a hold, a ticket, its history, a slot's file)
    and in the change's `runs/`."""
    runs = root / ".sdlc" / "work" / NAME / "runs"
    return sorted(p.name for p in [*_common(root).glob("sdlc-factory-*"), *runs.iterdir()])


def test_a_slot_free_read_never_enters_the_pool(tmp_path, capfd, monkeypatch) -> None:
    """560 R1: `machine_slots()` is never entered for a slot-free read."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.chdir(root)

    def entered(*a, **k):
        raise AssertionError("a slot-free read reached the pool")

    monkeypatch.setattr(factory.machine_pool, "machine_slots", entered)
    assert _command_run(root, "cat README.md | head -n 5") == 0
    assert capfd.readouterr().out == "a repo\n"
    assert _pool_files(root) == []


def test_a_slot_free_read_runs_with_the_agents_room_full(tmp_path, capfd, monkeypatch) -> None:
    """560 R1: with every slot agents may hold taken and the machine short of memory, a slot-free
    read runs at once, leaving no hold, ticket, wait row, use row or history."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.chdir(root)
    monkeypatch.setattr(factory, "COMMAND_WAIT", 0.3)
    monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: True)
    with ExitStack() as stack:
        _hold_slots(stack, root, [2, 3])
        before = _pool_files(root)
        assert _command_run(root, "grep -c repo README.md") == 0
        assert _pool_files(root) == before
        assert _command_run(root, "wc -l README.md; pytest -q") == factory.COMMAND_BUSY_EXIT
    assert capfd.readouterr().out == "1\n"


@pytest.mark.parametrize(
    "command",
    [
        "grep -rn keep src",
        "cat README.md | head -n 5",
        "git diff --stat",
        "grep -q a README.md && tail -n 2 README.md",
        "cat README.md\nwc -l README.md",
        "grep -n 'a > b; c' README.md",
        "true",
    ],
)
def test_a_listed_read_is_slot_free(outcome, command) -> None:
    """560 R2: a call whose every simple command the acceptance checks' list passes."""
    assert outcome(command) == "free"


@pytest.mark.parametrize(
    "command",
    [
        "cat README.md; pytest -q",
        "cat README.md | python3",
        "cat README.md && make",
        "cat README.md || make",
        "cat README.md\npytest -q",
        "pytest -q & cat README.md",
        "cat README.md > out.txt",
        "cat < README.md",
        "cat $(make)",
        "cat `make`",
        "cat *.md",
        "git status",
        "git -C . log",
        "git push",
        "grep -R keep .",
        "grep -rS keep .",
        "grep --dereference-recursive keep .",
        "find . -name a.py",
        "rg keep",
        "awk '{print}' README.md",
        "/bin/cat README.md",
        "FOO=1 cat README.md",
        "cat 'open",
    ],
)
def test_a_call_off_the_list_holds_its_slot(outcome, command) -> None:
    """560 R2: one command off the list, or anything the list refuses, holds the whole call."""
    assert outcome(command) == "held"


@pytest.mark.parametrize(
    "command",
    [
        "sed -n 5p README.md",
        "sed -n 1,40p README.md src/a.py",
        "sed -n '10,$p' README.md",
        "sed -n '1,5p;9p;20,$p' README.md",
        "cat README.md | sed -n 1,5p",
        "ls",
        "ls -la src",
        "ls -R --color=never src README.md",
        "ls src; sed -n 1p README.md | wc -l",
    ],
)
def test_sed_by_line_number_and_ls_are_slot_free(outcome, command) -> None:
    """560 R3: the two reads added for slots alone."""
    assert outcome(command) == "free"


@pytest.mark.parametrize(
    "command",
    [
        "sed 5p README.md",
        "sed",
        "sed -n",
        "sed -i 5p README.md",
        "sed -i -n 5p README.md",
        "sed -n -i 5p README.md",
        "sed -n 5p -i README.md",
        "sed -n 5p README.md -i",
        "sed -n 5p --in-place README.md",
        "sed -n 'w out' README.md",
        "sed -n '5p;w out' README.md",
        "sed -n '5p\nw out' README.md",
        "sed -n '1e date' README.md",
        "sed -n 's/a/b/p' README.md",
        "sed -n '/x/p' README.md",
        "ls ..",
        "ls /",
        "ls ~",
        "ls -la out-link",
        "ls -- -d/../../outside",
        "/bin/ls src",
    ],
)
def test_any_other_sed_or_ls_holds_its_slot(outcome, command) -> None:
    """560 R3: `sed` that isn't printing lines by number, or any option after its script, and
    either naming a path outside the working directory that isn't a regular file (660 R9)."""
    assert outcome(command) == "held"


def test_paths_are_judged_from_where_the_command_runs(tmp_path, outcome) -> None:
    """560 R4: relative paths from the working directory, the checkout or a folder in it; an
    absolute one passes only when it resolves inside that directory, and a `..` inside it never.
    A regular file outside it is read slot-free wherever it is, by an absolute path, a `..` or a
    link out (660 R8, which moved the outside cases from held)."""
    checkout, src = tmp_path / "checkout", tmp_path / "checkout" / "src"
    for program in ("cat", "sed -n 1p", "ls", "grep -n one"):
        assert outcome(f"{program} {checkout}/src/a.py") == "free", program
        assert outcome(f"{program} {checkout}/in-link/a.py") == "free", program
        assert outcome(f"{program} src/a.py") == "free", program
        assert outcome(f"{program} {tmp_path}/outside/secret") == "free", program
        assert outcome(f"{program} {checkout}/out-link/secret") == "free", program
        assert outcome(f"{program} {checkout}/src/../README.md") == "held", program
        assert outcome(f"{program} src/../README.md") == "held", program
        assert outcome(f"{program} out-link/secret") == "free", program
        assert outcome(f"{program} a.py", here=src) == "free", program
        assert outcome(f"{program} {src}/a.py", here=src) == "free", program
        assert outcome(f"{program} {checkout}/README.md", here=src) == "free", program


READS = ("cat", "head -n 5", "tail -5", "grep -n one", "wc -l", "sed -n 1p", "ls -l")


def test_a_read_of_a_regular_file_outside_the_checkout_is_slot_free(tmp_path, outcome) -> None:
    """660 R8: a slot-free read naming a regular file outside the folder it runs in takes no slot,
    by an absolute path, a relative one with `..` or a link out, for each program the rule reads,
    and `cat <log> | tail -5` peeking at a check's output under the test's own temp directory."""
    log = tmp_path / "check.log"
    log.write_text("one\ntwo\n", encoding="utf-8")
    for program in READS:
        for path in (f"{tmp_path}/outside/secret", "../outside/secret", "out-link/secret", log):
            assert outcome(f"{program} {path}") == "free", (program, path)
        assert outcome(f"{program} README.md {log}") == "free", program
    assert outcome(f"cat {log} | tail -5") == "free"


def test_a_read_of_anything_but_a_regular_file_holds_its_slot(tmp_path, outcome) -> None:
    """660 R9: a path word that resolves under `/dev`, `/proc` or `/sys`, to a FIFO, a directory or
    a socket, to nothing that exists, or that starts `~`, still holds the call; a link to
    `/dev/zero` is judged by where it resolves."""
    import socket
    import tempfile

    outside = tmp_path / "outside"
    os.mkfifo(outside / "fifo")
    (outside / "zero").symlink_to("/dev/zero")
    # A `~` the shell expands to the home directory, never this link out of the checkout.
    (tmp_path / "checkout" / "~").symlink_to(outside, target_is_directory=True)
    short = Path(tempfile.mkdtemp(prefix="s", dir="/tmp"))
    sock = socket.socket(socket.AF_UNIX)
    sock.bind(str(short / "s"))
    held = ["/dev/zero", "/dev/null", "/proc/self/status", "/sys/kernel/mm", f"{outside}/fifo",
            "out-link/fifo", f"{outside}/zero", "out-link/zero", str(outside), "out-link",
            f"{outside}/gone", "../outside/gone", "~", "~/secret", str(short / "s")]  # fmt: skip
    if sys.platform == "darwin":
        # A regular file stats as one through `/dev/fd/N` here, where Linux links it out of `/dev`.
        fd = os.open(outside / "secret", os.O_RDONLY)
        held.append(f"/dev/fd/{fd}")
    try:
        for program in READS:
            for path in held:
                assert outcome(f"{program} {path}") == "held", (program, path)
    finally:
        sock.close()
        shutil.rmtree(short)
        if sys.platform == "darwin":
            os.close(fd)


def test_the_acceptance_list_still_refuses_a_path_outside_the_checkout(tmp_path, outcome):
    """660 R10: `landing.read_only_command()` still refuses an absolute path, a `..` and a link out;
    a call holding an off-list program, a redirect, a substitution or a glob still holds its slot
    whatever files it names; and a word set aside never changes how the list reads a program or a
    flag."""
    checkout, secret = tmp_path / "checkout", tmp_path / "outside" / "secret"
    for word in (str(secret), "../outside/secret", "out-link/secret"):
        assert factory.landing.read_only_command(f"cat {word}", checkout), word
    for command in (f"python3 {secret}", f"cat {secret} | python3", f"cat {secret} > out.txt",
                    f"cat $(cat {secret})", f"cat {secret} `make`", f"cat {secret} *.md",
                    f"git {secret} log", f"git log --output {secret}", f"git log --output={secret}",
                    f"grep -R one {secret}", f"grep --dereference-recursive one {secret}",
                    f"sed -n 5p {secret} -i", f"sed -i 5p {secret}", f"ls -- -d {secret}x",
                    f"FOO=1 cat {secret}", f"/bin/cat {secret}"):  # fmt: skip
        assert outcome(command) == "held", command


def test_a_read_from_outside_the_checkout_holds_its_slot(tmp_path, outcome) -> None:
    """560 R4: the working directory must be the session's checkout or inside it."""
    assert outcome("cat secret", here=tmp_path / "outside") == "held"
    assert outcome("ls", here=tmp_path) == "held", "the checkout's parent"
    assert outcome("ls", here=tmp_path / "checkout" / "out-link") == "held", "a link out"


@pytest.mark.parametrize(
    "script",
    [
        "eval 'cat README.md' 'src/a.py' < /dev/null && pwd -P >| /dev/null",
        "eval 'cat README.md' < /dev/null && make && pwd -P >| /dev/null",
        "eval 'cat README.md' < /dev/null ; make && pwd -P >| /dev/null",
        "eval 'cat README.md' < README.md && pwd -P >| /dev/null",
        "eval 'cat README.md' < /dev/null && pwd -P >| /dev/null;make",
        "eval 'cat README.md' < /dev/null && pwd -P >| $(make)",
        "eval 'true' && eval 'make' < /dev/null && pwd -P >| /dev/null",
        "eval 'cat README.md < /dev/null && pwd -P >| /dev/null",
    ],
)
def test_a_script_that_cant_be_read_for_certain_holds_its_slot(outcome, script) -> None:
    """560 R5: the text after `eval` must be one command and the Bash tool's own ending."""
    assert factory.BASH_TOOL_RE.search(script), "a Bash call, so it is judged"
    assert outcome("", script=script) == "held"


@pytest.mark.parametrize(
    "command",
    ["true # it's\npytest\n# '", "true;# it's\npytest\n# '", "true #it's\npytest\n# '", "cat '#x'"],
)
def test_a_comment_holds_its_slot(outcome, command) -> None:
    """560 R5: a comment's apostrophe can hide a later command, so a word starting `#` holds."""
    assert outcome(command) == "held"


@pytest.mark.parametrize("error", [OSError, ValueError, RuntimeError])
def test_an_error_while_judging_holds_the_slot(outcome, monkeypatch, error) -> None:
    """560 R5: a call the script fails to judge is held, never refused or run unheld."""

    def fail(*a):
        raise error("no")

    monkeypatch.setattr(factory.landing, "read_only_command", fail)
    assert outcome("cat README.md") == "held"


@pytest.mark.parametrize(
    ("command", "code"),
    [("cat README.md", 0), ("grep -q nothing README.md", 1), ("cat README.md gone.txt", 1)],
)
def test_a_slot_free_read_comes_through_as_the_bare_command(
    tmp_path, capfd, monkeypatch, command, code
) -> None:
    """560 R6: its stdout, stderr and exit are the bare command's, and so is the directory it
    leaves for the next call."""
    root = _pool(tmp_path, monkeypatch)
    (root / "src").mkdir()
    (root / "src" / "README.md").write_text("in src\n", encoding="utf-8")
    monkeypatch.chdir(root / "src")
    seen = []
    for name in ("bare", "free"):
        where = tmp_path / f"{name}-cwd"
        script = _tool(command, str(where))
        if name == "bare":
            done = subprocess.run(factory._agent_shell(script)).returncode
        else:
            assert factory.slot_free(script, root, Path())
            done = factory.cmd_command_run(root, NAME, "normal", None, script)
        got = capfd.readouterr()
        seen.append((done, got.out, got.err, where.exists() and where.read_text(encoding="utf-8")))
    assert seen[0] == seen[1] and seen[0][0] == code, seen
    assert seen[1][3] == (False if code else f"{(root / 'src').resolve()}\n")


def test_a_slot_free_reads_environment(tmp_path, monkeypatch) -> None:
    """560 R6: it keeps the agent-session marker and the session's `SDLC_CPUS`, as a bare run
    would, and is told of no weight held, since it holds none."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.chdir(root)
    told, shell = tmp_path / "env.txt", tmp_path / "bin" / "bash"
    shell.parent.mkdir()
    shell.write_text(
        f'#!/bin/sh\nenv > {shlex.quote(str(told))}\nexec {shutil.which("bash")} "$@"\n',
        encoding="utf-8",
    )
    shell.chmod(0o755)
    monkeypatch.setenv("CLAUDE_CODE_SHELL", str(shell))
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    monkeypatch.setenv("SDLC_CPUS", "77")
    monkeypatch.setenv(factory.MACHINE_HELD, "1")

    def env() -> dict[str, str]:
        lines = told.read_text(encoding="utf-8").splitlines()
        told.unlink()
        return dict(line.split("=", 1) for line in lines if "=" in line)

    subprocess.run(factory._agent_shell(_tool("cat README.md")), check=True)
    bare = env()
    assert _command_run(root, "cat README.md") == 0
    free = env()
    for name in (factory.AGENT_SESSION_ENV, "SDLC_CPUS"):
        assert free.get(name) == bare[name], name
    assert free["SDLC_CPUS"] == "77" and factory.MACHINE_HELD not in free


def test_the_audit_counts_a_slot_free_read(tmp_path, monkeypatch) -> None:
    """560 R7: a slot-free read is noted in the session's log as a held call is, so a session of
    both isn't taken for one whose wrapper stopped working."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.chdir(root)
    log = tmp_path / "log.txt"
    for command in ("cat README.md", "ls", "true > /dev/null"):
        assert _command_run(root, command, log=log) == 0
    use = root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_USE
    assert len(use.read_text(encoding="utf-8").splitlines()) == 1, "one of the three held"
    stream = "\n".join(line for i in "abc" for line in (_call(i), _result(i, "ok", False)))
    plan = {"where": _common(root), "version": factory._version_text(NEW)}
    done = subprocess.CompletedProcess([], 0, stream)
    assert factory.command_audit(plan, log, done) is None
    assert not (_common(root) / factory.COMMAND_SLOTS_OFF).exists()


# ---------------------------------------------------------------- R9: a check inside a command


def test_a_check_inside_a_held_command_counts_its_hold(tmp_path, capfd, monkeypatch) -> None:
    """R9: a `factory.py check` run as a held command waits only for the gate's weight less the
    command's 1, with the strict plan: with the agents' room full (the command's own slot and
    another agent's), it starts at once."""
    root = _pool(tmp_path, monkeypatch)
    _gate_config(root, "echo checked")
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    real = factory.subprocess.run
    ran = []

    def run(argv, *a, **k):
        if list(argv[:2]) != list(factory._agent_shell("x")[:2]) or "CHECK" not in argv[-1]:
            return real(argv, *a, **k)
        # The agent's command, `factory.py check 008`, run here with the env it was given.
        env = k["env"]
        with pytest.MonkeyPatch.context() as m:
            m.setenv(factory.MACHINE_HELD, env[factory.MACHINE_HELD])
            ran.append(factory.cmd_check(root, "008"))
        return subprocess.CompletedProcess(argv, ran[-1])

    monkeypatch.setattr(factory.subprocess, "run", run)
    machine = factory.machine_pool.machine_of(4)
    with factory.machine_pool.machine_slots(root, machine, "001-agent", "agent"):
        assert _command_run(root, "CHECK") == 0
    assert ran == [0] and "checked" in capfd.readouterr().out


# ---------------------------------------------------------------- R1, R2, R3: the switch

NEW = factory.COMMAND_SLOTS_FROM
# The real `_claude_version()`, taken as this module loads, before conftest stands in for it.
CLAUDE_VERSION = factory._claude_version


@pytest.fixture
def slots_on(tmp_path, monkeypatch):
    """Per-command holds as a factory run gets them by default (374 R1): no prefix of the host's,
    no settings file with a Bash rule (a user's of its own, no managed one), and a supported
    `claude`'s version a stand-in over conftest's, so no test runs `claude --version`."""
    monkeypatch.delenv(factory.SHELL_PREFIX_ENV, raising=False)
    user = tmp_path / "claude-config"
    user.mkdir()
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(user))
    managed = tmp_path / "managed"
    managed.mkdir()
    monkeypatch.setattr(factory, "MANAGED_SETTINGS", {"darwin": managed, "linux": managed})
    monkeypatch.setattr(factory, "_claude_version", lambda: NEW)
    monkeypatch.setattr(factory, "_windows", lambda: False)
    return {"user": user, "managed": managed}


def _seen_in_session(root: Path, monkeypatch) -> list[dict]:
    """Stand in for `_claude()`, noting what the session would see: its hold, and the holds."""
    seen: list[dict] = []

    def session(argv, cwd):
        seen.append(
            {
                "weight": factory.AGENT_HOLD["weight"],
                "commands": factory.AGENT_HOLD.get("commands"),
                "holds": _holds(root),
            }
        )
        return 0, [BUILT], None, None  # fmt: skip

    monkeypatch.setattr(factory, "_claude", session)
    return seen


def _settings(path: Path, permissions: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"permissions": permissions}), encoding="utf-8")


def _env_settings(path: Path, env: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"env": env}), encoding="utf-8")


def _linked(root: Path) -> Path:
    """A linked worktree of `root`'s repo, beside it, on a branch of its own."""
    linked = root.parent / "linked"
    subprocess.run(["git", "-C", str(root), "worktree", "add", "-q", "-b", "linked", str(linked)],
                   check=True, capture_output=True)  # fmt: skip
    return linked


FALLBACKS = [
    "no pool", "windows", "a host's prefix", "a settings file's prefix", "mode acceptEdits",
    "a user's Bash rule",
    "a project's Bash rule", "a managed Bash rule", "no version", "an old version", "turned off",
]  # fmt: skip
RULE_CASES = ("a user's Bash rule", "a project's Bash rule", "a managed Bash rule")
# How a Bash rule's finding goes missing (376 R7): none recorded, or a `claude` older than it.
UNFOUND = ("no finding", "older than the finding")


def _unfound(monkeypatch, how: str) -> None:
    """Take the finding away as `how` says: `RULES_MATCH` None, or `RULES_MATCH_FROM` just past
    the running `claude` (which `slots_on` gives as `COMMAND_SLOTS_FROM`)."""
    if how == "no finding":
        monkeypatch.setattr(factory, "RULES_MATCH", None)
    else:
        monkeypatch.setattr(factory, "RULES_MATCH_FROM", (*NEW[:-1], NEW[-1] + 1))


@pytest.mark.parametrize(
    ("why", "unfound"),
    [(w, u) for w in FALLBACKS for u in (UNFOUND if w in RULE_CASES else (None,))],
)
def test_command_slots_fall_back_to_the_whole_session_hold(
    tmp_path, capsys, monkeypatch, slots_on, why, unfound
) -> None:
    """R1, D6, D7, 374 R2, 376 R7, R9: with no pool, on Windows, or with a
    `CLAUDE_CODE_SHELL_PREFIX` of the host's; with a `mode` neither `bypassPermissions` nor
    `auto`; with a Bash rule in any settings file the session reads where no finding holds for
    the running `claude` (none recorded, or one from a newer `claude`); with a `claude` whose
    version won't read or is older than `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names:
    the session holds its weight for its whole life, as before."""
    root = _pool(tmp_path, monkeypatch, mode="acceptEdits" if why.startswith("mode") else None)
    if unfound is not None:
        _unfound(monkeypatch, unfound)
    if why == "no pool":
        monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
    elif why == "windows":
        monkeypatch.setattr(factory, "_windows", lambda: True)
    elif why == "a host's prefix":
        monkeypatch.setenv(factory.SHELL_PREFIX_ENV, "/usr/local/bin/audit-log")
    elif why == "a settings file's prefix":
        _env_settings(root / ".claude" / "settings.json", {factory.SHELL_PREFIX_ENV: "/x"})
    elif why == "a user's Bash rule":
        _settings(slots_on["user"] / "settings.json", {"allow": ["Bash(ls:*)"]})
    elif why == "a project's Bash rule":
        _settings(root / ".claude" / "settings.local.json", {"deny": ["Bash(git push:*)"]})
    elif why == "a managed Bash rule":
        _settings(slots_on["managed"] / "managed-settings.d" / "10-x.json", {"ask": ["Bash"]})
    elif why == "no version":
        monkeypatch.setattr(factory, "_claude_version", lambda: None)
    elif why == "an old version":
        monkeypatch.setattr(factory, "_claude_version", lambda: (*NEW[:-1], NEW[-1] - 1))
    elif why == "turned off":
        off = {"version": factory._version_text(NEW), "missed": 1, "at": "2026-12-13T00:00:00Z"}
        (_common(root) / factory.COMMAND_SLOTS_OFF).write_text(json.dumps(off), encoding="utf-8")
    seen = _seen_in_session(root, monkeypatch)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    [s] = seen
    assert s["weight"] == factory.run_records.step_weight("agent", 4) and s["commands"] is None
    if why != "no pool":
        assert [(h["change"], h["step"], h["weight"]) for h in s["holds"]] == [(NAME, "agent", 1)]


@pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
def test_command_slots_are_on_at_their_version_and_modes(
    tmp_path, capsys, monkeypatch, slots_on, mode
) -> None:
    """R1, D6: at exactly `COMMAND_SLOTS_FROM`, in either mode that can't bypass or newly refuse a
    rule, with settings holding rules for other tools alone, per-command holds are on."""
    root = _pool(tmp_path, monkeypatch, mode=mode)
    _settings(slots_on["user"] / "settings.json", {"allow": ["Read(*)", "WebFetch"]})
    seen = _seen_in_session(root, monkeypatch)
    _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert seen[0]["commands"] is not None and seen[0]["weight"] == 0


NARROW = {"allow", "allow-narrow"}


@pytest.mark.parametrize(
    ("text", "kinds"),
    [('{"permissions": {"allow": ["Bash(npm test)"]}}', NARROW),
     ('{"permissions": {"deny": [" Bash "]}}', {"deny"}),
     ('{"permissions": {"allow": ["Read", "Bashful(x)"]}}', None),
     ('{"permissions": {"allow": [7]}}', {"unknown"}), ('{"permissions": []}', {"unknown"}),
     ('{"model": "x"}', None), ("[]", {"unknown"}), ("{not json", {"unknown"}),
     ('{"permissions": {"allow": "Bash"}}', {"unknown"}),
     ('{"permissions": {"deny": 7}}', {"unknown"}),
     ('{"permissions": {"ask": "Read"}}', {"unknown"}),
     ('{"permissions": {"allow": null}}', None),
     ('{"permissions": {"allow": ["Bash", " Bash() "]}}', {"allow"}),
     ('{"permissions": {"allow": ["Bash(*)"]}}', NARROW),
     ('{"permissions": {"allow": ["Bash"], "ask": ["Bash(git push:*)"]}}', {"allow", "ask"}),
     ('{"permissions": {"allow": ["Bash(ls)", 7]}}', {"unknown"})],
)  # fmt: skip
def test_a_settings_file_is_read_for_bash_rules(tmp_path, slots_on, text, kinds) -> None:
    """D6, 376 R4: a settings file holding a Bash rule is named with the lists that hold one
    (`allow`, `deny`, `ask`), and `allow-narrow` unless every Bash `allow` rule is the bare `Bash`;
    one whose rules can't be known (not a JSON object, rules of another shape, a list that is no
    list, a rule that is no string, 374 R12) is named as `unknown`; one with no Bash rule isn't."""
    path = slots_on["user"] / "settings.json"
    _settings(path, {})
    path.write_text(text, encoding="utf-8")
    assert factory.bash_rules(tmp_path) == ([] if kinds is None else [(path.as_posix(), kinds)])


@pytest.mark.parametrize("unfound", UNFOUND)
def test_a_rule_in_the_main_checkouts_settings_falls_back(
    tmp_path, monkeypatch, slots_on, unfound
) -> None:
    """374 R9, 376 R7: from a linked worktree, with no finding for the running `claude`, a Bash
    rule in the main checkout's `settings.local.json`, then in its `settings.json`, makes the
    session fall back; with neither it doesn't."""
    root = _pool(tmp_path, monkeypatch)
    _unfound(monkeypatch, unfound)
    linked = _linked(root)
    assert factory.command_slots(linked, NAME, "normal", None) is not None
    local, shared = root / ".claude" / "settings.local.json", root / ".claude" / "settings.json"
    _settings(local, {"allow": ["Bash(ls:*)"]})
    assert factory.command_slots(linked, NAME, "normal", None) is None
    local.unlink()
    _settings(shared, {"deny": ["Bash(rm:*)"]})
    assert factory.command_slots(linked, NAME, "normal", None) is None


# A settings file's permissions, by the kind of Bash rule it holds (376 R5, R6).
RULE_KINDS = {
    "allow": {"allow": ["Bash(ls:*)"]},
    "bare allow": {"allow": ["Bash"]},
    "deny": {"deny": ["Bash(git push:*)"]},
    "ask": {"ask": ["Bash(rm:*)"]},
    "unknown": {"allow": "Bash"},
}


def _rules_plan(tmp_path, monkeypatch, finding, mode: str, permissions: dict) -> dict | None:
    """The plan `command_slots()` gives a session with `permissions` in the project's settings,
    under `finding`, in `mode`."""
    root = _pool(tmp_path, monkeypatch, mode=mode)
    monkeypatch.setattr(factory, "RULES_MATCH", finding)
    _settings(root / ".claude" / "settings.json", permissions)
    return factory.command_slots(root, NAME, "normal", None)


@pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
@pytest.mark.parametrize("kind", list(RULE_KINDS))
def test_rules_matching_the_command_keep_holds(tmp_path, monkeypatch, slots_on, kind, mode):
    """376 R5, as D1 decided (the person's R1 over it): where Bash rules match the agent's own
    command, an `allow` rule, narrow or bare, leaves holds per command in either mode; a `deny`
    or `ask` rule still falls back, whatever the finding, as does a file whose rules can't be
    known."""
    plan = _rules_plan(tmp_path, monkeypatch, "command", mode, RULE_KINDS[kind])
    assert (plan is None) is (kind in ("deny", "ask", "unknown"))


@pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
def test_a_claude_newer_than_the_finding_keeps_it(tmp_path, monkeypatch, slots_on, mode) -> None:
    """376 R7, 403: `RULES_MATCH_FROM` is a lower bound, so a `claude` past it, with an `allow`
    Bash rule under the `command` finding, keeps holds per command in either mode."""
    newer = (*factory.RULES_MATCH_FROM[:-1], factory.RULES_MATCH_FROM[-1] + 1)
    assert newer > NEW
    monkeypatch.setattr(factory, "_claude_version", lambda: newer)
    assert _rules_plan(tmp_path, monkeypatch, "command", mode, RULE_KINDS["allow"]) is not None


CONFIRMED = factory.run_records.RULES_MATCH_CONFIRMED
NEWER = (*CONFIRMED[:-1], CONFIRMED[-1] + 1)


@pytest.mark.portable
def test_the_confirmed_version_is_the_captures() -> None:
    """425: the newest `claude` whose Bash rule matching was confirmed is the one the recorded
    capture ran on, so raising it means recording a new capture."""
    captured = json.loads(PERMISSIONS.read_text(encoding="utf-8"))
    assert tuple(int(n) for n in captured["claude"].split(".")) == CONFIRMED
    assert CONFIRMED >= factory.RULES_MATCH_FROM


@pytest.mark.portable
@pytest.mark.parametrize(
    ("version", "said"),
    [
        pytest.param((*CONFIRMED[:-1], CONFIRMED[-1] - 1), False, id="older"),
        pytest.param(CONFIRMED, False, id="equal"),
        pytest.param(NEWER, True, id="newer"),
        pytest.param((CONFIRMED[0] + 1, 0), True, id="newer-major"),
    ],
)
def test_a_claude_newer_than_the_confirmed_one_is_said(version, said) -> None:
    """425: `rules_note()` says, in one line, that a `claude` newer than `RULES_MATCH_CONFIRMED`
    has rule matching nobody rechecked, naming both versions and the recheck; nothing for one no
    newer, or a version that won't read."""
    note = factory.run_records.rules_note(factory._version_text(version))
    assert (note is not None) is said
    if said:
        assert "\n" not in note and factory._version_text(version) in note
        assert factory._version_text(CONFIRMED) in note and "Per-command slots" in note
    for odd in (None, "", "x.y", "2", 7):
        assert factory.run_records.rules_note(odd) is None


def test_per_command_holds_record_the_claude_they_ran_under(
    tmp_path, monkeypatch, slots_on
) -> None:
    """425: a plan for per-command holds records the `claude` version it read in `CLAUDE_SEEN`,
    which `seen_note()` reads back; a fallback records nothing. No other `claude` call is made."""
    root = _pool(tmp_path, monkeypatch, mode="auto")
    seen = _common(root) / factory.run_records.CLAUDE_SEEN
    monkeypatch.setattr(factory, "_claude_version", lambda: (*NEW[:-1], NEW[-1] - 1))
    assert factory.command_slots(root, NAME, "normal", None) is None
    assert not seen.exists()
    monkeypatch.setattr(factory, "_claude_version", lambda: NEWER)
    assert factory.command_slots(root, NAME, "normal", None) is not None
    text = seen.read_text(encoding="utf-8")
    assert json.loads(text)["version"] == factory._version_text(NEWER)
    assert factory.run_records.seen_note(text) == factory.run_records.rules_note(
        factory._version_text(NEWER)
    )
    monkeypatch.setattr(factory, "_claude_version", lambda: CONFIRMED)
    factory.command_slots(root, NAME, "normal", None)
    assert factory.run_records.seen_note(seen.read_text(encoding="utf-8")) is None
    for odd in ("", "{not json", "[]", '{"version": 7}'):
        assert factory.run_records.seen_note(odd) is None


def test_start_says_a_newer_claude_once(tmp_path, monkeypatch) -> None:
    """425: `start` names a newer `claude` the last per-command session ran under, once, in its
    `warnings`; nothing for the confirmed one or none recorded."""
    root = _pool(tmp_path, monkeypatch)
    assert not any(
        "Per-command slots" in w for w in factory._start_out(root, "008", "build")[0]["warnings"]
    )
    seen = _common(root) / factory.run_records.CLAUDE_SEEN
    seen.write_text(json.dumps({"version": factory._version_text(NEWER)}), encoding="utf-8")
    warnings = factory._start_out(root, "008", "build")[0]["warnings"]
    assert warnings.count(factory.run_records.rules_note(factory._version_text(NEWER))) == 1, (
        warnings
    )
    seen.write_text(json.dumps({"version": factory._version_text(CONFIRMED)}), encoding="utf-8")
    assert not any(
        "Per-command slots" in w for w in factory._start_out(root, "008", "build")[0]["warnings"]
    )


WRAPPER_FALLS_BACK = {"allow": {"auto"}, "bare allow": set(), "deny": {"auto", "bypassPermissions"},
                      "ask": {"auto", "bypassPermissions"},
                      "unknown": {"auto", "bypassPermissions"}}  # fmt: skip


@pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
@pytest.mark.parametrize("kind", list(RULE_KINDS))
def test_rules_matching_the_wrapper_fall_back_only_where_they_could_change(
    tmp_path, monkeypatch, slots_on, kind, mode
) -> None:
    """376 R6: where Bash rules match the wrapper, a `deny` or `ask` rule, or a file whose rules
    can't be known, falls back in either mode; an `allow` rule falls back under `auto` unless it
    is the bare `Bash`, and leaves holds per command under `bypassPermissions`."""
    plan = _rules_plan(tmp_path, monkeypatch, "wrapper", mode, RULE_KINDS[kind])
    assert (plan is None) is (mode in WRAPPER_FALLS_BACK[kind])


@pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
@pytest.mark.parametrize("finding", ["command", "wrapper", None])
def test_this_repos_own_rules_hold_per_command(tmp_path, monkeypatch, slots_on, finding, mode):
    """376 R8: this repo's own `.claude/settings.json`, as it is, keeps holds per command under
    the `command` finding, under `wrapper` only in `bypassPermissions`, under none in neither."""
    root = _pool(tmp_path, monkeypatch, mode=mode)
    monkeypatch.setattr(factory, "RULES_MATCH", finding)
    own = root / ".claude" / "settings.json"
    own.parent.mkdir(parents=True, exist_ok=True)
    own.write_bytes((ROOT / ".claude" / "settings.json").read_bytes())
    assert factory.bash_rules(root), "the repo's settings hold Bash rules"
    on = finding == "command" or (finding == "wrapper" and mode == "bypassPermissions")
    assert (factory.command_slots(root, NAME, "normal", None) is not None) is on


SOURCES = ["user", "user local", "project", "project local", "main", "main local", "managed",
           "managed folder", "home"]  # fmt: skip


@pytest.mark.parametrize("source", SOURCES)
def test_every_settings_source_is_read_for_bash_rules(
    tmp_path, monkeypatch, slots_on, source
) -> None:
    """374 R10: a Bash rule in any one source `settings_sources()` lists is named by `bash_rules()`:
    the user's two, the project's two, the main checkout's two from a linked worktree, the managed
    file and one in its folder; and, with `CLAUDE_CONFIG_DIR` unset, the `~/.claude` default."""
    root = _pool(tmp_path, monkeypatch)
    linked = _linked(root)
    home = tmp_path / "home"
    path = {
        "user": slots_on["user"] / "settings.json",
        "user local": slots_on["user"] / "settings.local.json",
        "project": linked / ".claude" / "settings.json",
        "project local": linked / ".claude" / "settings.local.json",
        "main": root / ".claude" / "settings.json",
        "main local": root / ".claude" / "settings.local.json",
        "managed": slots_on["managed"] / "managed-settings.json",
        "managed folder": slots_on["managed"] / "managed-settings.d" / "20-team.json",
        "home": home / ".claude" / "settings.json",
    }[source]
    if source == "home":
        monkeypatch.delenv("CLAUDE_CONFIG_DIR")
        monkeypatch.setattr(factory.Path, "home", classmethod(lambda cls: home))
    assert factory.bash_rules(linked) == []
    _settings(path, {"allow": ["Bash(npm test)"]})
    assert factory.bash_rules(linked) == [(path.as_posix(), NARROW)]


@pytest.mark.parametrize("source", ["user", "project", "managed", "not an object"])
def test_a_settings_env_prefix_falls_back(tmp_path, monkeypatch, slots_on, source) -> None:
    """374 R11: a settings file whose `env` sets `CLAUDE_CODE_SHELL_PREFIX` (the user's, the
    project's, a managed one), or whose `env` isn't an object, is named, and the session falls
    back before it starts; an `env` setting other names leaves holds per command."""
    root = _pool(tmp_path, monkeypatch)
    project = root / ".claude" / "settings.json"
    _env_settings(project, {"OTHER": "1"})
    assert factory.prefix_settings(root) == []
    assert factory.command_slots(root, NAME, "normal", None) is not None
    path, env = {
        "user": (slots_on["user"] / "settings.local.json", {factory.SHELL_PREFIX_ENV: "/a"}),
        "project": (project, {factory.SHELL_PREFIX_ENV: "/a"}),
        "managed": (slots_on["managed"] / "managed-settings.json", {factory.SHELL_PREFIX_ENV: ""}),
        "not an object": (slots_on["user"] / "settings.json", []),
    }[source]
    _env_settings(path, env)
    assert factory.prefix_settings(root) == [path.as_posix()]
    assert factory.command_slots(root, NAME, "normal", None) is None


def test_a_marker_for_another_version_leaves_command_slots_on(
    tmp_path, capsys, monkeypatch, slots_on
) -> None:
    """R1: `COMMAND_SLOTS_OFF` naming another `claude` version turns nothing off."""
    root = _pool(tmp_path, monkeypatch)
    off = {"version": "2.1.330", "missed": 2, "at": "2026-12-13T00:00:00Z"}
    (_common(root) / factory.COMMAND_SLOTS_OFF).write_text(json.dumps(off), encoding="utf-8")
    seen = _seen_in_session(root, monkeypatch)
    _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert seen[0]["commands"] is not None and seen[0]["weight"] == 0


@pytest.mark.parametrize(
    ("text", "version"),
    [("2.1.346 (Claude Code)\n", (2, 1, 346)), ("10.0\n", (10, 0)), ("", None),
     ("Claude Code\n", None), ("v2.1\n", None)],
)  # fmt: skip
def test_the_claude_version_is_read_as_dotted_numbers(monkeypatch, text, version) -> None:
    """R1: `claude --version`'s first dotted number, None for anything else or a failed run."""
    monkeypatch.setattr(factory, "_claude_version", CLAUDE_VERSION)

    def ran(argv, **k):
        return subprocess.CompletedProcess(argv, 0, text, "")

    monkeypatch.setattr(factory.subprocess, "run", ran)
    assert factory._claude_version() == version

    def fails(argv, **k):
        raise OSError("no claude")

    monkeypatch.setattr(factory.subprocess, "run", fails)
    assert factory._claude_version() is None


def test_the_suite_never_reads_claudes_version(tmp_path, monkeypatch) -> None:
    """374 R3: conftest's stand-in gives no `claude` version in every loaded `factory.py`, so no
    test runs `claude --version` and every session a test starts falls back, holding its weight
    whole, unless the test stands in a version of its own."""
    root = _pool(tmp_path, monkeypatch, mode="auto")
    ran = []
    with pytest.MonkeyPatch.context() as m:
        m.setattr(factory.subprocess, "run", lambda argv, **k: ran.append(argv))
        assert factory._claude_version() is None and ran == []
    assert factory.command_slots(root, NAME, "normal", None) is None


def test_a_session_with_command_slots_waits_for_nothing(
    tmp_path, capsys, monkeypatch, slots_on
) -> None:
    """R2: with per-command holds on and every slot held, the session starts at once, holding
    nothing: no hold file while it runs, and no wait or problem."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    seen = _seen_in_session(root, monkeypatch)
    with ExitStack() as stack:
        _hold_slots(stack, root, range(4))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and "problem" not in out, out
    [s] = seen
    assert s["weight"] == 0 and s["holds"] == [] and s["commands"]["change"] == NAME
    assert not (root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_WAITS).exists()


def _real_session(monkeypatch, stdout: str = "", during=None) -> list[dict]:
    """Stand in for the `claude` the real `_claude()` runs: each call's argv and env noted, and
    `during(env)` run while it runs."""
    calls: list[dict] = []
    real = factory.subprocess.run

    def run(argv, *a, **k):
        if argv[0] != "claude":
            return real(argv, *a, **k)
        calls.append({"argv": list(argv), "env": k.get("env")})
        if during:
            calls[-1]["during"] = during(k.get("env"))
        return subprocess.CompletedProcess(argv, 0, stdout, "")

    monkeypatch.setattr(factory.subprocess, "run", run)
    return calls


@pytest.mark.parametrize("level", ["normal", "land"])
def test_a_session_is_given_its_command_wrapper_as_its_shell_prefix(
    tmp_path, monkeypatch, slots_on, level
) -> None:
    """R3, D7: the session's argv is left as it was but for its timeout hook (374 R7); its env
    names a wrapper of its own in the git common dir as `CLAUDE_CODE_SHELL_PREFIX`, an executable
    that runs this very script's `command-run` for the change, its level, its folder and a log of
    its own; the session holds nothing, so its env has no `SDLC_MACHINE_HELD`. Wrapper and log
    are gone once it ends."""
    root = _pool(tmp_path, monkeypatch)
    folder = root / ".sdlc" / "work" / NAME

    def during(env):
        prefix = Path(env[factory.SHELL_PREFIX_ENV])
        return prefix, prefix.read_text(encoding="utf-8"), os.access(prefix, os.X_OK)

    calls = _real_session(monkeypatch, during=during)
    machine = factory.load_config(root)[0]["machine"]
    argv = ["claude", "-p", "x", "--session-id", "s-9"]
    with factory.agent_hold(root, machine, NAME, "agent", level, record=folder):
        factory._claude(list(argv), root)
    [call] = calls
    assert call["argv"][: len(argv)] == argv and factory.MACHINE_HELD not in call["env"]
    assert call["argv"][len(argv)] == "--settings" and len(call["argv"]) == len(argv) + 2
    prefix, text, executable = call["during"]
    assert prefix.parent == _common(root) and executable
    assert factory.COMMAND_PREFIX_RE.match(prefix.name)
    first, line = text.splitlines()
    assert first == "#!/bin/sh"
    words = shlex.split(line)
    assert words[0] == "exec" and words[-2:] == ["--", "$@"]
    assert words[3:7] == ["--quiet", "--script", str(factory.FACTORY_SCRIPT), "command-run"]
    named = dict(zip(words[7:-2:2], words[8:-2:2], strict=True))
    assert named["--root"] == str(root) and named["--change"] == NAME
    assert named["--level"] == level and named["--record"] == str(folder)
    assert Path(named["--log"]).parent == _common(root)
    assert not prefix.exists() and not Path(named["--log"]).exists()
    stages = Path(named["--stages"])
    assert stages.parent == _common(root) and not stages.exists(), "607 R4"
    key = factory.COMMAND_PREFIX_RE.match(prefix.name) and prefix.name.split("-")[-1][:-3]
    assert stages.name == factory.COMMAND_STAGES.format(key)
    assert Path(named["--log"]).name == factory.COMMAND_LOG.format(key)


def test_a_sessions_wrapper_runs_a_bash_call_through_the_real_script(
    tmp_path, monkeypatch, slots_on
) -> None:
    """R3, R5: the wrapper a session is given, run as Claude Code runs a prefix (one path, the
    Bash tool's script its one argument), runs the real `factory.py command-run`: the command's
    output and exit come through, it held its slot while it ran, and its log has the call."""
    root = _pool(tmp_path, monkeypatch)
    glob = shlex.quote(str(_common(root))) + "/" + factory.run_records.HOLD_GLOB
    script = _tool(f"cat {glob}; echo done; exit 5")
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}

    def during(session_env):
        prefix = Path(session_env[factory.SHELL_PREFIX_ENV])
        done = subprocess.run(
            ["bash", "-c", f"{shlex.quote(str(prefix))} {shlex.quote(script)}"],
            cwd=root, capture_output=True, encoding="utf-8", timeout=120, env=env,
        )  # fmt: skip
        logs = list(_common(root).glob("sdlc-factory-command-log-*"))
        return done, [p.read_text(encoding="utf-8") for p in logs]

    calls = _real_session(monkeypatch, during=during)
    with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
        factory._claude(["claude", "-p", "x"], root)
    done, logs = calls[0]["during"]
    assert done.returncode == 5, done.stderr
    hold, _, rest = done.stdout.partition("}")
    assert json.loads(hold + "}")["step"] == "command" and rest.strip() == "done"
    assert [len(t.splitlines()) for t in logs] == [1]


def test_a_fallback_session_has_no_prefix(tmp_path, monkeypatch) -> None:
    """R3: under the fallback (here, no `claude` version) the env names no prefix, and the session
    is told the weight it holds."""
    root = _pool(tmp_path, monkeypatch)
    calls = _real_session(monkeypatch)
    machine = factory.load_config(root)[0]["machine"]
    with factory.agent_hold(root, machine, NAME):
        factory._claude(["claude", "-p", "x", "--session-id", "s-9"], root)
    [call] = calls
    assert factory.SHELL_PREFIX_ENV not in call["env"]
    assert call["env"][factory.MACHINE_HELD] == "1"


@pytest.mark.parametrize(
    ("host", "told"),
    [({}, ("420000", "900000")),
     ({"BASH_DEFAULT_TIMEOUT_MS": "60000", "BASH_MAX_TIMEOUT_MS": "3600000"},
      ("360000", "3900000")),
     ({"BASH_DEFAULT_TIMEOUT_MS": "x"}, ("420000", "900000"))],
)  # fmt: skip
@pytest.mark.parametrize(
    "runner", [{}, {"BASH_DEFAULT_TIMEOUT_MS": "7", "BASH_MAX_TIMEOUT_MS": "8"}]
)
def test_a_sessions_bash_timeouts_make_room_for_the_wait(
    tmp_path, monkeypatch, slots_on, host, told, runner
) -> None:
    """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
    `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had.
    The same answers with either variable already set in the runner's own environment, as a
    Claude Code session sets them (403)."""
    for name, value in runner.items():
        monkeypatch.setenv(name, value)
    root = _pool(tmp_path, monkeypatch)
    for name in factory.BASH_TIMEOUTS:
        monkeypatch.delenv(name, raising=False)
    for name, value in host.items():
        monkeypatch.setenv(name, value)
    calls = _real_session(monkeypatch)
    with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
        factory._claude(["claude", "-p", "x"], root)
    env = calls[0]["env"]
    assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told


def test_only_a_sessions_own_prefix_is_kept_from_what_it_runs(monkeypatch, tmp_path) -> None:
    """R3: `child_env()` takes a session's own wrapper out of every child's environment, so a
    command's own `claude` isn't charged to the session; a host's own prefix stays."""
    own = tmp_path / factory.COMMAND_PREFIX.format("ab12")
    monkeypatch.setenv(factory.SHELL_PREFIX_ENV, str(own))
    assert factory.SHELL_PREFIX_ENV not in factory.child_env()
    monkeypatch.setenv(factory.SHELL_PREFIX_ENV, "/usr/local/bin/audit-log")
    assert factory.child_env()[factory.SHELL_PREFIX_ENV] == "/usr/local/bin/audit-log"


# ---------------------------------------------------------------- 374 R7, R8: a call's own timeout


def _hook_of(argv: list[str]) -> str:
    """The one `PreToolUse` hook's command a session's `--settings` names, matcher `Bash`, as the
    harness hands it to a shell."""
    settings = json.loads(argv[argv.index("--settings") + 1])
    [entry] = settings["hooks"]["PreToolUse"]
    [hook] = entry["hooks"]
    assert entry["matcher"] == "Bash" and hook["type"] == "command"
    return hook["command"]


@pytest.mark.parametrize(
    ("timeout", "raised"), [(1000, 1000 + factory.COMMAND_WAIT * 1000),
                            (800_000, 700_000 + factory.COMMAND_WAIT * 1000)],
)  # fmt: skip
def test_a_per_command_session_raises_its_calls_timeouts(
    tmp_path, monkeypatch, slots_on, timeout, raised
) -> None:
    """374 R7, R8: a per-command session is started with `--settings` holding one `PreToolUse`
    hook, matcher `Bash`, naming a wrapper of its own beside its prefix that runs this very
    script's `command-timeout`, its cap the session's raised `BASH_MAX_TIMEOUT_MS`. Run as the
    harness runs a hook, through a shell, from a repo whose path holds a space, it raises a call's
    timeout, capped. The wrapper is gone once the session ends."""
    root = _pool(tmp_path / "a repo (x)", monkeypatch)
    monkeypatch.setenv("BASH_MAX_TIMEOUT_MS", "700000")
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    call = {"tool_name": "Bash", "tool_input": {"command": "make", "timeout": timeout}}

    def during(session_env):
        command = _hook_of(calls[-1]["argv"])
        [hook] = _common(root).glob("sdlc-factory-command-timeout-*")
        prefix = Path(session_env[factory.SHELL_PREFIX_ENV])
        done = subprocess.run(["sh", "-c", command], input=json.dumps(call), capture_output=True,
                              encoding="utf-8", timeout=120, env=env)  # fmt: skip
        return hook, prefix, os.access(hook, os.X_OK), done

    calls = _real_session(monkeypatch, during=during)
    with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
        factory._claude(["claude", "-p", "x"], root)
    hook, prefix, executable, done = calls[0]["during"]
    assert hook.parent == prefix.parent == _common(root) and executable
    assert " " in str(hook), "the hook's path holds a space"
    assert factory.COMMAND_TIMEOUT_HOOK_RE.match(hook.name), hook.name
    assert hook.name.split("-")[-1] == prefix.name.split("-")[-1], "one key for both"
    assert done.returncode == 0, done.stderr
    out = json.loads(done.stdout)["hookSpecificOutput"]["updatedInput"]
    assert out == {"command": "make", "timeout": raised}
    assert not hook.exists() and not prefix.exists()


def test_a_fallback_session_has_no_timeout_hook(tmp_path, monkeypatch) -> None:
    """374 R7: a session under the fallback gets no `--settings` hook and no hook wrapper."""
    root = _pool(tmp_path, monkeypatch)
    seen = []
    calls = _real_session(
        monkeypatch, during=lambda env: seen.extend(_common(root).glob("sdlc-factory-command-*"))
    )
    with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
        factory._claude(["claude", "-p", "x"], root)
    assert calls[0]["argv"] == ["claude", "-p", "x"] and seen == []


def _timeout_hook(capsys, given: object, cap: int = 900_000) -> tuple[int, dict | None]:
    """`command-timeout` given `given` on stdin (a dict as JSON, else the text as it is)."""
    text = json.dumps(given) if isinstance(given, dict) else str(given)
    code = factory.cmd_command_timeout(text, cap)
    out = capsys.readouterr().out
    return code, json.loads(out) if out.strip() else None


WAIT_MS = factory.COMMAND_WAIT * 1000


@pytest.mark.parametrize(
    ("timeout", "cap", "raised"),
    [(1000, 900_000, 1000 + WAIT_MS), (60_000.5, 900_000, 60_000.5 + WAIT_MS),
     (800_000, 900_000, 900_000), (950_000, 900_000, 950_000)],
)  # fmt: skip
def test_command_timeout_raises_a_set_timeout_by_the_wait(capsys, timeout, cap, raised) -> None:
    """374 R8: a Bash call's positive `timeout` is raised by `COMMAND_WAIT`, capped at the
    session's raised maximum and never lowered; the command and every other field are kept."""
    tool = {"command": "make test", "timeout": timeout, "description": "d"}
    given = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": tool}
    code, out = _timeout_hook(capsys, given, cap)
    assert code == 0
    assert out == {"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "updatedInput": {"command": "make test", "timeout": raised, "description": "d"},
    }}  # fmt: skip


@pytest.mark.parametrize(
    "given",
    [{"tool_name": "Bash", "tool_input": {"command": "ls"}},
     {"tool_name": "Bash", "tool_input": {"command": "ls", "timeout": 0}},
     {"tool_name": "Bash", "tool_input": {"command": "ls", "timeout": -5}},
     {"tool_name": "Bash", "tool_input": {"command": "ls", "timeout": True}},
     {"tool_name": "Bash", "tool_input": {"command": "ls", "timeout": "1000"}},
     {"tool_name": "Bash", "tool_input": "ls"},
     {"tool_name": "Read", "tool_input": {"file_path": "x", "timeout": 1000}},
     "{not json", "[]", ""],
    ids=["no timeout", "zero", "negative", "a bool", "text", "no object", "another tool",
         "no json", "a list", "nothing"],
)  # fmt: skip
def test_command_timeout_leaves_any_other_call_as_it_is(capsys, given) -> None:
    """374 R8: no positive timeout, input it can't read, or a tool but Bash: nothing printed, exit
    0, so a broken hook never blocks a call."""
    assert _timeout_hook(capsys, given) == (0, None)


def test_command_timeout_never_decides_a_permission(capsys) -> None:
    """374 R8: whatever it prints carries no `permissionDecision`, so a host's rules and the
    classifier decide the call as they would."""
    given = {"tool_name": "Bash", "tool_input": {"command": "rm -rf x", "timeout": 5}}
    code, out = _timeout_hook(capsys, given)
    assert code == 0 and out is not None
    assert "permissionDecision" not in json.dumps(out)


# ---------------------------------------------------------------- R8: a gate and a session


def test_a_gate_never_waits_behind_a_thinking_session(
    tmp_path, capsys, monkeypatch, slots_on
) -> None:
    """R8: a pool of 4, the gate weighing 3 and the agents' room slots 2 and 3, slot 3 held by
    another agent. A gate started while a per-command session thinks takes its slots at once,
    where under the whole-session hold it would wait behind the session's slot 2."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    machine = factory.machine_pool.machine_of(4)
    gates = []

    def session(argv, cwd):
        try:
            with factory.machine_pool.machine_slots(root, machine, "009-other", "gate") as (
                _,
                waited,
            ):
                gates.append(waited)
        except factory.SlotWaitExpired:
            gates.append("waited past its wait")
        return 0, [BUILT], None, None

    monkeypatch.setattr(factory, "_claude", session)
    with ExitStack() as stack:
        _hold_slots(stack, root, [3])
        _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert gates == [0.0]
        monkeypatch.setattr(factory, "_claude_version", lambda: None)
        with factory.agent_hold(root, machine, NAME):
            session(["claude"], root)
        assert gates == [0.0, "waited past its wait"], "the fallback's session held slot 2"


# ---------------------------------------------------------------- R10: a UI reviewer's shots


def _ui_change(tmp_path: Path, monkeypatch) -> Path:
    root = _change(tmp_path)
    _on_main(root, f"[machine]\nslots = 4\n\n{UI}")
    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    _touch(root, "web/page.html")
    _build_report(root, 1)
    return root


def test_a_ui_reviews_hold_covers_only_its_screenshots(
    tmp_path, capsys, monkeypatch, slots_on
) -> None:
    """R10: with per-command holds, a UI reviewer holds 2 slots, step `shots`, around its
    screenshots alone, and none once `claude` starts."""
    root = _ui_change(tmp_path, monkeypatch)
    shot, ran = [], []

    def shots(root_, folder, label, ui, role):
        shot.append([(h["step"], h["weight"]) for h in _holds(root)])
        return [], {"problem": None}

    def session(argv, cwd):
        ran.append((factory.AGENT_HOLD["weight"], _holds(root)))
        return 0, ["VERDICT: PASS\n"], None, None

    monkeypatch.setattr(factory, "shots", shots)
    monkeypatch.setattr(factory, "_claude", session)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
    assert code == 0, out
    assert shot == [[("shots", 2)]] and ran == [(0, [])]


def test_a_ui_reviews_screenshots_wait_for_their_two_slots(
    tmp_path, capsys, monkeypatch, slots_on
) -> None:
    """R10: with one slot of the agents' room held, the screenshots' 2 slots never come free:
    past the wait, the review reports the machine's slots and shoots nothing."""
    root = _ui_change(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    shot = []
    monkeypatch.setattr(factory, "shots", lambda *a: shot.append(1) or ([], {"problem": None}))
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["VERDICT: PASS\n"], None, None))
    with factory.machine_pool.machine_slots(
        root, factory.machine_pool.machine_of(4), "001-agent", "agent"
    ):
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
    assert code == 1 and "the machine's slots" in out["problem"] and not shot, out


# ---------------------------------------------------------------- R11: the audit


def _event(kind: str, block: dict, parent: str | None = None) -> str:
    role = "assistant" if kind == "assistant" else "user"
    return json.dumps({"type": kind, "parent_tool_use_id": parent,
                       "message": {"role": role, "content": [block]}})  # fmt: skip


def _call(ident: str, name: str = "Bash", parent: str | None = None) -> str:
    use = {"type": "tool_use", "id": ident, "name": name, "input": {"command": "x"}}
    return _event("assistant", use, parent)


def _result(ident: str, text: str, error: bool, parent: str | None = None) -> str:
    block = {"type": "tool_result", "tool_use_id": ident, "content": text, "is_error": error}
    return _event("user", block, parent)


def test_the_audit_counts_the_shell_calls_that_ran() -> None:
    """R11: a call with no error, or an error reporting an exit, ran; one refused before it ran,
    with no result, or of another tool, didn't; a sub-agent's counts. No stream is None."""
    stream = "\n".join([
        _call("a"), _result("a", "ok", False),
        _call("b"), _result("b", "Exit code 2\nfailed", True),
        _call("c"), _result("c", "Permission to use Bash with command x has been denied.", True),
        _call("d"),
        _call("e", "Read"), _result("e", "text", False),
        _call("f", parent="t"), _result("f", "ok", False, parent="t"),
    ])  # fmt: skip
    assert factory.ran_shell_calls(stream) == 3
    assert factory.ran_shell_calls("not a stream\n") is None
    fixture = STREAM.read_text(encoding="utf-8")
    assert factory.ran_shell_calls(fixture) > len(
        [c for c in factory.evidence.session_calls(fixture) if c["exit"] is not None]
    ), "the fixture's sub-agent calls count"


def _wrapper_log(env: dict) -> Path:
    """The log the session's wrapper, named in `env`, has `command-run` write."""
    text = Path(env[factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
    words = shlex.split(text.splitlines()[1])
    return Path(words[words.index("--log") + 1])


def _audited(root: Path, capsys, monkeypatch, short: int) -> dict:
    """Run a build whose session streams the fixture, its wrapper having noted every call that ran
    but `short` of them; `cmd_agent`'s output."""
    stream = STREAM.read_text(encoding="utf-8")
    ran = factory.ran_shell_calls(stream)

    def during(env):
        _wrapper_log(env).write_text("x\n" * (ran - short), encoding="utf-8")

    _real_session(monkeypatch, stream, during)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and "problem" not in out, out
    left = [p.name for p in _common(root).glob("sdlc-factory-command-*")
            if p.name != factory.COMMAND_SLOTS_OFF]  # fmt: skip
    assert left == [], f"the log or wrapper stays: {left}"
    return out


def test_an_unheld_command_turns_command_slots_off(tmp_path, capsys, monkeypatch, slots_on) -> None:
    """R11: a session one of whose calls that ran never went through its wrapper writes
    `COMMAND_SLOTS_OFF` with the version and how many were missed, and says so in a `note`,
    never a problem; the reply is filed as usual, and the next session falls back (R1)."""
    root = _pool(tmp_path, monkeypatch)
    out = _audited(root, capsys, monkeypatch, 1)
    assert "per-command holds are off" in out["note"] and out["to"], out
    assert "ran outside the command wrapper" in out["note"], out
    assert "slot" not in out["note"], "a slot-free read takes none either (560 R7)"
    off = json.loads((_common(root) / factory.COMMAND_SLOTS_OFF).read_text(encoding="utf-8"))
    assert (off["version"], off["missed"]) == (factory._version_text(NEW), 1)
    assert factory.command_slots(root, NAME, "normal", None) is None


def test_a_session_whose_commands_were_all_held_leaves_no_marker(
    tmp_path, capsys, monkeypatch, slots_on
) -> None:
    """R11: every call that ran noted: no marker, no note, the log and wrapper removed."""
    root = _pool(tmp_path, monkeypatch)
    out = _audited(root, capsys, monkeypatch, 0)
    assert "note" not in out
    assert not (_common(root) / factory.COMMAND_SLOTS_OFF).exists()


@pytest.mark.parametrize("short", [0, 1])
def test_agent_says_a_newer_claude_in_its_note(
    tmp_path, capsys, monkeypatch, slots_on, short
) -> None:
    """425: a per-command session under a `claude` newer than `RULES_MATCH_CONFIRMED` says so in
    `agent`'s `note`, one line, beside the audit's; the reply is filed, nothing refused."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "_claude_version", lambda: NEWER)
    said = factory.run_records.rules_note(factory._version_text(NEWER))
    out = _audited(root, capsys, monkeypatch, short)
    assert out["to"] and "\n" not in out["note"], out
    if short:
        assert out["note"].startswith(said + "; ") and "per-command holds are off" in out["note"]
    else:
        assert out["note"] == said, out


def test_agent_says_a_newer_claude_once_per_version(
    tmp_path, capsys, monkeypatch, slots_on
) -> None:
    """487: `agent` says a newer `claude` at the first exit that meets its version, recorded as
    `told` in `CLAUDE_SEEN`, and not at a later exit under the same version; a version newer
    still is said again, once; `status` and `start` read `version` as before."""
    root = _pool(tmp_path, monkeypatch)
    seen = _common(root) / factory.run_records.CLAUDE_SEEN
    folder = root / ".sdlc" / "work" / NAME
    fresh = tmp_path / "fresh"
    shutil.copytree(folder, fresh)

    def exit_note() -> str | None:
        # Each exit a fresh round-1 build of the same change, its folder as it began.
        shutil.rmtree(folder)
        shutil.copytree(fresh, folder)
        return _audited(root, capsys, monkeypatch, 0).get("note")

    monkeypatch.setattr(factory, "_claude_version", lambda: NEWER)
    said = factory.run_records.rules_note(factory._version_text(NEWER))
    assert exit_note() == said
    assert exit_note() is None, "said once for this version"
    assert factory.run_records.seen_note(seen.read_text(encoding="utf-8")) == said, (
        "status still reads it"
    )
    later = (*NEWER[:-1], NEWER[-1] + 1)
    monkeypatch.setattr(factory, "_claude_version", lambda: later)
    assert exit_note() == factory.run_records.rules_note(factory._version_text(later))
    assert exit_note() is None


def test_a_failed_session_still_removes_its_log_and_wrapper(
    tmp_path, monkeypatch, slots_on
) -> None:
    """R11: a session that couldn't run leaves neither its log nor its wrapper behind."""
    root = _pool(tmp_path, monkeypatch)
    real = factory.subprocess.run

    def run(argv, *a, **k):
        if argv[0] != "claude":
            return real(argv, *a, **k)
        _wrapper_log(k["env"]).write_text("x\n", encoding="utf-8")
        raise OSError("no claude")

    monkeypatch.setattr(factory.subprocess, "run", run)
    machine = factory.load_config(root)[0]["machine"]
    with factory.agent_hold(root, machine, NAME):
        code, *_ = factory._claude(["claude", "-p", "x"], root)
    assert code == 127
    assert list(_common(root).glob("sdlc-factory-command-*")) == []


@pytest.mark.parametrize("which", list(ENTRIES))
def test_sessions_outside_a_change_report_the_audits_note(tmp_path, capsys, monkeypatch, which):
    """R11: autopilot's planner and a seed's spec-writer carry the audit's note in their output,
    as `agent` does for a change."""
    root, _, _ = _entry(tmp_path, monkeypatch, which)

    def session(argv, cwd):
        factory.AGENT_HOLD["note"] = "3 of the session's 4 commands ran outside the command wrapper"
        return 0, [BUILT], None, None

    monkeypatch.setattr(factory, "_claude", session)
    _, out = _run(capsys, ENTRIES[which], root)
    assert out["note"].startswith("3 of the session's 4"), out


# ---------------------------------------------------------------- 366: admission by measured fit


def _hist(step: str, level: str, cores: list[float]) -> list[dict]:
    return [{"step": step, "level": level, "cores": c, "at": "2026-12-14T00:00:00Z"} for c in cores]


@pytest.mark.portable
def test_measured_cores_is_the_ninetieth_percentile_of_recent_rows() -> None:
    """366 R1: the 90th percentile, by nearest rank, of the last `HISTORY_ROWS` rows of the
    step and level, each row's cores its `cores` or `cpu / wall`; rows of another step or level,
    with no wall, or that won't parse are skipped."""
    assert (factory.HISTORY_ROWS, factory.HISTORY_MIN) == (20, 5)
    rows = _hist("gate", "normal", [100.0] * 5)  # older than the last 20: dropped
    rows += _hist("gate", "normal", [float(n) for n in range(1, 21)])
    rows += _hist("gate", "land", [50.0] * 9) + _hist("agent", "normal", [60.0] * 9)
    rows += [{"step": "gate", "level": "normal", "cpu": 9.0, "wall": 0}, {"step": "gate"}, "x"]
    # 1..20: the 90th percentile by nearest rank is the 18th, 18.0.
    assert factory.machine_pool.measured_cores(rows, "gate", "normal") == 18.0
    assert factory.machine_pool.measured_cores(rows, "gate", "land") == 50.0
    by_wall = [{"step": "agent", "level": "land", "cpu": 3.0 * n, "wall": 3.0} for n in range(5)]
    assert factory.machine_pool.measured_cores(by_wall, "agent", "land") == 4.0


@pytest.mark.portable
def test_too_little_history_measures_nothing() -> None:
    """366 R1: fewer than `HISTORY_MIN` rows that count measure nothing."""
    rows = _hist("gate", "normal", [2.0] * 4) + _hist("gate", "land", [2.0] * 9)
    rows += [{"step": "gate", "level": "normal", "cpu": 1.0, "wall": 0.0}] * 3
    assert factory.machine_pool.measured_cores(rows, "gate", "normal") is None
    assert factory.machine_pool.measured_cores([], "gate", "normal") is None


@pytest.mark.portable
@pytest.mark.parametrize(("cores", "fixed", "want"), [
    (0.0, 7, 1),  # nothing measured still takes a slot
    (1.0, 7, 1),  # one slot's worth, on 10 cores and 10 slots
    (3.2, 7, 4),  # rounded up
    (500.0, 7, 7),  # more than the pool: never past the fixed weight
    (500.0, 1, 1),
])  # fmt: skip
def test_a_fit_weight_never_exceeds_the_fixed_weight(monkeypatch, cores, fixed, want) -> None:
    """366 R2: `ceil(cores * slots / usable_cores())`, between 1 and the fixed weight."""
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 10)
    assert factory.machine_pool.fit_weight(cores, 10, fixed) == want


@pytest.mark.portable
def test_cpu_of_reads_psi() -> None:
    """366 R3: `some avg10` of `CPU_PSI` or more is stalled; less is not; anything else None."""
    assert factory.CPU_PSI == 50.0
    text = "some avg10={} avg60=1.00 avg300=0.50 total=12345\nfull avg10=0.00 total=0\n"
    assert factory.machine_pool.cpu_of(text.format("50.00")) is True
    assert factory.machine_pool.cpu_of(text.format("49.99")) is False
    for bad in ("", "full avg10=90.00", "some avg10=x", "some avg60=1"):
        assert factory.machine_pool.cpu_of(bad) is None, bad


def _loadavg(value):
    def read():
        if isinstance(value, Exception):
            raise value
        return (value, value, value)

    return read


@pytest.mark.portable
@pytest.mark.parametrize("case", ["switch", "no-getloadavg", "raises", "nan", "inf"])
def test_cpu_reading_is_none_where_it_fails(monkeypatch, case) -> None:
    """366 R3: no reading under the suite's switch, with no `getloadavg` (Windows), when reading
    raises, or when the load is no finite number; else the load and whether CPU is stalled."""
    monkeypatch.delenv(factory.NO_CPU_READING, raising=False)
    monkeypatch.setattr(factory.os, "getloadavg", _loadavg(2.5), raising=False)
    monkeypatch.setattr(factory.sys, "platform", "darwin")
    assert factory.machine_pool.cpu_reading() == {"load": 2.5, "stalled": False}
    if case == "switch":
        monkeypatch.setenv(factory.NO_CPU_READING, "1")
    elif case == "no-getloadavg":
        monkeypatch.delattr(factory.os, "getloadavg")
    else:
        bad = {"raises": OSError("no"), "nan": float("nan"), "inf": float("inf")}[case]
        monkeypatch.setattr(factory.os, "getloadavg", _loadavg(bad))
    assert factory.machine_pool.cpu_reading() is None


@pytest.mark.real_cpu
def test_cpu_reading_runs_no_subprocess(monkeypatch) -> None:
    """366 R3: the reading is a syscall and, on Linux, a file: no subprocess, on this machine."""
    if not hasattr(os, "getloadavg"):
        pytest.skip("no load average on this platform")

    def refused(*a, **k):
        raise AssertionError("cpu_reading() started a subprocess")

    monkeypatch.setattr(factory.subprocess, "run", refused)
    monkeypatch.setattr(factory.subprocess, "Popen", refused)
    reading = factory.machine_pool.cpu_reading()
    assert reading is not None and reading["load"] >= 0 and isinstance(reading["stalled"], bool)


def test_the_suite_reads_no_cpu() -> None:
    """366 R15: every test not marked `real_cpu` runs with `SDLC_NO_CPU_READING=1`, so no gate a
    test starts, in its process or a child, reads this machine's CPU."""
    assert os.environ.get(factory.NO_CPU_READING) == "1"
    assert factory.machine_pool.cpu_reading() is None


def _history(root: Path) -> list[dict]:
    path = _common(root) / factory.MACHINE_HISTORY
    if not path.is_file():
        return []
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]


@pytest.mark.parametrize("recorded", [True, False])
def test_a_measured_block_adds_to_the_machine_history(tmp_path, monkeypatch, recorded) -> None:
    """366 R4: a block measured at both ends adds `{step, level, cores, at}` to the history in
    the git common dir, with or without a change `record`; the change's own use row is written
    as before."""
    root = _repo(tmp_path)
    record = tmp_path / "change"
    (record / "runs").mkdir(parents=True)
    _fake_resource(monkeypatch, [_Usage(10.0, 1), _Usage(14.0, 1)])
    clock = iter([100.0, 102.0])
    real = factory.time.monotonic
    monkeypatch.setattr(factory.machine_pool, "_use_start",
                        lambda: (factory.machine_pool._children_usage(), next(clock),
                                 factory._utc_now()))  # fmt: skip
    monkeypatch.setattr(factory.time, "monotonic", lambda: real())
    machine = factory.machine_pool.machine_of(4)
    with factory.machine_pool.machine_slots(root, machine, "008-x", "gate", "land",
                               record=record if recorded else None):  # fmt: skip
        monkeypatch.setattr(factory.time, "monotonic", lambda: next(clock))
    monkeypatch.setattr(factory.time, "monotonic", real)
    [row] = _history(root)
    assert set(row) == {"step", "level", "cores", "at"}, row
    assert (row["step"], row["level"], row["cores"]) == ("gate", "land", 2.0), row
    datetime.strptime(row["at"], "%Y-%m-%dT%H:%M:%SZ")
    assert len(_use_rows(record)) == (1 if recorded else 0)


def _end_block(
    monkeypatch, root: Path, record: Path, step: str, wall: float, cpu: float, ran: bool = False
) -> None:
    """Run `_use_end()` on a block of `step` that held for `wall` seconds and used `cpu`, its
    step saying its work ran to its end when `ran` (574)."""
    monkeypatch.setattr(factory.machine_pool, "_children_usage", lambda: (10.0 + cpu, 1))
    monkeypatch.setattr(factory.time, "monotonic", lambda: 1000.0)
    fields = {"step": step, "level": "normal", "kind": step, "share": 1, "weight": 1}
    factory.machine_pool._use_end(record, ((10.0, 1), 1000.0 - wall, factory._utc_now()), fields,
                     _common(root), ran=ran)  # fmt: skip


def test_a_block_under_the_floor_adds_no_history_row(tmp_path, monkeypatch) -> None:
    """375: a held block whose `wall` is under `HISTORY_MIN_WALL` adds no row to the machine's
    history, so a step that barely ran (a command that never started) can't pull its measure
    down; its use still reaches the change's `MACHINE_USE`. A block at the floor or past it adds
    its row as before."""
    assert factory.HISTORY_MIN_WALL == 2.0
    root = _repo(tmp_path)
    record = tmp_path / "change"
    (record / "runs").mkdir(parents=True)
    _end_block(monkeypatch, root, record, "gate", 0.05, 0.01)
    assert _history(root) == []
    _end_block(monkeypatch, root, record, "gate", factory.HISTORY_MIN_WALL, 4.0)
    _end_block(monkeypatch, root, record, "gate", 60.0, 240.0)
    assert [r["cores"] for r in _history(root)] == [2.0, 4.0]
    assert [r["wall"] for r in _use_rows(record)] == [0.05, 2.0, 60.0]


def test_instant_blocks_leave_the_measured_cores_as_they_were(tmp_path, monkeypatch) -> None:
    """375: a string of near-instant blocks, each an instant failure, leaves a step's
    `measured_cores()`, and so its fit weight, as it was."""
    root = _repo(tmp_path)
    _seed(root, "gate", "normal", 6.0)
    before = factory.machine_pool.measured_cores(_history(root), "gate", "normal")
    assert before == 6.0
    for _ in range(factory.HISTORY_ROWS):
        _end_block(monkeypatch, root, tmp_path / "none", "gate", 0.2, 0.0)
    assert factory.machine_pool.measured_cores(_history(root), "gate", "normal") == before


def test_a_short_block_that_ran_adds_its_history_row(tmp_path, monkeypatch) -> None:
    """574: a block under `HISTORY_MIN_WALL` whose step says its work ran to its end adds its row,
    its cores as measured; the same block unmarked adds none, as 375 meant."""
    root = _repo(tmp_path)
    _end_block(monkeypatch, root, tmp_path / "none", "accept", 0.5, 0.25)
    assert _history(root) == []
    _end_block(monkeypatch, root, tmp_path / "none", "accept", 0.5, 0.25, ran=True)
    [row] = _history(root)
    assert (row["step"], row["cores"]) == ("accept", 0.5), row
    assert set(row) == {"step", "level", "cores", "at"}, row


def _short_blocks(monkeypatch) -> None:
    """Every held block from here measures half a second of wall and none of CPU: under the
    floor (375)."""
    monkeypatch.setattr(factory.machine_pool, "_children_usage", lambda: (10.0, 1))
    monkeypatch.setattr(factory.machine_pool, "_use_start",
                        lambda: ((10.0, 1), factory.time.monotonic() - 0.5,
                                 factory._utc_now()))  # fmt: skip


def test_a_marked_block_that_raised_adds_no_history_row(tmp_path, monkeypatch) -> None:
    """574: through `machine_slots()`, a short block its caller marked as run adds its row; an
    unmarked one, and a marked one that raised, add none."""
    root = _repo(tmp_path)
    _short_blocks(monkeypatch)
    machine = factory.machine_pool.machine_of(4)
    held = {"kind": "accept", "level": "land", "step": "accept"}
    done: dict = {}
    with factory.machine_pool.machine_slots(root, machine, "008-x", **held, done=done):
        done["ran"] = True
    assert [r["step"] for r in _history(root)] == ["accept"]
    with factory.machine_pool.machine_slots(root, machine, "008-x", **held, done={}):
        pass
    done = {}
    slots = factory.machine_pool.machine_slots(root, machine, "008-x", **held, done=done)
    with pytest.raises(RuntimeError), slots:
        done["ran"] = True
        raise RuntimeError("the step failed")
    assert len(_history(root)) == 1


def _check(**fields) -> dict:
    return {"name": "It holds", "exit": 0, "passed": True, "timed_out": False, **fields}


@pytest.mark.parametrize(
    ("found", "ran"),
    [
        ({"checks": [_check(), _check(exit=1, passed=False)], "problems": []}, True),
        ({"checks": [_check(), _check(exit=None, timed_out=True)]}, False),
        ({"checks": [_check(exit=None, passed=False)]}, False),
        ({"checks": [], "problems": []}, False),
        ({"checks": [_check()], "problems": ["no checks.md"]}, False),
        ({}, False),
    ],
)
def test_accept_ran_only_when_every_check_gave_an_exit(found, ran) -> None:
    """574: an accept's checks ran to their end only when there were some, no problem stopped
    them, and each gave an exit, passed or failed: none timed out or never started."""
    assert factory.accept_ran(found) is ran


@pytest.mark.parametrize(("kind", "level"), [("accept", "land"), ("precheck", "normal")])
def test_short_accepts_that_ran_teach_the_history(tmp_path, capfd, monkeypatch, kind, level):
    """574: an `accept` or `precheck` whose checks all ran adds its history row however short; one
    with a check timed out adds none; after `HISTORY_MIN` such runs `measured_cores()` reads, and
    `fit_weight()` admits it at 1 slot, below its fixed weight."""
    root, _, _ = _step_change(tmp_path, monkeypatch, kind)
    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    _short_blocks(monkeypatch)
    stand_in = factory._sdlc

    def timed_out(args, cwd, **k):
        code, found, said = stand_in(args, cwd, **k)
        if args[0] == "accept":
            late = _check(exit=None, passed=False, timed_out=True, timeout=300)
            return 1, {"passed": False, "timed_out": True, "checks": [late]}, said
        return code, found, said

    monkeypatch.setattr(factory, "_sdlc", timed_out)
    STEPS[kind](root)
    assert _history(root) == [], capfd.readouterr()
    monkeypatch.setattr(factory, "_sdlc", stand_in)
    for _ in range(factory.HISTORY_MIN):
        assert STEPS[kind](root) == 0, capfd.readouterr()
    rows = _history(root)
    assert [(r["step"], r["level"]) for r in rows] == [(kind, level)] * factory.HISTORY_MIN
    cores = factory.machine_pool.measured_cores(rows, kind, level)
    assert cores is not None
    fixed = factory.run_records.step_weight("accept", 6)
    assert factory.machine_pool.fit_weight(cores, 6, fixed) == 1 < fixed


def test_history_trim_keeps_recent_rows_per_step(tmp_path, monkeypatch) -> None:
    """366 R4: past `HISTORY_BYTES` the history is rewritten keeping the last `HISTORY_ROWS`
    rows of each `(step, level)`, in order."""
    root = _repo(tmp_path)
    where = _common(root)
    rows = _hist("gate", "normal", [float(n) for n in range(30)])
    rows += _hist("agent", "normal", [float(n) for n in range(3)])
    rows += _hist("gate", "land", [float(n) for n in range(25)])
    (where / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\n" for r in rows))
    monkeypatch.setattr(factory, "HISTORY_BYTES", 100)
    factory.machine_pool._append_history(where, _hist("agent", "normal", [9.0])[0])
    kept = _history(root)
    by = {}
    for r in kept:
        by.setdefault((r["step"], r["level"]), []).append(r["cores"])
    assert by[("gate", "normal")] == [float(n) for n in range(10, 30)]
    assert by[("gate", "land")] == [float(n) for n in range(5, 25)]
    assert by[("agent", "normal")] == [0.0, 1.0, 2.0, 9.0]
    assert not list(where.glob(".sdlc-factory-tmp-*"))


def test_a_history_that_cannot_be_written_never_stops_a_step(tmp_path, monkeypatch) -> None:
    """366 R4: a history write that fails writes nothing and raises nothing: the step runs and
    its change's use row is written exactly as before."""
    root = _repo(tmp_path)
    record = tmp_path / "change"
    (record / "runs").mkdir(parents=True)
    _fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(3.0, 1)])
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
    monkeypatch.setattr(factory.machine_pool, "_use_start",
                        lambda: (factory.machine_pool._children_usage(), next(clock),
                                 factory._utc_now()))  # fmt: skip
    ran = []
    with factory.machine_pool.machine_slots(
        root, factory.machine_pool.machine_of(4), "008-x", "gate", record=record
    ):
        ran.append(1)
        monkeypatch.setattr(factory.time, "monotonic", lambda: next(clock))
    monkeypatch.setattr(factory.time, "monotonic", real_clock)
    assert ran and tried and _history(root) == []
    [row] = _use_rows(record)
    assert row["cpu"] == 2.0 and row["step"] == "gate", row


def test_a_record_append_never_follows_a_symlink(tmp_path) -> None:
    """409: an append to a record path that is a symlink raises `OSError`, which every caller
    drops: the file the link names is never written and the link is left alone. A plain file and
    a missing one are appended to as before."""
    outside = tmp_path / "outside.txt"
    outside.write_text("theirs\n", encoding="utf-8", newline="\n")
    record = tmp_path / "change" / "runs" / "use.jsonl"
    record.parent.mkdir(parents=True)
    try:
        record.symlink_to(outside)
    except OSError:
        pytest.skip("this platform can't make a symlink")
    with pytest.raises(OSError):
        factory._record_write(record, '{"a": 1}\n', append=True)
    assert outside.read_text(encoding="utf-8") == "theirs\n"
    assert record.is_symlink() and record.resolve() == outside.resolve()
    plain = tmp_path / "change" / "runs" / "new" / "plain.jsonl"
    factory._record_write(plain, '{"a": 1}\n', append=True)
    factory._record_write(plain, '{"b": 2}\n', append=True)
    assert plain.read_text(encoding="utf-8") == '{"a": 1}\n{"b": 2}\n'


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
        return value

    monkeypatch.setattr(factory.machine_pool, "cpu_reading", reading)
    return read


def _fit_pool(tmp_path: Path, monkeypatch) -> tuple[Path, dict]:
    """A pool of 10 slots on 10 cores, its waits short, and nothing measured yet."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 10)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    monkeypatch.setattr(factory, "CPU_POLL", 0.05)
    return root, factory.machine_pool.machine_of(10)


def _mine(root: Path, change: str) -> dict:
    [hold] = [h for h in _holds(root) if h["change"] == change]
    return hold


@pytest.mark.parametrize("case", ["no history", "too little", "no reading", "raises"])
def test_without_a_measure_or_a_reading_a_step_admits_by_fixed_weight(
    tmp_path, monkeypatch, capsys, case
) -> None:
    """366 R5: with no measure for its step and level, or no CPU reading as it enters, a step
    takes its fixed weight as today, holds it `by weight`, and reads no CPU past its entry."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    if case != "no history":
        _seed(root, "gate", "normal", 2.0, 4 if case == "too little" else 6)
    _seed(root, "gate", "land", 2.0)
    value = {"no reading": None, "raises": OSError("no reading")}.get(case, 9.0)
    read = _readings(monkeypatch, value)
    with factory.machine_pool.machine_slots(root, machine, "008-x", "gate") as (slot, waited):
        hold = _mine(root, "008-x")
    assert (slot, waited) == (0, 0.0)
    assert hold["weight"] == 7 and hold["admitted"] == "weight", hold
    assert hold["cores"] == factory.machine_pool.machine_share(7, 10), hold
    assert len(read) == (1 if case in ("no reading", "raises") else 0), read
    assert "cores" not in capsys.readouterr().err


def test_a_step_starts_when_its_cores_fit(tmp_path, monkeypatch) -> None:
    """366 R6: admitted by fit, a step's ticket and slots are its fit weight, and it starts at
    once while the load, or the cores the live holds declare, plus its own fit the cores."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, 3.0)
    with (
        factory.machine_pool.machine_slots(root, machine, "001-other", "agent"),
        factory.machine_pool.machine_slots(root, machine, "008-x", "gate") as (slot, waited),
    ):
        hold = _mine(root, "008-x")
    # 370 R2: a gate admitted by fit takes the slots past the turn first.
    assert waited == 0.0 and slot == 1
    assert (hold["weight"], hold["admitted"], hold["cores"]) == (2, "fit", 2.0), hold
    assert len(hold["slots"]) == 2


def test_a_step_waits_while_its_cores_dont_fit(tmp_path, monkeypatch, capsys) -> None:
    """366 R6: with another step holding, a step whose cores don't fit lets its slots go, says
    `cpu` on its ticket, says so once, reads again every `CPU_POLL`, and starts once they fit;
    a stalled CPU waits as a full one does."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    # It starts once its readings fit, never by giving up: a wait far past its three polls keeps a
    # loaded runner's slow poll from reading as a wait run out.
    monkeypatch.setattr(factory, "SLOT_WAIT", 10)
    _seed(root, "gate", "normal", 2.0)
    stalled = {"load": 0.0, "stalled": True}
    read = _readings(monkeypatch, 1.0, 9.5, stalled, 9.5, 1.0)
    noted, real = [], factory.machine_pool._note_cause
    monkeypatch.setattr(factory.machine_pool, "_note_cause",
                        lambda w, t, c, *r: noted.append(c) or real(w, t, c, *r))  # fmt: skip
    with (
        factory.machine_pool.machine_slots(root, machine, "001-other", "agent"),
        factory.machine_pool.machine_slots(root, machine, "008-x", "gate") as (slot, waited),
    ):
        hold = _mine(root, "008-x")
    assert waited > 0 and slot == 1 and hold["admitted"] == "fit", hold
    assert len(read) == 5 and noted == ["cpu"], (read, noted)
    err = capsys.readouterr().err
    said = "008-x: waiting for cores (1.0 of 10 reserved, load 9.5; this step needs 2.0)"
    assert err.count(said) == 1, err


def test_a_lone_step_never_waits_on_cpu(tmp_path, monkeypatch) -> None:
    """366 R7: with no other live hold in the pool, a step admitted by fit starts whatever the
    reading says: load from outside the factory never holds it back."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, {"load": 100.0, "stalled": True})
    with factory.machine_pool.machine_slots(root, machine, "008-x", "gate") as (_, waited):
        hold = _mine(root, "008-x")
    assert waited == 0.0 and hold["admitted"] == "fit", hold


def test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight(
    tmp_path, monkeypatch
) -> None:
    """366 R8: a step admitted by fit whose reading fails while it waits rewrites its ticket to
    its fixed weight and takes that, by weight, and never reads CPU again."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, "gate", "normal", 2.0)
    read = _readings(monkeypatch, 1.0, 9.5, None, 1.0)
    weights, real = [], factory.machine_pool.gate_queue_at

    def queue(where, mine=None):
        got = real(where, mine)
        weights.extend(t["weight"] for t in got if t["change"] == "008-x")
        return got

    monkeypatch.setattr(factory.machine_pool, "gate_queue_at", queue)
    with (
        factory.machine_pool.machine_slots(root, machine, "001-other", "agent"),
        factory.machine_pool.machine_slots(root, machine, "008-x", "gate") as (_, waited),
    ):
        hold = _mine(root, "008-x")
    assert waited > 0
    assert (hold["weight"], hold["admitted"]) == (7, "weight"), hold
    assert hold["cores"] == factory.machine_pool.machine_share(7, 10), hold
    assert weights[0] == 2 and weights[-1] == 7, weights
    assert read == [1.0, 9.5, None], read


def test_a_fallback_mid_wait_is_announced_once(tmp_path, monkeypatch, capsys) -> None:
    """411: a step that falls back to its fixed weight while it waits says so once, with its new
    slot count, on the channel its first wait line went to."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, 1.0, 9.5, None, 1.0)
    with (
        factory.machine_pool.machine_slots(root, machine, "001-other", "agent"),
        factory.machine_pool.machine_slots(root, machine, "008-x", "gate"),
    ):
        pass
    err = capsys.readouterr().err
    said = [ln for ln in err.splitlines() if "fixed weight" in ln]
    assert said == ["008-x: no CPU reading now, so this step waits on its fixed weight: "
                    "7 gate slots"], err  # fmt: skip


def test_a_cpu_wait_keeps_the_queue_order(tmp_path, monkeypatch) -> None:
    """366 R9: a step behind the head reads CPU while it could take a free slot, as it reads
    memory, and is never given the head's claim: it waits on the slots while its cores fit and on
    the cores while they don't, and takes nothing either way."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, "gate", "normal", 2.0)
    where = _common(root)
    with ExitStack() as stack:
        stack.enter_context(
            factory.machine_pool.machine_slots(root, machine, "001-other", "agent")
        )  # slot 9
        fds = [os.open(where / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
               for k in range(4, 9)]  # fmt: skip
        for fd in fds:
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)
        head = factory.machine_pool._take_ticket(where, "002-head", "land", 0, "gate", 7)
        stack.callback(factory.machine_pool._drop_ticket, where, *head)
        noted, real = [], factory.machine_pool._note_cause
        monkeypatch.setattr(factory.machine_pool, "_note_cause",
                            lambda w, t, c, *r: noted.append(c) or real(w, t, c, *r))  # fmt: skip
        # The head, a landing's gate of 7, is owed slots 0 to 3, the only ones free: this one
        # takes none of them, though its cores fit, and though they don't.
        for load, cause in ((0.0, "slots"), (9.5, "cpu")):
            noted.clear()
            read = _readings(monkeypatch, 0.0, load)
            with (
                pytest.raises(factory.SlotWaitExpired),
                factory.machine_pool.machine_slots(root, machine, "008-x"),
            ):
                raise AssertionError("it took the head's claim")
            assert noted == [cause] and len(read) > 1, (noted, read)
            assert [h["change"] for h in _holds(root)] == ["001-other"]


def test_a_cpu_wait_past_its_limit_is_a_slot_wait(tmp_path, monkeypatch) -> None:
    """366 R11: a CPU wait runs on the slot wait's clock; past it, `SlotWaitExpired` (never a
    memory wait), holding nothing, and its wait row counts the seconds under `pool`."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, 1.0, 9.5)
    record = tmp_path / "change"
    (record / "runs").mkdir(parents=True)  # a factory run's (374 R13)
    with factory.machine_pool.machine_slots(root, machine, "001-other", "agent"):
        with (
            pytest.raises(factory.SlotWaitExpired) as e,
            factory.machine_pool.machine_slots(root, machine, "008-x", record=record, step="gate"),
        ):
            raise AssertionError("it ran")
        assert [h["change"] for h in _holds(root)] == ["001-other"]
    assert not isinstance(e.value, factory.MemoryWaitExpired)
    assert "gate slots came free" in str(e.value)
    [row] = _rows(record)
    assert row["took"] is False and row["pool"] >= 0.2 and row["memory"] == 0, row


@pytest.mark.parametrize("kind", ["gate", "agent"])
def test_a_step_admitted_by_fit_is_told_its_fixed_share(tmp_path, capfd, monkeypatch, kind):
    """366 R10: a step admitted by fit is told the fixed weight's share in `SDLC_CPUS`, as one
    admitted by weight is."""
    root, told, seen = _step_change(tmp_path, monkeypatch, kind)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    _seed(root, kind, "normal", 1.0)
    _readings(monkeypatch, 0.0)
    holds, real = [], factory.machine_pool._take_hold
    monkeypatch.setattr(
        factory.machine_pool, "_take_hold", lambda w, h: holds.append(h) or real(w, h)
    )
    STEPS[kind](root)
    assert _ran(told, seen) == [SHARES[kind]], capfd.readouterr()
    assert [h["admitted"] for h in holds] == ["fit"], holds


def test_a_hold_says_how_it_was_admitted(tmp_path, monkeypatch) -> None:
    """366 R12: a hold carries `admitted` and `cores` (the measure under fit, the share under
    weight); a use row carries `admitted`; a hold an older writer left reads `by weight`, its
    cores estimated from its weight."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    record = tmp_path / "change"
    (record / "runs").mkdir(parents=True)
    _seed(root, "gate", "normal", 3.0)
    _readings(monkeypatch, 0.0)
    with factory.machine_pool.machine_slots(root, machine, "008-x", "gate", record=record):
        fit = _mine(root, "008-x")
    with factory.machine_pool.machine_slots(root, machine, "008-x", "agent", record=record):
        by_weight = _mine(root, "008-x")
    assert (fit["admitted"], fit["cores"], fit["weight"]) == ("fit", 3.0, 3), fit
    assert (by_weight["admitted"], by_weight["cores"]) == ("weight", 1), by_weight
    if factory.machine_pool._children_usage() is not None:  # no accounting writes no row (360 R5)
        assert [r["admitted"] for r in _use_rows(record)] == ["fit", "weight"]
    old = {"change": "009-old", "kind": "gate", "step": "gate", "weight": 4, "slots": [0, 1, 2, 3],
           "since": 1.0}  # fmt: skip
    got = RECORDS.read_hold(json.dumps(old))
    assert (got["admitted"], got["cores"]) == ("weight", None), got
    odd = RECORDS.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))
    assert (odd["admitted"], odd["cores"]) == ("weight", None), odd
    where = _common(root)
    (where / factory.run_records.HOLD_NAME.format("1-old")).write_text(json.dumps(old))
    fd = os.open(where / factory.run_records.HOLD_LOCK.format("1-old"), os.O_RDWR | os.O_CREAT)
    try:
        assert factory._try_lock(fd)
        # 10 cores times 4 of 10 slots: 4.0.
        assert factory.machine_pool._reserved_cores(where, 10) == 4.0
    finally:
        os.close(fd)


def _cpu_file(monkeypatch, tmp_path: Path, text: str | None) -> None:
    """Linux, its load 1.0, and its CPU PSI file holding `text` (None: no file)."""
    monkeypatch.delenv(factory.NO_CPU_READING, raising=False)
    monkeypatch.setattr(factory.sys, "platform", "linux")
    monkeypatch.setattr(factory.os, "getloadavg", _loadavg(1.0), raising=False)
    path = tmp_path / "pressure-cpu"
    if text is not None:
        path.write_text(text, encoding="utf-8", newline="\n")
    monkeypatch.setattr(factory, "CPU_PSI_FILE", path)


@pytest.mark.portable
@pytest.mark.parametrize(("avg10", "stalled"), [("50.00", True), ("49.99", False), (None, False)])
def test_on_linux_cpu_pressure_says_stalled(tmp_path, monkeypatch, avg10, stalled) -> None:
    """366 R3: on Linux the reading's `stalled` is the PSI file's `some avg10` of `CPU_PSI` or
    more; a file that can't be read is not stalled, and still a reading."""
    text = None if avg10 is None else f"some avg10={avg10} avg60=0 avg300=0 total=1\n"
    _cpu_file(monkeypatch, tmp_path, text)
    assert factory.machine_pool.cpu_reading() == {"load": 1.0, "stalled": stalled}


@contextmanager
def _declared(root: Path, holds: dict[str, dict]):
    """Each of `holds` (token: content) beside the slots, its lock held unless its token starts
    `dead`, as live and gone steps leave them; no slot is taken."""
    where, fds = _common(root), []
    try:
        for token, hold in holds.items():
            (where / factory.run_records.HOLD_NAME.format(token)).write_text(json.dumps(hold))
            fd = os.open(
                where / factory.run_records.HOLD_LOCK.format(token), os.O_RDWR | os.O_CREAT
            )
            fds.append(fd)
            if not token.startswith("dead"):
                assert factory._try_lock(fd)
        yield
    finally:
        for fd in fds:
            os.close(fd)


def _held_by(change: str, cores: float, kind: str = "gate", weight: int = 1) -> dict:
    return {"change": change, "kind": kind, "step": kind, "weight": weight, "slots": [5],
            "since": 1.0, "admitted": "fit", "cores": cores}  # fmt: skip


@pytest.mark.parametrize(("second", "waits"), [(4.0, True), (3.0, False)])
def test_declared_cores_count_above_the_load(tmp_path, monkeypatch, capsys, second, waits):
    """366 R6, R7: the cores in use are the larger of the load and the sum the live holds
    declare: with 5 and 4 declared on a load of 0, a step measured at 2 waits, saying `9.0 of 10
    reserved, load 0.0` (566); with 5 and 3 it fits exactly and starts; a dead hold declaring
    100 counts nothing."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, 0.0)
    holds = {"1-a": _held_by("001-a", 5.0), "1-b": _held_by("002-b", second),
             "dead-c": _held_by("003-c", 100.0)}  # fmt: skip
    with _declared(root, holds):
        if waits:
            with (
                pytest.raises(factory.SlotWaitExpired),
                factory.machine_pool.machine_slots(root, machine, "008-x"),
            ):
                raise AssertionError("it started past the cores")
        else:
            with factory.machine_pool.machine_slots(root, machine, "008-x") as (_, waited):
                assert waited == 0.0
    err = capsys.readouterr().err
    assert ("008-x: waiting for cores (9.0 of 10 reserved, load 0.0; this step needs 2.0)"
            in err) is waits  # fmt: skip


@pytest.mark.parametrize("others", [False, True])
def test_a_check_inside_an_agent_never_waits_on_cpu(tmp_path, monkeypatch, capsys, others):
    """366 R6, R7: a check inside an agent's session (`held > 0`) admitted by fit takes its fit
    weight less what its session holds and starts at once, whatever the reading, beside its own
    session's hold and beside another change's session waiting on its own check alike: the
    sessions wait on their checks, so a CPU wait between them would last until `SLOT_WAIT`."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, "check", "normal", 3.0)
    read = _readings(monkeypatch, 9.5)
    holds = {"1-own": _held_by("008-x", 4.0, "agent")}
    if others:
        holds["1-other"] = _held_by("009-y", 4.0, "agent")
    with (
        _declared(root, holds),
        factory.machine_pool.machine_slots(
            root, machine, "008-x", "gate", held=1, step="check"
        ) as (_, waited),
    ):
        [hold] = [h for h in _holds(root) if h["step"] == "check"]
    assert waited == 0.0 and hold["admitted"] == "fit", hold
    assert hold["weight"] == factory.machine_pool.fit_weight(3.0, 10, 7) - 1 == 2, hold
    assert len(read) == 1, "it read CPU past its entry"
    assert "cores" not in capsys.readouterr().err


def test_a_later_step_never_overtakes_a_head_waiting_for_cores(tmp_path, monkeypatch) -> None:
    """366 R6, R9: the cores a step ahead in line waits for on CPU count as in use for a step
    behind it, so a light agent that would fit beside the live holds alone waits rather than
    starting ahead of a landing's gate waiting for its cores; with no such head it starts."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    _seed(root, "agent", "normal", 2.0)
    _readings(monkeypatch, 0.0)
    where = _common(root)
    with _declared(root, {"1-a": _held_by("001-a", 5.0)}):
        _behind_a_head_waiting_for_cores(root, machine, where)
        with factory.machine_pool.machine_slots(root, machine, "008-x", "agent") as (_, waited):
            assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"


def test_a_lone_step_never_overtakes_a_head_waiting_for_cores(tmp_path, monkeypatch) -> None:
    """366 R7, R9: with no live hold in the pool, a step starts whatever the reading says only
    while no step ahead of it in line waits for cores: the head, about to start, goes first."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    _seed(root, "agent", "normal", 2.0)
    _readings(monkeypatch, 0.0)
    _behind_a_head_waiting_for_cores(root, machine, _common(root))
    assert _holds(root) == []
    with factory.machine_pool.machine_slots(root, machine, "008-x", "agent") as (_, waited):
        assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"


def _behind_a_head_waiting_for_cores(root: Path, machine: dict, where: Path) -> None:
    """Assert `008-x`'s agent, behind a landing's gate whose ticket says `cpu` and 4 cores, waits
    until `SLOT_WAIT` runs out rather than start ahead of it."""
    token, fd = factory.machine_pool._take_ticket(where, "002-head", "land", 0, "gate", 2)
    try:
        factory.machine_pool._note_ticket(where, token, cores=4.0)
        factory.machine_pool._note_cause(where, token, "cpu")
        with (
            pytest.raises(factory.SlotWaitExpired),
            factory.machine_pool.machine_slots(root, machine, "008-x", "agent"),
        ):
            raise AssertionError("it overtook the head waiting for its cores")
    finally:
        factory.machine_pool._drop_ticket(where, token, fd)


@pytest.mark.parametrize("live", [True, False], ids=["live hold", "no live hold"])
def test_a_step_never_counts_the_cores_a_step_behind_it_waits_for(
    tmp_path, monkeypatch, live
) -> None:
    """366 R6, R7, R9: only the steps ahead of a step in line count against it: a landing's
    agent with a `cpu`-waiting ticket behind it starts at once, with a live hold or none."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    _seed(root, "agent", "land", 2.0)
    _readings(monkeypatch, 0.0)
    where = _common(root)
    holds = {"1-a": _held_by("001-a", 5.0)} if live else {}
    token, fd = factory.machine_pool._take_ticket(where, "002-behind", "normal", 0, "gate", 2)
    try:
        factory.machine_pool._note_ticket(where, token, cores=4.0)
        factory.machine_pool._note_cause(where, token, "cpu")
        with (
            _declared(root, holds),
            factory.machine_pool.machine_slots(root, machine, "008-x", "agent", "land") as (
                _,
                waited,
            ),
        ):
            assert waited == 0.0 and _mine(root, "008-x")["admitted"] == "fit"
    finally:
        factory.machine_pool._drop_ticket(where, token, fd)


def test_a_step_waiting_for_cores_puts_them_in_its_ticket(tmp_path, monkeypatch) -> None:
    """366 R6: a step that begins to wait for cores writes the cores it waits for into its
    ticket beside its `cpu` cause, for the steps behind it to count."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, 0.0, 9.5)
    seen, real = [], factory.machine_pool._note_cause

    def note(where, token, cause, wait=None):
        real(where, token, cause, wait)
        seen.append(json.loads((where / factory.run_records.TICKET_NAME.format(token)).read_text()))

    monkeypatch.setattr(factory.machine_pool, "_note_cause", note)
    with (
        _declared(root, {"1-a": _held_by("001-a", 1.0)}),
        pytest.raises(factory.SlotWaitExpired),
        factory.machine_pool.machine_slots(root, machine, "008-x"),
    ):
        raise AssertionError("it ran")
    assert [(t["cause"], t["cores"]) for t in seen] == [("cpu", 2.0)], seen


# ---------------------------------------------------------------- 370: a fit gate in the pool


def test_two_gates_admitted_by_fit_run_at_once(tmp_path, monkeypatch, capsys) -> None:
    """370 R3: under the one turn, two gates admitted by fit whose cores fit together both
    start at once, neither waiting nor holding the turn, each held `fit`."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, 0.0)
    with (
        factory.machine_pool.machine_slots(root, machine, "001-a", "gate") as (_, first),
        factory.machine_pool.machine_slots(root, machine, "002-b", "gate") as (_, second),
    ):
        holds = _holds(root)
    assert first == second == 0.0
    assert [h["admitted"] for h in holds] == ["fit", "fit"], holds
    assert not any(0 in h["slots"] for h in holds), holds
    assert "waiting for" not in capsys.readouterr().err


def test_a_gate_on_its_fixed_weight_still_waits_for_a_turn(tmp_path, monkeypatch, capsys) -> None:
    """370 R4, 481: in a pool of 10 (one turn, a fixed gate 7 slots), a fixed gate and a fit gate
    both start, the fixed gate on the turn and the fit gate on none; with the turn held and nine
    slots free, a second gate on its fixed weight (no history at its level) waits for it."""
    root, _ = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    machine = factory.machine_pool.machine_of(10)
    _seed(root, "gate", "normal", 0.5)
    _readings(monkeypatch, 0.0)
    with ExitStack() as stack:
        for change, level in (("001-a", "land"), ("002-f", "normal")):
            _, waited = stack.enter_context(
                factory.machine_pool.machine_slots(root, machine, change, "gate", level)
            )
            assert waited == 0.0, change
        assert 0 in _mine(root, "001-a")["slots"] and len(_mine(root, "001-a")["slots"]) == 7
        fit = _mine(root, "002-f")
        assert fit["admitted"] == "fit" and 0 not in fit["slots"], fit
    with ExitStack() as stack:
        fd = os.open(_common(root) / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT)
        stack.callback(os.close, fd)
        assert factory._try_lock(fd)
        with (
            pytest.raises(factory.SlotWaitExpired),
            factory.machine_pool.machine_slots(root, machine, "009-d", "gate", "land"),
        ):
            raise AssertionError("a second gate on its fixed weight ran with no turn free")
    assert "009-d: waiting for 7 gate slots (1 of 10 in use)" in capsys.readouterr().err


def test_a_fit_gate_that_falls_back_needs_a_turn_again(tmp_path, monkeypatch, capsys) -> None:
    """370 R5: a fit gate whose reading fails while it waits rewrites its ticket's `turn` to
    true with its fixed weight, and from then on waits on the turn, held elsewhere."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, 1.0, None)
    turns, real = [], factory.machine_pool.gate_queue_at

    def queue(where, mine=None):
        got = real(where, mine)
        turns.extend(t["turn"] for t in got if t["change"] == "008-x")
        return got

    monkeypatch.setattr(factory.machine_pool, "gate_queue_at", queue)
    with ExitStack() as stack:
        fd = os.open(_common(root) / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT)
        stack.callback(os.close, fd)
        assert factory._try_lock(fd)
        with (
            pytest.raises(factory.SlotWaitExpired),
            factory.machine_pool.machine_slots(root, machine, "008-x", "gate"),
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
    took, real = [], factory.machine_pool._take_ticket

    def take(where, *args, **kwargs):
        token, fd = real(where, *args, **kwargs)
        took.append(
            json.loads((where / factory.run_records.TICKET_NAME.format(token)).read_text())["turn"]
        )
        return token, fd

    monkeypatch.setattr(factory.machine_pool, "_take_ticket", take)
    with factory.machine_pool.machine_slots(
        root, machine, "008-x", "gate", held=1, step="check"
    ) as (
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
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, 0.0)
    with ExitStack() as stack:
        _hold_all(stack, root, 10)
        with (
            pytest.raises(factory.SlotWaitExpired) as e,
            factory.machine_pool.machine_slots(root, machine, "008-x", "gate"),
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
        factory.machine_pool.machine_slots(root, machine, "001-a", "gate"),
        factory.machine_pool.machine_slots(root, machine, "002-b", "gate"),
    ):
        used = SDLC.machine_use(root, "main")
    assert used["by_admission"] == {"fit": 4, "weight": 0}, used


@pytest.mark.parametrize("kind", ["accept", "agent"])
def test_only_a_gate_admitted_by_fit_skips_its_turn(tmp_path, monkeypatch, kind) -> None:
    """370 R1: an `accept` or an agent admitted by fit writes `turn: true`; only a gate the cores
    check governs writes `false`."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, kind, "normal", 1.0)
    _readings(monkeypatch, 0.0)
    took, real = [], factory.machine_pool._take_ticket

    def take(where, *args, **kwargs):
        token, fd = real(where, *args, **kwargs)
        took.append(
            json.loads((where / factory.run_records.TICKET_NAME.format(token)).read_text())["turn"]
        )
        return token, fd

    monkeypatch.setattr(factory.machine_pool, "_take_ticket", take)
    with factory.machine_pool.machine_slots(root, machine, "008-x", kind):
        assert _mine(root, "008-x")["admitted"] == "fit"
    assert took == [True], took


def test_a_fit_gate_with_the_turn_held_still_reads_memory(tmp_path, monkeypatch) -> None:
    """370 R2, 317: a fit gate, with the turn held and the slots past it free but claimed by a
    ticket ahead, could take them, so it reads memory as a step behind the head does; it waits on
    the slots and takes nothing."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    _seed(root, "gate", "normal", 2.0)
    _readings(monkeypatch, 0.0)
    reads = []
    monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: reads.append(1) or False)
    where = _common(root)
    with ExitStack() as stack:
        fd = os.open(where / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT)
        stack.callback(os.close, fd)
        assert factory._try_lock(fd)
        head = factory.machine_pool._take_ticket(where, "002-head", "land", 0, "accept", 9)
        stack.callback(factory.machine_pool._drop_ticket, where, *head)
        with (
            pytest.raises(factory.SlotWaitExpired) as e,
            factory.machine_pool.machine_slots(root, machine, "008-x", "gate"),
        ):
            raise AssertionError("it took the head's claim")
    assert not isinstance(e.value, factory.MemoryWaitExpired)
    assert reads and _holds(root) == [], reads


@pytest.mark.portable
def test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind() -> None:
    """370 D1: a fit gate ahead in line waiting for cores keeps a free turn from every ticket
    behind it, as it did when it held a turn, so a fixed gate behind never starts first; waiting on
    anything else, or with no free turn, it keeps nothing past its own slots."""
    fixed = _tt("g", "gate", 7, True)
    every = set(range(10))
    for cause, starts in (("cpu", False), ("slots", True), (None, True)):
        ahead = {**_tt("f", "gate", 2, False), "cause": cause}
        plan = RECORDS.take_plan([ahead, fixed], "g", every, 10)
        assert (plan is not None) is starts, (cause, plan)
    ahead = {**_tt("f", "gate", 2, False), "cause": "cpu"}
    # An accept behind can't take the turn either; it takes from the rest.
    assert RECORDS.take_plan([ahead, _t("c", "accept", 7)], "c", every, 10) == list(range(3, 10))
    assert RECORDS.take_plan([ahead, _t("c", "accept", 8)], "c", every, 10) is None
    # A gate needing a turn ahead of it is untouched: it already holds the turn back.
    held = {**_tt("h", "gate", 2, True), "cause": "cpu"}
    assert RECORDS.take_plan([held, _t("c", "accept", 8)], "c", every, 10) == list(range(2, 10))


@pytest.mark.portable
def test_a_nested_check_passes_a_gate_waiting_on_cores() -> None:
    """476: a check inside an agent's session (`strict`) behind a fit gate waiting for cores
    takes the turn and the slots the gate would claim: the gate can't start before it, since the
    session waiting on the check holds cores the gate waits for. A step that isn't nested waits
    behind the same gate, as 370 D1 says."""
    # The 2026-12-19 pool: 10 slots, the agent's command on slot 9, a fit gate of 6 ahead.
    free = set(range(9))
    ahead = {**_tt("f", "gate", 6, False), "cause": "cpu"}
    check = _t("c", "gate", 6)
    assert RECORDS.take_plan([ahead, check], "c", free, 10, strict=True) == list(range(6))
    assert RECORDS.take_plan([ahead, check], "c", free, 10) is None, "370 D1, not nested"
    # Waiting on slots or memory, or not waiting yet, the fit gate still claims what fits now.
    for cause in ("slots", "memory", None):
        waiting = {**ahead, "cause": cause}
        assert RECORDS.take_plan([waiting, check], "c", free, 10, strict=True) is None, cause
    # D5: any ticket waiting on cores, an agent command among them, claims nothing from it.
    free = {0, 1, 2, 3, 4, 9}
    agent = {**_t("a", "agent", 1), "cause": "cpu"}
    plan = RECORDS.take_plan([agent, check], "c", free, 10, strict=True)
    assert plan == [0, 1, 2, 3, 4, 9], plan
    assert RECORDS.take_plan([agent, check], "c", free, 10) is None, "not nested"
    assert RECORDS.take_plan([{**agent, "cause": None}, check], "c", free, 10, strict=True) is None


def test_the_nested_check_deadlock_of_2026_12_19_clears(tmp_path, monkeypatch) -> None:
    """476: one agent command holding a slot and declaring most of the cores, a fit gate queued
    ahead waiting on `cpu` for them, and the check that command runs behind it: the check is
    admitted at once rather than waiting out `SLOT_WAIT`, and the gate starts once the command
    ends."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "CPU_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    _seed(root, "command", "normal", 5.8)
    _seed(root, "gate", "normal", 5.7)
    _readings(monkeypatch, 4.0)
    where = _common(root)
    gate: dict = {}
    command_on = threading.Event()

    def run_gate() -> None:
        try:
            with factory.machine_pool.machine_slots(root, machine, "471-x", "gate", wait=10) as (
                _,
                waited,
            ):
                gate.update(waited=waited, command_on=command_on.is_set())
        except Exception as e:  # the assertions below say what went wrong
            gate["error"] = e

    thread = threading.Thread(target=run_gate)
    with ExitStack() as stack:
        # Joined only once the command's hold is gone: the stack runs its exits last first.
        stack.callback(lambda: thread.is_alive() and thread.join(15))
        stack.enter_context(factory.command_hold(root, machine, "470-x"))
        command_on.set()
        thread.start()
        for _ in range(500):
            queue = factory.machine_pool.gate_queue_at(where)
            if any(t["change"] == "471-x" and t.get("cause") == "cpu" for t in queue):
                break
            threading.Event().wait(0.01)
        else:
            raise AssertionError("the gate never waited on cores")
        check = factory.machine_pool.machine_slots(
            root, machine, "470-x", "gate", held=1, step="check"
        )
        with check as (slot, waited):
            assert slot == 0 and waited == 0.0, (slot, waited)
        assert "waited" not in gate, "the gate started while the command still held its cores"
        command_on.clear()
        stack.close()
    assert "error" not in gate and gate.get("command_on") is False, gate


def test_a_nested_check_never_waits_on_cores(tmp_path, monkeypatch, capsys) -> None:
    """476: a check inside an agent's session, admitted by fit, starts while the live holds'
    declared cores (its own session's command among them) and its own pass the machine: it never
    counts its session's hold as cores in use, nor waits on a cores check at all."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    _seed(root, "command", "normal", 5.8)
    _seed(root, "check", "normal", 5.0)
    read = _readings(monkeypatch, 4.0)
    with factory.command_hold(root, machine, "470-x"):
        before = len(read)
        check = factory.machine_pool.machine_slots(
            root, machine, "470-x", "gate", held=1, step="check"
        )
        with check as (_, w):
            hold = [h for h in _holds(root) if h["step"] == "check"]
    assert w == 0.0 and hold and hold[0]["admitted"] == "fit", hold
    assert len(read) == before + 1, "one reading as it entered; none for a cores check"
    assert "waiting for cores" not in capsys.readouterr().err


def test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores(
    tmp_path, monkeypatch
) -> None:
    """370 D1: behind a landing's fit gate whose ticket says `cpu`, a gate with no history waits
    rather than start on the free turn; it holds nothing."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    where = _common(root)
    token, fd = factory.machine_pool._take_ticket(where, "002-head", "land", 0, "gate", 2, False)
    try:
        factory.machine_pool._note_ticket(where, token, cores=4.0)
        factory.machine_pool._note_cause(where, token, "cpu")
        with (
            pytest.raises(factory.SlotWaitExpired),
            factory.machine_pool.machine_slots(root, machine, "008-x", "gate"),
        ):
            raise AssertionError("it started ahead of the landing's gate waiting for cores")
    finally:
        factory.machine_pool._drop_ticket(where, token, fd)
    assert _holds(root) == []


# ---------------------------------------------------------------- 419 R11: an unrun reply's mend


def _unrun_round(root: Path) -> Path:
    """Round 1 reviewed, its code reviewer's reply listed in a vouched `runs/unrun`, its session
    one to resume: the folder."""
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    reply = folder / "reviews" / "round-1" / "code.md"
    factory._note_unrun(root, folder, reply, "3 of 3 commands refused for room")
    (folder / "runs" / "reviewer-code.sessions").write_text("s-code\n", encoding="utf-8")
    return folder


def _mended_stream() -> str:
    """A session that ran `git diff` and replied with a verdict, as `claude` streams it."""
    use = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": "git diff"}}
    done = {"type": "tool_result", "tool_use_id": "toolu_1", "content": "diff", "is_error": False}
    text = {"type": "text", "text": "VERDICT: PASS\n\nThe diff holds each requirement."}
    events = [
        {"type": "assistant", "message": {"content": [use]}, "parent_tool_use_id": None},
        {"type": "user", "message": {"content": [done]}, "parent_tool_use_id": None},
        {"type": "assistant", "message": {"content": [text]}, "parent_tool_use_id": None},
        {"type": "result", "subtype": "success", "is_error": False, "result": "x"},
    ]
    return "\n".join(json.dumps(e) for e in events) + "\n"


def test_an_unrun_mend_holds_its_session_whole(tmp_path, capsys, monkeypatch, slots_on) -> None:
    """419 R11: with per-command holds on, the mend of a reply whose commands were refused for
    room holds an agent's weight for its whole session: its env names no
    `CLAUDE_CODE_SHELL_PREFIX` and carries `SDLC_MACHINE_HELD`, so none of its commands can exit
    75 for room; it is told the `unrun` part, resumes its own session, and records `unrun` as its
    cause. Its session ran its commands, so its line leaves `runs/unrun`."""
    root = _pool(tmp_path, monkeypatch)
    folder = _unrun_round(root)
    assert factory.command_slots(root, NAME, "normal", folder) is not None, "per command is on"

    def during(env):
        return {"weight": factory.AGENT_HOLD["weight"], "holds": _holds(root)}

    calls = _real_session(monkeypatch, _mended_stream(), during)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
    assert code == 0 and "problem" not in out, out
    [call] = calls
    assert factory.SHELL_PREFIX_ENV not in call["env"], "no wrapper: no command refused for room"
    assert call["env"][factory.MACHINE_HELD] == str(call["during"]["weight"])
    assert call["during"]["weight"] > 0 and call["during"]["holds"], "the weight held, whole"
    argv = call["argv"]
    before = factory.prompt_part("common", "before", fork=factory._fork(root, "mend"))
    assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun") + "\n\n" + before
    assert argv[argv.index("--resume") + 1] == "s-code"
    assert (folder / factory.run_records.MEND_CAUSES).read_text(
        encoding="utf-8"
    ) == "code 1 unrun\n"
    assert (folder / factory.run_records.UNRUN).read_text(encoding="utf-8") == ""


def test_an_unrun_mend_past_its_wait_spends_nothing(
    tmp_path, capsys, monkeypatch, slots_on
) -> None:
    """419 R11: with every slot held past `SLOT_WAIT`, the unrun mend runs no session and records
    no mend and no cause, so the next run of the same step waits again."""
    root = _pool(tmp_path, monkeypatch)
    folder = _unrun_round(root)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    calls = _real_session(monkeypatch, _mended_stream())
    with ExitStack() as stack:
        _hold_slots(stack, root, range(4))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
    assert code == 1 and "no agent session ran" in out["problem"], out
    assert calls == []
    assert (
        not (folder / factory.run_records.MENDED).exists()
        and not (folder / factory.run_records.MEND_CAUSES).exists()
    )
    out = _run(capsys, factory.cmd_verdicts, root, "008", None)[1]
    assert (out["way"], out["mend"]) == ("mend", ["code"]), out


# ---------------------------------------------------------------- 468: the factory's own share


MACOS_PS = """\
    0     0      0 kernel_task
    1     0  20480 /sbin/launchd
  300     1 8388608 /usr/sbin/examplecached
  301     1   4096 /Applications/Example App.app/Contents/MacOS/Example App Helper
  400     1   2048 /usr/bin/python3
  401   400 153600 /opt/bin/claude
  402   401   1024 /bin/zsh
"""
LINUX_PS = """\
      1       0  10240 systemd
    900       1 524288 examplecached
   1000       1   4096 python3
   1001    1000  65536 claude
"""


@pytest.mark.portable
def test_processes_of_reads_a_macos_list() -> None:
    """468 R1: each line's pid, ppid, rss in bytes and the last part of `comm`, spaces kept."""
    found = factory.machine_pool.processes_of(MACOS_PS)
    assert len(found) == 7, found
    by_pid = {p["pid"]: p for p in found}
    assert by_pid[300] == {"pid": 300, "ppid": 1, "bytes": 8388608 * 1024, "name": "examplecached"}
    assert by_pid[301]["name"] == "Example App Helper", by_pid[301]
    assert by_pid[402] == {"pid": 402, "ppid": 401, "bytes": 1024 * 1024, "name": "zsh"}


@pytest.mark.portable
def test_processes_of_reads_a_linux_list() -> None:
    """468 R1: Linux's short names read as they are."""
    found = factory.machine_pool.processes_of(LINUX_PS)
    assert [(p["pid"], p["ppid"], p["name"]) for p in found] == [
        (1, 0, "systemd"), (900, 1, "examplecached"), (1000, 1, "python3"), (1001, 1000, "claude"),
    ]  # fmt: skip
    assert found[1]["bytes"] == 524288 * 1024


@pytest.mark.portable
def test_processes_of_skips_what_wont_parse() -> None:
    """468 R1: a bad line is skipped, never raised; text with no line that parses is None; a
    name loses its control characters and is cut to `PROCESS_NAME_CUT`."""
    text = "garbage\n  12  x  40 bad\n  13 1 -\n" + "  14 1 8 /bin/ok\n"
    assert [p["pid"] for p in factory.machine_pool.processes_of(text)] == [14]
    for none in ("", "garbage\nmore garbage\n", "  12 1\n", "PID PPID RSS COMM\n"):
        assert factory.machine_pool.processes_of(none) is None, none
    long = "  15 1 8 /bin/" + "e\x1b[31mx\x85" + "a" * 100 + "\n"
    (p,) = factory.machine_pool.processes_of(long)
    assert factory.run_records.PROCESS_NAME_CUT == 64 and len(p["name"]) == 64, p
    assert p["name"].startswith("e[31mx") and not factory.run_records.CONTROL_RE.search(
        p["name"]
    ), p


@pytest.mark.portable
def test_memory_split_counts_a_roots_descendants_as_own() -> None:
    """468 R2: a root and every process under it are own, a grandchild included; the largest of
    the rest is outside, by name and bytes."""
    found = factory.machine_pool.processes_of(MACOS_PS)
    split = factory.machine_pool.memory_split(found, {400})
    assert split["own"] == (2048 + 153600 + 1024) * 1024, split
    assert split["outside"] == {"name": "examplecached", "bytes": 8388608 * 1024}, split
    # A root missing from the list adds nothing.
    assert factory.machine_pool.memory_split(found, {400, 99999})["own"] == split["own"]
    assert factory.machine_pool.memory_split(found, set())["own"] == 0


@pytest.mark.portable
def test_memory_split_never_names_pid_0_and_ties_go_to_the_lowest_pid() -> None:
    """468 R2: pid 0 is never outside, however large; a tie goes to the lowest pid; nothing left
    is None."""
    procs = [
        {"pid": 0, "ppid": 0, "bytes": 10**12, "name": "kernel_task"},
        {"pid": 9, "ppid": 1, "bytes": 500, "name": "second"},
        {"pid": 7, "ppid": 1, "bytes": 500, "name": "first"},
    ]
    assert factory.machine_pool.memory_split(procs, set())["outside"] == {
        "name": "first",
        "bytes": 500,
    }
    assert factory.machine_pool.memory_split(procs[:1], set())["outside"] is None


@pytest.mark.portable
def test_memory_split_ends_on_a_ppid_cycle() -> None:
    """468 R2: a `ppid` cycle still ends, each process counted once."""
    procs = [
        {"pid": 5, "ppid": 6, "bytes": 100, "name": "a"},
        {"pid": 6, "ppid": 5, "bytes": 200, "name": "b"},
        {"pid": 7, "ppid": 7, "bytes": 50, "name": "c"},
    ]
    assert factory.machine_pool.memory_split(procs, {5, 7}) == {"own": 350, "outside": None}


GB = 2**30


def _reading(**over) -> dict:
    """A reading under pressure on a 16 GB machine, 8 GB outside, 1 GB the factory's own."""
    out = {"pressure": True, "mem_wanted": 18 * GB, "mem_has": 16 * GB, "mem_own": GB,
           "mem_outside": {"name": "examplecached", "bytes": 8 * GB}}  # fmt: skip
    return {**out, **over}


@pytest.mark.portable
@pytest.mark.parametrize(
    ("over", "outside"),
    [
        ({}, True),
        ({"pressure": False}, False),
        ({"pressure": None}, False),
        # The factory's own gates hold most of it: freeing them would clear it.
        ({"mem_own": 10 * GB, "mem_outside": {"name": "x", "bytes": 3 * GB}}, False),
        # Freeing the factory's own leaves wanted under has.
        ({"mem_own": 3 * GB}, False),
        # One process outside holds no more than the whole factory.
        (
            {
                "mem_own": 3 * GB,
                "mem_wanted": 30 * GB,
                "mem_outside": {"name": "x", "bytes": 3 * GB},
            },
            False,
        ),
        # Linux PSI pressure with wanted under has.
        ({"mem_wanted": 12 * GB, "mem_own": 0}, False),
        ({"mem_wanted": None}, False),
        ({"mem_has": None}, False),
        ({"mem_own": None}, False),
        ({"mem_outside": None}, False),
        ({"mem_outside": {"name": "x"}}, False),
        ({"mem_own": True}, False),
    ],
)
def test_outside_pressure_table(over, outside) -> None:
    """468 R5: outside only under pressure, every figure read, wanted past has with the factory's
    own freed, and one outside process holding more than the factory."""
    assert factory.machine_pool.outside_pressure(_reading(**over)) is outside
    assert factory.machine_pool.outside_pressure(None) is False


def test_factory_roots_are_the_live_holds_and_busy_locks(tmp_path) -> None:
    """468 R3: each live hold's token pid and each live busy lock's pid are roots; a dead one of
    either adds none."""
    root = _change(tmp_path)
    where = _common(root)
    hold = {"change": NAME, "kind": "gate", "step": "gate", "weight": 1, "slots": [0], "since": 1}
    token, fd = factory.machine_pool._take_hold(where, hold)
    assert token and token.split("-")[0] == str(os.getpid())
    (where / factory.run_records.HOLD_NAME.format("4242-deadbeef")).write_text(json.dumps(hold))
    (where / factory.run_records.HOLD_LOCK.format("4242-deadbeef")).write_text("")
    (where / factory.run_records.BUSY_NAME.format(NAME, "dead")).write_text("4343")
    try:
        assert factory.machine_pool._factory_roots(where) == {os.getpid()}
        os.close(fd)
        (where / factory.run_records.HOLD_LOCK.format(token)).unlink()
        assert factory.machine_pool._factory_roots(where) == set()
        with factory._busy(root, "008"):
            texts = {
                p.read_text(encoding="utf-8")
                for p in where.glob(factory.run_records.BUSY_GLOB.format(NAME))
            }
            assert texts == {"4343", str(os.getpid())}, texts
            assert factory.machine_pool._factory_roots(where) == {os.getpid()}
        assert factory.machine_pool._factory_roots(where) == set()
    finally:
        with suppress(OSError):
            os.close(fd)


def test_a_failed_pid_write_leaves_the_busy_lock_held(tmp_path, monkeypatch) -> None:
    """468 R3: a write that fails leaves the busy lock held, its file as it was."""
    root = _change(tmp_path)
    where = _common(root)
    real = os.write

    def fails(fd, data):
        raise OSError("disk full")

    monkeypatch.setattr(factory.os, "write", fails)
    with factory._busy(root, "008"):
        (lock,) = where.glob(factory.run_records.BUSY_GLOB.format(NAME))
        assert lock.read_text(encoding="utf-8") == "" and factory._ticket_alive(lock)
    monkeypatch.setattr(factory.os, "write", real)


def test_both_take_holds_write_a_pid_token(tmp_path) -> None:
    """468 R3: `factory.py`'s and `sdlc.py`'s `_take_hold()` each name a hold `<pid>-<hex>`, this
    process's pid first, run rather than read (502 R11)."""
    for name, take in (("factory", factory.machine_pool._take_hold), ("sdlc", SDLC._take_hold)):
        where = tmp_path / name
        where.mkdir()
        token, fd = take(where, {"change": "008-x", "kind": "gate"})
        try:
            assert token and fd is not None, name
            pid, hexed = token.split("-")
            assert pid == str(os.getpid()), (name, token)
            assert len(hexed) == 8 and set(hexed) <= set("0123456789abcdef"), (name, token)
            assert (where / factory.run_records.HOLD_NAME.format(token)).is_file(), name
        finally:
            os.close(fd)


def _pressured(monkeypatch, pressure, procs) -> list[int]:
    """Stand-ins for the reading: `pressure`, the figures of `_reading()`, and `procs` as the
    process list, counting its calls."""
    calls = []
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: pressure)
    figures = {"wanted": 18 * GB, "has": 16 * GB, "parts": {}, "critical": False}
    monkeypatch.setattr(factory.machine_pool, "memory_figures", lambda: figures)

    def listed():
        calls.append(1)
        if isinstance(procs, Exception):
            raise procs
        return procs

    monkeypatch.setattr(factory.machine_pool, "process_list", listed)
    return calls


def test_the_reading_reads_no_processes_without_pressure(tmp_path, monkeypatch) -> None:
    """468 R4: with no pressure, `ps` never runs and the reading has no `mem_own`."""
    root = _repo(tmp_path)
    for pressure in (False, None):
        calls = _pressured(monkeypatch, pressure, factory.machine_pool.processes_of(MACOS_PS))
        assert factory.machine_pool._read_memory(_common(root)) is False
        assert calls == [] and "mem_own" not in _kept(root) and "mem_outside" not in _kept(root)


def test_the_reading_keeps_the_split_under_pressure(tmp_path, monkeypatch) -> None:
    """468 R4: under pressure, with a list, `mem_own` and `mem_outside` are kept, the roots the
    factory's live steps; the kept dict is the caller's too."""
    root = _repo(tmp_path)
    procs = factory.machine_pool.processes_of(MACOS_PS)
    _pressured(monkeypatch, True, procs)
    monkeypatch.setattr(factory.machine_pool, "_factory_roots", lambda where: {400})
    assert factory.machine_pool._read_memory(_common(root)) is True
    kept = _kept(root)
    assert kept["mem_own"] == (2048 + 153600 + 1024) * 1024, kept
    assert kept["mem_outside"] == {"name": "examplecached", "bytes": 8388608 * 1024}, kept
    assert factory._LAST_READING["reading"] == kept


def test_a_failed_process_list_changes_nothing_else(tmp_path, monkeypatch) -> None:
    """468 R4: a list that raises or reads None leaves the two fields out and the rest of the
    reading as it was, the step admitted all the same."""
    root = _repo(tmp_path)
    for procs in (None, OSError("no ps")):
        _pressured(monkeypatch, True, procs)
        assert factory.machine_pool._read_memory(_common(root)) is True
        kept = _kept(root)
        assert "mem_own" not in kept and "mem_outside" not in kept, kept
        assert kept["pressure"] is True and kept["mem_wanted"] == 18 * GB


def test_process_list_runs_nothing_on_windows_or_under_the_switch(monkeypatch) -> None:
    """468 R4: on `win32`, or while `NO_MEMORY_READING` is `1`, `process_list()` runs nothing
    and gives None; a failing `ps` gives None, never a raise."""
    ran = []
    monkeypatch.setattr(factory.subprocess, "run", lambda *a, **k: ran.append(a) or 1 / 0)
    monkeypatch.delenv(factory.NO_MEMORY_READING, raising=False)
    monkeypatch.setattr(factory.sys, "platform", "win32")
    assert factory.machine_pool.process_list() is None and ran == []
    monkeypatch.setenv(factory.NO_MEMORY_READING, "1")
    monkeypatch.setattr(factory.sys, "platform", "darwin")
    assert factory.machine_pool.process_list() is None and ran == []
    monkeypatch.delenv(factory.NO_MEMORY_READING)
    assert factory.machine_pool.process_list() is None and len(ran) == 1, "a raise is no list"
    assert ran[0][0] == list(factory.PROCESS_LIST), ran


def test_process_list_reads_ps(monkeypatch) -> None:
    """468 R4: on macOS and Linux, one `ps` with no shell and no stdin, in `FIGURES_TIMEOUT`."""
    seen = {}

    def run(argv, **kw):
        seen.update(argv=argv, **kw)
        return subprocess.CompletedProcess(argv, 0, LINUX_PS, "")

    monkeypatch.setattr(factory.subprocess, "run", run)
    monkeypatch.delenv(factory.NO_MEMORY_READING, raising=False)
    monkeypatch.setattr(factory.sys, "platform", "linux")
    assert [p["pid"] for p in factory.machine_pool.process_list()] == [1, 900, 1000, 1001]
    assert seen["argv"] == ["ps", "-A", "-o", "pid=,ppid=,rss=,comm="]
    assert seen["stdin"] is subprocess.DEVNULL and seen["timeout"] == factory.FIGURES_TIMEOUT
    assert "shell" not in seen and seen["encoding"] == "utf-8"
    monkeypatch.setattr(
        factory.subprocess,
        "run",
        lambda argv, **kw: subprocess.CompletedProcess(argv, 1, LINUX_PS, ""),
    )
    assert factory.machine_pool.process_list() is None, "a non-zero exit is no list"


# ---------------------------------------------------------------- 566: commands sized by kind


@pytest.mark.portable
@pytest.mark.parametrize(("command", "kind"), [
    ("./check.sh", "suite"),
    ("cd /x && bash check.sh 2>&1 | tail -5", "suite"),
    ("uv run --quiet --script /p/plugins/factory/scripts/factory.py check 566", "suite"),
    ("uv run --group dev pytest -q", "suite"),
    ("uv run --group dev pytest -q -n auto --dist worksteal", "suite"),
    ("uv run --group dev pytest tests/test_x.py -nauto", "suite"),
    ("python -m pytest -k drafts", "suite"),
    ("uv run --group dev pytest -q -m portable", "suite"),
    ("pytest > out.txt", "suite"),
    ("pytest -q 2>&1 | tail", "suite"),
    ("pytest -q >> /tmp/out/run.log 2> /tmp/err.log", "suite"),
    ("pytest -q --cov src", "suite"),
    ("pytest --junitxml r.xml", "suite"),
    ("pytest tests -q", "suite"),
    ("pytest tests/test_x.py > /tmp/out.txt", "small"),
    ("uv run --group dev pytest tests/test_x.py -q -n 1", "small"),
    ("uv run --group dev pytest tests/test_x.py::test_y -q", "small"),
    ("uv run --group dev pytest -n 0 tests/test_x.py", "small"),
    ("uv run --group dev ruff check .", "small"),
    ("git status --short", "small"),
    ("uv run --quiet --script /p/plugins/factory/scripts/factory.py checks 566", "small"),
    ("echo 'unclosed", "small"),
])  # fmt: skip
def test_command_kind_sorts_a_suite_from_a_small_command(command, kind) -> None:
    """566: a command that runs the whole suite (`check.sh`, `factory.py check`, or `pytest` given
    no test path or more than one worker by `-n`) is a `suite`, every other a `small` one, read
    as the Bash tool hands it (`eval`'d) and bare."""
    assert factory.command_kind(command) == kind
    assert factory.command_kind(_tool(command)) == kind


def _sized(level: str, size: str | None, cores: list[float]) -> list[dict]:
    """`command` history rows at `level`, each tagged `size` unless it is None, as today's are."""
    rows = _hist("command", level, cores)
    return [{**r, "size": size} if size else r for r in rows]


@pytest.mark.portable
def test_measured_cores_counts_by_size() -> None:
    """566: a command's measure reads its own kind's rows: a `small` one only rows tagged small,
    a `suite` its own and the untagged `command` rows written before sizes, so it keeps the
    conservative estimate from its first run; a kind with too few rows measures nothing, and so
    takes the fixed weight. Unsized, a step reads only untagged rows, as before."""
    pool = factory.machine_pool
    rows = _sized("normal", None, [10.0] * 6) + _sized("normal", "small", [1.0] * 6)
    assert pool.measured_cores(rows, "command", "normal", "small") == 1.0
    assert pool.measured_cores(rows, "command", "normal", "suite") == 10.0
    assert pool.measured_cores(rows, "command", "normal") == 10.0
    assert pool.measured_cores(_sized("normal", None, [10.0] * 6), "command", "normal",
                               "small") is None  # fmt: skip
    rows += _sized("normal", "suite", [8.0] * 20)
    assert pool.measured_cores(rows, "command", "normal", "suite") == 8.0
    assert pool.measured_cores(rows, "command", "normal") == 10.0


# 26 `command` rows in a row of the machine's history on 2026-12-25, the intent's day, in order:
# the shared key's last 20 then gave every command 10.11 cores.
DAY = [0.995, 0.987, 0.975, 0.485, 0.556, 0.704, 8.843, 10.292, 0.885, 0.844, 0.83, 10.613,
       10.11, 0.872, 0.917, 0.901, 0.936, 0.841, 0.996, 0.995, 0.966, 0.875, 1.005, 1.558, 1.774,
       0.601]  # fmt: skip


@pytest.mark.portable
def test_replaying_the_days_history_by_size() -> None:
    """566: the day's history as it was, untagged, then replayed with each row of 8 cores or more
    read as a full suite and the rest as small: a small command reserves about 1 core, the suite
    about 10, where the one shared key gave every command 10.11."""
    pool = factory.machine_pool
    rows = _sized("normal", None, DAY)
    assert pool.measured_cores(rows, "command", "normal") == 10.11
    for cores in DAY:
        rows += _sized("normal", "suite" if cores >= 8 else "small", [cores])
    small = pool.measured_cores(rows, "command", "normal", "small")
    suite = pool.measured_cores(rows, "command", "normal", "suite")
    assert small < 2.0 and 9.0 < suite < 11.0, (small, suite)


def test_a_sized_block_adds_its_size_to_the_history(tmp_path, monkeypatch) -> None:
    """566: a block held with a size writes it on its history row beside `step`, which stays
    `command`, so the readers of `MACHINE_USE` and `MACHINE_WAITS` are unchanged; an unsized
    block writes the row as before."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory.machine_pool, "_children_usage", lambda: (14.0, 1))
    monkeypatch.setattr(factory.time, "monotonic", lambda: 1000.0)
    fields = {"step": "command", "level": "normal", "kind": "agent", "share": 1, "weight": 1}
    start = ((10.0, 1), 998.0, factory._utc_now())
    factory.machine_pool._use_end(None, start, fields, _common(root), "small")
    factory.machine_pool._use_end(None, start, fields, _common(root))
    sized, bare = _history(root)
    assert (sized["step"], sized.get("size"), sized["cores"]) == ("command", "small", 2.0), sized
    assert "size" not in bare, bare


def test_the_history_trims_by_size(tmp_path, monkeypatch) -> None:
    """566: past `HISTORY_BYTES` the trim keeps the last `HISTORY_ROWS` of each size apart, so
    a run of small commands never trims the suite's rows away."""
    root = _repo(tmp_path)
    where = _common(root)
    rows = _sized("normal", "suite", [10.0] * 5) + _sized("normal", "small", [1.0] * 30)
    (where / factory.MACHINE_HISTORY).write_text("".join(json.dumps(r) + "\n" for r in rows))
    monkeypatch.setattr(factory, "HISTORY_BYTES", 100)
    factory.machine_pool._append_history(where, _sized("normal", "small", [1.0])[0])
    sizes = [r.get("size") for r in _history(root)]
    assert (sizes.count("suite"), sizes.count("small")) == (5, 20), sizes


@pytest.mark.parametrize(("command", "runs"), [("true", True), ("./check.sh", False)])
def test_a_small_command_starts_beside_a_running_suite(tmp_path, monkeypatch, command, runs):
    """566: with a suite running that declares 10.1 of 18 cores, a small command measured at its
    own kind's 0.9 starts at once, where a full suite, measured on the old shared rows at 10.1,
    waits on the cores reserved and is refused past `COMMAND_WAIT`, never run."""
    root = _pool(tmp_path, monkeypatch, 18)
    # Run from an empty folder, so a suite admitted by mistake finds no `check.sh` to run.
    (tmp_path / "empty").mkdir()
    monkeypatch.chdir(tmp_path / "empty")
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    monkeypatch.setattr(factory, "COMMAND_WAIT", 0.4)
    monkeypatch.setattr(factory, "CPU_POLL", 0.05)
    _readings(monkeypatch, 1.0)
    path = _common(root) / factory.MACHINE_HISTORY
    rows = _sized("normal", None, [10.1] * 6) + _sized("normal", "small", [0.9] * 6)
    path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    with _declared(root, {"1-suite": _held_by("001-a", 10.1, "agent")}):
        got = _command_run(root, command)
    assert (got == 0) is runs, got
    assert (got == factory.COMMAND_BUSY_EXIT) is not runs, got


# ------------------------------------------------- 577: a check run off this machine is `remote`


@pytest.mark.portable
@pytest.mark.parametrize(("command", "remote", "kind"), [
    ("./check.sh --round --remote", False, "remote"),
    ("cd /x && bash check.sh --remote 2>&1 | tail -5", False, "remote"),
    ("./check.sh --round", False, "suite"),
    ("./check.sh --round", True, "suite"),
    ("uv run --quiet --script /p/plugins/factory/scripts/factory.py check 577", True, "remote"),
    ("uv run --quiet --script /p/plugins/factory/scripts/factory.py check 577", False, "suite"),
    ("./check.sh --remote && uv run --group dev pytest -q", False, "suite"),
    ("echo --remote && ./check.sh", False, "suite"),
    ("uv run --group dev pytest tests/test_x.py -q", True, "small"),
])  # fmt: skip
def test_command_kind_reads_a_remote_check(command, remote, kind) -> None:
    """577: a `check.sh` given `--remote`, and a `factory.py check` where the base branch names
    `round_remote` (`remote`), run the round gate off this machine: `remote`. The same without
    either is a `suite`, and a script that also runs a local suite stays one."""
    assert factory.command_kind(command, remote=remote) == kind
    assert factory.command_kind(_tool(command), remote=remote) == kind


@pytest.mark.portable
def test_measured_cores_keeps_remote_apart() -> None:
    """577: a `suite` reads no `remote` row, the ones held remote checks wrote before they ran
    unheld (664), so they never pull the local suite's measure down."""
    pool = factory.machine_pool
    rows = _sized("normal", "suite", [6.0] * 6) + _sized("normal", "remote", [0.1] * 20)
    assert pool.measured_cores(rows, "command", "normal", "suite") == 6.0


@pytest.mark.parametrize(("command", "remote", "held"), [
    ("./check.sh --round --remote", False, False),
    ("./factory.py check 008", True, False),
    ("./factory.py check 008", False, True),
])  # fmt: skip
def test_a_remote_command_runs_unheld(tmp_path, monkeypatch, command, remote, held) -> None:
    """664: under the prefix, a remote check (577) runs as a slot-free read does: no hold, no
    ticket, no history or use row, no `MACHINE_HELD`, so a `factory.py check` books its own gate
    slot only when it runs the gate here. `factory.py check` is one only where the base branch
    names `round_check` and `round_remote`; where it doesn't it is a `suite`, held and admitted by
    the suite's measure."""
    root = _pool(tmp_path, monkeypatch, 18)
    if remote:
        _gate_config(root, "true", extra='round_check = "true"\nround_remote = "true"\n')
    else:
        _gate_config(root, "true", extra='round_check = "true"\n')
    bin_dir, out = tmp_path / "bin", tmp_path / "holds"
    bin_dir.mkdir()
    where = shlex.quote(str(factory._slot_dir(root)))
    holds = where + "/" + factory.run_records.HOLD_GLOB
    tickets = where + "/" + factory.run_records.TICKET_GLOB
    for name in ("check.sh", "factory.py"):
        script = bin_dir / name
        script.write_text(f'#!/bin/sh\nfor f in {holds} {tickets}; do test -f "$f" && cat "$f"; '
                          f'echo; done > {shlex.quote(str(out))}\n'
                          f'printf %s "${factory.MACHINE_HELD}" > {shlex.quote(str(out))}.held\n',
                          encoding="utf-8")  # fmt: skip
        script.chmod(0o755)
    monkeypatch.chdir(bin_dir)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    monkeypatch.setattr(factory, "HISTORY_MIN_WALL", 0.0)
    _readings(monkeypatch, 1.0)
    path = _common(root) / factory.MACHINE_HISTORY
    path.write_text("".join(json.dumps(r) + "\n" for r in _sized("normal", "suite", [10.1] * 6)),
                    encoding="utf-8")  # fmt: skip
    assert _command_run(root, command) == 0
    seen = [json.loads(ln) for ln in out.read_text(encoding="utf-8").splitlines() if ln.strip()]
    told = Path(f"{out}.held").read_text(encoding="utf-8")
    use = root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_USE
    if held:
        [hold] = seen
        assert (hold["step"], hold["admitted"]) == ("command", "fit"), hold
        assert _history(root)[-1]["size"] == "suite"
        assert told == "1" and use.exists()
    else:
        assert seen == [], "a remote command held or queued for the pool"
        assert len(_history(root)) == 6, "a remote command wrote a history row"
        assert told == "" and not use.exists()


# ---------------------------------------------------------------- a remote runs when it pays (575)


def _gate_rows(root: Path, step: str) -> list[dict]:
    return [r for r in _history(root) if r["step"] == step]


@pytest.mark.parametrize("where", ["round", "land", "check"])
def test_a_gate_row_records_its_seconds_and_scope(tmp_path, capfd, monkeypatch, where) -> None:
    """575 R5: the history row of a held gate or check block that ran its command carries the
    command's own `seconds`, the attempt's `Seconds:` (the ledger row's, for `check`), and its
    `scope`: `round` for a round check, `full` for a landing's `check` and for `check`."""
    monkeypatch.setattr(factory, "HISTORY_MIN_WALL", 0)
    root = _change(tmp_path)
    _gate_config(root, "sleep 0.2; echo full", extra='round_check = "sleep 0.2; echo round"\n')
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    if where == "check":
        assert factory.cmd_check(root, "008") == 0, capfd.readouterr()
        ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
        said = [json.loads(x) for x in ledger.read_text(encoding="utf-8").splitlines()]
        seconds = [r for r in said if r.get("check")][-1]["seconds"]
        step, level, scope = "check", "normal", "full"
    else:
        if where == "land":
            (folder / "reviews" / "land-1").mkdir(parents=True)
        code, out = _run(capfd, factory.cmd_gate, root, "008", where == "land")
        assert code == 0, out
        seconds = out["seconds"]
        step, level, scope = "gate", "land" if where == "land" else "normal", out["scope"]
        assert scope == ("full" if where == "land" else "round"), out
    [row] = _gate_rows(root, step)
    assert (row["level"], row["scope"], row["seconds"]) == (level, scope, seconds), row
    assert seconds >= 0.2, seconds
    assert "remote" not in row and "overhead" not in row, row


@pytest.mark.portable
def test_fit_admission_ignores_the_new_fields() -> None:
    """575 R5: `measured_cores()` gives the same measure from the same rows with the new fields as
    without them, whatever their scope."""
    pool = factory.machine_pool
    bare = _hist("gate", "normal", [float(n) for n in range(1, 13)])
    # The low half `round`, the high half `full`: a reader that dropped either moves the figure.
    scoped = [{**r, "seconds": 9.0 * i, "scope": "round" if i < 6 else "full"}
              for i, r in enumerate(bare)]  # fmt: skip
    for step, level in (("gate", "normal"), ("gate", "land")):
        assert pool.measured_cores(scoped, step, level) == pool.measured_cores(bare, step, level)
    assert pool.measured_cores(scoped, "gate", "normal") == 11.0


def test_the_history_trims_by_scope(tmp_path, monkeypatch) -> None:
    """575 R5: past `HISTORY_BYTES` the trim keeps the last `HISTORY_ROWS` of each scope apart,
    so a run of round gates never trims a full gate's rows away."""
    root = _repo(tmp_path)
    where = _common(root)
    full = [{**r, "scope": "full", "seconds": 600.0} for r in _hist("gate", "normal", [4.0] * 5)]
    rounds = [{**r, "scope": "round", "seconds": 60.0} for r in _hist("gate", "normal", [4.0] * 30)]
    (where / factory.MACHINE_HISTORY).write_text(
        "".join(json.dumps(r) + "\n" for r in full + rounds)
    )
    monkeypatch.setattr(factory, "HISTORY_BYTES", 100)
    factory.machine_pool._append_history(where, rounds[0])
    scopes = [r.get("scope") for r in _history(root)]
    assert (scopes.count("full"), scopes.count("round")) == (5, 20), scopes


def _timed(step: str, level: str, scope: str | None, seconds: list[float], **more) -> list[dict]:
    """History rows of `step` at `level`, of `scope` (none when None), each its `seconds`."""
    rows = _hist(step, level, [1.0] * len(seconds))
    return [{**r, **({"scope": scope} if scope else {}), "seconds": s, **more}
            for r, s in zip(rows, seconds, strict=True)]  # fmt: skip


@pytest.mark.portable
def test_the_local_figure_reads_its_own_scope_alone() -> None:
    """575 R4: the local figure reads only rows of its own step, level and scope: a `round` row
    never counts for a `full` step, nor a `check`'s for a `gate`'s, nor a row with no scope or no
    readable `seconds`."""
    rows = _timed("gate", "normal", "round", [30.0] * 9)
    rows += _timed("gate", "normal", "full", [600.0] * 5)
    rows += _timed("check", "normal", "full", [900.0] * 9)
    rows += _timed("gate", "land", "full", [700.0] * 9)
    rows += _timed("gate", "normal", None, [5.0] * 9)
    rows += [{**r, "seconds": bad} for r, bad in zip(
        _timed("gate", "normal", "full", [0.0] * 4), ["x", -1.0, float("inf"), True], strict=True
    )]  # fmt: skip
    seconds = factory.measured_seconds
    assert seconds(rows, "gate", "normal", "round") == 30.0
    assert seconds(rows, "gate", "normal", "full") == 600.0
    assert seconds(rows, "check", "normal", "full") == 900.0
    assert seconds(rows, "gate", "land", "full") == 700.0
    assert seconds(rows, "gate", "land", "bisect") is None
    four = _timed("gate", "normal", "full", [600.0] * 4) + rows[-4:]
    assert seconds(four, "gate", "normal", "full") is None, "4 usable rows, 4 that won't read"


@pytest.mark.portable
def test_the_local_figure_is_the_90th_percentile() -> None:
    """575 R4: of the last `HISTORY_ROWS` usable rows, the `HISTORY_PERCENTILE`th by nearest rank,
    once `HISTORY_MIN` exist."""
    old = _timed("gate", "normal", "round", [1000.0] * 5)  # older than the last 20: dropped
    rows = old + _timed("gate", "normal", "round", [float(n) for n in range(1, 21)])
    assert factory.measured_seconds(rows, "gate", "normal", "round") == 18.0
    five = _timed("gate", "normal", "round", [10.0, 50.0, 20.0, 40.0, 30.0])
    assert factory.measured_seconds(five, "gate", "normal", "round") == 50.0
    assert factory.measured_seconds(five[:4], "gate", "normal", "round") is None


@pytest.mark.portable
def test_the_overhead_figure_is_the_median_of_its_own_key() -> None:
    """575 R6: the overhead figure is the median by nearest rank of the last `HISTORY_ROWS`
    `overhead` values of `remote-gate` rows naming the same remote key, at any level; a row
    with no `overhead`, of another key or another step counts for nothing."""

    def far(key: str, overhead: object, level: str = "normal", step: str = "remote-gate") -> dict:
        return {"step": step, "level": level, "remote": key, "overhead": overhead, "cores": 0.1}

    rows = [far("round_remote", 999.0)] * 5  # older than the last 20: dropped
    rows += [far("round_remote", float(n), ("normal", "land")[n % 2]) for n in range(1, 21)]
    rows += [far("land_remote", 5.0)] * 9 + [far("round_remote", 7.0, step="gate")] * 9
    rows += [{k: v for k, v in far("round_remote", 0).items() if k != "overhead"}] * 9
    rows += [far("round_remote", bad) for bad in ("x", -1.0, float("nan"), None)]
    assert factory.measured_overhead(rows, "round_remote") == 10.0
    assert factory.measured_overhead(rows, "land_remote") == 5.0
    assert factory.measured_overhead(rows, "bisect_remote") is None
    assert factory.measured_overhead([far("bisect_remote", 1.0)] * 4, "bisect_remote") is None


# ---------------------------------------------------------------- 607: a pipe's stage exits.
# `command-run`, told a session's stage file, runs a Bash call whose final pipeline has two or
# more stages with a capture after it, in the eval's own word, which appends the pipeline's stage
# exits to the file and changes nothing the command does.

STAGE_SHELLS = [
    pytest.param(shutil.which("bash") or "bash", id="bash"),
    pytest.param(
        shutil.which("zsh") or "zsh",
        id="zsh",
        marks=pytest.mark.skipif(shutil.which("zsh") is None, reason="no zsh installed"),
    ),
]


def _stage_file(tmp_path: Path) -> Path:
    """An empty stage file, as `_claude()` makes one (607 R4)."""
    stages = tmp_path / "stages.txt"
    stages.write_text("", encoding="utf-8", newline="\n")
    return stages


def _staged_run(root: Path, script: str, stages: Path | None, log: Path | None = None) -> int:
    folder = root / ".sdlc" / "work" / NAME
    return factory.cmd_command_run(root, NAME, "normal", folder, script, log, stages)


@pytest.mark.parametrize("shell", STAGE_SHELLS)
def test_a_piped_call_records_its_stage_exits(tmp_path, monkeypatch, capfd, shell) -> None:
    """607 R1: a Bash call whose final pipeline has two stages writes one line, its command's key
    and each stage's exit, a red producer's behind a green `cat` included (`(exit 3)` would be a
    subshell the split keeps whole, so `sh -c` stands in); a slot-free piped read writes its line
    too, and so does a negated pipe, in zsh too, whose `-n` exits 1 for it (607 F12); the call's
    own output and exit come through."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setenv("CLAUDE_CODE_SHELL", shell)
    monkeypatch.chdir(root)
    stages = _stage_file(tmp_path)
    red = "sh -c 'echo out; exit 3' | cat"
    assert _staged_run(root, _tool(red), stages) == 0
    assert capfd.readouterr().out == "out\n"
    read = "cat README.md | head -1"
    assert factory.slot_free(_tool(read), root, Path())
    assert _staged_run(root, _tool(read), stages) == 0
    negated = "! echo a | grep -q b"
    assert _staged_run(root, _tool(negated), stages) == 0
    key = factory.evidence.stage_key
    lines = f"{key(red)} 3 0\n{key(read)} 0 0\n{key(negated)} 0 1\n"
    assert stages.read_text(encoding="utf-8") == lines


NO_STAGE_LINE = [
    "echo a & echo b",
    "echo a | cat &&",
    "echo a; echo b",
    "echo a |& cat",
    "echo a | cat \\",
    "trap 'echo x' EXIT; echo a | cat",
    "echo a | cat # a comment",
    "cat <<'EOF' | grep a\na\nEOF",
    "for x in a; do echo $x; done | cat",
    "echo a",
    "set -v\necho a | cat",
    "shopt -s expand_aliases 2>/dev/null; alias for='echo A'\necho a | cat",
]


@pytest.mark.parametrize("shell", STAGE_SHELLS)
def test_no_stage_line_for_a_shape_it_cant_read(tmp_path, monkeypatch, capfd, shell) -> None:
    """607 R1: a call the evidence split keeps whole (a background `&`, a trailing `&&`, a `|&`),
    a final pipeline of one stage, a command a capture can't follow on its own line (a trailing
    backslash, a trailing comment, a heredoc's closing line) or that holds `trap` or a compound
    command, `alias` or `set -v` (607 F13), a script that is no Bash call, and a run told no
    stage file each write no line and run the script exactly as handed."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setenv("CLAUDE_CODE_SHELL", shell)
    monkeypatch.chdir(root)
    stages = _stage_file(tmp_path)
    handed = []
    real = factory._agent_shell

    def shell_of(script: str) -> list[str]:
        handed.append(script)
        return real(script)

    monkeypatch.setattr(factory, "_agent_shell", shell_of)
    scripts = [_tool(command, redirect="<<" not in command) for command in NO_STAGE_LINE]
    for script in [*scripts, "echo a | cat"]:
        _staged_run(root, script, stages)
    _staged_run(root, _tool("echo a | cat"), None)
    assert stages.read_text(encoding="utf-8") == ""
    assert handed == [*scripts, "echo a | cat", _tool("echo a | cat")]
    capfd.readouterr()


STAGED_ALIKE = [
    "echo plain",
    "echo a | cat",
    "sh -c 'echo out; echo err >&2; exit 3' | cat",
    "yes | head -1",
    "printf 'a\\nb\\n' | grep -q a",
    "cat <<'EOF' | grep b\na\nb\nEOF",
    "set -u; echo a | cat",
    "set -e; sh -c 'exit 4' | cat",
    "set -e; echo a | false",
    "set -x; echo a | cat",
    "set -o noclobber; echo a | cat",
    "echo a | cat # done",
    "echo a | cat;",
    "echo a | cat; exit 3",
    "IFS=,; sh -c 'exit 2' | cat | cat",
    "! echo a | grep -q b",
    "echo a | false",
    "sh -c 'exit 3' | sh -c 'exit 5'",
    "echo a | cat >",
    "echo a | ! cat",
    "set -v\necho a | cat",
]


@pytest.mark.parametrize("shell", STAGE_SHELLS)
@pytest.mark.parametrize("command", STAGED_ALIKE)
def test_a_staged_command_behaves_as_it_would(tmp_path, monkeypatch, capfd, shell, command) -> None:
    """607 R2: run through `command-run` with a stage file, and through `_agent_shell()` with the
    script unchanged, each command gives the same stdout and stderr bytes, the same exit and the
    same cwd file, in bash and in zsh; `command-run` sets no shell option. Stderr's lines are
    compared in any order: a pipe's stages run at once, so `set -x` traces them in either order,
    from one bare run to the next."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setenv("CLAUDE_CODE_SHELL", shell)
    monkeypatch.chdir(root)
    stages = _stage_file(tmp_path)
    seen = []
    for name in ("bare", "staged"):
        where = tmp_path / f"{name}-cwd"
        script = _tool(command, str(where), redirect="<<" not in command)
        capfd.readouterr()
        if name == "bare":
            done = subprocess.run(factory._agent_shell(script)).returncode
            done = 128 - done if done < 0 else done
        else:
            done = _staged_run(root, script, stages)
        got = capfd.readouterr()
        err = sorted(got.err.splitlines(keepends=True))
        seen.append((done, got.out, err, where.exists() and where.read_text(encoding="utf-8")))
    assert seen[0] == seen[1], seen


@pytest.mark.parametrize("shell", STAGE_SHELLS)
def test_a_call_run_without_its_capture_notes_its_key(tmp_path, monkeypatch, capfd, shell) -> None:
    """607 F2, F11: a piped call its shell can't parse, or one `_shell_parses()` can't tell of (a
    fork that failed), runs exactly as handed, and its key alone goes in the stage file, so no
    other run's line is read as its own; `_shell_parses()` reads a syntax error from its error,
    a negated pipe parsing in either shell."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setenv("CLAUDE_CODE_SHELL", shell)
    monkeypatch.chdir(root)
    assert factory._shell_parses(shell, "! echo a | grep -q b")
    assert not factory._shell_parses(shell, "echo a | cat >")
    assert not factory._shell_parses(str(tmp_path / "no-shell"), "echo a | cat")
    stages = _stage_file(tmp_path)
    handed = []
    real = factory._agent_shell

    def shell_of(script: str) -> list[str]:
        handed.append(script)
        return real(script)

    monkeypatch.setattr(factory, "_agent_shell", shell_of)
    broken, piped = _tool("echo a | cat >"), _tool("echo a | cat")
    _staged_run(root, broken, stages)
    monkeypatch.setattr(factory, "_shell_parses", lambda shell, command: False)
    assert _staged_run(root, piped, stages) == 0
    key = factory.evidence.stage_key
    noted = f"{key('echo a | cat >')}\n{key('echo a | cat')}\n"
    assert stages.read_text(encoding="utf-8") == noted
    assert handed == [broken, piped]
    capfd.readouterr()


@pytest.mark.parametrize("shell", STAGE_SHELLS)
def test_a_word_shlex_cant_split_runs_as_handed(tmp_path, monkeypatch, capfd, shell) -> None:
    """611 R4: a Bash tool's script whose eval word is an ANSI-C `$'…'` quote holding `\\'`, which
    the shell runs fine and `shlex` can't close, runs exactly as handed, its output and exit
    passing through, and writes no stage line: `tool_command()` is read only once a capture was
    added, so its `ValueError` never stops the agent's command."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setenv("CLAUDE_CODE_SHELL", shell)
    monkeypatch.chdir(root)
    stages = _stage_file(tmp_path)
    for script, code in (("eval $'echo \\'a\\' | cat' < /dev/null && pwd -P >| /dev/null", 0),
                         ("eval $'echo \\'a\\' | cat; exit 4' < /dev/null && pwd -P >| "
                          "/dev/null", 4)):  # fmt: skip
        with pytest.raises(ValueError):
            factory.tool_command(script)
        capfd.readouterr()
        assert _staged_run(root, script, stages) == code, script
        assert capfd.readouterr().out == "a\n", script
    assert stages.read_text(encoding="utf-8") == ""
    assert [p.name for p in tmp_path.iterdir() if p.name.startswith("stages.txt")] == ["stages.txt"]


@pytest.mark.parametrize("shell", STAGE_SHELLS)
def test_every_captured_run_leaves_one_stage_line(tmp_path, monkeypatch, capfd, shell) -> None:
    """611 R5: every Bash call `command-run` runs with a capture leaves exactly one line in the
    stage file: its stage exits when the capture ran, else its key alone, for a call errexit or an
    `exit` stopped before its capture, and one refused as busy past `COMMAND_WAIT`, which never
    ran; no scratch file is left beside the stage file. A call with no capture (`exit` ending a
    call whose final pipeline is one stage) writes none."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.setenv("CLAUDE_CODE_SHELL", shell)
    monkeypatch.chdir(root)
    stages = _stage_file(tmp_path)
    key = factory.evidence.stage_key
    # The stopped call's first stage writes nothing, so it can't die of a broken pipe (exit 141)
    # when `false` exits first (622).
    stopped, exited, bare = "set -e; true | false", "exit 3; echo a | cat", "echo a | cat; exit 3"
    assert _staged_run(root, _tool(stopped), stages) == 1
    assert _staged_run(root, _tool(exited), stages) == 3
    assert _staged_run(root, _tool(bare), stages) == 3
    busy = "sh -c 'echo b' | cat"
    monkeypatch.setattr(factory, "COMMAND_WAIT", 0.3)
    with ExitStack() as stack:
        _hold_slots(stack, root, [2, 3])
        assert _staged_run(root, _tool(busy), stages) == factory.COMMAND_BUSY_EXIT
    ran = "sh -c 'echo c; exit 2' | cat"
    assert _staged_run(root, _tool(ran), stages) == 0
    # The Bash tool's `eval … && pwd -P` is an `&&` list, where zsh and bash 4 and later ignore
    # errexit, so the capture runs and gives back the exit; bash 3.2 stops before it.
    first, *rest = stages.read_text(encoding="utf-8").splitlines(keepends=True)
    assert first in (f"{key(stopped)}\n", f"{key(stopped)} 0 1\n"), first
    assert rest == [f"{key(exited)}\n", f"{key(busy)}\n", f"{key(ran)} 2 0\n"], rest
    assert [p.name for p in tmp_path.iterdir() if p.name.startswith("stages.txt")] == ["stages.txt"]
    capfd.readouterr()


def test_a_word_quoted_another_way_runs_as_handed(tmp_path) -> None:
    """607 F2: a Bash tool's script whose eval word isn't quoted as `shlex.quote()` quotes it
    (here in double quotes, where the shell reads `\\$` as `$` and `shlex` keeps the backslash) is
    returned as handed, never rebuilt from a reading the shell may not share; one quoted that way
    gets its capture."""
    stages = tmp_path / "stages.txt"
    script = 'eval "echo \\$HOME | cat" < /dev/null && pwd -P >| /dev/null'
    assert factory.tool_command(script) == "echo \\$HOME | cat"
    assert factory.staged_script(script, "bash", stages) == script
    quoted = _tool("echo a | cat")
    assert factory.staged_script(quoted, "bash", stages) != quoted


def test_what_command_run_decides_reads_the_script_as_handed(tmp_path, monkeypatch, capfd) -> None:
    """607 R3: a slot-free piped read stays slot-free, noted once in the log, holding nothing,
    and a piped `pytest` is still sized `suite`: each decided from the script as handed, never
    the one with the capture."""
    root = _pool(tmp_path, monkeypatch)
    monkeypatch.chdir(root)
    stages, log = _stage_file(tmp_path), tmp_path / "log.txt"
    read = _tool("cat README.md | head -1")
    assert _staged_run(root, read, stages, log) == 0
    assert len(log.read_text(encoding="utf-8").splitlines()) == 1
    use = root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_USE
    assert not use.exists(), "slot-free: no hold, so no use row"
    sized = []
    real = factory.command_kind

    def kind(script: str, remote: bool = False) -> str:
        sized.append((script, real(script, remote)))
        return sized[-1][1]

    monkeypatch.setattr(factory, "command_kind", kind)
    piped = _tool("pytest -q | tail -1")
    _staged_run(root, piped, stages, log)
    assert sized and {script for script, _ in sized} == {piped}, sized
    assert sized[0][1] == "suite"
    assert stages.read_text(encoding="utf-8").count("\n") == 2, "both ran with the capture"
    capfd.readouterr()


def _stages_of(env: dict) -> Path:
    """The stage file the session's wrapper, named in `env`, has `command-run` write (607 R4)."""
    text = Path(env[factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
    words = shlex.split(text.splitlines()[1])
    return Path(words[words.index("--stages") + 1])


def _piped_stream(command: str, exit: int) -> str:
    """A stream-json session that ran one Bash call of `command`, which exited `exit`."""
    use = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": command}}
    result = {"type": "tool_result", "tool_use_id": "toolu_1",
              "content": "ok" if not exit else f"Exit code {exit}\nfailed",
              "is_error": bool(exit)}  # fmt: skip
    events = [
        {"type": "assistant", "message": {"content": [use]}},
        {"type": "user", "message": {"content": [result]}},
        {"type": "assistant", "message": {"content": [{"type": "text", "text": "Done."}]}},
        {"type": "result", "subtype": "success", "is_error": False, "result": "Done."},
    ]
    return "".join(json.dumps(e) + "\n" for e in events)


@pytest.mark.parametrize("ending", ["ok", "failed", "timeout"])
def test_no_stage_file_is_left_after_a_session(tmp_path, monkeypatch, slots_on, ending) -> None:
    """607 R4: a per-command session's stage file is there, empty, while it runs, and gone once
    it ends, whether it succeeds, fails or times out, and so is any scratch file a killed
    `command-run` left beside it (611 R5); a session that succeeds gives back its calls with the
    stage exits the file held for them."""
    root = _pool(tmp_path, monkeypatch)
    command = "pytest -q | tail -5"
    seen = {}
    real = factory.subprocess.run

    def run(argv, *a, **k):
        if argv[0] != "claude":
            return real(argv, *a, **k)
        stages = _stages_of(k["env"])
        seen["empty"] = stages.read_text(encoding="utf-8") == ""
        _wrapper_log(k["env"]).write_text("x\n", encoding="utf-8")
        stages.write_text(f"{factory.evidence.stage_key(command)} 1 0\n", encoding="utf-8")
        stages.with_name(f"{stages.name}.{'0' * 32}").write_text("", encoding="utf-8")
        if ending == "timeout":
            raise subprocess.TimeoutExpired(argv, 1)
        return subprocess.CompletedProcess(argv, ending != "ok", _piped_stream(command, 0), "")

    monkeypatch.setattr(factory.subprocess, "run", run)
    with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
        code, _, _, _, calls = factory._claude(["claude", "-p", "x"], root)
    assert seen["empty"]
    assert list(_common(root).glob("sdlc-factory-command-stages-*")) == []
    assert list(_common(root).glob("sdlc-factory-command-*")) == []
    if ending == "timeout":
        assert code == 124 and calls is None
    else:
        assert [c["stages"] for c in calls] == [[1, 0]], calls


def test_a_fallback_session_has_no_stage_file(tmp_path, monkeypatch) -> None:
    """607 R4: under the fallback the session has no wrapper and no stage file, and its calls
    carry no stage exits."""
    root = _pool(tmp_path, monkeypatch)
    calls = _real_session(monkeypatch, stdout=_piped_stream("pytest -q | tail -5", 0))
    with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
        *_, ran = factory._claude(["claude", "-p", "x"], root)
    assert factory.SHELL_PREFIX_ENV not in calls[0]["env"]
    assert [c["stages"] for c in ran] == [None]
    assert list(_common(root).glob("sdlc-factory-command-stages-*")) == []


# ---------------------------------------------------------------- 665: which wait it is


def _written(monkeypatch) -> list[tuple]:
    """Each rewrite of a ticket's cause or wait, as `(cause, wait)` read back from the ticket."""
    out: list[tuple] = []
    cause, note = factory.machine_pool._note_cause, factory.machine_pool._note_ticket

    def read(where, token) -> dict:
        return json.loads((where / factory.run_records.TICKET_NAME.format(token)).read_text())

    def noted(where, token, c, wait=None):
        cause(where, token, c, wait)
        out.append((read(where, token)["cause"], read(where, token).get("wait")))

    def ticket(where, token, **fields):
        note(where, token, **fields)
        if "wait" in fields:
            out.append((read(where, token)["cause"], read(where, token).get("wait")))

    monkeypatch.setattr(factory.machine_pool, "_note_cause", noted)
    monkeypatch.setattr(factory.machine_pool, "_note_ticket", ticket)
    return out


def _locked(stack: ExitStack, root: Path, ks) -> None:
    """Hold slots `ks` as a step outside the queue would, for the `stack`'s life."""
    where = _common(root)
    for k in ks:
        fd = os.open(where / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
        stack.callback(os.close, fd)
        assert factory._try_lock(fd)


@pytest.mark.parametrize("case", ["memory", "cores"])
def test_a_step_behind_in_line_says_so_under_pressure(tmp_path, monkeypatch, case) -> None:
    """665 R6: a step whose slots are owed to the step ahead records `behind`, whatever memory and
    CPU say: under memory pressure, behind a landing's gate of 7 it would fit beside; and a fit
    gate behind one waiting for cores. Its cause is today's, `memory` and `cpu`."""
    root, machine = _fit_pool(tmp_path, monkeypatch)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    where = _common(root)
    written = _written(monkeypatch)
    with ExitStack() as stack:
        if case == "memory":
            monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: True)
            head = factory.machine_pool._take_ticket(where, "002-head", "land", 0, "gate", 7)
            raised, want = factory.MemoryWaitExpired, "memory"
        else:
            _seed(root, "gate", "normal", 2.0)
            _readings(monkeypatch, 0.0)
            _locked(stack, root, range(3, 10))
            head = factory.machine_pool._take_ticket(
                where, "002-head", "normal", 0, "gate", 2, False
            )
            factory.machine_pool._note_ticket(where, head[0], cores=4.0)
            factory.machine_pool._note_cause(where, head[0], "cpu")
            written.clear()
            raised, want = factory.SlotWaitExpired, "cpu"
        stack.callback(factory.machine_pool._drop_ticket, where, *head)
        with pytest.raises(raised), factory.machine_pool.machine_slots(root, machine, "008-x"):
            raise AssertionError("it took the head's slots")
    assert written and {cause for cause, _ in written} == {want}, written
    kinds = {wait["kind"] for _, wait in written}
    assert kinds <= {"behind", "turn-kept"}, written
    assert all(wait["ahead"]["change"] == "002-head" for _, wait in written), written


@pytest.mark.portable
@pytest.mark.parametrize(
    ("over", "want"),
    [
        ({}, {"kind": "mem-outside", "name": "examplecached", "bytes": 8 * GB, "own": GB}),
        ({"mem_critical": True},
         {"kind": "mem-outside", "name": "examplecached", "bytes": 8 * GB, "own": GB,
          "critical": True}),
        ({"mem_outside": {"name": "/usr/sbin/a\x1b[31m\x85" + "b" * 90, "bytes": 8 * GB}},
         {"kind": "mem-outside", "name": ("/usr/sbin/a[31m" + "b" * 90)[:64], "bytes": 8 * GB,
          "own": GB}),
        ({"mem_own": 6 * GB}, {"kind": "mem-own", "own": 6 * GB, "has": 16 * GB}),
        ({"mem_own": 6 * GB, "mem_critical": True},
         {"kind": "mem-own", "own": 6 * GB, "has": 16 * GB, "critical": True}),
        ({"mem_outside": None}, {"kind": "mem-unread"}),
        ({"mem_own": None, "mem_critical": True}, {"kind": "mem-unread", "critical": True}),
        ({"mem_wanted": None}, {"kind": "mem-unread"}),
        ({"mem_outside": {"name": "\x1b", "bytes": 8 * GB}}, {"kind": "mem-unread"}),
    ],
)  # fmt: skip
def test_each_memory_wait_names_whose(over, want) -> None:
    """665 R8: a memory wait's kind is `outside_pressure()`'s rule over the reading kept: from
    outside, naming the process (cleaned and cut) and the factory's share; the factory's own
    while every figure reads; else unread; each `critical` as the reading says."""
    got = factory.machine_pool.memory_wait(_reading(**over))
    assert got == want, got
    assert factory.machine_pool.memory_wait(None) == {"kind": "mem-unread"}


def _cpu_hold(change: str, cores: float, label: str = "remote-check") -> dict:
    return {**_held_by(change, cores), "label": label}


@pytest.mark.portable
@pytest.mark.parametrize(
    ("args", "want"),
    [
        # The 2026-12-28 wait: load 3.0 of 18, one hold declaring 10.2 it never used.
        ((10.2, 3.0, False, 10.2, 0.0, 18, [(_cpu_hold("660-x", 10.2), 10.2)], None),
         {"kind": "cpu-booked", "need": 10.2, "reserved": 10.2, "cores": 18, "load": 3.0,
          "owed": 0.0, "others": 0,
          "holder": {"change": "660-x", "step": "remote-check", "cores": 10.2}}),
        ((10.2, 3.0, False, 14.0, 0.9, 18,
          [(_cpu_hold("657-y", 1.0, "round-check"), 1.0), (_cpu_hold("660-x", 10.2), 10.2),
           (_cpu_hold("659-z", 2.8, "session"), 2.8)], None),
         {"kind": "cpu-booked", "need": 10.2, "reserved": 14.0, "cores": 18, "load": 3.0,
          "owed": 0.9, "others": 2,
          "holder": {"change": "660-x", "step": "remote-check", "cores": 10.2}}),
        ((10.2, 15.4, False, 4.0, 0.0, 18, [(_cpu_hold("660-x", 4.0), 4.0)], None),
         {"kind": "cpu-busy", "need": 10.2, "load": 15.4, "cores": 18}),
        ((2.0, 17.9, True, 4.0, 0.0, 18, [(_cpu_hold("660-x", 4.0), 4.0)], None),
         {"kind": "cpu-stalled", "load": 17.9, "cores": 18}),
        ((2.0, 3.0, True, 4.0, 4.0, 10, [],
          {"change": "661-a", "step": "round-check", "cores": 4.0}),
         {"kind": "cpu-behind", "ahead": {"change": "661-a", "step": "round-check",
                                          "cores": 4.0}}),
        ((2.0, 9.0, False, 4.0, 4.0, 10, [],
          {"change": "661-a", "step": "round-check", "cores": 4.0}),
         {"kind": "cpu-busy", "need": 2.0, "load": 9.0, "cores": 10}),
    ],
)  # fmt: skip
def test_each_cpu_wait_names_itself(args, want) -> None:
    """665 R9: a CPU wait is the first of `cpu-behind`, `cpu-stalled`, `cpu-booked` and
    `cpu-busy` that holds, with its facts."""
    got = factory.machine_pool.cpu_wait(*args)
    assert got == want, got
    assert factory.run_records.read_wait(got) == got


def test_the_cores_booked_wait_of_2026_12_28_is_written(tmp_path, monkeypatch) -> None:
    """665 R9: a round check measured at 10.2 cores on an idle machine of 18 (load 3.0), behind a
    remote check's hold declaring 10.2, writes `cpu-booked` naming that hold, and `status` says
    `cores booked`, never load."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.02)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.26)
    monkeypatch.setattr(factory, "CPU_POLL", 0.05)
    _seed(root, "gate", "normal", 10.2)
    _readings(monkeypatch, 3.0)
    written = _written(monkeypatch)
    with (
        _declared(root, {"1-a": _cpu_hold("660-x", 10.2)}),
        pytest.raises(factory.SlotWaitExpired),
        factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(18), "661-y"),
    ):
        raise AssertionError("it started past the cores")
    [(cause, wait), *_] = written
    assert cause == "cpu" and wait["kind"] == "cpu-booked", written
    assert factory.run_records.wait_words(wait) == (
        "cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)"
    )


def test_a_wait_is_written_when_it_changes(tmp_path, monkeypatch) -> None:
    """665 R10: a slots wait that stays the same over many polls writes the ticket once; once the
    hold it names changes, the next poll writes it again, and once the wait turns to memory, the
    next poll writes that, beside its cause."""
    root = _repo(tmp_path)
    monkeypatch.setattr(factory, "SLOT_POLL", 0.01)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    short = {"now": False}
    monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: short["now"])
    polls = []
    real = factory.machine_pool._take_place
    monkeypatch.setattr(factory.machine_pool, "_take_place",
                        lambda *a: polls.append(1) or real(*a))  # fmt: skip
    written = _written(monkeypatch)
    turn = {"kind": "turn-held"}
    named = {"kind": "turn-held", "holder": {"change": "001-a", "step": "landing-gate"}}
    done: list = []

    def run() -> None:
        try:
            with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME):
                done.append("ran")
        except Exception as e:  # noqa: BLE001 - the thread's failure is the test's
            done.append(e)

    def until(what) -> None:
        for _ in range(2000):
            if what():
                return
            threading.Event().wait(0.01)
        raise AssertionError(f"timed out: {written}")

    hold = {"change": "001-a", "kind": "gate", "step": "gate", "weight": 1, "slots": [0],
            "since": 1.0, "label": "landing-gate"}  # fmt: skip
    thread = threading.Thread(target=run)
    with ExitStack() as stack:
        _locked(stack, root, [0])
        thread.start()
        until(lambda: len(polls) > 30)
        assert [w for _, w in written] == [turn], written
        stack.enter_context(_declared(root, {"1-a": hold}))
        until(lambda: named in [w for _, w in written])
        short["now"] = True
    until(lambda: any(w["kind"] == "mem-unread" for _, w in written))
    short["now"] = False
    thread.join(timeout=30)
    assert done == ["ran"], done
    waits = [w for _, w in written]
    assert waits[:2] == [turn, named] and waits.count(named) == 1, written
    assert {(c, w["kind"]) for c, w in written[2:]} == {("memory", "mem-unread")}, written


def test_a_fallback_says_so(tmp_path, capfd, monkeypatch) -> None:
    """665 R11: the local run after a remote's exit 75, a round gate's and `check`'s, puts
    `fallback` on its ticket and its hold; the remote's own says `remote-check`."""
    from test_factory_gate import _cores, _gate, _read_holds, _remote_config, _seen_holds

    root = _change(tmp_path)
    steps: list = []
    real = factory.machine_pool._take_ticket
    monkeypatch.setattr(factory.machine_pool, "_take_ticket",
                        lambda *a, **k: steps.append(a[8]) or real(*a, **k))  # fmt: skip
    local, remote = tmp_path / "local", tmp_path / "remote"
    _remote_config(root, _seen_holds(root, local), f"{_seen_holds(root, remote)}; exit 75",
                   check=_seen_holds(root, local))  # fmt: skip
    _cores(monkeypatch, 18)
    _build_report(root, 1)
    code, out = _gate(root, capfd)
    assert code == 0, out
    assert steps == ["remote-check", "fallback"], steps
    assert [h["label"] for h in _read_holds(local)[0]] == ["fallback"]
    assert [h["label"] for h in _read_holds(remote)[0]] == ["remote-check"]
    steps.clear()
    (root / "new.txt").write_text("new\n", encoding="utf-8")  # code the gate never passed
    assert factory.cmd_check(root, "008") == 0, capfd.readouterr()
    assert steps == ["remote-check", "fallback"], steps
    assert [h["label"] for h in _read_holds(local)[0]] == ["fallback"]
