"""491 R14: the tests changed only how they reach a moved name. Read-only: every base file is read
with `git show`.

The base is `move_check.py`'s. Every `tests/*.py` but the six files that hold the module's line
parses to the same AST as its base once every `factory.machine_pool` in its text is rewritten to
`factory` and docstrings are dropped, but for the top-level definitions `EXEMPT` names, each a
reach no rewrite of `factory.machine_pool` can show (the build's first decision): a stand-in or a
pin reaching the moved code by a module found at run time, by its source, or by its file. No test
file is added or gone. Exits 1 naming each difference."""

from __future__ import annotations

import ast
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # leave the change's folder as it was
sys.path.insert(0, str(Path(__file__).resolve().parent))
from move_check import base, git, undoc  # noqa: E402

SIX = {"test_modules.py", "test_windows.py", "test_git_reads.py", "round_gate.py",
       "test_round_gate.py", "test_function_heat.py"}  # fmt: skip
EXEMPT = {
    # each `factory.py`'s reading is its `machine_pool`'s, found at run time
    ("conftest.py", "no_memory_reading"),
    # the memory pin reads the module's source, its `factory.` reach dropped
    ("test_hand_gate.py", "test_the_memory_copies_are_the_factorys"),
    # a child that loads either script as `mod`
    ("test_hand_gate.py", "WAIT_TURN"),
    # `URGENT_AFTER` stays the script's while `queue_order()` is the module's
    ("test_gate_queue.py", "test_a_long_wait_counts_as_urgent"),
    # the memory wait's message is in the module's file
    ("test_gate_queue.py", "test_the_machine_doc_quotes_what_the_code_prints"),
}


def key(node: ast.AST) -> str | None:
    """A top-level statement's name: a definition's, or an assignment's one target."""
    if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
        return node.name
    if isinstance(node, ast.Assign) and len(node.targets) == 1:
        target = node.targets[0]
        return target.id if isinstance(target, ast.Name) else None
    return None


def shape(text: str, name: str) -> list[tuple[str | None, str]]:
    tree = undoc(ast.parse(text.replace("factory.machine_pool", "factory")))
    return [(key(n), ast.dump(n)) for n in tree.body if (name, key(n)) not in EXEMPT]


def main() -> int:
    rev = base()
    listed = git("ls-tree", "--name-only", rev, "tests/").stdout.decode("utf-8").split()
    then = {Path(p).name for p in listed if p.endswith(".py")}
    now = {p.name for p in Path("tests").glob("*.py")}
    problems = [f"tests/{n} is new" for n in sorted(now - then)]
    problems += [f"tests/{n} is gone" for n in sorted(then - now)]
    for name in sorted((then & now) - SIX):
        old = git("show", f"{rev}:tests/{name}").stdout.decode("utf-8")
        new = (Path("tests") / name).read_text(encoding="utf-8")
        a, b = shape(old, name), shape(new, name)
        if a == b:
            continue
        olds, news = dict(a), dict(b)
        changed = sorted(str(k) for k in set(olds) | set(news) if olds.get(k) != news.get(k))
        problems.append(f"tests/{name}: {', '.join(changed) or 'order'} changed")
    for line in problems:
        print(line)
    print(f"against {rev}: {len((then & now) - SIX)} files, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
