# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""The test files a factory build round's diff can affect, for this repo's `round-check.sh`.

Named by `[commands] round_check` through that script, so only a factory round gate in this repo
runs it: `factory.py gate` hands the round's changed paths in `SDLC_CHANGED`, one a line, and the
merge base in `SDLC_FORK`. It prints the test files to run, one a line, sorted, or `tests/` alone
for the whole suite. Every rule widens on doubt, and any error prints `tests/`; rule (e) alone
reads what a test starts, and a start it can't read is left to the other rules.

- A path no rule maps runs everything: the project's files (`WIDEN`), anything under `tests/`
  that isn't a `tests/test_*.py`, and Python outside the scripts' folders.
- A script is a `.py` under `SCRIPT_DIRS`. Its top-level definitions (functions, classes,
  constants) whose lines `git diff -U0 $SDLC_FORK` touches, on either side, are changed; a
  definition owns the comment lines directly above it, and a blank line counts nowhere. Each
  test file whose text names a changed one, as a whole word, runs. Then a definition across the
  scripts and the tests' own helpers that reads a changed one, as a module-level name or an
  attribute in a chain rooted at one (`sdlc.<name>`, `sdlc.closing.<name>`, never a local that
  shares its name), is a caller, and so is a reader of a caller, up to `CALLER_DEPTH` hops from
  the changed definition; a caller read by more than `HUB_READERS` definitions (a hub, every
  command reads it) is a caller, but its readers are not followed. Each test file reading a
  caller the same way, or asking for it as a fixture, runs. A caller registered as a command
  (`@command("<name>")`, which `main()` dispatches to from argv) also runs each test file holding
  its name as a string where an argv is built (`argv_strings()`: a call's positional argument,
  an element of a list or tuple passed to a call or assigned to a name).
- A changed line outside every definition, a script that won't parse, or one git doesn't track,
  runs the tests naming the script's file name or its stem.
- A changed `tests/test_*.py` runs. A test whose code starts a script as a process runs on a
  script change when `main()` or a command is in a changed definition's bounded reach (within
  `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, a
  deleted definition, no top-level `main()`, or that won't parse (`starts_script()`): it
  imports `uv_run`, or a `subprocess` call in it, or in a function of the tests' own helpers it
  reads, has an argv naming `--script` or a script's path, through the values its scope, the
  module or the helpers assign a name, or a loaded module's own path (`<module>.__file__`, or a
  name a script assigns its own file, `FACTORY_SCRIPT`). A test that won't parse counts; a
  docstring, a comment or an asserted string never does. An argv it can't read (a parameter, an
  unknown call's result, an alias of `subprocess.run`) starts nothing here; the name graph still
  reaches what the test calls.
- Any other path (a skill, an agent, a doc) runs the tests naming the path, its file name, or a
  parent folder's name.
- `ALWAYS` runs every time.

It runs nothing but `git`, and writes nothing.
"""

from __future__ import annotations

import ast
import os
import re
import subprocess
import symtable
import sys
from pathlib import Path, PurePosixPath

WHOLE = "tests/"
WIDEN = {"pyproject.toml", "uv.lock", "check.sh", "round-check.sh", ".sdlc/round-tests.py"}
SCRIPT_DIRS = ("scripts/", "plugins/factory/scripts/")
ALWAYS = [
    "tests/test_skills.py",
    "tests/test_nothing_local.py",
    "tests/test_defaults.py",
    "tests/test_modules.py",
    "tests/test_windows.py",
    "tests/test_suite_shape.py",
]
# How far a changed definition's readers are followed, in hops from it; and the fan-in past which
# a reached definition (read by nearly every command: the config, the trunk) is a hub, taken but
# never followed.
CALLER_DEPTH = 2
HUB_READERS = 10
HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", re.M)
WORD_RE = re.compile(r"\w+")
STARTERS = {"run", "Popen", "check_output", "check_call", "call"}
# The calls an argv's path passes through unchanged: `str(SCRIPT)`, `SCRIPT.as_posix()`.
PATH_CALLS = {"str", "Path", "PurePath", "PurePosixPath", "fspath", "as_posix", "resolve",
              "absolute", "joinpath"}  # fmt: skip
# The key under which `runners()` hands `_strings()` the attributes naming a loaded script's own
# path: `__file__`, and each module-level name a script assigns its own file (`self_paths()`).
SELF_KEY = "<self paths>"


def _git(root: Path, *args: str) -> str | None:
    done = subprocess.run(
        ["git", *args], cwd=root, capture_output=True, encoding="utf-8", errors="replace"
    )
    return done.stdout if done.returncode == 0 else None


def kind(path: str) -> str:
    """`widen`, `test`, `script` or `text`."""
    if path in WIDEN:
        return "widen"
    if path.startswith("tests/"):
        name = path[len("tests/") :]
        test = "/" not in name and name.startswith("test_") and name.endswith(".py")
        return "test" if test else "widen"
    if path.endswith(".py"):
        own = path.startswith(".sdlc/") and path.count("/") == 1
        return "script" if path.startswith(SCRIPT_DIRS) or own else "widen"
    return "text"


def _defined(node: ast.stmt) -> set[str]:
    if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
        return {node.name}
    targets = node.targets if isinstance(node, ast.Assign) else []
    if isinstance(node, ast.AnnAssign):
        targets = [node.target]
    return {n.id for t in targets for n in ast.walk(t) if isinstance(n, ast.Name)}


def _parse(text: str) -> ast.Module | None:
    try:
        return ast.parse(text)
    except (SyntaxError, ValueError):
        return None


def spans(text: str) -> list[tuple[int, int, set[str]]] | None:
    """Each top-level statement as `(first, last, names)`, 1-based and inclusive, a definition's
    span taking its decorators and the comment lines directly above it; None when it won't
    parse."""
    tree = _parse(text)
    if tree is None:
        return None
    lines = text.splitlines()
    out = []
    for node in tree.body:
        names = _defined(node)
        first = min([node.lineno, *(d.lineno for d in getattr(node, "decorator_list", []))])
        while names and first > 1 and lines[first - 2].lstrip().startswith("#"):
            first -= 1
        out.append((first, node.end_lineno or node.lineno, names))
    return out


def _touched(text: str, numbers: list[int]) -> tuple[set[str], bool]:
    """The names whose spans hold any of `numbers` in `text`, and whether any non-blank one lies
    outside every definition (or the text won't parse)."""
    lines = text.splitlines()
    numbers = [n for n in numbers if n <= len(lines) and lines[n - 1].strip()]
    found = spans(text)
    if found is None:
        return set(), bool(numbers)
    names, loose = set(), False
    for n in numbers:
        owner = next((s for s in found if s[0] <= n <= s[1]), None)
        if owner and owner[2]:
            names |= owner[2]
        else:
            loose = True
    return names, loose


def changed_names(root: Path, path: str, fork: str) -> tuple[set[str], bool]:
    """The definitions `path`'s diff against `fork` touches on either side, and whether it made a
    module-level change; an untracked script counts whole."""
    file = root / path
    new = file.read_text(encoding="utf-8", errors="replace") if file.is_file() else ""
    if file.is_file() and not (_git(root, "ls-files", "--", path) or "").strip():
        everything = list(range(1, len(new.splitlines()) + 1))
        names, _ = _touched(new, everything)
        return names, True
    old = _git(root, "show", f"{fork}:{path}") or ""
    diff = _git(root, "diff", "-U0", "--no-renames", "--no-color", "--no-ext-diff", fork, "--",
                path)  # fmt: skip
    if diff is None:
        return set(), True
    before, after = [], []
    for m in HUNK_RE.finditer(diff):
        a, b = int(m.group(1)), int(m.group(2) or 1)
        c, d = int(m.group(3)), int(m.group(4) or 1)
        before += range(a, a + b)
        after += range(c, c + d)
    old_names, old_loose = _touched(old, before)
    new_names, new_loose = _touched(new, after)
    return old_names | new_names, old_loose or new_loose


def _graph_files(root: Path) -> list[Path]:
    found = [p for d in SCRIPT_DIRS for p in (root / d).rglob("*.py")]
    found += (root / ".sdlc").glob("*.py")
    found += [p for p in (root / "tests").glob("*.py") if not p.name.startswith("test_")]
    return sorted(set(found))


def _globals(table: symtable.SymbolTable) -> set[str]:
    """The module-level names a scope and the scopes inside it read: never a local or parameter
    that shares a definition's name."""
    found = {s.get_name() for s in table.get_symbols() if s.is_referenced() and s.is_global()}
    for child in table.get_children():
        found |= _globals(child)
    return found


def references(text: str) -> list[tuple[set[str], set[str]]]:
    """Each top-level definition in `text` as `(names, refs)`: the module-level names it reads
    (`symtable`'s globals, its decorators' and defaults' names, which the module evaluates) and
    each attribute of one (`sdlc.<name>`, `factory.<name>`, the live bindings). [] when it won't
    parse."""
    tree = _parse(text)
    try:
        top = symtable.symtable(text, "<script>", "exec") if tree else None
    except (SyntaxError, ValueError):
        top = None
    if tree is None or top is None:
        return []
    scopes = {(t.get_name(), t.get_lineno()): t for t in top.get_children()}
    out = []
    for node in tree.body:
        own = _defined(node)
        if not own:
            continue
        table = scopes.get((getattr(node, "name", None), node.lineno))
        if table is None:
            # A constant, or a scope symtable didn't give: every name it reads, at module level.
            seen = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
        else:
            outer = [*getattr(node, "decorator_list", []), *getattr(node, "bases", [])]
            args = getattr(node, "args", None)
            outer += [*args.defaults, *(d for d in args.kw_defaults if d)] if args else []
            seen = _globals(table) | {
                n.id for o in outer for n in ast.walk(o) if isinstance(n, ast.Name)
            }
        attrs = {n.attr for n in ast.walk(node)
                 if isinstance(n, ast.Attribute) and _root_name(n) in seen}  # fmt: skip
        out.append((own, seen | attrs))
    return out


def _root_name(node: ast.Attribute) -> str | None:
    """The bare name an attribute chain starts from (`sdlc` in `sdlc.factory_records.x`), or None
    when it starts from a call, a subscript or anything else."""
    value = node.value
    while isinstance(value, ast.Attribute):
        value = value.value
    return value.id if isinstance(value, ast.Name) else None


def commands(root: Path) -> dict[str, str]:
    """Each definition decorated `@command("<name>", …)` across the scripts, as its command name:
    `main()` dispatches by the name from argv, never by naming the definition."""
    found = {}
    for path in _graph_files(root):
        tree = _parse(path.read_text(encoding="utf-8", errors="replace"))
        for node in tree.body if tree else []:
            for d in getattr(node, "decorator_list", []):
                func = d.func if isinstance(d, ast.Call) else None
                named = func.id if isinstance(func, ast.Name) else getattr(func, "attr", None)
                first = d.args[0] if isinstance(d, ast.Call) and d.args else None
                if named == "command" and isinstance(first, ast.Constant):
                    found[node.name] = str(first.value)
    return found


def reach(root: Path, names: set[str]) -> set[str]:
    """`names`' bounded reach (`_bounded()`), read from the scripts and the tests' helpers."""
    defs = []
    for path in _graph_files(root):
        defs += references(path.read_text(encoding="utf-8", errors="replace"))
    return _bounded(defs, names)


def _bounded(
    defs: list[tuple[set[str], set[str]]],
    names: set[str],
    depth: int = CALLER_DEPTH,
    hub: int = HUB_READERS,
) -> set[str]:
    """`names` and the definitions in `defs` reading one of them, followed `depth` hops: every
    direct reader is taken, and a reader read by more than `hub` definitions is taken but its
    own readers are not followed."""
    readers: dict[str, set[str]] = {}
    fan_in: dict[str, int] = {}
    for own, refs in defs:
        for ref in refs:
            readers.setdefault(ref, set()).update(own)
            fan_in[ref] = fan_in.get(ref, 0) + 1
    found, frontier = set(names), set(names)
    for _ in range(depth):
        step = {r for name in frontier for r in readers.get(name, ())} - found
        found |= step
        frontier = {name for name in step if fan_in.get(name, 0) <= hub}
    return found


def _reach(defs: list[tuple[set[str], set[str]]], names: set[str]) -> set[str]:
    """`names` and every definition in `defs` reading one of them, to a fixed point."""
    found = set(names)
    grew = True
    while grew:
        grew = False
        for own, refs in defs:
            if refs & found and not own <= found:
                found |= own
                grew = True
    return found


def code_names(text: str) -> set[str]:
    """The module-level names a test file reads (`references()`) and the parameters of its
    top-level functions, which ask for fixtures; every word of it when it won't parse."""
    tree = _parse(text)
    if tree is None:
        return set(WORD_RE.findall(text))
    found = {r for _, refs in references(text) for r in refs}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            a = node.args
            found |= {x.arg for x in (*a.posonlyargs, *a.args, *a.kwonlyargs)}
    return found


SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)


def _own(scope: ast.AST):
    """The nodes under `scope` that are its own: a nested function or class is yielded, never
    entered."""
    todo = list(ast.iter_child_nodes(scope))
    while todo:
        node = todo.pop()
        yield node
        if not isinstance(node, SCOPES):
            todo.extend(ast.iter_child_nodes(node))


def _assigned(scope: ast.AST) -> dict[str, list[ast.expr]]:
    """Every value a scope assigns to each bare name, outside its nested scopes, a loop's names
    included: a variable's argv is read through all of them, which only widens."""
    found: dict[str, list[ast.expr]] = {}
    for node in _own(scope):
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign | ast.NamedExpr) and node.value is not None:
            targets, value = [node.target], node.value
        elif isinstance(node, ast.For | ast.AsyncFor | ast.comprehension):
            targets, value = [node.target], node.iter  # each loop name, read as anything it walks
        else:
            continue
        for target in targets:
            for name in (n for n in ast.walk(target) if isinstance(n, ast.Name)):
                found.setdefault(name.id, []).append(value)
    return found


def _joined(sides: list[set[str]], sep: str) -> set[str]:
    out = {""}
    for side in sides:
        out = {f"{a}{sep}{b}" if a and b else a or b for a in out for b in side or {""}}
        if len(out) > 256:  # a guard on a pathological product: every side's strings, unjoined,
            return out | {s for side in sides for s in side}  # which only widens
    return out


def _strings(node: ast.AST, assigned: dict, seen: frozenset = frozenset()) -> set[str]:
    """The strings an argv expression can hold: constants, f-strings and `/`-joined paths, read
    through the variables assigned and the path conversions (`PATH_CALLS`)."""
    if isinstance(node, ast.Constant):
        return {node.value} if isinstance(node.value, str) else set()
    if isinstance(node, ast.JoinedStr):
        parts = [v.value if isinstance(v, ast.FormattedValue) else v for v in node.values]
        return _joined([_strings(p, assigned, seen) for p in parts], "")
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div | ast.Add):
        sep = "/" if isinstance(node.op, ast.Div) else ""
        return _joined([_strings(s, assigned, seen) for s in (node.left, node.right)], sep)
    if isinstance(node, ast.Attribute) and node.attr in {"__file__", *assigned.get(SELF_KEY, ())}:
        return {f"scripts/{node.attr}.py"}  # a loaded script's own path, whichever script it is
    if isinstance(node, ast.Name):
        if node.id in seen:
            return set()
        values = assigned.get(node.id, [])
        return {s for v in values for s in _strings(v, assigned, seen | {node.id})}
    if isinstance(node, ast.Call):
        func = node.func
        if isinstance(func, ast.Attribute) and func.attr in PATH_CALLS:
            parts = [func.value, *node.args]  # `ROOT.joinpath("scripts", "app.py")`
        elif getattr(func, "id", None) in PATH_CALLS:
            parts = list(node.args)  # `Path(ROOT, "scripts", "app.py")`, `str(SCRIPT)`
        else:
            return set()  # any other call's result is unknown here
        return _joined([_strings(p, assigned, seen) for p in parts], "/")
    if isinstance(node, ast.List | ast.Tuple | ast.Set):
        return {s for e in node.elts for s in _strings(e, assigned, seen)}
    if isinstance(node, ast.Starred):
        return _strings(node.value, assigned, seen)
    return set()


def _names_script(text: str) -> bool:
    """`--script`, or a script's path (`kind()`'s), anywhere in an argv string's words."""
    for word in text.split():
        if word == "--script":
            return True
        parts = PurePosixPath(word.strip("'\"").replace("\\", "/")).parts
        if any(kind("/".join(parts[i:])) == "script" for i in range(len(parts))):
            return True
    return False


def _starts(scope: ast.AST, outer: dict) -> bool:
    """Whether a `subprocess` call (`run`, `Popen`, `check_output`, `check_call` or `call`, as an
    attribute or an imported name) in `scope` or a scope nested in it has an argv naming a script,
    a name read from its own scope's assignments, else the enclosing ones' (`outer`)."""
    assigned = {**outer, **_assigned(scope)}
    own = list(_own(scope))
    if any(isinstance(n, SCOPES) and _starts(n, assigned) for n in own):
        return True
    for call in (n for n in own if isinstance(n, ast.Call)):
        func = call.func
        named = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", None)
        if named not in STARTERS:
            continue
        argv = [*call.args[:1], *(k.value for k in call.keywords if k.arg == "args")]
        if any(_names_script(s) for a in argv for s in _strings(a, assigned)):
            return True
    return False


def _imports_uv_run(tree: ast.AST) -> bool:
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and (node.module or "").split(".")[0] == "uv_run":
            return True
        if isinstance(node, ast.Import) and any(a.name == "uv_run" for a in node.names):
            return True
    return False


def self_paths(root: Path) -> set[str]:
    """The module-level names a script assigns its own file from `__file__` (`FACTORY_SCRIPT =
    Path(__file__).resolve()`), never a folder (`.parent`, `.parents`): a test reading one on the
    module it loaded starts that script."""
    found = set()
    for path in _graph_files(root):
        if kind(path.relative_to(root).as_posix()) != "script":
            continue
        tree = _parse(path.read_text(encoding="utf-8", errors="replace"))
        for node in tree.body if tree is not None else []:
            walked = list(ast.walk(node.value)) if isinstance(node, ast.Assign) else []
            if any(isinstance(n, ast.Name) and n.id == "__file__" for n in walked) and not any(
                isinstance(n, ast.Attribute) and n.attr in ("parent", "parents") for n in walked
            ):
                targets = [n for t in node.targets for n in ast.walk(t)]
                found |= {n.id for n in targets if isinstance(n, ast.Name)}
    return found


def runners(root: Path) -> tuple[set[str], dict]:
    """The tests' own helpers (`tests/*.py` that aren't a test), read for the test files: the
    top-level definitions that start a script as a process (`_starts()`), with each helper
    definition reading one, to a fixed point; and the names the helpers assign at module level,
    which a test importing one (`FACTORY_PY`) reads its argv through, with the scripts' own paths
    under `SELF_KEY` (`self_paths()`)."""
    trees = []
    for path in sorted((root / "tests").glob("*.py")):
        text = path.read_text(encoding="utf-8", errors="replace")
        tree = None if path.name.startswith("test_") else _parse(text)
        if tree is not None:
            trees.append((text, tree))
    shared: dict = {SELF_KEY: self_paths(root)}
    for _, tree in trees:
        for name, values in _assigned(tree).items():
            shared.setdefault(name, []).extend(values)
    starting, defs = set(), []
    for text, tree in trees:
        own = {**shared, **_assigned(tree)}
        starting |= {node.name for node in tree.body
                     if isinstance(node, SCOPES) and _starts(node, own)}  # fmt: skip
        defs += references(text)
    return _reach(defs, starting), shared


def starts_script(text: str, helpers: tuple[set[str], dict]) -> bool:
    """Whether a test file's code starts a script as a process: it imports `uv_run`, a call in it
    starts one (`_starts()`, a name it doesn't assign read through the helpers'), or it reads a
    helper that does (`runners()`); True when it won't parse."""
    tree = _parse(text)
    if tree is None:
        return True
    names, shared = helpers
    return _imports_uv_run(tree) or _starts(tree, shared) or bool(code_names(text) & names)


def _names(text: str, needle: str) -> bool:
    return re.search(rf"(?<![\w-]){re.escape(needle)}(?![\w-])", text) is not None


def argv_strings(text: str) -> set[str]:
    """The string constants a test file holds where an argv is built: a call's positional
    argument, an element of a list or tuple passed to a call (positionally or as `args=`), or
    one assigned to a name; every word of it when it won't parse."""
    tree = _parse(text)
    if tree is None:
        return set(WORD_RE.findall(text))
    held: list[ast.expr] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            held += node.args
            held += [k.value for k in node.keywords if k.arg == "args"]
        elif isinstance(node, ast.Assign | ast.AnnAssign) and node.value is not None:
            if isinstance(node.value, ast.List | ast.Tuple):
                held += node.value.elts
    out = set()
    for value in held:
        elts = value.elts if isinstance(value, ast.List | ast.Tuple) else [value]
        out |= {e.value for e in elts if isinstance(e, ast.Constant) and isinstance(e.value, str)}
    return out


def _tests(root: Path) -> dict[str, str]:
    return {f"tests/{p.name}": p.read_text(encoding="utf-8", errors="replace")
            for p in sorted((root / "tests").glob("test_*.py"))}  # fmt: skip


def select_names(root: Path, names: set[str], starters: bool = False) -> list[str]:
    """The test files to run for the script definitions `names` changed alone, with no git call:
    `ALWAYS`, the tests naming one, those reading their bounded reach in code (`reach()`) or a
    reached command's name in an argv, and the tests that start a script, when `starters` (a
    changed script with a module-level change, or no `main()`) or the bounded reach holds `main`
    or a command."""
    tests = _tests(root)
    picked = {p for p in ALWAYS if p in tests}
    bounded = reach(root, names) if names else set()
    found = commands(root)
    if starters or bounded & ({"main"} | set(found)):
        helpers = runners(root)
        picked |= {t for t, text in tests.items() if starts_script(text, helpers)}
    if names:
        run = {c for d, c in found.items() if d in bounded}
        picked |= {
            t for t, text in tests.items()
            if set(WORD_RE.findall(text)) & names or code_names(text) & bounded
            or run & argv_strings(text)
        }  # fmt: skip
    return sorted(picked)


def _entry_known(file: Path, changed: set[str]) -> bool:
    """Whether the graph can tell what reaches a script's changed definitions: it defines a
    top-level `main()` and still defines each of `changed` (a deleted one, a `@command` among
    them, is read by nothing). False when it is gone or won't parse."""
    text = file.read_text(encoding="utf-8", errors="replace") if file.is_file() else ""
    found = spans(text)
    defined = set().union(*(names for _, _, names in found)) if found else set()
    return "main" in defined and changed <= defined


def select(root: Path, changed: list[str], fork: str) -> list[str]:
    """The test files to run for `changed` against `fork`, or `[WHOLE]`."""
    kinds = {p: kind(p) for p in changed}
    if "widen" in kinds.values():
        return [WHOLE]
    tests = _tests(root)
    picked = {p for p, k in kinds.items() if k == "test" and p in tests}
    names: set[str] = set()
    starters = False
    for path in (p for p, k in kinds.items() if k == "script"):
        found, loose = changed_names(root, path, fork)
        names |= found
        starters = starters or loose or not _entry_known(root / path, found)
        if loose:
            stem = PurePosixPath(path)
            picked |= {t for t, text in tests.items()
                       if stem.name in text or _names(text, stem.stem)}  # fmt: skip
    picked |= set(select_names(root, names, starters=starters))
    for path in (p for p, k in kinds.items() if k == "text"):
        pure = PurePosixPath(path)
        needles = [path, pure.name, *(part for part in pure.parent.parts if part != ".")]
        picked |= {t for t, text in tests.items() if any(_names(text, n) for n in needles)}
    return sorted(picked)


def main() -> int:
    changed, fork = os.environ.get("SDLC_CHANGED"), os.environ.get("SDLC_FORK")
    root = Path.cwd()
    if changed is None or not fork or _git(root, "cat-file", "-e", f"{fork}^{{commit}}") is None:
        print(WHOLE)
        return 0
    try:
        picked = select(root, [p for p in changed.split("\n") if p], fork)
    except Exception as e:  # a selector that can't tell runs everything, never less
        print(f"round-tests: {e}; running every test", file=sys.stderr)
        picked = [WHOLE]
    print("\n".join(picked))
    return 0


if __name__ == "__main__":
    sys.exit(main())
