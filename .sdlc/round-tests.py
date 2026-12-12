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
- A touched definition whose code is the same on both sides once its docstrings are removed
  (`_stripped()`: comments and formatting are in no AST) is prose-only: it runs the tests naming
  it and those whose code reads a docstring or source, or the changed script's file
  (`reads_doc()`), and follows no caller and starts nothing by itself. While a script or a
  helper reads a live docstring (`reads_live_doc()`), nothing is prose-only.
- A changed line outside every definition, a script that won't parse, or one git doesn't track,
  runs the tests naming the script's file name or its stem. A comment line outside every
  statement is no change, but for the `#!` line and the PEP 723 block (`_inert()`); it runs the
  tests `reads_doc()` picks, as a prose-only definition does.
- Any change to a script runs the tests reading it as a file (`reads_source()`): `read_text`,
  `read_bytes` or `open` on a path naming it, or such a read in a file that lists a checkout
  folder holding it (`for p in SCRIPTS.glob("*.py")`, `lists()`).
- A changed `tests/test_*.py` runs. A test whose code starts a script as a process runs on a
  script change when `main()` or a command is in a changed definition's bounded reach (within
  `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, a
  deleted definition, no top-level `main()` unless a loader binds it (a bound module,
  `bound_modules()`: `retro = _load_retro()`, whose definitions reach the loader's commands
  through `retro.<name>`), or that won't parse (`starts_script()`): it
  imports `uv_run`, or a `subprocess` call in it, or in a function of the tests' own helpers it
  reads, has an argv naming `--script` or a script's path, through the values its scope, the
  module or the helpers assign a name, or a loaded module's own path (`<module>.__file__`, or a
  name a script assigns its own file, `FACTORY_SCRIPT`). A test that won't parse counts; a
  docstring, a comment or an asserted string never does. An argv it can't read (a parameter, an
  unknown call's result, an alias of `subprocess.run`) starts nothing here; the name graph still
  reaches what the test calls.
- Any other path (a skill, an agent, a doc) runs the tests naming the path, its file name, or a
  folder name below its top level (`ship` in `skills/ship/SKILL.md`; `plugins/factory/` removed
  first), never the top-level folder's (`docs`); and the tests whose code lists a checkout folder
  holding it (`lists()`: `glob`, `rglob`, `iterdir`, `os.walk`, …, the folder read as an argv
  is, a module function's parameter as what the module's calls pass it, a scratch folder such
  as `tmp_path` listing nothing, and a part, a pattern or a listed name it can't read any
  folders or files under what it can).
- `ALWAYS` runs every time.

It runs nothing but `git`, and writes nothing.
"""

from __future__ import annotations

import ast
import copy
import os
import re
import subprocess
import symtable
import sys
from fnmatch import fnmatchcase
from pathlib import Path, PurePosixPath

WHOLE = "tests/"
WIDEN = {"pyproject.toml", "uv.lock", "check.sh", "round-check.sh", ".sdlc/round-tests.py"}
SCRIPT_DIRS = ("scripts/", "plugins/factory/scripts/")
FACTORY_PREFIX = "plugins/factory/"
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
# A test file's own `__file__`, as `_folders()` places it: one folder below the checkout's root.
OWN_FILE = "tests/__file__"
DOC_SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
# The calls that read a docstring or a definition's source, in a test (R9); a script reading a
# live docstring (`__doc__`, `getdoc`) makes no edit prose-only (`reads_live_doc()`).
DOC_CALLS = {"getdoc", "getsource", "getsourcelines", "getcomments", "get_docstring"}
READ_CALLS = {"read_text", "read_bytes"}
# The path methods that list a folder, and the calls a listing passes through unchanged.
LISTINGS = ("glob", "rglob", "iterdir")
WRAPPERS = {"sorted", "list", "tuple", "set", "reversed", "iter"}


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


def _inert(lines: list[str]) -> set[int]:
    """The 1-based comment lines that change nothing the script runs: every line starting `#`,
    but for a `#!` line and the PEP 723 block (`# /// script` to `# ///`), which do."""
    out, block = set(), False
    for n, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped == "# /// script":
            block = True
        elif block:
            block = stripped != "# ///"
        elif stripped.startswith("#") and not stripped.startswith("#!"):
            out.add(n)
    return out


def _touched(text: str, numbers: list[int]) -> tuple[set[str], bool, bool]:
    """The names whose spans hold any of `numbers` in `text`, whether any non-blank one lies
    outside every definition (or the text won't parse), a comment line outside every statement
    (`_inert()`) excepted, and whether any is such a comment line."""
    lines = text.splitlines()
    numbers = [n for n in numbers if n <= len(lines) and lines[n - 1].strip()]
    found = spans(text)
    if found is None:
        return set(), bool(numbers), False
    names, loose, comment, inert = set(), False, False, _inert(lines)
    for n in numbers:
        owner = next((s for s in found if s[0] <= n <= s[1]), None)
        if owner and owner[2]:
            names |= owner[2]
        elif owner or n not in inert:  # a `#` line inside a statement may be in a string
            loose = True
        else:
            comment = True
    return names, loose, comment


def _stripped(node: ast.stmt) -> str:
    """A statement's AST with every docstring inside it removed (its own and its nested
    functions' and classes'), positions left out: what its code is, comments and formatting
    being in no AST."""
    node = copy.deepcopy(node)
    for n in ast.walk(node):
        body = getattr(n, "body", None) if isinstance(n, DOC_SCOPES) else None
        first = body[0] if body and isinstance(body[0], ast.Expr) else None
        if first and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
            n.body = body[1:]
    return ast.dump(node, include_attributes=False)


def _prose_only(old: ast.Module | None, new: ast.Module | None, name: str) -> bool:
    """Whether `name` is defined once on each side and its code (`_stripped()`) is the same."""
    if old is None or new is None:
        return False
    sides = [[n for n in tree.body if name in _defined(n)] for tree in (old, new)]
    if any(len(side) != 1 for side in sides):
        return False
    return _stripped(sides[0][0]) == _stripped(sides[1][0])


def changed_names(root: Path, path: str, fork: str) -> tuple[set[str], set[str], bool, bool]:
    """The definitions `path`'s diff against `fork` touches on either side, as code changes and
    prose-only ones (`_prose_only()`), whether it made a module-level change, and whether it
    touched a comment line outside every statement; an untracked script counts whole."""
    file = root / path
    new = file.read_text(encoding="utf-8", errors="replace") if file.is_file() else ""
    if file.is_file() and not (_git(root, "ls-files", "--", path) or "").strip():
        everything = list(range(1, len(new.splitlines()) + 1))
        names, _, _ = _touched(new, everything)
        return names, set(), True, False
    old = _git(root, "show", f"{fork}:{path}") or ""
    diff = _git(root, "diff", "-U0", "--no-renames", "--no-color", "--no-ext-diff", fork, "--",
                path)  # fmt: skip
    if diff is None:
        return set(), set(), True, False
    before, after = [], []
    for m in HUNK_RE.finditer(diff):
        a, b = int(m.group(1)), int(m.group(2) or 1)
        c, d = int(m.group(3)), int(m.group(4) or 1)
        before += range(a, a + b)
        after += range(c, c + d)
    old_names, old_loose, old_comment = _touched(old, before)
    new_names, new_loose, new_comment = _touched(new, after)
    names = old_names | new_names
    old_tree, new_tree = _parse(old), _parse(new)
    prose = {n for n in names if _prose_only(old_tree, new_tree, n)}
    return names - prose, prose, old_loose or new_loose, old_comment or new_comment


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


def _helper_trees(root: Path) -> list[tuple[str, ast.Module]]:
    """The tests' own helpers (`tests/*.py` that aren't a test) that parse, as `(text, tree)`."""
    trees = []
    for path in sorted((root / "tests").glob("*.py")):
        text = path.read_text(encoding="utf-8", errors="replace")
        tree = None if path.name.startswith("test_") else _parse(text)
        if tree is not None:
            trees.append((text, tree))
    return trees


def _shared(root: Path, trees: list[tuple[str, ast.Module]]) -> dict:
    shared: dict = {SELF_KEY: self_paths(root)}
    for _, tree in trees:
        for name, values in _assigned(tree).items():
            shared.setdefault(name, []).extend(values)
    return shared


def shared_assigned(root: Path) -> dict:
    """The names the tests' helpers assign at module level, which a test importing one
    (`FACTORY_PY`) reads a path through, with the scripts' own paths under `SELF_KEY`."""
    return _shared(root, _helper_trees(root))


def runners(root: Path) -> tuple[set[str], dict]:
    """The tests' own helpers, read for the test files: the top-level definitions that start a
    script as a process (`_starts()`), with each helper definition reading one, to a fixed point;
    and the names they assign at module level (`shared_assigned()`)."""
    trees = _helper_trees(root)
    shared = _shared(root, trees)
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


def _inner(path: str) -> list[str]:
    """The folder names of a text path below its top level, once a leading `plugins/factory/` is
    removed: `ship` in `skills/ship/SKILL.md`, none in `docs/REFERENCE.md`."""
    parts = PurePosixPath(path).parts
    if path.startswith(FACTORY_PREFIX):
        parts = parts[len(PurePosixPath(FACTORY_PREFIX).parts) :]
    return list(parts[1:-1])


def _arguments(tree: ast.Module) -> dict[str, dict[str, list[ast.expr]]]:
    """Each top-level function's parameters, as the values its calls in the same module pass
    them (`_prose(ROOT)` gives `_prose(root)`'s `root` the value `ROOT`), positionally or by
    keyword. A name the calling function assigns (a local, a loop's name) is read as the values
    it assigns, and a caller's own parameter passed on as what its callers pass it. A parameter
    no call passes has none, and reads as a value it can't read (`tmp_path`)."""
    defs = {n.name: n.args for n in tree.body if isinstance(n, ast.FunctionDef)}
    local = {n.name: _assigned(n) for n in tree.body if isinstance(n, ast.FunctionDef)}
    params = {f: {a.arg for a in (*x.posonlyargs, *x.args, *x.kwonlyargs)} for f, x in defs.items()}
    raw: dict[tuple[str, str], list[tuple[ast.expr, str | None]]] = {}
    for top in tree.body:
        caller = top.name if isinstance(top, ast.FunctionDef) else None
        for call in (n for n in ast.walk(top) if isinstance(n, ast.Call)):
            callee = getattr(call.func, "id", None)
            if callee not in defs:
                continue
            names = [a.arg for a in (*defs[callee].posonlyargs, *defs[callee].args)]
            pairs = []
            for name, value in zip(names, call.args, strict=False):
                if isinstance(value, ast.Starred):
                    break
                pairs.append((name, value))
            pairs += [(k.arg, k.value) for k in call.keywords if k.arg]
            for name, value in pairs:
                raw.setdefault((callee, name), []).append((value, caller))

    def expand(value: ast.expr, caller: str | None, seen: frozenset) -> list[ast.expr]:
        mark = ("local", caller, getattr(value, "id", None))
        if not (isinstance(value, ast.Name) and caller) or mark in seen:
            return [value]
        if value.id in local[caller]:
            names = seen | {mark}
            return [e for v in local[caller][value.id] for e in expand(v, caller, names)]
        if value.id in params[caller] and (caller, value.id) not in seen:
            return resolve((caller, value.id), seen | {(caller, value.id)})
        return [value]

    def resolve(key: tuple[str, str], seen: frozenset) -> list[ast.expr]:
        return [
            e for value, caller in raw.get(key, []) for e in expand(value, caller, seen | {key})
        ]

    found: dict[str, dict[str, list[ast.expr]]] = {}
    for callee, name in raw:
        found.setdefault(callee, {})[name] = resolve((callee, name), frozenset())
    return found


def _scoped_calls(scope: ast.AST, outer: dict):
    """Each call in `scope` and the scopes nested in it, with the names read where it is: its own
    scope's assignments over the enclosing ones' (`outer`), and a top-level function's parameters
    read as the values its module's calls pass them (`_arguments()`)."""
    assigned = {**outer, **_assigned(scope)}
    passed = _arguments(scope) if isinstance(scope, ast.Module) else {}
    for node in _own(scope):
        if isinstance(node, SCOPES):
            given = passed.get(getattr(node, "name", ""), {})
            yield from _scoped_calls(node, {**assigned, **given})
        elif isinstance(node, ast.Call):
            yield node, assigned


def _folders(node: ast.AST, assigned: dict, seen: frozenset = frozenset()) -> set[str] | None:
    """The checkout folders a listing's receiver can be, relative to the checkout (`""` its root),
    or None for a scratch folder: one built on a parameter or a value it can't read (`tmp_path`,
    an unknown call's result). A folder built on `__file__` is in the checkout: a test's own is
    `tests/<file>`, so `Path(__file__).parents[1]` is the root; a module's `__file__` or a
    script's own path under `SELF_KEY` is a file at a depth it can't tell (`**/<file>`), and
    `**` matches any folders (`_listed()`), which only widens. A part it can't read is `**` too.
    A bare string is relative to the tests' working directory, the checkout's root."""
    if isinstance(node, ast.Constant):
        return {node.value.strip("/")} if isinstance(node.value, str) else None
    if isinstance(node, ast.Name):
        if node.id == "__file__":
            return {OWN_FILE}
        if node.id in seen:
            return None
        found = [_folders(v, assigned, seen | {node.id}) for v in assigned.get(node.id, [])]
        found = [f for f in found if f is not None]
        return set().union(*found) if found else None
    if isinstance(node, ast.Attribute):
        if node.attr == "__file__" or node.attr in assigned.get(SELF_KEY, ()):
            return {"**/__file__"}
        if node.attr in ("parent", "parents"):  # `.parents` alone goes up as far as it likes
            found = _folders(node.value, assigned, seen)
            up = 1 if node.attr == "parent" else None
            return None if found is None else {_up(f, up) for f in found}
        return None
    if isinstance(node, ast.Subscript):  # `.parents[1]`
        value, index = node.value, node.slice
        if not (isinstance(value, ast.Attribute) and value.attr == "parents"):
            return None
        found = _folders(value.value, assigned, seen)
        level = (
            index.value + 1
            if isinstance(index, ast.Constant) and type(index.value) is int
            else None
        )
        return None if found is None else {_up(f, level) for f in found}
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        base = _folders(node.left, assigned, seen)
        if base is None:
            return None
        return _joined([base, _exact(node.right, assigned)], "/")
    if isinstance(node, ast.List | ast.Tuple | ast.Set):
        found = [_folders(e, assigned, seen) for e in node.elts]
        found = [f for f in found if f is not None]
        return set().union(*found) if found else None
    if isinstance(node, ast.Call):
        func = node.func
        if isinstance(func, ast.Attribute) and func.attr in ("resolve", "absolute", "as_posix"):
            return _folders(func.value, assigned, seen)
        if getattr(func, "id", None) in WRAPPERS and node.args:  # `sorted(ROOT.iterdir())`
            return _folders(node.args[0], assigned, seen)
        if isinstance(func, ast.Attribute) and func.attr in LISTINGS:  # a name a listing binds
            found = _folders(func.value, assigned, seen)
            return None if found is None else _joined([found, {"**"}], "/")
        if isinstance(func, ast.Attribute) and func.attr == "joinpath":
            base, rest = func.value, node.args
        elif getattr(func, "id", None) in PATH_CALLS and node.args:
            base, rest = node.args[0], node.args[1:]
        else:
            return None
        found = _folders(base, assigned, seen)
        if found is None:
            return None
        return _joined([found, *(_exact(a, assigned) for a in rest)], "/")
    return None


def _up(folder: str, levels: int | None) -> str:
    """`folder` `levels` folders up (None, any number); past the root, or from a `**` it can't
    place, it is `**`, any folders."""
    parts = [p for p in folder.split("/") if p]
    if "**" in parts:
        return "/".join(parts[: parts.index("**") + 1])
    if levels is None or levels > len(parts):
        return "**"
    return "/".join(parts[: len(parts) - levels])


def _exact(node: ast.AST, assigned: dict, seen: frozenset = frozenset()) -> set[str]:
    """The strings a folder's joined part can be, or `{"**"}`, any folders, when any of it can't
    be read (a parameter, an f-string with a value in it, a call), which only widens."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return {node.value.strip("/") or "."}
    values: list[ast.AST] = []
    if isinstance(node, ast.Name) and node.id not in seen:
        values, seen = assigned.get(node.id, []), seen | {node.id}
    elif isinstance(node, ast.List | ast.Tuple | ast.Set):
        values = node.elts
    found = [_exact(v, assigned, seen) for v in values]
    if not found or any("**" in f for f in found):
        return {"**"}
    return set().union(*found)


def _pattern(node: ast.AST | None, assigned: dict) -> list[str]:
    """A listing's glob patterns: a string, or a name assigned strings alone; anything else (an
    f-string, a module's constant) can't be read, and matches every file (`**/*`)."""
    values = assigned.get(node.id, []) if isinstance(node, ast.Name) else [node]
    if values and all(isinstance(v, ast.Constant) and isinstance(v.value, str) for v in values):
        return [v.value for v in values]
    return ["**/*"]


def _glob_match(parts: tuple[str, ...], pattern: list[str]) -> bool:
    """Whether a relative path's parts match a glob's, `**` any number of folders."""
    if not pattern:
        return not parts
    if pattern[0] == "**":
        return _glob_match(parts, pattern[1:]) or bool(parts) and _glob_match(parts[1:], pattern)
    return bool(parts) and fnmatchcase(parts[0], pattern[0]) and _glob_match(parts[1:], pattern[1:])


def _listed(path: str, folder: str, pattern: str) -> bool:
    """Whether listing `folder` with `pattern` returns `path`: a named folder is matched against
    the path's folders from the end, anywhere in it (`ROOT / "agents"` holds
    `plugins/factory/agents/x.md` too), which only widens; the root (`""`) is the root alone; a
    `**` in it is any folders under the ones before it."""
    parts = PurePosixPath(path).parts
    where = [p for p in folder.split("/") if p not in ("", ".")]
    pat = [p for p in pattern.split("/") if p not in ("", ".")]
    if "**" in where:  # a part it couldn't read: any folders under the ones before it
        cut = where.index("**")
        where, pat = where[:cut], [*where[cut:], *pat]
    for end in range(len(where), len(parts)) if where else [0]:
        if list(parts[end - len(where) : end]) == where and _glob_match(parts[end:], pat):
            return True
    return False


def lists(text: str, path: str, shared: dict) -> bool:
    """Whether a test file's code lists a checkout folder holding `path`: `glob`, `rglob` and
    `iterdir` on a path, `glob.glob`, or `os.listdir`, `os.scandir` and `os.walk`, the folder
    read through the names its scope, the module and the helpers (`shared`) assign
    (`_folders()`); True when it won't parse."""
    tree = _parse(text)
    if tree is None:
        return True
    for call, assigned in _scoped_calls(tree, shared):
        func, first = call.func, call.args[0] if call.args else None
        named = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", None)
        module = getattr(func.value, "id", None) if isinstance(func, ast.Attribute) else None
        if module == "glob" and named in ("glob", "iglob"):
            receiver, patterns = ast.Constant(""), _pattern(first, assigned)
        elif module in ("os", None) and named in ("listdir", "scandir", "walk"):
            receiver = first or ast.Constant("")
            patterns = ["**/*"] if named == "walk" else ["*"]
        elif isinstance(func, ast.Attribute) and named in LISTINGS:
            receiver = func.value
            patterns = ["*"] if named == "iterdir" else _pattern(first, assigned)
            patterns = [f"**/{p}" for p in patterns] if named == "rglob" else patterns
        else:
            continue
        folders = _folders(receiver, assigned)
        if folders and any(_listed(path, f, p) for f in folders for p in patterns):
            return True
    return False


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


def _call_name(call: ast.Call) -> str | None:
    func = call.func
    return func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", None)


def reads_source(text: str, paths: list[str], shared: dict, wide: bool = False) -> bool:
    """Whether a test file's code reads one of the scripts `paths` as a file: `read_text`,
    `read_bytes` or `open` on a path naming it (read as `_strings()` reads an argv; when `wide`,
    a loaded module's `__file__` or own path names every script), or such a read in a file whose
    code lists a checkout folder holding it (`lists()`: `for p in SCRIPTS.glob("*.py")`). True
    when it won't parse."""
    tree = _parse(text)
    if tree is None:
        return True
    held = {PurePosixPath(p).name for p in paths}
    own = {"__file__", *shared.get(SELF_KEY, ())} if wide else set()
    reads = False
    for call, assigned in _scoped_calls(tree, shared):
        named = _call_name(call)
        if named in READ_CALLS and isinstance(call.func, ast.Attribute):
            target = call.func.value
        elif named == "open" and isinstance(call.func, ast.Name) and call.args:
            target = call.args[0]
        else:
            continue
        reads = True
        for s in _strings(target, assigned):
            pure = PurePosixPath(s)
            if pure.name in held or (s.startswith("scripts/") and pure.stem in own):
                return True
    return reads and any(lists(text, p, shared) for p in paths)


def reads_doc(text: str, paths: list[str], shared: dict) -> bool:
    """Whether a test file's code reads a docstring or source (`__doc__`, `DOC_CALLS`), or reads
    one of the scripts `paths` as a file (`reads_source()`, `wide`); never a comment or a
    docstring of its own. True when it won't parse."""
    tree = _parse(text)
    if tree is None:
        return True
    if any(isinstance(n, ast.Attribute) and n.attr == "__doc__" for n in ast.walk(tree)):
        return True
    if any(_call_name(n) in DOC_CALLS for n in ast.walk(tree) if isinstance(n, ast.Call)):
        return True
    return reads_source(text, paths, shared, wide=True)


def reads_live_doc(root: Path) -> bool:
    """Whether a script or a tests' helper reads a live docstring in its code (`__doc__`, or a
    `getdoc` call): then a docstring can change what runs, and no edit is prose-only.
    `ast.get_docstring` over parsed text reads a file as data and doesn't count. True when one
    won't parse."""
    for path in _graph_files(root):
        tree = _parse(path.read_text(encoding="utf-8", errors="replace"))
        if tree is None:
            return True
        for n in ast.walk(tree):
            if isinstance(n, ast.Attribute) and n.attr == "__doc__":
                return True
            if isinstance(n, ast.Call) and _call_name(n) == "getdoc":
                return True
    return False


def _tests(root: Path) -> dict[str, str]:
    return {f"tests/{p.name}": p.read_text(encoding="utf-8", errors="replace")
            for p in sorted((root / "tests").glob("test_*.py"))}  # fmt: skip


def select_names(
    root: Path,
    names: set[str],
    starters: bool = False,
    prose: set[str] = frozenset(),
    files: list[str] | tuple[str, ...] = (),
    scripts: list[str] | tuple[str, ...] = (),
) -> list[str]:
    """The test files to run for the script definitions `names` changed alone, with no git call:
    `ALWAYS`, the tests naming one, those reading their bounded reach in code (`reach()`) or a
    reached command's name in an argv, and the tests that start a script, when `starters` (a
    changed script with a module-level change, or no `main()`) or the bounded reach holds `main`
    or a command. The `prose` definitions changed only their docstrings or comments: they add
    the tests naming one, and follow no caller; but while a script reads a live docstring
    (`reads_live_doc()`) they count with `names`. The scripts `files`, whose docstrings or
    comments changed, add the tests reading docstrings or source (`reads_doc()`), and every
    changed script in `scripts` the tests reading it as a file (`reads_source()`)."""
    tests = _tests(root)
    picked = {p for p in ALWAYS if p in tests}
    if prose and reads_live_doc(root):
        names, prose = names | prose, frozenset()
    picked |= {t for t, text in tests.items() if set(WORD_RE.findall(text)) & prose}
    if files or scripts:
        shared = shared_assigned(root)
        picked |= {
            t for t, text in tests.items()
            if files and reads_doc(text, list(files), shared)
            or scripts and reads_source(text, list(scripts), shared)
        }  # fmt: skip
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


def _is_main_block(node: ast.stmt) -> bool:
    """`if __name__ == "__main__":`, or any top-level `if` reading `__name__`."""
    return isinstance(node, ast.If) and any(
        isinstance(n, ast.Name) and n.id == "__name__" for n in ast.walk(node.test)
    )


def bound_modules(root: Path) -> set[str]:
    """The scripts a loader binds: one with no top-level `main()` and no `if __name__` block,
    whose file name a string constant in a top-level function's body holds (`"retro.py"`), when
    a graph file assigns that function's call to a name at its top level (`retro =
    _load_retro()`). Its definitions reach the loader's commands through the binding
    (`retro.<name>`), so the name graph can tell what reaches them."""
    held: set[str] = set()
    candidates: dict[str, str] = {}
    for path in _graph_files(root):
        tree = _parse(path.read_text(encoding="utf-8", errors="replace"))
        if tree is None:
            continue
        rel = path.relative_to(root).as_posix()
        own_entry = any(_is_main_block(n) or "main" in _defined(n) for n in tree.body)
        if kind(rel) == "script" and not own_entry:
            candidates[rel] = path.name
        loaders = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
        for node in tree.body:
            call = node.value if isinstance(node, ast.Assign) else None
            name = getattr(call.func, "id", None) if isinstance(call, ast.Call) else None
            if name in loaders and not call.args:
                held |= {n.value for n in ast.walk(loaders[name])
                         if isinstance(n, ast.Constant) and isinstance(n.value, str)}  # fmt: skip
    return {rel for rel, name in candidates.items()
            if any(s == name or s.endswith(f"/{name}") for s in held)}  # fmt: skip


def _entry_known(file: Path, changed: set[str], bound: bool = False) -> bool:
    """Whether the graph can tell what reaches a script's changed definitions: it defines a
    top-level `main()`, or a loader binds it (`bound_modules()`), and it still defines each of
    `changed` (a deleted one, a `@command` among them, is read by nothing). False when it is gone
    or won't parse."""
    text = file.read_text(encoding="utf-8", errors="replace") if file.is_file() else ""
    found = spans(text)
    defined = set().union(*(names for _, _, names in found)) if found else set()
    return bool(found) and ("main" in defined or bound) and changed <= defined


def select(root: Path, changed: list[str], fork: str) -> list[str]:
    """The test files to run for `changed` against `fork`, or `[WHOLE]`."""
    kinds = {p: kind(p) for p in changed}
    if "widen" in kinds.values():
        return [WHOLE]
    tests = _tests(root)
    picked = {p for p, k in kinds.items() if k == "test" and p in tests}
    scripts = [p for p, k in kinds.items() if k == "script"]
    read = {path: changed_names(root, path, fork) for path in scripts}
    if any(r[1] for r in read.values()) and reads_live_doc(root):
        read = {path: (code | prose, set(), *rest) for path, (code, prose, *rest) in read.items()}
    bound = bound_modules(root) if scripts else set()
    names: set[str] = set()
    prose_names: set[str] = set()
    starters = False
    for path, (found, prose, loose, _) in read.items():
        names |= found
        prose_names |= prose
        entry = not found or _entry_known(root / path, found, path in bound)
        starters = starters or loose or not entry
        if loose:
            stem = PurePosixPath(path)
            picked |= {t for t, text in tests.items()
                       if stem.name in text or _names(text, stem.stem)}  # fmt: skip
    # A docstring or a comment changed: its readers run (R9), a loose comment's too (R10).
    files = [path for path, (_, prose, _, comment) in read.items() if prose or comment]
    picked |= set(select_names(root, names, starters, prose_names, files, scripts))
    texts = [p for p, k in kinds.items() if k == "text"]
    shared = shared_assigned(root) if texts else {}
    for path in texts:
        needles = [path, PurePosixPath(path).name, *_inner(path)]
        picked |= {
            t for t, text in tests.items()
            if any(_names(text, n) for n in needles) or lists(text, path, shared)
        }  # fmt: skip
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
