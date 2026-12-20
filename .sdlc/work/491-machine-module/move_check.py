"""491 R13: the move is a move. Read-only: every base file is read with `git show`.

The base is `HEAD` while `factory.py` has uncommitted edits, else `HEAD~1`, the commit before the
change's own. Docstrings are dropped on both sides, and three rewrites normalise the new side:
`machine_pool.X` becomes `X` in `factory.py`, `factory.X` becomes `X` in the module, and
`factory.machine_pool` becomes `factory` in `landing.py`. Then each top-level function and class
of the new `factory.py` and the module together parses to the same AST as in the base
`factory.py`, `_load_machine_pool()` alone excepted; the new `factory.py`'s other top-level
statements equal the base's, but for `machine_pool = _load_machine_pool()`; `landing.py` equals
the base's; `autopilot.py` is unchanged byte for byte. Exits 1 naming each difference."""

from __future__ import annotations

import ast
import subprocess
import sys
from pathlib import Path

SCRIPTS = "plugins/factory/scripts"
FACTORY, MODULE = f"{SCRIPTS}/factory.py", f"{SCRIPTS}/machine_pool.py"
LANDING, AUTOPILOT = f"{SCRIPTS}/landing.py", f"{SCRIPTS}/autopilot.py"
LOADER = "_load_machine_pool"
DEFS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, check=False)


def base() -> str:
    dirty = git("diff", "--quiet", "HEAD", "--", FACTORY).returncode != 0
    return "HEAD" if dirty else "HEAD~1"


def at(rev: str, path: str) -> bytes:
    done = git("show", f"{rev}:{path}")
    if done.returncode != 0:
        sys.exit(f"no {path} at {rev}")
    return done.stdout


class Unreach(ast.NodeTransformer):
    """`<via>.X` read as the bare `X`; with `keep`, `<via>.<keep>` read as `<via>`."""

    def __init__(self, via: str, keep: str | None = None) -> None:
        self.via, self.keep = via, keep

    def visit_Attribute(self, node: ast.Attribute) -> ast.AST:
        self.generic_visit(node)
        if isinstance(node.value, ast.Name) and node.value.id == self.via:
            if self.keep is None:
                return ast.copy_location(ast.Name(id=node.attr, ctx=node.ctx), node)
            if node.attr == self.keep:
                return node.value
        return node


def undoc(tree: ast.AST) -> ast.AST:
    """`tree` with every module, class and function docstring dropped."""
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, *DEFS)) and node.body:
            first = node.body[0]
            if (
                isinstance(first, ast.Expr)
                and isinstance(first.value, ast.Constant)
                and isinstance(first.value.value, str)
            ):
                node.body = node.body[1:]
    return tree


def parse(text: bytes, via: str | None = None, keep: str | None = None) -> ast.Module:
    tree = ast.parse(text)
    if via is not None:
        tree = Unreach(via, keep).visit(tree)
    return undoc(tree)


def defs(tree: ast.Module) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for node in tree.body:
        if isinstance(node, DEFS):
            out.setdefault(node.name, []).append(ast.dump(node))
    return out


def is_loader_line(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Assign)
        and [ast.unparse(t) for t in node.targets] == ["machine_pool"]
        and ast.unparse(node.value) == f"{LOADER}()"
    )


def main() -> int:
    rev = base()
    problems = []
    old = parse(at(rev, FACTORY))
    new = parse(Path(FACTORY).read_bytes(), "machine_pool")
    module = parse(Path(MODULE).read_bytes(), "factory")
    want, got = defs(old), defs(new)
    for name, dumps in defs(module).items():
        if name in got:
            problems.append(f"{name} is defined in both factory.py and machine_pool.py")
        got.setdefault(name, []).extend(dumps)
    got.pop(LOADER, None)
    for name in sorted(set(want) | set(got)):
        if name not in got:
            problems.append(f"{name} is gone")
        elif name not in want:
            problems.append(f"{name} is new")
        elif want[name] != got[name]:
            problems.append(f"{name} changed")
    rest_old = [ast.dump(n) for n in old.body if not isinstance(n, DEFS)]
    rest_new = [ast.dump(n) for n in new.body if not isinstance(n, DEFS) and not is_loader_line(n)]
    if rest_old != rest_new:
        problems.append("factory.py's other top-level statements changed")
    landing_old = ast.dump(parse(at(rev, LANDING)))
    landing_new = ast.dump(parse(Path(LANDING).read_bytes(), "factory", "machine_pool"))
    if landing_old != landing_new:
        problems.append("landing.py changed beyond its reach to machine_pool")
    if at(rev, AUTOPILOT) != Path(AUTOPILOT).read_bytes():
        problems.append("autopilot.py changed")
    for line in problems:
        print(line)
    print(f"against {rev}: {len(want)} definitions, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
