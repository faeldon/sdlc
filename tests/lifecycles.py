"""What the tests of every lifecycle table share (523): `run_records.py` declares each lifecycle
once, as a dict of its `states`, its `transitions` (from, to, the command that makes it) and its
guards, and each `tests/test_<name>_lifecycle.py` holds the code to one with the checks here.

A guard is a key naming a step, holding the states that step may go ahead in, each a state or a
`(tier, state)` pair. `stays`, the one key that is no guard, holds each `(state, command)` a command
may run in without moving it. `None` is no record: where a transition may start or end, never one of
the `states`.

Each check returns what is wrong, one line a problem, so a test asserts there is none and says what
to do when there is; `tests/test_lifecycles.py` shows each one failing on a sample. A test builds a
real record and asks the reader for its state, never the table. Not a test module, and it loads no
script: a caller passes in what it loaded.
"""

from __future__ import annotations

import ast
import functools
import re
import shutil
from collections.abc import Callable, Iterable
from itertools import pairwise
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# A move a person makes by editing the record: no command makes it, so none is asked for.
BY_HAND = "by hand"
# A table's keys that are no guard: `owes_plan_by` names builds, not states (597).
SHAPE = ("states", "transitions", "stays", "owes_plan_by")


def tables(records) -> dict[str, dict]:
    """Every lifecycle table module `records` declares, by name, found by its suffix."""
    return {name: value for name, value in vars(records).items() if name.endswith("_LIFECYCLE")}


def states(table: dict) -> tuple[str | None, ...]:
    """Every state a fixture is built in: no record, then each the table declares."""
    return (None, *table["states"])


def commands(table: dict) -> list[str]:
    """The commands the table's transitions name, `by hand` aside, in the table's order."""
    named = (by for _, _, by in table["transitions"] if by != BY_HAND)
    return list(dict.fromkeys(named))


def guards(table: dict) -> dict[str, tuple]:
    return {key: value for key, value in table.items() if key not in SHAPE}


# ---------------------------------------------------------------- the declaration


def registered(script) -> dict[str, set[str]]:
    """Each command `script` registers, with every flag and argument its parser takes."""
    found = {}
    for name, command in script.COMMANDS.items():
        taken = set()
        for spec in command.specs:
            for each in spec[2] if spec[0] == "group" else (spec,):
                taken |= set(each[1])
        found[name] = taken
    return found


def malformed(table: dict, scripts: list[dict[str, set[str]]]) -> list[str]:
    """Each transition, guard or `stays` pair that names a state the table doesn't declare, and
    each command no one of `scripts` (`registered()`) has with the flags it names."""
    known, problems = states(table), []
    if None in table["states"]:
        problems.append("None is no record, never a state")

    def real(command: str) -> bool:
        name, *flags = command.split()
        return command == BY_HAND or any(set(flags) <= s[name] for s in scripts if name in s)

    for source, to, command in table["transitions"]:
        said = f"{source} to {to} by {command}"
        problems += [f"{said}: no state {s}" for s in (source, to) if s not in known]
        problems += [] if real(command) else [f"{said}: no such command"]
    for state, command in table.get("stays", ()):
        problems += [f"stays: no state {state}"] if state not in known else []
        problems += [] if real(command) else [f"stays: {command}: no such command"]
    for guard, allowed in guards(table).items():
        named = [each[1] if isinstance(each, tuple) else each for each in allowed]
        problems += [f"{guard}: no state {s}" for s in named if s not in known]
    return problems


# ---------------------------------------------------------------- the moves


def wrong_moves(
    table: dict,
    run: Callable[[str | None, str, object], Iterable[str | None]],
    ways: dict[tuple[str | None, str], tuple] | None = None,
) -> list[str]:
    """Run each command in each state and say what the table has wrong. `run(state, command, way)`
    builds a record in `state`, runs `command` on it and returns the trail of states it saw, the
    first the one it built; `ways` gives the pairs that can end more than one way each of theirs
    (one run, `way` None, for any other). Every step of a trail must be a declared move, so a pair
    with none leaves the state as it was, and every declared move must be seen."""
    declared, seen, problems = set(table["transitions"]), set(), []
    for state in states(table):
        for command in commands(table):
            for way in (ways or {}).get((state, command), (None,)):
                trail = list(run(state, command, way))
                if trail[0] != state:
                    problems.append(f"the run of {command} in {state} starts in {trail[0]}")
                for source, to in pairwise(trail):
                    if source == to:
                        continue
                    seen.add((source, to, command))
                    if (source, to, command) not in declared:
                        problems.append(
                            f"{command} moves {source} to {to}, which the table doesn't declare"
                        )
    owed = [row for row in table["transitions"] if row[2] != BY_HAND and row not in seen]
    return problems + [f"never seen: {a} to {b} by {by}" for a, b, by in owed]


# ---------------------------------------------------------------- the readers


def missing_cells(table: dict, readers: dict[str, tuple]) -> list[str]:
    """Each declared state, no record included, a reader has no cell for. `readers` is
    `{"<module>.<function>": (ask, {state: answer})}`."""
    return [
        f"{state} in {name}"
        for name, (_, cells) in readers.items() for state in states(table) if state not in cells
    ]  # fmt: skip


def wrong_cells(readers: dict[str, tuple], state: str | None, answer: Callable) -> list[str]:
    """Each reader whose answer in `state` isn't its cell; `answer(ask)` asks one."""
    problems = []
    for name, (ask, cells) in readers.items():
        said, cell = answer(ask), cells.get(state, "no cell")
        if said != cell:
            problems.append(f"{name} in {state} says {said!r}, its cell {cell!r}")
    return problems


def called(fn: ast.AST) -> set[str]:
    """The name of every function `fn` calls, whatever it is reached through."""
    calls = (n.func for n in ast.walk(fn) if isinstance(n, ast.Call))
    return {getattr(f, "attr", getattr(f, "id", None)) for f in calls} - {None}


def keys_read(fn: ast.AST) -> set[str]:
    """Every key `fn` reads by name, `x["key"]` or `x.get("key")`; one it only writes is none."""
    found = set()
    for node in ast.walk(fn):
        if isinstance(node, ast.Subscript) and isinstance(node.ctx, ast.Load):
            key = node.slice
        elif isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "get" and node.args:
            key = node.args[0]
        else:
            continue
        if isinstance(key, ast.Constant) and isinstance(key.value, str):
            found.add(key.value)
    return found


def functions(module: str, source: str | ast.Module) -> dict[str, ast.AST]:
    """Each top-level function of script `module`, as `<module>.<name>`, its nested ones in it:
    from its source, or its parsed tree."""
    kinds = (ast.FunctionDef, ast.AsyncFunctionDef)
    tree = ast.parse(source) if isinstance(source, str) else source
    return {f"{module}.{fn.name}": fn for fn in tree.body if isinstance(fn, kinds)}


@functools.cache
def _script_tree(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"))


def script_tree(path: Path) -> ast.Module:
    """The tree of the script at `path`, parsed once per process (670 R13): read-only."""
    return _script_tree(Path(path).resolve())


def script_paths() -> list[Path]:
    """Every script of both plugins, trackers included."""
    folders = (ROOT / "scripts", ROOT / "plugins" / "factory" / "scripts")
    return [path for folder in folders for path in sorted(folder.rglob("*.py"))]


def found_in(module: str, source: str, reads: Callable[[str, ast.AST], bool]) -> set[str]:
    return {name for name, fn in functions(module, source).items() if reads(module, fn)}


def all_functions() -> dict[str, ast.AST]:
    """Every top-level function of both plugins' scripts: a fresh dict of the same nodes on each
    call, each script parsed once per process (670 R13)."""
    return dict(_all_functions())


@functools.cache
def _all_functions() -> dict[str, ast.AST]:
    found: dict[str, ast.AST] = {}
    for path in script_paths():
        found |= functions(path.stem, script_tree(path))
    return found


def found_in_scripts(reads: Callable[[str, ast.AST], bool]) -> set[str]:
    """Every function in both plugins' scripts that `reads(module, function)` says reads a state."""
    return {name for name, fn in all_functions().items() if reads(name.split(".")[0], fn)}


def unlisted(found: set[str], *lists: Iterable[str]) -> list[str]:
    """Each reader the scan found that no list names, and each listed that it no longer finds."""
    listed = set().union(*lists)
    return [f"{name} reads the state: list it" for name in sorted(found - listed)] + [
        f"{name} is listed and reads it no more" for name in sorted(listed - found)
    ]


# ---------------------------------------------------------------- the diagram


def _node(state: str | None) -> str:
    return "[*]" if state is None else re.sub(r"\W+", "_", state)


def diagram(table: dict) -> str:
    """The table as Mermaid's `stateDiagram-v2`, no record its start and end: an arrow for each
    move, two commands between the same two states on one, and one command's moves to one state
    from three or more states one arrow, from a node naming them."""
    sources: dict[tuple, list] = {}
    for source, to, command in table["transitions"]:
        sources.setdefault((to, command), []).append(source)
    groups: dict[tuple, str] = {}
    arrows: dict[tuple[str, str], list[str]] = {}
    for (to, command), froms in sources.items():
        named = tuple(s for s in froms if s is not None)
        many = named if len(named) >= 3 else ()
        nodes = [_node(s) for s in froms if s not in many]
        if many:
            nodes.append(groups.setdefault(many, f"any_{len(groups) + 1}"))
        for node in nodes:
            arrows.setdefault((node, _node(to)), []).append(command)
    lines = [_node(s) if _node(s) == s else f'state "{s}" as {_node(s)}' for s in table["states"]]
    lines += [f'state "{", ".join(g[:-1])} or {g[-1]}" as {node}' for g, node in groups.items()]
    lines += [f"{a} --> {b}: {', '.join(by)}" for (a, b), by in arrows.items()]
    return "stateDiagram-v2\n" + "".join(f"    {line}\n" for line in lines)


# ---------------------------------------------------------------- a repo built once


def copy_repo(made: Path, where: Path) -> Path:
    """A copy at `where` of the repo at `made`, its linked worktrees inside it, each worktree's two
    pointers (its `.git` file, and its `gitdir` in the git dir) set to the copy: a lifecycle's repo
    is built once for its file, and each case takes a copy."""
    shutil.copytree(made, where, symlinks=True)
    links = [*(where / ".git" / "worktrees").glob("*/gitdir")]
    links += (where / ".claude" / "worktrees").glob("*/.git")
    for link in links:
        text = link.read_text(encoding="utf-8")
        for old in {str(made), str(made.resolve())}:
            text = text.replace(old + "/", f"{where.resolve()}/")
        link.write_text(text, encoding="utf-8", newline="\n")
    return where
