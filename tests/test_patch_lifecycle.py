"""The patch round's lifecycle (519): `run_records.PATCH_LIFECYCLE` declares its states, what moves
it from one to the next and which of them a landing may take, and these hold the code to it with
the checks every lifecycle shares (`tests/lifecycles.py`, 523). A state added there and left out of
a reader fails here: give it its records in `RECORDS`, and each reader its cell in `READERS`."""

from __future__ import annotations

import ast
import shutil
from pathlib import Path

import lifecycles
import pytest
from factory_helpers import NAME, _change, _gate_config, _git, _run, factory, sdlc

# A patch round is the person's: this suite may run inside a builder's own session.
pytestmark = pytest.mark.usefixtures("as_the_person")
board = sdlc._load_board()
LIFECYCLE = factory.run_records.PATCH_LIFECYCLE
STATES = lifecycles.states(LIFECYCLE)

# Why a paired upper round was set aside (614 R8), as its aside record says.
ASIDE_WHY = "set aside: it shares a.txt with 007-low's round, so it runs again on it"
# The records that put patch round 1 in each state, each one the ledger vouches for.
RECORDS = {
    None: {},
    "running": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n"},
    "done": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "done": "DONE\nREVIEWED: no\n"},
    "stopped": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "stop": "STOP\nWHY: red\n"},
    "aside": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "aside": f"ASIDE\nWHY: {ASIDE_WHY}\n"},
}


def _at(where: Path, state: str | None) -> tuple[Path, Path]:
    """Change 008 at `stage: test`, READY, with an answer its build doesn't follow and a gate that
    passes, its patch round in `state`: its root and its folder."""
    assert state in RECORDS, f"give {state!r} its records in RECORDS"
    root = _change(where, 2, "test")
    _gate_config(root, "true")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").write_text("DECISION: READY\n\nIt does.\n", encoding="utf-8")
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] D1 (code round 1, default): Page at 50? → decided: 100\n",
        encoding="utf-8",
    )
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
    tree = factory.worktree_tree(root)
    for kind, text in RECORDS[state].items():
        path, text = factory.patch_path(folder, 1, kind), text.format(tree=tree)
        path.parent.mkdir(exist_ok=True)
        factory._vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")
    return root, folder


def _ledger(root: Path) -> Path:
    return Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER


def _state(root: Path, folder: Path) -> str | None:
    """The state both readers give, which must agree."""
    mine = factory.patch_state(root, folder)
    assert sdlc.run_records.patch_reading(folder, _ledger(root)) == mine
    return mine and mine["state"]


# ------------------------------------------------ the declaration (519's R9, R10)


@pytest.mark.parametrize("state", STATES)
def test_both_readers_give_each_declared_state(tmp_path, state) -> None:
    """R9: a change whose records put its patch round in a declared state reads as that state, by
    `factory.py`'s reader and `run_records.py`'s alike."""
    assert _state(*_at(tmp_path, state)) == state


# A report holding the line for the round's one answer, as one must to go on (660 R5).
REPORT = "Patched.\n- BUILT: D1: paged at 100\n"


def _green(root: Path, folder: Path, capsys) -> None:
    factory.patch_path(folder, 1, "report").write_text(REPORT, encoding="utf-8")
    assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0


def _forged(root: Path, folder: Path, capsys) -> None:
    factory.patch_path(folder, 1, "report").write_text(REPORT, encoding="utf-8")
    factory.patch_path(folder, 1, "gate").write_text("GATE: PASS\n", encoding="utf-8")


def _amended(root: Path, folder: Path, capsys) -> None:
    """Round 1 amended into the landing commit, as a train's step `patch-end` leaves a done one
    before the train opens the next (581 R9): its record vouched and in `HEAD` (733)."""
    path = factory.patch_path(folder, 1, "amended")
    factory._vouch(root, folder, path, "none\n")
    path.write_text("none\n", encoding="utf-8", newline="\n")
    _git(root, "add", "--", path.relative_to(root).as_posix())
    _git(root, "commit", "-q", "-m", "amended")


# A running round ends one way or the other by what its records hold: a gate that passed, or a gate
# record the script never wrote. A train opens a round after a done one only once it is amended
# in (581 R9). Every other pair runs on the state's own records.
WAYS = {
    ("running", "patch-verdicts --record"): (_green, _forged),
    ("done", "train --patch"): (_amended,),
}
BEGAN = "2026-12-26T00:00:00+00:00"
# What a train's reading hands `train --patch` (581 R4): a landing round's kept line.
NEED = {"cause": "review", "kept": ["land-1: behaviour: drafts.py:1: say more"]}


def test_each_command_makes_its_declared_transitions_and_no_other(
    tmp_path, capsys, monkeypatch
) -> None:
    """R10: each declared command, run on a change in each state, ends in a state declared for that
    pair, and leaves the state as it was where none is; every declared transition is reached."""
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])

    def trail(state: str | None, command: str, way) -> list[str | None]:
        name, *flags = command.split()
        root, folder = _at(
            tmp_path / f"{state}-{'-'.join(command.split())}-{way and way.__name__}", state
        )
        seen = [_state(root, folder)]
        if way:
            way(root, folder, capsys)
        if command == "train --patch":
            # It opens the round its train's reading names through `open_train_round()`, run here
            # on the change as the command runs it: no train is under way to name one.
            factory.patch_round.open_train_round(root, folder, BEGAN, NEED)
            return [*seen, _state(root, folder)]
        if command == "train --aside":
            # And it sets a paired upper round aside through `_set_aside()` (614 R8), the same way.
            _trained(root, folder, "PAIRED-BELOW: 007-low\n")
            factory.train._set_aside(root, folder, ["a.txt"])
            return [*seen, _state(root, folder)]
        args = factory._parser("", True).parse_args([name, "008", *flags])
        _run(capsys, factory.COMMANDS[name].run, root, args)
        return [*seen, _state(root, folder)]

    assert lifecycles.wrong_moves(LIFECYCLE, trail, WAYS) == []


# ---------------------------------------------------------------- the readers (R11, R12)


def _reading(root: Path, folder: Path) -> dict:
    """The change as `status` and the board read it: a factory run at `test`."""
    read = sdlc.run_records.reading(folder, _ledger(root))
    return {**read, "id": "008", "stage": "test", "mode": "factory"}


def _signals(root: Path, folder: Path, run) -> list[str]:
    found = factory.landing.unbuilt_signals(root, folder)
    return [s for s in found if s.startswith("patch round")]


def _offer(root: Path, folder: Path, run) -> tuple:
    offer = factory.patch_round.patch_offer(root, folder, "test")[0]
    return offer["round"], offer["running"]


def _next(root: Path, folder: Path, run) -> tuple:
    out = factory.patch_round.patch_verdicts(root, folder, factory.load_config(root)[0])
    return out["next"], out["recorded"]


def _gate(root: Path, folder: Path, run) -> str:
    out = run(factory.cmd_gate, root, "008", False, False, True)[1]
    return out.get("verdict") or out["refusals"][0]


def _agent(root: Path, folder: Path, run) -> str:
    out = run(factory.cmd_agent, root, "008", "patch", None, None)[1]
    return out.get("problem") or out["refusals"][0]


def _needs(root: Path, folder: Path, run) -> list[str]:
    return sdlc.needs_of(_reading(root, folder))


def _column(root: Path, folder: Path, run) -> str:
    rec = {**_reading(root, folder), "unbuilt": []}
    return sdlc.column({**rec, "needs": sdlc.needs_of(rec)})


# A landing that stopped before any patch round (846 R3): round 1 was opened after it.
STOP = {"after": "gate", "problems": ["red"], "patched": 0}


def _fix(root: Path, folder: Path, run, in_flight: bool = False) -> dict | None:
    return sdlc.land_fix({**_reading(root, folder), "land_stop": STOP, "in_flight": in_flight})


def _fix_in_flight(root: Path, folder: Path, run) -> dict | None:
    return _fix(root, folder, run, in_flight=True)


def _step(root: Path, folder: Path, run) -> str | None:
    return sdlc.patching_step({**_reading(root, folder), "stage": "shipped", "put_back": True})


def _live(root: Path, folder: Path, run) -> str | None:
    rows = sdlc.run_records.patch_round_rows(folder, _ledger(root))
    got = board._patching({"stage": "shipped", "put_back": True, "patch_rounds": rows})
    return got and got["step"]


def _trained(root: Path, folder: Path, more: str = "") -> None:
    """Round 1's ask made a landing train's (581 R5), with `more` lines, vouched again."""
    path = factory.patch_path(folder, 1, "ask")
    if path.is_file():
        text = f"OPENED-BY: train {BEGAN}\nCAUSE: review\n{more}" + path.read_text(encoding="utf-8")
        factory._vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")


def _round_step(root: Path, folder: Path, run) -> str | None:
    _trained(root, folder)
    state = {"began": BEGAN, "order": [NAME], "base_tip": None, "changes": {NAME: {}}, "gates": []}
    out = factory.train._round_step(root, folder, state, factory.load_config(root)[0])
    return out and out["next"]


def _order(root: Path, folder: Path, run) -> str | None:
    """Why the marshal's `ORDER` of the train's one change is refused (596 R7)."""
    _trained(root, folder)
    state = {
        "began": BEGAN, "order": [NAME], "changes": {NAME: {"worktree": str(root)}},
        "ejections": [], "landed": [],
    }  # fmt: skip
    return factory.train.order_refusal(factory.load_config(root)[0], state, [NAME])


def _apart(root: Path, folder: Path) -> tuple[Path, Path]:
    """A copy of the repo, for a reader that writes: every reader is asked on the one change."""
    copy = Path(shutil.copytree(root, root.parent / f"apart-{len(list(root.parent.iterdir()))}"))
    return copy, copy / folder.relative_to(root)


def _stop_train(root: Path, folder: Path, run) -> str | None:
    root, folder = _apart(root, folder)
    _trained(root, folder)
    assert factory.patch_round.stop_train_round(root, folder, "put back") is None
    return _state(root, folder)


def _open_train(root: Path, folder: Path, run) -> int | None:
    root, folder = _apart(root, folder)
    return (factory.patch_round.open_train_round(root, folder, BEGAN, NEED)[0] or {}).get("round")


def _set_aside(root: Path, folder: Path, run) -> str | None:
    root, folder = _apart(root, folder)
    _trained(root, folder, "PAIRED-BELOW: 007-low\n")
    out, _ = factory.train._set_aside(root, folder, ["a.txt"])
    return out and out["state"]


def _review_build(root: Path, folder: Path, run) -> int | None:
    _trained(root, folder)
    read = factory.patch_round.review_build(root, folder)
    return read and read[0]


NO_ROUND = "no patch round is running: patch opens one"
STUB = "the stand-in session ran"
WAIT = "wait for it, or /sdlc-factory:build 008 if its session ended"
OPEN_ROUND = f"{NAME}'s patch round 1 is open: no order changes under it"
# A reader's cell for a landing in flight, whatever its round's state (846 R3).
IN_FLIGHT = "in flight"
# What each function that decides by a patch round's state says of it in each state (R11): the
# function, as `<module>.<name>`, how it is asked, and its answer by state.
READERS = {
    "landing.unbuilt_signals": (_signals, {
        None: [], "done": [], "running": [f"patch round 1 is running: {WAIT}"],
        "stopped": ["patch round 1 stopped: red: /sdlc-factory:build 008 again"],
        "aside": [f"patch round 1 was {ASIDE_WHY}: /sdlc-factory:build 008 again"],
    }),
    "patch_round.patch_offer": (_offer, {
        None: (1, False), "running": (1, True), "done": (2, False), "stopped": (2, False),
        "aside": (2, False),
    }),
    "patch_round.patch_verdicts": (_next, {
        None: ("stop", False), "running": ("build", False), "done": ("done", True),
        "stopped": ("stop", True), "aside": ("stop", True),
    }),
    "factory._gate_step": (_gate, {
        None: NO_ROUND, "running": "PASS", "done": NO_ROUND, "stopped": NO_ROUND,
        "aside": NO_ROUND,
    }),
    "factory.cmd_agent": (_agent, {
        None: "patch-verdicts says 'stop', not 'build'", "running": STUB,
        "done": "patch-verdicts says 'done', not 'build'",
        "stopped": "patch-verdicts says 'stop', not 'build'",
        "aside": "patch-verdicts says 'stop', not 'build'",
    }),
    "sdlc.needs_of": (_needs, {
        None: ["build answers D1"], "running": [], "done": ["build answers D1"],
        "stopped": ["patch round 1 stopped: red", "build answers D1"],
        "aside": ["build answers D1"],
    }),
    "sdlc.column": (_column, {
        None: "ready", "running": "building", "done": "ready", "stopped": "needs-you",
        "aside": "ready",
    }),
    # The round that answers a stopped landing (846 R3), and none while a landing is in flight.
    "sdlc.land_fix": (_fix, {
        None: None, "running": {"state": "running", "round": 1, "why": None},
        "done": {"state": "done", "round": 1, "why": None},
        "stopped": {"state": "stopped", "round": 1, "why": "red"}, "aside": None,
        IN_FLIGHT: None,
    }),
    "sdlc.patching_step": (_step, {
        None: None, "running": f"the factory is patching it, in patch round 1: {WAIT}",
        "done": None, "stopped": None, "aside": None,
    }),
    "board._patching": (_live, {
        None: None, "running": "build", "done": None, "stopped": None, "aside": None,
    }),
    # A landing train's own round (581), its ask made the train's.
    "train._round_step": (_round_step, {
        None: None, "running": "patch-build", "done": "patch-end", "stopped": "eject",
        "aside": None,  # not yet stacked on the lower round amended in (614 R8)
    }),
    "patch_round.stop_train_round": (_stop_train, {
        None: None, "running": "stopped", "done": "done", "stopped": "stopped",
        "aside": "aside",
    }),
    # A paired upper round set aside (614 R8): only a running one.
    "train._set_aside": (_set_aside, {
        None: None, "running": "aside", "done": None, "stopped": None, "aside": None,
    }),
    "patch_round.review_build": (_review_build, {
        None: None, "running": 1, "done": None, "stopped": None, "aside": None,
    }),
    "patch_round.open_train_round": (_open_train, {
        None: 1, "running": None, "done": None, "stopped": None, "aside": 2,
    }),
    # The marshal's ORDER waits on a train round still open (596 R7).
    "train.order_refusal": (_order, {
        None: None, "running": OPEN_ROUND, "done": OPEN_ROUND, "stopped": None,
        "aside": None,
    }),
}  # fmt: skip
# The functions that read a patch round's state and pass it on, deciding nothing by it, each why.
PASSES_ON = {
    "run_records.reading": "puts the reading in what `needs_of()` and the card are given",
    "sdlc.cli_status": "puts the reading on a put-back change's record, for `patching_step()`",
    "board._patch_amended": "reads a done round's amended record, for `land_fix()` to decide by",
}


@pytest.mark.portable
def test_every_reader_has_a_cell_for_every_state() -> None:
    """R11: a state declared and left out of a reader is named."""
    gone = lifecycles.missing_cells(LIFECYCLE, READERS)
    assert not gone, "no cell for " + ", ".join(gone)


@pytest.mark.parametrize("state", STATES)
def test_every_reader_says_what_its_cell_does(tmp_path, capsys, monkeypatch, state) -> None:
    """R11: each reader, asked of a change whose patch round is in `state`, says its cell."""
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], STUB, None))
    root, folder = _at(tmp_path, state)
    wrong = lifecycles.wrong_cells(
        READERS, state, lambda ask: ask(root, folder, lambda fn, *args: _run(capsys, fn, *args))
    )
    assert not wrong, wrong


@pytest.mark.parametrize("state", STATES)
def test_no_round_answers_a_stop_while_a_landing_is_in_flight(tmp_path, state) -> None:
    """846 R3: `land_fix()` has a cell for a landing in flight, and answers it in every state."""
    ask, cells = READERS["sdlc.land_fix"]
    assert IN_FLIGHT in cells, "give sdlc.land_fix a cell for a landing in flight"
    root, folder = _at(tmp_path, state)
    assert _fix_in_flight(root, folder, None) == cells[IN_FLIGHT]


def _reads(module: str, fn: ast.AST) -> bool:
    """Whether function `fn` of script `module` reads a patch round's state: it calls
    `patch_state()` or `patch_reading()`, or, in `sdlc.py` and `board.py`, which are handed the
    reading, takes a `patch` or `patch_rounds` key."""
    handed = {"patch", "patch_rounds"} if module in ("sdlc", "board") else set()
    asked = lifecycles.called(fn) & {"patch_state", "patch_reading"}
    return bool(asked or lifecycles.keys_read(fn) & handed)


@pytest.mark.portable
def test_no_reader_of_the_state_is_left_out_of_the_table() -> None:
    """R12: every function in the scripts that reads a patch round's state is in the table or passes
    it on, and neither names one that no longer does. The finder is shown to catch a sample."""
    sample = (
        "def called(r, f):\n    return factory.patch_state(r, f)\n"
        "def got(rec):\n    return (rec.get('patch') or {}).get('state')\n"
        "def taken(rec):\n    return [r['state'] for r in rec['patch_rounds']]\n"
        "def written(rec):\n    rec['patch'] = None\n"
        "def other(rec):\n    return rec['stage']\n"
    )
    found = lifecycles.found_in("board", sample, _reads)
    assert found == {"board.called", "board.got", "board.taken"}
    assert lifecycles.found_in("landing", sample, _reads) == {"landing.called"}, (
        "a config's `patch` is none"
    )
    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
    assert not left, left


# ---------------------------------------------------------------- the landing's guard (R13)


def test_the_landing_takes_only_the_states_the_declaration_lets_land(
    tmp_path, capsys, monkeypatch
) -> None:
    """R13: `land-check` gives a change a patch-round signal in exactly the states the declaration
    doesn't let land, a state it has no words for named; and the declaration is what it reads."""
    monkeypatch.setattr(factory.landing, "_preflight", lambda folder, tree: ({}, ""))

    def signals(root: Path) -> list[str]:
        out = _run(capsys, factory.landing.cmd_land_check, root, [])[1]
        [entry] = out["batch"]
        found = [s for s in entry["signals"] if s.startswith("patch round")]
        kinds = dict(zip(entry["signals"], entry["signal_kinds"], strict=True))
        assert all(kinds[s] == "unbuilt" for s in found) and not (found and out["clear"]), out
        return found

    for state in STATES:
        root, _ = _at(tmp_path / str(state), state)
        assert bool(signals(root)) == (state not in LIFECYCLE["lands"]), state
    held = {"round": 2, "state": "sampled", "why": None}
    monkeypatch.setattr(factory, "patch_state", lambda root, folder: held)
    assert signals(root) == ["patch round 2 is sampled: /sdlc-factory:build 008"]
    monkeypatch.setitem(LIFECYCLE, "lands", (*LIFECYCLE["lands"], "sampled"))
    assert signals(root) == []
