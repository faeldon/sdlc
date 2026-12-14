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

- A path no rule maps runs everything: the project's files (`WIDEN`), Python under `tests/`
  that isn't a `tests/test_*.py` and any other file at `tests/`'s top level, and Python outside
  the scripts' folders.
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
  tests `reads_doc()` picks, as a prose-only definition does. So does a line of the module
  docstring while the module's own code (what defines nothing, its docstring removed) is the same
  on both sides, unless a script reads a live docstring: then it is a module-level change.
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
  module or the helpers assign a name, a parameter's values (below), or a loaded module's own
  path (`<module>.__file__`, or a name a script assigns its own file, `FACTORY_SCRIPT`). A test
  that won't parse counts; a docstring, a comment or an asserted string never does. An argv it
  can't read (an unknown call's result, an alias of `subprocess.run`) starts nothing here; the
  name graph still reaches what the test calls.
- A parameter reads as what calls pass it: a test file's own function's, from that file's calls,
  and a tests' helper's function's across modules, from every test file's calls to it, imported
  by name or through its module (`helper_params()`); a passed expression's names are read where
  the caller has them (`base` in `_f(base / "ship")`). This only adds values. A join with more
  than 256 readings reads as any script, or any folder (`_joined()`).
- Any other path (a skill, an agent, a doc, a fixture or a recorded prompt in a folder under
  `tests/`) runs the tests naming the path, its file name, or a
  folder name below its top level (`ship` in `skills/ship/SKILL.md`; `plugins/factory/` removed
  first), never the top-level folder's (`docs`); and the tests whose code lists a checkout folder
  holding it (`lists()`: `glob`, `rglob`, `iterdir`, `os.walk`, …, the folder read as an argv
  is, a scratch folder such as `tmp_path` listing nothing, and a part, a pattern or a listed
  name it can't read any folders or files under what it can), itself or through a tests'
  helper's function it reads (`helper_listers()`). A path below the top level whose file name
  another tracked path shares (`plugins/factory/README.md`, `README.md`) matches its name only
  in a test reading it by its path (`_shared_name_read()`): a string constant naming its parent
  folder or ending in `<parent>/<name>`, or the name joined onto a module's own folder, itself
  or through a tests' helper's function it reads (`helper_path_readers()`).
- `ALWAYS` runs every time.

It runs nothing but `git`, and writes nothing. What it reads from a file's text is cached
in-process on that text alone, and what it reads from the whole checkout on every text it read,
never on a path, a time or a git call, so a second selection on the same tree parses nothing and a
changed file is read anew. `.sdlc/round-corpus.py` draws the real gate failures it is checked
against from history.
"""

from __future__ import annotations

import ast
import copy
import functools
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
# How many results the selector keeps in-process (373 R12): what one file's text gives (its tree,
# spans, references, names, argv strings), and what the whole root's texts give (the helpers'
# runners, the commands, the bound modules). Keyed on the texts alone, so a changed file is a new
# key; a cached tree is never changed by a reader (`_stripped()` copies before it edits).
TEXT_CACHE = 1024
WHOLE_CACHE = 16
# And what a scope of a cached tree gives (its assignments, its module's calls' arguments), keyed
# on the node itself, which a cached tree keeps; never read as anything but its own.
NODE_CACHE = 1 << 16
# What `_strings()` holds for the joins past `_joined()`'s guard: `_names_script()` reads it as
# starting a script, and `reads_source()` as naming every one of its scripts.
LOST_SCRIPT = "--script"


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
        if "/" not in name:
            return "test" if name.startswith("test_") and name.endswith(".py") else "widen"
        # A fixture or a recorded prompt in a folder under `tests/` is data its readers name or
        # list; Python there may be imported by any test.
        return "widen" if path.endswith(".py") else "text"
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


@functools.lru_cache(maxsize=TEXT_CACHE)
def _parse(text: str) -> ast.Module | None:
    try:
        return ast.parse(text)
    except (SyntaxError, ValueError):
        return None


@functools.lru_cache(maxsize=TEXT_CACHE)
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


def _is_docstring(node: ast.stmt) -> bool:
    return (
        isinstance(node, ast.Expr)
        and isinstance(node.value, ast.Constant)
        and isinstance(node.value.value, str)
    )


def _touched(text: str, numbers: list[int]) -> tuple[set[str], bool, bool, bool]:
    """The names whose spans hold any of `numbers` in `text`, whether any non-blank one lies
    outside every definition (or the text won't parse), a comment line outside every statement
    (`_inert()`) and a line of the module's docstring excepted, whether any is such a line, and
    whether any is a docstring line (373 R1: loose again when the module's code changed, or a
    script reads a live docstring)."""
    lines = text.splitlines()
    numbers = [n for n in numbers if n <= len(lines) and lines[n - 1].strip()]
    found = spans(text)
    if found is None:
        return set(), bool(numbers), False, False
    tree = _parse(text)
    doc = found[0] if tree is not None and tree.body and _is_docstring(tree.body[0]) else None
    names, loose, comment, documented, inert = set(), False, False, False, _inert(lines)
    for n in numbers:
        owner = next((s for s in found if s[0] <= n <= s[1]), None)
        if owner and owner[2]:
            names |= owner[2]
        elif owner is not None and owner is doc:
            comment = documented = True
        elif owner or n not in inert:  # a `#` line inside a statement may be in a string
            loose = True
        else:
            comment = True
    return names, loose, comment, documented


def _stripped(node: ast.stmt) -> str:
    """A statement's AST with every docstring inside it removed (its own and its nested
    functions' and classes'), positions left out: what its code is, comments and formatting
    being in no AST."""
    node = copy.deepcopy(node)
    for n in ast.walk(node):
        body = getattr(n, "body", None) if isinstance(n, (*DOC_SCOPES, ast.Module)) else None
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


def _module_code(tree: ast.Module | None) -> str | None:
    """A module's own code: its statements that define nothing (imports, a `__main__` block),
    its docstring removed (`_stripped()`); None when it won't parse."""
    if tree is None:
        return None
    own = [n for n in tree.body if not _defined(n)]
    return _stripped(ast.Module(body=own, type_ignores=[]))


def changed_names(root: Path, path: str, fork: str) -> tuple[set[str], set[str], bool, bool, bool]:
    """The definitions `path`'s diff against `fork` touches on either side, as code changes and
    prose-only ones (`_prose_only()`), whether it made a module-level change, whether it
    touched a comment line outside every statement or the module's docstring, and whether the
    docstring was among them; an untracked script counts whole."""
    file = root / path
    new = file.read_text(encoding="utf-8", errors="replace") if file.is_file() else ""
    if file.is_file() and not (_git(root, "ls-files", "--", path) or "").strip():
        everything = list(range(1, len(new.splitlines()) + 1))
        names = _touched(new, everything)[0]
        return names, set(), True, False, False
    old = _git(root, "show", f"{fork}:{path}") or ""
    diff = _git(root, "diff", "-U0", "--no-renames", "--no-color", "--no-ext-diff", fork, "--",
                path)  # fmt: skip
    if diff is None:
        return set(), set(), True, False, False
    before, after = [], []
    for m in HUNK_RE.finditer(diff):
        a, b = int(m.group(1)), int(m.group(2) or 1)
        c, d = int(m.group(3)), int(m.group(4) or 1)
        before += range(a, a + b)
        after += range(c, c + d)
    old_names, old_loose, old_comment, old_doc = _touched(old, before)
    new_names, new_loose, new_comment, new_doc = _touched(new, after)
    names = old_names | new_names
    old_tree, new_tree = _parse(old), _parse(new)
    prose = {n for n in names if _prose_only(old_tree, new_tree, n)}
    comment = old_comment or new_comment
    loose = old_loose or new_loose
    if comment and _module_code(old_tree) != _module_code(new_tree):
        loose = True  # the module's own code changed: its docstring is no longer prose alone
    return names - prose, prose, loose, comment, old_doc or new_doc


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


@functools.lru_cache(maxsize=TEXT_CACHE)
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
    return dict(_commands(_graph_texts(root)))


@functools.lru_cache(maxsize=WHOLE_CACHE)
def _commands(graph: Texts) -> dict[str, str]:
    found = {}
    for _, text in graph:
        tree = _parse(text)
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


@functools.lru_cache(maxsize=TEXT_CACHE)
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


@functools.lru_cache(maxsize=NODE_CACHE)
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


def _joined(sides: list[set[str]], sep: str, lost: str | None = None) -> set[str]:
    """Every join of one string from each side, `sep` between. Past 256 (a guard on a
    pathological product) it is what it has so far, every side's strings unjoined, and `lost`, a
    marker its caller reads as whatever the joins could have named (`--script`, `**`)."""
    out = {""}
    for side in sides:
        out = {f"{a}{sep}{b}" if a and b else a or b for a in out for b in side or {""}}
        if len(out) > 256:
            marker = {lost} if lost else set()
            return out | {s for side in sides for s in side} | marker
    return out


def _strings(node: ast.AST, assigned: dict, seen: frozenset = frozenset()) -> set[str]:
    """The strings an argv expression can hold: constants, f-strings and `/`-joined paths, read
    through the variables assigned and the path conversions (`PATH_CALLS`)."""
    if isinstance(node, ast.Constant):
        return {node.value} if isinstance(node.value, str) else set()
    if isinstance(node, ast.JoinedStr):
        parts = [v.value if isinstance(v, ast.FormattedValue) else v for v in node.values]
        return _joined([_strings(p, assigned, seen) for p in parts], "", LOST_SCRIPT)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div | ast.Add):
        sep = "/" if isinstance(node.op, ast.Div) else ""
        sides = [_strings(s, assigned, seen) for s in (node.left, node.right)]
        return _joined(sides, sep, LOST_SCRIPT)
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
        return _joined([_strings(p, assigned, seen) for p in parts], "/", LOST_SCRIPT)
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


def _starts(scope: ast.AST, outer: dict, extra: dict | None = None) -> bool:
    """Whether a `subprocess` call (`run`, `Popen`, `check_output`, `check_call` or `call`, as an
    attribute or an imported name) in `scope` or a scope nested in it has an argv naming a script,
    a name read from its own scope's assignments, else the enclosing ones' (`outer`), and a
    top-level function's parameter as what its module's calls pass it (`_scoped_calls()`, 373
    R6)."""
    for call, assigned in _scoped_calls(scope, outer, extra):
        if _call_name(call) not in STARTERS:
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


# The texts a whole-root product reads, as `((path relative to the checkout, text), ...)`: its
# cache key (373 R12), so a file rewritten between calls is a new key, whatever its time or size.
Texts = tuple[tuple[str, str], ...]


def _graph_texts(root: Path) -> Texts:
    """Every graph file's text (`_graph_files()`), read now, and never parsed here."""
    return tuple(
        (p.relative_to(root).as_posix(), p.read_text(encoding="utf-8", errors="replace"))
        for p in _graph_files(root)
    )


def self_paths(root: Path) -> set[str]:
    """The module-level names a script assigns its own file from `__file__` (`FACTORY_SCRIPT =
    Path(__file__).resolve()`), never a folder (`.parent`, `.parents`): a test reading one on the
    module it loaded starts that script."""
    return set(_self_paths(_graph_texts(root)))


@functools.lru_cache(maxsize=WHOLE_CACHE)
def _self_paths(graph: Texts) -> frozenset[str]:
    found = set()
    for rel, text in graph:
        if kind(rel) != "script":
            continue
        tree = _parse(text)
        for node in tree.body if tree is not None else []:
            walked = list(ast.walk(node.value)) if isinstance(node, ast.Assign) else []
            if any(isinstance(n, ast.Name) and n.id == "__file__" for n in walked) and not any(
                isinstance(n, ast.Attribute) and n.attr in ("parent", "parents") for n in walked
            ):
                targets = [n for t in node.targets for n in ast.walk(t)]
                found |= {n.id for n in targets if isinstance(n, ast.Name)}
    return frozenset(found)


def _helpers(graph: Texts) -> list[tuple[str, str, ast.Module]]:
    """The tests' own helpers among the graph's files that parse, as `(module name, text,
    tree)`."""
    found = []
    for rel, text in graph:
        pure = PurePosixPath(rel)
        if pure.parent.as_posix() != "tests" or pure.name.startswith("test_"):
            continue
        tree = _parse(text)
        if tree is not None:
            found.append((pure.stem, text, tree))
    return found


def helper_params(root: Path) -> dict[tuple[str, str], Passed]:
    """What the test files pass each tests' helper's top-level function, keyed `(module,
    function)`: its parameters' values, and the names those read, each test file's calls
    appended (`_arguments()`'s `foreign`, 373 R5)."""
    return _helper_params(_graph_texts(root), tuple(_tests(root).items()))


@functools.lru_cache(maxsize=WHOLE_CACHE)
def _helper_params(graph: Texts, tests: Texts) -> dict[tuple[str, str], Passed]:
    foreign = {
        stem: {n.name: n.args for n in tree.body if isinstance(n, ast.FunctionDef)}
        for stem, _, tree in _helpers(graph)
    }
    found: dict[tuple[str, str], Passed] = {}
    for _, text in tests:
        tree = _parse(text)
        if tree is None:
            continue
        for key, (given, names) in _arguments(tree, foreign).items():
            if isinstance(key, tuple):
                held = found.setdefault(key, ({}, {}))
                _merged(held[0], given)
                _merged(held[1], names)
    return found


@functools.lru_cache(maxsize=WHOLE_CACHE)
def _helper_scopes(graph: Texts, tests: Texts) -> tuple:
    """Each tests' helper's top-level function or class, with the names read inside it: the
    helpers' and its module's assignments, and its parameters as what its own module and the
    test files pass it (`helper_params()`), the names those values read appended."""
    helpers = _helpers(graph)
    shared = _shared_of(graph)
    params = _helper_params(graph, tests)
    out = []
    for stem, _, tree in helpers:
        own = {**shared, **_assigned(tree)}
        passed = _arguments(tree)
        for node in tree.body:
            if not isinstance(node, SCOPES):
                continue
            given, names = passed.get(getattr(node, "name", ""), ({}, {}))
            given, names = {**given}, {**names}
            more = params.get((stem, getattr(node, "name", "")), ({}, {}))
            _merged(given, more[0])
            _merged(names, more[1])
            out.append((node, {**own, **given}, names))
    return tuple(out)


@functools.lru_cache(maxsize=WHOLE_CACHE)
def _shared_of(graph: Texts) -> dict:
    shared: dict = {SELF_KEY: set(_self_paths(graph))}
    for _, _, tree in _helpers(graph):
        for name, values in _assigned(tree).items():
            shared.setdefault(name, []).extend(values)
    return shared


def shared_assigned(root: Path) -> dict:
    """The names the tests' helpers assign at module level, which a test importing one
    (`FACTORY_PY`) reads a path through, with the scripts' own paths under `SELF_KEY`."""
    return _shared_of(_graph_texts(root))


def runners(root: Path) -> tuple[set[str], dict]:
    """The tests' own helpers, read for the test files: the top-level definitions that start a
    script as a process (`_starts()`), with each helper definition reading one, to a fixed point;
    and the names they assign at module level (`shared_assigned()`)."""
    return _runners(_graph_texts(root), tuple(_tests(root).items()))


@functools.lru_cache(maxsize=WHOLE_CACHE)
def _runners(graph: Texts, tests: Texts) -> tuple[set[str], dict]:
    starting = {node.name for node, assigned, names in _helper_scopes(graph, tests)
                if _starts(node, assigned, names)}  # fmt: skip
    defs = [d for _, text, _ in _helpers(graph) for d in references(text)]
    return _reach(defs, starting), _shared_of(graph)


@functools.lru_cache(maxsize=WHOLE_CACHE)
def _starting(graph: Texts, tests: Texts) -> frozenset[str]:
    """The test files that start a script as a process (`starts_script()`)."""
    helpers = _runners(graph, tests)
    return frozenset(rel for rel, text in tests if starts_script(text, helpers))


def helper_listers(root: Path, path: str) -> set[str]:
    """The tests' helpers' definitions that list a checkout folder holding `path` (`lists()`'s
    reading, a parameter as what its callers pass it), with each helper definition reading one,
    to a fixed point: a test reading one lists it too (373 R5)."""
    graph = _graph_texts(root)
    scopes = _helper_scopes(graph, tuple(_tests(root).items()))
    listing = {node.name for node, assigned, names in scopes
               if _lists_in(_scoped_calls(node, assigned, names), path)}  # fmt: skip
    if not listing:
        return set()
    return _reach([d for _, text, _ in _helpers(graph) for d in references(text)], listing)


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


# What `_arguments()` gives a function: its parameters' values, and the names those values read,
# each as the values the caller gives it (373 R7), which the callee reads on top of its own.
Passed = tuple[dict[str, list[ast.expr]], dict[str, list[ast.expr]]]


def _merged(into: dict[str, list[ast.expr]], more: dict[str, list[ast.expr]]) -> None:
    """Append `more`'s values to `into`'s, never replacing one, and never into a list `into`
    shares with a cached product."""
    for name, values in more.items():
        into[name] = [*into.get(name, []), *values]


def _arguments(tree: ast.Module, foreign: dict | None = None) -> dict:
    """Each top-level function's parameters, as the values its calls in the same module pass
    them (`_prose(ROOT)` gives `_prose(root)`'s `root` the value `ROOT`), positionally or by
    keyword. A name the calling function assigns (a local, a loop's name) is read as the values
    it assigns, and a caller's own parameter passed on as what its callers pass it. A parameter
    no call passes has none, and reads as a value it can't read (`tmp_path`). Each name a passed
    value reads that the caller assigns or is passed (`base` in `_f(base / "ship")`) is given
    too, as the caller's values for it (373 R7), so the callee reads the value as the caller
    would: the second dict. With `foreign`, each tests' helper's top-level functions' parameters
    by module (`{"factory_helpers": {"x": <arguments>}}`), a call to one imported by name or
    through its module is read too, keyed `(module, function)` (373 R5), and the module's own
    names its value reads are given as well, which the helper can't read itself."""
    return _own_arguments(tree) if foreign is None else _passed_arguments(tree, foreign)


@functools.lru_cache(maxsize=NODE_CACHE)
def _own_arguments(tree: ast.Module) -> dict:
    """`_arguments()` with no `foreign`, kept for the tree."""
    return _passed_arguments(tree, None)


def _passed_arguments(tree: ast.Module, foreign: dict | None) -> dict:
    defs = {n.name: n.args for n in tree.body if isinstance(n, ast.FunctionDef)}
    spelled = _foreign_spellings(tree, foreign) if foreign else ({}, {})
    module = _assigned(tree) if foreign else {}
    local = {n.name: _assigned(n) for n in tree.body if isinstance(n, ast.FunctionDef)}
    params = {f: {a.arg for a in (*x.posonlyargs, *x.args, *x.kwonlyargs)} for f, x in defs.items()}
    raw: dict[tuple[str, str], list[tuple[ast.expr, str | None]]] = {}
    for top in tree.body:
        caller = top.name if isinstance(top, ast.FunctionDef) else None
        for call in (n for n in ast.walk(top) if isinstance(n, ast.Call)):
            callee = getattr(call.func, "id", None)
            if callee in defs:
                args = defs[callee]
            else:
                callee = _foreign_callee(call, *spelled)
                if callee is None:
                    continue
                args = foreign[callee[0]][callee[1]]
            for name, value in _pairs(args, call):
                raw.setdefault((callee, name), []).append((value, caller))
    empty: dict[str, list[ast.expr]] = {}

    def lookup(name: str, caller: str | None, seen: frozenset) -> Passed | None:
        """`name`'s values where `caller` reads it, a local or a parameter, or, read for a tests'
        helper, a module-level one; None for any other (a module's name, which a callee in the
        same module reads itself)."""
        if caller and name in local[caller]:
            mark = ("local", caller, name)
            return ([], {}) if mark in seen else gather(local[caller][name], caller, seen | {mark})
        if caller and name in params[caller]:
            key = (caller, name)
            return ([], {}) if key in seen else resolve(key, seen | {key})
        if name in module:
            mark = ("module", name)
            return ([], {}) if mark in seen else gather(module[name], None, seen | {mark})
        return None

    def expand(value: ast.expr, caller: str | None, seen: frozenset) -> Passed:
        if isinstance(value, ast.Name):
            return lookup(value.id, caller, seen) or ([value], empty)
        env: dict[str, list[ast.expr]] = {}
        renamed: dict[str, str] = {}
        for name in {n.id for n in ast.walk(value) if isinstance(n, ast.Name)}:
            found = lookup(name, caller, seen)
            if found is not None:
                # Given under a name no code can spell, so the callee's own `d` never hides the
                # caller's `d` in `_f(d / "ship")`.
                renamed[name] = f"{name}@{caller or ''}"
                _merged(env, {renamed[name]: found[0]})
                _merged(env, found[1])
        return [_renamed(value, renamed) if renamed else value], env

    def gather(values: list[ast.expr], caller: str | None, seen: frozenset) -> Passed:
        exprs: list[ast.expr] = []
        env: dict[str, list[ast.expr]] = {}
        for value in values:
            more, names = expand(value, caller, seen)
            exprs += more
            _merged(env, names)
        return exprs, env

    def resolve(key: tuple[str, str], seen: frozenset) -> Passed:
        exprs: list[ast.expr] = []
        env: dict[str, list[ast.expr]] = {}
        for value, caller in raw.get(key, []):
            more, names = expand(value, caller, seen | {key})
            exprs += more
            _merged(env, names)
        return exprs, env

    found: dict[str, Passed] = {}
    for callee, name in raw:
        values, env = resolve((callee, name), frozenset())
        given, names = found.setdefault(callee, ({}, {}))
        given[name] = values
        _merged(names, env)
    return found


def _foreign_spellings(tree: ast.Module, foreign: dict) -> tuple[dict, dict]:
    """How a test file spells the tests' helpers' functions: each name imported from a helper
    (`from factory_helpers import x as y`: `y` → `(factory_helpers, x)`), and each helper module
    imported whole, by the name it is bound to."""
    names: dict[str, tuple[str, str]] = {}
    modules: dict[str, str] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module in foreign:
            for alias in node.names:
                if alias.name in foreign[node.module]:
                    names[alias.asname or alias.name] = (node.module, alias.name)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in foreign:
                    modules[alias.asname or alias.name] = alias.name
    return names, modules


def _foreign_callee(call: ast.Call, names: dict, modules: dict) -> tuple[str, str] | None:
    """The helper's `(module, function)` a call reaches by a name `_foreign_spellings()` gives,
    or None."""
    func = call.func
    if isinstance(func, ast.Name):
        return names.get(func.id)
    if isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name):
        held = modules.get(func.value.id)
        return (held, func.attr) if held else None
    return None


def _renamed(value: ast.expr, names: dict[str, str]) -> ast.expr:
    """A copy of `value` with each bare name in `names` spelled as its value there."""
    value = copy.deepcopy(value)
    for node in ast.walk(value):
        if isinstance(node, ast.Name) and node.id in names:
            node.id = names[node.id]
    return value


def _pairs(args: ast.arguments, call: ast.Call) -> list[tuple[str, ast.expr]]:
    """Each parameter of `args` a call passes, with the value it passes, positionally up to a
    `*` or by keyword."""
    names = [a.arg for a in (*args.posonlyargs, *args.args)]
    pairs = []
    for name, value in zip(names, call.args, strict=False):
        if isinstance(value, ast.Starred):
            break
        pairs.append((name, value))
    return pairs + [(k.arg, k.value) for k in call.keywords if k.arg]


def _scoped_calls(scope: ast.AST, outer: dict, extra: dict | None = None):
    """Each call in `scope` and the scopes nested in it, with the names read where it is: its own
    scope's assignments over the enclosing ones' (`outer`), a top-level function's parameters
    read as the values its module's calls pass them (`_arguments()`), and the names those values
    read (`extra`), appended to the scope's own."""
    for node, assigned in _scoped_nodes(scope, outer, extra):
        if isinstance(node, ast.Call):
            yield node, assigned


def _scoped_nodes(scope: ast.AST, outer: dict, extra: dict | None = None):
    """Each node in `scope` and the scopes nested in it, but a scope itself, with the names read
    where it is (`_scoped_calls()`)."""
    assigned = {**outer, **_assigned(scope)}
    _merged(assigned, extra or {})
    passed = _arguments(scope) if isinstance(scope, ast.Module) else {}
    for node in _own(scope):
        if isinstance(node, SCOPES):
            given, names = passed.get(getattr(node, "name", ""), ({}, {}))
            yield from _scoped_nodes(node, {**assigned, **given}, names)
        else:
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
        return _joined([base, _exact(node.right, assigned)], "/", "**")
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
            return None if found is None else _joined([found, {"**"}], "/", "**")
        if isinstance(func, ast.Attribute) and func.attr == "joinpath":
            base, rest = func.value, node.args
        elif getattr(func, "id", None) in PATH_CALLS and node.args:
            base, rest = node.args[0], node.args[1:]
        else:
            return None
        found = _folders(base, assigned, seen)
        if found is None:
            return None
        return _joined([found, *(_exact(a, assigned) for a in rest)], "/", "**")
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
    return True if tree is None else _lists_in(_scoped_calls(tree, shared), path)


def _lists_in(calls, path: str) -> bool:
    """Whether a listing among `calls`, each with the names read where it is, holds `path`."""
    for call, assigned in calls:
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


def _shared_name_read(text: str, path: str, shared: dict) -> bool:
    """Whether a test file's code reads `path`, whose file name another tracked path shares, by
    more than the name (373 R4): a string constant naming its parent folder (`"factory"` for
    `plugins/factory/README.md`) or ending in `<parent>/<name>`, or the name joined onto a folder
    `_folders()` can't place (`**`: a module's `__file__`, a script's own path); never the name
    joined onto the checkout's root or a scratch folder. True when it won't parse."""
    tree = _parse(text)
    return True if tree is None else _reads_by_path(tree, shared, None, path)


def _reads_by_path(scope: ast.AST, assigned: dict, extra: dict | None, path: str) -> bool:
    """`_shared_name_read()`'s reading of one scope, its names as `_scoped_nodes()` reads them."""
    pure = PurePosixPath(path)
    name, parent = pure.name, pure.parent.name
    for node in ast.walk(scope):
        value = node.value if isinstance(node, ast.Constant) else None
        if isinstance(value, str) and (value == parent or value.endswith(f"{parent}/{name}")):
            return True
    for node, names in _scoped_nodes(scope, assigned, extra):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            last = node.right
        elif isinstance(node, ast.Call) and _call_name(node) in ("joinpath", *PATH_CALLS):
            last = node.args[-1] if node.args else None
        else:
            continue
        if last is None or name not in _exact(last, names):
            continue
        folders = _folders(node, names) or set()
        if any("**" in f.split("/") for f in folders):
            return True
    return False


def helper_path_readers(root: Path, path: str) -> set[str]:
    """The tests' helpers' definitions that name `path`'s file name and read it by its path
    (`_reads_by_path()`), with each helper definition reading one, to a fixed point: a test
    reading one reads the file, though its own code never says the name (round 1's review:
    `_upgraded()` reads `ROOT / "templates" / "spec.md"` for its callers)."""
    name = PurePosixPath(path).name
    graph = _graph_texts(root)
    scopes = _helper_scopes(graph, tuple(_tests(root).items()))
    reading = {
        node.name
        for node, assigned, names in scopes
        if any(
            isinstance(c, ast.Constant) and isinstance(c.value, str) and _names(c.value, name)
            for c in ast.walk(node)
        )
        and _reads_by_path(node, assigned, names, path)
    }
    if not reading:
        return set()
    return _reach([d for _, text, _ in _helpers(graph) for d in references(text)], reading)


@functools.lru_cache(maxsize=TEXT_CACHE)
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
            if s == LOST_SCRIPT:  # a path past `_joined()`'s guard: it could be any of them
                return True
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
    return _reads_live_doc(_graph_texts(root))


@functools.lru_cache(maxsize=WHOLE_CACHE)
def _reads_live_doc(graph: Texts) -> bool:
    for _, text in graph:
        tree = _parse(text)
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
        picked |= _starting(_graph_texts(root), tuple(tests.items()))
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
    return set(_bound_modules(_graph_texts(root)))


@functools.lru_cache(maxsize=WHOLE_CACHE)
def _bound_modules(graph: Texts) -> frozenset[str]:
    held: set[str] = set()
    candidates: dict[str, str] = {}
    for rel, text in graph:
        tree = _parse(text)
        if tree is None:
            continue
        own_entry = any(_is_main_block(n) or "main" in _defined(n) for n in tree.body)
        if kind(rel) == "script" and not own_entry:
            candidates[rel] = PurePosixPath(rel).name
        loaders = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
        for node in tree.body:
            call = node.value if isinstance(node, ast.Assign) else None
            name = getattr(call.func, "id", None) if isinstance(call, ast.Call) else None
            if name in loaders and not call.args:
                held |= {n.value for n in ast.walk(loaders[name])
                         if isinstance(n, ast.Constant) and isinstance(n.value, str)}  # fmt: skip
    return frozenset(rel for rel, name in candidates.items()
                     if any(s == name or s.endswith(f"/{name}") for s in held))  # fmt: skip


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
    if any(r[1] or r[4] for r in read.values()) and reads_live_doc(root):
        # A live docstring read: no edit is prose-only, and a module docstring's is loose.
        read = {path: (code | prose, set(), loose or doc, comment, doc)
                for path, (code, prose, loose, comment, doc) in read.items()}  # fmt: skip
    bound = bound_modules(root) if scripts else set()
    names: set[str] = set()
    prose_names: set[str] = set()
    starters = False
    for path, (found, prose, loose, _, _) in read.items():
        names |= found
        prose_names |= prose
        entry = not found or _entry_known(root / path, found, path in bound)
        starters = starters or loose or not entry
        if loose:
            stem = PurePosixPath(path)
            picked |= {t for t, text in tests.items()
                       if stem.name in text or _names(text, stem.stem)}  # fmt: skip
    # A docstring or a comment changed: its readers run (R9), a loose comment's too (R10).
    files = [path for path, (_, prose, _, comment, _) in read.items() if prose or comment]
    picked |= set(select_names(root, names, starters, prose_names, files, scripts))
    texts = [p for p, k in kinds.items() if k == "text"]
    shared = shared_assigned(root) if texts else {}
    tracked = (_git(root, "ls-files") or "").splitlines() if texts else []
    for path in texts:
        name = PurePosixPath(path).name
        # A name another tracked path shares, below the top level, matches by its path (R4).
        by_path = "/" in path and any(PurePosixPath(t).name == name and t != path for t in tracked)
        needles = [path, *_inner(path)] if by_path else [path, name, *_inner(path)]
        listers = helper_listers(root, path)
        readers = helper_path_readers(root, path) if by_path else set()
        picked |= {
            t for t, text in tests.items()
            if any(_names(text, n) for n in needles) or lists(text, path, shared)
            or code_names(text) & listers
            or by_path and _names(text, name) and _shared_name_read(text, path, shared)
            or code_names(text) & readers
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
