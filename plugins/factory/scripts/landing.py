"""landing — the factory's landing and train, apart from `factory.py` so a review can name them.

What lives here is the factory's one place that commits, and the code that moves a host's
branches: `land` (`cmd_land()`, `cmd_land_close()`), `land-check`, `train`
(`cmd_train()`, its state `TRAIN_STATE` in the git common dir, and `train --run`'s loop under
`TRAIN_RUN_LOCK`), `resolve` (`cmd_resolve()` and the rebase it stacks a change with) and
`land-verdicts`. This repo lists the file in `[review] sensitive`, read from the base branch, so a
change touching it is reviewed at full depth with the security reviewer, while a change elsewhere
in `factory.py` can stay light.

The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is one of those commands or their train's named state, or when only code here calls
it; anything `factory.py` also calls stays there. So `factory.py` keeps `agent` (the landing tasks
included, the one place the factory runs `claude`), `gate` and `check` (`_run_check()`, the one
function that runs a host's check and build; the host's other commands are `open-seed`'s worktree
setup, `_run_setup()`, and `shots()`'s `[ui] serve` and `[ui] shoot`), the landing-step record
(`_record_land()`, `read_land_step()`, which the board's copies follow) and the review's depth. A
constant moves only when it is named or its whole commented block moves.

`factory.py` loads this file by path and binds `factory` here to a live view of its own names right
after (its own `_Names`: the factory never imports `sdlc.py`, and neither does this file). Every
name this code shares with the rest of the script (`_git`, `_sdlc`, `emit`, `find_change` …) is
read as `factory.<name>` when it runs, so a test's stand-in on the loaded `factory` module reaches
it; `factory.py` calls this file's names as `landing.<name>`, and the tests as
`factory.landing.<name>`. `factory` is unbound while this file loads, so nothing evaluated at load
may read it, and this file has no path of its own: the train runs each step through
`factory.FACTORY_SCRIPT`, never this file.

What it keeps: it commits only through `sdlc.py`'s own `ship` and `close` of the factory's own
version (`factory.sdlc_path()`); a branch moves only by `resolve --onto`, `land --close`,
`train --eject` and `--stop`, each printing its undo; the loop runs `RUN_STEPS` and no other
command. Of those, two run a host's command: `accept` (a change's own checks, as stacked, only
while `checks_clearance()` clears them: the file the person's yes covered, or changed commands
`read_only_command()` passes and the approver judged harmless, never the approver alone) and
`gate --land --build` (the base branch's `[commands] build`, once at the tip, `build_due()`).
Before the yes, `land-check` (and `land --by auto`'s recheck) runs one more, the base branch's
`[land] probe`, from a fresh base tree, read-only, its answer a signal alone (`run_probe()`, 365).
The host's deploy, the base branch's `[commands] land_deploy`, is never one of the factory's: `land
--close` runs it through `sdlc`'s close, which runs it once after the change lands (448). Here it
is only named: a `deploy` signal on every change (`base_deploy()`), so no batch that deploys
passes itself, the question's clause and `shown`'s line, and the loop's stop after a close whose
deploy stopped, in any state but done, the change landed (`_deploy_stop()`, 488), with each
close's deploy in the exit JSON's `deploys`.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
import unicodedata
from collections.abc import Iterator
from contextlib import ExitStack, contextmanager, suppress
from pathlib import Path

factory = None  # factory.py's own names, bound by factory.py right after it loads this file


# What the board shows for a stop `sdlc.py ship` caused, whose own words are its stderr.
SHIP_REFUSED = "sdlc.py ship refused to ship it: run /sdlc:ship {id} by hand to see why"
# Why `land` refuses a change whose acceptance checks haven't passed on it as it stands: at
# `stage: test`, and on the rerun after a refused commit (316).
ACCEPT_FIRST = (
    "its acceptance checks haven't passed on the change as it stands: run factory.py accept {id}"
)
# What `sdlc.py new` writes under `.sdlc/` beside a change's folder: `sdlc.py`'s `STATE_FILES`,
# pinned by a test. A change's own, never an untracked file the landing has to place (246).
STATE_FILES = ("last-id",)
# The plain line for a landing that finds an untracked file the build's snapshot doesn't name,
# or no snapshot to tell (246 R7, R8).
UNSNAPPED = (
    "untracked files the build didn't write: remove each, or stage it with git add, then rerun "
    "the landing, or ship it by hand"
)
STATUS_FAILED = "git status failed in the change's worktree: rerun the landing once git works"
# The plain line for a done patch round amended into a put-back's landing commit that finds an
# untracked file its builder didn't write: there before the round opened, or with no ask record
# to tell (252, 456 R18).
PATCH_STRAYS = (
    "untracked files the patch round didn't write: remove each, or stage it with git add, then "
    "rerun the landing"
)


# The plain line for each why `_amend_record()` gives, by its opening words: what failed and what
# to do, for the board's card; the raw words stay under it. `{id}` is the change's number,
# `{rest}` what follows the colon (the paths, for the uncommitted one).
AMEND_PLAIN = {
    "git status couldn't be read": (
        "its worktree's state couldn't be read: run git status in its worktree, then rerun "
        "/sdlc-factory:land {id}"
    ),
    "uncommitted outside the change's folder": (
        "its worktree holds edits outside the change's folder ({rest}): commit or remove them, "
        "then rerun /sdlc-factory:land {id}"
    ),
    "HEAD isn't the landing's commit": (
        "its worktree isn't at the landing's commit, so the landing's record couldn't be saved "
        "with it: check git log in its worktree, then rerun /sdlc-factory:land {id}, or "
        "/sdlc:close {id} by hand"
    ),
    "the landing's record couldn't be added to the commit": (
        "the landing's record couldn't be saved with its commit: run git status in its worktree, "
        "then rerun /sdlc-factory:land {id}"
    ),
}


AMEND_OTHER = (
    "the landing's record couldn't be saved: read what the landing printed, then rerun "
    "/sdlc-factory:land {id}, or /sdlc:close {id} by hand"
)


def _amend_plain(why: str, ident: str) -> str:
    """The plain line for a why `_amend_record()` gave (`AMEND_PLAIN`, else `AMEND_OTHER`)."""
    for start, plain in AMEND_PLAIN.items():
        if why.startswith(start):
            return plain.format(id=ident, rest=why.partition(": ")[2])
    return AMEND_OTHER.format(id=ident)


# Git's words when another git process holds a lock it needs, `index.lock` most often (268): no
# fault of the change's, so a train step that meets it is run again (`_run_retried()`), and a
# landing that stops on it says so and is never ejected for it.
GIT_LOCK_RE = re.compile(r"index\.lock|Another git process seems to be running")


# How many times the loop runs a step that met git's lock, and the seconds it waits before each
# try after the first: a few seconds in all, the length of another process's `git status`.
LOCK_TRIES = 4


LOCK_WAIT = 2.0


LOCK_PLAIN = "another git process held git's lock (index.lock): rerun the landing once it is done"


def _land_refused(root: Path, folder: Path, out: dict, why: str, plain: str | None = None) -> int:
    """A refusal that stops a landing under way: recorded as its `stop`, then emitted. `plain`
    is what the board shows first when `why` is a tool's raw output: what failed and what to do;
    the raw words are recorded under it, and are the refusal in the output. A train that names
    the change is told (`_train_fail()`), and ejects it; unless git's lock was the cause
    (`GIT_LOCK_RE`), which is no fault of the change's: then `plain` names the lock, and the way
    on is a rerun (268)."""
    locked = bool(GIT_LOCK_RE.search(why))
    plain = LOCK_PLAIN if locked else plain
    factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
    if not locked:
        _train_fail(root, folder, plain or why)
    return factory.emit({**out, "state": "refused", "refusals": [why]}, 1)


def forged_records(root: Path, folder: Path) -> list[str]:
    """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write
    (`factory.vouched()`), as paths from the folder, sorted: what `land` refuses (199)."""
    found = {p for pattern in factory.RECORD_GLOBS for p in folder.glob(pattern) if p.is_file()}
    return sorted(
        p.relative_to(folder).as_posix() for p in found if not factory.vouched(root, folder, p)
    )


def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
    """The gate on landing round `n`'s rebased change, as `_gate_state` reads a build's: None when
    the base branch names no check. `settled` reads a round already reviewed: its last attempt's
    verdict stands whatever `HEAD` is now, which the landing's own record and later rebases move.
    In a train, the tip's PASS covers every change stacked under it (`train_names()`)."""
    base = factory._base(root)
    command = factory._base_check(root, base) if base else None
    if command is None:
        return None
    # In a train the tip's gate stands in for each change's own: a PASS on a commit that has the
    # change's stacked commit as an ancestor gated this change as it stands in the stack.
    named = train_names(root, folder)
    if named is not None:
        state, mine = named
        stacked = mine.get("stacked")
        for g in reversed(state["gates"]):
            if g["verdict"] == "PASS" and _is_ancestor(root, stacked, g["commit"]):
                return {"command": command, "current": "PASS", "exit": g["exit"]}
    record = factory.read_gate_file(factory.land_gate_path(folder, n)) or {
        "attempts": [],
        "fails": 0,
    }
    last = record["attempts"][-1] if record["attempts"] else None
    ran_on = last and (settled or last["build"] == factory.landed_build(root))
    current = last["verdict"] if ran_on else None
    return {"command": command, "current": current, "exit": last["exit"] if last else None}


def land_mended(folder: Path, n: int) -> set[str]:
    """The roles `agent` has mended in landing round `n`, from the `<role> land-<n>` lines of
    `runs/mended`: a landing round's allowance, apart from every build round's (`mended()`)."""
    path = folder / factory.MENDED
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    pairs = (line.partition(" ") for line in lines)
    return {factory.RENAMED.get(r, r) for r, _, rnd in pairs if rnd.strip() == f"land-{n}"}


def land_reasked(folder: Path, n: int) -> set[str]:
    """The roles `agent` has asked afresh in landing round `n` (264), from the
    `<role> land-<n> reask` lines of `runs/mended`, which `land_mended()` skips."""
    path = folder / factory.MENDED
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    want = [f"land-{n}", factory.REASK]
    return {factory.RENAMED.get(p[0], p[0]) for p in map(str.split, lines) if p[1:] == want}


def cases_failures(record: dict | None) -> dict[str, list[str]]:
    """Each failed case in a run's `scope.json` and the graders that failed in its runs, in
    order, once each. A copy of `sdlc.py`'s `cases_failures()`, pinned by a test."""
    out: dict[str, list[str]] = {}
    verdicts = (record or {}).get("verdicts")
    for case, v in sorted(verdicts.items()) if isinstance(verdicts, dict) else []:
        if not isinstance(v, dict) or v.get("result") != "failed":
            continue
        names = [g.get("name") for r in v.get("runs") or [] if isinstance(r, dict)
                 for g in r.get("graders") or [] if isinstance(g, dict)]  # fmt: skip
        out[case] = list(dict.fromkeys(n for n in names if isinstance(n, str)))
    return out


def _case_record(root: Path, note: dict) -> dict | None:
    """The `scope.json` of the run the note names, in the main checkout; None without one, or for
    a `run:` that leads outside `.sdlc/reports/` (313 F3: the note is the change's own text)."""
    if not note.get("run"):
        return None
    checkouts = factory._all_checkouts(root)
    home = checkouts[0] if checkouts else root
    reports = (home / ".sdlc" / "reports").resolve()
    folder = (home / note["run"]).resolve()
    if not folder.is_relative_to(reports):
        return None
    try:
        record = json.loads((folder / "scope.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return record if isinstance(record, dict) else None


def _case_failures(root: Path, note: dict) -> list[dict]:
    """The note's failed cases, each with the graders that failed in its runs, read from the run's
    `scope.json` in the main checkout; with no readable record, the cases alone."""
    graders = cases_failures(_case_record(root, note))
    return [{"case": c, "graders": graders.get(c, [])} for c in note["failed"]]


def _case_inconclusive(root: Path, note: dict) -> bool:
    """Whether the note's run was a host's `inconclusive` one (its `run` exited 1 with no case
    failed, 313), which only its `scope.json` says: its note reads like a pass."""
    return (_case_record(root, note) or {}).get("inconclusive") is True


def read_impact(folder: Path) -> str | None:
    """The release impact the approver proposed in `decision.md`'s `- IMPACT:` line."""
    path = folder / "decision.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        if m := factory.IMPACT_RE.match(line):
            return m.group(1)
    return None


def resolved_files(folder: Path) -> list[str]:
    """Every file the change's `conflicts.md` says `sdlc.py resolve` merged, each once, in order:
    a copy of `sdlc.py`'s `conflicts_resolved()`, pinned to it by `tests/test_land.py`."""
    record = folder / "conflicts.md"
    lines = record.read_text(encoding="utf-8").splitlines() if record.is_file() else []
    return list(dict.fromkeys(ln[2:].strip() for ln in lines if ln.startswith("- ")))


LANDED_ROUND_RE = re.compile(r"^land-(\d+)$")


LANDING_RESOLVED = "a conflict was resolved while landing"


# The person's words for a fix asked at an earlier landing, before 456: a ticked line the land
# skill wrote at the end of `decisions.md`, whose id a carried fix names (`carried_fix()`). Read
# for what is in flight, never written now. The ledger reads past it.
FIX_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, fix\): (.+?)\s*$")


def read_fix_words(folder: Path, ident: str) -> str | None:
    """The person's words for fix `ident` (`R3`) in `decisions.md`, or None."""
    path = folder / "decisions.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        m = FIX_WORDS_RE.match(line)
        if m and m.group(1) == ident:
            return m.group(2)
    return None


def resolution_signals(root: Path, folder: Path, cfg: dict) -> list[str]:
    """A resolved conflict no reviewer has seen, as a signal: one made while landing until
    `land_verdict()` for the round its marker names (`runs/land-resolved`'s first line) says
    `pass`, a pass that stands when the landing's own record or a later rebase moves `HEAD`
    (`settled`), and always for a marker naming no round, written before the round was. And one
    `sdlc.py resolve` recorded in `conflicts.md` while any file it names hashes otherwise than
    in the newest complete build round's snapshot, whose reviewers read exactly that content, or
    always with no such round or snapshot. Content, never file times, which a checkout resets."""
    signals = []
    files = resolved_files(folder)
    if files:
        rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
        done = [r["round"] for r in rounds if r["complete"]]
        snap = factory.read_snapshot(folder, done[-1]) if done else None
        base = factory._base(root)
        if snap is None or base is None:
            unseen = files
        else:
            now = factory._tree_hashes(root, base)
            unseen = [f for f in files if now.get(f) != snap.get(f)]
        if unseen:
            signals.append(
                "a conflict resolved by sdlc.py resolve after the last review round: "
                + ", ".join(unseen)
            )
    marker = folder / "runs" / "land-resolved"
    if marker.is_file():
        lines = marker.read_text(encoding="utf-8").splitlines()
        m = LANDED_ROUND_RE.match(lines[0].strip()) if lines else None
        n = int(m.group(1)) if m else 0
        if not n or land_verdict(root, folder, cfg, n, settled=True)["next"] != "pass":
            signals.append(LANDING_RESOLVED)
    return signals


def _preflight(folder: Path, worktree: Path) -> tuple[dict | None, str]:
    """`sdlc.py preflight` on the change, from its worktree: its JSON, or None and what it said."""
    _, pre, out = factory._sdlc(["preflight", folder.name], worktree, pinned=True)
    return pre, out


def read_proposals(folder: Path) -> tuple[dict[str, tuple], list[tuple[str, str]]]:
    """What the approver proposed in `decision.md`: each undone item's disposition by its exact
    text, as (`seed`, title), (`dropped`, reason), (`bug`, severity, paths, title), a bug line
    that doesn't read as one with no severity and no paths, or (`nit`, paths, title, theme, cost,
    value), `read_nit_proposal()` (371), and each `- RECOVER:` item as (the
    path or group it covers, the way back with the lines under it, `read_recover()`). An item
    wrapped onto the lines indented under it (`item_lines()`) reads as written on one line, and a
    line in one pair of backticks as the bare one (`factory.unwrapped()`), as a `- RECOVER:` does
    (368)."""
    path = folder / "decision.md"
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    undone, i = {}, 0
    while i < len(lines):
        line, i = lines[i], i + 1
        bare = factory.unwrapped(line)
        if not UNDONE_START.match(bare):
            continue
        # A wrapped item reads as its one-line twin: its lines joined, whitespace collapsed,
        # as `note_items()` joins a note's, so its text matches the note's (368).
        under, i = item_lines(lines, i, len(line) - len(line.lstrip()))
        line = " ".join(" ".join([bare, *under]).split()) if under else bare
        if (m := factory.UNDONE_RE.match(line)) and m.group(2) == "bug":
            b = factory.BUG_PROPOSAL_RE.match(m.group(3))
            paths = [p.strip().strip("`") for p in b.group(2).split(",") if p.strip()] if b else []
            undone.setdefault(
                m.group(1), ("bug", b.group(1), paths, b.group(3)) if b else ("bug", "", [], "")
            )
        elif m and m.group(2) == "nit":
            undone.setdefault(m.group(1), read_nit_proposal(m.group(3)))
        elif m:
            undone.setdefault(m.group(1), (m.group(2), m.group(3)))
    return undone, read_recover(folder)[0]


def read_nit_proposal(tail: str) -> tuple:
    """A `→ nit:` disposition's tail, `<path>[, <path>…]: <title> {<theme> <cost> <value>}`, as
    (`nit`, paths, title, theme, cost, value), each path's backticks stripped (371 R1). What
    doesn't read is left empty: no `{…}` gives a None theme, cost and value, a tail that
    doesn't split into paths and a title gives no paths and an empty title, and a path holding
    whitespace, a colon or a parenthesis (prose, `README.md:12`) gives no paths, the text before
    the weights its title. `nit_unfiled()` says
    why such a nit is carried as a seed."""
    w = factory.NIT_PROPOSAL_WEIGHT_RE.match(tail)
    head, theme, cost, value = w.groups() if w else (tail, None, None, None)
    split = factory.NIT_PROPOSAL_RE.match(head.strip())
    if not split:
        return ("nit", [], "", theme, cost, value)
    paths = [p.strip().strip("`") for p in split.group(1).split(",") if p.strip().strip("`")]
    if any(re.search(r"[\s:()]", p) for p in paths):
        # Prose, a `path:line` or a remark is no path (371 R2): what was read is the title, and
        # the nit, naming no path, is carried as a seed.
        return ("nit", [], head.strip(), theme, cost, value)
    return ("nit", paths, split.group(2).strip(), theme, cost, value)


def nit_unfiled(paths: list[str], title: str, theme, cost, value) -> str | None:
    """Why a `→ nit:` the approver proposed can't be filed as a `[nit]` sdlc reads with no problem
    (371 R2), or None when it can: no paths or title read, no weights, or a cost or value outside
    the rubric's (`NIT_COSTS`, `NIT_VALUES`)."""
    if not title and not paths:
        return "its paths and title don't read"
    if not paths:
        return "it names no path"
    if theme is None:
        return "it has no {<theme> <cost> <value>}"
    if cost not in factory.NIT_COSTS:
        return f"its cost {cost} isn't {' or '.join(factory.NIT_COSTS)}"
    if value not in factory.NIT_VALUES:
        return f"its value {value} isn't {' or '.join(factory.NIT_VALUES)}"
    return None


RECOVER_START = re.compile(r"^\s*- RECOVER:")
UNDONE_START = re.compile(r"^\s*- UNDONE:")
ITEM_START = re.compile(r"^\s*- (?:RECOVER|UNDONE):")


def item_lines(lines: list[str], i: int, indent: int) -> tuple[list[str], int]:
    """The lines under an item of `decision.md` whose line, indented `indent`, ends before
    `lines[i]`: each line indented deeper than it, right-stripped, up to the first that isn't,
    blank lines between them skipped, and a line starting `- RECOVER:` or `- UNDONE:` (read
    through `factory.unwrapped()`) never one of them; and the index after the last one taken.
    How `read_proposals()` and `read_recover()` read an item wrapped onto the lines below it."""
    under, j = [], i
    while j < len(lines):
        nxt = lines[j]
        if not nxt.strip():
            j += 1
            continue
        bare = factory.unwrapped(nxt)
        if len(nxt) - len(nxt.lstrip()) <= indent or ITEM_START.match(bare):
            break
        under.append(nxt.rstrip())
        i = j = j + 1
    return under, i


def read_recover(folder: Path) -> tuple[list[tuple[str, str]], list[str]]:
    """`decision.md`'s `- RECOVER:` items, each as (its subject, its way back), and the lines
    starting `- RECOVER:` that don't read as one, verbatim. An item is its line and every line
    under it indented deeper, up to the first that isn't (`item_lines()`: blank lines between
    them skipped, and another `- RECOVER:` or `- UNDONE:` line never one of them, wrapped or not,
    368): those lines follow the first line's way back, each on its own line, dedented and
    indented two spaces, so a numbered list of steps is shown and committed whole. An item with
    no way back on its line or under it doesn't read. A line in one pair of backticks reads as
    the bare one, as an `- ESCALATED:` line does (`factory.unwrapped()`), and is quoted as written
    when it doesn't read (298 R1, R2). Read by the landing's `recover`, its preview and the
    commit's `How to recover:`."""
    path = folder / "decision.md"
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    items, unread, i = [], [], 0
    while i < len(lines):
        line, i = lines[i], i + 1
        bare = factory.unwrapped(line)
        if not RECOVER_START.match(bare):
            continue
        under, i = item_lines(lines, i, len(line) - len(line.lstrip()))
        m = factory.RECOVER_RE.match(bare)
        first = (m.group(2) or "") if m else ""
        if not m or not (first or under):
            unread.append(line.strip())
            continue
        cut = min(len(u) - len(u.lstrip()) for u in under) if under else 0
        items.append((m.group(1), "\n".join([first, *(f"  {u[cut:]}" for u in under)])))
    return items, unread


def recover_unread(folder: Path) -> list[str]:
    """The `- RECOVER:` lines in `decision.md` that don't read as an item (`read_recover()`)."""
    return read_recover(folder)[1]


def recover_item(subject: str, way: str) -> str:
    """A `- RECOVER:` item as the landing shows and commits it: `<subject>: <way back>`, its
    steps on the lines after."""
    return subject + (":" if way.startswith("\n") else ": ") + way


def bad_bugs(undone: list[dict], words: list[str]) -> list[str]:
    """Why each bug the approver proposed can't be filed as it stands: an item not starting
    `pre-existing:`, no paths, or a severity outside `words`, the process doc's (any word when it
    names none). The script never guesses one: such a change is left for `/sdlc:ship`."""
    out = []
    for u in undone:
        if "bug" not in u:
            continue
        bug, item = u["bug"], u["text"]
        if not item.startswith(factory.PREEXISTING_ITEM):
            out.append(
                f"a bug proposed for {item!r}, which isn't a {factory.PREEXISTING_ITEM} item"
            )
        elif not bug["paths"]:
            out.append(f"a bug proposed for {item!r} names no paths")
        elif not bug["severity"] or (words and bug["severity"] not in words):
            out.append(f"a bug proposed for {item!r} is {bug['severity'] or 'without a severity'}"
                       + (f", not one of {', '.join(words)}" if words else ""))  # fmt: skip
    return out


def severity_words(worktree: Path) -> tuple[list[str] | None, str]:
    """The process doc's severity words, from `sdlc.py bugs`'s `severities`, or None and what it
    said when it can't be read."""
    _, data, said = factory._sdlc(["bugs"], worktree)
    words = (data or {}).get("severities")
    return (words, "") if isinstance(words, list) else (None, said)


# The most paths one `- RECOVER:` subject's brace lists may name (298 R9, nit 2026-12-04-7):
# past it the subject covers nothing, before a long chain of `{a,b}` is expanded.
RECOVER_PATHS_MAX = 256


def recover_subjects(subject: str) -> list[str] | None:
    """The paths and patterns a `- RECOVER:` item's subject names: split on the commas outside
    `{…}` and `(…)`, each piece's trailing `(…)` note dropped and its backticks stripped, and a
    `{a,b}` brace list expanded to each path it names. None when a bracket doesn't balance, or
    the brace lists would name more than `RECOVER_PATHS_MAX` paths, so the subject covers nothing
    and the refusal quotes it (`covering_none()`)."""
    pieces, depth, start = [], 0, 0
    for i, ch in enumerate(subject):
        depth += 1 if ch in "{(" else -1 if ch in "})" else 0
        if depth < 0:
            return None
        if ch == "," and not depth:
            pieces.append(subject[start:i])
            start = i + 1
    if depth:
        return None
    pieces.append(subject[start:])
    out = []
    for piece in pieces:
        piece = piece.strip()
        if piece.endswith(")") and "(" in piece:
            piece = piece[: piece.rfind("(")].strip()  # balanced: the last `(` opens the note
        piece = piece.strip("`").strip()
        if not piece:
            continue
        todo = [piece]
        while todo:
            p = todo.pop(0)
            m = re.search(r"\{([^{}]*)\}", p)
            if m is None:
                out.append(p)
            else:
                todo += [p[: m.start()] + alt + p[m.end() :] for alt in m.group(1).split(",")]
            if len(out) + len(todo) > RECOVER_PATHS_MAX:
                return None
    return out


def _covers(paths: list[str], named: list[str]) -> list[str]:
    return [p for p in paths if p in named or factory.risk_paths([p], named)]


def unrecovered(paths: list[str], recover: list[tuple[str, str]]) -> list[str]:
    """The irreversible `paths` no `- RECOVER:` item covers: one names it, or a pattern of it (a
    directory ending in `/`, or a glob), alone, in a comma-separated list, in a `{a,b}` brace list
    or followed by a `(…)` note (`recover_subjects()`)."""
    named = [n for subject, _ in recover for n in recover_subjects(subject) or []]
    covered = set(_covers(paths, named))
    return [p for p in paths if p not in covered]


def covering_none(paths: list[str], recover: list[tuple[str, str]]) -> list[str]:
    """The subjects of the `- RECOVER:` items that cover none of `paths`, as the approver wrote
    them: what the refusal quotes when a path is left uncovered."""
    return [s for s, _ in recover if not _covers(paths, recover_subjects(s) or [])]


def note_items(folder: Path) -> dict[int, str]:
    """Each `- [ ]` note of `notes.md` by its line number, as `sdlc.py preflight` numbers them, with
    its whole text: the line's own, then each indented, non-blank line after it, up to the first
    that isn't, joined with single spaces. A fenced example is never a note."""
    path = folder / "notes.md"
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    found, fenced = {}, False
    for i, line in enumerate(lines):
        if factory.FENCE_RE.match(line):
            fenced = not fenced
            continue
        m = None if fenced else factory.OPEN_NOTE_RE.match(line)
        if not m:
            continue
        words = [m.group(1)]
        for more in lines[i + 1 :]:
            if not more.strip() or not more[:1].isspace() or factory.OPEN_NOTE_RE.match(more):
                break
            words.append(more.strip())
        found[i + 1] = " ".join(" ".join(words).split())
    return found


def nit_findings(root: Path, folder: Path, cfg: dict) -> list[dict]:
    """The agents' findings of change `folder`, as `carry` writes them (`agent_findings()` of the
    rounds at the run's depth): the one reading the landing files nits from."""
    return factory.agent_findings(factory._rounds_at_depth(root, folder, cfg)[0])


def shown_items(folder: Path) -> list[str]:
    """What the current `decision.md` shows the person at the landing (465 R1), never an archived
    decision's: each `- SHOWN:` line's text in order, each once, read at any indent and unwrapped
    from one pair of backticks (`unwrapped()`), the lines indented deeper under it joined to it with
    single spaces (`question_lines()`). On a READY or an ESCALATE alike; never a reason and never a
    ledger line; a deeper `- SHOWN:` line is one of its own, never joined. [] without a
    decision."""
    path = folder / "decision.md"
    if not path.is_file():
        return []
    lines = [factory.unwrapped(line) for line in path.read_text(encoding="utf-8").splitlines()]
    found: list[str] = []
    for i, line in enumerate(lines):
        if m := factory.SHOWN_RE.match(line):
            rest = lines[i + 1 :]
            stop = next((j for j, x in enumerate(rest) if factory.SHOWN_RE.match(x)), len(rest))
            more, _ = factory.question_lines(line, rest[:stop])
            text = " ".join([m.group(1), *more])
            if text not in found:
                found.append(text)
    return found


def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    """What the batch's yes approves for change `folder`, each part empty when it has none: its
    acceptance checks, each `passed` when its accept record is a vouched, current `PASS`
    (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its person's steps
    (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes,
    each with its whole text (`note_items()`) and the disposition the approver proposed for its
    first line or its whole text (a seed titled by the note's first sentence when none was; a bug
    with what the question shows of it; a nit with its weights and what the question shows of it,
    or, when it can't be filed, a seed saying why, 371), its assumed decisions (the open
    defaults, each with what the build assumed, its first `- OPTION:`, and the approver's
    `- CONFIRM:` reason, each None when it has none), the defaults the approver settled, each
    with its reason, never among those to confirm, the `How to recover:` lines its commit will
    carry, and, read from its worktree `root` with `cfg`, the agents' nits to file as `[nit]`
    entries (`nit_findings()`'s `file`, with the line the question shows of each); and for an
    ESCALATE, how each of its reasons was cleared (`escalation_lines()`)."""
    proposed, recover = read_proposals(folder)
    notes = note_items(folder)
    undone = []
    for item in (pre.get("undone") or {}).get("items") or []:
        full = notes.get(item["line"], item["text"])
        kind, *said = (
            proposed.get(full)
            or proposed.get(item["text"])
            or ("seed", factory.first_sentence(full))
        )
        part = {"line": item["line"], "text": full}
        if kind == "bug":
            severity, paths, title = said
            part["bug"] = {"severity": severity, "paths": paths, "title": title}
            part["shown"] = f"filed as a bug, {severity}: {title} ({', '.join(paths)})"
        elif kind == "nit" and (why := nit_unfiled(*said)):
            # Carried as a seed, saying why it isn't a nit (371 R2): never a refusal.
            part["seed"] = title = said[1] or factory.first_sentence(full)
            part["shown"] = f"seed: {title} (proposed as a nit, but {why})"
        elif kind == "nit":
            paths, title, theme, cost, value = said
            part["nit"] = {"theme": theme, "paths": paths, "cost": cost, "value": value,
                           "title": title}  # fmt: skip
            part["shown"] = (
                f"filed as a nit, [nit] {title} ({theme}, {cost}, {value}; {', '.join(paths)})"
            )
        else:
            part["seed" if kind == "seed" else "dropped"] = said[0]
        undone.append(part)
    found = nit_findings(root, folder, cfg) if root is not None and cfg is not None else []
    nits = [
        {**n, "shown": f"[nit] {n['title']} ({n['theme']}, {n['cost']}, {n['value']}; "
                       f"{', '.join(n['paths'])})"}
        for n in (i["file"] for i in found) if n
    ]  # fmt: skip
    ledger = factory.read_ledger(folder)
    confirms = factory.approver_weighing(folder)[2]
    checks = (pre.get("checks") or {}).get("checks") or []
    # Passed when its accept record is a vouched, current `PASS` (308 R11): `precheck`'s during
    # the build, or `accept`'s since, on the build and `checks.md` as they stand: one verdict for
    # the change's checks together, never each its own. A change shipped whose commit failed is
    # matched on the same digest (`factory.accept_build()`, 308 D3, R12).
    where = root or folder.parents[2]
    passed = (
        bool(checks)
        and factory.vouched(where, folder, factory.accept_path(folder))
        and _accept_state(where, folder) == "PASS"
    )
    return {
        "checks": [{"name": c["name"], "command": c["command"], "passed": passed}
                   for c in checks],
        "person": factory.person_steps(folder),
        "cases": _cases_part(root or folder.parents[2], folder, pre["cases"])
        if _cases_due(pre) else {},
        "undone": undone,
        "assumed": [{"id": d["id"], "text": d["text"],
                     "default": d["options"][0]["option"] if d["options"] else None,
                     "reason": confirms.get(d["id"])} for d in ledger
                    if d["open"] and d["kind"] == "default"],
        "settled": [{"id": d["id"], "text": d["text"], "reason": d["settled"]} for d in ledger
                    if d["settled"]],
        "recover": [recover_item(subject, way) for subject, way in recover],
        "nits": nits,
        "escalations": escalation_lines(root or folder.parents[2], folder, ledger),
        # The approver's notes to see at the landing (465 R1, R3), and each look the person asked
        # to file (R7).
        "shown": shown_items(folder),
        "filed": look_filings(root or folder.parents[2], ledger),
        # What its agents told the person, unread (479 R5): the yes reads them.
        "findings": open_findings(ledger),
    }  # fmt: skip


def open_findings(ledger: list[dict]) -> list[dict]:
    """Each finding line of `ledger` still open, in ledger order, as `{id, by, text}` (479 R5):
    one ticked in decide, by `tell` or at an earlier landing is never listed."""
    return [{"id": d["id"], "by": d["source"], "text": d["text"]}
            for d in ledger if d["open"] and d["kind"] == "finding"]  # fmt: skip


def look_filings(root: Path, ledger: list[dict]) -> list[dict]:
    """Each look line of `ledger` the person answered `file as …` (465 R7), current or not, in id
    order: `{id, look, shown}` with `seed` (its title) or `bug` (`{severity, paths, title}`). A bug
    whose severity isn't one of the process doc's words (`severity_words()`, read from `root` only
    when a bug is asked for), or that names no paths, is a seed saying why (`why`), never a
    refusal; an answer that reads as neither form is a seed titled by the look's target."""
    asked = [
        (d, factory.LOOK_FILE_RE.match(d["answer"] or ""))
        for d in ledger
        if d["kind"] == "look" and d["decided_by"] == "person"
        and (d["answer"] or "").startswith("file as")
    ]  # fmt: skip
    words, said = None, ""
    if any(m and m.group(1) == "bug" for _, m in asked):
        words, said = severity_words(root)
    found = []
    for d, m in asked:
        item: dict = {"id": d["id"], "look": d["text"]}
        if m and m.group(1) == "seed":
            item["seed"] = m.group(2)
        elif m and (bug := factory.LOOK_BUG_RE.match(m.group(2))):
            severity, title = bug.group(1), bug.group(3)
            paths = [p.strip() for p in bug.group(2).split(",") if p.strip()]
            if words is None:
                why = f"the process doc's severities couldn't be read: {said.strip()[-200:]}"
            elif words and severity not in words:
                why = f"{severity} isn't one of {', '.join(words)}"
            else:
                why = None if paths else "it names no paths"
            if why:
                item |= {"seed": title, "why": f"asked to file as a bug, but {why}"}
            else:
                item["bug"] = {"severity": severity, "paths": paths, "title": title}
        else:
            item |= {"seed": d["text"], "why": "the answer reads as neither filing's form"}
        if bug := item.get("bug"):
            said_as = (
                f"filed as a bug, {bug['severity']}: {bug['title']} ({', '.join(bug['paths'])})"
            )
        else:
            said_as = f"seed: {item['seed']}" + (f" ({item['why']})" if "why" in item else "")
        item["shown"] = f"{d['id']}: {d['text']} → {said_as}"
        found.append(item)
    return sorted(found, key=lambda i: int(i["id"][1:]))


def _cases_due(pre: dict) -> bool:
    """Whether a change's skills' cases are due at the landing, from `preflight`'s cases part:
    a scope that names a case, or a host's `[cases]` scope that failed to read (313 R16)."""
    cases = pre.get("cases") or {}
    return bool(cases.get("scope") or cases.get("unread"))


def _cases_part(root: Path, folder: Path, cases: dict) -> dict:
    """A change's skills' cases as the landing shows them: the `scope` and `cap_usd` from
    `preflight`'s cases part (a host's own cap, else the plugin's, 313 R16), a host's scope that
    failed to read (`unread`), whether its note says anything yet (`noted`), and from it the cases
    that `failed` (each with its failing graders), hit the `environment`, or why they were
    `skipped`, whether a host's run was `inconclusive` (from its record), and the `run`. An
    unread host scope has no cap anyone knows: `cap_usd` is None, never the plugin's (313 F6)."""
    note = factory.read_cases_note(folder)
    cap = cases.get("cap_usd")
    if isinstance(cap, bool) or not isinstance(cap, int | float):
        cap = None if cases.get("unread") else factory.CASE_CAP_USD
    return {
        "scope": cases.get("scope") or [], "cap_usd": cap, "noted": note is not None,
        **({"unread": cases["unread"]} if cases.get("unread") else {}),
        "failed": _case_failures(root, note) if note else [],
        "environment": note["environment"] if note else [],
        "inconclusive": bool(note) and note["ran"] and _case_inconclusive(root, note),
        "skipped": note["skipped"] if note else None, "run": note["run"] if note else None,
    }  # fmt: skip


def _usd(amount: float) -> str:
    """A cap as the question shows it: `5`, `2.5`."""
    return f"{amount:g}"


def escalation_lines(root: Path, folder: Path, ledger: list[dict] | None = None) -> list[str]:
    """For a change the approver escalated, one line per reason saying how it was cleared, read
    beside `decision.md`, which no one rewrites: each blocking or default line it holds (never one
    the approver settled, nor a superseded one, nor a finding, which is no reason, 378 R7)
    `D2: decided: <answer>`, each current look by its answer,
    `D7: accepted as built` (465 R6), each `gate` reason `gate: green on the build as it stands
    (attempt <n>)`, and `<id>: not cleared` or `gate: not cleared` while it isn't. [] for READY."""
    if factory.read_decision(folder)[0] != "ESCALATE":
        return []
    lines = []
    for d in factory.read_ledger(folder) if ledger is None else ledger:
        if d["settled"] or d["superseded_by"] or not d["current"] or d["kind"] == "finding":
            continue
        # A look by its answer (465 R6): accepted as built, filed, or fixed.
        said = f"{d['id']}: " if d["kind"] == "look" else f"{d['id']}: decided: "
        lines.append(f"{said}{d['answer']}" if d["decided"] else f"{d['id']}: not cleared")
    if any(r["kind"] == "gate" for r in factory.escalation_reasons(folder)):
        state = factory.hand_gate_state(root, folder)
        green = f"gate: green on the build as it stands (attempt {state['attempt']})"
        reasons = [r for r in factory.escalation_reasons(folder) if r["kind"] == "gate"]
        lines += [green if state["green"] else "gate: not cleared" for _ in reasons]
    return lines


def intent_parts(folder: Path) -> dict:
    """What change `folder` is, quoted from its `intent.md`, never summarised: its `# ` title less
    its `NNN — ` number, and its Problem and Outcome as written; each empty when it has none."""
    path = folder / "intent.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    title = next((ln[2:].strip() for ln in text.splitlines() if ln.startswith("# ")), "")
    return {
        "title": re.sub(r"^\d+\s+—\s+", "", title),
        "problem": factory._section(text, "## Problem").strip(),
        "outcome": factory._section(text, "## Outcome").strip(),
    }


def land_shown(batch: list[dict]) -> str:
    """What the batch's question calls `as shown`, for the dialog to show beside its yes: each
    change by its name and intent's title, its approver's impact (or none proposed) right under
    it (275 R1), then each part `land_parts()` gives it, only those it
    has: its checks (each passed one saying so), its person's steps, its cases and their cap,
    the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's cleanup (448
    R12, 452 R8), each close key its own config sets (`What a close runs, as it sets it:`, 452
    R6), each undone note with its disposition,
    each assumed decision with what the build assumed and the approver's reason
    (`_assumed_shown()`), each default the approver settled with its reason, its `How to
    recover:` lines, the agents' nits to file, by their `shown` line, the approver's notes
    `Shown at landing:`, the agents' unread findings `Findings to read:` (479 R6) and the `Looks
    filed:` (465 R3, R7), and for an escalation how each of its reasons was cleared."""

    def listed(head: str, items: list[str]) -> list[str]:
        return [f"  {head}:", *(f"  - {i}".replace("\n", "\n  ") for i in items)] if items else []

    blocks = []
    for c in batch:
        title = (c.get("intent") or {}).get("title")
        lines = [f"{c['change']} — {title}" if title else c["change"]]
        impact = c.get("impact")
        lines.append(
            f"  Impact: {impact} (its approver's)" if impact else "  Impact: none proposed"
        )
        lines += listed("Acceptance checks", [
            f"{k['name']}: {k['command']}"
            + (" (passed on the build as it stands)" if k.get("passed") else "")
            for k in c["checks"]
        ])  # fmt: skip
        lines += listed("Person's steps", c.get("person") or [])
        if c["cases"]:
            scope = ", ".join(c["cases"]["scope"])
            cap = c["cases"]["cap_usd"]
            ceiling = f"at most ${_usd(cap)}" if cap is not None else "cap unknown: scope unread"
            lines.append(f"  Skills' cases ({ceiling}): {scope}")
            lines += _cases_shown(c["cases"])
        if c.get("probe"):
            lines.append(f"  Host's probe: {c['probe']}")
        if c.get("deploy"):
            lines.append(f"  Deploy after its close: {c['deploy']}")
        if c.get("cleanup"):
            lines.append(f"  Cleanup after its close: {c['cleanup']}")
        lines += listed("What a close runs, as it sets it",
                        [f"{k['key']}: {k['base']} → {k['lands']}"
                         for k in c.get("commands") or []])  # fmt: skip
        disposed = [
            f"{u['text']} → {u['shown']}" if "shown" in u
            else f"{u['text']} → seed: {u['seed']}" if "seed" in u
            else f"{u['text']} → dropped: {u['dropped']}"
            for u in c["undone"]
        ]  # fmt: skip
        lines += listed("Undone notes", disposed)
        lines += listed("Assumed decisions to confirm", [_assumed_shown(d) for d in c["assumed"]])
        lines += listed("Settled by the approver",
                        [f"{d['id']}: {d['text']} ({d['reason']})"
                         for d in c.get("settled") or []])  # fmt: skip
        lines += listed("How to recover", c["recover"])
        lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
        # What the approver shows at the landing, and the looks the person asked to file (465 R3,
        # R7): the yes records the first as seen and holds the second for close to file.
        lines += listed("Shown at landing", c.get("shown") or [])
        # What its agents told the person, unread (479 R6): the yes records them seen.
        lines += listed("Findings to read",
                        [f"{f['id']} ({f['by']}): {f['text']}"
                         for f in c.get("findings") or []])  # fmt: skip
        lines += listed("Looks filed", [f["shown"] for f in c.get("filed") or []])
        lines += listed("Escalated", c.get("escalations") or [])
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


def _assumed_shown(d: dict) -> str:
    """An assumed default as the landing shows it: `D2: <question> — assumed: <default> (the
    approver: <reason>)`, each of the last two only when `land_parts()` has it."""
    line = f"{d['id']}: {d['text']}"
    if d.get("default"):
        line += f" — assumed: {d['default']}"
    if d.get("reason"):
        line += f" (the approver: {d['reason']})"
    return line


def _cases_shown(cases: dict) -> list[str]:
    """The lines under a change's cases that its yes accepts: each failed case with its failing
    graders and where its traces are, the cases the sandbox spoiled, a host's run that was
    inconclusive, a host's scope that didn't read, and a skip with why."""
    lines = []
    where = f", trace in {cases['run']}/traces" if cases.get("run") else ""
    if cases.get("unread"):
        lines.append(f"  - scope unread: {cases['unread']}")
    for f in cases.get("failed") or []:
        graders = f" ({', '.join(f['graders'])})" if f["graders"] else ""
        lines.append(f"  - failed: {f['case']}{graders}{where}")
    if cases.get("environment"):
        lines.append(f"  - hit the environment: {', '.join(cases['environment'])}")
    if cases.get("inconclusive"):
        lines.append(f"  - inconclusive: no case failed{_run_in(cases)}")
    if cases.get("skipped"):
        lines.append(f"  - skipped: {cases['skipped']}")
    return lines


def patch_snapshot(root: Path, folder: Path, reviewed: bool = False) -> dict[str, str] | None:
    """The newest done patch round's snapshot (`build/patch-<k>.snapshot`, vouched), or with
    `reviewed` the newest whose done record says `REVIEWED: yes` (456 R17); None with none."""
    for k in sorted(factory.done_patches(root, folder), reverse=True):
        lines = factory.patch_path(folder, k, "done").read_text(encoding="utf-8").splitlines()
        said = next((m.group(1) for x in lines if (m := factory.PATCH_REVIEWED_RE.match(x))), "no")
        if reviewed and said != "yes":
            continue
        path = factory.patch_path(folder, k, "snapshot")
        if factory.vouched(root, folder, path):
            return factory.read_snapshot_file(path)
    return None


def land_unreviewed(root: Path, folder: Path, cfg: dict) -> list[str] | None:
    """The paths the change touches that hash otherwise than in the newest complete build round's
    snapshot, or a reviewed done patch round's, newer (456 R17), whose reviewers read exactly that
    content: changed since its last review, by hand or
    by `sdlc.py resolve`. A path absent from both is unchanged, and the change folders never count
    (`_changed_paths()`), nor does a path that can never land (`_unlanded()`, 415), a gate's
    output the base ignores. None with no complete round, no snapshot of it, or no base branch."""
    rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
    done = [r["round"] for r in rounds if r["complete"]]
    snap = factory.read_snapshot(folder, done[-1]) if done else None
    # A done patch round that was reviewed comes after every build round: its snapshot is the
    # newer (456 R17). One not reviewed leaves its paths unreviewed.
    snap = patch_snapshot(root, folder, reviewed=True) or snap
    base = factory._base(root)
    if snap is None or base is None:
        return None
    now = factory._tree_hashes(root, base)
    differ = [p for p in set(now) | set(snap) if now.get(p) != snap.get(p)]
    never = _unlanded(root, base, differ)
    return sorted(p for p in differ if p not in never)


def _unlanded(root: Path, base: str, paths: list[str]) -> set[str]:
    """Which of `paths` can never land (415): outside the change's tracked diff against where it
    left `base` (committed and worktree edits of tracked files, deletions among them), and ignored
    by the base's committed rules (`_base_ignored()`, 405), as a gate's output an older branch's
    rules don't ignore. A tracked path always lands, so never one. Empty with no merge base or a
    git read failing: every path then counts, as before."""
    fork = factory._git(root, "merge-base", base, "HEAD") if paths else None
    if not fork:
        return set()
    tracked = factory._git_z(root, "diff", "--name-only", "-z", "--no-renames", fork)
    if tracked is None:
        return set()
    return _base_ignored(root, [p for p in paths if p not in set(tracked)])


UNREVIEWED_UNKNOWN = "no snapshot of its last review"
# What the yes does for a change past `[land] behind` (415): `train --begin` brings it up to date
# on the base before its first stack (`_bring_up_behind()`), said in its signal and the question.
BEHIND_SAID = (
    "brought up to date on the base before its first stack, a conflict git can't settle left out "
    "for you to resolve by hand"
)
# What the gate's clause says of a reused gate (484 R9): whether one is reused is decided after
# the yes, as the base moves, so the question names it whenever it gates.
REUSE_SAID = (
    "a change alone on the base reusing its round gate where that passed on the tree that lands, "
    "running only what a round check left out"
)


# Each signal's kind (216 R25), in the order `land_signals()` can give them: what autopilot's
# change-risk budget weighs (`[autopilot.risk]`), counted by the script, never judged by a model.
# `unread` is a preflight that couldn't be read, so nothing else is known.
SIGNAL_KINDS = (
    "sensitive", "irreversible", "issue", "ci", "behind", "impact", "escalated", "open", "finding",
    "assumed", "settled", "resolved", "unbuilt", "unreviewed", "auto_off", "undone", "checks",
    "person", "shown", "cases", "probe", "deploy", "commands", "nits", "held", "unread",
)  # fmt: skip


def base_deploy(root: Path) -> str | None:
    """The base branch's `[commands] land_deploy` (448 R12), its leading `!` dropped, `{id}` left
    in; None when unset or there is no base branch. Run by `sdlc.py close`, never by the factory:
    the landing only names it."""
    base = factory._base(root)
    command = factory._base_command(root, base, "land_deploy") if base else None
    return re.sub(r"^!\s*", "", command) if command else None


def base_cleanup(root: Path) -> str | None:
    """The base branch's `[commands] close_cleanup` (452 R8), its leading `!` dropped, `{id}` left
    in, only while its `close_cleanup_runs` is TOML `true`, as `sdlc.py` keeps a non-bool as off;
    None otherwise, or with no base branch or a config that won't parse. Run by `sdlc.py close` as
    its last step, never by the factory: the landing only names it, never as a signal."""
    base = factory._base(root)
    if base is None:
        return None
    try:
        data = tomllib.loads(
            factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") or ""
        )
    except tomllib.TOMLDecodeError:
        return None
    commands = data.get("commands")
    commands = commands if isinstance(commands, dict) else {}
    command = commands.get("close_cleanup")
    if commands.get("close_cleanup_runs") is not True or not isinstance(command, str):
        return None
    return re.sub(r"^!\s*", "", command) if command.strip() else None


# The close keys (452): what decides the host commands `sdlc.py close` runs for a landed change,
# its deploy and cleanup (read from the base branch before its merge) and its archive, push and
# the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), so an
# earlier change in a batch sets them for a later close. Copies of `sdlc.py`'s `CONFIG_KEYS`
# names, pinned by a test.
CLOSE_KEYS = (
    ("commands", "land_deploy"), ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    ("archive", "target"), ("archive", "command"), ("git", "push"), ("release", "remote"),
)  # fmt: skip
CLOSE_UNSET = "unset"
CLOSE_SAID = "sets what a close runs: "


# The Unicode categories a close key's value shows escaped: format characters, line and paragraph
# separators, and controls, of which `json.dumps` escapes only those below U+0020 (456 R25).
CLOSE_HIDDEN = ("Cc", "Cf", "Zl", "Zp")


def _close_value(data: dict, section: str, key: str) -> str:
    """A close key's raw value in a parsed config, rendered as JSON, or `unset` when absent: never
    resolved through `sdlc.py`'s defaults, so only what a file says is compared. A Unicode control
    (DEL and the C1 controls, 456 R25), format, line or paragraph separator character
    (`CLOSE_HIDDEN`), which `json.dumps` lets through, is
    shown as its `\\uXXXX` escape (`\\UXXXXXXXX` past the BMP), so the question names what close
    runs (453); a value holding none renders as `json.dumps` writes it."""
    table = data.get(section)
    if not isinstance(table, dict) or key not in table:
        return CLOSE_UNSET
    text = json.dumps(table[key], ensure_ascii=False, default=str)
    return "".join(
        (f"\\u{ord(c):04x}" if ord(c) <= 0xFFFF else f"\\U{ord(c):08x}")
        if unicodedata.category(c) in CLOSE_HIDDEN
        else c
        for c in text
    )


def close_keys_set(worktree: Path) -> tuple[list[dict], str | None]:
    """The close keys the change in `worktree` sets, changes or removes in its own
    `.sdlc/config.toml` (452 R1): each `{"key", "base", "lands"}`, `base` its value at the base
    branch's tip and `lands` its value in the checkout as it stands, named only when that differs
    from the fork's (`merge-base`) and from the tip's, so a key only the base moved is never the
    change's (R2). The second value is where a config that won't parse is (`the fork`, the base
    branch, `the change`), read only when the change's text differs from the fork's (R3). A
    missing file is every key unset; with no merge base the fork is the tip, erring towards naming.
    `([], None)` with no base branch, or when the change left the file as it forked. Runs git and
    reads one file, never a host command."""
    base = factory._base(worktree)
    if base is None:
        return [], None
    rel = factory.SDLC_CONFIG.as_posix()
    path = worktree / factory.SDLC_CONFIG
    try:
        mine = path.read_text(encoding="utf-8") if path.is_file() else ""
    except (OSError, UnicodeDecodeError):
        return [], "the change"
    fork = factory._git(worktree, "merge-base", base, "HEAD")
    tip = None if fork else (factory._git(worktree, "show", f"{base}:{rel}") or "")
    at_fork = (factory._git(worktree, "show", f"{fork}:{rel}") or "") if fork else tip
    if mine.strip() == at_fork.strip():
        return [], None
    if tip is None:
        tip = factory._git(worktree, "show", f"{base}:{rel}") or ""
    parsed = []
    for where, text in (("the fork", at_fork), (base, tip), ("the change", mine)):
        try:
            parsed.append(tomllib.loads(text))
        except tomllib.TOMLDecodeError:
            return [], where
    then, now, lands = parsed
    named = []
    for section, key in CLOSE_KEYS:
        was, held, value = (_close_value(d, section, key) for d in (then, now, lands))
        if value not in (was, held):
            named.append({"key": f"{section}.{key}", "base": held, "lands": value})
    return named, None


# A hold autopilot wrote in the change's `runs/autopilot.md` (`autopilot.hold()`, 265): `- <stamp>
# held: <why>`. A held change is handed back at `stage: test` for the person, so its landing asks.
AUTOPILOT_HELD_RE = re.compile(r"^- \S+ held: (.+?)\s*$", re.M)


def autopilot_holds(folder: Path) -> list[str]:
    """Why autopilot held change `folder`, each hold its record holds, oldest first."""
    try:
        text = (folder / "runs" / "autopilot.md").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    return AUTOPILOT_HELD_RE.findall(text)


# The host's landing probe (365): the base branch's `[land] probe`, run by `land-check` for each
# change from a fresh checkout of the base branch, read-only and offline by the host's contract,
# as `sdlc.py` runs `[cases] scope` (325). Its answer is its last non-empty stdout line on exit 0.
PROBE_TIMEOUT = 60
PROBE_RE = re.compile(r"^SDLC-PROBE: (pass|refuse: (.*\S))\s*$")
PROBE_LINES = "SDLC-PROBE: pass or SDLC-PROBE: refuse: <reason>"
NO_PROBE_CHECKOUT = "the base branch's [land] probe names no {checkout}"
# How long a timed-out probe's output is waited for once its process group is killed: a copy of
# `sdlc.py`'s, pinned by a test with the functions below.
CASE_KILL_GRACE = 2


def _fill(command: str, **values: str) -> str:
    """A host's `[cases]` command with each `{name}` filled in, quoted for `sh`. A copy of
    `sdlc.py`'s, pinned by a test: never `factory._fill()`, which doesn't quote."""
    for name, value in values.items():
        command = command.replace("{" + name + "}", shlex.quote(value))
    return command


def _git_env(root: Path, env: dict[str, str], *args: str) -> str | None:
    """`_git()` with `env` over `git_env()`'s, for `_base_tree()`'s own index. A copy of
    `sdlc.py`'s, pinned by a test."""
    try:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
            env=factory.git_env(env),
        )  # fmt: skip
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return out.stdout.strip()


def _remove_workspace(ws: Path) -> bool:
    """Remove a folder made writable first, never through a link. A copy of `sdlc.py`'s, pinned
    by a test. False when it stays."""
    try:
        os.chmod(ws, 0o700)
        for top, dirs, _ in os.walk(ws):
            for d in dirs:
                if not os.path.islink(os.path.join(top, d)):
                    os.chmod(os.path.join(top, d), 0o700)
        shutil.rmtree(ws)
    except OSError:
        return False
    return not ws.exists()


@contextmanager
def _base_tree(home: Path, commit: str) -> Iterator[Path | None]:
    """A fresh checkout of `commit`'s tracked files under the system temp dir, from a throwaway
    index, LFS unfetched, removed when the block ends: nothing written into a checkout, an index
    or the worktree list. A copy of `sdlc.py`'s, pinned by a test. None when git couldn't."""
    tmp = Path(tempfile.mkdtemp(prefix="sdlc-cases-"))
    try:
        tree = tmp / "tree"
        tree.mkdir()
        env = {"GIT_INDEX_FILE": str(tmp / "index"), "GIT_LFS_SKIP_SMUDGE": "1"}
        made = _git_env(home, env, "read-tree", commit) is not None and _git_env(
            home, env, "checkout-index", "-a", f"--prefix={tree.as_posix()}/"
        ) is not None  # fmt: skip
        yield tree if made else None
    finally:
        _remove_workspace(tmp)


def _their_words(line: str) -> str:
    """A host command's own last line, cut to 200 characters and quoted, so none poses as the
    plugin's words in a question. A copy of `sdlc.py`'s, pinned by a test."""
    return json.dumps(line.strip()[:200], ensure_ascii=False)


def _kill_group(proc: subprocess.Popen) -> tuple | None:
    """End a timed-out probe and everything it started: its process group, by `killpg` on POSIX,
    by `taskkill /T` on Windows, then a bounded wait for its output. A copy of `sdlc.py`'s, pinned
    by a test."""
    if os.name == "nt":
        with suppress(OSError, subprocess.SubprocessError):
            subprocess.run(
                ["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True,
                encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                timeout=CASE_KILL_GRACE,
            )  # fmt: skip
    else:
        import signal

        with suppress(OSError):
            os.killpg(proc.pid, signal.SIGKILL)
    with suppress(OSError):
        proc.kill()
    try:
        return proc.communicate(timeout=CASE_KILL_GRACE)
    except subprocess.TimeoutExpired:
        if os.name == "nt":
            return None
        for pipe in (proc.stdout, proc.stderr):
            if pipe is not None:
                with suppress(OSError):
                    pipe.close()
    return None


def probe_answer(code: int, stdout: str, stderr: str) -> tuple[str, str] | None:
    """What a probe that ran says (365 R5, R6): None for `SDLC-PROBE: pass`, `("refused", <the
    reason, quoted>)` for `SDLC-PROBE: refuse: <reason>`, each read only on exit 0 from the last
    non-empty stdout line; anything else `("unread", <why>)`, never a pass."""
    if code != 0:
        said = ((stderr or "").strip() or (stdout or "").strip()).splitlines()
        return "unread", f"exit {code}" + (
            f", the probe said: {_their_words(said[-1])}" if said else ""
        )
    lines = [ln for ln in (stdout or "").splitlines() if ln.strip()]
    if not lines:
        return "unread", "printed nothing"
    m = PROBE_RE.match(lines[-1])
    if m is None:
        return "unread", f"its last line isn't {PROBE_LINES}: {_their_words(lines[-1])}"
    return None if m.group(1) == "pass" else ("refused", _their_words(m.group(2)))


def run_probe(worktree: Path, command: str) -> tuple[str, str] | None:
    """Run the base branch's `[land] probe` once for the change in `worktree` (365 R3–R6, R11):
    from a fresh checkout of the base branch's tip (`_base_tree()`), the base branch the main
    checkout names, so a change can't edit or pick what answers for it, `{checkout}` the
    worktree and `{base}` the merge base, each quoted; in a process group of its own that a
    timeout kills whole after `PROBE_TIMEOUT`; with `child_env()`, an empty stdin and no machine
    slot. Its answer is `probe_answer()`'s; a probe
    that names no `{checkout}` (nothing runs), no merge base, or no tree is unread."""
    if "{checkout}" not in command:
        return "unread", NO_PROBE_CHECKOUT
    # The base branch as the main checkout names it, never the change's own config, which could
    # name a branch holding the change's own script (round 1, C1).
    home = factory.main_checkout(worktree)
    base = factory._base(home)
    fork = factory._git(worktree, "merge-base", f"refs/heads/{base}", "HEAD") if base else None
    if fork is None:
        return "unread", f"no merge base with {base!r}" if base else "no base branch"
    commit = factory._git(home, "rev-parse", "--verify", "-q", f"refs/heads/{base}^{{commit}}")
    if commit is None:
        return "unread", f"{base!r} isn't a commit"
    group = (
        {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)}
        if os.name == "nt"
        else {"start_new_session": True}
    )
    argv = _fill(command, base=fork, checkout=worktree.resolve().as_posix())
    with _base_tree(home, commit) as tree:
        if tree is None:
            return "unread", f"couldn't check out the base branch at {commit[:12]}"
        # The probe is a host's command, given the change's checkout: the memo is emptied as it
        # starts and again once it has ended, however it ended (385 R2).
        factory._git_forget()
        try:
            proc = subprocess.Popen(
                factory._sh(argv), cwd=tree, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, encoding="utf-8", errors="replace",
                env=factory.child_env(), **group,
            )  # fmt: skip
        except OSError as e:
            return "unread", f"didn't run: {e}"
        try:
            stdout, stderr = proc.communicate(timeout=PROBE_TIMEOUT)
        except subprocess.TimeoutExpired:
            _kill_group(proc)
            return "unread", f"timed out after {PROBE_TIMEOUT}s"
        except BaseException:
            # In a session of its own, a Ctrl-C never reaches the probe: end it here, before
            # `_base_tree()` removes its working directory.
            _kill_group(proc)
            raise
        finally:
            factory._git_forget()
    return probe_answer(proc.returncode, stdout, stderr)


def unbuilt_signals(root: Path, folder: Path) -> list[str]:
    """What the build doesn't follow yet, each an `unbuilt` signal (456 R7), so a batch holding
    one never passes itself: the answers `unbuilt_answers()` returns; the newest landing round's
    kept lines (`kept_at_landing()`) while no patch round opened since names that round; a fix
    carried from an earlier landing (`carried_fix()`) while no done patch round names it as its
    direction; and a newest patch round that stopped. Each names the patch round as the way on."""
    build = f"/sdlc-factory:build {folder.name.split('-', 1)[0]}"
    out = []
    if found := factory.unbuilt_answers(root, folder):
        ids = ", ".join(u["id"] for u in found)
        out.append(f"answers the build doesn't follow: {ids}: {build} builds them")
    asks = factory.patch_asks(root, folder)
    if kept := kept_at_landing(folder):
        named = {k["round"] for ask in asks.values() for k in ask["kept"]}
        if f"land-{kept['round']}" not in named:
            out.append(f"the landing review kept {len(kept['lines'])} change(s) in "
                       f"land-{kept['round']}: {build} builds them")  # fmt: skip
    if carried := carried_fix(root, folder):
        done = [
            k for k in asks if factory.vouched(root, folder, factory.patch_path(folder, k, "done"))
        ]
        if not any(carried["ask"] in asks[k]["directions"] for k in done):
            out.append(f"a fix asked at an earlier landing is carried, {carried['ask']}: {build} "
                       "builds it")  # fmt: skip
    state = factory.patch_state(root, folder)
    if state and state["state"] == "stopped":
        out.append(f"patch round {state['round']} stopped: {state['why']}: {build} again")
    return out


def land_signals(
    folder: Path,
    worktree: Path,
    decision: str,
    cfg: dict,
    pre: dict | None = None,
    unreviewed: list[str] | None = (),
    kinds: list[str] | None = None,
    behind: tuple[int, list[str]] | None = None,
    probe: bool = True,
    named: list[dict] | None = None,
) -> tuple[list, list]:
    """Why change `folder` needs the person at the batch's gate (`signals`), and why it can't land
    in a batch at all, only by hand (`excluded`): what `sdlc.py preflight` reads of its risk, its
    notes, its checks, its skills' cases and its issues, and what the run left in its folder,
    a resolved conflict no reviewer has seen among it (`resolution_signals()`), its acceptance
    checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3),
    each hold autopilot recorded on it (`autopilot_holds()`), and a red CI on
    the base branch's tip (preflight's `ci`), and what the build doesn't follow yet
    (`unbuilt_signals()`, 456 R7). The exclusions
    are an irreversible path the approver proposed no way back for, and a bug it proposed that
    `bad_bugs()` refuses.
    A nit to file is a signal, so no agent's nit is filed without the person's yes. `unreviewed` is
    `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    the same order (216 R25). `behind` is how far the change's branch is behind the base branch
    and the paths both changed since they parted (`_behind_base()`), a signal at `[land] behind`
    commits or more (289 R1), never an exclusion: `train --begin` brings such a change up to date
    before its first stack (`_bring_up_behind()`, 415). With `probe`, the base branch's
    `[land] probe` runs once for the change when set (`run_probe()`, 365 R7): a refusal, or an
    answer it couldn't read, is a signal, never an exclusion (R8). The close keys the change's own
    config sets (`close_keys_set()`, 452 R1) are one `commands` signal, a config that won't parse
    one too (R3); `named`, when given, gets each key the reader named, as `kinds` gets kinds."""
    signals, excluded = [], []
    kinds = [] if kinds is None else kinds

    def add(kind: str, *texts: str) -> None:
        signals.extend(texts)
        kinds.extend([kind] * len(texts))

    if pre is None:
        pre, out = _preflight(folder, worktree)
        if pre is None:
            add("unread", f"preflight couldn't be read: {out.strip()[-300:]}")
            return signals, []
    risk = pre.get("risk") or {}
    if risk.get("sensitive"):
        add("sensitive", f"touches sensitive paths: {', '.join(risk['sensitive'][:5])}")
    if risk.get("irreversible"):
        add("irreversible", f"touches irreversible paths: {', '.join(risk['irreversible'][:5])}")
        recover = read_proposals(folder)[1]
        missing = unrecovered(risk["irreversible"], recover)
        unread = recover_unread(folder)
        excluded += [
            f"decision.md's `{line}` doesn't read as `- RECOVER: <path or glob>: <the way back>`, "
            "its steps indented under it: ship it by hand"
            for line in unread
        ]
        quoted = covering_none(risk["irreversible"], recover)
        if missing and quoted:
            excluded.append(
                "decision.md's "
                + ", ".join(f"`- RECOVER: {s}:`" for s in quoted)
                + f" covers none of the irreversible paths, leaving {len(missing)} with no How to "
                f"recover: {', '.join(missing)}: ship it by hand"
            )
        elif missing:
            excluded.append(
                f"decision.md proposes no How to recover for {', '.join(missing)}: ship it by hand"
            )
    parts = land_parts(folder, pre, worktree, cfg)
    undone = parts["undone"]
    if any("bug" in u for u in undone):
        words, said = severity_words(worktree)
        if words is None:
            excluded.append(f"sdlc.py bugs couldn't be read: {said.strip()[-300:]}")
        else:
            excluded += [f"{why}: ship it by hand" for why in bad_bugs(undone, words)]
    # Preflight reads the branch's own intent; the ledger's record of it can't be edited out (219).
    if (pre.get("closes") or {}).get("closes") or factory.intent_closes(folder):
        add("issue", "came from a public issue (closes:)")
    ci = pre.get("ci") or {}
    if ci.get("state") == "red":
        said = f"CI on {ci.get('branch')} is red at {(ci.get('sha') or '')[:7]}"
        add("ci", said + (f": {ci['url']}" if ci.get("url") else ""))
    bound = cfg["land"].get("behind", factory.DEFAULTS["land"]["behind"])
    if behind and behind[0] >= bound:
        count, shared = behind
        both = f"; both changed {', '.join(shared[:5])}" if shared else ""
        add("behind", f"{count} commits behind {factory._base(worktree) or 'the base branch'}"
            f"{both}: {BEHIND_SAID}")  # fmt: skip
    impact = read_impact(folder)
    if impact is None:
        add("impact", "decision.md proposes no `- IMPACT:`")
    elif impact == "major":
        add("impact", "impact: major")
    if decision == "ESCALATE":
        add("escalated", "the approver escalated")
    ledger = factory.read_ledger(folder)
    if [d for d in ledger if d["open"] and d["kind"] != "finding"]:
        add("open", "decisions still open or assumed in decisions.md")
    # A finding is no decision (378 R7), but one no person has read still makes the landing ask.
    if unread := [d["id"] for d in ledger if d["open"] and d["kind"] == "finding"]:
        add("finding", *(f"a finding no person has read: {i}" for i in unread))
    assumed = [d["id"] for d in ledger if d["open"] and d["kind"] == "default"]
    if assumed:
        add("assumed", f"assumed decisions to confirm: {', '.join(assumed)}")
    if settled := [d["id"] for d in ledger if d["settled"]]:
        add("settled", f"defaults settled by the approver: {', '.join(settled)}")
    add("resolved", *resolution_signals(worktree, folder, cfg))
    # What the build doesn't follow yet, which a patch round builds before the landing (456 R7).
    add("unbuilt", *unbuilt_signals(worktree, folder))
    if unreviewed is None:
        add("unreviewed", UNREVIEWED_UNKNOWN)
    elif unreviewed:
        add("unreviewed", f"changed since its last review: {', '.join(unreviewed)}")
    if not cfg["land"]["auto"]:
        add("auto_off", "land.auto is off on the base branch")
    if n := len((pre.get("undone") or {}).get("items") or []):
        add("undone", f"undone notes to dispose of: {n}")
    # Checks that passed on the build as it stands are no signal (308 D3): the train still runs
    # them again as stacked.
    if n := sum(not c["passed"] for c in parts["checks"]):
        add("checks", f"acceptance checks to run: {n}")
    if n := len(parts["person"]):
        add("person", f"person's steps to run or confirm: {n}")
    # The approver's notes, which only the person's yes records as seen (465 R3): a batch holding
    # one never passes itself.
    if n := len(parts.get("shown") or []):
        add("shown", f"notes to see at landing: {n}")
    if _cases_due(pre):
        n = len(pre["cases"].get("scope") or [])
        said = (f"skills' cases' scope unread: {pre['cases']['unread']}"
                if pre["cases"].get("unread") else f"skills' cases in scope: {n}")  # fmt: skip
        add("cases", said, *_cases_signals(parts["cases"]))
    if probe and (command := cfg["land"].get("probe")) and (got := run_probe(worktree, command)):
        state, said = got
        add("probe", f"the host's probe refuses it: {said}" if state == "refused"
            else f"the host's probe didn't read: {said}")  # fmt: skip
    # Every change's deploy, which `sdlc.py close` runs after its close (448 R12): a signal, so a
    # batch that deploys never passes itself.
    if deploy := base_deploy(worktree):
        add("deploy", f"its deploy runs after its close: {_deploy_for(deploy, folder.name)}")
    # What its own config sets for a close to run (452 R1, R3): a signal, never an exclusion, so a
    # batch that changes what a later close runs never passes itself.
    keys, unparsed = close_keys_set(worktree)
    if named is not None:
        named.extend(keys)
    if keys:
        add("commands", CLOSE_SAID + "; ".join(f"{k['key']}: {k['base']} → {k['lands']}"
                                               for k in keys))  # fmt: skip
    elif unparsed:
        add("commands", f"{CLOSE_SAID}{factory.SDLC_CONFIG.as_posix()} doesn't parse at "
            f"{unparsed}: what its closes run can't be read")  # fmt: skip
    if n := len(parts["nits"]):
        past = sum(i["reason"] == factory.CAP_REASON for i in nit_findings(worktree, folder, cfg))
        add(
            "nits",
            f"nits to file: {n}" + (f", {past} past the cap of {factory.NIT_CAP}" if past else ""),
        )
    add("held", *[f"autopilot held it: {why}" for why in autopilot_holds(folder)])
    return signals, excluded


def _run_in(cases: dict) -> str:
    """`, run in <folder>` for a change's cases with a run, else nothing."""
    return f", run in {cases['run']}" if cases.get("run") else ""


def _cases_signals(cases: dict) -> list[str]:
    """What a change's note says its skills' cases did that only the person accepts: cases that
    failed (with their graders, and the run), hit the environment, a host's run that was
    inconclusive, or were skipped."""
    out = []
    if cases.get("failed"):
        each = [f["case"] + (f" ({', '.join(f['graders'])})" if f["graders"] else "")
                for f in cases["failed"]]  # fmt: skip
        where = f", trace in {cases['run']}" if cases.get("run") else ""
        out.append(f"skills' cases failed: {', '.join(each)}{where}")
    if cases.get("environment"):
        out.append(f"skills' cases hit the environment: {', '.join(cases['environment'])}")
    if cases.get("inconclusive"):
        out.append(f"skills' cases inconclusive: no case failed{_run_in(cases)}")
    if cases.get("skipped"):
        out.append(f"skills' cases skipped: {cases['skipped']}")
    return out


def _deploy_for(command: str, change: str) -> str:
    """A base command (its deploy or cleanup) as close runs it for `change`: `{id}` its number."""
    return command.replace("{id}", change.split("-")[0])


def land_question(
    batch: list[dict],
    base: str,
    moves: int | None = None,
    gated: bool = True,
    deploy: str | None = None,
    cleanup: str | None = None,
) -> str:
    """The batch's question, worded here so the skill never words its own: each change shipped
    with its approver's impact or the one the person gives; a clause for the checks
    (passed as shown, and run again as stacked, when every change with checks has them `passed`,
    308 R11; else run as shown, and again as stacked), the person's steps (run or confirmed by
    the person), the cases, the base branch's build at the tip (a change
    whose `build` is true, `build_due()`), for failed, inconclusive or skipped cases approved as
    shown, for a host probe's refusal or unread answer approved as shown (365 R9), for the
    dispositions and confirmations, for the agents' nits to file, for the looks filed and the
    approver's notes seen (465 R3, R7), for the agents' findings read (479 R6), for a far-behind
    change brought up to date before its first stack (`behind`, 415), and for `How to recover:`,
    each only when
    some change in the batch has one, and the cases' total ceiling, the sum of each change's own
    cap (313 R16); what the train does (stacked in this order, gated once at the
    tip, a change alone on the base reusing its round gate as `reusable_gate()` allows
    (`REUSE_SAID`, 484 R9), a red tip bisected and the change at fault left out, a conflict
    resolved by one landing
    agent and reviewed again, closed in order); the most times it follows `base` moving
    (`land.moves`, the default's when none is given), a move of the register alone aside (270);
    and its four answers, `yes, with a change` (a fix, another impact, or both, 275 R2) among
    them. Without `gated` (a base branch naming no `[commands] check`), it says the tip is
    not gated, and why, in place of the gate's clause (217 R7). With `deploy` (the base branch's
    `land_deploy`, `base_deploy()`), a clause names each change's deploy, run by its close (448
    R12); with `cleanup` (the base's `close_cleanup` while close runs it, `base_cleanup()`), one
    names its cleanup, and when a change's own config sets a close key (`commands`), one says the
    yes covers it taking effect (452 R6, R8)."""
    if moves is None:
        moves = factory.DEFAULTS["land"]["moves"]
    n = len(batch)
    names = ", ".join(c["change"] for c in batch)
    parts = ["each shipped with its approver's impact as shown, or the one you give"]
    caps = [c["cases"]["cap_usd"] for c in batch if c["cases"]]
    ceiling = sum(cap for cap in caps if cap is not None)
    # An unread scope's cap is unknown (313 F6): the total says it doesn't cover it.
    unknown = ", not counting an unread scope's unknown cap" if None in caps else ""
    checked = [c for c in batch if c["checks"]]
    if checked and all(k.get("passed") for c in checked for k in c["checks"]):
        # Passed before the landing (308 R11), and run again as stacked by the loop itself.
        parts.append("its acceptance checks passed as shown, and run again as stacked")
    elif checked:
        # Again as stacked, by the loop itself while `checks.md` is the file this yes covers.
        parts.append("its acceptance checks run as shown, and again as stacked")
    if any(c.get("person") for c in batch):
        parts.append("its person's steps run or confirmed by you as shown")
    if any(c["cases"] for c in batch):
        parts.append(f"its skills' cases run as shown (at most ${_usd(ceiling)}{unknown})")
    if any(c.get("build") for c in batch):
        parts.append("its slow gate run once at the tip")
    if any((c["cases"] or {}).get(k) for c in batch for k in ("failed", "inconclusive", "skipped")):
        inconclusive = any((c["cases"] or {}).get("inconclusive") for c in batch)
        parts.append(f"its failed{', inconclusive' if inconclusive else ''} or skipped skills' "
                     "cases approved as shown")  # fmt: skip
    if any(c.get("probe") for c in batch):
        parts.append("its host probe's refusals approved as shown")
    undone = any(c["undone"] for c in batch)
    assumed = any(c["assumed"] for c in batch)
    filed = [kind for kind in ("bug", "nit")
             if any(kind in u for c in batch for u in c["undone"])]  # fmt: skip
    notes = (
        "its undone notes carried, filed as bugs or nits, or dropped" if len(filed) == 2
        else f"its undone notes carried, filed as {filed[0]}s or dropped" if filed
        else "its undone notes carried or dropped"
    )  # fmt: skip
    if undone and assumed:
        parts.append(f"{notes} and its assumed decisions confirmed as shown")
    elif undone:
        parts.append(f"{notes} as shown")
    elif assumed:
        parts.append("its assumed decisions confirmed as shown")
    if any(c.get("nits") for c in batch):
        parts.append("its agents' nits filed as shown")
    if any(c.get("filed") for c in batch):
        parts.append("its looks filed as shown")
    if any(c.get("shown") for c in batch):
        parts.append("its approver's notes seen as shown")
    if any(c.get("findings") for c in batch):
        parts.append("its agents' findings read as shown")
    if any(c.get("behind") for c in batch):
        parts.append(f"its far-behind changes {BEHIND_SAID.replace('the base', base, 1)}")
    if any(c["recover"] for c in batch):
        parts.append("with how to recover shown")
    if deploy:
        parts.append(f"each change's deploy ({deploy}) run from the main checkout after its "
                     "close, in order, stopping at the first deploy that stops")  # fmt: skip
    if cleanup:
        parts.append(f"each change's cleanup ({cleanup}) run from the main checkout as its "
                     "close's last step")  # fmt: skip
    if any(c.get("commands") for c in batch):
        parts.append("what its changes set for a close to run taking effect as shown")
    resolved = "a conflict resolved by one landing agent and reviewed again"
    gate = (
        f"gated once at the tip ({REUSE_SAID}; a red tip bisected, the change at fault left out "
        f"with why and the rest landed; {resolved})"
        if gated
        else f"not gated, since {base} names no [commands] check ({resolved})"
    )
    return (
        f"Land {n} change{'s' if n != 1 else ''} in this order, {names}, {', '.join(parts)}, "
        f"committed, stacked in this order on {base}, {gate}, "
        f"brought up to date as often as {base} moves while "
        f"landing, up to {moves} times (a move that touches only the register rebased as each "
        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
        "says? "
        "(yes / yes, with a change / leave one out / no)"
    )


def land_short(batch: list[dict], base: str, gated: bool = True) -> tuple[str, list[str]]:
    """The batch's short form (499 R4), from the batch `land_question()` reads: the opening line
    naming each change in order, then a `⚠ ` line for each change's signals, joined by `; ` and
    led by its name, `not gated` and why without a `[commands] check`, and the skills' cases'
    total ceiling when any change has cases."""
    n = len(batch)
    names = ", ".join(c["change"] for c in batch)
    gate = "gated once at the tip, " if gated else ""
    opening = (
        f"Yes lands {n} change{'s' if n != 1 else ''} in this order, {names}: each committed, "
        f"stacked on {base}, {gate}and closed in order."
    )
    eye = [f"{c['change']}: {'; '.join(c['signals'])}." for c in batch if c["signals"]]
    if not gated:
        eye.append(f"Not gated, since {base} names no [commands] check.")
    if caps := [c["cases"].get("cap_usd") for c in batch if c["cases"]]:
        ceiling = sum(cap for cap in caps if cap is not None)
        unknown = ", not counting an unread scope's unknown cap" if None in caps else ""
        eye.append(f"A paid run: the skills' cases run, at most ${_usd(ceiling)}{unknown}.")
    return opening, eye


def _behind_base(worktree: Path, base: str) -> tuple[int, list[str]]:
    """How many commits the base branch has that the change's branch lacks, and the paths both
    the change (`factory._changed_paths()`) and the base changed since their merge base, each
    read with `-z` and compared as POSIX paths (289 R1). (0, []) when git can't tell."""
    branch = factory.current_branch(worktree)
    count = factory._git(worktree, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{base}")
    if not (count and count.isdigit()):
        return 0, []
    fork = factory._git(worktree, "merge-base", f"refs/heads/{base}", "HEAD")
    moved = _z_listing(worktree, "diff", "--name-only", "--no-renames", "-z", fork,
                       f"refs/heads/{base}") if fork else None  # fmt: skip
    mine = set(factory._changed_paths(worktree, base))
    return int(count), [p for p in moved or [] if p in mine]


def cmd_land_check(root: Path, idents: list[str]) -> int:
    """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
    with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
    whether
    it calls for the base branch's build (`build`, `build_due()`), its host probe's signal
    (`probe`, only when it has one, 365 R2) and why any is left out, the
    question to ask (`land_question()`), the text the dialog shows beside it
    (`land_shown()`), and `clear`: true when no change in it has a signal, so
    the gate passes itself. Read-only."""
    cfg, warnings = factory.load_config(root)
    picked = [
        r
        for r in factory.parking.ready(root)
        if not idents or any(factory.names_change(r["change"], i) for i in idents)
    ]
    batch, left_out, over = [], [], []
    for r in picked:
        worktree = Path(r["worktree"])
        folder = worktree / factory.work_rel(worktree) / r["change"]
        pre, said = _preflight(folder, worktree)
        unreviewed = _unreviewed_at_test(worktree, folder, cfg)
        base = factory._base(worktree)
        kinds: list[str] = []
        named: list[dict] = []
        signals, excluded = land_signals(
            folder,
            worktree,
            r["decision"],
            cfg,
            pre or {},
            unreviewed=unreviewed,
            kinds=kinds,
            behind=_behind_base(worktree, base) if base else None,
            named=named,
        )
        if pre is None:
            signals = [f"preflight couldn't be read: {said.strip()[-300:]}"]
            kinds = ["unread"]
        entry = {
            "change": r["change"], "worktree": r["worktree"], "decision": r["decision"],
            "impact": read_impact(folder), "signals": signals, "signal_kinds": kinds,
            "overlaps": r["overlaps"],
            "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
            "build": bool(base) and build_due(worktree, base),
        }  # fmt: skip
        # Only a change with a probe signal carries the key, so an unset probe changes nothing
        # (365 R2).
        if "probe" in kinds:
            entry["probe"] = signals[kinds.index("probe")]
        # Only a change `train --begin` brings up to date carries the key (415).
        if "behind" in kinds:
            entry["behind"] = True
        # Only with the base branch's `land_deploy` set (448 R12): the command its close runs.
        if "deploy" in kinds:
            entry["deploy"] = _deploy_for(base_deploy(worktree), r["change"])
        # Only a change whose own config sets what a close runs (452 R6): each key, as read once.
        if "commands" in kinds:
            entry["commands"] = named
        # Only with the base branch's cleanup on (452 R8): the command its close runs last.
        if cleanup := base_cleanup(worktree):
            entry["cleanup"] = _deploy_for(cleanup, r["change"])
        if excluded:
            left_out.append({**entry, "excluded": excluded})
        elif len(batch) >= cfg["land"]["batch"]:
            over.append(r["change"])
        else:
            batch.append(entry)
    clear = bool(batch) and not any(c["signals"] for c in batch)
    trunk = factory._base(root)
    base = trunk or "the base branch"
    gated = bool(trunk) and factory._base_check(root, trunk) is not None
    deploy, cleanup = base_deploy(root), base_cleanup(root)
    # The question in its two texts (499 R1): the short form and the details, from one batch.
    asked = {"question": None, "details": None, "typed": None}
    if batch:
        long = land_question(batch, base, cfg["land"]["moves"], gated, deploy, cleanup)
        asked = factory.ask_fields(long, *land_short(batch, base, gated))
    return factory.emit({
        "batch": batch, "excluded": left_out, "over_limit": over, "clear": clear,
        **asked, "shown": land_shown(batch) if batch else None,
        "auto": cfg["land"]["auto"], "limit": cfg["land"]["batch"],
        "warnings": warnings,
    })  # fmt: skip


# What a landing files and retires, held in the change's folder until `sdlc.py close` lands it
# in the `Close` commit: copies of `sdlc.py`'s `ENTRIES` and `RETIRE_LINE_RE`, pinned by tests.
ENTRIES = "entries.md"


RETIRE_RE = re.compile(r"^Retire (\d{4}-\d{2}-\d{2}-\d+):\s*(.*)$")


def held_text(folder: Path) -> str:
    """The change's `entries.md`, or the title it starts from: `# NNN-slug — entries`."""
    path = folder / ENTRIES
    return path.read_text(encoding="utf-8") if path.is_file() else f"# {folder.name} — entries\n"


def retired_ids(folder: Path) -> list[str]:
    """The nits the change's `entries.md` retires: each `Retire <id>:` line before its first
    entry."""
    found = []
    for line in held_text(folder).splitlines():
        if line.startswith("## "):
            break
        if m := RETIRE_RE.match(line.strip()):
            found.append(m.group(1))
    return found


def retire_nits(folder: Path, ids: list[str]) -> None:
    """A `Retire <id>: taken in by <change>` line in the change's `entries.md` for each nit `ids`
    names that it doesn't retire yet, after its title and any earlier ones, before its first
    entry: close deletes each from the register in the `Close` commit, as it does for
    `/sdlc:ship`. The branch's register is never edited."""
    new = [i for i in dict.fromkeys(ids) if i not in retired_ids(folder)]
    if not new:
        return
    lines = held_text(folder).splitlines()
    at = next((n for n, line in enumerate(lines) if line.startswith("## ")), len(lines))
    while at > 1 and not lines[at - 1].strip():
        at -= 1
    retire = [f"Retire {i}: taken in by {folder.name}" for i in new]
    gap = [""] if at > 0 and not RETIRE_RE.match(lines[at - 1].strip()) else []
    rest = lines[at:]
    while rest and not rest[0].strip():
        rest.pop(0)
    out = lines[:at] + gap + retire + ([""] + rest if rest else [])
    (folder / ENTRIES).write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


def drop_entries(root: Path, ids: list[str]) -> list[str]:
    """Delete each entry `ids` names, by id alone, from the checkout's register, its heading up to
    the next heading outside a fence, every other line left byte for byte. The ids it deleted, in
    the register's order."""
    register = root / factory.INBOX
    if not register.is_file():
        return []
    kept, gone, dropping, fenced = [], [], False, False
    for line in register.read_text(encoding="utf-8").splitlines(keepends=True):
        if factory.FENCE_RE.match(line):
            fenced = not fenced
        elif not fenced and factory.ENTRY_END_RE.match(line):
            m = factory.ENTRY_RE.match(line)
            dropping = bool(m and m.group(1) in ids)
            if dropping:
                gone.append(m.group(1))
        if not dropping:
            kept.append(line)
    if gone:
        register.write_text("".join(kept), encoding="utf-8", newline="\n")
    return gone


# The programs a changed acceptance check may run unattended (185 R5), each read-only as called:
# `git` only with `READ_ONLY_GIT`'s subcommands as its very next word, never with an option that
# writes a file or runs a program (`READ_ONLY_GIT_REFUSED`). Everything else stops the train.
READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
                                "false", "git"})  # fmt: skip
READ_ONLY_GIT = frozenset({"log", "show", "diff"})
READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
# grep's flags that follow a symlink while recursing (GNU `-R`, BSD `-S` and `-O`, ugrep `-R` and
# `-S`), which the path rule can't see: a link inside the checkout read through to a file outside.
GREP_FOLLOWS = frozenset("RSO")
# The greps the flag rules below bind: `ugrep` named as itself is one, its `-O` read as ugrep's
# extension filter (`UGREP_EXTENSION`), not BSD's follow, since its command word proves the binary
# with nothing run (320). `ug` is not on the list: it loads a `.ugrep` config, which may run a
# program. Any other grep, ugrep under the name `grep` included, keeps every flag refused.
GREPS = frozenset({"grep", "ugrep"})
UGREP_EXTENSION = frozenset("O")
# GNU grep takes any unambiguous prefix of a long option, so every name with three or more
# characters after its `--` (`GREP_FOLLOWS_MIN`) that begins one of these is refused (`--der` on,
# ugrep's own `--dereference` among them), with `=value` or not.
GREP_FOLLOWS_LONG = ("--dereference-recursive", "--dereference-files")
GREP_FOLLOWS_MIN = 3
# ugrep's `-d`/`--directories` action that follows links: refused wherever a word holds it, as
# the option's value or the word after `-d`, a pattern of that text included.
GREP_FOLLOWS_ACTION = "dereference-recurse"
# ugrep's options that run a program (`--filter`, `--pager`, `--view`), write a file
# (`--save-config`), read options from one, which may sit outside the checkout (`--config`,
# `---FILE`), or read the names of the files to search from a file or stdin (`--from`), names
# the path rule never sees (320). ugrep takes no prefix of a long option, and GNU and BSD grep
# have none of these.
GREP_REFUSED_LONG = frozenset({"--filter", "--pager", "--view", "--save-config", "--config",
                               "--from"})  # fmt: skip
# Outside single quotes: a redirect, a substitution, an escape, a subshell or group.
READ_ONLY_REFUSED = frozenset(">`$\\(){}<")
GLOBS = frozenset("*?[")


def _simple_commands(text: str) -> tuple[list[str], str | None]:
    """`text` split into its simple commands on `&&`, `||`, `|`, `;` and newlines outside quotes,
    or why it can't be: a character `READ_ONLY_REFUSED` names outside single quotes, a lone `&`,
    an unquoted glob past a command's first character, or a quote left open."""
    parts, quote, i = [""], None, 0
    while i < len(text):
        ch = text[i]
        if quote == "'":
            quote = None if ch == "'" else quote
        elif ch in READ_ONLY_REFUSED or (ch == "&" and text[i : i + 2] != "&&"):
            return [], f"`{ch}` outside single quotes"
        elif quote == '"':
            quote = None if ch == '"' else quote
        elif ch in "'\"":
            quote = ch
        elif ch in "|;\n" or text[i : i + 2] == "&&":
            step = 2 if text[i : i + 2] in ("&&", "||") else 1
            parts.append("")
            i += step
            continue
        elif ch in GLOBS and parts[-1].strip():
            # Past a command's first character: `[ -f x ]` is the one first word that is one.
            return [], f"an unquoted `{ch}`, which the shell expands"
        parts[-1] += ch
        i += 1
    if quote:
        return [], "a quote left open"
    return parts, None


def _path_refusal(word: str, checkout: Path) -> str | None:
    """Why `word`, a command's argument, reaches outside `checkout`: absolute, `~`, a `..`
    component, or an existing path that resolves outside it (a symlink out). None when it
    doesn't."""
    if word.startswith(("/", "~")) or re.match(r"^[A-Za-z]:[/\\]", word):
        return f"`{word}` names a path outside the checkout"
    if ".." in re.split(r"[/\\]", word):
        return f"`{word}` has a `..` component"
    path = checkout / word
    if os.path.lexists(path):
        try:
            path.resolve().relative_to(checkout.resolve())
        except (ValueError, OSError):
            return f"`{word}` resolves outside the checkout"
    return None


def read_only_command(text: str, checkout: Path) -> str | None:
    """Why the shell command `text`, a changed acceptance check, isn't on the read-only list
    (185 R5), or None when it is: every simple command in it (`_simple_commands()`) starts with
    one of `READ_ONLY_PROGRAMS`, named bare, with no `VAR=value` before it; `git` takes one of
    `READ_ONLY_GIT` as its very next word and none of `READ_ONLY_GIT_REFUSED`; each of `GREPS`
    none of the flags that follow symlinks as it recurses (`GREP_FOLLOWS`, but for `ugrep`'s
    `UGREP_EXTENSION`, any prefix of one of `GREP_FOLLOWS_LONG` grep would take for it, and
    `GREP_FOLLOWS_ACTION`) and none of ugrep's
    `GREP_REFUSED_LONG`, nor `---FILE`; and no word, nor an option's value (after `=`, or
    glued to a short option), is absolute, starts `~`, has a `..` component, or names an existing
    path that resolves outside `checkout`. That last rule sees only the paths the words name: a
    symlink out met by a program walking the tree itself is refused only by the grep flags above,
    grep being the one program on the list that can follow a link as it recurses. It never runs
    anything, and never judges intent: `cat .env` passes, which is why the approver reads it
    too."""
    parts, why = _simple_commands(text)
    if why:
        return why
    for part in parts:
        try:
            words = shlex.split(part, posix=True)
        except ValueError as e:
            return f"`{part.strip()}` can't be read: {e}"
        if not words:
            return "an empty command between separators"
        program = words[0]
        if program not in READ_ONLY_PROGRAMS:
            return f"`{program}` isn't a read-only program the list names"
        if program == "git" and (len(words) < 2 or words[1] not in READ_ONLY_GIT):
            said = " ".join(words[:2])
            return f"`{said}`: git runs unattended only as git log, git show or git diff"
        follows = GREP_FOLLOWS - (UGREP_EXTENSION if program == "ugrep" else frozenset())
        for word in words[1:]:
            if program == "git" and word.startswith(READ_ONLY_GIT_REFUSED):
                return f"`{word}` makes git write a file or run a program"
            short = word.startswith("-") and not word.startswith("--")
            name = word.partition("=")[0] if word.startswith("--") else ""
            prefix = len(name) - 2 >= GREP_FOLLOWS_MIN
            if program in GREPS and (
                (prefix and any(long.startswith(name) for long in GREP_FOLLOWS_LONG))
                or (short and follows & set(word[1:]))
                or (word.startswith("-") and GREP_FOLLOWS_ACTION in word)
                or word == GREP_FOLLOWS_ACTION
            ):
                return f"`{word}` makes grep follow symlinks, which can lead out of the checkout"
            if program in GREPS and (name in GREP_REFUSED_LONG or word.startswith("---")):
                return (
                    f"`{word}` makes grep (ugrep) run a program, write a file, or read options "
                    f"or file names from one"
                )
            values = [word]
            if word.startswith("-"):
                values = [word.partition("=")[2]] if "=" in word else []
                if not values and not word.startswith("--") and len(word) > 2:
                    values = [word[2:]]
            for value in values:
                if value and (why := _path_refusal(value, checkout)):
                    return why
    return None


def checks_sha(folder: Path) -> str | None:
    """The sha256 of change `folder`'s `checks.md` bytes, or None when it has none: what the
    person's yes covered, as `train --begin` records it, and what the approver judged."""
    path = folder / "checks.md"
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
    """Each acceptance check as `sdlc.py preflight` gives it (`acceptance()`, the parser `sdlc.py
    accept` runs them with), `name` and `command`; or why they can't be read."""
    pre, said = _preflight(folder, tree)
    if pre is None:
        return [], f"preflight couldn't be read: {said.strip()[-300:]}"
    part = pre.get("checks") or {}
    if part.get("problems"):
        return [], "; ".join(part["problems"])
    return [{"name": c["name"], "command": c["command"]} for c in part.get("checks") or []], None


# The approver's judgement of a changed `checks.md`, `build/land-<n>.checks.md`: the first line,
# which the script writes, is the hash of the file it judged; the reply under it opens with its
# answer (`factory.CHECKS_RE`).
JUDGED_RE = re.compile(r"^Judged: ([0-9a-f]{16})\s*$")


def read_checks_record(path: Path) -> dict | None:
    """The approver's judgement in `path`: `judged`, the hash it judged (None when the first line
    isn't one), `answer`, `HARMLESS` or `ESCALATE` when `opening()` reads it and every `CHECKS:`
    line agrees, else None, and `said`, the reply's words after its answer; None with no file."""
    if not path.is_file():
        return None
    lines = path.read_text(encoding="utf-8").splitlines()
    m = JUDGED_RE.match(lines[0]) if lines else None
    reply = lines[1:] if m else lines
    while reply and not reply[0].strip():
        reply = reply[1:]
    found = factory.opening(reply, factory.CHECKS_RE)
    answers = {a.group(1) for a in map(factory.CHECKS_RE.match, reply) if a}
    answer = found[1].group(1) if found and len(answers) == 1 else None
    rest = reply[found[0] + 1 :] if answer else reply
    said = " ".join(" ".join(rest).split())
    return {"judged": m.group(1) if m else None, "answer": answer, "said": said}


CHANGED = "checks.md changed since the yes"


def checks_clearance(tree: Path, folder: Path, mine: dict) -> dict:
    """Whether a train may run change `folder`'s acceptance checks as stacked without the person
    (185 R2–R8), from its entry `mine` in the train: `clear`, the `step` to name (`accept`, or
    `checks` for the approver's judgement), `why`, and what changed. Clear `as approved` when
    `checks.md` hashes to the `checks_sha` the yes covered (`train --begin`); otherwise the checks
    added or edited (`changed`: a name and command not among the approved) must each pass
    `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
    and the approver's judgement of the file as it stands (`read_checks_record()`, current when
    its `Judged:` hash is the file's) must open `CHECKS: HARMLESS`: missing or stale, `checks`;
    anything else, not clear, with its words. A state from before `checks_sha` approved
    nothing, so every check counts as changed. Removed checks run nothing; the approver is told."""
    sha = checks_sha(folder)
    approved = mine.get("checks") or []
    out = {"clear": False, "step": "accept", "why": "", "sha": sha, "approved": approved,
           "current": [], "changed": [], "removed": [], "off_list": []}  # fmt: skip
    if "checks_sha" in mine and sha == mine["checks_sha"]:
        return {**out, "clear": True, "why": "as approved"}
    if sha is None:
        # Removed since the yes: nothing runs (`land_verdict()` reads no file as a PASS), and
        # nothing is left for the approver to judge.
        return {**out, "why": f"{CHANGED}: checks.md is gone, so there is nothing to judge"}
    current, problem = _checks_now(folder, tree)
    if problem:
        return {**out, "why": f"{CHANGED}, and its checks can't be read: {problem}"}
    pairs = {(c["name"], c["command"]) for c in approved}
    now = {(c["name"], c["command"]) for c in current}
    out["current"] = current
    out["changed"] = [c for c in current if (c["name"], c["command"]) not in pairs]
    out["removed"] = [c for c in approved if (c["name"], c["command"]) not in now]
    for c in out["changed"]:
        if why := read_only_command(c["command"], tree):
            out["off_list"].append({**c, "why": why})
    if out["off_list"]:
        listed = "; ".join(f"{c['name']}: `{c['command']}` ({c['why']})" for c in out["off_list"])
        return {**out, "why": f"{CHANGED}, and a changed check isn't read-only: {listed}"}
    record = read_checks_record(factory.land_checks_path(folder, factory.land_round(folder) or 1))
    if record is None or record["judged"] != sha[:16]:
        return {**out, "step": "checks", "why": f"{CHANGED}: the approver judges what changed"}
    if record["answer"] == "HARMLESS":
        why = f"{CHANGED}: read-only by the list, and judged harmless by the approver"
        return {**out, "clear": True, "why": why}
    said = record["said"][:300] or "no reasons given"
    if record["answer"] is None:
        said = ("its reply holds no CHECKS: HARMLESS or CHECKS: ESCALATE the script reads "
                "(first, or the only answer it gives)")  # fmt: skip
    return {**out, "why": f"{CHANGED}, and the approver didn't clear it: {said}"}


def _accept_state(root: Path, folder: Path, settled: bool = False) -> str | None:
    """The latest accept attempt's verdict when it ran on the build as it stands, else None.
    `settled` reads a landing round already reviewed, as `_land_gate_state()` does: its verdict
    stands whatever `HEAD` is now, which the landing's own record and later rebases move."""
    record = factory.read_gate_file(factory.accept_path(folder)) or {"attempts": []}
    last = record["attempts"][-1] if record["attempts"] else None
    ran_on = last and (settled or last["build"] == factory.accept_build(root, folder))
    return last["verdict"] if ran_on else None


def cmd_precheck(root: Path, ident: str) -> int:
    """Clear change `ident`'s acceptance checks before it reaches `stage: test` (308 R7): at
    `stage: build`, its decision in, with a `checks.md` and its accept record vouched. When every
    check passes `read_only_command()`, run them through `sdlc.py accept`, as `factory.py
    accept` does (`factory._accept_attempt()`), and record the `PASS` or `FAIL` attempt on
    `factory.accept_build()`, holding an accept's weight in the machine's pool while they run
    (355), adding the run's `since` and `until` to `runs/ready-waits.jsonl`
    (`factory.READY_WAITS`, the `checks` cause close splits `ready_wait` by). Otherwise run
    nothing, and record a held attempt on the build as it stands, with why. The landing's checks
    cleared early, so it lives here, beside `_accept_state()`, which reads what it records. Never
    a landing step: no `runs/land-step.md`, no landing time. Exit 0 for any attempt recorded, 1
    for a refusal, nothing written."""
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    out: dict = {"change": folder.name}
    meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    path = factory.accept_path(folder)
    if meta.get("stage") != "build":
        why = f"{folder.name} is at stage: {meta.get('stage')}: precheck runs only at stage: build"
    elif factory.read_decision(folder)[0] is None:
        why = f"{folder.name} has no decision the script reads yet"
    elif not (folder / "checks.md").is_file():
        why = f"{folder.name} has no checks.md: nothing to run"
    else:
        why = factory._unvouched_refusal(root, folder, path)
    if why:
        return factory.emit({**out, "refusals": [why]}, 1)
    checks, unread = _checks_now(folder, root)
    held = unread
    for check in checks if not held else []:
        if off := read_only_command(check["command"], root):
            held = f"{check['name']}: `{check['command']}` isn't read-only: {off}"
            break
    build = factory.accept_build(root, folder)
    if held:
        held = factory._placeholders(" ".join(held.split()), root)
        lines = [f"- held: {held}\n"]
        attempt, why = factory._write_accept(
            root, folder, "HELD", f"Held: {held}", build, lines, factory.PRECHECK_BY
        )
        if why:
            return factory.emit({**out, "refusals": [why]}, 1)
        to = path.relative_to(root).as_posix()
        return factory.emit({**out, "ran": False, "verdict": None, "held": held, "attempt": attempt,
                     "to": to})  # fmt: skip
    # An accept's weight in the machine's pool (355 R4), its wait never in `since` (R9); past
    # the wait, a refusal with no attempt recorded (R8), only the wait's own row (359 R10).
    machine = factory.load_config(root)[0]["machine"]
    try:
        with factory.machine_pool.machine_slots(
            root, machine, folder.name, "accept", "normal", step="precheck", record=folder
        ):
            since = factory._utc_now()
            cpus = factory.accept_share(machine)
            found, why = factory._accept_attempt(root, folder, build, factory.PRECHECK_BY, cpus)
    except factory.SlotWaitExpired as e:
        why = f"{e}, so no check ran and no attempt was recorded"
    if why:
        return factory.emit({**out, "refusals": [why]}, 1)
    row = {"cause": "checks", "since": since, "until": factory._utc_now()}
    (folder / factory.READY_WAITS).parent.mkdir(parents=True, exist_ok=True)
    with (folder / factory.READY_WAITS).open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(row) + "\n")
    return factory.emit({**found, **out, "ran": True, "held": None})


def _note_says(folder: Path, line_re: re.Pattern) -> bool:
    """Whether `findings.md`'s note, before its first finding, holds a line `line_re` reads."""
    path = folder / "findings.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        if line.startswith("## "):
            break
        if line_re.match(line.strip()):
            return True
    return False


def _unreviewed_at_test(root: Path, folder: Path, cfg: dict) -> list[str] | None:
    """`land_unreviewed()` for a change at `stage: test`, before any landing rebase can move a
    file, or one `sdlc.py ship` stamped `shipped` before its commit failed (277): with no commit
    made, no rebase has moved anything either, so a rerun reads what the first attempt read.
    Nothing for one already landed, its commit made."""
    stage = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get("stage")
    if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
        return land_unreviewed(root, folder, cfg)
    return []


def land_message(
    root: Path,
    folder: Path,
    by: str,
    refs: bool,
    nits: list[str] = (),
    unreviewed: list[str] | None = (),
    persons: str | None = None,
    proposed: str | None = None,
) -> str:
    """The landed change's commit message: its title, its Problem's first sentence and its folder,
    a `Retired nits:` paragraph naming each nit it took in, ship's `Carried forward:`, `Dropped:`
    and `How to recover:` paragraphs, `Shown at landing:` (465 R3) and `Findings seen:` (479 R9),
    each when it holds anything (read from `notes.md`'s ticks, the look filings `entries.md` holds
    (`held_looks()`, R7), `decision.md`'s `- RECOVER:` and `- SHOWN:` lines, and the ledger's
    findings answered `SEEN_AT_LANDING`, so a rerun's message is the same), as `/sdlc:ship`
    writes them, the paths changed since its last review (`unreviewed`, None when there is no
    snapshot to compare), a `Patched (patch-<k>): …` paragraph (`_patched_line()`) for each done
    patch round whose `.amended` record is vouched, oldest first (`patch_amended()`, 480), so a
    patch round done before the first landing is named there as `_amend_patch()` names a later
    one, `Refs #N` when its number is its issue's, and who passed the gate, with
    `impact=<persons> proposed=<the approver's, or unset>` when the person gave the impact (275
    R5), then `unreviewed=<n|unknown>` when anything is. No `Sdlc-Findings`: the factory's
    rounds stood in for ship's review, and retro reads a missing line as unanswered. Paths go in
    the body, never in a trailer."""
    text = (folder / "intent.md").read_text(encoding="utf-8")
    title = next((ln for ln in text.splitlines() if ln.startswith("# ")), f"# {folder.name}")
    title = re.sub(r"^#\s+\d{3,}\s+—\s+", "", title).lstrip("# ").strip()
    problem = text.split("## Problem", 1)[1] if "## Problem" in text else ""
    prose = " ".join(problem.split("\n## ", 1)[0].split())
    first = factory.first_sentence(prose)
    body = f"{first} See {folder.relative_to(root).as_posix()}/.".strip()
    paragraphs = [title, body]
    notes = folder / "notes.md"
    ticked = [m for line in (notes.read_text(encoding="utf-8").splitlines() if notes.is_file()
                             else []) if (m := factory.TICKED_RE.match(line))]  # fmt: skip
    carried = [f"- {m.group(1)} → {m.group(3)}" for m in ticked if m.group(2) == "seed"]
    # Each look the person asked to file, by its entry's id (465 R7), from `entries.md`.
    looks = {d["id"]: d["text"] for d in factory.read_ledger(folder) if d["kind"] == "look"}
    carried += [f"- {ident}: {looks.get(ident, 'a look')} → {kind}: {entry}"
                for ident, entry, kind in held_looks(folder)]  # fmt: skip
    dropped = [f"- {m.group(1)}: {m.group(3)}" for m in ticked if m.group(2) == "dropped"]
    recover = [f"- {recover_item(subject, way)}" for subject, way in read_proposals(folder)[1]]
    retired = [f"- {n}: taken in by {folder.name}" for n in nits]
    # The approver's notes the yes saw (465 R3), from `decision.md`, so a rerun's is the same.
    shown = [f"- {s}" for s in shown_items(folder)]
    # The agents' findings the person's yes ticked (479 R9), from the ledger, so a rerun's is the
    # same; one answered in decide is the person's own reading, already in the ledger.
    seen = [f"- {d['id']} ({d['source']}): {d['text']}" for d in factory.read_ledger(folder)
            if d["kind"] == "finding" and d["decided_by"] == "person"
            and d["answer"] == SEEN_AT_LANDING]  # fmt: skip
    for head, lines in (("Retired nits:", retired), ("Carried forward:", carried),
                        ("Dropped:", dropped), ("How to recover:", recover),
                        ("Shown at landing:", shown), ("Findings seen:", seen)):  # fmt: skip
        if lines:
            paragraphs.append("\n".join([head, *lines]))
    landed = f"{factory.LANDED}: by={by}"
    if persons:
        landed += f" impact={persons} proposed={proposed or 'unset'}"
    if unreviewed is None:
        paragraphs.append("No snapshot of its last review.")
        landed += " unreviewed=unknown"
    elif unreviewed:
        paragraphs.append(f"Changed since its last review: {', '.join(unreviewed)}")
        landed += f" unreviewed={len(unreviewed)}"
    # Each done patch round this commit takes in (480), from its vouched `.amended` record, just
    # before the trailers, where `_amend_patch()` puts a later round's.
    asks = factory.patch_asks(root, folder)
    paragraphs += [_patched_line(folder, k, asks[k]) for k in patch_amended(root, folder)
                   if k in asks]  # fmt: skip
    tail = [f"Refs #{int(folder.name.split('-')[0])}"] if refs else []
    tail.append(landed)
    return "\n\n".join([*paragraphs, "\n".join(tail)]) + "\n"


def _set_impact(intent: Path, impact: str) -> bool:
    """`intent.md`'s `impact:` line set in place, by line, never through YAML."""
    lines = intent.read_text(encoding="utf-8").splitlines(keepends=True)
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            break
        if line.split(":", 1)[0].strip() == "impact":
            lines[i] = f"impact: {impact}\n"
            intent.write_text("".join(lines), encoding="utf-8", newline="\n")
            return True
    return False


def _fresh_round(folder: Path, mine: dict) -> None:
    """Open a landing round for a train's change already in place, when its newest round is an
    earlier train's (`rounds_before`, from `train --begin`): a change brought up to date by hand
    after an ejection would otherwise be judged by that landing's replies. A stack that moves a
    change opens its round itself."""
    if (n := factory.land_round(folder)) and n == mine.get("rounds_before"):
        (folder / "reviews" / f"land-{n + 1}").mkdir(parents=True, exist_ok=True)


def filed_nit(text: str, change: str, nit: dict) -> bool:
    """Whether the register `text` already holds `nit` for `change`: a `[nit]` entry whose
    `Raised by:` names the change and whose body holds the nit's text. Never by title alone."""
    entry, fenced = None, False
    for line in [*text.splitlines(), "## end"]:
        if factory.FENCE_RE.match(line):
            fenced = not fenced
        if fenced or not line.startswith("## "):
            if entry is not None:
                entry.append(line)
            continue
        if entry is not None:
            body = "\n".join(entry)
            raised = re.search(rf"^Raised by: {re.escape(change)}\b", body, re.M)
            if raised and nit["text"] in body:
                return True
        entry = [] if factory.NIT_RE.match(line) else None
    return False


def look_mark(change: str, ident: str) -> str:
    """The words a look's filing opens its entry with (465 R7), by which a rerun finds it held and
    the commit's `Carried forward:` names it: `Filed when <change> landed, from its look D<n>:`."""
    return f"Filed when {change} landed, from its look {ident}:"


def held_looks(folder: Path) -> list[tuple[str, str, str]]:
    """Each look filing `_dispose()` held in change `folder`'s `entries.md`, in its order, as (the
    look's id, the entry's id, its kind): read back for the commit's `Carried forward:`, so a
    rerun's message is the same."""
    mark = re.compile(re.escape(look_mark(folder.name, "D")).replace(":", "") + r"(\d+):")
    found, entry = [], None
    for line in held_text(folder).splitlines():
        if m := re.match(r"^## \[([^\]]+)\] \[(idea|bug)\] ", line):
            entry = (m.group(1), "seed" if m.group(2) == "idea" else "bug")
        elif entry and (m := mark.search(line)):
            found.append((f"D{m.group(1)}", *entry))
            entry = None
    return found


def _dispose(root: Path, folder: Path, pre: dict) -> tuple[list[str], str | None]:
    """What the person's yes approved for change `folder`'s undone notes, its agents' nits and its
    assumed decisions, written in its worktree before `sdlc.py ship`, every edit by line: each
    carried item appended to the change's `entries.md` (never the register, which close files it
    into) as an `[idea]` seed, each approved bug as a `[bug]` with its `Severity:` and `Paths:`
    and no `Introduced by:`, each approved approver's nit as a `[nit]` with its `Theme:`, `Paths:`,
    `Cost:`, `Value:` and a bare `Raised by: <change>` (371 R4), and each nit to file
    (`land_parts()`'s `nits`) as a `[nit]` with its
    `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:`, and each look the person answered
    `file as …` (`land_parts()`'s `filed`, 465 R7) as an `[idea]` or a `[bug]`, opening with
    `look_mark()`, by which a rerun finds it held and never holds it again (ids from one
    `next-entry` call; the file started with its title when missing), each item ticked
    `→ seed: <id>`, `→ bug: <id>` or `→ nit: <id>`, each dropped one ticked
    `→ dropped: <reason>`, and each assumed decision ticked as confirmed. What a rerun finds
    ticked, or filed (`filed_nit()`), it never writes again. The ids of the nits it filed, and
    None or why nothing was written."""
    cfg, _ = factory.load_config(root)
    parts = land_parts(folder, pre, root, cfg)
    # Every undone item that takes an id: a seed, a bug, or the approver's nit (371 R4).
    seeds = [u for u in parts["undone"] if "seed" in u or "bug" in u or "nit" in u]
    notes, ids, filed = folder / "notes.md", [], []
    nits, looks = parts["nits"], parts.get("filed") or []
    if seeds or nits or looks:
        held = folder / ENTRIES
        text = held_text(folder)
        nits = [n for n in nits if not filed_nit(text, folder.name, n)]
        # Each look the person asked to file, once: found again by its change and id (465 R7).
        looks = [f for f in looks if look_mark(folder.name, f["id"]) not in text]
    if seeds or nits or looks:
        want = len(seeds) + len(nits) + len(looks)
        code, _, said = factory._sdlc(["next-entry", "--count", str(want)], root)
        ids = [w for w in said.split() if re.fullmatch(r"\d{4}-\d{2}-\d{2}-\d+", w)]
        if code or len(ids) != want:
            return [], f"sdlc.py next-entry gave no ids: {said.strip()[-300:]}"
        rel = folder.relative_to(root).as_posix()
        for entry_id, item in zip(ids, seeds, strict=False):
            if bug := item.get("bug"):
                text = text.rstrip("\n") + (
                    f"\n\n## [{entry_id}] [bug] {bug['title']}\n\nFound by the review of "
                    f"{folder.name}.\n{item['text']}\n\nSeverity: {bug['severity']}\n"
                    f"Paths: {', '.join(bug['paths'])}\n"
                )
                continue
            if nit := item.get("nit"):
                # The approver runs no review pass: its `Raised by:` names the change alone.
                text = text.rstrip("\n") + (
                    f"\n\n## [{entry_id}] [nit] {nit['title']}\n\nLeft undone by {folder.name}, "
                    f"filed as a nit when it landed: {item['text']}\nSee {rel}/notes.md in its "
                    f"commit.\n\nTheme: {nit['theme']}\nPaths: {', '.join(nit['paths'])}\n"
                    f"Cost: {nit['cost']}\nValue: {nit['value']}\nRaised by: {folder.name}\n"
                )
                filed.append(entry_id)
                continue
            text = text.rstrip("\n") + (
                f"\n\n## [{entry_id}] [idea] {item['seed']}\n\nLeft undone by {folder.name}, "
                f"carried forward when it landed: {item['text']}\nSee {rel}/notes.md in its "
                f"commit.\nRaised {entry_id[:10]}.\n"
            )
        for entry_id, nit in zip(ids[len(seeds) : len(seeds) + len(nits)], nits, strict=True):
            text = text.rstrip("\n") + (
                f"\n\n## [{entry_id}] [nit] {nit['title']}\n\nRaised by the {nit['role']} "
                f"review of {folder.name}, round {nit['round']}: {nit['text']}\n\n"
                f"Theme: {nit['theme']}\nPaths: {', '.join(nit['paths'])}\nCost: {nit['cost']}\n"
                f"Value: {nit['value']}\nRaised by: {folder.name} ({nit['pass']})\n"
            )
            filed.append(entry_id)
        for entry_id, look in zip(ids[len(seeds) + len(nits) :], looks, strict=True):
            said = f"{look_mark(folder.name, look['id'])} {look['look']}"
            if bug := look.get("bug"):
                text = text.rstrip("\n") + (
                    f"\n\n## [{entry_id}] [bug] {bug['title']}\n\nFound by the review of "
                    f"{folder.name}. {said}\nSee {rel}/decisions.md in its commit.\n\n"
                    f"Severity: {bug['severity']}\nPaths: {', '.join(bug['paths'])}\n"
                )
                continue
            why = f" Held as a seed: {look['why']}." if look.get("why") else ""
            text = text.rstrip("\n") + (
                f"\n\n## [{entry_id}] [idea] {look['seed']}\n\n{said}{why}\nSee "
                f"{rel}/decisions.md in its commit.\nRaised {entry_id[:10]}.\n"
            )
        held.write_text(text, encoding="utf-8", newline="\n")
    if parts["undone"]:
        lines = notes.read_text(encoding="utf-8").splitlines()
        given = iter(ids)
        for item in parts["undone"]:
            if "dropped" in item:
                said = f"dropped: {item['dropped']}"
            else:
                kind = next((k for k in ("bug", "nit") if k in item), "seed")
                said = f"{kind}: {next(given)}"
            at = item["line"] - 1
            lines[at] = lines[at].replace("[ ]", "[x]", 1).rstrip() + f" → {said}"
        notes.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    if parts["assumed"]:
        ledger = folder / "decisions.md"
        lines = ledger.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            m = factory.LEDGER_RE.match(line)
            if m and m.group(1) == " " and m.group(4) == "default":
                lines[i] = "- [x]" + line.rstrip()[5:] + factory.DECIDED + factory.CONFIRMED
        ledger.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return filed, None


# The answer the person's landing yes records on each finding it showed (479 R8), and by which the
# commit's `Findings seen:` finds them (R9).
SEEN_AT_LANDING = "seen at landing"


def _see_findings(root: Path, folder: Path) -> list[str]:
    """Each finding of change `folder` the person's landing yes showed, ticked `→ decided: seen at
    landing` in its `decisions.md`, by line, every other line as it was (479 R8): those its live
    train entry recorded at `--begin` (`findings`) and still open, so one filed after the yes, or
    answered in decide since, is never ticked. With no live train entry, nothing. Only `land
    --by person` calls it, never `_dispose()`, which autopilot's yes runs too. The ids ticked."""
    named = train_names(root, folder)
    path = folder / "decisions.md"
    if named is None or not path.is_file():
        return []
    saw = set(named[1].get("findings") or [])
    lines = path.read_text(encoding="utf-8").splitlines()
    ticked = []
    for i, line in enumerate(lines):
        m = factory.LEDGER_RE.match(line)
        if m and m.group(1) == " " and m.group(4) == "finding" and m.group(2) in saw:
            lines[i] = "- [x]" + line.rstrip()[5:] + factory.DECIDED + SEEN_AT_LANDING
            ticked.append(m.group(2))
    if ticked:
        path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return ticked


def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    """Whether `land --by` can take change `folder`, read before anything is written: `refusal`,
    why it can't at all (not ready, `ship it by hand`, or `the gate is the person's` for `auto`
    with a signal standing), else None; `before`, what the skill runs first at `stage: test`
    (`accept`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,
    and `impact`: the person's from the train (`persons`, 275 R4, R6), else the approver's
    (`proposed`)). The gate's rule is the script's, never only the skill's: a change only a
    person can ship is refused whoever passed the gate. The train's reading asks the same
    question before it names `commit`."""
    out: dict = {"refusal": None, "before": [], "pre": None, "unreviewed": (), "impact": None}
    out["meta"] = meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    out["proposed"] = read_impact(folder)
    out["persons"] = persons_impact(root, folder)
    out["impact"] = impact = out["persons"] or out["proposed"]
    decision = factory.read_decision(folder)[0]
    if meta.get("stage") not in ("test", "shipped") or decision is None:
        return {**out, "refusal": f"{folder.name} isn't ready: stage test with a decision"}
    if (
        meta.get("stage") == "shipped"
        and not factory._commit_failed(root, folder)
        and (
            f"\n{factory.LANDED}: "
            not in "\n" + (factory._git(root, "log", "-1", "--format=%B") or "")
        )
    ):
        # A commit a person made, `stage: shipped` in it: never amended into or committed over.
        return {**out, "refusal": (
            f"HEAD isn't the landing's commit: {folder.name} was shipped by hand, so /sdlc:close "
            "closes it"
        )}  # fmt: skip
    cfg, _ = factory.load_config(root)
    pre, said = _preflight(folder, root)
    if pre is None:
        return {**out, "refusal": f"preflight couldn't be read: {said.strip()[-300:]}"}
    out["pre"] = pre
    out["unreviewed"] = unreviewed = _unreviewed_at_test(root, folder, cfg)
    # Only `auto` reads the signals, so only its recheck runs the host's probe (365 R7).
    signals, excluded = land_signals(
        folder, root, decision, cfg, pre, unreviewed=unreviewed, probe=by == "auto"
    )
    if excluded:
        return {**out, "refusal": f"ship it by hand: {'; '.join(excluded)}"}
    if by == "auto" and signals:
        return {**out, "refusal": f"the gate is the person's: {'; '.join(signals)}"}
    at_test = meta.get("stage") == "test"
    if at_test and impact is None:
        return {**out, "refusal": "no impact to set: decision.md has no - IMPACT:"}
    # A change shipped whose commit was refused is still uncommitted: its checks must have passed
    # on it as it stands before the rerun commits, as at `stage: test` (316).
    uncommitted = at_test or factory._commit_failed(root, folder)
    checks = (pre.get("checks") or {}).get("checks")
    if uncommitted and checks and _accept_state(root, folder) != "PASS":
        out["before"].append("accept")
    if at_test and _cases_due(pre) and not _note_says(folder, factory.CASES_RE):
        out["before"].append("cases")
    return out


def cmd_land(root: Path, ident: str, by: str) -> int:
    """Land change `ident`'s first half, in its worktree: the impact on `intent.md` (the one the
    person gave at `train --begin`, else the approver's, 275 R4),
    `sdlc.py ship` (stamped, the change's own paths staged; the seed is retired at close) and the
    commit with `land_message()`; `filed_nits`, the `[nit]` entries the person's yes filed
    (`_dispose()`). It stops there, `state: committed`, the commit the train's pre-train commit:
    bringing the change up to date is the train's (`cmd_train()`, `resolve --onto`), never a
    rebase here. A change landed before, its commit made, is `committed` again with nothing
    written. Or `refused`, with why. git's answers are kept for this call alone
    (`factory.memo_call`, bound to every command here, 326, 388 R1)."""
    return _land_step(root, ident, by)


def _land_step(root: Path, ident: str, by: str) -> int:
    """`cmd_land()`'s body, under the memo it opens."""
    folder, refusal = factory.find_change(root, ident)
    out: dict = {"change": None, "state": "refused", "refusals": [], "filed_nits": []}
    refusal = factory.by_refusal(root, by) or refusal
    if refusal:
        return factory.emit({**out, "refusals": [refusal]}, 1)
    out["change"] = folder.name
    nits: list[str] = []
    ready_ = _land_readiness(root, folder, by)
    if ready_["refusal"]:
        return factory.emit({**out, "refusals": [ready_["refusal"]]}, 1)
    meta, impact, pre, unreviewed = (ready_[k] for k in ("meta", "impact", "pre", "unreviewed"))
    whose = {"persons": ready_["persons"], "proposed": ready_["proposed"]}
    # Before anything is committed, every gate, build and accept record in the folder is one the
    # script wrote (199); the train then gates the commit made here, a train of one included.
    landing_ = meta.get("stage") == "test" or factory._commit_failed(root, folder)
    if landing_ and (forged := forged_records(root, folder)):
        why = (f"{', '.join(forged)} isn't a record the script wrote: remove it and run its gate "
               "or checks again")  # fmt: skip
        return factory.emit({**out, "refusals": [why]}, 1)
    if meta.get("stage") == "test":
        # Every refusal before the first write: what the person's yes approved running has run,
        # on the change as it stands.
        num = folder.name.split("-")[0]
        if "accept" in ready_["before"]:
            return factory.emit({**out, "refusals": [ACCEPT_FIRST.format(id=num)]}, 1)
        if "cases" in ready_["before"]:
            why = f"its skills' cases haven't run: run factory.py cases {num}"
            return factory.emit({**out, "refusals": [why]}, 1)
        flags, why, plain = _ship_args(root, folder)
        if why:
            return _land_refused(root, folder, out, why, plain)
        # A patch round done before this first commit goes into it, its record and paragraph with
        # it (480): read here, before the first write, so a round that won't read refuses first.
        patches, why = _patch_plan(root, folder)
        if why:
            return _land_refused(root, folder, out, why, None)
        if not _set_impact(folder / "intent.md", impact):
            return factory.emit(
                {**out, "refusals": ["no impact to set: intent.md has no impact: line"]}, 1
            )
        # Autopilot's yes approved the run, so it disposes as the person's yes does: each undone
        # note and nit as the approver proposed it (216), recorded as its own on the commit.
        if by in ("person", "autopilot"):
            out["filed_nits"], refused = _dispose(root, folder, pre)
            if refused:
                return factory.emit({**out, "refusals": [refused]}, 1)
        # Only the person's yes reads a finding (479 R8): autopilot's never does.
        if by == "person":
            _see_findings(root, folder)
        if (pre.get("risk") or {}).get("deep") and not _note_says(folder, factory.FRESH_RE):
            factory._note_line(folder, factory.FRESH_RE, factory.FRESH_SKIPPED)
        nits = factory.named_nits(root, folder)
        # Each patch round's `.amended` record, in the folder ship stages whole, so the commit
        # holds it and `land_message()` names the round (480); vouched, so a rerun writes none.
        for item in patches:
            if why := _write_amended(root, folder, item):
                return _land_refused(root, folder, out, why, None)
        # Before ship stages the change's paths, so the step goes into the change's commit.
        factory._record_land(root, folder, "ship")
        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
        if code:
            why = f"sdlc.py ship refused: {said.strip()[-500:]}"
            plain = SHIP_REFUSED.format(id=folder.name.split("-")[0])
            return _land_refused(root, folder, out, why, plain)
        # The nits the change took in are retired at close, from `Retire` lines in its
        # `entries.md`: after ship, so every refusal of its comes before this write.
        if nits:
            retire_nits(folder, nits)
            _stage(root, (folder / ENTRIES).relative_to(root).as_posix())
        if why := _land_commit(root, folder, by, nits, unreviewed, **whose):
            plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
            return _land_refused(root, folder, out, why, plain)
    elif factory._commit_failed(root, folder):
        # Shipped, but its commit never made: ship again (a rerun is harmless) and commit what
        # the first run would have. Its disposals and impact ran before ship stamped it; its
        # checks must have passed on it as it stands, an edit since included (316).
        if "accept" in ready_["before"]:
            refusal = ACCEPT_FIRST.format(id=folder.name.split("-")[0])
            return factory.emit({**out, "refusals": [refusal]}, 1)
        flags, why, plain = _ship_args(root, folder)
        if why:
            return _land_refused(root, folder, out, why, plain)
        factory._record_land(root, folder, "ship")
        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
        if code:
            why = f"sdlc.py ship refused: {said.strip()[-500:]}"
            plain = SHIP_REFUSED.format(id=folder.name.split("-")[0])
            return _land_refused(root, folder, out, why, plain)
        # The nits it takes in, retired as the first run would have, whether or not it got that far.
        nits = factory.named_nits(root, folder)
        if nits:
            retire_nits(folder, nits)
            _stage(root, (folder / ENTRIES).relative_to(root).as_posix())
        if why := _land_commit(root, folder, by, nits, unreviewed, **whose):
            plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
            return _land_refused(root, folder, out, why, plain)
    elif meta.get("stage") == "shipped" and patch_unamended(root, folder):
        # A change a train put back, with a done patch round: amended into its landing commit
        # (456 R18), so a later put-back keeps it.
        if why := _amend_patch(root, folder):
            plain = PATCH_STRAYS if why.startswith("untracked") else None
            return _land_refused(root, folder, out, why, plain)
    # Else landed before, its commit made: it stands, and the train stacks it.
    if landing_:
        _train_cleared(root, folder)  # the commit this run made: a refusal before it is done with
    out.update(head=factory._git(root, "rev-parse", "--short", "HEAD"), retired_nits=nits)
    out.update(state="committed", round=factory.land_round(folder) or None)
    return factory.emit(out)


def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:
    """What the landing passes `sdlc.py ship` for the untracked files in worktree `root` outside
    change `folder` and `STATE_FILES` (246 R7, R8): `--add` for each the newest build round's
    snapshot names, which the reviewers and the gate saw. Any other, a stray, is why the landing
    refuses, naming each, as a ship by hand does: left in the worktree it would stop the train at
    its next step and at close anyway, and a file a person added by hand is staged first, when it
    counts as a tracked edit the landing's yes was shown (`land_unreviewed()`). With such files and
    no snapshot, why too. Each why comes with its plain line for the board. A path the base
    branch ignores (`_base_ignored()`) is neither: `--leave` keeps it out and in the worktree,
    since it can never land (405). Read from `git status`, so a rerun after a failed commit finds
    the build's files already staged."""
    entries = _status_entries(root)
    if entries is None:
        return [], "git status failed in the change's worktree", STATUS_FAILED
    every = _all_untracked_outside(entries, folder, root)
    ignored = _base_ignored(root, every)
    found = [p for p in every if p not in ignored]
    leave = [f"--leave={p}" for p in every if p in ignored]
    if not found:
        return leave, None, None
    snap = factory.read_snapshot(folder, factory.build_round(folder))
    # A done patch round's builder wrote the files its snapshot names, as a build round's did (456).
    if (patched := patch_snapshot(root, folder)) is not None:
        snap = {**(snap or {}), **patched}
    if snap is None:
        why = (
            f"untracked outside the change's folder, with no snapshot of build round "
            f"{factory.build_round(folder)} to say whether the build wrote them: "
            + ", ".join(found)
        )
        return [], why, UNSNAPPED
    if strays := [p for p in found if p not in snap]:
        why = "untracked outside the change's folder, not in the build's snapshot: " + ", ".join(
            strays
        )
        return [], why, UNSNAPPED
    # Each path joined to its flag, so a name that starts with `-` is never read as an option.
    return [*leave, *(f"--add={p}" for p in found)], None, None


def _stage(root: Path, *paths: str) -> str | None:
    """Stage `paths` in `root`, each a literal pathspec (`--literal-pathspecs`), never a glob or
    a `:(magic)` git would expand to other paths (456): git's stdout, or None when it refuses."""
    return factory._git(root, "--literal-pathspecs", "add", "--", *paths)


def _git_run(
    root: Path,
    args: list[str],
    *,
    input: str | None = None,
    env: dict | None = None,
    binary: bool = False,
) -> subprocess.CompletedProcess:
    """The one way `landing.py` starts git (326): `git -C <root> <args>`, its output captured,
    UTF-8 text unless `binary` (bytes, for a blob written back as it is), never `check`, never a
    shell, in `factory.git_env()`'s environment with `env`'s values over it (333). A command
    `factory._git_class()` calls a `write` (the commit, an amend, a rebase, a reset) empties an
    open memo first, so a read after it is git's; nothing it runs is kept. Raises what
    `subprocess.run` raises."""
    if factory._git_class(args) == "write":
        factory._git_forget()
    if binary:
        return subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, env=factory.git_env(env)
        )
    return subprocess.run(
        ["git", "-C", str(root), *args], input=input, capture_output=True, encoding="utf-8",
        env=factory.git_env(env),
    )  # fmt: skip


def _land_commit(
    root: Path,
    folder: Path,
    by: str,
    nits: list[str],
    unreviewed: list[str] | None,
    persons: str | None = None,
    proposed: str | None = None,
) -> str | None:
    """The landing's one commit of what `sdlc.py ship` staged, with `land_message()`: None, or
    why it failed, in git's own words (the tail of its stderr, else its stdout)."""
    _, cfg_out, _ = factory._sdlc(["config"], root)
    refs = ((cfg_out or {}).get("archive") or {}).get("ids_from") == "github"
    message = land_message(root, folder, by, refs, nits, unreviewed, persons, proposed)
    try:
        done = _git_run(root, ["commit", "-q", "-F", "-"], input=message)
    except OSError as e:
        return f"the commit failed: {e}"
    if done.returncode:
        said = (done.stderr or "").strip() or (done.stdout or "").strip()
        said = said or f"git exited {done.returncode}"
        return f"the commit failed: {said[-500:]}"
    return None


def _status_entries(root: Path) -> list[tuple[str, str]] | None:
    """Each entry `git status --porcelain -z --untracked-files=all` prints for `root`, as its
    two-letter `XY` code and its path, read as git printed it: never through `_git()`, whose strip
    takes the first entry's leading space (` M path`) and so a character of its path. A rename's
    old path is skipped. None when git fails."""
    code, out = factory._git_call(
        root, ("status", "--porcelain", "-z", "--untracked-files=all"), "z"
    )
    if code != 0:
        return None
    entries, found = out.split("\0"), []
    i = 0
    while i < len(entries):
        entry = entries[i]
        if len(entry) > 3:
            found.append((entry[:2], entry[3:]))
            if entry[0] in "RC":
                i += 1
        i += 1
    return found


# `git status`'s codes for an unmerged path: the files a conflict left for its resolution.
UNMERGED = ("DD", "AU", "UD", "UA", "DU", "AA", "UU")


def _stray(records: list[str], entries: list[tuple[str, str]]) -> list[str]:
    """The paths a resolution changed in its worktree outside its conflicted files and the
    change's landing `records` (root-relative POSIX paths), from `entries`, the one
    `_status_entries()` listing `--continue` reads (298 R12):
    an entry that isn't unmerged whose worktree column isn't blank, or an untracked one (`??`). A
    staged path (worktree column blank) is never judged here: `--continue` holds each to
    `REBASE_HEAD`'s own paths (`_replayed()`, `_staged()`)."""
    allowed = {*records, *(path for xy, path in entries if xy in UNMERGED)}
    return [
        path for xy, path in entries
        if xy not in UNMERGED and (xy == "??" or xy[1] != " ") and path not in allowed
    ]  # fmt: skip


def _z_listing(root: Path, *args: str) -> list[str] | None:
    """The `\\0`-separated fields a git listing prints in `root`, read as git printed them: never
    through `_git()`, whose strip takes a leading space. None when git fails."""
    return factory._git_z(root, *args)


def _replayed(root: Path) -> dict[str, str] | None:
    """`REBASE_HEAD`'s own paths, each with its status letter (`A`, `M`, `D`, ...), from one
    listing of the commit a rebase is replaying: a rename is its deletion and its addition. Read
    only while a rebase is under way, since `REBASE_HEAD` outlives it. None when git fails."""
    fields = _z_listing(
        root, "diff-tree", "-r", "--root", "--no-commit-id", "--no-renames", "--name-status", "-z",
        "REBASE_HEAD",
    )  # fmt: skip
    if fields is None or len(fields) % 2:
        return None
    return {fields[i + 1]: fields[i][:1] for i in range(0, len(fields), 2)}


def _staged(root: Path) -> list[str] | None:
    """Every path the index holds differently from `HEAD`, unmerged ones included: what the next
    commit would add. A rename is its old path and its new one (`--no-renames`), so a `git mv`
    can't hide the path it took away. None when git fails."""
    return _z_listing(root, "diff", "--cached", "--name-only", "--no-renames", "-z")


# What an in-place `sed` leaves beside the file it edits: BSD `sed -i -E` reads `-E` as the
# backup's suffix, `sed -i -e` reads `-e`, and `.bak` is the suffix people give it (279).
SED_BACKUPS = ("-E", "-e", ".bak")


def _sed_backups(stray: list[str], files: list[str], entries: list[tuple[str, str]]) -> list[str]:
    """The `stray` paths that are an in-place sed's backup of one of `files`: untracked in
    `entries` (`_status_entries()`, read once by `--continue`), named as the file with a
    `SED_BACKUPS` suffix."""
    untracked = {p for xy, p in entries if xy == "??"}
    named = {f"{f}{suffix}" for f in files for suffix in SED_BACKUPS}
    return [p for p in stray if p in untracked and p in named]


def _neither_side(root: Path, path: str) -> bool:
    """Whether `path`'s text in `root` is neither `HEAD`'s nor `REBASE_HEAD`'s: a resolution
    changed it, whether it is staged or not. True when git can't hash it."""
    mine = factory._git(root, "hash-object", "--", path)
    sides = [factory._git(root, "rev-parse", "-q", "--verify", f"{rev}:{path}")
             for rev in ("HEAD", "REBASE_HEAD")]  # fmt: skip
    return mine is None or mine not in sides


def _amend_record(
    root: Path, folder: Path, also: list[str] = (), message: str | None = None
) -> str | None:
    """The landing's own record (its gate, its review, a resolved conflict's marker, the run's
    costs), written after the change's commit, amended into that commit, so the change lands as
    one commit, and `sdlc.py base` and `close` find the worktree clean. Why not, or None: anything
    dirty outside the change's folder is not the landing's, and is refused, but the paths `also`
    names: a done patch round's paths on a change a train put back (456 R18), staged with the
    record. An
    untracked path outside the folder that the base branch ignores is not counted at all
    (`_base_ignored()`, 405): it can never land, and stays where it is. A tracked one always
    counts. With `message`, the commit's message becomes it in the same amend, or in one of its
    own with nothing to amend in (`_landed_gate()`, 484 R11)."""
    entries = _status_entries(root)
    if entries is None:
        return "git status couldn't be read"
    ignored = _base_ignored(root, _all_untracked_outside(entries, folder, root))
    dirty = [p for xy, p in entries if not (xy == "??" and p in ignored)]
    rel = folder.relative_to(root).as_posix() + "/"
    stray = [p for p in dirty if not p.startswith(rel) and p not in also]
    if stray:
        return f"uncommitted outside the change's folder: {', '.join(stray)}"
    said = factory._git(root, "log", "-1", "--format=%B") if dirty or message else ""
    if (dirty or message) and f"\n{factory.LANDED}: " not in "\n" + (said or ""):
        return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
    if message:
        if dirty:
            _stage(root, rel, *also)
        how = [] if dirty else ["--only"]
        done = _git_run(root, ["commit", "-q", "--amend", *how, "--cleanup=whitespace", "-F", "-"],
                        input=message)  # fmt: skip
        if done.returncode:
            return "the landing's record couldn't be added to the commit"
    elif dirty:
        _stage(root, rel, *also)
        if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
            return "the landing's record couldn't be added to the commit"
    return None


def patch_unamended(root: Path, folder: Path) -> list[int]:
    """The done patch rounds (`done_patches()`) of change `folder` whose paths no vouched
    `build/patch-<k>.amended` says are in its landing commit yet (R18), oldest first: at `stage:
    test`, those its first landing commit takes in (480), and on a change a train put back, those
    `_amend_patch()` amends into the commit it kept."""
    return sorted(
        k
        for k in factory.done_patches(root, folder)
        if not factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    )


def patch_amended(root: Path, folder: Path) -> list[int]:
    """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
    are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
    return sorted(
        k
        for k in factory.done_patches(root, folder)
        if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    )


def _patched_line(folder: Path, k: int, ask: dict) -> str:
    """The commit message's paragraph for patch round `k` (R18): what its ask record sent, the
    answers' ids, the kept lines and the person's words, `; `-joined."""
    said = [", ".join(ask["answers"])] if ask["answers"] else []
    said += [f"{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"]]
    for d in ask["directions"]:
        words = factory.read_patch_words(folder, d)
        said.append(f"{d}: {words}" if words is not None else d)
    return f"Patched (patch-{k}): " + ("; ".join(said) or "the person's words")


def _patch_item(root: Path, folder: Path, k: int, ask: dict | None) -> tuple[dict, str | None]:
    """What done patch round `k`, its ask record `ask` (None when it won't read), puts in the
    landing commit (480): `{k, ask, paths, line, record, text}`, its paths those that differ from
    the ask record's `BASE-TREE` outside the change folders (`_patch_diff()`), kept to the ones the
    index holds or the worktree still has, its `Patched (patch-<k>): …` paragraph
    (`_patched_line()`), and its `build/patch-<k>.amended` record's path and text. The one reading
    both the first landing commit (`_patch_plan()`) and `_amend_patch()` take. Or why it can't."""
    if ask is None:
        return {}, f"patch round {k}'s ask record won't read"
    _, paths = factory._patch_diff(root, ask["base"])
    if paths is None:
        return {}, f"git couldn't read patch round {k}'s diff or the worktree's status"
    # A path git never tracked and now gone (an untracked file there as the round opened,
    # removed since) differs from the round's tree but has nothing to stage.
    listed = factory._git_z(root, "ls-files", "-z", "--", *paths) if paths else None
    tracked = set(listed or [])
    paths = [p for p in paths if p in tracked or (root / p).exists()]
    return {
        "k": k, "ask": ask, "paths": paths, "line": _patched_line(folder, k, ask),
        "record": factory.patch_path(folder, k, "amended"),
        "text": "".join(f"{p}\n" for p in paths) or "none\n",
    }, None  # fmt: skip


def _patch_plan(root: Path, folder: Path) -> tuple[list[dict], str | None]:
    """Each done patch round not yet in a landing commit (`patch_unamended()`), oldest first, as
    `_patch_item()` reads it: for a change's first landing commit, read before anything is
    written, nothing staged between one round's reading and the next (480). Or why it can't."""
    asks = factory.patch_asks(root, folder)
    plan = []
    for k in patch_unamended(root, folder):
        item, why = _patch_item(root, folder, k, asks.get(k))
        if why:
            return [], why
        plan.append(item)
    return plan, None


def _write_amended(root: Path, folder: Path, item: dict) -> str | None:
    """Patch round `item`'s `build/patch-<k>.amended` record (`_patch_plan()`), vouched before it
    is written: why not, or None."""
    record = item["record"]
    try:
        factory._vouch(root, folder, record, item["text"])
    except OSError as e:
        return f"couldn't vouch for {record.relative_to(folder).as_posix()}: {e}"
    record.write_text(item["text"], encoding="utf-8", newline="\n")
    return None


def _amend_patch(root: Path, folder: Path) -> str | None:
    """A change a train put back keeps its landing commit, so `land` amends each done patch round
    built since (`patch_unamended()`) into it (R18): its paths staged with the folder, and a
    `Patched (patch-<k>): …` paragraph (`_patched_line()`) put just before the message's last
    paragraph, its trailers, once. Refused, naming them, while an untracked path outside the folder
    that the ask record listed as there before the round is still there. `build/patch-<k>.amended`,
    vouched, names the paths, so a rerun amends nothing twice. A round done before the first
    landing commit is taken in by that commit itself, from the same reading (`_patch_item()`,
    480), each round here read after the one before it is staged. Why not, or None."""
    asks = factory.patch_asks(root, folder)
    rel = folder.relative_to(root).as_posix()
    for k in patch_unamended(root, folder):
        item, why = _patch_item(root, folder, k, asks.get(k))
        if why:
            return why
        ask, paths = item["ask"], item["paths"]
        entries = _status_entries(root)
        if entries is None:
            return f"git couldn't read patch round {k}'s diff or the worktree's status"
        there = set(_all_untracked_outside(entries, folder, root))
        if strays := sorted(set(ask["untracked"]) & there):
            return ("untracked outside the change's folder, there before patch round "
                    f"{k} opened: {', '.join(strays)}")  # fmt: skip
        message = factory._git(root, "log", "-1", "--format=%B") or ""
        if f"\n{factory.LANDED}: " not in "\n" + message:
            return "HEAD isn't the landing's commit, so the patch has nothing to be amended into"
        if f"Patched (patch-{k}): " not in message:
            parts = message.strip("\n").split("\n\n")
            parts.insert(max(len(parts) - 1, 1), item["line"])
            message = "\n\n".join(parts) + "\n"
        if why := _write_amended(root, folder, item):
            return why
        if _stage(root, rel, *paths) is None:
            return f"git couldn't stage patch round {k}'s paths"
        done = _git_run(root, ["commit", "-q", "--amend", "-F", "-"], input=message)
        if done.returncode:
            return (
                f"patch round {k} couldn't be amended into the landing commit: "
                + (done.stderr or done.stdout).strip()[-300:]
            )
    return None


def _close_stopped(root: Path, folder: Path, why: str, plain: str | None = None) -> int:
    """A stop at the landing's close: recorded, the plain line (what failed and what to do, for the
    board) over the raw `why`, then amended in with the round it stopped on, as `_amend_record()`
    takes the rest, so the person's `/sdlc:ship` finds the worktree clean and `sdlc.py base` can
    rebase it. Nothing has landed yet, so the commit is still the branch's own; an amend that
    can't be made leaves the record uncommitted, as before."""
    factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
    _amend_record(root, folder)
    return factory.emit({"refusals": [why]}, 1)


def _train_followed(root: Path, state: dict, tip: str) -> None:
    """A move of the register alone (`register_only()`), followed without a re-stack: the train
    expects the new tip, and counts the move apart from `moves` (270 R2, R3)."""
    state["expected"] = tip
    state["register_moves"] = state.get("register_moves", 0) + 1
    write_train(root, state)


def _train_moved(root: Path, folder: Path, state: dict, tip: str) -> int:
    """The base moved under the train: every change not landed re-stacks onto its new tip, is
    gated again at the new tip, and the move counts once for the train (`state: moved`). Never a
    move of the register alone, which `_train_followed()` takes."""
    state["moves"] += 1
    state["base_tip"] = state["expected"] = tip
    for name in train_live(state):
        state["changes"][name]["stacked"] = None
    write_train(root, state)  # before the record, which reads the train's moves from it
    factory._record_land(root, folder, "stack")
    if why := _amend_record(root, folder):
        return _close_stopped(root, folder, why, _amend_plain(why, folder.name.split("-")[0]))
    return factory.emit({"change": folder.name, "state": "moved", "moves": state["moves"]})


def cmd_land_close(root: Path, ident: str) -> int:
    """Land change `ident`'s second half: `sdlc.py close` run from the main checkout (from inside
    the change's worktree it would keep the worktree), which merges, archives, removes the folder,
    the worktree and the branch, and pushes as `git.push` says. Its JSON passes through. In a
    train (`train_names()`), only the next change to close: the base's tip is checked against the
    tip the train expects (another tip is a move: counted once for the train, every change not
    landed unstacked to stack on the base anew, `state: moved`, nothing closed), the change's own
    commits are rebased onto the base past the `Close` commits before it (`--onto <base> <on>`),
    and past a move of the register alone (`register_only()`, counted as `register_moves`, nothing
    re-stacked or gated again; in the race after a refused close, `state: moved` with
    `register_only`, and the next reading closes the same change),
    its `runs/land-train.md` and record amended in, and after the close the train records it
    landed and the new tip it expects. Outside a train a base that moved is a stop: the train is
    what brings a change up to date. A change an earlier train committed, taken again by a train
    the person began, is recorded as theirs first (`_relanded_by_person()`, 311 D2). git's
    answers are kept for this call alone (`factory.memo_call`, 326, 388 R1)."""
    return _land_close_step(root, ident)


def _land_close_step(root: Path, ident: str) -> int:
    """`cmd_land_close()`'s body, under the memo it opens."""
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    # Before the amend, so the step is in the commit close merges.
    factory._record_land(root, folder, "close")
    # A batch that passed itself closes a change resolved while landing only once its review
    # passed: the script's rule, never only the skill's. Read before the amend moves `HEAD`. Only
    # the landing's signal: `land` read the rest before it committed, and its own rebase can move
    # the files `conflicts.md` names with nothing resolved.
    num = folder.name.split("-")[0]
    if why := _relanded_by_person(root, folder):
        return _close_stopped(root, folder, why)
    # Autopilot's landings are held to the same rule as a batch that passed itself (216): no one
    # read the resolution or the fix.
    said = factory._git(root, "log", "-1", "--format=%B") or ""
    found = re.search(rf"^{factory.LANDED}: by=(auto|autopilot)\b", said, re.M)
    by_ = found.group(1) if found else None
    if by_:
        cfg, _ = factory.load_config(root)
        if LANDING_RESOLVED in resolution_signals(root, folder, cfg):
            why = f"landed by={by_}, and {LANDING_RESOLVED}: no landing review has passed it"
            plain = (
                "the landing passed itself, but it resolved a conflict that no landing "
                "review has passed: read the resolution (runs/land-resolved names the files), "
                f"then /sdlc:close {num} by hand"
            )
            return _close_stopped(root, folder, why, plain)
    # The base branch moved since the change was gated and reviewed: close would only refuse (it
    # fast-forwards), so the landing goes back to its rebase, `land` again, with the move
    # recorded before the amend so the commit it was found on carries it.
    cfg, _ = factory.load_config(root)
    # The landing's review rounds join carry's record before it is amended in, every rerun
    # included; with none reviewed, carry's file stands as it is.
    landing, _ = factory.read_rounds(folder, [], "land")
    for r in landing:
        r["complete"] = bool(r["reviews"])
    if any(r["complete"] for r in landing):
        factory.write_findings(folder, factory._rounds_at_depth(root, folder, cfg)[0] + landing)
    main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
    named = train_names(root, folder)
    if named is None:
        # Outside a train nothing rebases: a base that moved since the change was gated is the
        # train's to follow, never this command's.
        if _behind(root) > 0:
            base = factory._base(root) or "the base branch"
            why = (f"{base} moved since {folder.name} was gated: run /sdlc-factory:land again, "
                   "which stacks it on the base anew")  # fmt: skip
            return _close_stopped(root, folder, why)
        if why := _landed_gate(root, folder):
            return _close_stopped(root, folder, why, _amend_plain(why, num))
    else:
        state, mine = named
        if (first := train_live(state)[0]) != folder.name:
            why = f"{folder.name} isn't the next change to close: {first} is"
            return factory.emit({"change": folder.name, "refusals": [why]}, 1)
        base = state["base"]
        tip = factory._git(root, "rev-parse", f"refs/heads/{base}") or ""
        head = factory._git(root, "rev-parse", "HEAD") or ""
        _write_train_record(root, folder, state, folder.name)
        merged = _is_ancestor(root, head, tip)  # a close that stopped after its merge, rerun
        if tip != state["expected"] and not merged:
            live = [state["changes"][n] for n in train_live(state)]
            if not register_only(root, state["expected"], tip, live):
                return _train_moved(root, folder, state, tip)
            _train_followed(root, state, tip)
        if why := _landed_gate(root, folder):
            return _close_stopped(root, folder, why, _amend_plain(why, num))
        if not merged and mine.get("on") and mine["on"] != tip:
            # Past the `Close` commits of the changes before it, and a move of the register
            # alone: its own commits, replayed onto the base, whose tree differs from what it sat
            # on only under the change folders and the register.
            onto = f"refs/heads/{base}"
            done = _git_run(
                root, ["rebase", "-q", "--onto", onto, mine["on"]],
                env={"GIT_EDITOR": "true"},
            )  # fmt: skip
            if done.returncode:
                factory._git(root, "rebase", "--abort")
                said = (done.stderr or done.stdout).strip()[-300:]
                why = f"rebasing {folder.name} onto {base} past the Close commits failed: {said}"
                return _close_stopped(root, folder, why)
            mine["on"] = tip
            write_train(root, state)
    code, closed, said = factory._sdlc(["close", ident], main)
    if named is not None:
        # Landed once the base's tip is this change's `Close`; the next change's close expects
        # that tip, and stacks on this change's stacked commit as it did.
        state, mine = named
        tip = factory._git(main, "rev-parse", f"refs/heads/{state['base']}") or ""
        if tip and factory._git(main, "log", "-1", "--format=%s", tip) == f"Close {folder.name}":
            mine["landed"] = state["expected"] = tip
            state["base_tip"] = mine["stacked"]
            write_train(main, state)
        elif code and not (closed or {}).get("done") and tip != state["expected"]:
            # A move racing the close, read from the base, never from close's words.
            live = [state["changes"][n] for n in train_live(state)]
            if not register_only(main, state["expected"], tip, live):
                return _train_moved(root, folder, state, tip)
            _train_followed(main, state, tip)
            return factory.emit({"change": folder.name, "state": "moved", "register_only": True,
                                 "moves": state["moves"]})  # fmt: skip
    if closed is not None and (not code or closed.get("done")):
        # Each hold this close released (303 R8): reported, never started, here.
        problems: list[str] = []
        try:
            closed["released"] = released_by(main, folder.name, problems)
        except Exception as e:  # noqa: BLE001 - the change has landed: a report never fails it
            closed["released"] = []
            problems.insert(0, f"couldn't read the holds it released: {e}")
        if problems:
            closed["released_problem"] = "; ".join(problems)
    if code and not (closed or {}).get("done") and folder.is_dir():
        plain = (closed or {}).get("refusals") or [
            f"sdlc.py close failed: run /sdlc:close {ident} by hand to see why"
        ]
        factory._record_land(root, folder, "stop", plain)
        _amend_record(root, folder)
    return factory.emit(closed or {"refusals": [said.strip()[-500:]]}, code)


def released_by(root: Path, closed: str, problems: list[str] | None = None) -> list[dict]:
    """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
    by name, whose `runs/held.md` names `closed` and has no id still waiting (`dep_states()`),
    as `change` and `approves` (None for a plain or spent hold), and, for an approving one,
    `starts` and `why` from `release_state()` on `start`'s reading of it (`_start_out()`); and
    `instructions`, the person's open lines in the supervisor ledger naming it (434 R11), each
    problem reading that ledger added to `problems`. Reads only, and starts nothing: the
    supervisor waiting on the hold, or the person, starts it."""
    base = factory._base(root)
    lines, said = factory.open_instructions(root, base)
    if problems is not None:
        problems += said
    found = []
    for name, t in sorted(factory.holding._change_trees(root).items()):
        folder = t["tree"] / factory.work_rel(t["tree"]) / name
        record = factory.holding.held_record(folder)
        if base is None or t["stage"] == "dropped" or record is None:
            continue
        if not any(factory.names_change(closed, i) for i in record["on"]):
            continue
        states = factory.holding.dep_states(root, base, record["on"], name)
        if any(s == "waits" for _, s, _ in states):
            continue
        approves = factory.holding.held_approves(folder)
        item: dict = {"change": name, "approves": approves,
                      "instructions": factory.instructions_naming(lines, name)}  # fmt: skip
        if approves:
            ident = factory.DIR_RE.match(name).group(1)
            start, _ = factory._start_out(t["tree"], ident, "build")
            state = (
                None
                if start["refusals"]
                else factory.holding.release_state(t["tree"], folder, start)
            )
            item["starts"] = bool(state and state["starts"])
            item["why"] = state["why"] if state else start["refusals"]
        found.append(item)
    return found


def _behind(root: Path) -> int:
    """How many commits the base branch has that the change's branch lacks: 0 when it hasn't
    moved, or when there is no base to count."""
    base = factory._base(root)
    count = factory._git(root, "rev-list", "--count", f"HEAD..refs/heads/{base}") if base else None
    return int(count) if count and count.isdigit() else 0


def _relanded_by_person(root: Path, folder: Path) -> str | None:
    """A change already committed for landing when a train the person began took it again (its
    entry's `relanded`, an earlier train having ejected it) lands as the person's: its commit's
    `Sdlc-Landed: by=auto` (or `autopilot`) is rewritten `by=person`, the line's other keys as
    they were, since this train's yes is the one that passed it (311 D2). Nothing else in the
    message moves; once rewritten, a rerun finds nothing to do. Why not, or None."""
    named = train_names(root, folder)
    if not named or named[0].get("by") != "person" or not named[1].get("relanded"):
        return None
    landed_by = re.compile(rf"^({re.escape(factory.LANDED)}: by=)(auto|autopilot)\b", re.M)
    message = factory._git(root, "log", "-1", "--format=%B")
    if message is None or not landed_by.search(message):
        return None
    text = landed_by.sub(r"\1person", message.strip()) + "\n"
    # `--only` with no paths rewrites the message alone: whatever is staged stays out, for
    # `_amend_record()` to refuse as a stray, never landed unreviewed under `by=person`.
    done = _git_run(
        root, ["commit", "-q", "--amend", "--only", "--cleanup=whitespace", "-F", "-"], input=text
    )
    if done.returncode:
        return f"the landing couldn't be recorded as the person's: {done.stderr.strip()[-300:]}"
    return None


# How a landed change was gated (484 R11), the last field of its `Sdlc-Landed` line.
GATE_KINDS = ("full", "reused", "rest", "train", "none")
GATE_FIELD_RE = re.compile(r" gate=\S*")


def _attempt_kind(exit_: str | None, scope: str | None) -> str:
    """A change's own covering attempt as a `gate=` kind: `reused` for a reused PASS, `rest` for
    a `land_rest` run, else `full` (484 R11)."""
    return "reused" if exit_ == "reused" else "rest" if scope == "land_rest" else "full"


def gate_kind(root: Path, folder: Path) -> str | None:
    """How change `folder`'s landing was gated (484 R11), from the passing attempt that covers it:
    in a train, the newest PASS among the gates it took part in (`_train_took_part()`), `train`
    when that one is on a later change's commit; outside one, the newest PASS in its own
    `build/land-<n>.gate.md`. With none, `none` when the base branch names no `[commands] check`
    (asked only then, 326), else None: no covering attempt to read."""
    named = train_names(root, folder)
    if named:
        took = _train_took_part(root, named[0], folder.name)
        tip = next((g for g in reversed(took) if g["verdict"] == "PASS"), None)
        if tip is not None:
            mine = tip["change"] == folder.name
            return _attempt_kind(tip["exit"], tip.get("scope")) if mine else "train"
    else:
        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
        attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
        tip = next((a for a in reversed(attempts) if a["verdict"] == "PASS"), None)
        if tip is not None:
            return _attempt_kind(tip["exit"], tip["scope"])
    base = named[0]["base"] if named else factory._base(root)
    return "none" if base is not None and factory._base_check(root, base) is None else None


def _landed_gate(root: Path, folder: Path) -> str | None:
    """`land --close`'s amend of the landing's record into its commit (`_amend_record()`), its
    `Sdlc-Landed:` line given `gate=<kind>` (`gate_kind()`) in the same amend, written last, any
    `gate=` before it replaced, the line's other keys as they were (484 R11). Read after the
    train's record is written, so git is asked nothing it wasn't already (326). A rerun that finds
    the field current changes nothing it wouldn't have, and with no kind to read the line is left
    as it is. Why not, or None."""
    kind = gate_kind(root, folder)
    message = factory._git(root, "log", "-1", "--format=%B") if kind else None
    found = re.search(rf"^{re.escape(factory.LANDED)}: .*$", message or "", re.M)
    text = None
    if found is not None:
        line = GATE_FIELD_RE.sub("", found.group(0)).rstrip() + f" gate={kind}"
        if line != found.group(0):
            text = (message[: found.start()] + line + message[found.end() :]).strip() + "\n"
    return _amend_record(root, folder, message=text)


def _untracked_outside(entries: list[tuple[str, str]], folder: Path, root: Path) -> list[str]:
    """The untracked paths in `_status_entries()`'s `entries` for worktree `root` outside change
    `folder` and `STATE_FILES`, but those the base branch ignores (`_base_ignored()`, 405): the
    files a fix at landing must tell apart, the builder's own new ones from strays (252), and what
    `_ship_args()` weighs at the landing (298 R7)."""
    found = _all_untracked_outside(entries, folder, root)
    ignored = _base_ignored(root, found)
    return [p for p in found if p not in ignored]


def _all_untracked_outside(entries: list[tuple[str, str]], folder: Path, root: Path) -> list[str]:
    """Every untracked path in `entries` for worktree `root` outside change `folder` and
    `STATE_FILES`, those the base ignores included. The folder is named by its resolved path, so a
    worktree reached through a symlink still leaves it out."""
    own = folder.resolve().relative_to(root.resolve()).as_posix() + "/"
    state = {f".sdlc/{name}" for name in STATE_FILES}
    return [p for xy, p in entries if xy == "??" and not p.startswith(own) and p not in state]


def _base_ignored(root: Path, paths: list[str]) -> set[str]:
    """Which of `paths` (root-relative, POSIX) the base branch's committed ignore rules ignore
    (405): every `.gitignore` in the base's tree, nested ones included, as git applies them,
    each written as the base holds it into a temporary directory that `git check-ignore
    --no-index` takes as its working tree. Never the worktree's own files, so a change can't
    widen its exemption; a file the branch's older rules list as untracked, yet the base ignores,
    can never land, and is left where it is, neither counted nor staged. Empty with no paths, no
    base, or any git step failing: the checks then refuse as before."""
    base = factory._base(root) if paths else None
    if base is None:
        return set()
    ref = f"refs/heads/{base}"
    listed = factory._git_z(root, "ls-tree", "-r", "-z", "--name-only", ref)
    rules = [p for p in listed or [] if p.rsplit("/", 1)[-1] == ".gitignore"]
    if not rules:
        return set()
    gitdir = factory._git(root, "rev-parse", "--absolute-git-dir")
    if not gitdir:
        return set()
    try:
        with tempfile.TemporaryDirectory() as scratch:
            where = Path(scratch)
            for rel in rules:
                code, text = factory._git_call(root, ("show", f"{ref}:{rel}"), "text")
                if code:
                    return set()
                (where / rel).parent.mkdir(parents=True, exist_ok=True)
                (where / rel).write_text(text, encoding="utf-8", newline="\n")
            # The repository's own git dir, read and never written, with the scratch directory as
            # its working tree: its ignore files are the base's alone, and `--no-index` reads no
            # index. Its `info/exclude` and `core.excludesFile` already hide what they match from
            # `git status`, so nothing they add is ever asked about.
            done = _git_run(
                where, ["check-ignore", "--no-index", "-z", "--stdin"],
                input="".join(f"{p}\0" for p in paths),
                env={"GIT_DIR": gitdir, "GIT_WORK_TREE": str(where)},
            )  # fmt: skip
    except OSError:
        return set()
    # 0: some ignored; 1: none; anything else is git failing.
    if done.returncode not in (0, 1):
        return set()
    return {p for p in done.stdout.split("\0") if p} & set(paths)


def _fix_of(state: dict, name: str) -> dict | None:
    """The fix a train stores for change `name`: on its own entry (289 R8), or, in a state written
    before each change kept its own, the one top-level `fix` when it names `name` (R10)."""
    mine = state["changes"].get(name) or {}
    if mine.get("fix"):
        return mine["fix"]
    old = state.get("fix")
    return old if old and old.get("change") == name else None


# ---------------------------------------------------------------- the landing train
#
# `/sdlc-factory:land` lands its batch as a train: each change committed in its worktree (`land`),
# then stacked on the one before it in `land-check`'s order (`resolve --onto`), the base branch's
# gate run once at the tip (`gate --land`), a red tip bisected by prefix and the change at fault
# ejected (`train --eject`), each moved change's landing round reviewed as today (`land-verdicts`),
# and the changes closed in order (`land --close`, which rebases each onto the base past the
# `Close` commits before it and runs `sdlc.py close`). `train` is the one reader of the train's
# state, `TRAIN_STATE` in the git common dir, never in a tree: each reading names the next step and
# writes the state file alone, with what it derived (a change's pre-train commit, a gate's record,
# a stacked tree that changed). Branches move only by `resolve --onto`, `land --close`, `--eject`
# and `--stop`, each printing its undo.


TRAIN_STATE = "sdlc-factory-train.json"


def train_path(root: Path) -> Path | None:
    where = factory._slot_dir(root)
    return where / TRAIN_STATE if where else None


def _log_train(root: Path, row: dict) -> None:
    """Append `row` to the train log (`factory.TRAIN_LOG`, 308 R4) in the git common dir: a
    train's `began`, then its `began` and `ended`. A row it can't write is lost, never a refusal:
    the log only measures."""
    where = factory._slot_dir(root)
    if where is None:
        return
    try:
        with (where / factory.TRAIN_LOG).open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row) + "\n")
    except OSError:
        pass


def write_train(root: Path, state: dict | None) -> None:
    """Write the train's state, or remove it (None): the train is over, and its end is logged
    (`_log_train()`) with the `began` of the state it removes."""
    path = train_path(root)
    if path is None:
        return
    if state is None:
        try:
            began = json.loads(path.read_text(encoding="utf-8")).get("began")
        except (OSError, ValueError, AttributeError):
            began = None
        path.unlink(missing_ok=True)
        if began:
            _log_train(root, {"began": began, "ended": factory._utc_now()})
        return
    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8", newline="\n")


def train_live(state: dict) -> list[str]:
    """The changes still in the train, in its order: neither ejected nor landed."""
    return [
        n for n in state["order"]
        if not state["changes"][n].get("ejected") and not state["changes"][n].get("landed")
    ]  # fmt: skip


def train_onto(state: dict, name: str) -> str | None:
    """What change `name` stacks on: the stacked commit of the live change before it, or, first
    in the train as it stands, `base_tip` (the base's tip at the start, the last landed change's
    stacked commit, or the base's tip after a move)."""
    live = train_live(state)
    before = live[: live.index(name)] if name in live else []
    return state["changes"][before[-1]]["stacked"] if before else state["base_tip"]


def _stacked(state: dict, name: str) -> bool:
    """Whether `name` sits where the train wants it: stacked, and on what it should stack on."""
    mine = state["changes"][name]
    onto = train_onto(state, name)
    return bool(mine.get("stacked")) and onto is not None and mine.get("on") == onto


def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:
    """The train under way and change `folder`'s entry in it, while it is live; else None."""
    state = factory.read_train(root)
    if state is None or folder.name not in train_live(state):
        return None
    return state, state["changes"][folder.name]


def persons_impact(root: Path, folder: Path) -> str | None:
    """The impact the person gave change `folder` at the landing, stored on its entry in the
    train under way (`train --begin --impact`, 275 R3); None when they gave none."""
    named = train_names(root, folder)
    return named[1].get("impact") if named else None


def _worktree_print(tree: Path, folder: Path) -> str | None:
    """A print of change `folder`'s worktree `tree` as a refusal leaves it (400 R7): sha256 over
    its `HEAD`, its `_status_entries()` and `git diff --binary HEAD`, the change's `runs/` left out
    of both, since every refusal rewrites `runs/land-step.md` and a reading writes into other
    changes' copies. None when git can't read one of them."""
    runs = folder.relative_to(tree).as_posix() + "/runs"
    head = factory._git(tree, "rev-parse", "HEAD")
    entries = _status_entries(tree)
    if not head or entries is None:
        return None
    try:
        diff = _git_run(tree, ["diff", "--binary", "HEAD", "--", ".", f":(exclude){runs}"],
                        binary=True)  # fmt: skip
    except OSError:
        return None
    if diff.returncode:
        return None
    digest = hashlib.sha256(f"{head}\0".encode())
    for xy, path in sorted(entries):
        if not path.startswith(runs + "/"):
            digest.update(f"{xy} {path}\0".encode())
    digest.update(b"\0" + diff.stdout)
    return digest.hexdigest()


def _train_fail(root: Path, folder: Path, why: str) -> None:
    """A landing command's refusal, told to the train that names the change, with its worktree's
    print (`failed_print`, `_worktree_print()`) and whether a rebase was under way
    (`failed_in_rebase`), any earlier retry forgotten (400 R7): its next reading ejects the change
    unless that print has changed since, and the rest of the train goes on (R8)."""
    named = train_names(root, folder)
    if named is None:
        return
    state, mine = named
    mine.update(failed=why, failed_print=_worktree_print(root, folder),
                failed_in_rebase=factory._rebasing(root), retried=None)  # fmt: skip
    write_train(root, state)


def _train_cleared(root: Path, folder: Path) -> None:
    """The step a landing command refused on, since done (a `resolve --continue` that finished, a
    commit made on a rerun): the train that names the change forgets the refusal, its print and
    any retry (400 R7, R10), and the fault its reading made of it, so its next reading goes on
    (279). Read afresh, and only while the
    change is live: an ejection, the person's choice, is never undone."""
    named = train_names(root, folder)
    if named is None:
        return
    state, mine = named
    if not mine.get("failed") and mine.get("fault_cause") != "refusal" and not mine.get("retried"):
        return
    mine.update(failed=None, failed_print=None, failed_in_rebase=None, retried=None)
    if mine.get("fault_cause") == "refusal":
        mine["fault"], mine["fault_cause"] = None, None
    write_train(root, state)


def _stacked_now(root: Path, folder: Path, state: dict, mine: dict) -> None:
    """A stack that finished: the change sits on what it was stacking onto."""
    mine["on"], mine["stacking"] = mine["stacking"], None
    mine["stacked"] = factory._git(root, "rev-parse", "HEAD")
    write_train(root, state)


def _is_ancestor(root: Path, older: str, newer: str) -> bool:
    return (
        bool(older and newer)
        and factory._git(root, "merge-base", "--is-ancestor", older, newer) is not None
    )


def _tree_changed(root: Path, a: str, b: str, name: str | None = None) -> bool:
    """Whether commits `a` and `b` differ outside `.sdlc/work/`: a fix amended into a stacked
    change, which what is above it must re-stack on; never the records, nor the `Close` commits'
    removals, which a rebase past them brings. With change `name`, a difference in its own
    `checks.md`, `plan.md` or `intent.md` is one too, the landing's fix to them (418); asked in a
    call of its own, since an exclude pathspec wins over a path named beside it."""
    work = factory.work_rel(root)
    args = ("diff", "--quiet", a, b, "--", ".", f":(exclude){work}")
    if factory._git_call(root, args, "text")[0] == 1:
        return True
    if name is None:
        return False
    own = [f"{work}/{name}/{f}" for f in ("checks.md", "plan.md", "intent.md")]
    return factory._git_call(root, ("diff", "--quiet", a, b, "--", *own), "text")[0] == 1


def register_only(root: Path, old: str, new: str, live: list[dict]) -> bool:
    """Whether the base moved from `old` to `new` by the register alone (270): `new` descends
    from `old`, their trees differ in `INBOX` or nowhere (the gate tests a tree, so a commit and
    its revert, or a `Drop` record, change nothing it could see), and no live change's own commits
    (`on`..`stacked`) touch the register, whose conflict only `resolve --onto` handles. False
    when git fails."""
    register = factory.INBOX.as_posix()
    if not _is_ancestor(root, old, new):
        return False
    moved = _z_listing(root, "diff", "--name-only", "--no-renames", "-z", old, new)
    if moved is None or any(p != register for p in moved):
        return False
    for mine in live:
        if mine.get("on") and mine.get("stacked"):
            own = _z_listing(root, "diff", "--name-only", "-z", mine["on"], mine["stacked"],
                             "--", register)  # fmt: skip
            if own != []:
                return False
    return True


def _train_took_part(root: Path, state: dict, name: str) -> list[dict]:
    """The train's gates change `name` took part in: those whose gated commit has its stacked
    commit as an ancestor, itself included."""
    stacked = state["changes"][name].get("stacked")
    return [g for g in state["gates"] if stacked and _is_ancestor(root, stacked, g["commit"])]


def train_record(state: dict, name: str, gates: list[dict]) -> str:
    """`runs/land-train.md`: the change's place in the train, what it stacked on, the tip's gate
    (verdict, commit, the change folder whose gate file holds it) and each gate it took part in."""
    order = state["order"]
    k, n = order.index(name) + 1, len(order)
    before = [c for c in order[: k - 1] if not state["changes"][c].get("ejected")]
    lines = [f"# {name} — landing train", "", f"TRAIN: {k} of {n}"]
    lines.append(f"STACKED ON: {before[-1] if before else state['base']}")
    tip = next((g for g in reversed(gates) if g["verdict"] == "PASS"), None)
    if tip:
        lines.append(f"TIP GATE: PASS {tip['commit'][:12]} {tip['file']}")
    if tip and (said := _gate_reused(tip)):
        # The round attempt the tip's gate stood on (484 R6); never a `GATE:` line.
        ran = f" then {said['ran']}" if said["ran"] else ""
        lines.append(f"REUSED GATE: {said['from']} attempt {said['attempt']} tree "
                     f"{said['tree'][:12]}{ran}")  # fmt: skip
    lines += [f"GATE: {g['prefix']} {g['verdict']} {g['commit'][:12]} {g['file']}" for g in gates]
    return "\n".join(lines) + "\n"


def _write_train_record(root: Path, folder: Path, state: dict, name: str) -> None:
    text = train_record(state, name, _train_took_part(root, state, name))
    (folder / factory.LAND_TRAIN).parent.mkdir(parents=True, exist_ok=True)
    (folder / factory.LAND_TRAIN).write_text(text, encoding="utf-8", newline="\n")


def landed_tip(body: str, intent: str) -> bool:
    """Whether a branch tip is a landing's commit, from its message and its `intent.md` there:
    `Sdlc-Landed:` on a line of the message, and the intent at `stage: shipped`. A tip with no
    intent is "" and never one. `_landing_commit()` reads a tip by it, and `sdlc`'s status and
    board a change a train put back (487); `factory_records.py` holds the same source, reading
    the factory's names as its own. Pure."""
    if f"\n{factory.LANDED}: " not in "\n" + body.strip():
        return False
    return factory.frontmatter(intent.strip()).get("stage") == "shipped"


def _landing_commit(tree: Path, name: str) -> str | None:
    """The branch's tip when it is the landing's commit (`Sdlc-Landed:` on it, its intent
    shipped), else None. The tip's message and its intent come from one `git show` (407), split
    at the `%x00` after the message; a tip with no intent fails it, which is None either way."""
    head = factory._git(tree, "rev-parse", f"refs/heads/{name}")
    if not head:
        return None
    path = f"{head}:{factory.work_rel(tree)}/{name}/intent.md"
    code, out = factory._git_call(tree, ("show", "-s", "--format=%B%x00", head, path), "text")
    if code != 0:
        return None
    body, _, intent = out.partition("\0")
    return head if landed_tip(body, intent) else None


def _put_back(tree: Path, folder: Path, mine: dict) -> tuple[str | None, str | None]:
    """A change's branch back at its pre-train commit (`_back_to()`: before `train --begin` moved
    it, 422), `git reset --keep`, its records from the
    train's attempt (the gate files, its landing round, its steps) checked out into its folder
    for the caller to record over and amend in: the undo, and why it couldn't."""
    if factory._rebasing(tree):
        factory._git(tree, "rebase", "--abort")
    head = factory._git(tree, "rev-parse", "HEAD") or ""
    back = _back_to(mine)
    if not back or head == back:
        return None, None
    _amend_record(tree, folder)  # dirty records into the stacked commit, so the reset is clean
    kept = factory._git(tree, "rev-parse", "HEAD") or head
    done = _git_run(tree, ["reset", "-q", "--keep", back])
    if done.returncode:
        return None, f"git reset --keep {back[:12]} refused: {done.stderr.strip()[-300:]}"
    rel = folder.relative_to(tree).as_posix()
    factory._git(tree, "checkout", "-q", kept, "--", rel)
    marker = folder / "runs" / "land-resolved"
    if marker.is_file():
        first = marker.read_text(encoding="utf-8").splitlines()[:1]
        if first == [f"land-{factory.land_round(folder)}"]:
            marker.unlink()  # the resolution it names went with the stacked commit
    return f"git reset --keep {kept}", None


def cmd_train(
    root: Path,
    begin: list[str] | None = None,
    by: str | None = None,
    eject: str | None = None,
    stop: bool = False,
    run: bool = False,
    cancel: bool = False,
    impacts: list[str] | None = None,
) -> int:
    """The landing train. `--begin <NNN…> --by auto|person` starts one over the named ready
    changes in `ready`'s order, refused while one is under way (R19), with the person's own
    impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3). The plain
    reading names the step the skill takes next and the change it is for, writing the state file
    alone: `commit` (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve
    <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
    train-resolve`, then `resolve --continue`, the agent skipped when `replayed` or `retried`),
    `gate` (`gate <NNN> --land`, at the tip or a bisected prefix), `eject` (`train --eject <NNN>`,
    with its `reason` and `cause`: `gate`, `review` or `refusal`, a refusal read again at its step
    once its worktree's print has changed, 400 R8), `accept`, `review`, `arbitrate` and
    `mend` (as `land-verdicts` names them, in `verdict`), `close` (`land <NNN> --close`), `stop`
    (`train --stop`, with its `reason`) or `done`.
    `--eject` puts the change at fault back at its pre-train commit, its records and the reason
    amended in (its kept resolution with them on a gate's fault, removed on any other, and an
    unmade fix a state from before 456 stored carried, `runs/land-fix-carried`, 400 R2, 456 R21),
    and the rest re-stack; `--stop` puts every change not landed back, each such fix carried the
    same way, and ends the train (R11).
    `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding the run lock;
    `--cancel` asks a running loop to stop after the step in flight. While a loop runs, `--run`,
    `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`, writing
    nothing, but in the loop's own children (`TRAIN_RUN_ENV`). Each call keeps git's answers for
    itself alone (`factory.memo_call`, 310, 388 R1): each fact asked once, nothing kept past its
    return, and `--run`'s loop none at all (`factory.git_memo_off()`)."""
    return _train_command(root, begin, by, eject, stop, run, cancel, impacts)


def _train_command(
    root: Path,
    begin: list[str] | None = None,
    by: str | None = None,
    eject: str | None = None,
    stop: bool = False,
    run: bool = False,
    cancel: bool = False,
    impacts: list[str] | None = None,
) -> int:
    trees = factory.worktrees(root)
    main = trees[0][0] if trees else root
    cfg, _ = factory.load_config(main)
    if cancel:
        return _train_cancel(main)
    if (run or not factory.loop_marker(TRAIN_RUN_ENV)) and train_running(main):
        if begin or eject or stop or run:
            return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)
        return factory.emit({"under_way": factory.read_train(main) is not None, "running": True})
    if run:
        return _train_run(main)
    if begin:
        return _train_begin(main, cfg, begin, by, impacts)
    state = factory.read_train(main)
    if state is None:
        if eject or stop:
            return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
        return factory.emit({"under_way": False, "next": None})
    if eject:
        return _train_eject(main, state, eject)
    if stop:
        return _train_stop(main, state)
    return _train_reading(main, cfg, state)


def _train_begin(
    main: Path,
    cfg: dict,
    idents: list[str],
    by: str | None,
    impacts: list[str] | None = None,
) -> int:
    if why := factory.by_refusal(main, by):
        return factory.emit({"refusals": [why]}, 1)
    if (state := factory.read_train(main)) is not None:
        live = ", ".join(train_live(state)) or "nothing left"
        why = (f"a train is under way ({live}): run train to resume it, or train --stop to put "
               "its changes back")  # fmt: skip
        return factory.emit({"refusals": [why]}, 1)
    if by not in factory.BY_VALUES:
        return factory.emit({"refusals": ["train --begin needs --by auto|person|autopilot"]}, 1)
    base = factory._base(main)
    if base is None:
        return factory.emit(
            {"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1
        )
    picked = [
        r
        for r in factory.parking.ready(main)
        if any(factory.names_change(r["change"], i) for i in idents)
    ]
    unmatched = [i for i in idents if not any(factory.names_change(r["change"], i) for r in picked)]
    if unmatched:
        return factory.emit({"refusals": [f"not ready to land: {', '.join(unmatched)}"]}, 1)
    given, why = _persons_impacts(picked, by, impacts or [])
    if why:
        return factory.emit({"refusals": [why]}, 1)
    tip = factory._git(main, "rev-parse", f"refs/heads/{base}") or ""
    # The landing round each change already has, from an earlier train: this train never judges
    # a change by that round's replies (`_fresh_round()` opens a new one).
    before, approved = {}, {}
    for r in picked:
        tree = Path(r["worktree"])
        folder = tree / factory.work_rel(tree) / r["change"]
        before[r["change"]] = factory.land_round(folder)
        # What the person's yes covered of its acceptance checks (185 R1): the file's hash, and
        # each check as the parser that runs them reads it. Where preflight can't be read, this
        # records `checks: []` beside the hash, which is safe: every check then counts as changed.
        sha = checks_sha(folder)
        # And the findings its question listed (479 R7): only those does `land --by person` tick.
        saw = [f["id"] for f in open_findings(factory.read_ledger(folder))]
        approved[r["change"]] = {"checks_sha": sha,
                                 "checks": _checks_now(folder, tree)[0] if sha else [],
                                 "findings": saw}  # fmt: skip
    state = {
        "base": base, "by": by, "order": [r["change"] for r in picked],
        "changes": {
            r["change"]: {"worktree": r["worktree"], "pre": None, "on": None, "stacked": None,
                          "stacking": None, "landed": None, "ejected": None, "failed": None,
                          "fault": None, "rounds_before": before[r["change"]],
                          "relanded": _landing_commit(Path(r["worktree"]), r["change"]) is not None,
                          **approved[r["change"]],
                          **({"impact": given[r["change"]]} if r["change"] in given else {})}
            for r in picked
        },
        "base_tip": tip, "expected": tip, "moves": 0, "register_moves": 0, "gates": [],
        "ejections": [],
        "began": factory._utc_now(),
    }  # fmt: skip
    # Each far-behind change's undo is in the state before its branch moves (422).
    brought, left = _bring_up_behind(main, cfg, state, picked, base)
    if len(left) == len(picked):
        # Nothing moved, and no train began: the provisional state goes, logged as no train.
        if path := train_path(main):
            path.unlink(missing_ok=True)
        return factory.emit({"refusals": list(left.values())}, 1)
    # A far-behind change git couldn't bring up to date is left out from the start, as ejected
    # on a refusal: nothing was stacked or committed, so there is nothing to put back (415).
    for name, reason in left.items():
        state["changes"][name]["ejected"] = reason
        state["ejections"].append({"change": name, "reason": reason, "cause": "refusal",
                                   "first": False})  # fmt: skip
    write_train(main, state)
    _log_train(main, {"began": state["began"]})
    out = {"state": "begun", "order": state["order"], "by": by, "base": base, "tip": tip}
    if brought or left:
        out["brought_up"] = brought
        out["left_out"] = [{"change": n, "reason": why} for n, why in left.items()]
    return factory.emit(out)


def _bring_up_behind(
    main: Path, cfg: dict, state: dict, picked: list[dict], base: str
) -> tuple[dict[str, str], dict[str, str]]:
    """Each picked change at or past `[land] behind` commits behind `base` (`_behind_base()`),
    brought up to date in its worktree before the train's first stack, by `fresh`'s own move
    (`factory.fresh_branch()`), so its conflicts are settled once, by git (415). The landing's
    question names it (`BEHIND_SAID`). Before any branch moves, each one's entry in `state`
    records `moved`: the commit it was at (`from`) and the undo, `sdlc.py base`'s own, and the
    state is written, so a begin killed part way leaves the record `--stop` and the person can
    use; each move then records `fresh`'s own state and undo, written again (422). `fresh`'s
    state by change, and why by change for one it refused: a conflict git can't settle, aborted
    and left as it was for the person, never resolved by an agent."""
    bound = cfg["land"].get("behind", factory.DEFAULTS["land"]["behind"])
    due = [r for r in picked if _behind_base(Path(r["worktree"]), base)[0] >= bound]
    for r in due:
        tree = Path(r["worktree"])
        head = factory._git(tree, "rev-parse", "HEAD") or ""
        state["changes"][r["change"]]["moved"] = {
            "from": head, "undo": f"git -C {tree} reset --keep {head}", "state": None,
        }  # fmt: skip
    if due:
        write_train(main, state)
    brought, left = {}, {}
    for r in due:
        moved = state["changes"][r["change"]]["moved"]
        done, undo, why = factory.fresh_branch(Path(r["worktree"]), r["change"], base)
        if why:
            left[r["change"]] = f"couldn't be brought up to date on {base}: {why}"
            moved.update(state="refused", undo=None)
        else:
            brought[r["change"]] = done
            moved.update(state=done, undo=undo or moved["undo"])
        write_train(main, state)
    return brought, left


def _back_to(mine: dict) -> str | None:
    """The commit a put-back returns change `mine` to: the one it had before `train --begin`
    moved it (`moved`, 422) when that was its own landing commit (`relanded`), so the move is
    undone with the rest; else its pre-train commit, `pre`. A change committed only after its
    move has no commit before the move to go back to that holds its work."""
    moved = mine.get("moved") or {}
    if moved.get("from") and moved.get("state") != "refused" and mine.get("relanded"):
        return moved["from"]
    return mine.get("pre")


def _persons_impacts(
    picked: list[dict], by: str | None, impacts: list[str]
) -> tuple[dict[str, str], str | None]:
    """The impacts the person gave at the landing (275 R3), each `<NNN>=<part>`, by change: only
    on `--by person`, each change in the batch, each part one of `IMPACTS`, one part a change.
    One equal to the approver's (`read_impact()`) is no change, and left out. Or why not."""
    if impacts and by != "person":
        return {}, ("train --begin --impact needs --by person: an impact is given in the person's "
                    "yes")  # fmt: skip
    given: dict[str, str] = {}
    for item in impacts:
        ident, _, part = item.partition("=")
        if part not in factory.IMPACTS:
            return {}, f"--impact {item}: {part!r} isn't one of {', '.join(factory.IMPACTS)}"
        at = next((r for r in picked if factory.names_change(r["change"], ident)), None)
        if at is None:
            return {}, f"--impact names {ident}, which isn't in the batch"
        if given.setdefault(at["change"], part) != part:
            return {}, f"--impact gives {at['change']} two impacts: {given[at['change']]}, {part}"
    out = {}
    for name, part in given.items():
        tree = Path(next(r["worktree"] for r in picked if r["change"] == name))
        if read_impact(tree / factory.work_rel(tree) / name) != part:
            out[name] = part
    return out, None


def _change_checkouts(main: Path) -> dict[str, Path]:
    """Each change's checkout by its branch, one mid-rebase included (its HEAD detached, its
    branch read from the rebase's own state, `current_branch()`), which `worktrees()` leaves out.
    A checkout's branch is the one the same `worktree list` names (407, as `sdlc.py`'s
    `_change_trees()`), `current_branch()` asked only where it names none; a checkout whose folder
    is gone has none, as git run in it had."""
    found = {}
    listed = dict(factory.worktrees(main))
    for path in factory._all_checkouts(main):
        if not path.is_dir():
            continue
        branch = listed[path] if path in listed else factory.current_branch(path)
        if factory.DIR_RE.match(branch):
            found[branch] = path
    return found


def _train_reading(main: Path, cfg: dict, state: dict) -> int:
    base = state["base"]
    trees = _change_checkouts(main)
    out: dict = {
        "under_way": True, "next": None, "change": None, "worktree": None, "by": state["by"],
        "base": base, "order": state["order"], "live": train_live(state),
        "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
        "ejected": [{"change": e["change"], "reason": e["reason"],
                     "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
        "moves": state["moves"], "register_moves": state.get("register_moves", 0),
        "limit": cfg["land"]["moves"], "gates": len(state["gates"]),
        "ungated": _ungated(main, base), "problems": [],
    }  # fmt: skip

    def done(step: str, name: str | None = None, **more) -> int:
        tree = trees.get(name) if name else None
        if name and step not in ("eject", "stop"):
            _train_waits(state, trees, name)
        out.update(next=step, change=name, worktree=str(tree) if tree else None, **more)
        out["changes"] = {
            n: {k: c.get(k) for k in ("pre", "on", "stacked", "landed", "ejected", "failed")}
            for n, c in state["changes"].items()
        }
        write_train(main, None if step == "done" else state)
        return factory.emit(out)

    def stopping(why: str) -> int:
        state["stop_reason"] = why
        out["problems"].append(why)
        return done("stop", reason=why)

    def ejecting(name: str, why: str, cause: str) -> int:
        """The change at fault, and why (R16): `gate`, the first red prefix's last change;
        `review`, a landing round that stops; `refusal`, a landing command's own."""
        state["changes"][name].update(fault=why, fault_cause=cause)
        return done("eject", name, reason=why, cause=cause)

    live = train_live(state)
    if not live:
        return done("done")
    if state["moves"] > cfg["land"]["moves"]:
        return stopping(
            f"{base} moved {state['moves']} times while the train landed, past [land] moves = "
            f"{cfg['land']['moves']}: run /sdlc-factory:land again"
        )
    # 1. Every change committed, in order, each in its worktree.
    for name in live:
        mine, tree = state["changes"][name], trees.get(name)
        if tree is None:
            return stopping(f"{name}'s worktree is gone: close or drop it by hand")
        mine["worktree"] = str(tree)
        folder = tree / factory.work_rel(tree) / name
        if mine.get("failed"):
            # A refusal whose worktree changed since is retried at its step (400 R8): the step's
            # own checks re-check its cause. With nothing changed, or no print to compare (R11),
            # it is the person's to leave out.
            now = _worktree_print(tree, folder) if mine.get("failed_print") else None
            if now is None or now == mine["failed_print"]:
                said = ": nothing in its worktree changed since it refused" if now else ""
                return ejecting(name, mine["failed"] + said, "refusal")
            mine.update(failed=None, failed_print=None, retried=bool(mine.get("failed_in_rebase")),
                        failed_in_rebase=None)  # fmt: skip
            if mine.get("fault_cause") == "refusal":
                mine.update(fault=None, fault_cause=None)
        head = _landing_commit(tree, name)
        if head is None:
            ready_ = _land_readiness(tree, folder, state["by"])
            if ready_["refusal"]:
                return ejecting(name, ready_["refusal"], "refusal")
            return done("commit", name, before=ready_["before"])
        if mine.get("pre") is None and patch_unamended(tree, folder):
            # A change put back with a done patch round: `land` amends it into the landing commit
            # before `pre` is set, so a later put-back keeps it (456 R18).
            return done("commit", name, before=[])
        if mine.get("pre") is None:
            mine["pre"] = head
            mine["on"] = factory._git(tree, "merge-base", f"refs/heads/{base}", head)
    # 2. Each stacked on the one before it. A fix a state from before 456 stored is never made: the
    # reading stops on it once its change sits there, before any gate (R21).
    for name in live:
        mine, tree = state["changes"][name], trees[name]
        if factory._rebasing(tree):
            n = factory.land_round(tree / factory.work_rel(tree) / name)
            # `retried`: a refused `--continue` whose cause was removed in this same rebase, whose
            # resolution is already written (400 R10).
            return done("resolve", name, files=factory._conflicted(tree), round=n,
                        replayed=bool(mine.get("replayed")),
                        retried=bool(mine.get("retried")))  # fmt: skip
        onto = train_onto(state, name)
        head = factory._git(tree, "rev-parse", f"refs/heads/{name}") or ""
        if not _stacked(state, name):
            if mine.get("on") == onto and not mine.get("stacked"):
                _fresh_round(tree / factory.work_rel(tree) / name, mine)
                mine["stacked"] = head  # already there: it never moved
            else:
                return done("stack", name, onto=onto)
        elif head != mine["stacked"] and _tree_changed(tree, mine["stacked"], head, name):
            mine["stacked"] = head  # a fix amended in: what is above re-stacks on it
        fix = _fix_of(state, name)
        if fix and not fix.get("done"):
            return stopping(UNMADE_FIX.format(name=name, ask=fix["ask"], id=name.split("-")[0]))
    # 3. The gate, once at the tip; a red tip bisected. Then the build, once at the tip, when a
    # change calls for it (185 R13).
    gate = _train_gate(main, cfg, state, trees) or _train_build(main, state, trees)
    if reused := state.pop("reused", None):
        out["reused"] = reused  # said once, in the reading that reused it (427)
    if reused := state.pop("gate_reused", None):
        out["gate_reused"] = reused  # and a gate's, once (484 R6)
    write_train(main, state)  # the gates read, for `_land_gate_state()` under `land_verdict()`
    if gate is not None:
        if gate["next"] == "stop":
            return stopping(gate["reason"])
        if gate["next"] == "eject":
            return ejecting(gate["change"], gate["reason"], "gate")
        return done(gate["next"], gate.get("change"), **{
            k: v for k, v in gate.items() if k not in ("next", "change")
        })  # fmt: skip
    # 4. Each moved change's landing round, as `land-verdicts` reads it.
    for name in train_live(state):
        tree = trees[name]
        folder = tree / factory.work_rel(tree) / name
        n = factory.land_round(folder)
        if not n:
            continue
        verdict = land_verdict(tree, folder, cfg, n)
        if verdict["next"] == "pass":
            continue
        if verdict["next"] == "stop":
            return ejecting(name, "; ".join(verdict["problems"]), "review")
        if verdict["next"] == "accept":
            # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
            cleared = checks_clearance(tree, folder, state["changes"][name])
            shown = {"clear": cleared["clear"], "why": cleared["why"]}
            return done(cleared["step"], name, verdict=verdict, checks=shown)
        return done(verdict["next"], name, verdict=verdict)
    # 5. Closed in order.
    return done("close", train_live(state)[0])


def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:
    """As the train turns to change `name`, each committed live change after it records the step
    `wait` (`_record_land()`), naming the live change before it: `stack on` it while it isn't
    stacked, `close after` it once it is. A change mid-rebase, or whose record is a stop, is left
    as it is. For the board alone: the train never reads the record."""
    live = train_live(state)
    if name not in live:
        return
    for i in range(live.index(name) + 1, len(live)):
        other, tree = live[i], trees.get(live[i])
        if tree is None or not state["changes"][other].get("pre") or factory._rebasing(tree):
            continue
        folder = tree / factory.work_rel(tree) / other
        try:
            old = factory.read_land_step((folder / factory.LAND_STEP).read_text(encoding="utf-8"))
        except OSError:
            old = None
        if old and old["step"] in ("stop", "eject"):
            continue
        verb = "close after" if _stacked(state, other) else "stack on"
        factory._record_land(tree, folder, "wait", waits=f"{verb} {live[i - 1]}")


def train_gating(root: Path, folder: Path, step: str) -> None:
    """As change `folder` is gated (`step` `gate`) or built (`build`) at a landing, in its checkout
    `root`, each live change before it in the train records the same step (`_record_land()`,
    470), with its own `TRAIN: k of n`: the gate runs on the stack up to it, the tip's or a
    bisected prefix's (`_train_gate()`, `_train_build()`), so every change in that prefix is at
    that step. Each checkout is the one the train began with (its state's `worktree`), and none is
    mid-rebase: the reading stops on a rebase before any gate. A change not stacked where the
    train wants it, whose checkout is gone, or whose record is a stop, is left as it is, as are
    those after it. Each is written from `root`: what `_record_land()` reads there, the train's
    state in the git common dir and the base branch's `[land]`, is the same from any checkout, and
    git is asked nothing more per change. For the board alone: the train never reads the
    record."""
    named = train_names(root, folder)
    if named is None:
        return
    state = named[0]
    live = train_live(state)
    for other in live[: live.index(folder.name)]:
        where = state["changes"][other].get("worktree")
        if not where or not _stacked(state, other):
            continue
        mine = Path(where) / factory.work_rel(Path(where)) / other
        try:
            old = factory.read_land_step((mine / factory.LAND_STEP).read_text(encoding="utf-8"))
        except OSError:
            old = None
        if not mine.is_dir() or (old and old["step"] in ("stop", "eject")):
            continue
        factory._record_land(root, mine, step)


def _ungated(main: Path, base: str) -> str | None:
    """Why the train gates nothing, or None while the base branch names a `[commands] check`
    (217 R6): read from the base branch each time, never stored in the train's state."""
    if factory._base_check(main, base) is not None:
        return None
    return f"{base}'s .sdlc/config.toml names no [commands] check"


def _train_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
    """`_named_gate()`'s step, but that a `gate` it names on a change whose round gate passed on
    the tree that lands (`reusable_gate()`, 484) is settled: a full-scope one by a reused PASS
    (`_reuse_gate()`), read back as the prefix's verdict, and the step named again; a round-scope
    one, when `land_rest_for()` gives one, names it in the step's `rest`, which `gate --land` runs
    in `check`'s place. Each reuse settles a prefix, so the loop ends. A folder the leak scan
    refuses (`leak_lines()`, 484 D6) is never reused: its `gate` is named, and is red."""
    for _ in range(len(train_live(state)) + 1):
        step = _named_gate(main, cfg, state, trees)
        if step is None or step["next"] != "gate":
            return step
        name = step["change"]
        found = reusable_gate(state, name)
        if found is None:
            return step
        tree = trees[name]
        if found["scope"] == "full" and leak_lines(tree, tree / factory.work_rel(tree) / name):
            return step
        if found["scope"] != "full":
            if rest := land_rest_for(trees[name], state["base"], found):
                step["rest"] = rest[0]
            return step
        if why := _reuse_gate(trees[name], name, state["changes"][name]["stacked"], found):
            return {"next": "stop", "reason": why}
    return step


def _named_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
    """The gate's step, or None when the tip is green or no gate is due: `gate` at the tip (no
    attempt on the stack as it stands), `gate` at a bisected prefix, `eject` of the change at
    fault (the last of the first red prefix), or `stop` when the first change is ejected twice
    in a row, the base's own check being the likelier fault. The green prefix `g` and red prefix
    `r` come from the recorded gates still valid for the stack: each prefix's gated commit is its
    change's stacked commit."""
    base = state["base"]
    if factory._base_check(main, base) is None:
        return None
    live = train_live(state)
    m = len(live)
    # A train of one is gated too, even one that never moved (217): its build's gate ran on the
    # uncommitted tree, perhaps on an older base, never on the commit that lands.
    if forged := _read_gates(main, state, trees):
        return {"next": "stop", "reason": _forged_reason(forged)}
    verdicts: dict[int, dict] = {}
    for i, name in enumerate(live):
        stacked = state["changes"][name].get("stacked")
        for g in state["gates"]:
            if g["change"] == name and g["commit"] == stacked:
                verdicts[i + 1] = g  # newest last
    green = max([0, *(p for p, g in verdicts.items() if g["verdict"] == "PASS")])
    reds = [p for p, g in verdicts.items() if g["verdict"] != "PASS" and p > green]
    red = min(reds) if reds else None
    if red is None:
        if green == m:
            return None
        return {"next": "gate", "change": live[m - 1], "prefix": m, "of": m}
    if red == green + 1:
        fault = live[red - 1]
        g = verdicts[red]
        reason = (f"the gate failed on the stack up to {fault} (exit {g['exit']}), in "
                  f"{g['file']}")  # fmt: skip
        last = state["ejections"][-1:]
        if red == 1 and last and last[0].get("first") and last[0]["change"] != fault:
            return {
                "next": "stop",
                "reason": (
                    f"the first change is at fault twice in a row ({last[0]['change']}, then "
                    f"{fault}): {base}'s own check is the likelier fault; {reason}"
                ),
            }
        return {"next": "eject", "change": fault, "reason": reason, "prefix": red}
    p = (green + red) // 2
    return {"next": "gate", "change": live[p - 1], "prefix": p, "of": m, "green": green, "red": red}


def build_due(tree: Path, base: str) -> bool:
    """Whether the change in `tree` calls for the base branch's `[commands] build` (185 R12), as
    `/sdlc:ship` would run it on the same change built by hand: the base branch sets it, and its
    `build_when` is unset, matches a path the change touches (`_changed_paths()`, by `re.search`),
    or isn't a valid regex, which errs towards running; or a path it touches is on the base
    branch's `[review] sensitive`. All of it read from the base branch, never the checkout."""
    if factory._base_command(tree, base, "build") is None:
        return False
    when = factory._base_command(tree, base, "build_when")
    if when is None:
        return True
    paths = factory._changed_paths(tree, base)
    try:
        pattern = re.compile(when)
    except re.error:
        return True
    return any(pattern.search(p) for p in paths) or bool(
        factory.risk_paths(paths, factory._sensitive(tree, base))
    )


def _train_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    """The build's step, after the tip's gate is green or none is due (185 R13, R14): None when
    the base branch names no `[commands] build`, no live change calls for it (`build_due()`), or a
    PASS sits on a commit that has the tip's stacked commit as an ancestor, which covers every
    change stacked under it, as a gate's PASS does, or an earlier landing's green build is reused
    for it (`_reusable_build()`, 427), noted in the state's `reused` for the reading; `build` at
    the tip when no attempt sits on its stacked commit; `stop` when the last one there is red.
    Never bisected: a slow build that needs what no change caused is the person's to read."""
    base = state["base"]
    live = train_live(state)
    if factory._base_command(main, base, "build") is None:
        return None
    if not any(build_due(trees[name], base) for name in live):
        return None
    if forged := _read_builds(main, state, trees):
        return {"next": "stop", "reason": _forged_reason(forged)}
    tip = live[-1]
    stacked = state["changes"][tip].get("stacked")
    builds = state["builds"]
    if any(b["verdict"] == "PASS" and _is_ancestor(main, stacked, b["commit"]) for b in builds):
        return None
    mine = [b for b in builds if b["commit"] == stacked]
    if not mine:
        found = _reusable_build(main, state, trees)
        if found is None:
            return {"next": "build", "change": tip}
        if why := _reuse_build(trees[tip], tip, stacked, found):
            return {"next": "stop", "reason": why}
        _read_builds(main, state, trees)
        state["reused"] = {"change": tip, "from": f"land-{found['round']}",
                           "attempt": found["attempt"], "build": found["commit"][:16]}  # fmt: skip
        return None
    last = mine[-1]
    return {"next": "stop", "reason": (
        f"the build failed on the train's tip, {tip} (exit {last['exit']}), in {last['file']}: "
        "it isn't bisected; read it, then rerun /sdlc-factory:land"
    )}  # fmt: skip


# A reused build's attempt says where it came from on this line (427).
REUSED_RE = re.compile(r"^Reused: ")


def _stack_matches(tree: Path, commit: str, base_tip: str, live: list[str]) -> bool:
    """Whether `commit` is the train's stack as it stands (427): exactly `len(live)` commits above
    `base_tip`, the same base commit, the one `k` from the top bringing change `live[-1 - k]`'s
    folder in (its `intent.md` there and not in the commit below): the same changes in the same
    order. False whenever git can't say, which runs the build."""
    m, work = len(live), factory.work_rel(tree)
    if factory._git(tree, "rev-list", "--count", f"{base_tip}..{commit}") != str(m):
        return False
    if factory._git(tree, "rev-parse", "--verify", "--quiet", f"{commit}~{m}") != base_tip:
        return False

    def has(at: str, name: str) -> bool:
        spec = f"{at}:{work}/{name}/intent.md"
        return factory._git_call(tree, ("cat-file", "-e", spec), "text")[0] == 0

    return all(
        has(f"{commit}~{k}", name) and not has(f"{commit}~{k + 1}", name)
        for k, name in enumerate(reversed(live))
    )


def _reusable_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    """An earlier landing's green build the train's tip may reuse (427), or None, which runs it:
    a PASS that ran (never itself a reuse) in the tip change's vouched `build/land-<k>.build.md`,
    newest first, by the base branch's `[commands] build` as it stands, on a commit git still
    holds whose stack matches the tip's (`_stack_matches()`: the same base commit, the same
    changes in the same order), every path it differs from the tip's stacked commit in outside
    the change folders (as `build_due()` reads a change) missed by the base branch's `build_when`
    and `[review] sensitive`. None when `build_when` is unset or no valid regex, as `build_due()`
    errs. `{round, attempt, commit, command}`."""
    base, live = state["base"], train_live(state)
    tip = live[-1]
    tree, stacked, base_tip = trees[tip], state["changes"][tip].get("stacked"), state["base_tip"]
    when = factory._base_command(main, base, "build_when")
    command = factory._base_command(main, base, "build")
    if not (when and command and stacked and base_tip):
        return None
    try:
        pattern = re.compile(when)
    except re.error:
        return None
    if not _stack_matches(tree, stacked, base_tip, live):
        return None
    sensitive = factory._sensitive(main, base)
    work = factory.work_rel(tree) + "/"
    folder = tree / factory.work_rel(tree) / tip
    for k in range(factory.land_round(folder) or 1, 0, -1):
        path = factory.land_build_path(folder, k)
        if not path.is_file() or not factory.vouched(tree, folder, path):
            continue
        reused = _reused_attempts(path)
        attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
        for i in range(len(attempts), 0, -1):
            attempt = attempts[i - 1]
            if attempt["verdict"] != "PASS" or i in reused or attempt["command"] != command:
                continue
            if not attempt["build"]:
                continue
            spec = f"{attempt['build']}^{{commit}}"
            commit = factory._git(tree, "rev-parse", "--verify", "--quiet", spec)
            if not commit or not _stack_matches(tree, commit, base_tip, live):
                continue
            paths = factory._git_z(tree, "diff", "--name-only", "-z", "--no-renames", commit,
                                   stacked)  # fmt: skip
            if paths is None:
                continue
            paths = [p for p in paths if p and not p.startswith(work)]
            if any(pattern.search(p) for p in paths) or factory.risk_paths(paths, sensitive):
                return None  # the newest green build is what the fix is judged against
            return {"round": k, "attempt": i, "commit": commit, "command": command}
    return None


def _reused_attempts(path: Path) -> set[int]:
    """The attempts of build record `path`, by number from 1, that reused another's (427)."""
    found, n = set(), 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## Attempt "):
            n += 1
        elif n and REUSED_RE.match(line):
            found.add(n)
    return found


def _reuse_build(tree: Path, name: str, stacked: str, found: dict) -> str | None:
    """Append a reused PASS to the tip change's build record for the landing round under way, on
    its stacked commit, naming the attempt it came from (427), vouched before it is written, as
    `gate --land --build` writes one; no `Seconds:`, since nothing ran. Why it couldn't, or None."""
    folder = tree / factory.work_rel(tree) / name
    path = factory.land_build_path(folder, factory.land_round(folder) or 1)
    attempt = len((factory.read_gate_file(path) or {"attempts": []})["attempts"]) + 1
    origin = f"land-{found['round']}"
    section = (
        f"## Attempt {attempt}\n\nVerdict: PASS\nCommand: {found['command']}\n"
        f"Build: {stacked[:16]}\n"
        f"Exit: reused\nReused: {origin} attempt {found['attempt']}, build {found['commit'][:16]}\n"
        f"Tree: unchanged\n\nLast {factory.GATE_TAIL} lines of its output:\n\n"
        f"    build: reused from {origin}: since that green build, nothing changed that "
        "build_when or [review] sensitive names\n"
    )
    earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
    earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
    text = f"BUILD: PASS\n{earlier}\n{section}"
    try:
        factory._vouch(tree, folder, path, text)
    except OSError as e:
        return (f"couldn't vouch for {path.relative_to(folder).as_posix()}, so reused no build: "
                f"{e}")  # fmt: skip
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return None


# A round or patch gate's record, by its name in `build/`, and what a reused gate's `Reused:` line
# names (484 R3): `<round-N|patch-k> attempt <i>, tree <id16>`.
ROUND_GATE_RE = re.compile(r"^(round|patch)-(\d+)\.gate\.md$")
REUSED_GATE_RE = re.compile(r"^((?:round|patch)-\d+) attempt (\d+), tree ([0-9a-f]+)$")


def _round_sources(folder: Path) -> list[tuple[str, Path]]:
    """Change `folder`'s round and patch gate records, as `(round-N|patch-k, path)`, newest first:
    the patch rounds by `k` descending, then the build rounds by `N` descending (484 R2 d)."""
    found = []
    for path in (folder / "build").glob("*.gate.md"):
        if m := ROUND_GATE_RE.match(path.name):
            found.append(
                (m.group(1) == "patch", int(m.group(2)), f"{m.group(1)}-{m.group(2)}", path)
            )
    found.sort(reverse=True)
    return [(name, path) for _, _, name, path in found]


def reusable_gate(state: dict, name: str) -> dict | None:
    """The round attempt a landing gate on change `name`, at its stacked commit `S`, may stand on
    (484 R2), or None, which gates as before. The one place this is decided. None unless:
    no live change calls for `[commands] build` (`build_due()`); `name` resolved no conflict while
    stacking (no `runs/land-resolved`, no `conflict` or `replayed` in its entry); and the newest
    attempt, of its vouched round and patch gate records (`_round_sources()`, attempts newest
    first), whose `Worktree:` tree git still holds and differs from `S`'s only in the register
    and the change's own folder, is a PASS (whose tree the check left as it found it) by the base
    branch's current `check` (scope `full`) or `round_check` (scope `round`), that ran with no
    untracked path outside the change folders (`Untracked:`: a check reading git's index never
    saw it, 217 R2). An unvouched record
    is passed over, and an attempt with no `Worktree:` line never matches. The tree comparison
    lets only a change alone on the base match: in a stack, the changes under it differ.
    `{from, attempt, tree, scope, command, changed}`."""
    mine = state["changes"][name]
    stacked, where, base = mine.get("stacked"), mine.get("worktree"), state["base"]
    if not stacked or not where:
        return None
    tree = Path(where)
    folder = tree / factory.work_rel(tree) / name
    if mine.get("conflict") or mine.get("replayed") or (folder / "runs" / "land-resolved").exists():
        return None
    # The cheap tests first, git asked nothing for a change with no round gate on its tree (326).
    found = _matching_attempt(tree, folder, name, stacked)
    if found is None or found["verdict"] != "PASS" or found["exit"] == "reused":
        return None
    if found["untracked"]:
        return None  # a path the check's `git ls-files` never saw, committed since (217 R2)
    key = "check" if found["scope"] == "full" else "round_check"
    if found["command"] is None or found["command"] != factory._base_command(tree, base, key):
        return None
    for other in train_live(state):
        there = state["changes"][other].get("worktree")
        if not there or build_due(Path(there), base):
            return None
    return {k: found[k] for k in ("from", "attempt", "tree", "scope", "command", "changed")}


def _matching_attempt(tree: Path, folder: Path, name: str, stacked: str) -> dict | None:
    """The newest attempt of change `name`'s vouched round and patch gate records whose
    `Worktree:` tree git still holds and differs from commit `stacked` only in the register and the
    change's own folder, with its `from` and `attempt` and its tree as `tree`; None with none.
    The newest on the tree that lands decides: an older PASS never overrules it (484 R2 d)."""
    register, own = factory.INBOX.as_posix(), f"{factory.work_rel(tree)}/{name}/"
    for origin, path in _round_sources(folder):
        attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
        if not any(a["worktree"] for a in attempts) or not factory.vouched(tree, folder, path):
            continue
        for i in range(len(attempts), 0, -1):
            attempt = attempts[i - 1]
            if not attempt["worktree"]:
                continue
            paths = factory._git_z(tree, "diff-tree", "-r", "--name-only", "-z", "--no-renames",
                                   attempt["worktree"], stacked)  # fmt: skip
            if paths is None or any(p != register and not p.startswith(own) for p in paths):
                continue
            return {**attempt, "from": origin, "attempt": i, "tree": attempt["worktree"]}
    return None


def land_rest_for(tree: Path, base: str, found: dict | None) -> tuple[str, dict] | None:
    """What a landing gate on the change in `tree` runs in `check`'s place when `found`, its
    `reusable_gate()`, is a round-scope attempt (484 R4): the base branch's `[commands] land_rest`
    and the `ROUND_ENV` it is told, the landing's own changed paths and fork
    (`_changed_with_fork()`), only when those paths' digest is the attempt's `Changed:`, so it is
    told what the round check was. None otherwise, which runs `check`."""
    if not found or found["scope"] != "round" or not found.get("changed"):
        return None
    command = factory._base_command(tree, base, "land_rest")
    if command is None:
        return None
    fork, paths = factory._changed_with_fork(tree, base)
    joined = "\n".join(paths)
    if fork is None or factory.changed_digest(joined) != found["changed"]:
        return None
    return command, dict(zip(factory.ROUND_ENV, (joined, fork), strict=True))


def leak_lines(root: Path, folder: Path) -> list[str]:
    """Each line the repo's leak scan refuses (`factory.forbidden_lines()`: a home path, a change
    cited by its bare number, a term of the main checkout's `.sdlc/terms.local`) in change
    `folder`'s folder and, in a train, in each live change's stacked under it, read from its own
    worktree, as `<change>/<path>:<line>`, the text never quoted (484 D6). A landing gate is red
    while one is left, a reused or `land_rest` one too: either may never run the scan `check`
    does, and close pushes what the folders hold."""
    folders = [folder]
    if named := train_names(root, folder):
        state, live = named[0], train_live(named[0])
        folders = []
        for name in live[: live.index(folder.name) + 1]:
            where = state["changes"][name].get("worktree")
            tree = Path(where) if where and name != folder.name else None
            folders.append(tree / factory.work_rel(tree) / name if tree else folder.parent / name)
    return [f"{f.name}/{line}" for f in folders for line in factory.forbidden_lines(f, root)]


def _reuse_gate(tree: Path, name: str, stacked: str, found: dict) -> str | None:
    """Append a reused PASS to change `name`'s landing gate record, on its stacked commit, naming
    the round attempt it stands on (484 R3), vouched before it is written, as `_reuse_build()`
    writes one; `Exit: reused` and no `Seconds:`, since nothing ran. Why it couldn't, or None."""
    folder = tree / factory.work_rel(tree) / name
    path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
    attempt = len((factory.read_gate_file(path) or {"attempts": []})["attempts"]) + 1
    section = (
        f"## Attempt {attempt}\n\nVerdict: PASS\nCommand: {found['command']}\n"
        f"Reused: {found['from']} attempt {found['attempt']}, tree {found['tree'][:16]}\n"
        f"Build: {stacked[:16]}\nExit: reused\nTree: unchanged\n\n"
        f"Last {factory.GATE_TAIL} lines of its output:\n\n"
        f"    gate: reused from {found['from']}: the tree that lands is the tree it passed, but "
        "for the register and the change's own folder\n"
    )
    earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
    earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
    text = f"GATE: PASS\n{earlier}\n{section}"
    try:
        factory._vouch(tree, folder, path, text)
    except OSError as e:
        return (f"couldn't vouch for {path.relative_to(folder).as_posix()}, so reused no gate: "
                f"{e}")  # fmt: skip
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return None


def _forged_reason(forged: list[str]) -> str:
    """The train's stop for records the script didn't write (199)."""
    return (f"{', '.join(forged)} isn't a record the script wrote: remove it, run its gate "
            "again, then rerun /sdlc-factory:land")  # fmt: skip


def _read_builds(main: Path, state: dict, trees: dict[str, Path]) -> list[str]:
    """Every attempt in the live changes' current build files that ran on a stacked commit of the
    train, recorded once each in the state (`builds`), oldest first, as `_read_gates()` does; and
    each file the script didn't write (`factory.vouched()`), as `<change>/<record>`, copied from
    never."""
    builds = state.setdefault("builds", [])
    seen = {(b["change"], b["commit"], b["attempt"]) for b in builds}
    forged = []
    for name in train_live(state):
        tree = trees[name]
        folder = tree / factory.work_rel(tree) / name
        path = factory.land_build_path(folder, factory.land_round(folder) or 1)
        if path.is_file() and not factory.vouched(tree, folder, path):
            forged.append(f"{name}/{path.relative_to(folder).as_posix()}")
            continue
        stacked = state["changes"][name].get("stacked") or ""
        for i, attempt in enumerate((factory.read_gate_file(path) or {"attempts": []})["attempts"],
                                    1):  # fmt: skip
            if not attempt["build"] or not stacked.startswith(attempt["build"]):
                continue
            if (name, stacked, i) in seen:
                continue
            seen.add((name, stacked, i))
            builds.append({
                "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
                "exit": attempt["exit"], "file": f"{name}/{path.relative_to(folder).as_posix()}",
            })  # fmt: skip
    return forged


def _read_gates(main: Path, state: dict, trees: dict[str, Path]) -> list[str]:
    """Every attempt in the live changes' current gate files that gated a stacked commit of the
    train, recorded once each in the state (`gates`), oldest first; and each file the script
    didn't write (`factory.vouched()`), as `<change>/<record>`, copied from never."""
    seen = {(g["change"], g["commit"], g["attempt"]) for g in state["gates"]}
    forged = []
    for name in train_live(state):
        tree = trees[name]
        folder = tree / factory.work_rel(tree) / name
        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
        if path.is_file() and not factory.vouched(tree, folder, path):
            forged.append(f"{name}/{path.relative_to(folder).as_posix()}")
            continue
        record = factory.read_gate_file(path)
        if record is None:
            continue
        stacked = state["changes"][name].get("stacked") or ""
        for i, attempt in enumerate(record["attempts"], 1):
            if not attempt["build"] or not stacked.startswith(attempt["build"]):
                continue
            if (name, stacked, i) in seen:
                continue
            seen.add((name, stacked, i))
            state["gates"].append({
                "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
                "exit": attempt["exit"], "prefix": train_live(state).index(name) + 1,
                "file": f"{name}/{path.relative_to(folder).as_posix()}",
                "scope": attempt["scope"], "command": attempt["command"],
                "reused": attempt["reused"],
            })  # fmt: skip
            if said := _gate_reused(state["gates"][-1]):
                state["gate_reused"] = said  # said once, in the reading that first reads it
    return forged


def _gate_reused(gate: dict) -> dict | None:
    """What a train's gate entry says of a reuse (484 R6): for a PASS that stands on a round
    attempt (its `Reused:` line), `{change, from, attempt, tree, ran}`, `ran` the `land_rest`
    command it ran or None for a reused PASS that ran nothing; else None."""
    m = REUSED_GATE_RE.match(gate.get("reused") or "")
    if gate["verdict"] != "PASS" or not m:
        return None
    ran = gate.get("command") if gate.get("scope") == "land_rest" else None
    return {"change": gate["change"], "from": m.group(1), "attempt": int(m.group(2)),
            "tree": m.group(3), "ran": ran}  # fmt: skip


# The fix a put-back took off the change's branch, by the id of the person's ticked `(person,
# fix)` line (`R<n>`), in its folder: the next landing shows it and makes it again (400 R2–R5).
LAND_FIX_CARRIED = "runs/land-fix-carried"


# A train state written before 456 holding a fix the landing no longer makes (R21): the reading
# stops on it, and `--stop` or `--eject` carries it (`_carry_fix()`) for a patch round to build.
UNMADE_FIX = (
    "{name} holds the fix {ask} the landing no longer makes: train --stop, then "
    "/sdlc-factory:build {id}"
)


def _carry_fix(tree: Path, folder: Path, fix: dict | None) -> str | None:
    """`LAND_FIX_CARRIED` written in change `folder` for the train's stored `fix`, as a put-back
    takes it off the branch (400 R2), its ledger line first (`factory._vouch()`): the caller
    amends it in with the rest of the records. A file it can't vouch for is never written, and
    comes back as a problem for the caller's output, never a refusal; None once written, or with
    no fix."""
    if not fix or not fix.get("ask"):
        return None
    path = folder / LAND_FIX_CARRIED
    text = f"{fix['ask']}\n"
    try:
        factory._vouch(tree, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    except OSError as e:
        return f"couldn't carry the fix {fix['ask']} in {LAND_FIX_CARRIED}: {e.strerror or e}"
    return None


def carried_fix(root: Path, folder: Path) -> dict | None:
    """The fix change `folder` carries from an earlier landing (400 R3): `{"ask": "R<n>", "words":
    …}`, its words from the person's ticked line in `decisions.md` (`read_fix_words()`), never from
    the file. None with no file, one the records ledger doesn't vouch for, or one naming no ticked
    `(person, fix)` line."""
    path = folder / LAND_FIX_CARRIED
    if not path.is_file() or not factory.vouched(root, folder, path):
        return None
    ask = path.read_text(encoding="utf-8").strip()
    words = read_fix_words(folder, ask) if ask else None
    return {"ask": ask, "words": words} if words is not None else None


def _record_ejection(folder: Path, cause: str, train: str | None) -> str | None:
    """One row appended to the change's `runs/ejections.jsonl` (`factory.EJECTIONS`) as a train
    puts it back: when, its landing round, why (`gate`, `review`, `refusal` or `stop`), and which
    train, by its `began` (180 R4), the new key last. The retrospective reads it to count the
    landing's runs before it as `ejected` (174 R4), and its ejections and stops as overrides
    (180 R6); the caller amends it into the change's commit with the rest of the landing's record.
    Recording never blocks the ejection: a row that can't be written comes back as a problem for
    the caller's output (180 R5), and None once it is written."""
    path = folder / factory.EJECTIONS
    row = {"at": factory._utc_now(), "land": factory.land_round(folder), "cause": cause,
           "train": train}  # fmt: skip
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row) + "\n")
    except OSError as e:
        return f"couldn't record the {cause} in {factory.EJECTIONS.as_posix()}: {e.strerror or e}"
    return None


def _train_eject(main: Path, state: dict, ident: str) -> int:
    name = next((n for n in state["order"] if factory.names_change(n, ident)), None)
    if name is None or name not in train_live(state):
        return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
    mine = state["changes"][name]
    reason = mine.get("fault") or mine.get("failed")
    if not reason:
        return factory.emit(
            {"refusals": [f"the train names no fault in {name}: run train first"]}, 1
        )
    # A fault from a state written before the cause was kept reads as a refusal, which pauses.
    cause = (mine.get("fault_cause") if mine.get("fault") else None) or "refusal"
    tree = Path(mine["worktree"])
    folder = tree / factory.work_rel(tree) / name
    out = {"change": name, "state": "ejected", "reason": reason, "cause": cause, "undo": None,
           "problems": []}  # fmt: skip
    undo, why = _put_back(tree, folder, mine)
    if why:
        return factory.emit(
            {**out, "state": "refused", "refusals": [f"couldn't put {name} back: {why}"]}, 1
        )
    if problem := _carry_fix(tree, folder, _fix_of(state, name)):
        out["problems"].append(problem)
    if mine.get("pre"):
        if cause != "gate":
            # A resolution a review or a refusal stopped on is never replayed (289 R5).
            (folder / LAND_RESOLUTION).unlink(missing_ok=True)
        factory._record_land(tree, folder, "eject", [f"ejected from the train: {reason}"])
        if problem := _record_ejection(folder, cause, state.get("began")):
            out["problems"].append(problem)
        _write_train_record(tree, folder, state, name)
        _amend_record(tree, folder)
    first = train_live(state)[0] == name
    mine.update(ejected=reason, stacked=None, stacking=None, fault=None, fault_cause=None,
                failed=None, failed_print=None, failed_in_rebase=None, retried=None,
                conflict=None, replayed=None)  # fmt: skip
    state["ejections"].append({"change": name, "reason": reason, "cause": cause, "first": first})
    write_train(main, state)
    out.update(undo=undo, head=(factory._git(tree, "rev-parse", "HEAD") or "")[:12])
    return factory.emit(out)


def _train_stop(main: Path, state: dict) -> int:
    reason = state.get("stop_reason") or "the train was stopped"
    put_back, problems = [], []
    for name in train_live(state):
        mine = state["changes"][name]
        tree = Path(mine["worktree"] or "")
        if not tree.is_dir():
            problems.append(f"{name}'s worktree is gone")
            continue
        folder = tree / factory.work_rel(tree) / name
        undo, why = _put_back(tree, folder, mine)
        if why:
            problems.append(f"couldn't put {name} back: {why}")
            continue
        if problem := _carry_fix(tree, folder, _fix_of(state, name)):
            problems.append(f"{name}: {problem}")
        if mine.get("pre"):
            factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
            if problem := _record_ejection(folder, "stop", state.get("began")):
                problems.append(f"{name}: {problem}")
            _amend_record(tree, folder)
        entry = {"change": name, "undo": undo,
                 "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip
        # A move the put-back couldn't undo, offered to the person only while the work is still
        # uncommitted (422): once a landing commit holds it, a reset to before the move would
        # take the work off the branch, so only the base under it moved, and nothing is offered.
        moved = mine.get("moved") or {}
        undone = _back_to(mine) == moved.get("from")
        committed = _landing_commit(tree, name) is not None
        if moved.get("undo") and moved.get("state") != "refused" and not undone and not committed:
            entry["moved_undo"] = moved["undo"]
        put_back.append(entry)
    write_train(main, None)
    return factory.emit(
        {"state": "stopped", "reason": reason, "put_back": put_back, "problems": problems}
    )


# ---------------------------------------------------------------- the loop: train --run
#
# `train --run` takes the steps `train` names, each through the command the land skill ran, until
# `done` or the first stop that is the person's (147). The loop is this script, never an agent:
# it commits nothing itself, and each step is a subprocess of this script, so the step is the
# command the tests pin, several agents run at once without sharing stdout, and the next reading
# alone decides. It holds `TRAIN_RUN_LOCK` for its whole life, on an open descriptor, so the OS
# frees it however the loop ends; its children are told by `TRAIN_RUN_ENV`, as `sdlc.py`'s
# `LOCK_HELD_ENV` tells a handed-off close. `--cancel` writes `TRAIN_CANCEL`, read between steps.


TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"


TRAIN_CANCEL = "sdlc-factory-train.cancel"


TRAIN_RUN_ENV = "SDLC_FACTORY_TRAIN_RUN"


RUN_UNDER_WAY = "a train --run is under way: wait for it to end, or train --cancel"


# Every `next` a train's reading can name.
TRAIN_STEPS = (
    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    "arbitrate", "mend", "reask", "close", "stop", "done",
)  # fmt: skip


# The commands the loop runs for each step, and no others (R3): `{role}` is each role the round
# names, started together (R10).
RUN_STEPS = {
    "commit": (("land", "{change}", "--by", "{by}"),),
    "stack": (("resolve", "{change}", "--onto", "{onto}"),),
    "resolve": (
        ("agent", "{change}", "--task", "train-resolve"), ("resolve", "{change}", "--continue"),
    ),
    "gate": (("gate", "{change}", "--land"),),
    "build": (("gate", "{change}", "--land", "--build"),),
    "eject": (("train", "--eject", "{change}"),),
    "accept": (("accept", "{change}"),),
    "checks": (("agent", "{change}", "--task", "land-checks"),),
    "review": (("agent", "{change}", "--task", "land-review", "--role", "{role}"),),
    "arbitrate": (("agent", "{change}", "--task", "land-arbitrate"),),
    "mend": (("agent", "{change}", "--task", "land-mend", "--role", "{role}"),),
    "close": (("land", "{change}", "--close"),),
}  # fmt: skip


# The one ejection the loop makes itself: a gate's fault, which the person's yes approved leaving
# out ("the change at fault left out with why and the rest landed"). Every other cause pauses.
RUN_EJECTS = ("gate",)


# The steps that are the person's: a train that stops, `accept` when the reading doesn't clear
# its checks (`checks_clearance()`): a `checks.md` changed since the yes that the read-only list and
# the approver haven't both cleared; and `reask` (264), a fresh paid session of an agent whose
# landing reply won't read after its mend. A cleared `accept` the loop runs itself, from
# `RUN_STEPS`; a `reask` never.
RUN_STOPS = ("accept", "stop", "reask")


RERUN = "rerun /sdlc-factory:land"


PUT_BACK = "train --stop to put every change not landed back"


@contextmanager
def run_lock(root: Path, probe: bool = False) -> Iterator[bool]:
    """Try the run lock for the `with` block without waiting: True when this process holds it,
    False when another does. Outside a git repo there is none to take: True. Taken, it empties
    the memo (385 R3), but for a `probe`, which reads nothing while it holds it."""
    where = factory._slot_dir(root)
    if where is None:
        yield True
        return
    fd = os.open(where / TRAIN_RUN_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        held = factory._try_lock(fd, forget=not probe)
        try:
            yield held
        finally:
            if held:
                factory._unlock(fd)
    finally:
        os.close(fd)


def train_running(root: Path) -> bool:
    """Whether a `train --run` holds the run lock now: a probe, lets it go at once."""
    with run_lock(root, probe=True) as held:
        return not held


def _train_cancel(main: Path) -> int:
    """Ask the running loop to stop after the step in flight (R7): it reads the file between
    steps, removes it and exits `cancel`, the train still under way."""
    where = factory._slot_dir(main)
    if where is None or not train_running(main):
        return factory.emit({"refusals": ["no train --run is under way: nothing to cancel"]}, 1)
    (where / TRAIN_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
    return factory.emit({"state": "cancelling", "after": "the step in flight"})


def _train_run(main: Path) -> int:
    if factory.read_train(main) is None:
        return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
    with run_lock(main) as held:
        if not held:
            return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)
        return _run_loop(main)


def _run_env(main: Path) -> dict[str, str]:
    where = factory._slot_dir(main)
    # `factory.loop_env()`, so a train autopilot started passes its marker on to `land --by
    # autopilot`; the host's commands those children run never see either (216 R2).
    lock = str(where / TRAIN_RUN_LOCK) if where else "held"
    return {**factory.loop_env(), TRAIN_RUN_ENV: lock}


def _run_one(main: Path, argv: list[str], cwd: Path) -> tuple[int, dict | None, str]:
    """One command of this script, as a subprocess: its exit, its JSON, its stderr. The memo is
    emptied before it starts (385 R2): the step may move any ref."""
    factory._git_forget()
    done = subprocess.run(
        [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd, env=_run_env(main),
        capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
    )  # fmt: skip
    try:
        data = json.loads(done.stdout)
    except ValueError:
        data = None
    return done.returncode, data if isinstance(data, dict) else None, done.stderr or done.stdout


def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    """Commands of this script started together and waited for, each a subprocess writing to a
    file of its own (R10): each one's `argv`, exit (`code`), JSON (`out`) and stderr (`said`).
    The memo is emptied before they start and again once every one has ended (385 R2): they run
    beside this process, and each may move any ref."""
    results = []
    factory._git_forget()
    with ExitStack() as files:
        started = []
        for argv, cwd in group:
            out_f = files.enter_context(tempfile.TemporaryFile())
            err_f = files.enter_context(tempfile.TemporaryFile())
            proc = subprocess.Popen(
                [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd,
                env=_run_env(main), stdin=subprocess.DEVNULL, stdout=out_f, stderr=err_f,
            )  # fmt: skip
            started.append((argv, proc, out_f, err_f))
        for argv, proc, out_f, err_f in started:
            code = proc.wait()
            texts = []
            for f in (out_f, err_f):
                f.seek(0)
                texts.append(f.read().decode("utf-8", "replace"))
            try:
                data = json.loads(texts[0])
            except ValueError:
                data = None
            results.append({"argv": argv, "code": code, "said": texts[1],
                            "out": data if isinstance(data, dict) else None})  # fmt: skip
    factory._git_forget()
    return results


def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    """The groups of commands the reading's step takes, each group started together; or, for a
    step that is the person's (R4), the stop: `next`, `change`, `cause`, `reason`, `way_on`."""
    nxt, name = reading.get("next"), reading.get("change")
    num = name.split("-")[0] if name else ""

    def stop(reason: str, way_on: str) -> tuple[None, dict]:
        return None, {"next": nxt, "change": name, "cause": reading.get("cause"),
                      "reason": reason, "way_on": way_on, "record": True}  # fmt: skip

    if nxt == "stop":
        return stop(reading.get("reason") or "the train stopped", f"{PUT_BACK}, then {RERUN}")
    if nxt == "reask":
        roles = (reading.get("verdict") or {}).get("reask") or []
        asks = ", ".join(f"factory.py agent {num} --task land-reask --role {r}" for r in roles)
        return stop(
            f"{name}'s landing reply from {', '.join(roles)} still won't read after its mend: "
            "asking afresh is a fresh session of each, a paid run, behind your prompt",
            f"{asks}, then {RERUN}; or {RERUN} to leave {num} out",
        )
    if nxt == "accept":
        # Read again from `checks.md` as it is now, just before the run (R9): a file edited since
        # the reading is never run on the reading's word.
        said, now = reading.get("checks") or {}, _clearance_now(main, reading)
        if not (said.get("clear") and now["clear"]):
            why = now["why"] if said.get("clear") else said.get("why") or now["why"]
            return stop(
                f"{why}: {name}'s acceptance checks run again on it as stacked, behind your prompt",
                f"factory.py accept {num}, then {RERUN}",
            )
    if nxt == "commit" and reading.get("before"):
        firsts = reading["before"]
        return stop(
            f"{name} needs {' and '.join(firsts)} run before its commit, behind your prompt",
            ", ".join(f"factory.py {b} {num}" for b in firsts) + f", then {RERUN}",
        )
    if nxt == "resolve" and not reading.get("files"):
        return stop(
            f"a rebase is under way in {name}'s worktree with no conflicted file",
            f"run git status in its worktree, then {RERUN}",
        )
    if nxt == "eject" and reading.get("cause") not in RUN_EJECTS:
        return stop(
            reading.get("reason") or f"the train names a fault in {name}",
            f"{RERUN} to leave {num} out and go on, or {PUT_BACK}",
        )
    if nxt not in RUN_STEPS or not name or not reading.get("worktree"):
        return stop(f"the loop can't take the step {nxt!r}", f"run train, then {RERUN} by hand")
    templates = list(RUN_STEPS[nxt])
    if nxt == "fix" and reading.get("asked"):
        templates = templates[1:]
    if nxt == "resolve" and (reading.get("replayed") or reading.get("retried")):
        # The kept resolution is written (289 R6), or the refused one, its cause removed by hand
        # in the same rebase (400 R10): no resolver.
        templates = templates[1:]
    verdict = reading.get("verdict") or {}
    roles = verdict.get("missing") if nxt == "review" else verdict.get("mend")
    fill = {"change": name, "by": reading.get("by"), "onto": reading.get("onto"),
            "ask": reading.get("ask")}  # fmt: skip
    groups = []
    for template in templates:
        cwd = main if template[0] == "train" or "--close" in template else Path(reading["worktree"])
        each = roles or [] if "{role}" in template else [None]
        groups.append([
            ([part.format(**fill, role=role) for part in template], cwd) for role in each
        ])  # fmt: skip
    return groups, None


def _clearance_now(main: Path, reading: dict) -> dict:
    """`checks_clearance()` for the change a reading names, from the train's state and its
    `checks.md` as they are now; not clear when no live train names it."""
    state, name = factory.read_train(main), reading.get("change")
    if state is None or name not in train_live(state) or not reading.get("worktree"):
        return {"clear": False, "why": f"no train under way names {name}"}
    tree = Path(reading["worktree"])
    return checks_clearance(tree, tree / factory.work_rel(tree) / name, state["changes"][name])


def deploy_said(deploy: dict) -> str:
    """How a close's deploy that isn't done ended, from its own fields, as `sdlc.py`'s
    `deploy_line()` says it (488 R13, R14): `stopped (exit <n>)`, or with no exit its `why`
    (`never ran: ` before it unless a close had `started` it), `timed out` for its timeout's line,
    else `no exit`; then `: <line>` when it printed one. Reads nothing into either."""
    if deploy.get("exit") is not None:
        ended = f"exit {deploy['exit']}"
    elif why := deploy.get("why"):
        ended = str(why) if deploy.get("started") else f"never ran: {why}"
    elif str(deploy.get("line") or "").startswith("timed out"):
        ended = "timed out"
    else:
        ended = "no exit"
    return f"stopped ({ended})" + (f": {deploy['line']}" if deploy.get("line") else "")


def _deploy_stop(name: str, nxt: str, out: dict) -> dict | None:
    """The loop's stop after `land --close` of `name` (448 R13, 488 R13): its deploy in any state
    but `done` (a report from an older close included; a close that ran none, `ran: false`, has
    no state), its push refused, or both, with the change landed; None when neither. `sdlc.py
    close` ran the deploy and never runs it again, so the way on is the person's: what its output
    says, then `deployed`."""
    deploy, push = out.get("deploy") or {}, out.get("push_failed")
    stopped = deploy.get("state") not in (None, "done")
    if not stopped and not push:
        return None
    number = name.split("-")[0]
    reasons, ways = [], []
    if push:
        reasons.append("its push was refused")
        ways.append(push)
    if stopped:
        reasons.append(f"its deploy {deploy_said(deploy)}")
        ways += [
            "do what its output says (sdlc.py status shows its last lines)",
            f"then sdlc.py deployed {number}",
            f"then {RERUN}",
        ]
    return {
        "next": nxt, "change": name, "cause": None,
        "reason": f"{name} landed, but {' and '.join(reasons)}", "way_on": "; ".join(ways),
    }  # fmt: skip


def _run_end(
    main: Path, reading: dict, undos: list[dict], stopped: dict | None = None,
    released: list[dict] | None = None, deploys: list[dict] | None = None,
    gates_reused: list[dict] | None = None,
) -> int:  # fmt: skip
    """The loop's exit JSON: the train as it now stands (`landed`, `live`, `moves`,
    `register_moves`, `gates`,
    `ungated`, `ejected` with each one's `reason` and `cause`), the undo of each ejection it
    made, `released`, each hold its closes released (303 R8), as `land --close` gave them,
    `deploys`, each close's deploy as it reported it (448 R13), `gates_reused`, each round gate a
    reading said a landing gate stood on (484 R6), and `done` or `stopped`. A stop
    that names a change is recorded in its
    `runs/land-step.md` (R2), with its reason and the way on, unless the command that failed
    recorded its own."""
    state = factory.read_train(main)
    if state is not None:
        summary = {
            "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
            "live": train_live(state), "moves": state["moves"],
            "register_moves": state.get("register_moves", 0), "gates": len(state["gates"]),
            "ungated": _ungated(main, state["base"]),
            "ejected": [{"change": e["change"], "reason": e["reason"],
                         "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
        }  # fmt: skip
    else:
        keys = ("landed", "live", "moves", "register_moves", "gates", "ungated", "ejected")
        summary = {k: reading.get(k) for k in keys}
    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
           "gates_reused": gates_reused or []}  # fmt: skip
    if stopped is None:
        return factory.emit({**out, "done": True})
    record = stopped.pop("record", False)
    tree = Path(reading["worktree"]) if reading.get("worktree") else None
    if record and stopped.get("change") and tree is not None:
        folder = tree / factory.work_rel(tree) / stopped["change"]
        if folder.is_dir():
            factory._record_land(tree, folder, "stop", [stopped["reason"], stopped["way_on"]])
    print(f"train: stopped at {stopped['next']}: {stopped['reason']}", file=sys.stderr, flush=True)
    return factory.emit({**out, "stopped": stopped}, 1)


def _met_lock(result: dict) -> bool:
    """Whether a step's command failed on git's lock (`GIT_LOCK_RE`), in its refusals, its
    problem or its stderr: a red gate or a failed check is never one, as the loop reads them."""
    out = result["out"] or {}
    words = [out.get("problem") or "", *(out.get("refusals") or [])]
    if result["code"] and result["argv"][0] not in ("gate", "accept"):
        words.append(result["said"])  # never a gate's or a check's: a host's output says anything
    return bool(GIT_LOCK_RE.search("\n".join(words)))


def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    """`_run_group()`, then each command that failed on git's lock run again on its own, after
    `LOCK_WAIT` seconds, until it doesn't or it has had `LOCK_TRIES` tries (268). The same
    command each time: a retry never forces, never removes the lock, never changes the step."""
    results = _run_group(main, group)
    for i, (argv, cwd) in enumerate(group):
        tries = 1
        while tries < LOCK_TRIES and _met_lock(results[i]):
            print(f"train: {' '.join(argv)} met git's lock: trying again", file=sys.stderr,
                  flush=True)  # fmt: skip
            time.sleep(LOCK_WAIT)
            factory._git_forget()
            results[i] = _run_group(main, [(argv, cwd)])[0]
            tries += 1
    return results


# A SIGKILL of the loop alone, not its process group, leaves the step it started running (nit
# 2026-11-18-69): an agent, a gate or a close lives on as an orphan. The run lock is held on the
# loop's own descriptor, which no child inherits, so it goes with the loop, and a second `--run`
# can start while the orphan still writes. The one guard is the loop's own: the same step named
# twice with nothing changed stops it. The way out is to kill the group, as the kill tests do.
def _run_loop(main: Path) -> int:
    """Read the train, take the step it names, read again: until `done`, or the first stop
    (R4), a cancel between steps (R7), or the same step named twice with nothing changed. With
    no memo open (`factory.git_memo_off()`, 385 R4): each step opens its own."""
    with factory.git_memo_off():
        return _run_steps(main)


def _run_steps(main: Path) -> int:
    where = factory._slot_dir(main)
    cancel = where / TRAIN_CANCEL if where else None
    if cancel is not None:
        cancel.unlink(missing_ok=True)  # one no loop read: the loop it was for is gone
    undos: list[dict] = []
    released: dict[str, dict] = {}
    deploys: list[dict] = []
    reused_gates: list[dict] = []
    reading: dict = {}
    last = None

    def end(stopped: dict | None = None) -> int:
        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
                        reused_gates)  # fmt: skip

    while True:
        if cancel is not None and cancel.is_file():
            cancel.unlink(missing_ok=True)
            return end({
                "next": "cancel", "change": None, "cause": None,
                "reason": "cancelled by train --cancel, after the step in flight",
                "way_on": f"{RERUN} to go on, or {PUT_BACK}",
            })  # fmt: skip
        code, found, said = _run_one(main, ["train"], main)
        if found is None or code or found.get("refusals"):
            why = "; ".join((found or {}).get("refusals") or []) or said.strip()[-300:]
            return end({
                "next": "train", "change": None, "cause": None,
                "reason": why or f"train exited {code}", "way_on": f"run train, then {RERUN}",
            })  # fmt: skip
        reading = found
        nxt, name = reading.get("next"), reading.get("change")
        if nxt == "done":
            return end()
        path = train_path(main)
        key = (nxt, name, path.read_bytes() if path and path.is_file() else None)
        if key == last:
            return end({
                "next": nxt, "change": name, "cause": reading.get("cause"), "record": True,
                "reason": f"train named {nxt} for {name} twice in a row with nothing changed: "
                          "the step didn't take",
                "way_on": f"run train to see where it stands, then {RERUN} by hand",
            })  # fmt: skip
        last = key
        if reused := reading.get("reused"):
            print(f"train: build reused from {reused['from']} on {reused['change']}",
                  file=sys.stderr, flush=True)  # fmt: skip
        if reused := reading.get("gate_reused"):
            reused_gates.append(reused)
            print(f"train: gate reused from {reused['from']} on {reused['change']}",
                  file=sys.stderr, flush=True)  # fmt: skip
        print(f"train: {nxt} {name or ''}".rstrip(), file=sys.stderr, flush=True)
        groups, stopped = _run_plan(main, reading)
        if stopped is not None:
            return end(stopped)
        for group in groups:
            for result in _run_retried(main, group):
                out = result["out"] or {}
                if result["argv"][-1] == "--close":
                    released |= {r["change"]: r for r in out.get("released") or []}
                if result["argv"][-1] == "--close" and out.get("deploy"):
                    deploys.append({"change": name, **out["deploy"]})
                # Landed, but its push was refused or its deploy stopped: a stop, never an
                # ejection or an undo; the next close would refuse anyway (448 R13, 488 R13).
                if result["argv"][-1] == "--close" and (held := _deploy_stop(name, nxt, out)):
                    return end(held)
                # A red gate or a failed check is the next reading's to read (R3); a refusal
                # still stops the loop.
                failed = result["code"] and result["argv"][0] not in ("gate", "accept")
                if failed or out.get("problem") or out.get("refusals"):
                    why = out.get("problem") or "; ".join(out.get("refusals") or [])
                    why = why or result["said"].strip()[-300:] or f"exit {result['code']}"
                    if _met_lock(result):
                        return end({
                            "next": nxt, "change": name, "cause": None,
                            "reason": f"another git process held git's lock (index.lock) through "
                                      f"{LOCK_TRIES} tries: {why}",
                            "way_on": f"{RERUN} once the other git process is done",
                        })  # fmt: skip
                    return end({
                        "next": nxt, "change": name, "cause": None, "reason": why,
                        "way_on": f"fix what it says in {name}'s worktree, then {RERUN}; or "
                                  f"{PUT_BACK}",
                    })  # fmt: skip
                if result["argv"][:2] == ["train", "--eject"]:
                    undo = {"change": name, "undo": out.get("undo")}
                    if out.get("problems"):  # a row the ejection couldn't record (180 R5)
                        undo["problems"] = out["problems"]
                    undos.append(undo)
                    print(f"train: ejected {name} ({reading.get('cause')}): undo with "
                          f"{out.get('undo')}", file=sys.stderr, flush=True)  # fmt: skip


def _settle_counter(root: Path) -> None:
    """`.sdlc/last-id` conflicted, as it is whenever two locally numbered changes land one after
    the other: never the builder's, it keeps the higher of the two numbers, as `sdlc.py base` does
    on a fast-forward, so no number is handed out twice."""
    if factory.COUNTER not in factory._conflicted(root):
        return
    sides = [factory._git(root, "show", f":{n}:{factory.COUNTER}") or "" for n in (2, 3)]
    numbers = [int(s) for s in sides if s.strip().isdigit()]
    if not numbers:
        return
    (root / factory.COUNTER).write_text(f"{max(numbers):03d}\n", encoding="utf-8", newline="\n")
    _stage(root, factory.COUNTER)


def _rebase_settling(
    root: Path, onto: str, upstream: str, env: dict
) -> tuple[subprocess.CompletedProcess, list[str]]:
    """`git rebase --onto <onto> <upstream>`, the one rebase `resolve` runs: when only
    `.sdlc/last-id` conflicts, it settles itself (`_settle_counter()`) and the rebase goes on, a
    commit at a time, up to `RESOLVE_STEPS`. Returns git's last result and the files left
    conflicted for the builder."""
    done = _git_run(root, ["rebase", "-q", "--onto", onto, upstream], env=env)
    _settle_counter(root)
    files = factory._conflicted(root)
    for _ in range(factory.RESOLVE_STEPS):
        if not (done.returncode and not files and factory._rebasing(root)):
            break
        done = _git_run(root, ["rebase", "--continue"], env=env)
        _settle_counter(root)
        files = factory._conflicted(root)
    return done, files


# A train's resolution of a stack conflict (289 R4): `land-<n>`, then one line for each conflicted
# path, `<stage-2 id> <stage-3 id> <resolved blob id> <path>` (`-` for a side or a result that
# isn't there), the ids first so a path with a space reads. Vouched by the records ledger, kept in
# the change's pre-train commit by a gate's ejection, and replayed on its next stack while each
# path's sides are the same (`_replay()`).
LAND_RESOLUTION = Path("runs") / "land-resolution"
# The third line of `runs/land-resolved` when its round's resolution was replayed, for the
# landing review's prompt: no resolver wrote a report that round.
REPLAYED = "replayed"


# A symlink's mode in git's index: a replay never writes over a path that is one (298 R11).
SYMLINK_MODE = "120000"


def _conflict_stages(root: Path) -> dict[str, list[str]]:
    """Each conflicted path's `[ours, theirs, ours_mode, theirs_mode]`: its stage-2 and stage-3
    blob ids, then their modes (`-` for a side that isn't there), from `git ls-files -u -z`, read
    once as the rebase stops (298 R11)."""
    found: dict[str, list[str]] = {}
    for row in (factory._git(root, "ls-files", "-u", "-z") or "").split("\0"):
        meta, tab, path = row.partition("\t")
        parts = meta.split()
        if tab and len(parts) == 3 and parts[2] in ("2", "3"):
            entry = found.setdefault(path, ["-", "-", "-", "-"])
            entry[int(parts[2]) - 2], entry[int(parts[2])] = parts[1], parts[0]
    return found


def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    """`LAND_RESOLUTION` for round `n`: each path's kept stage ids and its resolved file's blob,
    written into the object store (`hash-object -w`) so a later stack can replay it. Its ledger
    line goes first; a record the ledger can't vouch for is never written."""
    lines = [f"land-{n}"]
    for path, ids in kept.items():
        ours, theirs = ids[:2]
        there = (root / path).is_file()
        blob = factory._git(root, "hash-object", "-w", "--", path) if there else None
        lines.append(f"{ours} {theirs} {blob or '-'} {path}")
    text = "\n".join(lines) + "\n"
    target = folder / LAND_RESOLUTION
    try:
        factory._vouch(root, folder, target, text)
    except OSError:
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="\n")


def _replay(root: Path, folder: Path, mine: dict) -> bool:
    """A resolution an earlier stack of this change kept (`LAND_RESOLUTION` in its pre-train
    commit, which only a gate's ejection or a stop leaves there) written again over the conflict
    the rebase just stopped on, as bytes, nothing staged, only when every condition holds: the
    record is vouched, names exactly the paths `mine["conflict"]` holds with the same stage-2 and
    stage-3 ids, every path has both sides (no modify/delete), and every result blob is still in
    the object store; and no path is a symlink, on either side (`SYMLINK_MODE`) or in the
    worktree, nor kept with no modes, as a train state from before 298 is (R11). Else nothing is
    written: True when it was replayed (289 R6)."""
    kept, pre = mine.get("conflict") or {}, mine.get("pre")
    if not kept or not pre:
        return False
    rel = folder.relative_to(root).as_posix() + "/" + LAND_RESOLUTION.as_posix()
    shown = _git_run(root, ["show", f"{pre}:{rel}"], binary=True)
    try:
        text = shown.stdout.decode("utf-8") if shown.returncode == 0 else ""
    except UnicodeDecodeError:
        return False
    if not text or not factory.vouched_text(root, folder, LAND_RESOLUTION.as_posix(), text):
        return False
    results: dict[str, str] = {}
    for line in text.splitlines()[1:]:
        parts = line.split(" ", 3)
        if len(parts) != 4 or (kept.get(parts[3]) or [])[:2] != parts[:2] or "-" in parts[:3]:
            return False
        results[parts[3]] = parts[2]
    if set(results) != set(kept):
        return False
    for path, ids in kept.items():
        if len(ids) != 4 or SYMLINK_MODE in ids[2:] or (root / path).is_symlink():
            return False
    blobs = {}
    for path, sha in results.items():
        got = _git_run(root, ["cat-file", "blob", sha], binary=True)
        if got.returncode:
            return False
        blobs[path] = got.stdout
    for path, data in blobs.items():
        (root / path).write_bytes(data)
    return True


def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:
    """A rebase that conflicts, left for an agent: exactly one of `--onto` and `--continue`.
    `--onto <commit>` in a train is the train's stack: the change's own commits (from `on`, where
    the train found them) rebased onto `onto`, the commit of the change before it or the base's
    tip, its dirty records amended in first, a landing round opened when it moves: `current`
    (already there), `stacked`, or `conflict`, for `agent --task train-resolve`. On a conflict it
    keeps each path's stage ids in the train's state (`_conflict_stages()`) before any agent runs,
    and replays the resolution the change's pre-train commit kept for the same sides
    (`_replay()`), when it can, so the train skips the resolver (289 R3, R6). Outside a train
    `--onto` takes only the base branch, by name or by its tip: the change's own commits, from
    their merge base with it, rebased onto it, with no train state and no landing round: `current`,
    `stacked` or `conflict`. Either way `.sdlc/last-id` settles itself (`_rebase_settling()`).
    `--continue` refuses when no rebase is under way, since `REBASE_HEAD` outlives one. It checks
    no conflict marker is left in the conflicted files, that a file the resolution deleted (staged
    or not) is one side of a modify/delete (`factory.deleted_sides()`, which reads one whose
    deletion is already staged from the commits), that nothing in the worktree changed outside
    them, the files a modify/delete's deleting commit added or changed (`carried` when their text
    is neither side's, staged or not) and the change's landing records (`_stray()`), and that
    every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()` and the
    worktree's `_status_entries()`, each read once, before anything is staged), then, in a train
    that kept the stages, writes the vouched `LAND_RESOLUTION` (`_write_resolution()`), then
    `runs/land-resolved`, stages the files, the marker, the agent's reply and the other records
    (`RESOLVE_RECORDS`), and continues, so the rebased commit holds them and the worktree is
    clean; on a second conflict it aborts, which takes the staged marker with it.
    Every git step is this script's: the resolver, or the builder, only edits the files it is
    given. A conflicted register loses, before it is staged, every entry the landing deleted from
    it, whatever the agent kept: the change's `idea:` and `fixes:` entries and the nits it retired,
    each by id (`dropped`). The marker reads `land-<n>`, the round under way, then the files. It is
    a resolved conflict no reviewer has seen until round `n`'s review passes
    (`resolution_signals()`)."""
    if cont == (onto is not None):
        return factory.emit(
            {"refusals": ["resolve takes exactly one of --onto <commit> and --continue"]}, 1
        )
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    base = factory._base(root)
    if base is None:
        why = "no base branch: set [git] base in .sdlc/config.toml"
        return _land_refused(root, folder, {}, why)
    env = {"GIT_EDITOR": "true"}
    named = train_names(root, folder)
    if onto is not None and named is None:
        tip = factory._git(root, "rev-parse", f"refs/heads/{base}") or ""
        if not tip or (
            onto != base and factory._git(root, "rev-parse", "--verify", "-q", onto) != tip
        ):
            why = (f"outside a train, resolve --onto takes only the base branch ({base}), by name "
                   "or by its tip")  # fmt: skip
            return factory.emit({"refusals": [why]}, 1)
        if factory._rebasing(root):
            return factory.emit({"refusals": ["a rebase is under way: resolve --continue"]}, 1)
        head = factory._git(root, "rev-parse", "HEAD") or ""
        upstream = factory._git(root, "merge-base", "HEAD", tip) or ""
        if upstream == tip:
            return factory.emit({"change": folder.name, "state": "current", "head": head[:12]})
        done, files = _rebase_settling(root, tip, upstream, env)
        if done.returncode and not files:
            why = f"git rebase failed: {done.stderr.strip()[-300:]}"
            plain = f"the rebase onto {base} failed: run git status in its worktree to see why"
            return _land_refused(root, folder, {}, why, plain)
        if files:
            return factory.emit({"change": folder.name, "state": "conflict", "conflicted": files,
                         "onto": base})  # fmt: skip
        return factory.emit({"change": folder.name, "state": "stacked", "onto": base,
                     "head": (factory._git(root, "rev-parse", "HEAD") or "")[:12]})  # fmt: skip
    if onto is not None:
        state, mine = named
        if not mine.get("on"):
            return factory.emit(
                {"refusals": [f"{folder.name} isn't committed yet: run land first"]}, 1
            )
        if factory._rebasing(root):
            return factory.emit({"refusals": ["a rebase is under way: resolve --continue"]}, 1)
        num = folder.name.split("-")[0]
        if why := _amend_record(root, folder):
            return _land_refused(root, folder, {}, why, _amend_plain(why, num))
        head = factory._git(root, "rev-parse", "HEAD") or ""
        if mine["on"] == onto:
            _fresh_round(folder, mine)
            mine["stacked"], mine["stacking"] = head, None
            write_train(root, state)
            return factory.emit({"change": folder.name, "state": "current", "head": head[:12]})
        (folder / "reviews" / f"land-{factory.land_round(folder) + 1}").mkdir(
            parents=True, exist_ok=True
        )
        mine["stacking"], mine["retried"] = onto, None  # a fresh rebase resolves afresh (400 R10)
        write_train(root, state)
        done, files = _rebase_settling(root, onto, mine["on"], env)
        if done.returncode and not files:
            factory._git(root, "rebase", "--abort")
            mine["stacking"] = None
            write_train(root, state)
            why = f"git rebase --onto {onto[:12]} failed: {done.stderr.strip()[-300:]}"
            plain = (
                f"stacking it onto {onto[:12]} failed: run git status in its worktree to see why, "
                f"then rerun /sdlc-factory:land {num}"
            )
            return _land_refused(root, folder, {}, why, plain)
        if files:
            # What each side held, read as the rebase stops, before any agent can stage (289 R3).
            mine["conflict"] = _conflict_stages(root)
            mine["replayed"] = _replay(root, folder, mine)
            write_train(root, state)
            factory._record_land(root, folder, "stack")
            return factory.emit({"change": folder.name, "state": "conflict", "conflicted": files,
                         "onto": onto, "round": factory.land_round(folder)})  # fmt: skip
        _stacked_now(root, folder, state, mine)
        factory._record_land(root, folder, "stack")
        return factory.emit({"change": folder.name, "state": "stacked", "onto": onto,
                     "head": (factory._git(root, "rev-parse", "HEAD") or "")[:12],
                     "round": factory.land_round(folder)})  # fmt: skip
    num = folder.name.split("-")[0]
    # `REBASE_HEAD` outlives its rebase: with none under way, nothing is read or staged (198 R8).
    if not factory._rebasing(root):
        why = "no rebase under way: nothing to continue"
        plain = (
            f"resolve {num} --continue found no rebase under way: run git status in its worktree "
            f"to see where it stands"
        )
        return _land_refused(root, folder, {}, why, plain)
    files = factory._conflicted(root)
    # Where a deleted file's content went (`factory.deleted_sides()`): the resolver may carry the
    # other side's edit into those files, so they pass the fence and are staged with the conflict's.
    sides = factory.deleted_sides(root)
    moved = list(dict.fromkeys(p for d in sides for p in d["moved"]))
    # The replayed commit's own paths and the index as the resolution left it, each read once,
    # before this script stages anything (198 R8, R9).
    replayed, staged = _replayed(root), _staged(root)
    if replayed is None or staged is None:
        why = "git couldn't read the index or REBASE_HEAD in the change's worktree"
        return _land_refused(root, folder, {}, why)
    # The worktree's status, read once, before anything is staged: the deletions, the strays and
    # the sed backups below all read this one listing (298 R12, nit 2026-11-20-44).
    entries = _status_entries(root)
    if entries is None:
        return _land_refused(root, folder, {}, "git status failed in the change's worktree")
    # Only one side of a modify/delete may go (nit 2026-11-20-20): a conflicted file that is gone,
    # or a deletion staged of a file the replayed commit keeps, is the resolution's, so it must be
    # one `deleted_sides()` names, never a file both sides changed. A staged deletion of a path the
    # replayed commit doesn't own is the fence's, below.
    deletable = {d["path"] for d in sides}
    staged_gone = [
        p for xy, p in entries
        if xy == "D " and replayed.get(p, "D") != "D"
    ]  # fmt: skip
    gone = [
        f for f in dict.fromkeys([*files, *staged_gone])
        if not (root / f).exists() and f not in deletable
    ]  # fmt: skip
    if gone:
        listed = ", ".join(gone)
        why = f"deleted {listed}, which no modify/delete conflict lets go"
        plain = (
            f"the resolution deleted {listed}, which both sides kept: restore it in its worktree "
            f"(git checkout --merge -- <path>), then factory.py resolve {num} --continue, or "
            f"eject {num} from the train"
        )
        return _land_refused(root, folder, {}, why, plain)
    # A conflicted file the resolution deleted is a staged deletion, with nothing to read.
    marked = [
        f for f in files
        if (root / f).is_file() and factory.CONFLICT_MARKER_RE.search(
            (root / f).read_text(encoding="utf-8", errors="replace"))
    ]  # fmt: skip
    if marked:
        plain = f"the resolution left conflict markers in {', '.join(marked)}: remove them in its "
        # In a train, the way on is the factory's own, as its sibling refusals say (298 R8).
        plain += (
            f"worktree, then factory.py resolve {num} --continue, or eject {num} from the train"
            if named is not None
            else f"worktree, then sdlc.py resolve {num} --continue finishes the rebase (or "
            f"--abort undoes it, for /sdlc:ship {num} by hand)"
        )
        why = f"conflict markers left in: {', '.join(marked)}"
        return _land_refused(root, folder, {}, why, plain)
    # Only the conflicted files, the moved files and the change's landing records may have changed
    # in the worktree, and a staged path must be one of those or `REBASE_HEAD`'s own (198 R1-R4):
    # the script, not the prompt, holds a resolution to the files it was given (149 R8, R9),
    # whoever resolved it, whether it staged its change or not. The report's evidence record is
    # the script's own (244 R4), as is the note of a record it couldn't write (280).
    n = factory.land_round(folder)
    marker = folder / "runs" / "land-resolved"
    report = Path("build") / f"land-{n}.md"
    record = factory.evidence.evidence_record(folder, folder / report).relative_to(folder)
    own = (*factory.RESOLVE_RECORDS, marker.relative_to(folder), report, record,
           factory.evidence.UNRECORDED, LAND_RESOLUTION)  # fmt: skip
    records = [(folder / r).relative_to(root).as_posix() for r in own]
    stray = _stray([*records, *moved], entries)
    allowed = {*replayed, *files, *moved, *records}
    stray = list(dict.fromkeys([*stray, *(p for p in staged if p not in allowed)]))
    # A moved file the resolution changed, staged or not: its text is neither side's.
    carried = [p for p in moved if _neither_side(root, p)]
    if stray:
        backups = _sed_backups(stray, [*files, *moved], entries)
        edited = [p for p in stray if p not in backups]
        whys, plains = [], []
        if edited:
            listed = ", ".join(edited)
            whys.append(f"edited outside its conflicted files: {listed}")
            plains.append(
                f"the resolution changed {listed}, outside the conflicted files: undo those edits "
                f"in its worktree (git checkout HEAD -- <path>, or git rm --cached and delete a "
                f"new file)"
            )
        if backups:
            listed = ", ".join(backups)
            whys.append(f"left a sed backup of its conflicted files: {listed}")
            plains.append(
                f"the resolution left {listed}, the backup an in-place sed writes beside the "
                f"file it edits: delete it in its worktree (rm -- {shlex.join(backups)})"
            )
        why = "; ".join(whys)
        plain = "; ".join(plains) + (
            f", then factory.py resolve {num} --continue, or eject {num} from the train"
        )
        return _land_refused(root, folder, {}, why, plain)
    # What the landing deleted from the register stays deleted, whatever the agent kept: the
    # change's own seeds and the bugs it fixes, by id, and the nits it retired (`named_nits()`).
    dropped: list[str] = []
    if factory.INBOX.as_posix() in files:
        text = (folder / "intent.md").read_text(encoding="utf-8")
        ids = [*factory.frontmatter_ids(text, "idea"), *factory.frontmatter_ids(text, "fixes")]
        dropped = drop_entries(root, [*ids, *factory.named_nits(root, folder)])
    kept = named[1].get("conflict") if named is not None else None
    if kept:
        _write_resolution(root, folder, n, kept)
    for f in [*files, *carried]:
        _stage(root, f)
    # The resolution's marker, written before the rebase goes on, so it goes into the rebased
    # commit with the resolver's reply and the worktree is left clean (R14); an abort below
    # takes the staged marker with it. It names the files a deleted one's content was carried
    # into too, for the review.
    marker.parent.mkdir(parents=True, exist_ok=True)
    resolved = list(dict.fromkeys([*files, *(d["path"] for d in sides)]))
    replayed = [REPLAYED] if named is not None and named[1].get("replayed") else []
    marker.write_text(
        "\n".join([f"land-{n}", ", ".join([*resolved, *carried]), *replayed]) + "\n",
        encoding="utf-8", newline="\n",
    )  # fmt: skip
    # The agent's resolve run added its cost line to this tracked file mid-rebase: the change's
    # own record, so it goes into the rebased commit, or `--continue` refuses on it.
    # So did the agent's step, `resolve`, in the landing's step record.
    for record in own:
        if (folder / record).is_file():
            _stage(root, (folder / record).relative_to(root).as_posix())
    done = _git_run(root, ["rebase", "--continue"], env=env)
    if named is not None:
        named[1].pop("conflict", None)
        named[1].pop("replayed", None)
    if done.returncode:
        factory._git(root, "rebase", "--abort")
        if named is not None:
            named[1]["stacking"] = None
            write_train(root, named[0])
        why = "a second conflict: the rebase was aborted, ship it by hand"
        plain = (
            f"its rebase conflicted a second time and was undone: /sdlc:ship {num} by hand brings "
            f"it up to date with {base}"
        )
        return _land_refused(root, folder, {}, why, plain)
    if named is not None and named[1].get("stacking"):
        _stacked_now(root, folder, named[0], named[1])
    elif named is not None:
        write_train(root, named[0])
    _train_cleared(root, folder)
    head = factory._git(root, "rev-parse", "--short", "HEAD")
    return factory.emit({"change": folder.name, "resolved": resolved, "carried": carried,
                 "state": "resolved", "dropped": dropped, "head": head})  # fmt: skip


def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    """The landing review of round `land-<n>`, and the step it takes next: `gate` (the script's
    gate on the change as rebased, before any reviewer, while the base branch names one),
    `accept` (a change with acceptance checks runs them again on its commit as rebased, through
    `factory.py accept`, after the gate; a train's reading adds whether they're cleared to run
    unattended, `checks_clearance()`),
    `review` for the `missing` reviewers (behaviour alone after a clean rebase, every reviewer at
    the run's depth after a resolved conflict or a fix the person asked for, `fixed`), `arbitrate`
    when one asks for changes, `pass` when none is kept, `mend` when every problem is one the
    agent that wrote it can answer again (a behaviour check's evidence the script can't accept,
    a reply with no verdict read, its lines disagreeing or none at all (301), the arbiter's
    unread answers), with the roles in `mend`, each once a landing round (`land_mended()`),
    `reask` once a role's mend is used, with the roles to ask afresh in `reask`, each once a
    landing round (`land_reasked()`, 264), or `stop`, with why: a red gate or check, a kept
    change, a mendable problem beside one of those, or one still there after its mend and its
    reask, which names `/sdlc:ship`.
    It writes nothing but with `record`, which the land skill passes: then a `stop` is written to
    `runs/land-step.md` with its problems, for the board. git's answers are kept for this call
    alone (`factory.memo_call`, 326, 388 R1)."""
    return _land_verdicts_step(root, ident, record)


def _land_verdicts_step(root: Path, ident: str, record: bool) -> int:
    """`cmd_land_verdicts()`'s body, under the memo it opens."""
    cfg, _ = factory.load_config(root)
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    n = factory.land_round(folder)
    if not n:
        return factory.emit({"change": folder.name, "round": None, "next": "pass", "missing": []})
    out = land_verdict(root, folder, cfg, n)
    if record and out["next"] == "stop":
        factory._record_land(root, folder, "stop", out["problems"])
    return factory.emit(out)


def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    """Landing round `n`'s verdicts and the step it takes next, as `land-verdicts` emits them for
    the round under way: the one reading of whether a landing review passed, which
    `resolution_signals()` asks too, `settled` (see `_land_gate_state()`)."""
    path = folder / "reviews" / f"land-{n}"
    # Every reviewer at the run's depth only for a resolved conflict (456 R19): an old fix's ask
    # file is read as none, since the landing never edits code.
    resolved = (folder / "runs" / "land-resolved").is_file()
    rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
    wanted = list(run["reviewers"]) if resolved else ["behaviour"]
    problems = []
    # Kept apart as they're added, by the role that mends each, as `loop_state()` keeps them: a
    # missing `## Evidence`, no verdict read (lines that disagree, or none at all, 301), the
    # arbiter's unread answers.
    mendable: dict[str, list[str]] = {}
    reviews = land_reviews(path, wanted)
    unrun, forged = factory.unrun_replies(root, folder)
    for role in wanted:
        file = path / f"{role}.md"
        if not file.is_file():
            continue
        # A reply whose session couldn't run its commands for the machine's room is never counted
        # (419 R12): left out of `reviews`, its role's to give again.
        rel = f"reviews/land-{n}/{role}.md"
        if rel in unrun:
            reviews.pop(role, None)
            problem = factory.unrun_problem(rel, unrun[rel])
            problems.append(problem)
            mendable.setdefault(role, []).append(problem)
            continue
        if role not in reviews:
            problem = factory.unread_problem(n, role, "land", file)
            problems.append(problem)
            if factory.verdict_unread(file):
                mendable.setdefault(role, []).append(problem)
            continue
        if role in factory.evidence.RUNS_THE_CHANGE:
            found = factory.evidence.evidence_problems(root, folder, file, role)
            problems += found
            mendable.setdefault(role, []).extend(found)
    missing = [r for r in wanted if r not in reviews]
    verified, wrong = factory.read_verified(
        path / factory.VERIFIED, n, reviews, f"reviews/land-{n}/{factory.VERIFIED}"
    )
    problems += wrong
    if wrong:
        mendable["arbiter"] = wrong
    # Each role is mended once a landing round, then asked afresh once (264), counted apart from
    # every build round's: `left` has a mend left, `spent` a reask left.
    owed = {role: found for role, found in mendable.items() if found}
    mends, reasks = land_mended(folder, n), land_reasked(folder, n)
    left = [r for r in owed if r not in mends]
    spent = [r for r in owed if r in mends and r not in reasks]
    replies = {p for found in owed.values() for p in found}
    # A gate or accept record the script didn't write is never read as a verdict (199): a stop,
    # never mended, whatever the round has settled.
    for record in (factory.land_gate_path(folder, n), factory.accept_path(folder)):
        if record.is_file() and not factory.vouched(root, folder, record):
            problems.append(
                f"{record.relative_to(folder).as_posix()} isn't a record the script wrote: ship "
                "it by hand"
            )
    # An agent's edit of the person's ledger or the spec, in a build or a landing session (276).
    problems += factory.edit_problems(root, folder)
    # A note of unrun replies the script didn't write is a stop, never read as none (419 R9).
    if forged:
        problems.append(forged)
    # The rebased change is gated by the script before any reviewer reads it, as each build was.
    # Red is a stop, never a fix: the landing has no builder round, so the person ships it.
    gate = _land_gate_state(root, folder, n, settled)
    if gate and gate["current"] == "FAIL":
        problems.append(
            f"the gate failed on the change as rebased (exit {gate['exit']}), in "
            f"build/land-{n}.gate.md: ship it by hand"
        )
    # So are its acceptance checks, on its commit as rebased, after the gate and before review.
    has_checks = (folder / "checks.md").is_file()
    accept = _accept_state(root, folder, settled) if has_checks else "PASS"
    if accept == "FAIL":
        problems.append(
            f"its acceptance checks failed on the change as rebased, in "
            f"{factory.accept_path(folder).relative_to(folder).as_posix()}: ship it by hand"
        )
    out = {"change": folder.name, "round": n, "reviews": reviews, "missing": missing,
           "resolved": resolved, "gate": gate, "accept": accept,
           "problems": problems, "mend": [], "reask": []}  # fmt: skip
    asks = any(r["verdict"] == "CHANGES" for r in reviews.values())
    replied = bool(problems) and set(problems) <= replies
    if replied and left:
        out["next"], out["mend"] = "mend", left
    elif replied and spent:
        out["next"], out["reask"] = "reask", spent
    elif replied:
        num = folder.name.split("-", 1)[0]
        out["next"] = "stop"
        problems.append(
            f"the reply still won't read after its mend and a fresh session in landing round {n}: "
            f"ship it by hand with /sdlc:ship {num}"
        )
    elif problems:
        out["next"] = "stop"
    elif gate and gate["current"] is None:
        out["next"] = "gate"
    elif accept is None:
        out["next"] = "accept"
    elif missing:
        out["next"] = "review"
    elif asks and verified is None:
        out["next"] = "arbitrate"
    elif verified and verified["kept"]:
        num, kept = folder.name.split("-", 1)[0], len(verified["kept"])
        # Back to the factory (456 R19): a patch round builds the kept lines, then it lands.
        why = (
            f"the landing review kept {kept} change(s): build them with /sdlc-factory:build "
            f"{num}, then land it"
        )
        out["next"], out["problems"] = "stop", [why]
    else:
        out["next"] = "pass"
    return out


def land_reviews(path: Path, roles: list[str]) -> dict[str, dict]:
    """The replies in landing round folder `path` of each of `roles` whose verdict reads
    (`opening()`), `{role: {verdict, changes}}`: a role with no file, none read, or a CHANGES that
    lists no change (419 R4, `bare_changes()`'s case, a mend's), is left out."""
    reviews = {}
    for role in roles:
        file = path / f"{role}.md"
        if not file.is_file():
            continue
        lines = file.read_text(encoding="utf-8").splitlines()
        if found := factory.opening(lines, factory.VERDICT_RE):
            at, m = found
            changes = [c.group(1) for c in map(factory.CHANGE_RE.match, lines[at + 1 :]) if c]
            if m.group(1) == "CHANGES" and not changes:
                continue
            reviews[role] = {"verdict": m.group(1), "changes": changes}
    return reviews


def kept_at_landing(folder: Path) -> dict | None:
    """What the newest landing round with a reply kept (311 R1), for a patch round to build (456
    R9): `{round, lines}`, each line `<role>: <change>` as the reviewer asked it
    (`read_verified()`). None when that round kept nothing, or its `verified.md` is missing or
    doesn't read (the mend's business). An empty round a stack opened is passed over."""
    found = [p for p in (folder / "reviews").glob("land-*") if p.is_dir() and p.name[5:].isdigit()]
    for path in sorted(found, key=lambda p: int(p.name[5:]), reverse=True):
        roles = sorted(p.stem for p in path.glob("*.md") if p.name != factory.VERIFIED)
        if not roles:
            continue
        k = int(path.name[5:])
        reviews = land_reviews(path, roles)
        verified, wrong = factory.read_verified(path / factory.VERIFIED, k, reviews)
        if wrong or not verified or not verified["kept"]:
            return None
        lines = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
        return {"round": k, "lines": lines}
    return None
