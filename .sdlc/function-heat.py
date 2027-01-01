# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""This repo's function-level hotspots for `/sdlc:retro`'s architecture pass.

Named in `.sdlc/config.toml` under `retro.indicators`, so only `sdlc.py retro` in this repo runs
it: a host's cached copy of the plugin carries the file, but no host's config names it. For each
top-level function in the scripts below (every factory module among them), it counts the commits
since the last retrospective that rewrote some of its lines and gives its size, ranked by commits
then size, and prints the top of each file as the retrospective's indicator rows, JSON Lines: two
rows per function, its `commits` and its `lines`, each named `<path>::<function>`, which the
report sets against the last retrospective's.

"Since the last retrospective" is the newest `Retrospective YYYY-MM-DD` commit on the base branch's
first-parent line, the boundary `sdlc.py retro` reads (`retrospectives()`), or the commit its
`Sdlc-Counted` line names; with none, the whole history. A commit counts when `git blame` still
gives it some of a function's lines, so one whose lines a later commit rewrote again is not
counted. Everything is read as of the base branch (`[git] base`, else `main`, else the branch
`origin/HEAD` names), so any checkout gives the same answer, and nothing is written. It prints
function names and numbers only.
"""

from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

FILES = [
    "scripts/sdlc.py",
    "scripts/closing.py",
    "plugins/factory/scripts/factory.py",
    "plugins/factory/scripts/landing.py",
    "plugins/factory/scripts/evidence.py",
    "plugins/factory/scripts/parking.py",
    "plugins/factory/scripts/holding.py",
    "plugins/factory/scripts/machine_pool.py",
    "plugins/factory/scripts/run_state.py",
    "plugins/factory/scripts/autopilot.py",
    "plugins/factory/scripts/train.py",
    "plugins/factory/scripts/patch_round.py",
    "plugins/factory/scripts/round_edits.py",
    "plugins/factory/scripts/tuning.py",
    "plugins/factory/scripts/trial.py",
]
# Each file's top, cut so every file's rows at their widest stay under the retrospective's
# `EVIDENCE_LIMIT` (pinned by `tests/test_function_heat.py`).
TOP = 6
DEFAULT_BASE = "main"
RETRO_RE = re.compile(r"^Retrospective (\d{4}-\d{2}-\d{2})$")
# A `--line-porcelain` header: the commit, its line in that commit, and the line in the file.
HEADER_RE = re.compile(r"^([0-9a-f]{40}) \d+ (\d+)")


def _git(root: Path, *args: str) -> str | None:
    """stdout of a git command run in `root`, or None when it fails."""
    try:
        ran = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8",
            errors="replace", check=True,
        )  # fmt: skip
    except (subprocess.CalledProcessError, OSError):
        return None
    return ran.stdout


def base_branch(root: Path) -> str | None:
    """`[git] base` from the checkout's config, else `main` when it exists, else the local branch
    `origin/HEAD` names: `_resolve_trunk()`'s order."""
    config = root / ".sdlc" / "config.toml"
    if config.is_file():
        try:
            given = tomllib.loads(config.read_text(encoding="utf-8")).get("git", {}).get("base")
        except tomllib.TOMLDecodeError:
            given = None
        if given:
            return given
    if _git(root, "rev-parse", "--verify", "-q", f"refs/heads/{DEFAULT_BASE}") is not None:
        return DEFAULT_BASE
    remote = (_git(root, "symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD") or "").strip()
    name = remote.removeprefix("origin/")
    named = remote.startswith("origin/") and name
    if named and _git(root, "rev-parse", "--verify", "-q", f"refs/heads/{name}") is not None:
        return name
    return None


def last_retrospective(root: Path, base: str) -> dict | None:
    """The newest `Retrospective YYYY-MM-DD` commit on the base branch's first-parent line, and
    under `start` where the window after it begins, as `retrospectives()` has it: the furthest
    commit any retrospective of the newest one's window counted to (`Sdlc-Counted`), or its own."""
    # Each record opens with RS, as `retrospectives()` reads it: a trailer value git leaves folded
    # onto a second line never splits a record, and a row that won't read as four fields is none.
    fmt = "%x1e%H%x00%h%x00%s%x00%(trailers:key=Sdlc-Counted,valueonly,separator=%x20)"
    log = _git(root, "log", "--first-parent", f"--format={fmt}", base) or ""
    line = [
        row for row in (r.strip("\n").split("\x00") for r in log.split("\x1e")) if len(row) == 4
    ]
    place = {row[0]: at for at, row in enumerate(line)}  # 0 is the tip, so a larger one is older
    found, least, start = None, -1, -1
    for at, (_, sha, subject, counted) in enumerate(line):
        m = RETRO_RE.match(subject)
        if not m:
            continue
        if found and at >= least:
            break
        edge = max(place.get(counted.strip() if len(counted.split()) == 1 else "", at), at)
        found = found or {"sha": sha, "date": m.group(1)}
        least, start = max(least, edge), edge if start < 0 else min(start, edge)
    return {**found, "start": line[start][0]} if found else None


def functions(source: str) -> list[tuple[str, int, int]]:
    """Each module-level function, sync or async, with its first and last line, in file order.
    Methods and nested functions belong to what holds them."""
    tree = ast.parse(source)
    return [
        (node.name, node.lineno, node.end_lineno or node.lineno)
        for node in tree.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    ]


def blamed(porcelain: str) -> dict[int, str]:
    """Each line's commit from `git blame --line-porcelain`, leaving out the lines blame stopped
    at the boundary, which no commit in the range wrote."""
    by_line: dict[int, str] = {}
    sha, line, boundary = None, 0, False
    for row in porcelain.splitlines():
        m = HEADER_RE.match(row)
        if m and sha is None:
            sha, line, boundary = m.group(1), int(m.group(2)), False
        elif row == "boundary":
            boundary = True
        elif row.startswith("\t") and sha is not None:
            if not boundary:
                by_line[line] = sha
            sha = None
    return by_line


def heat(root: Path, base: str, files: list[str]) -> dict[str, list[dict]]:
    """Each file's functions as of `base`, with the commits since the last retrospective that
    blame gives some of its lines to, and its size in lines. A file missing on `base` has none."""
    since = last_retrospective(root, base)
    span = f"{since['start']}..{base}" if since else base
    out: dict[str, list[dict]] = {}
    for path in files:
        source = _git(root, "show", f"{base}:{path}")
        # A file added after `since` has no boundary lines, `--root` or not: every line is blamed
        # in the range, and the commit that added the whole file counts as one, as it should.
        porcelain = _git(root, "blame", "--root", "--line-porcelain", span, "--", path)
        if source is None or porcelain is None:
            out[path] = []
            continue
        lines = blamed(porcelain)
        out[path] = [
            {
                "name": name,
                "commits": len({lines[n] for n in range(start, end + 1) if n in lines}),
                "lines": end - start + 1,
            }
            for name, start, end in functions(source)
        ]
    return out


def rank(rows: list[dict], top: int = TOP) -> list[dict]:
    """Most commits first, the larger function first among equals, cut to `top`."""
    return sorted(rows, key=lambda r: (-r["commits"], -r["lines"], r["name"]))[:top]


def rows(by_file: dict[str, list[dict]]) -> str:
    """The top of each file as `retro.indicators` rows, JSON Lines: per function, its commits and
    its lines, under the name `<path>::<function>`. A file with no functions read prints none."""
    out = []
    for path, found in by_file.items():
        for r in rank(found):
            name = f"{path}::{r['name']}"
            for unit in ("commits", "lines"):
                row = {"name": name, "value": r[unit], "unit": unit}
                out.append(json.dumps(row, ensure_ascii=False))
    return "\n".join(out)


def main(argv: list[str]) -> int:
    root = Path.cwd()
    base = base_branch(root)
    if base is None:
        print("function-heat: no base branch found", file=sys.stderr)
        return 1
    files = argv or FILES
    print(rows(heat(root, base, files)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
