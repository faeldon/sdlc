"""The harness every lifecycle's tests share (523), `tests/lifecycles.py`, shown to fail on each way
a sample table can be wrong; and the rule every `_LIFECYCLE` table in `run_records.py` keeps."""

from __future__ import annotations

import ast

import lifecycles
import pytest
from factory_helpers import factory, sdlc

pytestmark = pytest.mark.portable
TABLES = lifecycles.tables(factory.run_records)
# A lamp: `press` lights it and puts it out, `break` ends it.
LAMP = {
    "states": ("lit", "broken"),
    "transitions": (
        (None, "lit", "press"), ("lit", None, "press"), ("lit", "broken", "break --now"),
    ),
    "reads": (None, "lit"),
}  # fmt: skip
SCRIPT = {"press": set(), "break": {"--now"}}


def _lamp(state: str | None, command: str, way) -> list[str | None]:
    """What each command does to a lamp, as its trail."""
    after = {(None, "press"): "lit", ("lit", "press"): None, ("lit", "break --now"): "broken"}
    return [state, after.get((state, command), state)]


def test_a_table_well_formed_has_no_problem() -> None:
    """R1: the sample as it stands passes each check, so each failure below is its own fault's."""
    assert lifecycles.malformed(LAMP, [SCRIPT]) == []
    assert lifecycles.wrong_moves(LAMP, _lamp) == []


@pytest.mark.parametrize(
    ("change", "said"),
    [
        ({"transitions": ((None, "dim", "press"),)}, "None to dim by press: no state dim"),
        ({"transitions": (("dim", "lit", "press"),)}, "dim to lit by press: no state dim"),
        ({"transitions": ((None, "lit", "shout"),)}, "None to lit by shout: no such command"),
        ({"transitions": ((None, "lit", "press --hard"),)},
         "None to lit by press --hard: no such command"),
        ({"reads": ("dim",)}, "reads: no state dim"),
        ({"reads": ((1, "lit"), (2, "dim"))}, "reads: no state dim"),
        ({"stays": (("dim", "press"),)}, "stays: no state dim"),
        ({"states": ("lit", None, "broken")}, "None is no record, never a state"),
    ],
)  # fmt: skip
def test_a_malformed_table_is_named(change, said) -> None:
    """R1, R2: a transition or a guard naming a state the table doesn't declare, and a command
    no script registers with the flags it names, are each a problem."""
    assert said in lifecycles.malformed({**LAMP, **change}, [SCRIPT])


def test_by_hand_is_no_command() -> None:
    """R2: a `by hand` row names no command, so none is asked for, and no run is owed for it."""
    table = {**LAMP, "transitions": (*LAMP["transitions"], ("broken", None, lifecycles.BY_HAND))}
    assert lifecycles.malformed(table, [SCRIPT]) == []
    assert lifecycles.wrong_moves(table, _lamp) == []


def test_a_move_not_declared_or_never_seen_is_named() -> None:
    """R1: a command that makes a move the table doesn't declare, a declared move no run reaches,
    and a run that didn't start in its state, are each a problem."""
    less = {**LAMP, "transitions": LAMP["transitions"][:2] + (("broken", "lit", "break --now"),)}
    assert lifecycles.wrong_moves(less, _lamp) == [
        "break --now moves lit to broken, which the table doesn't declare",
        "never seen: broken to lit by break --now",
    ]
    stuck = lifecycles.wrong_moves(LAMP, lambda state, command, way: [state, state])
    assert stuck == [f"never seen: {a} to {b} by {by}" for a, b, by in LAMP["transitions"]]
    astray = lifecycles.wrong_moves(LAMP, lambda s, c, w: ["lit", *_lamp(s, c, w)[1:]])
    assert "the run of press in None starts in lit" in astray


def test_a_step_on_the_way_is_checked_too() -> None:
    """R4: a command that makes several moves in one run is checked at each, not at its end."""
    through = lifecycles.wrong_moves(LAMP, lambda s, c, w: [*_lamp(s, c, w), "broken", s])
    assert "press moves lit to broken, which the table doesn't declare" in through


def test_a_missing_or_wrong_cell_is_named() -> None:
    """R1: a reader with no cell for a declared state, and one whose answer isn't its cell."""
    readers = {
        "one": (lambda state: "on" if state == "lit" else "off",
                {None: "off", "lit": "on", "broken": "gone"}),
        "two": (lambda state: "", {None: "", "lit": ""}),
    }  # fmt: skip
    assert lifecycles.missing_cells(LAMP, readers) == ["broken in two"]
    said = lifecycles.wrong_cells(readers, "broken", lambda ask: ask("broken"))
    assert said == ["one in broken says 'off', its cell 'gone'",
                    "two in broken says '', its cell 'no cell'"]  # fmt: skip
    assert lifecycles.wrong_cells(readers, "lit", lambda ask: ask("lit")) == []


def test_an_unlisted_reader_is_named() -> None:
    """R1: a function the scan finds and no list names, and one listed that reads no more."""
    source = "def one():\n    return lamp()\ndef two():\n    return 1\ndef lamp():\n    pass\n"

    def reads(module: str, fn: ast.AST) -> bool:
        return "lamp" in lifecycles.called(fn)

    assert lifecycles.found_in("room", source, reads) == {"room.one"}
    assert lifecycles.unlisted({"room.one"}, {"room.two"}) == [
        "room.one reads the state: list it", "room.two is listed and reads it no more"
    ]  # fmt: skip
    assert lifecycles.unlisted({"room.one"}, {"room.one"}, set()) == []


def test_the_diagram_draws_every_transition() -> None:
    """R19: a state is a node, no record the start and end, each move an arrow, two commands
    between the same two on one; one command's moves to one state from three or more states one
    arrow from a node naming them."""
    table = {
        "states": ("lit", "dim", "under way", "broken"),
        "transitions": (
            (None, "lit", "press"), ("lit", "under way", "press"), ("lit", "under way", "turn"),
            ("lit", "broken", "drop"), ("dim", "broken", "drop"), ("under way", "broken", "drop"),
            ("broken", None, "bin"),
        ),
    }  # fmt: skip
    assert lifecycles.diagram(table) == (
        "stateDiagram-v2\n"
        "    lit\n"
        "    dim\n"
        '    state "under way" as under_way\n'
        "    broken\n"
        '    state "lit, dim or under way" as any_1\n'
        "    [*] --> lit: press\n"
        "    lit --> under_way: press, turn\n"
        "    any_1 --> broken: drop\n"
        "    broken --> [*]: bin\n"
    )


@pytest.mark.parametrize("name", sorted(TABLES))
def test_every_table_is_well_formed(name) -> None:
    """R2: every table in `run_records.py`, found by its `_LIFECYCLE` suffix, names only states it
    declares, and only commands `sdlc.py` or `factory.py` registers with the flags it names."""
    scripts = [lifecycles.registered(sdlc), lifecycles.registered(factory)]
    assert lifecycles.malformed(TABLES[name], scripts) == []


@pytest.mark.parametrize("name", sorted(TABLES))
def test_every_table_is_drawn_in_the_process_doc(name) -> None:
    """R19: `docs/PROCESS.md`'s *Lifecycles* has each table's diagram, drawn from it, under text
    that says what puts it in each state. To change one, paste the diagram this prints."""
    text = (lifecycles.ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")
    section = text.partition("\n## Lifecycles\n")[2].split("\n## ")[0]
    parts = [part for part in section.split("\n### ")[1:] if f"`{name}`" in part.splitlines()[0]]
    wanted = f"```mermaid\n{lifecycles.diagram(TABLES[name])}```\n"
    assert len(parts) == 1, f"give {name} one heading under ## Lifecycles, then:\n\n{wanted}"
    said, _, drawn = parts[0].partition("```mermaid\n")
    unsaid = [state for state in TABLES[name]["states"] if f"`{state}`" not in said]
    assert not unsaid, f"say what puts it in {unsaid}, above {name}'s diagram"
    assert "```mermaid\n" + drawn.partition("```\n")[0] + "```\n" == wanted, (
        f"docs/PROCESS.md's diagram of {name} should be:\n\n{wanted}"
    )
