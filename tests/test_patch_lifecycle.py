"""The patch round's lifecycle (519): `run_records.PATCH_LIFECYCLE` declares its states, what moves
it from one to the next and which of them a landing may take, and these hold the code to it. A state
added there and left out of a reader fails here: give it its records in `RECORDS`, and each reader
its cell in `READERS`."""

from __future__ import annotations

import ast
from pathlib import Path

import pytest
from factory_helpers import NAME, ROOT, _change, _gate_config, _run, factory, sdlc

# A patch round is the person's: this suite may run inside a builder's own session.
pytestmark = pytest.mark.usefixtures("as_the_person")
board = sdlc._load_board()
LIFECYCLE = factory.run_records.PATCH_LIFECYCLE
STATES = (None, *LIFECYCLE["states"])
COMMANDS = sorted({command for _, _, command in LIFECYCLE["transitions"]})

# The records that put patch round 1 in each state, each one the ledger vouches for.
RECORDS = {
    None: {},
    "running": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n"},
    "done": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "done": "DONE\nREVIEWED: no\n"},
    "stopped": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "stop": "STOP\nWHY: red\n"},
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


# ---------------------------------------------------------------- the declaration (R9, R10)


@pytest.mark.parametrize("state", STATES)
def test_both_readers_give_each_declared_state(tmp_path, state) -> None:
    """R9: a change whose records put its patch round in a declared state reads as that state, by
    `factory.py`'s reader and `run_records.py`'s alike."""
    assert _state(*_at(tmp_path, state)) == state


@pytest.mark.portable
def test_every_transition_names_declared_states_and_a_real_command() -> None:
    """R9: each transition goes between declared states (from none only to open), by a command
    `factory.py` registers with the flags it names; and a landing takes only declared states."""
    for source, to, command in LIFECYCLE["transitions"]:
        assert source in STATES and to in LIFECYCLE["states"], (source, to, command)
        name, *flags = command.split()
        assert name in factory.COMMANDS, command
        taken = {n for spec in factory.COMMANDS[name].specs for n in spec[1]}
        assert set(flags) <= taken, command
    assert set(LIFECYCLE["lands"]) <= set(STATES)


def _green(root: Path, folder: Path, capsys) -> None:
    factory.patch_path(folder, 1, "report").write_text("Patched.\n", encoding="utf-8")
    assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0


def _forged(root: Path, folder: Path, capsys) -> None:
    factory.patch_path(folder, 1, "report").write_text("Patched.\n", encoding="utf-8")
    factory.patch_path(folder, 1, "gate").write_text("GATE: PASS\n", encoding="utf-8")


# A running round ends one way or the other by what its records hold: a gate that passed, or a gate
# record the script never wrote. Every other pair runs on the state's own records.
WAYS = {("running", "patch-verdicts --record"): (_green, _forged)}


def test_each_command_makes_its_declared_transitions_and_no_other(
    tmp_path, capsys, monkeypatch
) -> None:
    """R10: each declared command, run on a change in each state, ends in a state declared for that
    pair, and leaves the state as it was where none is; every declared transition is reached."""
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
    reached = set()
    for i, state in enumerate(STATES):
        for command in COMMANDS:
            declared = {to for source, to, by in LIFECYCLE["transitions"]
                        if (source, by) == (state, command)}  # fmt: skip
            for j, way in enumerate(WAYS.get((state, command), (None,))):
                root, folder = _at(tmp_path / f"{i}-{command.split()[0]}-{j}", state)
                if way:
                    way(root, folder, capsys)
                name, *flags = command.split()
                args = factory._parser("", True).parse_args([name, "008", *flags])
                _run(capsys, factory.COMMANDS[name].run, root, args)
                now = _state(root, folder)
                assert now in (declared or {state}), (state, command, now)
                if declared:
                    reached.add((state, now, command))
    assert reached == set(LIFECYCLE["transitions"])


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


def _step(root: Path, folder: Path, run) -> str | None:
    return sdlc.patching_step({**_reading(root, folder), "stage": "shipped", "put_back": True})


def _live(root: Path, folder: Path, run) -> str | None:
    rows = sdlc.run_records.patch_round_rows(folder, _ledger(root))
    got = board._patching({"stage": "shipped", "put_back": True, "patch_rounds": rows})
    return got and got["step"]


NO_ROUND = "no patch round is running: patch opens one"
STUB = "the stand-in session ran"
WAIT = "wait for it, or /sdlc-factory:build 008 if its session ended"
# What each function that decides by a patch round's state says of it in each state (R11): the
# function, as `<module>.<name>`, how it is asked, and its answer by state.
READERS = {
    "landing.unbuilt_signals": (_signals, {
        None: [], "done": [], "running": [f"patch round 1 is running: {WAIT}"],
        "stopped": ["patch round 1 stopped: red: /sdlc-factory:build 008 again"],
    }),
    "patch_round.patch_offer": (_offer, {
        None: (1, False), "running": (1, True), "done": (2, False), "stopped": (2, False),
    }),
    "patch_round.patch_verdicts": (_next, {
        None: ("stop", False), "running": ("build", False), "done": ("done", True),
        "stopped": ("stop", True),
    }),
    "factory._gate_step": (_gate, {
        None: NO_ROUND, "running": "PASS", "done": NO_ROUND, "stopped": NO_ROUND,
    }),
    "factory.cmd_agent": (_agent, {
        None: "patch-verdicts says 'stop', not 'build'", "running": STUB,
        "done": "patch-verdicts says 'done', not 'build'",
        "stopped": "patch-verdicts says 'stop', not 'build'",
    }),
    "sdlc.needs_of": (_needs, {
        None: ["build answers D1"], "running": [], "done": ["build answers D1"],
        "stopped": ["patch round 1 stopped: red", "build answers D1"],
    }),
    "sdlc.column": (_column, {
        None: "ready", "running": "building", "done": "ready", "stopped": "needs-you",
    }),
    "sdlc.patching_step": (_step, {
        None: None, "running": f"the factory is patching it, in patch round 1: {WAIT}",
        "done": None, "stopped": None,
    }),
    "board._patching": (_live, {None: None, "running": "build", "done": None, "stopped": None}),
}  # fmt: skip
# The functions that read a patch round's state and pass it on, deciding nothing by it, each why.
PASSES_ON = {
    "run_records.reading": "puts the reading in what `needs_of()` and the card are given",
    "sdlc.cli_status": "puts the reading on a put-back change's record, for `patching_step()`",
}


def _missing(lifecycle: dict, readers: dict) -> list[tuple]:
    """Each reader and state, none included, with no cell."""
    states = (None, *lifecycle["states"])
    return [(name, s) for name, (_, cells) in readers.items() for s in states if s not in cells]


@pytest.mark.portable
def test_every_reader_has_a_cell_for_every_state() -> None:
    """R11: a state declared and left out of a reader is named, as a sample with one more is."""
    sample = {"one": (None, {None: "", "running": ""}), "two": (None, {None: "", "sampled": ""})}
    states = {"states": ("running", "sampled")}
    assert _missing(states, sample) == [("one", "sampled"), ("two", "running")]
    gone = _missing(LIFECYCLE, READERS)
    assert not gone, "no cell for " + ", ".join(f"{state} in {name}" for name, state in gone)


@pytest.mark.parametrize("state", STATES)
def test_every_reader_says_what_its_cell_does(tmp_path, capsys, monkeypatch, state) -> None:
    """R11: each reader, asked of a change whose patch round is in `state`, says its cell."""
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], STUB, None))
    root, folder = _at(tmp_path, state)
    said = {name: ask(root, folder, lambda fn, *args: _run(capsys, fn, *args))
            for name, (ask, _) in READERS.items()}  # fmt: skip
    assert said == {name: cells.get(state, "no cell") for name, (_, cells) in READERS.items()}


def _reads_the_state(module: str, source: str) -> set[str]:
    """Each top-level function of script `module` that reads a patch round's state: it calls
    `patch_state()` or `patch_reading()`, or, in `sdlc.py` and `board.py`, which are handed the
    reading, takes a `patch` or `patch_rounds` key."""
    keys = {"patch", "patch_rounds"} if module in ("sdlc", "board") else set()

    def reads(node: ast.AST) -> bool:
        if isinstance(node, ast.Subscript) and isinstance(node.ctx, ast.Load):
            return isinstance(node.slice, ast.Constant) and node.slice.value in keys
        if not isinstance(node, ast.Call):
            return False
        name = getattr(node.func, "attr", getattr(node.func, "id", None))
        if name == "get" and node.args and isinstance(node.args[0], ast.Constant):
            return node.args[0].value in keys
        return name in ("patch_state", "patch_reading")

    return {
        f"{module}.{fn.name}"
        for fn in ast.parse(source).body
        if isinstance(fn, ast.FunctionDef | ast.AsyncFunctionDef) and any(map(reads, ast.walk(fn)))
    }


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
    assert _reads_the_state("board", sample) == {"board.called", "board.got", "board.taken"}
    assert _reads_the_state("landing", sample) == {"landing.called"}, "a config's `patch` is none"
    scripts = [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins/factory/scripts").glob("*.py")]
    found = set().union(*(_reads_the_state(p.stem, p.read_text("utf-8")) for p in scripts))
    assert found == set(READERS) | set(PASSES_ON), "give each reader its cells in READERS"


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
