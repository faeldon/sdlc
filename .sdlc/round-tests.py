# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""The test files a factory build round's diff can affect, for this repo's `round-check.sh`.

Named by `[commands] round_check` through that script, so only a factory round gate in this repo
runs it: `factory.py gate` hands the round's changed paths in `SDLC_CHANGED`, one a line, and the
merge base in `SDLC_FORK`. It prints the test files to run, one a line, sorted, or `tests/` alone
for the whole suite. Every rule only widens: any doubt prints `tests/`.

- A path no rule maps runs everything: the project's files (`WIDEN`), anything under `tests/`
  that isn't a `tests/test_*.py`, and Python outside the scripts' folders.
- A script is a `.py` under `SCRIPT_DIRS`. Its top-level definitions (functions, classes,
  constants) whose lines `git diff -U0 $SDLC_FORK` touches, on either side, are changed; a
  definition owns the comment lines directly above it, and a blank line counts nowhere. Each
  test file whose text names a changed one, as a whole word, runs. Then every definition across
  the scripts and the tests' own helpers that reads a changed one, as a module-level name or an
  attribute in a chain rooted at one (`sdlc.<name>`, `sdlc.closing.<name>`, never a local that
  shares its name), is a caller, to a fixed point, and each test file reading a caller the same
  way, or asking for it as a fixture, runs. A caller registered as a command (`@command("<name>")`,
  which `main()` dispatches to from argv) also runs each test file holding its name quoted.
- A changed line outside every definition, a script that won't parse, or one git doesn't track,
  runs the tests naming the script's file name or its stem.
- A changed `tests/test_*.py` runs; a test that runs a script as a process (its text holds
  `uv_run` or `--script`) runs on any script change.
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
HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", re.M)
WORD_RE = re.compile(r"\w+")
RUNS_WHOLE = ("uv_run", "--script")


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


def callers(root: Path, names: set[str]) -> set[str]:
    """`names` and every definition across the scripts and the tests' helpers that reads one of
    them (`references()`), to a fixed point."""
    defs = []
    for path in _graph_files(root):
        defs += references(path.read_text(encoding="utf-8", errors="replace"))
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


def _names(text: str, needle: str) -> bool:
    return re.search(rf"(?<![\w-]){re.escape(needle)}(?![\w-])", text) is not None


def select(root: Path, changed: list[str], fork: str) -> list[str]:
    """The test files to run for `changed` against `fork`, or `[WHOLE]`."""
    kinds = {p: kind(p) for p in changed}
    if "widen" in kinds.values():
        return [WHOLE]
    tests = {f"tests/{p.name}": p.read_text(encoding="utf-8", errors="replace")
             for p in sorted((root / "tests").glob("test_*.py"))}  # fmt: skip
    picked = {p for p in ALWAYS if p in tests}
    picked |= {p for p, k in kinds.items() if k == "test" and p in tests}
    names: set[str] = set()
    scripts = [p for p, k in kinds.items() if k == "script"]
    for path in scripts:
        found, loose = changed_names(root, path, fork)
        names |= found
        if loose:
            stem = PurePosixPath(path)
            picked |= {t for t, text in tests.items()
                       if stem.name in text or _names(text, stem.stem)}  # fmt: skip
    if scripts:
        picked |= {t for t, text in tests.items() if any(w in text for w in RUNS_WHOLE)}
    if names:
        everything = callers(root, names)
        run = {c for d, c in commands(root).items() if d in everything}
        quoted = {f'"{c}"' for c in run} | {f"'{c}'" for c in run}
        picked |= {
            t for t, text in tests.items()
            if set(WORD_RE.findall(text)) & names or code_names(text) & everything
            or any(q in text for q in quoted)
        }  # fmt: skip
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
