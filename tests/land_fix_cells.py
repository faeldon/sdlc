"""846 R6: the changes a stopped or put-back landing leaves, with the patch round since, and where
each belongs. `build()` makes every cell as a change in one repo, each in a worktree of its own
with the factory's own writer for its landing record, and `CELLS` holds each one's column and
needs. `tests/test_board.py` checks the cards against it and `tests/test_status.py` checks
`status`'s sections, so the two readings can't disagree. Not a test module, and it loads no
script: a caller passes in the ones it loaded.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

ASK = "ANSWER: D1\nBASE-TREE: " + "a" * 40 + "\n"
# Each round's records past its ask record, by the state they put it in.
ENDS = {
    "running": {},
    "done": {"done": "DONE\nREVIEWED: no\n"},
    "stopped": {"stop": "STOP\nWHY: red\n"},
    "aside": {"aside": "ASIDE\nWHY: set aside\n"},
}
STOPPED = ["landing stopped at gate"]
ROUND_STOPPED = ["patch round 1 stopped: red"]
# Each cell by `(kind, round)`: its column, and its needs. A kind is a stop at `test`, a train's
# eject, a put-back change with no stop (`amended` its done round already in the landing commit),
# a stop written before `PATCH-ROUNDS:` (`old`), a second stop after a done round (`restop`), and a
# train's landing in flight on a put-back change, its round running or done and not yet amended.
# `below` is a round done before the stop, at or below its count.
CELLS = {
    **{
        (kind, rnd): cell
        for kind in ("stop", "eject")
        for rnd, cell in {
            "running": ("building", []),
            "done": ("ready", []),
            "stopped": ("needs-you", ROUND_STOPPED),
            "aside": ("needs-you", STOPPED),
            "none": ("needs-you", STOPPED),
            "below": ("needs-you", STOPPED),
        }.items()
    },
    ("put_back", "running"): ("building", []),
    ("put_back", "done"): ("ready", []),
    ("put_back", "amended"): ("landing", []),
    ("put_back", "stopped"): ("needs-you", ROUND_STOPPED),
    ("put_back", "aside"): ("landing", []),
    ("put_back", "none"): ("landing", []),
    ("old", "running"): ("needs-you", STOPPED),
    ("old", "done"): ("needs-you", STOPPED),
    ("restop", "done"): ("needs-you", STOPPED),
    ("in_flight", "running"): ("landing", []),
    ("in_flight", "done"): ("landing", []),
}
INTENT = """\
---
id: {id}
slug: {slug}
tier: 1
stage: {stage}
created: 2027-01-02
updated: 2027-01-02
---

# {id} — {slug}

## Problem

Written.

## Outcome

Written.

## Approach

Written.
"""


def git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def name(n: int, kind: str, rnd: str) -> str:
    """The cell's change, numbered from 101 in `CELLS`' order."""
    return f"{100 + n:03d}-{kind.replace('_', '-')}-{rnd}"


def _round(root: Path, folder: Path, sdlc, rnd: str) -> None:
    """Patch round 1 of `folder` in state `rnd`, each record vouched in the records ledger."""
    ledger = root / ".git" / sdlc.run_records.RECORDS_LEDGER
    state = "done" if rnd in ("below", "amended") else rnd
    records = {"ask": ASK, **ENDS[state]}
    if rnd == "amended":
        records["amended"] = "none\n"
    for kind, text in records.items():
        rel = sdlc.run_records.PATCH_RECORDS[kind].format(k=1)
        _write(folder / rel, text)
        with ledger.open("a", encoding="utf-8", newline="\n") as f:
            f.write(sdlc.run_records.ledger_line(folder.name, rel, text))


def _change(root: Path, change: str, stage: str) -> tuple[Path, Path]:
    """A factory change the approver passed at `stage`, in its own worktree, committed."""
    tree = root / ".claude" / "worktrees" / change
    git(root, "worktree", "add", "-q", "-b", change, str(tree), "main")
    ident, slug = change.split("-", 1)
    folder = tree / ".sdlc" / "work" / change
    _write(folder / "intent.md", INTENT.format(id=ident, slug=slug, stage=stage))
    _write(folder / "runs" / "builder.sessions", "s-1\n")
    _write(folder / "build" / "round-1.md", "Built.\n")
    _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    _write(folder / "decision.md", "DECISION: READY\n\nIt does what it says.\n")
    _write(tree / "src" / f"{slug}.py", "built\n")
    git(tree, "add", "-A")
    git(tree, "commit", "-q", "-m", f"build {ident}")
    return tree, folder


def build(root: Path, sdlc, factory, cells=CELLS) -> dict[str, tuple[str, str]]:
    """Each of `cells` as a change in `root`, a repo on `main`: its name to its `(kind, round)`."""
    made = {}
    for n, (kind, rnd) in enumerate(cells, 1):
        change = name(n, kind, rnd)
        shipped = kind in ("put_back", "in_flight")
        tree, folder = _change(root, change, "shipped" if shipped else "test")
        if shipped:
            git(tree, "commit", "-q", "--allow-empty", "-m", f"Land {change}",
                "-m", f"{factory.run_records.LANDED}: by=person")  # fmt: skip
        if kind == "old":
            out = {"step": "stop", "round": 1, "moves": 0, "limit": 3}
            text = factory.land_step_text(out, "2027-01-02T00:00:00Z", "gate", ["red"])
            _write(folder / factory.run_records.LAND_STEP, text)
        if rnd == "below":
            _round(root, folder, sdlc, rnd)
        if kind in ("stop", "eject", "restop"):
            factory._record_land(tree, folder, "eject" if kind == "eject" else "stop", ["red"],
                                 after="gate")  # fmt: skip
        if kind == "in_flight":
            factory._record_land(tree, folder, "patch" if rnd == "running" else "gate")
        if rnd not in ("none", "below"):
            _round(root, folder, sdlc, rnd)
        if kind == "restop":
            factory._record_land(tree, folder, "stop", ["red again"], after="gate")
        made[change] = (kind, rnd)
    return made
