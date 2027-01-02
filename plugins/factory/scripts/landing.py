"""landing — the factory's landing, apart from `factory.py` so a review can name it.

What lives here is the factory's one place that commits: `land` (`cmd_land()`,
`cmd_land_close()`, which moves a change's branch onto the base past the `Close` commits before
it), `land-check`, `land-verdicts` and `precheck`, the dispositions, the signals and the read-only
list, every commit and amend (`_land_commit()`, `_amend_record()`, `_amend_patch()`) and the
helpers both halves of the landing call. The train (`train`, its state `TRAIN_STATE` in the git
common dir, `train --run`'s loop under `TRAIN_RUN_LOCK`) and `resolve` (`cmd_resolve()` and the
rebase it stacks a change with) are `train.py`'s, and the patch round's commands and their own
readers `patch_round.py`'s (500), each reached as `factory.train.<name>` and
`factory.patch_round.<name>`. This repo lists the file in `[review] sensitive`, read from the base
branch, so a change touching it is reviewed at full depth with the security reviewer, while a
change elsewhere in `factory.py` can stay light.

The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is one of those commands, or when only code here calls it; anything `factory.py`
also calls stays there, and one only `train.py` or `patch_round.py` calls goes there. So
`factory.py` keeps `agent` (the landing tasks included: the factory runs a `claude` session only
through `_claude()`, reached from `agent`, which calls `cmd_seed_spec()` for a seed's spec draft
and `cmd_autopilot_agent()` for autopilot's sessions), `gate` and `check` (`_run_check()`, the one
function that runs a host's check and build; the host's other commands are `open-seed`'s
worktree setup, `_run_setup()`, and `shots()`'s `[ui] serve` and `[ui] shoot`), the landing-step
record (`_record_land()`, `read_land_step()`, which the board's copies follow) and the review's
depth. A constant moves only when it is named or its whole commented block moves.

`factory.py` loads this file by path and binds `factory` here to a live view of its own names right
after (its own `_Names`: the factory never imports `sdlc.py`, and neither does this file). Every
name this code shares with the rest of the script (`_git`, `_sdlc`, `emit`, `find_change` …) is
read as `factory.<name>` when it runs, so a test's stand-in on the loaded `factory` module reaches
it; `factory.py` calls this file's names as `landing.<name>`, and the tests as
`factory.landing.<name>`. `factory` is unbound while this file loads, so nothing evaluated at load
may read it, and this file has no path of its own.

What it keeps: it commits only through `sdlc.py`'s own `ship` and `close` of the factory's own
version (`factory.sdlc_path()`); a branch moves only by `resolve --onto`, `land --close`,
`train --eject` and `--stop`, each printing its undo, `land --close` here and the rest in
`train.py`, whose loop runs `RUN_STEPS` and no other command. Of those steps, two run a host's
command: `accept` (a change's own checks, as stacked, only
while `checks_clearance()` clears them: the file the person's yes covered, or changed commands
`read_only_command()` passes and the approver judged harmless, never the approver alone) and
`gate --land --build` (the base branch's `[commands] build`, once at the tip, `build_due()`).
Before the yes, `land-check` (and `land --by auto`'s recheck) runs one more, the base branch's
`[land] probe`, from a fresh base tree, read-only, its answer a signal alone (`run_probe()`, 365).
The host's deploy, the base branch's `[commands] land_deploy`, is never one of the factory's: `land
--close` runs it through `sdlc`'s close, which runs it once after the change lands (448). Here it
is only named: a `deploy` signal on every change (`base_deploy()`), so no batch that deploys
passes itself, the question's clause and `shown`'s line, and the loop's stop after a close whose
deploy stopped, in any state but done, the change landed (`train.py`'s `_deploy_stop()`, 488),
with each close's deploy in the exit JSON's `deploys`.

Where the base branch's committed `[git] land` is `"pr"` (`through_pr()`, 555), `land-check` and
`train --begin` refuse first by `sdlc.py pr-check` (`pr_refusals()`), but for a base only behind,
which land-check lets through and begin pulls first by `sdlc.py pull-base` (683), and `land
--close` proposes the train's next change through `sdlc.py close`, read with its `--check` first
and run with `--approved` only for the deploy and cleanup the yes named (`_pr_propose()`,
`_approved()`), then reads it once a step and finishes it with the same close once GitHub has
merged it (`_pr_waiting()`, `finished()`). Once proposed, nothing here writes in its worktree or
moves its branch; it pushes nothing, and never merges, approves or reviews a pull request. A train
begun on the person's `yes, land directly` (686) closes each change it didn't add through `sdlc.py
close --way direct` instead, with the key close's own `--check` printed, the change marked in the
train's state until close's record settles it (`_direct_close()`, `_direct_resume()`): close
pushes, never this file.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import tempfile
import tomllib
import unicodedata
from collections import Counter
from collections.abc import Iterator
from contextlib import contextmanager, suppress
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
        factory.train._train_fail(root, folder, plain or why)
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
    In a train, the tip's PASS covers every change stacked under it (`train_names()`). A bisect's
    attempt is never read as either (`train.covers()`, 564 R9): it only settles the bisect. Where
    the pull requests' named checks are the gate (`pr_gated()`, 708 R4), its command is the base
    branch's `[commands] pr_rest`, or the leak scan alone, whatever `check` says."""
    base = factory._base(root)
    named = factory.train.train_names(root, folder)
    gated = pr_gated(root, named[0] if named else None)
    command = factory._base_check(root, base) if base else None
    if gated:
        command = factory._base_command(root, base, "pr_rest") or PR_SCAN_ONLY
    if command is None:
        return None
    # In a train the tip's gate stands in for each change's own: a PASS on a commit that has the
    # change's stacked commit as an ancestor gated this change as it stands in the stack.
    if named is not None:
        state, mine = named
        stacked = mine.get("stacked")
        for g in reversed(state["gates"]):
            if factory.train.covers(g, gated) and _is_ancestor(root, stacked, g["commit"]):
                return {"command": command, "current": "PASS", "exit": g["exit"]}
    record = factory.read_gate_file(factory.land_gate_path(folder, n)) or {
        "attempts": [],
        "fails": 0,
    }
    own = [a for a in record["attempts"] if a["scope"] != "bisect"]
    last = own[-1] if own else None
    ran_on = last and (settled or last["build"] == factory.landed_build(root))
    current = last["verdict"] if ran_on else None
    return {"command": command, "current": current, "exit": last["exit"] if last else None}


def land_mended(folder: Path, n: int) -> set[str]:
    """The roles `agent` has mended in landing round `n`, from the `<role> land-<n>` lines of
    `runs/mended`: a landing round's allowance, apart from every build round's (`mended()`)."""
    path = folder / factory.run_records.MENDED
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    pairs = (line.partition(" ") for line in lines)
    return {
        factory.run_records.RENAMED.get(r, r) for r, _, rnd in pairs if rnd.strip() == f"land-{n}"
    }


def land_reasked(folder: Path, n: int) -> set[str]:
    """The roles `agent` has asked afresh in landing round `n` (264), from the
    `<role> land-<n> reask` lines of `runs/mended`, which `land_mended()` skips."""
    path = folder / factory.run_records.MENDED
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    want = [f"land-{n}", factory.REASK]
    return {
        factory.run_records.RENAMED.get(p[0], p[0]) for p in map(str.split, lines) if p[1:] == want
    }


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
    """The release impact the approver proposed in `decision.md`'s `- IMPACT:` line, `breaking`
    for the `major` one from before 546 says."""
    path = folder / "decision.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        if m := factory.IMPACT_RE.match(line):
            return factory.run_records.impact_now(m.group(1))
    return None


def conflicts_resolved(folder: Path) -> list[str]:
    """Every file the change's `conflicts.md` says `sdlc.py resolve` merged, each once, in order,
    by `run_records.resolved_files()` (515 R7), the file read strictly as UTF-8: the name and
    shape of `sdlc.py`'s own `conflicts_resolved()`, the same file's other reader."""
    record = folder / factory.run_records.CONFLICTS
    return factory.run_records.resolved_files(
        record.read_text(encoding="utf-8") if record.is_file() else ""
    )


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
    files = conflicts_resolved(folder)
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
    line in one pair of backticks as the bare one (`run_records.unwrapped()`), as a `- RECOVER:`
    does (368)."""
    path = folder / "decision.md"
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    undone, i = {}, 0
    while i < len(lines):
        line, i = lines[i], i + 1
        bare = factory.run_records.unwrapped(line)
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
    through `run_records.unwrapped()`) never one of them; and the index after the last one taken.
    How `read_proposals()` and `read_recover()` read an item wrapped onto the lines below it."""
    under, j = [], i
    while j < len(lines):
        nxt = lines[j]
        if not nxt.strip():
            j += 1
            continue
        bare = factory.run_records.unwrapped(nxt)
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
    the bare one, as an `- ESCALATED:` line does (`run_records.unwrapped()`), and is quoted as
    written when it doesn't read (298 R1, R2). Read by the landing's `recover`, its preview and the
    commit's `How to recover:`."""
    path = folder / "decision.md"
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    items, unread, i = [], [], 0
    while i < len(lines):
        line, i = lines[i], i + 1
        bare = factory.run_records.unwrapped(line)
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
    rounds at the run's depth, a nit a done patch round fixed read `fixed`, 660): the one reading
    the landing files nits from."""
    rounds = factory._rounds_at_depth(root, folder, cfg)[0]
    return factory.agent_findings(rounds, factory.patch_fixed_nits(root, folder))


def decision_shown(folder: Path) -> list[str]:
    """The current `decision.md`'s plain notes (465 R1, 831 R3), never an archived decision's: its
    `- SHOWN:` notes as `run_records.shown_items()` reads them (515 R6), the file read strictly as
    UTF-8. [] without a decision."""
    return _decision_notes(folder, factory.run_records.shown_items)


def decision_unchecked(folder: Path) -> list[str]:
    """The current `decision.md`'s notes on what no reviewer checked (831 R3): its `- UNCHECKED:`
    notes as `run_records.unchecked_items()` reads them, as `decision_shown()` reads the plain."""
    return _decision_notes(folder, factory.run_records.unchecked_items)


def _decision_notes(folder: Path, read) -> list[str]:
    path = folder / "decision.md"
    if not path.is_file():
        return []
    return read(path.read_text(encoding="utf-8").splitlines())


def warnings_by_check(checks: list[dict], warnings: list[str]) -> dict[str, str]:
    """Each of `sdlc.py`'s `warnings` for a change's `checks` (511 R6, R7), by the check it names:
    a warning starts `checks.md: ## <name>: `, matched to the longest name that fits, so a name
    holding `: ` takes only its own."""
    names = sorted((c["name"] for c in checks), key=len, reverse=True)
    out: dict[str, str] = {}
    for warning in warnings:
        name = next((n for n in names if warning.startswith(f"checks.md: ## {n}: ")), None)
        if name is not None:
            out.setdefault(name, warning)
    return out


def skipped_reviewers(folder: Path) -> list[dict]:
    """The reviewers the run's builder skipped that stood (569 R12), each `{"role", "why"}`, from
    the `SKIPPED:` lines of the run's last reading, `runs/step.md`; none without one."""
    try:
        text = (folder / factory.run_records.STEP).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    return (factory.run_records.read_step(text) or {}).get("skipped") or []


def left_out_reviewers(folder: Path) -> list[dict]:
    """The UI reviewers the run's last round left out, their shots the base's (651 R14), each
    `{"role", "why"}`, from the `LEFT-OUT:` lines of `runs/step.md`; none without one."""
    try:
        text = (folder / factory.run_records.STEP).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    return (factory.run_records.read_step(text) or {}).get("left_out") or []


def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    """What the batch's yes approves for change `folder`, each part empty when it has none: its
    acceptance checks, each `passed` when its accept record is a vouched, current `PASS`
    (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its `warning`, the
    line `sdlc.py` wrote of it, else None (`warnings_by_check()`, 511 R7), and its `timeout` when
    it sets its own (`own_limit()`, 529), its person's steps
    (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes,
    each with its whole text (`note_items()`) and the disposition the approver proposed for its
    first line or its whole text (a seed titled by the note's first sentence when none was; a bug
    with what the question shows of it; a nit with its weights and what the question shows of it,
    or, when it can't be filed, a seed saying why, 371), its assumed decisions (the open
    defaults, each with what the build assumed, its first `- OPTION:`, and the approver's
    `- CONFIRM:` reason, each None when it has none, and `replaces`, the lines it replaced and who
    raised each, only when it replaced one, `_replaced()`; never one the build doesn't follow
    yet, `factory.unfollowed_defaults()`, 693 R7), the defaults the approver settled, each with its
    reason, never among those to confirm, those it settled that the person overturned
    (`overturned`, each `{id, text, reason, answer}`, R15), the `How to recover:` lines its commit
    will carry, and, read from its worktree `root` with `cfg`, the agents' nits to file as `[nit]`
    entries (`nit_findings()`'s `file`, with the line the question shows of each); the reviewers
    its builder's panel skipped, each with its reason (`skipped_reviewers()`, 569 R12), the UI
    reviewers its last round left out (`left_out_reviewers()`, 651 R14), and the
    round whose full-depth behaviour review lets the landing leave its own out after a clean
    rebase and a green gate (`trim`, `trim_round()`, 651 R4, else None): shown, never a risk
    signal; for an ESCALATE, how each of its reasons was cleared (`escalation_lines()`); and the
    approver's notes, `shown` (`decision_shown()`) and `unchecked` (`decision_unchecked()`, 831
    R3), of which only the second is a signal (`land_signals()`)."""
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
    where = root or folder.parents[2]
    # One reading of the rounds serves the nits and whether the landing would leave its behaviour
    # review out, but for the gate (651 R4).
    rounds, _, run = factory._rounds_at_depth(where, folder, cfg or factory.load_config(where)[0])
    trim = trim_round(where, folder, run, rounds)
    found = (
        factory.agent_findings(rounds, factory.patch_fixed_nits(where, folder))
        if root is not None and cfg is not None
        else []
    )
    nits = [
        {**n, "shown": f"[nit] {n['title']} ({n['theme']}, {n['cost']}, {n['value']}; "
                       f"{', '.join(n['paths'])})"}
        for n in (i["file"] for i in found) if n
    ]  # fmt: skip
    ledger = factory.read_ledger(folder)
    confirms = factory.approver_weighing(folder)[2]
    # A default the build doesn't follow yet is never one the yes confirms (693 R7).
    unfollowed = {u["id"] for u in factory.unfollowed_defaults(where, folder)}
    checks = (pre.get("checks") or {}).get("checks") or []
    # Passed when its accept record is a vouched, current `PASS` (308 R11): `precheck`'s during
    # the build, or `accept`'s since, on the build and `checks.md` as they stand: one verdict for
    # the change's checks together, never each its own. A change shipped whose commit failed is
    # matched on the same digest (`factory.accept_build()`, 308 D3, R12).
    passed = (
        bool(checks)
        and factory.vouched(where, folder, factory.accept_path(folder))
        and _accept_state(where, folder) == "PASS"
    )
    warned = warnings_by_check(checks, (pre.get("checks") or {}).get("warnings") or [])
    return {
        "checks": [{"name": c["name"], "command": c["command"], "passed": passed,
                    "warning": warned.get(c["name"]), **own_limit(c)} for c in checks],
        "person": factory.person_steps(folder),
        "cases": _cases_part(root or folder.parents[2], folder, pre["cases"])
        if _cases_due(pre) else {},
        "undone": undone,
        "assumed": [{"id": d["id"], "text": d["text"],
                     "default": d["options"][0]["option"] if d["options"] else None,
                     "reason": confirms.get(d["id"])} | _replaced(ledger, d["id"]) for d in ledger
                    if d["open"] and d["kind"] == "default" and d["id"] not in unfollowed],
        "settled": [{"id": d["id"], "text": d["text"], "reason": d["settled"]} for d in ledger
                    if d["settled"]],
        # Each settled call the person overturned, with both calls (693 R15).
        "overturned": [{"id": d["id"], "text": d["text"], "reason": d["overturned"],
                        "answer": d["answer"]} for d in ledger if d.get("overturned")],
        "recover": [recover_item(subject, way) for subject, way in recover],
        "nits": nits,
        # The reviewers the build rounds left out on the builder's word (569 R12), as the run's
        # last reading recorded them: shown alone, never a signal.
        "skipped": skipped_reviewers(folder),
        "left_out": left_out_reviewers(folder),
        "trim": trim,
        "escalations": escalation_lines(root or folder.parents[2], folder, ledger),
        # The approver's notes, plain and on what went unchecked (465 R1, 831 R3), and each look
        # the person asked to file (465 R7).
        "shown": decision_shown(folder),
        "unchecked": decision_unchecked(folder),
        "filed": look_filings(root or folder.parents[2], ledger),
        # What its agents told the person, unread (479 R5): the yes reads them.
        "findings": open_findings(ledger),
    }  # fmt: skip


def _replaced(ledger: list[dict], ident: str) -> dict:
    """`{"replaces": [...]}`, the lines the default `ident` replaced, each `{id, source}`, the
    one it superseded first and then back through the chain, its `source` the ledger's words for
    who raised it; `{}` when it replaced none."""
    replaced, seen = [], {ident}
    while prev := next(
        (d for d in ledger if d["superseded_by"] == ident and d["id"] not in seen), None
    ):
        replaced.append({"id": prev["id"], "source": prev["source"]})
        seen.add(ident := prev["id"])
    return {"replaces": replaced} if replaced else {}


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
        (d, factory.run_records.LOOK_FILE_RE.match(d["answer"] or ""))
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
    """What the batch's question calls `as shown`, each change's block of `land_blocks()` one blank
    line apart."""
    return "\n\n".join(land_blocks(batch))


def land_blocks(batch: list[dict]) -> list[str]:
    """Each change's block of what the batch's question calls `as shown`, for the dialog to show
    beside its yes: each change by its name and intent's title, its approver's impact (or none
    proposed) right under it (275 R1), the reviewers its builder skipped with their reasons on
    one `Review:` line (569 R12), with the UI reviewers its last round left out (651 R14), when
    its landing behaviour review runs on a `Review:` line of
    its own (`TRIMMED_SAID`, 651 R4), then each part `land_parts()` gives it, only those it
    has: its checks (one that sets its own limit saying it, 529 R16, each passed one saying so,
    and a check's `warning` on the line after its command, 511 R7), its person's steps, its cases
    and their cap (`to run after your yes` while not `noted`, 632 R8), the host's probe's signal
    (`Host's probe:`, 365 R9), its deploy and the base's
    cleanup (448 R12, 452 R8), each close key its own config sets (`What a close runs, as it
    sets it:`, 452 R6), each undone note with its disposition,
    each assumed decision with what the build assumed and the approver's reason
    (`_assumed_shown()`), each default the approver settled with its reason, under a heading
    naming how to overturn one first, each it settled that the person overturned with both calls
    (`Overturned by you:`, 693 R15), its `How to recover:` lines, the agents' nits to file, by
    their `shown` line, the approver's notes, `Approver's notes on what went unchecked:` and then
    `Approver's notes:` (831 R6), the agents' unread findings `Findings to read:` (479 R6) and the
    `Looks filed:` (465 R7), and for an escalation how each of its reasons was cleared."""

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
        said = []
        if skipped := c.get("skipped"):
            said.append(
                "the builder skipped " + ", ".join(f"{s['role']} ({s['why']})" for s in skipped)
            )
        if left := c.get("left_out"):
            said.append("left out " + ", ".join(f"{s['role']} ({s['why']})" for s in left))
        if said:
            lines.append(f"  Review: {'; '.join(said)}")
        if c.get("trim"):
            lines.append(f"  {TRIMMED_SAID.format(n=c['trim'])}")
        lines += listed("Acceptance checks", [
            f"{k['name']}: {k['command']}{limit_said(k)}"
            + (" (passed on the build as it stands)" if k.get("passed") else "")
            + (f"\n  warning: {k['warning']}" if k.get("warning") else "")
            for k in c["checks"]
        ])  # fmt: skip
        lines += listed("Person's steps", c.get("person") or [])
        if c["cases"]:
            scope = ", ".join(c["cases"]["scope"])
            cap = c["cases"]["cap_usd"]
            ceiling = f"at most ${_usd(cap)}" if cap is not None else "cap unknown: scope unread"
            later = "" if c["cases"].get("noted") else CASES_TO_RUN
            lines.append(f"  Skills' cases ({ceiling}{later}): {scope}")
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
        number = c["change"].split("-", 1)[0]
        lines += listed(f"Settled by the approver (/sdlc-factory:decide {number} D<n> overturns "
                        "one first)",
                        [f"{d['id']}: {d['text']} ({d['reason']})"
                         for d in c.get("settled") or []])  # fmt: skip
        lines += listed("Overturned by you",
                        [f"{d['id']}: {d['text']} → {d['answer']} (the approver had settled it: "
                         f"{d['reason']})" for d in c.get("overturned") or []])  # fmt: skip
        lines += listed("How to recover", c["recover"])
        lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
        # The approver's notes, unchecked first (831 R6), and the looks the person asked to file
        # (465 R7): the yes records the first as seen and holds the second for close to file.
        lines += listed("Approver's notes on what went unchecked", c.get("unchecked") or [])
        lines += listed("Approver's notes", c.get("shown") or [])
        # What its agents told the person, unread (479 R6): the yes records them seen.
        lines += listed("Findings to read",
                        [f"{f['id']} ({f['by']}): {f['text']}"
                         for f in c.get("findings") or []])  # fmt: skip
        lines += listed("Looks filed", [f["shown"] for f in c.get("filed") or []])
        lines += listed("Escalated", c.get("escalations") or [])
        blocks.append("\n".join(lines))
    return blocks


# What the landing last showed, by change, and the text its last question's preview names (510):
# the factory's own state in the git common dir, read here alone (`read_shown()`), written by
# `land-check --asking` (`write_shown()`) and marked used by `train --begin --by person`
# (`train.mark_shown()`, 843), never committed: a write with no WAIT, state like the main lock. A
# way to read the terms, never the terms.
LAND_SHOWN = "sdlc-factory-land-shown.json"
LAND_SHOWN_TEXT = "sdlc-factory-land-shown.md"
SHOWN_CHANGED = "What changed since each change's last landing question (its full terms below):"
# The single lines `land_blocks()` writes with no head above them, by label: each is an item of its
# own, and its label the head of the `  - ` items under it (the skills' cases' failures).
SINGLE_LINE_RE = re.compile(
    r"^  (Impact|Skills' cases|Host's probe|Deploy after its close|Cleanup after its close)\b"
)
# A part's head, `  <Head>:`, with its items under it.
PART_HEAD_RE = re.compile(r"^  [^\s-].*:$")


def block_items(lines: list[str]) -> list[tuple[str | None, str]]:
    """One change's block of `land_blocks()` as `(head, item)` pairs, in order (510 R4): a `  - `
    line with the lines under it that are neither an item nor a head, joined by single spaces,
    under the part's head above it; any other line an item of its own with no head."""
    found: list[tuple[str | None, list[str]]] = []
    head, taking = None, False
    for line in lines:
        if line.startswith("  - "):
            found.append((head, [line[4:].strip()]))
            taking = True
        elif single := SINGLE_LINE_RE.match(line):
            found.append((None, [line.strip()]))
            head, taking = single.group(1), False
        elif PART_HEAD_RE.match(line):
            head, taking = line.strip()[:-1], False
        elif taking:
            found[-1][1].append(line.strip())
        else:
            found.append((None, [line.strip()]))
            taking = False
    return [(h, " ".join(p for p in parts if p)) for h, parts in found]


def read_shown(root: Path) -> tuple[dict | None, str | None]:
    """The landing's record of what it last showed (`LAND_SHOWN`), or None with none; one that
    won't read, or isn't `{asked, batch, changes: {<change>: {asked, lines, checks_sha}}}`, is
    None and a warning saying so (510 R8), never a refusal. An entry from before 764 has no
    `checks_sha`, and still reads; so does one with no `kinds`, or `kinds` of any shape (817 R1),
    which only `train --begin` reads (`train.begin_signals()`)."""
    where = factory._slot_dir(root)
    path = where / LAND_SHOWN if where else None
    if path is None or not path.exists():
        return None, None
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return None, f"{LAND_SHOWN} couldn't be read, so nothing is named as changed: {e}"

    def text(x) -> bool:
        return isinstance(x, str)

    def entry(e) -> bool:
        if not isinstance(e, dict):
            return False
        lines, sha = e.get("lines"), e.get("checks_sha")
        hashed = sha is None or text(sha)
        return text(e.get("asked")) and isinstance(lines, list) and all(map(text, lines)) and hashed

    shaped = (
        isinstance(record, dict) and text(record.get("asked"))
        and isinstance(record.get("batch"), list) and all(map(text, record["batch"]))
        and isinstance(record.get("changes"), dict) and all(map(entry, record["changes"].values()))
    )  # fmt: skip
    if not shaped:
        return None, (
            f"{LAND_SHOWN} isn't a record of what the landing showed: nothing is named as changed"
        )
    return record, None


def shown_changes(names: list[str], blocks: list[str], record: dict | None) -> str | None:
    """What changed in each change's block since its last landing question (510 R4), item by item
    (`block_items()`), multiples counted: each change of `names` in order, then each of the
    record's last batch it left. None when no change in `names` has an entry: a first showing."""
    changes = (record or {}).get("changes") or {}
    if not any(n in changes for n in names):
        return None
    last = record.get("batch") or []

    def said(sign: str, item: tuple[str | None, str]) -> str:
        head, text = item
        return f"  {sign} {head}: {text}" if head else f"  {sign} {text}"

    def surplus(these: list, those: list) -> list:
        over = Counter(these) - Counter(those)
        kept = []
        for item in these:
            if over[item] > 0:
                over[item] -= 1
                kept.append(item)
        return kept

    out = [SHOWN_CHANGED]
    for name, block in zip(names, blocks, strict=True):
        entry = changes.get(name)
        if entry is None:
            out.append(f"- {name}: new to the batch, shown for the first time")
            continue
        new, old = block_items(block.splitlines()), block_items(entry["lines"])
        added, gone = surplus(new, old), surplus(old, new)
        moved = f"{len(added)} added, {len(gone)} gone" if added or gone else "unchanged"
        joined = "" if name in last else "new to the batch, "
        out.append(f"- {name} (shown {entry['asked']}): {joined}{moved}")
        out += [said("+", i) for i in added] + [said("−", i) for i in gone]
    out += [f"- {name}: left the batch" for name in last if name not in names]
    return "\n".join(out)


def write_shown(
    root: Path,
    names: list[str],
    blocks: list[str],
    text: str,
    record: dict | None,
    direct: bool = False,
    shas: dict[str, str | None] | None = None,
    kinds: dict[str, list[str]] | None = None,
) -> tuple[str | None, str | None]:
    """Record what the question asked now shows (510 R2, R3): `text`, its preview uncut, in
    `LAND_SHOWN_TEXT`, then `LAND_SHOWN`, each written atomically in the git common dir, each
    change of `names` with its block's lines, the time and the `checks_sha()` it showed (`shas`,
    read before its checks were, 764), its distinct signal kinds in `SIGNAL_KINDS` order (`kinds`,
    its batch entry's `signal_kinds`, 817 R1), every other entry kept while its change
    is still open (`find_change()` from its own worktree finds it), and `direct: true` when the
    question offered `yes, land directly` (686 R5), which `train --begin --way direct` reads. The
    text file's path as the preview names it (`shown_path()`), or None and a warning when a write
    fails (R8)."""
    where = factory._slot_dir(root)
    if where is None:
        return None, None
    now = factory._utc_now()
    kept = {
        name: entry
        for name, entry in ((record or {}).get("changes") or {}).items()
        if name not in names
        and factory.find_change(factory.change_root(root, name), name)[0] is not None
    }
    asked = {
        n: {
            "asked": now, "lines": b.splitlines(), "checks_sha": (shas or {}).get(n),
            "kinds": [k for k in SIGNAL_KINDS if k in (kinds or {}).get(n, ())],
        }
        for n, b in zip(names, blocks, strict=True)
    }  # fmt: skip
    new = {"asked": now, "batch": names, "changes": {**kept, **asked}}
    if direct:
        new["direct"] = True
    try:
        factory._write_atomic(where / LAND_SHOWN_TEXT, text)
        factory._write_atomic(where / LAND_SHOWN, json.dumps(new, indent=2, ensure_ascii=False))
    except OSError as e:
        return None, f"what the landing showed couldn't be recorded ({LAND_SHOWN}): {e}"
    return shown_path(root, where / LAND_SHOWN_TEXT), None


def asking_refusal(root: Path) -> str | None:
    """Why `land-check --asking` may not record a question here (510 R7), or None: only a question
    a person is asked is recorded, so neither an agent's session nor autopilot, which asks no
    one, can make a line no person saw read as unchanged."""
    if os.environ.get(factory.AGENT_SESSION_ENV):
        return (
            "land-check --asking records the question a person is asked, never in an agent's "
            f"session: {factory.AGENT_SESSION_ENV} is set"
        )
    if factory.autopilot_running(root):
        return "land-check --asking records the question a person is asked: autopilot asks no one"
    return None


def shown_path(root: Path, path: Path) -> str:
    """`path` as a preview names it (510 R6): from the main checkout when inside it, else whole."""
    main = factory.main_checkout(root).resolve()
    try:
        return path.resolve().relative_to(main).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def _assumed_shown(d: dict) -> str:
    """An assumed default as the landing shows it: `D3: <question> — assumed: <default> (replaces
    D2, raised by <who>; D1, raised by <who>) (the approver: <reason>)`, each of the last three
    only when `land_parts()` has it."""
    line = f"{d['id']}: {d['text']}"
    if d.get("default"):
        line += f" — assumed: {d['default']}"
    if d.get("replaces"):
        replaced = "; ".join(f"{r['id']}, raised by {r['source']}" for r in d["replaces"])
        line += f" (replaces {replaced})"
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


def _patch_reviewed(folder: Path, k: int) -> bool:
    """Whether done patch round `k` was reviewed: its done record's `REVIEWED: yes`."""
    lines = factory.patch_path(folder, k, "done").read_text(encoding="utf-8").splitlines()
    said = next((m.group(1) for x in lines if (m := factory.PATCH_REVIEWED_RE.match(x))), "no")
    return said == "yes"


def _hashes_at(root: Path, rev: str, paths: list[str]) -> dict[str, str] | None:
    """Each of `paths` as tree-ish `rev` holds it, hashed as a snapshot hashes a file
    (`_tree_hashes()`): its content's sha256, or `deleted` where `rev` holds no file there. None
    when git can't read `rev`. The content is read as a checkout would write it (`cat-file
    --filters`: the line endings `.gitattributes` converts, and a filter's smudge such as Git
    LFS's), since a snapshot hashes the file on disk, never what git stores (780)."""
    if factory._git(root, "cat-file", "-t", rev) is None:
        return None
    found = {}
    for p in paths:
        done = _git_run(root, ["cat-file", "--filters", f"{rev}:{p}"], binary=True)
        found[p] = hashlib.sha256(done.stdout).hexdigest() if done.returncode == 0 else "deleted"
    return found


def _review_reach(
    root: Path, folder: Path, rounds: list[int], reviewed: dict[str, str], held: str, fork: str
) -> dict[str, str]:
    """`reviewed`, path → the content a review read, a path it doesn't name read as `held` holds
    it, carried through done patch rounds `rounds`, oldest first (761): a round whose done record
    says `REVIEWED: yes` makes its snapshot's content of a path it changed from its `BASE-TREE` the
    reviewed one, but only where that path's content in its `BASE-TREE` was itself reviewed, since
    its reviewers read only what it changed. A path its snapshot doesn't name is as `fork` holds
    it. A round not reviewed, or whose ask record, snapshot or opening tree won't read, adds
    nothing."""
    reviewed = dict(reviewed)
    asks = factory.patch_asks(root, folder)
    for k in rounds:
        record = factory.patch_path(folder, k, "snapshot")
        ask = asks.get(k)
        if ask is None or not _patch_reviewed(folder, k):
            continue
        if not factory.vouched(root, folder, record):
            continue
        snap = factory.read_snapshot_file(record) or {}
        paths = sorted(set(snap) | set(reviewed))
        opened, at_fork = _hashes_at(root, ask["base"], paths), _hashes_at(root, fork, paths)
        was = at_fork if held == fork else _hashes_at(root, held, paths)
        if opened is None or at_fork is None or was is None:
            continue
        for p in paths:
            result = snap.get(p, at_fork[p])
            if opened[p] == result or opened[p] != reviewed.get(p, was[p]):
                continue
            if result == was[p]:
                reviewed.pop(p, None)
            else:
                reviewed[p] = result
    return reviewed


def _review_fork(root: Path, base: str) -> str | None:
    """Where the change left `base` (`git merge-base`), which a path a snapshot doesn't name
    holds; None when git can't say."""
    return factory._git(root, "merge-base", base, "HEAD")


def patch_unreviewed(root: Path, folder: Path, owners: dict | None = None) -> list[str] | None:
    """The paths of a landed change's done patch rounds that its landing commit doesn't hold yet
    (519 R5), each round in `patch_unamended()`, whose content no review read: the commit's content
    carried through those rounds (`_review_reach()`, 761), so a reviewed round clears only a path
    it changed from the commit's own content. Its paths are the very list the amend stages
    (`_patch_item()`), so nothing lands unnamed. None when a round won't read, or git can't read
    the commit or where it left the base, so the landing asks. `owners` is the caller's
    `round_owners()` reading, when it has one (`put_back_owners()`)."""
    asks, paths = factory.patch_asks(root, folder), set()
    rounds = factory.patch_round.patch_unamended(root, folder)
    owners = owners or (factory.round_edits.round_owners(root, folder) if rounds else None)
    for k in rounds:
        item, why = _patch_item(root, folder, k, asks.get(k), owners)
        if why:
            return None
        paths.update(item["paths"])
    if not paths:
        return []
    commit = "REBASE_HEAD" if factory._rebasing(root) else "HEAD"
    base = factory._base(root)
    fork = _review_fork(root, base) if base else None
    held = _hashes_at(root, commit, sorted(paths))
    if fork is None or held is None:
        return None
    reviewed = {**held, **_review_reach(root, folder, rounds, held, commit, fork)}
    now = factory._tree_hashes(root, base, sorted(paths))
    return sorted(p for p in paths if now[p] != reviewed[p])


def land_unreviewed(root: Path, folder: Path, cfg: dict) -> list[str] | None:
    """The paths the change touches whose content no review read: those that hash otherwise than
    in the newest complete build round's snapshot carried through its reviewed done patch rounds
    (`_review_reach()`, 456 R17, 761), so a path changed by hand or by `sdlc.py resolve` after its
    last review stays one until a review reads that edit. A path absent from both is unchanged, and
    the change folders never count (`_changed_paths()`), nor does a path that can never land
    (`_unlanded()`, 415), a gate's output the base ignores. None with no complete round, no
    snapshot of it, or no base branch."""
    rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
    done = [r["round"] for r in rounds if r["complete"]]
    snap = factory.read_snapshot(folder, done[-1]) if done else None
    base = factory._base(root)
    if snap is None or base is None:
        return None
    # A done patch round comes after every build round; without a fork none can be read.
    if fork := _review_fork(root, base):
        patches = sorted(factory.done_patches(root, folder))
        snap = _review_reach(root, folder, patches, snap, fork, fork)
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
# on the base before its first stack (`_bring_up_behind()`), said in its signal and the question;
# a conflict git can't settle there is met at that stack, by the landing agent (580).
BEHIND_SAID = (
    "brought up to date on the base before its first stack, a conflict git can't settle resolved "
    "at that stack by the landing agent and reviewed again"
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
# the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), or how
# its deploy's exit is read (`land_deploy_handover`, read with the deploy, 522), or whether a
# change lands through a pull request at all (`git.land`, 527) and who may land one directly
# there (`git.direct`, 682), so an earlier
# change in a batch sets them for a later close. Copies of `sdlc.py`'s `CONFIG_KEYS`
# names, pinned by a test.
CLOSE_KEYS = (
    ("commands", "land_deploy"), ("commands", "land_deploy_handover"),
    ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    ("archive", "target"), ("archive", "command"), ("git", "push"), ("git", "land"),
    ("git", "direct"), ("release", "remote"),
)  # fmt: skip


def _base_land(root: Path) -> tuple[str | None, str | None]:
    """The base branch's committed `[git] land`, or None, and why it can't be read: its config is
    there and won't parse (679), a copy of `sdlc._land_unread()`'s words. None for both with no
    base branch or no config, which read as `local`."""
    base = factory._base(root)
    text = factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") if base else None
    try:
        git = tomllib.loads(text or "").get("git")
    except tomllib.TOMLDecodeError as e:
        return None, (
            f"{factory.SDLC_CONFIG.as_posix()} on {base} won't parse ({e}), so where a change "
            f"lands can't be read: fix it, commit it on {base}, and run again"
        )
    return (git.get("land") if isinstance(git, dict) else None), None


def through_pr(root: Path) -> bool:
    """Whether the base branch's committed config says `[git] land = "pr"` (555): read at the
    branch, as close reads it, so neither the main checkout's own edit nor a change decides it; a
    config that won't parse is False here and a refusal in `pr_refusals()` (679), as close refuses
    it. A change's own close may still go the other way (R17): `land --close` follows close's
    report."""
    return _base_land(root)[0] == "pr"


# A pull request gate's command where the base branch names no `[commands] pr_rest` (708 R4): its
# leak scan alone, run before every push.
PR_SCAN_ONLY = "(the leak scan alone: the base names no [commands] pr_rest)"


def pr_gated(root: Path, state: dict | None = None) -> bool:
    """Whether a landing's gate is its pull requests' named checks (708 R2): `gate_checks()` names
    some."""
    return bool(gate_checks(root, state))


def gate_checks(root: Path, state: dict | None = None) -> list[str]:
    """The checks a landing's pull requests are gated by (708 R2), or []: the base branch's
    committed config says `[git] land = "pr"` and names a `pr_checks` list of check names, and
    the train, `state`, wasn't begun `--way direct`. Read at the branch on every call, as
    `through_pr()` reads it, never stored in the train's state, so a change can't set its own
    gate; a config that won't parse names none, and `pr_refusals()` refuses it."""
    if (state or {}).get("way") == "direct":
        return []
    base = (state or {}).get("base") or factory._base(root)
    text = factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") if base else None
    try:
        git = tomllib.loads(text or "").get("git")
    except tomllib.TOMLDecodeError:
        return []
    checks = git.get("pr_checks") if isinstance(git, dict) else None
    if not checks or not isinstance(checks, list) or git.get("land") != "pr":
        return []
    return checks if all(isinstance(c, str) and c.strip() for c in checks) else []


# What a prerequisite `sdlc.py pr-check` doesn't find `met` refuses (555 R2, R8), with its way on.
PR_UNMET = "pr-check: {name} is {state}: {do}"


def pr_refusals(root: Path, *, behind_ok: bool = False, pull: dict | None = None) -> list[str]:
    """Where the base branch lands through pull requests (`through_pr()`), each prerequisite
    `sdlc.py pr-check` of the factory's own version finds `unmet` or `unknown`, named with its way
    on (555 R2, R8); [] where it lands locally, with nothing run. pr-check reads the remote and
    GitHub and changes neither, nor anything here; one that can't be read is a refusal too, and
    so is a base config that won't parse (679), whose way can't be told. `behind_ok` and `pull`:
    `_pr_reading()`'s."""
    return _pr_reading(root, behind_ok=behind_ok, pull=pull)[0]


def _pr_reading(
    root: Path, *, behind_ok: bool = False, pull: dict | None = None
) -> tuple[list[str], dict | None, dict | None]:
    """`pr_refusals()`'s refusals, the `base branch` line it let through, or None, and pr-check's
    `direct`, whether a direct landing is offered (686 R1), or None. With `behind_ok`,
    land-check's alone (683 R10), a base line pr-check marks `behind` refuses nothing: `train
    --begin` pulls it first. `pull`, begin's own pull's entry (683 R7): where it left the base as
    it was or found it ahead, the `base branch` refusal is followed by its `line`, which carries
    its why and any hand command."""
    land, unread = _base_land(root)
    if unread:
        return [unread], None, None
    if land != "pr":
        return [], None, None
    main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
    _, out, said = factory._sdlc(["pr-check"], main)
    if not isinstance((out or {}).get("prerequisites"), list):
        return [f"sdlc.py pr-check couldn't be read: {said.strip()[-300:]}"], None, None
    direct = out.get("direct") if isinstance(out.get("direct"), dict) else None
    refusals, passed = [], None
    for p in out["prerequisites"]:
        if p.get("state") == "met":
            continue
        if behind_ok and p.get("name") == BASE_LINE and p.get("behind") is True:
            passed = p
            continue
        text = PR_UNMET.format(name=p.get("name"), state=p.get("state"), do=p.get("do") or "")
        left = (pull or {}).get("state") in ("left", "ahead") and (pull or {}).get("line")
        if p.get("name") == BASE_LINE and left:
            text += f"; pull-base: {' '.join(str(pull['line']).split())}"
        refusals.append(text)
    return refusals, passed, direct


# pr-check's line on the local base branch against the remote's: the one marked `behind` (683).
BASE_LINE = "base branch"
# What land-check's `shown` adds for a base only behind (683 R10), after pr-check's own words.
BEHIND_SHOWN = "{do}. train --begin pulls it first, before any change moves."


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
    one never passes itself: a newest patch round in a state `run_records.PATCH_LIFECYCLE` doesn't
    let land (519), one running a wait, first, since autopilot's hold quotes the first alone; the
    answers `unbuilt_answers()` returns; the newest landing round's kept lines (`kept_at_landing()`)
    and a fix carried from an earlier landing (`carried_fix()`), each until a done patch round's ask
    record names it; and, last, a newest patch round that stopped. Each names the patch round as
    the way on."""
    build = f"/sdlc-factory:build {folder.name.split('-', 1)[0]}"
    out = []
    if found := factory.unbuilt_answers(root, folder):
        ids = ", ".join(u["id"] for u in found)
        out.append(f"answers the build doesn't follow: {ids}: {build} builds them")
    asks, done = factory.patch_asks(root, folder), factory.done_patches(root, folder)
    built = [ask for k, ask in asks.items() if k in done]
    kept, carried = kept_at_landing(folder), carried_fix(root, folder)
    if kept and f"land-{kept['round']}" not in {k["round"] for ask in built for k in ask["kept"]}:
        out.append(f"the landing review kept {len(kept['lines'])} change(s) in "
                   f"land-{kept['round']}: {build} builds them")  # fmt: skip
    if carried and not any(carried["ask"] in ask["directions"] for ask in built):
        out.append(f"a fix asked at an earlier landing is carried, {carried['ask']}: {build} "
                   "builds it")  # fmt: skip
    state = factory.patch_state(root, folder)
    if state and state["state"] not in factory.run_records.PATCH_LIFECYCLE["lands"]:
        said = f"patch round {state['round']}"
        if state["state"] == "stopped":
            out.append(f"{said} stopped: {state['why']}: {build} again")
        elif state["state"] == "running":
            out.insert(0, f"{said} is running: wait for it, or {build} if its session ended")
        elif state["state"] == "aside":
            out.append(f"{said} was {state['why']}: {build} again")  # 614 R8
        else:
            out.insert(0, f"{said} is {state['state']}: {build}")
    return out


def _closes_items(value: str | None) -> list[str]:
    """A `closes:` value's issues, as text: `[12, 15]` or `12, 15` gives `["12", "15"]`."""
    inner = (value or "").strip().removeprefix("[").removesuffix("]")
    return [item.strip() for item in inner.split(",") if item.strip()]


def intent_closes(folder: Path) -> str | None:
    """The issues change `folder` closes: the union of what the records ledger recorded of its
    intent's `closes:` (`factory.recorded_closes()`) and the working copy's, so a build can add
    an issue and never drop one. The working copy's text when it holds every recorded issue (as
    before 219), else the union as `[a, b]`, recorded issues first; None when neither names one.
    The landing's `issue` signal reads it."""
    value = factory._working_closes(folder)
    working = _closes_items(value)
    recorded = [i for r in factory.recorded_closes(folder) for i in _closes_items(r)]
    items: list[str] = []
    for item in recorded + working:
        if item not in items:
            items.append(item)
    if set(items) == set(working):
        return value
    return f"[{', '.join(items)}]"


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
    owners: dict | None = None,
    parts: dict | None = None,
) -> tuple[list, list]:
    """Why change `folder` needs the person at the batch's gate (`signals`), and why it can't land
    in a batch at all, only by hand (`excluded`): what `sdlc.py preflight` reads of its risk, its
    notes, its checks, its skills' cases and its issues, and what the run left in its folder,
    a resolved conflict no reviewer has seen among it (`resolution_signals()`), its acceptance
    checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3) or
    one carries a `warning` (511 R7),
    each hold autopilot recorded on it (`autopilot_holds()`), and a red CI on
    the base branch's tip (preflight's `ci`), and what the build doesn't follow yet
    (`unbuilt_signals()`, 456 R7). The exclusions
    are an irreversible path the approver proposed no way back for, a bug it proposed that
    `bad_bugs()` refuses, and an open default the build doesn't follow yet
    (`factory.unfollowed_defaults()`, 693 R7), which no yes may confirm.
    A nit to file is a signal, so no agent's nit is filed without the person's yes, and so is an
    approver's note on what went unchecked, never a plain one (831 R3). `unreviewed` is
    `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    the same order (216 R25). `behind` is how far the change's branch is behind the base branch
    and the paths both changed since they parted (`_behind_base()`), a signal at `[land] behind`
    commits or more (289 R1), never an exclusion: `train --begin` brings such a change up to date
    before its first stack (`_bring_up_behind()`, 415). With `probe`, the base branch's
    `[land] probe` runs once for the change when set (`run_probe()`, 365 R7): a refusal, or an
    answer it couldn't read, is a signal, never an exclusion (R8). The close keys the change's own
    config sets (`close_keys_set()`, 452 R1) are one `commands` signal, a config that won't parse
    one too (R3); `named`, when given, gets each key the reader named, as `kinds` gets kinds.
    `owners` is the caller's `put_back_owners()`, or before the landing commit its
    `round_owners()`, read once for every reader here (789, 828). `parts`,
    when given, is updated with the `land_parts()` answer read here, so `change_entry()` reads it
    once (817 R13)."""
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
    read = land_parts(folder, pre, worktree, cfg)
    if parts is not None:
        parts.update(read)
    parts = read
    # What the build doesn't follow yet is never confirmed by a yes (693 R7): decided first.
    if unfollowed := factory.unfollowed_defaults(worktree, folder):
        said = "; ".join(f"{u['id']} ({u['source']}): {u['question']}" for u in unfollowed)
        excluded.append(
            f"decisions.md holds defaults the build doesn't follow yet, which no yes confirms: "
            f"{said}: answer each with /sdlc-factory:decide {folder.name.split('-', 1)[0]}"
        )
    undone = parts["undone"]
    if any("bug" in u for u in undone):
        words, said = severity_words(worktree)
        if words is None:
            excluded.append(f"sdlc.py bugs couldn't be read: {said.strip()[-300:]}")
        else:
            excluded += [f"{why}: ship it by hand" for why in bad_bugs(undone, words)]
    # Preflight reads the branch's own intent; the ledger's record of it can't be edited out (219).
    said = pre.get("closes") or {}
    if said.get("closes") or intent_closes(folder):
        add("issue", "came from a public issue (closes:)")
    # Its own issue someone filed, or a register that can't say, lands with a person (585 R11).
    elif said.get("filed"):
        add("issue", f"came from a public issue (its own, #{said['filed'][0]})")
    elif said.get("filed_unread"):
        add("issue", f"may have come from a public issue: {said['filed_unread']}")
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
    elif impact == "breaking":
        add("impact", "impact: breaking")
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
    # An edit on a put-back change no patch round owns (780, 789), which the landing refuses; one
    # that won't read is said only where `no snapshot` doesn't already ask for the same reason, a
    # round's ask record that won't read, and not where a round's tree won't (789 R8).
    unmade = factory.round_edits.unmade_edits(worktree, folder, owners)
    if unmade is None and (unreviewed is not None or _asks_read(worktree, folder)):
        add("unreviewed", f"{UNMADE_SAID}: unread, as git or a patch round's records won't read")
    elif unmade:
        add("unreviewed", *unmade_said(worktree, folder, unmade, " before the yes", owners))
    # Before its landing commit, where `unmade_edits()` reads none, rounds that won't read are
    # refused as `land` refuses them (828), said once, as on a put-back; a change with no patch
    # round asks git nothing more.
    elif (
        factory.patch_rounds(folder)
        and (owners or factory.round_edits.round_owners(worktree, folder)) is None
        and (unreviewed is not None or _asks_read(worktree, folder))
    ):
        add("unreviewed", ROUNDS_UNREAD)
    if not cfg["land"]["auto"]:
        add("auto_off", "land.auto is off on the base branch")
    if n := len((pre.get("undone") or {}).get("items") or []):
        add("undone", f"undone notes to dispose of: {n}")
    # Checks that passed on the build as it stands are no signal (308 D3): the train still runs
    # them again as stacked.
    if n := sum(not c["passed"] for c in parts["checks"]):
        add("checks", f"acceptance checks to run: {n}")
    # A check comparing against `git merge-base` can fail as stacked (511 R7): a line of the same
    # kind, never an exclusion.
    add("checks", *(c["warning"] for c in parts["checks"] if c.get("warning")))
    if n := len(parts["person"]):
        add("person", f"person's steps to run or confirm: {n}")
    # A note on what no reviewer checked (831 R3, R4): a batch holding one never passes itself. A
    # plain note is no signal: the commit, and a report when nobody asked, carry it.
    if n := len(parts.get("unchecked") or []):
        add("shown", f"notes on what went unchecked: {n}")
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
    pr: bool = False,
    joins: bool = False,
    direct: dict | None = None,
    pr_gate: dict | None = None,
    checked: bool = True,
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
    cap (313 R16), of the cases still to run alone while any is, whose clause then says they run
    after the yes and a change whose cases don't pass is left out (`CASES_AFTER_SAID`, 632 R8);
    what the train does (stacked in this order, gated once at the
    tip, a change alone on the base reusing its round gate as `reusable_gate()` allows
    (`REUSE_SAID`, 484 R9), a red tip bisected and the change at fault, or one whose landing
    review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
    landing
    agent and reviewed again, closed in order); the most times it follows `base` moving
    (`land.moves`, the default's when none is given), a move of the register alone aside (270);
    and its four answers, `yes, with a change` (a fix, another impact, or both, 275 R2) among
    them. Without `gated` (a base branch naming no `[commands] check`), it says the tip is
    not gated, and why, in place of the gate's clause (217 R7). With `deploy` (the base branch's
    `land_deploy`, `base_deploy()`), a clause names each change's deploy, run by its close (448
    R12); with `cleanup` (the base's `close_cleanup` while close runs it, `base_cleanup()`), one
    names its cleanup, and when a change's own config sets a close key (`commands`), one says the
    yes covers it taking effect (452 R6, R8). With `pr` (the base branch lands through pull
    requests, `through_pr()`), it opens `Propose` and ends with each change proposed one at a
    time in order and finished as GitHub merges it, never merged by the plugin and the base never
    pushed, in place of the close and its push (`PR_CLOSED`, 555 R3). A batch of two or more
    says what the marshal may do to it (`MARSHAL_SAID`, 596 R17), adding a change that became
    ready since, with no signal, where `joins` (`[land] auto` on, `MARSHAL_JOINS_SAID`, 604 R16).
    With `pr` and `direct` offered (pr-check's, 686 R3), the proposal's terms are followed by the
    direct answer's (`DIRECT_SAID`, and `DIRECT_JOINS` where the marshal may add a change), and
    `yes, land directly` joins the answers after the other yeses, or before them where
    `_recommends()` gives `direct` for the batch and `checked` (the base names a `[commands]
    check`, 779 R1, R2). With `pr_gate`, where the pull
    requests' named checks are the gate (`pr_gated()`, 708 R13), `{rest, checks}`, the gate's
    clause says the local remainder runs once at the tip and each change is gated by its pull
    request's named checks, which the base requires (`PR_GATE_SAID`), never `gated once at the
    tip`."""
    if moves is None:
        moves = factory.DEFAULTS["land"]["moves"]
    n = len(batch)
    names = ", ".join(c["change"] for c in batch)
    parts = ["each shipped with its approver's impact as shown, or the one you give"]
    ceiling, unknown, later = _cases_ceiling(batch)
    with_checks = [c for c in batch if c["checks"]]
    if with_checks and all(k.get("passed") for c in with_checks for k in c["checks"]):
        # Passed before the landing (308 R11), and run again as stacked by the loop itself.
        parts.append("its acceptance checks passed as shown, and run again as stacked")
    elif with_checks:
        # Again as stacked, by the loop itself while `checks.md` is the file this yes covers.
        parts.append("its acceptance checks run as shown, and again as stacked")
    if any(c.get("person") for c in batch):
        parts.append("its person's steps run or confirmed by you as shown")
    if later:
        parts.append(CASES_AFTER_SAID.format(ceiling=_usd(ceiling), unknown=unknown))
    elif any(c["cases"] for c in batch):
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
    if any(c.get("shown") or c.get("unchecked") for c in batch):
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
        f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
        f"{resolved})"
        if gated
        else f"not gated, since {base} names no [commands] check ({resolved}; "
        f"{PATCHED_KEPT_SAID.format(n=factory.TRAIN_PATCHES)})"
    )
    if pr_gate:
        gate = PR_GATE_SAID.format(
            rest=pr_gate["rest"], checks=", ".join(pr_gate["checks"]), base=base,
            patched=PATCHED_SAID.format(n=factory.TRAIN_PATCHES), resolved=resolved,
        )  # fmt: skip
    verb = "Propose" if pr else "Land"
    closed = PR_CLOSED.format(base=base) if pr else "closed in order, pushed as git.push says"
    marshal = f"{MARSHAL_JOINS_SAID if joins else MARSHAL_SAID}, " if n >= 2 else ""
    answers, directly = "yes / yes, with a change / leave one out / no", ""
    if pr and (direct or {}).get("offered"):
        answers = f"yes / yes, with a change / {DIRECT_LAND_ANSWER} / leave one out / no"
        if _recommends(n, checked) == "direct":
            answers = f"{DIRECT_LAND_ANSWER} / yes / yes, with a change / leave one out / no"
        runs = [k for k, command in (("deploy", deploy), ("cleanup", cleanup)) if command]
        directly = (
            f" Or, on {DIRECT_LAND_ANSWER}: {DIRECT_SAID.format(base=base)}"
            + (f", then its {' and '.join(runs)} run as named above" if runs else "")
            + (DIRECT_JOINS if joins and n >= 2 else "")
            + "?"
        )
    return (
        f"{verb} {n} change{'s' if n != 1 else ''} in this order, {names}, {', '.join(parts)}, "
        f"committed, stacked in this order on {base}, {gate}, {marshal}"
        f"brought up to date as often as {base} moves while "
        f"landing, up to {moves} times (a move that touches only the register rebased as each "
        f"change closes, never gated or reviewed again), and {closed}?{directly} ({answers})"
    )


# How the question says the gate runs where the pull requests' named checks are it (708 R13): the
# details' clause, in place of `gated once at the tip`, and the short form's, `{rest}` the base's
# `pr_rest` or `PR_REST_NONE`.
PR_GATE_SAID = (
    "its local remainder ({rest}) run once at the tip ({patched}; {resolved}), and each change "
    "gated by its pull request's named checks ({checks}), which {base} requires before it merges, "
    "a change whose checks fail patched in place and proposed again"
)
PR_GATE_SHORT = (
    "its local remainder ({rest}) run once at the tip, each gated by its pull request's named "
    "checks, "
)
PR_REST_NONE = "the leak scan alone"


# How the question says a batch ends where the base branch lands through pull requests (555 R3),
# in place of the close and its push.
PR_CLOSED = (
    "proposed one at a time in this order, each through its own pull request into {base}, which "
    "GitHub merges by rebase once its rules pass, the next proposed only once the one before has "
    "merged and been finished, each finished as it merges ({base} fast-forwarded to the remote's, "
    "archived, its worktree and branch removed); the plugin never merges a pull request, and "
    "{base} is never pushed"
)


# The answer that lands a batch directly where the base lands through pull requests (686 R3), and
# what it does (R4): the details' terms after the proposal's, the clause for a change the marshal
# adds, and the short form's sentence. `{base}` is the base branch.
DIRECT_LAND_ANSWER = "yes, land directly"
DIRECT_SAID = (
    "each change closed in this order with no pull request, through sdlc's own close, which "
    "pushes its Close commit to the remote's {base} before anything here moves, whatever "
    "git.push says and never forced, then fast-forwards {base} to it, the change archived and "
    "its worktree and branch removed"
)
DIRECT_JOINS = "; a change the marshal adds proposed and waited on as the plain yes would"
DIRECT_SHORT = (
    "Yes, land directly closes each instead with no pull request, its Close pushed to the "
    "remote's {base} first."
)


# The answer the short form recommends where the direct one is offered (779 R3), by
# `_recommends()`'s case, each right after `DIRECT_SHORT`, and what each says of the checks
# (`{checks}`, R4): the pull requests' named checks (`{names}`) where `[git] pr_checks` names them,
# else the base's rules. Never in the details, which a recommendation is no term of (R6).
DIRECT_RECOMMENDED = (
    "Recommended: yes, land directly, since pull requests land one at a time, each waiting for "
    "its own checks and its merge before the next is proposed, while landing directly gates the "
    "batch once at the tip and closes each change with no wait{checks}."
)
PR_RECOMMENDED = (
    "Recommended: yes, since one change lands in about the same time either way, and {checks} "
    "before it reaches {base}, not after."
)
UNCHECKED_RECOMMENDED = (
    "Recommended: yes, since {base} names no [commands] check, so landing directly would check "
    "nothing before the changes land, while {checks} before each reaches {base}."
)
DIRECT_CHECKS_AFTER = (
    "; the checks its pull requests would wait for ({names}) run only once the changes are on "
    "{base}, where its CI runs them"
)
PR_CHECKS_NAMED = "its pull request's named checks ({names}) pass"
EACH_CHECKS_NAMED = "each pull request's named checks ({names}) pass"
PR_RULES = "{base}'s rules run on its pull request"


def _recommends(n: int, checked: bool) -> str:
    """The answer a question offering the direct one recommends (779 R1–R3): `direct` for two or
    more changes on a base naming a `[commands] check`, `pr` for one, and `unchecked` on a base
    naming none, whatever the count."""
    if not checked:
        return "unchecked"
    return "direct" if n >= 2 else "pr"


def _recommended(n: int, base: str, checked: bool, pr_gate: dict | None) -> str:
    """The short form's `Recommended:` sentence for `_recommends()`'s case (779 R3, R4)."""
    case = _recommends(n, checked)
    names = ", ".join(pr_gate["checks"]) if pr_gate else None
    if case == "direct":
        after = DIRECT_CHECKS_AFTER.format(names=names, base=base) if names else ""
        return DIRECT_RECOMMENDED.format(checks=after)
    named = PR_CHECKS_NAMED if case == "pr" else EACH_CHECKS_NAMED
    checks = named.format(names=names) if names else PR_RULES.format(base=base)
    said = PR_RECOMMENDED if case == "pr" else UNCHECKED_RECOMMENDED
    return said.format(checks=checks, base=base)


# What the landing's yes covers of a train's patch rounds (581 R16), with the most a change gets
# (`TRAIN_PATCHES`): the gate's clause, the same where no check gates the tip but for the red, and
# the short form's line.
PATCHED_SAID = (
    "a red tip bisected and the change at fault patched in place by the builder; a change whose "
    "landing review keeps changes patched in place too; up to {n} patch rounds a change, each "
    "gated and, beside its gate, reviewed by the reviewers that raised what it builds and, on a "
    "sensitive path, security (none for one that changes no code, or answers a red alone off a "
    "sensitive path); the train stopping for you on a fourth round, a loop, or a patch that "
    "changes these terms"
)
PATCHED_KEPT_SAID = (
    "a change whose landing review keeps changes patched in place by the builder; up to {n} patch "
    "rounds a change, each reviewed by the reviewers that raised what it builds and, on a "
    "sensitive path, security (none for one that changes no code); the train stopping for you "
    "on a fourth round, a loop, or a patch that changes these terms"
)
PATCHED_SHORT = "A red or a kept change is patched in place, up to {n} rounds a change."


# What the landing's yes covers of the marshal (596 R17), for a batch of two or more alone: the
# long form's clause and the short form's line.
MARSHAL_SAID = (
    "a marshal agent able to change this order (each change kept after what it depends on), put "
    "back a change that can't land on these terms, or stop the train for you"
)
MARSHAL_SHORT = (
    "The marshal may change the order (dependencies kept), put back a change that can't land on "
    "these terms, or stop the train for you."
)
# The same, where the base branch's `[land] auto` is on, so the marshal may also add a change that
# became ready while the train ran (604 R16).
MARSHAL_JOINS_SAID = (
    "a marshal agent able to change this order (each change kept after what it depends on), put "
    "back a change that can't land on these terms, stop the train for you, or add a change that "
    "became ready since, only one with no signal, which lands by=auto"
)
MARSHAL_JOINS_SHORT = (
    "The marshal may change the order (dependencies kept), put back a change that can't land on "
    "these terms, stop the train for you, or add a change that became ready since, only one with "
    "no signal, which lands by=auto."
)


def land_short(
    batch: list[dict],
    base: str,
    gated: bool = True,
    pr: bool = False,
    joins: bool = False,
    direct: dict | None = None,
    pr_gate: dict | None = None,
    checked: bool = True,
) -> tuple[str, list[str]]:
    """The batch's short form (499 R4), from the batch `land_question()` reads: the opening line
    naming each change in order, then a `⚠ ` line for each change's signals, joined by `; ` and
    led by its name, `not gated` and why without a `[commands] check`, and the skills' cases'
    total ceiling when any change has cases (`CASES_AFTER_SHORT` while any is still to run, 632
    R8). With `pr`, the opening says each is proposed, one
    pull request at a time, and finished once GitHub merges it (555 R3). Either way it ends
    saying a red or a kept change is patched in place (`PATCHED_SHORT`, 581 R16), and, for two
    or more, what the marshal may do (`MARSHAL_SHORT`, 596 R17), adding a change that became ready
    since where `joins` (`[land] auto` on, `MARSHAL_JOINS_SHORT`, 604 R16). With `pr` and `direct`
    offered, the opening says what `yes, land directly` does instead (`DIRECT_SHORT`, 686 R4),
    then which answer it recommends and why (`_recommended()`, by the count and `checked`, 779
    R3). With `pr_gate`, `land_question()`'s, the gate is said as `PR_GATE_SHORT` (708 R13)."""
    n = len(batch)
    names = ", ".join(c["change"] for c in batch)
    gate = "gated once at the tip, " if gated else ""
    if pr_gate:
        gate = PR_GATE_SHORT.format(rest=pr_gate["rest"])
    opening = (
        f"Yes lands {n} change{'s' if n != 1 else ''} in this order, {names}: each committed, "
        f"stacked on {base}, {gate}and closed in order."
    )
    if pr:
        opening = (
            f"Yes proposes {n} change{'s' if n != 1 else ''} in this order, {names}: each "
            f"committed, stacked on {base}, {gate}and proposed one pull request at a time, each "
            "finished once GitHub merges it."
        )
        if (direct or {}).get("offered"):
            opening += " " + DIRECT_SHORT.format(base=base)
            opening += " " + _recommended(n, base, checked, pr_gate)
    opening += " " + PATCHED_SHORT.format(n=factory.TRAIN_PATCHES)
    if n >= 2:
        opening += " " + (MARSHAL_JOINS_SHORT if joins else MARSHAL_SHORT)
    eye = [f"{c['change']}: {'; '.join(c['signals'])}." for c in batch if c["signals"]]
    if not gated:
        eye.append(f"Not gated, since {base} names no [commands] check.")
    ceiling, unknown, later = _cases_ceiling(batch)
    if later:
        eye.append(CASES_AFTER_SHORT.format(ceiling=_usd(ceiling), unknown=unknown))
    elif any(c["cases"] for c in batch):
        eye.append(f"A paid run: the skills' cases run, at most ${_usd(ceiling)}{unknown}.")
    return opening, eye


# What the landing's yes says of skills' cases not yet run (632 R8): they run after it, and a
# result it never showed leaves the change out (`cases_unseen()`): the full terms' clause, the
# short form's line, and the change's `Skills' cases` line.
CASES_AFTER_SAID = (
    "its skills' cases run after your yes (at most ${ceiling}{unknown}), a change whose cases "
    "fail, hit the environment, are inconclusive or are skipped left out of the train with the "
    "result shown and the rest landed"
)
CASES_AFTER_SHORT = (
    "A paid run: the skills' cases run after your yes, at most ${ceiling}{unknown}; a change whose "
    "cases fail, hit the environment, are inconclusive or are skipped is left out of the train "
    "with the result shown, the rest landing."
)
CASES_TO_RUN = ", to run after your yes"


def _cases_ceiling(batch: list[dict]) -> tuple[float, str, bool]:
    """The batch's skills' cases' total ceiling, as the question says it: the sum of the caps of
    the cases still to run (due, not `noted`), or of every change's when all are noted (632 R8),
    each change's own cap (313 R16); `, not counting an unread scope's unknown cap` where one is
    unknown (313 F6); and whether any is still to run."""
    cased = [c for c in batch if c["cases"]]
    later = [c for c in cased if not c["cases"].get("noted")]
    caps = [c["cases"].get("cap_usd") for c in later or cased]
    unknown = ", not counting an unread scope's unknown cap" if None in caps else ""
    return sum(cap for cap in caps if cap is not None), unknown, bool(later)


def _behind_count(worktree: Path, base: str) -> int | None:
    """How many commits the base branch has that the change's branch lacks, or None when git
    can't tell: all a train's bring-up reads (693 R20)."""
    branch = factory.current_branch(worktree)
    count = factory._git(worktree, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{base}")
    return int(count) if count and count.isdigit() else None


def _behind_base(worktree: Path, base: str, bound: int) -> tuple[int, list[str]]:
    """How many commits the base branch has that the change's branch lacks (`_behind_count()`),
    and, at `bound` commits or more (`[land] behind`), the paths both the change
    (`factory._changed_paths()`) and the base changed since their merge base, each read with `-z`
    and compared as POSIX paths (289 R1); below it, no paths, git asked nothing more, since
    `land_signals()` reads them only there (817 R12). (0, []) when git can't tell."""
    count = _behind_count(worktree, base)
    if count is None:
        return 0, []
    if count < bound:
        return count, []
    fork = factory._git(worktree, "merge-base", f"refs/heads/{base}", "HEAD")
    moved = _z_listing(worktree, "diff", "--name-only", "--no-renames", "-z", fork,
                       f"refs/heads/{base}") if fork else None  # fmt: skip
    mine = set(factory._changed_paths(worktree, base))
    return count, [p for p in moved or [] if p in mine]


def change_entry(r: dict, cfg: dict, probe: bool = True) -> dict:
    """Ready change `r`'s entry in a landing's batch, as `parking.ready()` lists it: what it is,
    what the yes approves for it, its `signals` and their `signal_kinds`, and `excluded`, why it
    can only land by hand. It is clear when both are empty: `cmd_land_check()` builds its batch
    from it, and a train's `addition_refusal()` reads a change the marshal adds by it, with no
    `probe` (604 R3), which `land --by auto` runs before its commit."""
    worktree = Path(r["worktree"])
    folder = worktree / factory.work_rel(worktree) / r["change"]
    pre, said = _preflight(folder, worktree)
    owners = factory.round_edits.put_back_owners(worktree, folder)
    unreviewed = _unreviewed_at_test(worktree, folder, cfg, owners)
    base = factory._base(worktree)
    bound = cfg["land"].get("behind", factory.DEFAULTS["land"]["behind"])
    kinds: list[str] = []
    named: list[dict] = []
    parts: dict = {}
    signals, excluded = land_signals(
        folder,
        worktree,
        r["decision"],
        cfg,
        pre or {},
        unreviewed=unreviewed,
        kinds=kinds,
        behind=_behind_base(worktree, base, bound) if base else None,
        probe=probe,
        named=named,
        owners=owners,
        parts=parts,
    )
    # The host's probe is given the change's checkout and may edit it: its parts are read again
    # after one ran (817 R13), never reused from before it.
    if not parts or (probe and cfg["land"].get("probe")):
        parts = land_parts(folder, pre or {}, worktree, cfg)
    if pre is None:
        signals = [f"preflight couldn't be read: {said.strip()[-300:]}"]
        kinds = ["unread"]
    entry = {
        "change": r["change"], "worktree": r["worktree"], "decision": r["decision"],
        "impact": read_impact(folder), "signals": signals, "signal_kinds": kinds,
        "overlaps": r["overlaps"],
        "intent": intent_parts(folder), **parts,
        "build": bool(base) and factory.train.build_due(worktree, base),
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
    return {**entry, "excluded": excluded}


def cmd_land_check(root: Path, idents: list[str], asking: bool = False) -> int:
    """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
    with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
    whether
    it calls for the base branch's build (`build`, `build_due()`), its host probe's signal
    (`probe`, only when it has one, 365 R2) and why any is left out, the
    question to ask (`land_question()`), the text the dialog shows beside it
    (`land_shown()`), and `clear`: true when no change in it has a signal, so
    the gate passes itself. Then `changed`, what differs from each change's last landing question
    (`shown_changes()`, None on a first showing), and `preview`, the dialog's text for each yes
    option: `changed` then `shown`, cut by `_preview_cut()` (510 R4, R6). Read-only but for
    `asking`, the land skill's Step 2 run, whose question is the one asked: then it writes its two
    files in the git common dir, `LAND_SHOWN` and `LAND_SHOWN_TEXT` (`write_shown()`), for a
    batch it asks about, and its preview names the second; refused in an agent's session and
    under autopilot (`asking_refusal()`, R7). A base only behind the remote's refuses nothing
    here: `shown` opens with `BEHIND_SHOWN`, since `train --begin` pulls it first (683 R10)."""
    if asking and (why := asking_refusal(root)):
        return factory.emit({"refusals": [why]}, 1)
    cfg, warnings = factory.load_config(root)
    picked = [
        r
        for r in factory.parking.ready(root)
        if not idents or any(factory.names_change(r["change"], i) for i in idents)
    ]
    refused, behind, direct = _pr_reading(root, behind_ok=True)
    if refused:
        return factory.emit({"refusals": refused}, 1)
    batch, left_out, over, shas = [], [], [], {}
    for r in picked:
        # Hashed before the checks the question shows are read (764): an edit between the two
        # reads as a change, never as shown.
        tree = Path(r["worktree"])
        shas[r["change"]] = checks_sha(tree / factory.work_rel(tree) / r["change"])
        entry = change_entry(r, cfg)
        if excluded := entry.pop("excluded"):
            left_out.append({**entry, "excluded": excluded})
        elif len(batch) >= cfg["land"]["batch"]:
            over.append(r["change"])
        else:
            batch.append(entry)
    clear = bool(batch) and not any(c["signals"] for c in batch)
    trunk = factory._base(root)
    base = trunk or "the base branch"
    local = bool(trunk) and factory._base_check(root, trunk) is not None
    # 708 R13: where the pull requests' named checks are the gate, the question says so.
    checks = gate_checks(root)
    rest = factory._base_command(root, trunk, "pr_rest") if checks and trunk else None
    pr_gate = {"rest": rest or PR_REST_NONE, "checks": checks} if checks else None
    gated = local or bool(pr_gate)
    deploy, cleanup = base_deploy(root), base_cleanup(root)
    # The question in its two texts (499 R1): the short form and the details, from one batch.
    asked = {"question": None, "details": None, "typed": None}
    # The direct answer, only on a question a person is asked (686 R2, R3): never a clear batch.
    offer = direct if batch and not clear and (direct or {}).get("offered") else None
    if batch:
        pr = through_pr(root)
        joins = bool(cfg["land"]["auto"])  # the marshal may add a clear change (604 R16)
        long = land_question(
            batch,
            base,
            cfg["land"]["moves"],
            gated,
            deploy,
            cleanup,
            pr,
            joins,
            offer,
            pr_gate,
            checked=local,
        )
        short = land_short(batch, base, gated, pr, joins, offer, pr_gate, checked=local)
        asked = factory.ask_fields(long, *short)
    # What changed since each change was last asked, leading the preview (510 R4, R6): read from
    # the record always, written only as the question is asked, and only one that asks (R2).
    warnings = list(warnings)
    names, blocks = [c["change"] for c in batch], land_blocks(batch)
    pulls = [BEHIND_SHOWN.format(do=str(behind.get("do") or "").rstrip("."))] if behind else []
    shown = "\n\n".join([*pulls, *blocks]) if batch else None
    record, said = read_shown(root)
    changed = shown_changes(names, blocks, record) if batch else None
    text = shown if changed is None else f"{changed}\n\n{shown}"
    path = None
    if asking and batch and not clear:
        kinds = {c["change"]: c["signal_kinds"] for c in batch}
        path, wrote = write_shown(root, names, blocks, text, record, offer is not None, shas, kinds)
        warnings += [wrote] if wrote else []
    return factory.emit({
        "batch": batch, "excluded": left_out, "over_limit": over, "clear": clear,
        **asked, "shown": shown, "changed": changed,
        # Only as pr-check gave it (686 R3), so a repo with none prints today's keys.
        **({"direct": direct} if direct is not None else {}),
        "preview": factory._preview_cut(text, path) if text else None,
        "auto": cfg["land"]["auto"], "limit": cfg["land"]["batch"],
        "warnings": warnings + ([said] if said else []),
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


def _simple_commands(text: str, comments: bool = True) -> tuple[list[str], str | None]:
    """`text` split into its simple commands on `&&`, `||`, `|`, `;` and newlines outside quotes,
    or why it can't be: a character `READ_ONLY_REFUSED` names outside single quotes, a lone `&`,
    an unquoted glob past a command's first character, or a quote left open. It reads a comment as
    the shell does: an unquoted `#` that starts a word (first in `text`, or after a space, a tab,
    a newline or a separator) runs to the next newline, which still splits, and is left out of its
    command, so a quote inside it opens nothing. With `comments` off, a `#` is always text."""
    parts, quote, i = [""], None, 0
    while i < len(text):
        ch = text[i]
        if quote == "'":
            quote = None if ch == "'" else quote
        elif comments and ch == "#" and not quote and (i == 0 or text[i - 1] in " \t\n;|&"):
            end = text.find("\n", i)
            i = len(text) if end < 0 else end
            continue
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
    glued to a short option, or, for each of `GREPS`, to an `f` anywhere among joined short
    options, 764), is absolute, starts `~`, has a `..` component, or names an existing
    path that resolves outside `checkout`. That last rule sees only the paths the words name: a
    symlink out met by a program walking the tree itself is refused only by the grep flags above,
    grep being the one program on the list that can follow a link as it recurses. `text` must pass
    read both ways, its comments left out as the shell does and then kept as text, so a comment
    hides no command and none makes a check pass that its words had refused (562). It never runs
    anything, and never judges intent: `cat .env` passes, which is why the approver reads it
    too."""
    parts, why = _simple_commands(text)
    if why:
        return why
    as_text, text_why = _simple_commands(text, comments=False)
    for part in parts + as_text:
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
                if program in GREPS and short:
                    values += [word[i + 1 :].lstrip("=") for i in range(2, len(word))
                               if word[i] == "f"]  # fmt: skip
            for value in values:
                if value and (why := _path_refusal(value, checkout)):
                    return why
    return text_why


def checks_sha(folder: Path) -> str | None:
    """The sha256 of change `folder`'s `checks.md` bytes, or None when it has none: what the
    person's yes covered, as `train --begin` records it, and what the approver judged."""
    path = folder / "checks.md"
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def own_limit(check: dict) -> dict:
    """`{"timeout": <seconds>}` for a check, as `sdlc.py` gives it, whose own `Timeout:` line set
    its limit, else empty (529 R15): the repo's default is no part of a check, so moving it never
    makes an unchanged one read as edited."""
    return {"timeout": check["timeout"]} if check.get("timeout_set") else {}


def limit_said(check: dict) -> str:
    """` (limit <n>s)` for a check that sets its own limit (`own_limit()`), else nothing."""
    return f" (limit {check['timeout']}s)" if check.get("timeout") else ""


def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
    """Each acceptance check as `sdlc.py preflight` gives it (`acceptance()`, the parser `sdlc.py
    accept` runs them with), `name`, `command` and the `timeout` it sets, if it does
    (`own_limit()`); or why they can't be read."""
    pre, said = _preflight(folder, tree)
    if pre is None:
        return [], f"preflight couldn't be read: {said.strip()[-300:]}"
    part = pre.get("checks") or {}
    if part.get("problems"):
        return [], "; ".join(part["problems"])
    return [{"name": c["name"], "command": c["command"], **own_limit(c)}
            for c in part.get("checks") or []], None  # fmt: skip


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
    found = factory.run_records.opening(reply, factory.CHECKS_RE)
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
    added or edited (`changed`: a name, command and own limit not among the approved, 529 R15)
    must each pass
    `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
    and the approver's judgement of the file as it stands (`read_checks_record()`, current when
    its `Judged:` hash is the file's, and read only when the records ledger vouches for it, 764)
    must open `CHECKS: HARMLESS`: missing, unvouched or stale, `checks`;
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

    def key(check: dict) -> tuple:
        return check["name"], check["command"], check.get("timeout")

    before, now = {key(c) for c in approved}, {key(c) for c in current}
    out["current"] = current
    out["changed"] = [c for c in current if key(c) not in before]
    out["removed"] = [c for c in approved if key(c) not in now]
    for c in out["changed"]:
        if why := read_only_command(c["command"], tree):
            out["off_list"].append({**c, "why": why})
    if out["off_list"]:
        listed = "; ".join(f"{c['name']}: `{c['command']}` ({c['why']})" for c in out["off_list"])
        return {**out, "why": f"{CHANGED}, and a changed check isn't read-only: {listed}"}
    path = factory.land_checks_path(folder, factory.land_round(folder) or 1)
    # A reply the script didn't file is none (764): the approver is asked again.
    record = read_checks_record(path) if factory.vouched(tree, folder, path) else None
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


def _accept_last(root: Path, folder: Path, settled: bool = False) -> dict | None:
    """The latest accept attempt (`factory.read_gate_file()`) when it ran on the build as it
    stands, else None. `settled` reads a landing round already reviewed, as `_land_gate_state()`
    does: its verdict stands whatever `HEAD` is now, which the landing's own record and later
    rebases move."""
    record = factory.read_gate_file(factory.accept_path(folder)) or {"attempts": []}
    last = record["attempts"][-1] if record["attempts"] else None
    ran_on = last and (settled or last["build"] == factory.accept_build(root, folder))
    return last if ran_on else None


def _accept_state(root: Path, folder: Path, settled: bool = False) -> str | None:
    """`_accept_last()`'s verdict, else None."""
    return (_accept_last(root, folder, settled) or {}).get("verdict")


def cmd_precheck(root: Path, ident: str) -> int:
    """Clear change `ident`'s acceptance checks before it reaches `stage: test` (308 R7): at
    `stage: build`, its decision in, with a `checks.md` and its accept record vouched. When every
    check passes `read_only_command()`, run them through `sdlc.py accept`, as `factory.py
    accept` does (`factory._accept_attempt()`), and record the `PASS` or `FAIL` attempt on
    `factory.accept_build()`, holding an accept's weight in the machine's pool while they run
    (355), adding the run's `since` and `until` to `runs/ready-waits.jsonl`
    (`run_records.READY_WAITS`, the `checks` cause close splits `ready_wait` by). Otherwise run
    nothing, and record a held attempt on the build as it stands, with why. The landing's checks
    cleared early, so it lives here, beside `_accept_state()`, which reads what it records. Never
    a landing step: no `runs/land-step.md`, no landing time. Exit 0 for any attempt recorded, 1
    for a refusal, nothing written."""
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    out: dict = {"change": folder.name}
    meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    path = factory.accept_path(folder)
    prechecks = factory.run_records.STAGE_LIFECYCLE["prechecks"]
    if meta.get("stage") not in prechecks:
        why = (f"{folder.name} is at stage: {meta.get('stage')}: precheck runs only at stage: "
               f"{' or '.join(prechecks)}")  # fmt: skip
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
            root, folder, "HELD", f"Held: {held}", build, lines, factory.run_records.PRECHECK_BY
        )
        if why:
            return factory.emit({**out, "refusals": [why]}, 1)
        to = path.relative_to(root).as_posix()
        return factory.emit({**out, "ran": False, "verdict": None, "held": held, "attempt": attempt,
                     "to": to})  # fmt: skip
    # An accept's weight in the machine's pool (355 R4), its wait never in `since` (R9); past
    # the wait, a refusal with no attempt recorded (R8), only the wait's own row (359 R10).
    cfg = factory.load_config(root)[0]
    machine = cfg["machine"]
    done: dict = {}
    try:
        with factory.machine_pool.machine_slots(
            root, machine, folder.name, "accept", "normal", step="precheck", record=folder,
            done=done,
        ):  # fmt: skip
            since = factory._utc_now()
            cpus = factory.accept_share(machine)
            found, why = factory._accept_attempt(
                root, folder, build, cfg, factory.run_records.PRECHECK_BY, cpus
            )
            # A short run whose checks all gave an exit still teaches the history (574).
            done["ran"] = not why and factory.accept_ran(found)
    except factory.SlotWaitExpired as e:
        why = f"{e}, so no check ran and no attempt was recorded"
    if why:
        return factory.emit({**out, "refusals": [why]}, 1)
    row = {"cause": "checks", "since": since, "until": factory._utc_now()}
    (folder / factory.run_records.READY_WAITS).parent.mkdir(parents=True, exist_ok=True)
    with (folder / factory.run_records.READY_WAITS).open("a", encoding="utf-8", newline="\n") as f:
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


def _unreviewed_at_test(
    root: Path, folder: Path, cfg: dict, owners: dict | None = None
) -> list[str] | None:
    """`land_unreviewed()` for a change at `stage: test`, before any landing rebase can move a
    file, or one `sdlc.py ship` stamped `shipped` before its commit failed (277): with no commit
    made, no rebase has moved anything either, so a rerun reads what the first attempt read.
    For one already landed, its commit made, only what its patch rounds since changed unreviewed
    (`patch_unreviewed()`, 519, given the caller's `owners`), never the snapshot, which a rebase
    may have left behind."""
    stage = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
        "stage"
    )
    if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
        return land_unreviewed(root, folder, cfg)
    return patch_unreviewed(root, folder, owners)


# Why a landing's signal kinds went unrecorded (817 R5): `signals=unknown` on its `Sdlc-Landed`
# line, and its body's `Landing signals unrecorded: <why>.`, always one of these fixed words.
SIGNALS_NO_RECORD = "the question's record holds no reading of the change"
SIGNALS_NOT_PASSED = "autopilot's loop passed no reading of it"
SIGNALS_UNKNOWN_KIND = "its reading names a kind the landing doesn't know"
SIGNALS_OUTSIDE = "it landed outside a train"
SIGNALS_WHYS = (SIGNALS_NO_RECORD, SIGNALS_NOT_PASSED, SIGNALS_UNKNOWN_KIND, SIGNALS_OUTSIDE)
SIGNALS_UNREAD_SAID = "Landing signals unrecorded: {why}."


def signal_kinds_read(value: object) -> tuple[list[str] | None, str | None]:
    """A reading's signal kinds (a `LAND_SHOWN` entry's `kinds`, or `--signals`' words), distinct
    and in `SIGNAL_KINDS` order, with no why; else None and the fixed why: `SIGNALS_NO_RECORD`
    for anything but a list, `SIGNALS_UNKNOWN_KIND` for a word outside `SIGNAL_KINDS`."""
    if not isinstance(value, list):
        return None, SIGNALS_NO_RECORD
    if not all(isinstance(k, str) and k in SIGNAL_KINDS for k in value):
        return None, SIGNALS_UNKNOWN_KIND
    return [k for k in SIGNAL_KINDS if k in value], None


# The commit's two paragraphs of the approver's notes (831 R7), which `train.commit_notes()`
# reads back.
UNCHECKED_HEAD = "Approver's notes on what went unchecked:"
SHOWN_HEAD = "Approver's notes:"
NOTES_HEADS = {UNCHECKED_HEAD: "unchecked", SHOWN_HEAD: "shown"}


def landed_signals_field(by: str, entry: dict | None) -> tuple[str, str | None]:
    """`Sdlc-Landed`'s `signals=` value for a change landed `by`, from its train `entry` (the
    member entry `train --begin` wrote, or None outside a train), and the why for `unknown`, one of
    `SIGNALS_WHYS` (817 R5): `none` for `by=auto`, whose landing a signal refuses, a change the
    marshal added included; `unknown` outside a train, or where `entry` holds no reading; else the
    kinds it holds, comma-joined, or `none`. Only `SIGNAL_KINDS` words, `none` and `unknown` are
    ever given."""
    if by == "auto":
        return "none", None
    if entry is None:
        return "unknown", SIGNALS_OUTSIDE
    kinds, why = signal_kinds_read(entry.get("signals"))
    if kinds is None:
        said = entry.get("signals_unread")
        return "unknown", said if said in SIGNALS_WHYS else why
    return ",".join(kinds) or "none", None


def land_message(
    root: Path,
    folder: Path,
    by: str,
    refs: bool,
    nits: list[str] = (),
    unreviewed: list[str] | None = (),
    persons: str | None = None,
    proposed: str | None = None,
    joined: bool = False,
    entry: dict | None = None,
) -> str:
    """The landed change's commit message: its title, its Problem's first sentence and its folder,
    a `Retired nits:` paragraph naming each nit it took in, ship's `Carried forward:`, `Dropped:`
    and `How to recover:` paragraphs, `Approver's notes on what went unchecked:` and then
    `Approver's notes:` (831 R7, the same whoever landed it), and `Findings seen:` (479 R9),
    each when it holds anything (read from `notes.md`'s ticks, the look filings `entries.md` holds
    (`held_looks()`, 465 R7), `decision.md`'s `- RECOVER:`, `- UNCHECKED:` and `- SHOWN:` lines,
    and the ledger's
    findings answered `SEEN_AT_LANDING`, so a rerun's message is the same), as `/sdlc:ship`
    writes them, the paths changed since its last review (`unreviewed`, None when there is no
    snapshot to compare), a `Patched (patch-<k>): …` paragraph (`_patched_line()`) for each done
    patch round whose `.amended` record is vouched, oldest first (`patch_amended()`, 480), so a
    patch round done before the first landing is named there as `_amend_patch()` names a later
    one, `Refs #N` when its number is its issue's, and who passed the gate, then `joined=mid-train`
    for a change the marshal added to a train under way (`joined`, 604 R11), with
    `impact=<persons> proposed=<the approver's, or unset>` when the person gave the impact (275
    R5), then `unreviewed=<n|unknown>` when anything is, then `signals=`, the kinds of the reading
    that decided the landing (`landed_signals_field()`, from its train `entry`, 817 R5), with
    `Landing signals unrecorded: <why>.` in the body for `unknown`. No `Sdlc-Findings`: the
    factory's rounds stood in for ship's review, and retro reads a missing line as unanswered.
    Paths go in the body, never in a trailer."""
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
    # The approver's notes (831 R7), from `decision.md`, so a rerun's is the same.
    unchecked = [f"- {s}" for s in decision_unchecked(folder)]
    shown = [f"- {s}" for s in decision_shown(folder)]
    # The agents' findings the person's yes ticked (479 R9), from the ledger, so a rerun's is the
    # same; one answered in decide is the person's own reading, already in the ledger.
    seen = [f"- {d['id']} ({d['source']}): {d['text']}" for d in factory.read_ledger(folder)
            if d["kind"] == "finding" and d["decided_by"] == "person"
            and d["answer"] == SEEN_AT_LANDING]  # fmt: skip
    for head, lines in (("Retired nits:", retired), ("Carried forward:", carried),
                        ("Dropped:", dropped), ("How to recover:", recover),
                        (UNCHECKED_HEAD, unchecked), (SHOWN_HEAD, shown),
                        ("Findings seen:", seen)):  # fmt: skip
        if lines:
            paragraphs.append("\n".join([head, *lines]))
    landed = f"{factory.run_records.LANDED}: by={by}"
    if joined:
        landed += " joined=mid-train"
    if persons:
        landed += f" impact={persons} proposed={proposed or 'unset'}"
    if unreviewed is None:
        paragraphs.append("No snapshot of its last review.")
        landed += " unreviewed=unknown"
    elif unreviewed:
        paragraphs.append(f"Changed since its last review: {', '.join(unreviewed)}")
        landed += f" unreviewed={len(unreviewed)}"
    signals, unread = landed_signals_field(by, entry)
    if unread:
        paragraphs.append(SIGNALS_UNREAD_SAID.format(why=unread))
    landed += f" signals={signals}"
    # Each done patch round this commit takes in (480), from its vouched `.amended` record, just
    # before the trailers, where `_amend_patch()` puts a later round's.
    asks = factory.patch_asks(root, folder)
    paragraphs += [
        _patched_line(folder, k, asks[k])
        for k in factory.patch_round.patch_amended(root, folder)
        if k in asks
    ]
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
        records = factory.run_records
        # Only what the question listed as assumed (693 R7): never a default it left out.
        listed = {d["id"] for d in parts["assumed"]}
        for i, line in enumerate(lines):
            m = records.LEDGER_RE.match(line)
            if m and m.group(1) == " " and m.group(4) == "default" and m.group(2) in listed:
                lines[i] = "- [x]" + line.rstrip()[5:] + records.DECIDED + records.CONFIRMED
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
    named = factory.train.train_names(root, folder)
    path = folder / "decisions.md"
    if named is None or not path.is_file():
        return []
    saw = set(named[1].get("findings") or [])
    lines = path.read_text(encoding="utf-8").splitlines()
    ticked = []
    for i, line in enumerate(lines):
        m = factory.run_records.LEDGER_RE.match(line)
        if m and m.group(1) == " " and m.group(4) == "finding" and m.group(2) in saw:
            lines[i] = "- [x]" + line.rstrip()[5:] + factory.run_records.DECIDED + SEEN_AT_LANDING
            ticked.append(m.group(2))
    if ticked:
        path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return ticked


def _see_settled(root: Path, folder: Path) -> list[str]:
    """Each default the approver settled that the person's landing yes showed, marked with
    `run_records.SHOWN_AT_LANDING` as the last indented line under it in change `folder`'s
    `decisions.md`, every other line as it was (693 R16): those its live train entry recorded at
    `--begin` (`settled`) and still settled, so one settled after the yes, or overturned in decide
    since, is never marked, and one already marked never twice. With no live train entry, nothing.
    Only `land --by person` calls it, beside `_see_findings()`. The ids marked."""
    named = factory.train.train_names(root, folder)
    path = folder / "decisions.md"
    if named is None or not path.is_file():
        return []
    saw = set(named[1].get("settled") or [])
    records = factory.run_records
    lines = path.read_text(encoding="utf-8").splitlines()
    marks: list[tuple[int, str]] = []
    for i, line in enumerate(lines):
        m = records.LEDGER_RE.match(line)
        if not (m and m.group(1) == "x" and m.group(4) == "default" and m.group(2) in saw):
            continue
        if records.SETTLED not in m.group(5):
            continue
        end = i + 1
        while end < len(lines) and lines[end][:1].isspace() and lines[end].strip():
            end += 1
        if not any(records.SHOWN_AT_LANDING_RE.match(x) for x in lines[i + 1 : end]):
            marks.append((end, m.group(2)))
    for end, _ in reversed(marks):
        lines.insert(end, records.SHOWN_AT_LANDING)
    if marks:
        path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return [ident for _, ident in marks]


def accept_due(root: Path, folder: Path, checks: list) -> bool:
    """Whether change `folder`'s acceptance checks must run before its landing commit, the one
    rule `_land_readiness()` (its `before`), `train --begin` (its `accept`, 632 R5) and `train
    --eject` (its checks fault, 635 R5) read: it
    has `checks`, isn't committed yet (`stage: test`, or a change shipped whose commit failed,
    316), and has no `PASS` from `_accept_state()` on its build as it stands."""
    if not checks:
        return False
    meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    uncommitted = meta.get("stage") == "test" or factory._commit_failed(root, folder)
    return uncommitted and _accept_state(root, folder) != "PASS"


# The lines under a change's cases (`_cases_shown()`) that only the person accepts (632 R6): a
# host's `scope unread` is shown before the question, and is no result.
CASES_RESULTS = ("  - failed: ", "  - hit the environment: ", "  - inconclusive: ", "  - skipped: ")
# How a change whose cases gave a result the landing's question never showed is left out (632 R6,
# R7), and its way on.
CASES_UNSEEN = "its skills' cases {results}, which the landing's question never showed"
CASES_WAY = "/sdlc-factory:land {id} shows the result and asks"


def unseen_cases(root: Path, folder: Path, record: dict | None) -> list[str]:
    """Each result change `folder`'s cases note gives that only the person accepts (`failed`,
    `hit the environment`, `inconclusive`, `skipped`), worded as `land_blocks()` shows it, that
    `record` (`read_shown()`, the landing's last question) never showed as an item under the
    change's `Skills' cases` head (`block_items()`), bare of its `  - ` (632 R6, 636): the same
    words under any other head, an agent's among them, leave it unseen. [] with no note. A change
    with no entry in `record`, or no record, has every result unseen: a missing or shorter record
    leaves more out, never less. The record is the factory's own state, as trusted as the train's:
    a hand edit by the same user could claim a result was shown."""
    if factory.read_cases_note(folder) is None:
        return []
    lines = _cases_shown(_cases_part(root, folder, {}))
    entry = ((record or {}).get("changes") or {}).get(folder.name) or {}
    items = block_items(entry.get("lines") or [])
    seen = {item for head, item in items if head == "Skills' cases"}
    return [ln[4:] for ln in lines if ln.startswith(CASES_RESULTS) and ln[4:] not in seen]


def cases_unseen(
    root: Path, folder: Path, record: dict | None, pre: dict | None = None
) -> str | None:
    """Why change `folder` can't land on the yes it has (632 R6, R7): its cases are due
    (`_cases_due()`, from `pre`, else its own `preflight`, read only when a result is unseen; one
    that can't be read counts as due) and gave a result `unseen_cases()` names. None otherwise:
    a note from a run before its diff stopped reaching a case is under no cases the question
    shows."""
    unseen = unseen_cases(root, folder, record)
    if not unseen:
        return None
    if pre is None:
        pre = _preflight(folder, root)[0]
    if pre is not None and not _cases_due(pre):
        return None
    return CASES_UNSEEN.format(results="; ".join(unseen))


def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    """Whether `land --by` can take change `folder`, read before anything is written: `refusal`, why
    it can't at all (not ready, `ship it by hand`, or `the gate is the person's` for `auto` with a
    signal standing, or cases whose result the landing's question never showed, `cases_unseen()`,
    632 R7), else None; `before`, what the skill runs first at `stage: test` (`accept` while
    `accept_due()`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,
    `owners`, the one `round_owners()` reading, before the landing commit or on a put-back, else
    None, and `impact`: the person's from the train (`persons`, 275 R4, R6), else the approver's
    (`proposed`)). The gate's rule is the script's, never only the skill's: a change only a person
    can ship is refused whoever passed the gate. The train's reading asks the same question before
    it names `commit`."""
    out: dict = {
        "refusal": None,
        "before": [],
        "pre": None,
        "unreviewed": (),
        "impact": None,
        "owners": None,
    }
    out["meta"] = meta = factory.run_records.frontmatter(
        (folder / "intent.md").read_text(encoding="utf-8")
    )
    out["proposed"] = read_impact(folder)
    out["persons"] = persons_impact(root, folder)
    out["impact"] = impact = out["persons"] or out["proposed"]
    decision = factory.read_decision(folder)[0]
    lands = factory.run_records.STAGE_LIFECYCLE["lands"]
    if meta.get("stage") not in lands or decision is None:
        return {**out, "refusal": f"{folder.name} isn't ready: stage test with a decision"}
    if (
        meta.get("stage") == "shipped"
        and not factory._commit_failed(root, folder)
        and (
            f"\n{factory.run_records.LANDED}: "
            not in "\n" + (factory._git(root, "log", "-1", "--format=%B") or "")
        )
    ):
        # A commit a person made, `stage: shipped` in it: never amended into or committed over.
        return {**out, "refusal": (
            f"HEAD isn't the landing's commit: {folder.name} was shipped by hand, so /sdlc:close "
            "closes it"
        )}  # fmt: skip
    # Before anything is committed, stacked or gated (780): an amend commits what is staged. One
    # reading of the rounds' owners serves each reader below (789), and, before the landing commit,
    # the commit `cmd_land()` makes (814 R8, 828).
    if meta.get("stage") == "test" or factory._commit_failed(root, folder):
        owners = factory.round_edits.round_owners(root, folder)
    else:
        owners = factory.round_edits.put_back_owners(root, folder)
    out["owners"] = owners
    if why := unmade_refusal(root, folder, owners):
        return {**out, "refusal": why}
    cfg, _ = factory.load_config(root)
    pre, said = _preflight(folder, root)
    if pre is None:
        return {**out, "refusal": f"preflight couldn't be read: {said.strip()[-300:]}"}
    out["pre"] = pre
    out["unreviewed"] = unreviewed = _unreviewed_at_test(root, folder, cfg, owners)
    # Only `auto` reads the signals, so only its recheck runs the host's probe (365 R7).
    signals, excluded = land_signals(
        folder, root, decision, cfg, pre, unreviewed=unreviewed, probe=by == "auto", owners=owners
    )
    if excluded:
        return {**out, "refusal": f"ship it by hand: {'; '.join(excluded)}"}
    if by == "auto" and signals:
        return {**out, "refusal": f"the gate is the person's: {'; '.join(signals)}"}
    at_test = meta.get("stage") == "test"
    if at_test and impact is None:
        return {**out, "refusal": "no impact to set: decision.md has no - IMPACT:"}
    # Cases run after the yes, a result it never showed included, never land on it (632 R7).
    if at_test and (why := cases_unseen(root, folder, read_shown(root)[0], pre)):
        way = CASES_WAY.format(id=folder.name.split("-")[0])
        return {**out, "refusal": f"{why}: {way}"}
    # A change shipped whose commit was refused is still uncommitted: its checks must have passed
    # on it as it stands before the rerun commits, as at `stage: test` (316).
    if accept_due(root, folder, (pre.get("checks") or {}).get("checks") or []):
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
        # Which patch round made each edit, read once, before the first write, for the untracked
        # files ship adds and each round's paths (814 R8); unread, refused as unread before a
        # round's own file could read as a stray.
        if (owners := ready_["owners"]) is None:
            return _land_refused(root, folder, out, ROUNDS_UNREAD, None)
        flags, why, plain = _ship_args(root, folder, owners)
        if why:
            return _land_refused(root, folder, out, why, plain)
        # A patch round done before this first commit goes into it, its record and paragraph with
        # it (480): read here, before the first write, so a round that won't read refuses first.
        patches, why = _patch_plan(root, folder, owners)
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
        # Only the person's yes reads a finding (479 R8), or sees a settled call (693 R16):
        # autopilot's never does.
        if by == "person":
            _see_findings(root, folder)
            _see_settled(root, folder)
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
        if (owners := ready_["owners"]) is None:
            return _land_refused(root, folder, out, ROUNDS_UNREAD, None)
        flags, why, plain = _ship_args(root, folder, owners)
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
    elif meta.get("stage") == "shipped" and factory.patch_round.patch_unamended(root, folder):
        # A change a train put back, with a done patch round: amended into its landing commit
        # (456 R18), so a later put-back keeps it.
        if why := _amend_patch(root, folder):
            return _land_refused(root, folder, out, why, None)
    # Else landed before, its commit made: it stands, and the train stacks it.
    if landing_:
        _train_cleared(root, folder)  # the commit this run made: a refusal before it is done with
    out.update(head=factory._git(root, "rev-parse", "--short", "HEAD"), retired_nits=nits)
    out.update(state="committed", round=factory.land_round(folder) or None)
    return factory.emit(out)


def cmd_land_patched(root: Path, ident: str) -> int:
    """`land <NNN> --patched` (581 R9): each done patch round a landing train opened on a live
    change of it, amended into the change's landing commit as stacked (`_amend_patch()`), its
    `Patched (patch-<k>): …` paragraph with it, so what is above it re-stacks on it. A round that
    ended `stop` amends nothing, and nothing done is `patched` again with nothing written. Refused
    under autopilot and for a change no train holds live."""
    folder, refusal = factory.find_change(root, ident)
    out: dict = {"change": None, "state": "refused", "refusals": []}
    if refusal:
        return factory.emit({**out, "refusals": [refusal]}, 1)
    out["change"] = folder.name
    if factory.autopilot_running(root):
        return factory.emit({**out, "refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
    if factory.train.train_names(root, folder) is None:
        why = f"no landing train holds {folder.name} live: land --patched is a train's step"
        return factory.emit({**out, "refusals": [why]}, 1)
    rounds = factory.patch_round.patch_unamended(root, folder)
    if why := _amend_patch(root, folder):
        return _land_refused(root, folder, out, why, None)
    out.update(state="patched", amended=rounds, head=factory._git(root, "rev-parse", "HEAD"))
    return factory.emit(out)


def _ship_args(
    root: Path, folder: Path, owners: dict | None
) -> tuple[list[str], str | None, str | None]:
    """What the landing passes `sdlc.py ship` for the untracked files in worktree `root` outside
    change `folder` and `STATE_FILES` (246 R7, R8): `--add` for each the newest build round's
    snapshot names, which the reviewers and the gate saw, or that `owners`, the caller's one
    `round_owners()` reading, puts in `owned` or `after`, made by a done patch round (814 R8). Any
    other, a stray, is why the landing refuses, naming each, as a ship by hand does: left in the
    worktree it would stop the train at its next step and at close anyway, and a file a person
    added by hand is staged first, when it counts as a tracked edit the landing's yes was shown
    (`land_unreviewed()`). With the reading unread (None), no round's path counts as made. With
    such files, no snapshot and no round's path, why too. Each why comes with its plain line for
    the board. A path the base branch ignores (`_base_ignored()`) is neither: `--leave` keeps it
    out and in the worktree, since it can never land (405). Read from `git status`, so a rerun
    after a failed commit finds the build's files already staged. A path in `after`, changed since
    the round that made it ended, or one the build made changed since its review, is taken in here,
    where the question names it changed since its last review before the yes; a put-back refuses
    the same edit (`unmade_edits()`), since its amend commits whatever is staged (828). So a stray
    a patch round changed, there before it opened (`owners`' `before`), is named apart, told to be
    staged or moved out, never removed (`_strays_said()`, 843 R14)."""
    entries = _status_entries(root)
    if entries is None:
        return [], "git status failed in the change's worktree", STATUS_FAILED
    every = untracked_outside(entries, root, folder)
    ignored = _base_ignored(root, every)
    found = [p for p in every if p not in ignored]
    leave = [f"--leave={p}" for p in every if p in ignored]
    if not found:
        return leave, None, None
    built = factory.read_snapshot(folder, factory.build_round(folder))
    made = set().union(*owners["owned"].values(), owners["after"]) if owners else set()
    if built is None and not made:
        head = (
            f"untracked outside the change's folder, with no snapshot of build round "
            f"{factory.build_round(folder)} to say whether the build wrote them: "
        )
        return [], *_strays_said(found, head, (owners or {}).get("before", {}))
    if strays := [p for p in found if p not in (built or {}) and p not in made]:
        head = "untracked outside the change's folder, not in the build's snapshot: "
        return [], *_strays_said(strays, head, (owners or {}).get("before", {}))
    # Each path joined to its flag, so a name that starts with `-` is never read as an option.
    return [*leave, *(f"--add={p}" for p in found)], None, None


def _strays_said(paths: list[str], head: str, before: dict[str, int]) -> tuple[str, str]:
    """The first landing's why and plain line for stray `paths` (843 R14, R16): those no patch
    round changed as `head` names them, today's words; then each one `before` says a round changed
    though it was there before the round opened, by that round (`BEFORE_SAID`), with the way that
    keeps the round's edit (`FIRST_BEFORE_WAY`), never `remove each`."""
    rest = [p for p in paths if p not in before]
    by_round: dict[int, list[str]] = {}
    for p in paths:
        if p in before:
            by_round.setdefault(before[p], []).append(p)
    said = [head + ", ".join(rest)] if rest else []
    said += [
        f"{BEFORE_SAID.format(k=k)}: {', '.join(named)}: {FIRST_BEFORE_WAY}, then rerun the landing"
        for k, named in sorted(by_round.items())
    ]
    if not by_round:
        return "; ".join(said), UNSNAPPED
    plain = f"{FIRST_BEFORE_PLAIN}; {OTHERS_UNSNAPPED}" if rest else FIRST_BEFORE_PLAIN
    return "; ".join(said), plain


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
    named = factory.train.train_names(root, folder)
    joined = bool(named and named[1].get("joined"))
    message = land_message(
        root, folder, by, refs, nits, unreviewed, persons, proposed, joined,
        named[1] if named else None,
    )  # fmt: skip
    try:
        done = _git_run(root, ["commit", "-q", "-F", "-"], input=message)
    except OSError as e:
        return f"the commit failed: {e}"
    if done.returncode:
        said = (done.stderr or "").strip() or (done.stdout or "").strip()
        said = said or f"git exited {done.returncode}"
        return f"the commit failed: {said[-500:]}"
    return None


def _status_entries(root: Path, olds: bool = False) -> list[tuple[str, str]] | None:
    """Each entry `git status --porcelain -z --untracked-files=all` prints for `root`, as its
    two-letter `XY` code and its path, read as git printed it: never through `_git()`, whose strip
    takes the first entry's leading space (` M path`) and so a character of its path. A rename's
    or copy's old path is skipped, or, with `olds`, listed after the new one under the same code:
    a put-back's left edits (634 D2), so the old path's staged deletion is never committed. None
    when git fails."""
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
                if olds and i < len(entries) and entries[i]:
                    found.append((entry[:2], entries[i]))
        i += 1
    return found


def _z_listing(root: Path, *args: str) -> list[str] | None:
    """The `\\0`-separated fields a git listing prints in `root`, read as git printed them: never
    through `_git()`, whose strip takes a leading space. None when git fails."""
    return factory._git_z(root, *args)


def _counted_dirty(root: Path, folder: Path, entries: list[tuple[str, str]]) -> list[str]:
    """The paths `entries` (`_status_entries()`) name as uncommitted in worktree `root`, but an
    untracked one outside change `folder` that the base branch ignores (`_base_ignored()`, 405):
    it can never land, and stays where it is. A tracked one always counts."""
    ignored = _base_ignored(root, untracked_outside(entries, root, folder))
    return [p for xy, p in entries if not (xy == "??" and p in ignored)]


# Why the landing refuses while which patch round made each edit won't read (789 R8, 814): never
# a stray's words, which would have the person remove a round's own file.
ROUNDS_UNREAD = "git couldn't read its worktree's status or a patch round's records"
# What names an edit on a put-back change that none of its patch rounds made (780).
UNMADE_SAID = "uncommitted outside its folder, made by none of its patch rounds"
# What names a path a done patch round changed that changed again after it ended (789 R4).
AFTER_SAID = "changed outside its folder after patch round {k} ended"
# What names a path untracked as a done patch round opened that the round changed (828), and the
# way out that keeps the round's edit, never `remove each`, which would throw it away. The removal
# comes before the next round opens: a round that opens with the file there records it as there
# before it (`UNTRACKED:`), so it can't add it back.
BEFORE_SAID = "there before patch round {k} opened, and changed by it"
BEFORE_WAY = (
    "keep a copy of each outside the worktree and remove it here before the next patch round "
    "opens, for that round to add it back, or leave it out"
)
# A first landing's way for the same path (843 R14): staged there, the landing commit takes it in
# and names it changed since its last review (`unreviewed`), which a put-back's amend can't.
FIRST_BEFORE_WAY = (
    "stage each with git add to land it with the round's edit, or move it out of the worktree to "
    "leave it out"
)
FIRST_BEFORE_PLAIN = (
    f"untracked files a patch round changed, there before it opened: {FIRST_BEFORE_WAY}, then "
    "rerun the landing"
)
# The plain line's way for the other strays beside such a path (843 R16), `UNSNAPPED`'s own.
OTHERS_UNSNAPPED = (
    "the other untracked files the build didn't write: remove each, or stage it with git add, "
    "then rerun the landing, or ship it by hand"
)


def _asks_read(root: Path, folder: Path) -> bool:
    """Whether every done patch round of change `folder` not yet in its landing commit has an ask
    record that reads (`patch_asks()`), so a reading that failed failed elsewhere (789 R8)."""
    asks = factory.patch_asks(root, folder)
    return all(k in asks for k in factory.patch_round.patch_unamended(root, folder))


def unmade_said(
    root: Path, folder: Path, paths: list[str], then: str, owners: dict | None = None
) -> list[str]:
    """The words naming `paths`, `unmade_edits()`'s, each ending `then`: a path a round changed
    that changed after it ended (`round_owners()`'s `after`; `owners` that reading, when the
    caller has it), by that round, told to be put back as the round left it, in its end tree,
    never removed, which would throw the round's own edit away too (789 R4); a path there before a
    round opened that the round changed (`before`), by that round, told to be kept outside the
    worktree and removed before the next patch round opens, for that round to add it back, or left
    out (828); every other path as 780 names it, told to be removed."""
    read = owners or factory.round_edits.round_owners(root, folder) or {}
    after, before = read.get("after", {}), read.get("before", {})
    by_round: dict[tuple[int, str], list[str]] = {}
    opened: dict[int, list[str]] = {}
    for p in paths:
        if p in after:
            by_round.setdefault(after[p], []).append(p)
        elif p in before:
            opened.setdefault(before[p], []).append(p)
    said = [
        f"{AFTER_SAID.format(k=k)}: {', '.join(named)}: put each back as that round left it, "
        f"in tree {tree}{then}"
        for (k, tree), named in sorted(by_round.items())
    ]
    said += [
        f"{BEFORE_SAID.format(k=k)}: {', '.join(named)}: {BEFORE_WAY}{then}"
        for k, named in sorted(opened.items())
    ]
    if rest := [p for p in paths if p not in after and p not in before]:
        said.append(f"{UNMADE_SAID}: {', '.join(rest)}: remove each{then}")
    return said


def unmade_refusal(root: Path, folder: Path, owners: dict | None = None) -> str | None:
    """Why the landing can't take change `folder` while `unmade_edits()` names a path (780), each
    worded by `unmade_said()` (789), or None; `owners` the caller's `round_owners()`."""
    paths = factory.round_edits.unmade_edits(root, folder, owners)
    if paths is None:
        return ROUNDS_UNREAD
    if paths:
        return "; ".join(unmade_said(root, folder, paths, ", then rerun the landing", owners))
    return None


def _amend_record(
    root: Path,
    folder: Path,
    also: list[str] = (),
    message: str | None = None,
    leave: list[str] = (),
) -> str | None:
    """The landing's own record (its gate, its review, a resolved conflict's marker, the run's
    costs), written after the change's commit, amended into that commit, so the change lands as
    one commit, and `sdlc.py base` and `close` find the worktree clean. Why not, or None: anything
    dirty outside the change's folder is not the landing's, and is refused, but the paths `also`
    names: a done patch round's paths on a change a train put back (456 R18), staged with the
    record; and the paths `leave` names: a put-back's left edits (634 R9), neither refused nor
    committed, alone making no amend, and unstaged first where git had them staged; with `leave`,
    a rename's or copy's old path counts as a path of its own (634 D2), so its staged deletion is
    left out too. An untracked path the base branch ignores is not counted at all
    (`_counted_dirty()`). With `message`, the commit's message becomes it in the same amend, or in
    one of its own with nothing to amend in (`_landed_gate()`, 484 R11)."""
    entries = _status_entries(root, olds=bool(leave))
    if entries is None:
        return "git status couldn't be read"
    dirty = [p for p in _counted_dirty(root, folder, entries) if p not in leave]
    rel = folder.relative_to(root).as_posix() + "/"
    stray = [p for p in dirty if not p.startswith(rel) and p not in also]
    if stray:
        return f"uncommitted outside the change's folder: {', '.join(stray)}"
    said = factory._git(root, "log", "-1", "--format=%B") if dirty or message else ""
    if (dirty or message) and f"\n{factory.run_records.LANDED}: " not in "\n" + (said or ""):
        return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
    staged = [p for xy, p in entries if p in leave and xy[0] not in " ?"]
    unstage = ["--literal-pathspecs", "restore", "--staged", "--", *staged]
    if dirty and staged and _git_run(root, unstage).returncode:
        return f"git couldn't unstage {', '.join(staged)}, which the amend must leave out"
    if message:
        if dirty:
            _stage(root, rel, *also)
        if _amend_message(root, message, staged=bool(dirty)):
            return "the landing's record couldn't be added to the commit"
    elif dirty:
        _stage(root, rel, *also)
        if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
            return "the landing's record couldn't be added to the commit"
    return None


def _amend_message(root: Path, message: str, staged: bool = True) -> str | None:
    """The landing commit at worktree `root`'s HEAD amended, its message made `message`, with what
    is staged, or, without `staged`, the message alone: the one amend `_amend_record()` and a put
    back's carried train rounds (`train._carry_rounds()`, 581 R15) make. Why git refused, or
    None."""
    how = [] if staged else ["--only"]
    done = _git_run(root, ["commit", "-q", "--amend", *how, "--cleanup=whitespace", "-F", "-"],
                    input=message)  # fmt: skip
    return (done.stderr or done.stdout).strip()[-300:] or "git refused" if done.returncode else None


def _patched_line(folder: Path, k: int, ask: dict) -> str:
    """The commit message's paragraph for patch round `k` (R18): what its ask record sent, the
    answers' ids, the kept lines and the person's words, `; `-joined. With none of them, the
    round's cause (622), never the person: `the landing gate (<its GATE: record>)` for a round the
    gate opened, else the cause's own name."""
    said = [", ".join(ask["answers"])] if ask["answers"] else []
    said += [f"{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"]]
    for d in ask["directions"]:
        words = factory.patch_round.read_patch_words(folder, d)
        said.append(f"{d}: {words}" if words is not None else d)
    if not said:
        if ask.get("cause") == "gate":
            red = ask.get("gate")
            read = f" ({red['file']} attempt {red['attempt']})" if red else ""
            said = [f"the landing gate{read}"]
        else:
            said = [f"the landing's {ask['cause']}" if ask.get("cause") else "no recorded cause"]
    return f"Patched (patch-{k}): " + "; ".join(said)


def _patch_item(
    root: Path, folder: Path, k: int, ask: dict | None, owners: dict | None
) -> tuple[dict, str | None]:
    """What done patch round `k`, its ask record `ask` (None when it won't read), puts in the
    landing commit (480): `{k, ask, paths, line, record, text}`, its paths those it owns in
    `owners`, the caller's one `round_owners()` reading (789, None when it won't read), kept to the
    ones the index holds or the worktree still has, less an untracked one the base ignores
    (`_base_ignored()`, 519), left in the worktree as `ship --leave` leaves it, its
    `Patched (patch-<k>): …` paragraph
    (`_patched_line()`), and its `build/patch-<k>.amended` record's path and text. The one reading
    the first landing commit (`_patch_plan()`), `_amend_patch()` and the landing's signal
    (`patch_unreviewed()`) take. Or why it can't."""
    if ask is None:
        return {}, f"patch round {k}'s ask record won't read"
    if owners is None or k not in owners["owned"]:
        return {}, f"git couldn't read patch round {k}'s trees or the worktree's"
    paths = sorted(owners["owned"][k])
    # A path git never tracked and now gone (an untracked file there as the round opened,
    # removed since) differs from the round's tree but has nothing to stage.
    listed = factory._git_z(root, "ls-files", "-z", "--", *paths) if paths else []
    if listed is None:
        return {}, f"git couldn't read which of patch round {k}'s paths it tracks"
    tracked = set(listed)
    left = _base_ignored(root, [p for p in paths if p not in tracked])
    paths = [p for p in paths if p in tracked or p not in left and (root / p).exists()]
    return {
        "k": k, "ask": ask, "paths": paths, "line": _patched_line(folder, k, ask),
        "record": factory.patch_path(folder, k, "amended"),
        "text": "".join(f"{p}\n" for p in paths) or "none\n",
    }, None  # fmt: skip


def _patch_plan(root: Path, folder: Path, owners: dict | None) -> tuple[list[dict], str | None]:
    """Each done patch round not yet in a landing commit (`patch_unamended()`), oldest first, as
    `_patch_item()` reads it from `owners`, the caller's one `round_owners()` reading (814 R8): for
    a change's first landing commit, read before anything is written, nothing staged between one
    round's reading and the next (480). Or why it can't."""
    asks = factory.patch_asks(root, folder)
    rounds = factory.patch_round.patch_unamended(root, folder)
    plan = []
    for k in rounds:
        item, why = _patch_item(root, folder, k, asks.get(k), owners)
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
    paragraph, its trailers, once. With a round to amend, refused, naming them, before anything is
    staged, while an edit outside the folder, staged or not, is one no done round owns
    (`unmade_refusal()`, 780, 789), since the amend commits whatever is staged: a file there
    before a round opened that no round made among them (814 R6, R10). `build/patch-<k>.amended`,
    vouched, names the paths, so a rerun amends nothing twice. A round done before the first
    landing commit is taken in by that commit itself, from the same reading (`_patch_item()`,
    480); here every round's paths come from one `round_owners()` reading made before anything is
    staged. Why not, or None."""
    rounds = factory.patch_round.patch_unamended(root, folder)
    if not rounds:
        return None
    # Read once, before anything is staged: a round amended in leaves the later rounds' reading.
    if (owners := factory.round_edits.round_owners(root, folder)) is None:
        return ROUNDS_UNREAD
    # A stopped round's edits no done round took in stay where they are (634), refused here.
    if why := unmade_refusal(root, folder, owners):
        return why
    asks = factory.patch_asks(root, folder)
    rel = folder.relative_to(root).as_posix()
    for k in rounds:
        item, why = _patch_item(root, folder, k, asks.get(k), owners)
        if why:
            return why
        paths = item["paths"]
        message = factory._git(root, "log", "-1", "--format=%B") or ""
        if f"\n{factory.run_records.LANDED}: " not in "\n" + message:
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
    factory.train.write_train(root, state)


def _train_moved(root: Path, folder: Path, state: dict, tip: str) -> int:
    """The base moved under the train: every change not landed re-stacks onto its new tip, is
    gated again at the new tip, and the move counts once for the train (`state: moved`). Never a
    move of the register alone, which `_train_followed()` takes."""
    state["moves"] += 1
    state["base_tip"] = state["expected"] = tip
    for name in factory.train.train_live(state):
        state["changes"][name]["stacked"] = None
    factory.train.write_train(
        root, state
    )  # before the record, which reads the train's moves from it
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
    state = factory.read_train(root)
    member = factory.run_records.member_state(state, folder.name)
    if member == "landed":
        main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
        return _finish_landed(main, folder, state)
    if member == "proposed":
        return _pr_waiting(root, folder, state)
    pr = through_pr(root)
    resuming = False
    if pr:
        mine = (state or {}).get("changes", {}).get(folder.name) or {}
        # Handed to a direct close before: close's own record decides first (686 R11).
        handed = member == "live" and mine.get("direct")
        if handed and (code := _direct_resume(root, folder, state)) is not None:
            return code
        if (code := _pr_first(root, folder, state, member)) is not None:
            return code
        resuming = bool(state["changes"][folder.name].get("proposing"))
    if not resuming and (code := _close_guards(root, folder)) is not None:
        return code
    main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
    named = factory.train.train_names(root, folder)
    if pr and named and named[0].get("way") == "direct" and not named[1].get("joined"):
        return _direct_close(root, main, folder, named)
    if pr:
        return _pr_propose(root, main, folder, named)
    return _close_here(root, main, folder, ident, named)


def _finish_landed(main: Path, folder: Path, state: dict) -> int:
    """A member the train recorded `landed` whose worktree still stands (792 R2–R4): its close,
    stopped after its `Close` reached the base, run again from the main checkout. `close --check`
    read first, `--approved` given only as `_approved()` allows, then `close <NNN>`, whose own
    record resumes it with no second push. Nothing is written in its worktree, nothing put back,
    and nothing recorded in the train: the run that landed it recorded it and its holds. A stop
    names the change, that it has landed, the steps left and close's refusal. One whose `Close`
    the base no longer holds is refused before close is read (`close_gone()`, 792 R1)."""
    name, num = folder.name, folder.name.split("-")[0]
    if gone := close_gone(main, state["base"], name):
        return factory.emit({"change": name, "refusals": [gone],
                             "way_on": close_back(state["base"], name)}, 1)  # fmt: skip

    def stop(why: str, left: list[str], closed: dict | None = None) -> int:
        return _landed_stop(name, state["base"], why, left, closed)

    code, shown, said = _close_check(main, num)
    if shown is None:
        return stop(f"sdlc.py close {num} --check couldn't be read: {said.strip()[-300:]}", [])
    if code or shown.get("refusals"):
        why = "; ".join(shown.get("refusals") or []) or f"close --check exited {code}"
        return stop(why, shown.get("skipped") or [])
    flags, why = _approved(state, name, shown)
    if why:
        return stop(why, shown.get("skipped") or [])
    code, closed, said = factory._sdlc(["close", num, *flags], main)
    # A train state written before 792 kept the note close gave as it proposed (780).
    kept = state["changes"][name].get("fixes_unknown")
    if closed is not None and kept and not closed.get("fixes_unknown"):
        closed["fixes_unknown"] = kept
    if code or closed is None:
        return stop(_close_failed(closed, said, code), (closed or {}).get("skipped") or [], closed)
    return factory.emit({**closed, "change": name})


def close_gone(main: Path, base: str, name: str) -> str | None:
    """Why change `name`, recorded `landed` in the train, can't be finished (792 R1): `base`'s
    first-parent line no longer holds its `Close <name>` commit, read as `sdlc.py`'s
    `close_on_trunk()` reads it for `status`, or git can't read the line; None while it holds it.
    A base moved back by hand past the `Close` would otherwise have close merge and close the
    change a second time. Read by the train's reading (`_unfinished()`) and `_finish_landed()`."""
    found = factory._git(main, "log", f"refs/heads/{base}", "--first-parent", "--format=%H",
                         f"--grep=^Close {name}$")  # fmt: skip
    if found is None:
        return (f"{name} is recorded landed, but git couldn't read whether {base} still holds its "
                f"Close {name} commit, so nothing is merged or closed again")  # fmt: skip
    if found:
        return None
    return (f"{name} is recorded landed, but {base} no longer holds its Close {name} commit, so "
            "nothing is merged or closed again")  # fmt: skip


def close_back(base: str, name: str) -> str:
    """The way on from `close_gone()`'s refusal: the `Close` put back first, then close."""
    return (f"put Close {name} back on {base} (git reflog {base} shows where it was), then "
            f"/sdlc:close {name.split('-')[0]}")  # fmt: skip


def _landed_stop(name: str, base: str, why: str, left: list[str], closed: dict | None) -> int:
    """The stop of a close that failed once change `name` landed on `base` (792 R4): close's own
    report, if any, with one refusal naming the change, that it landed, the steps `left` and
    close's `why`, and the way on, a rerun of the landing, which finishes it."""
    steps = ", ".join(s.removesuffix(" (--check)") for s in left) or "nothing close named"
    reason = f"{name} has landed on {base}, but its close stopped with {steps} left: {why}"
    way_on = f"rerun /sdlc-factory:land, which finishes it, or /sdlc:close {name.split('-')[0]}"
    return factory.emit({**(closed or {}), "change": name, "refusals": [reason],
                         "way_on": way_on}, 1)  # fmt: skip


def _close_failed(closed: dict | None, said: str, code: int) -> str:
    """Why a close that exited `code` failed: its refusals, else the end of what it printed."""
    refusals = "; ".join((closed or {}).get("refusals") or [])
    return refusals or said.strip()[-300:] or f"close exited {code}"


def _close_guards(root: Path, folder: Path) -> int | None:
    """Everything `land --close` checks and does before close runs, either way: the step
    recorded, the landing made the person's, the rule for a resolution no review passed, carry's
    record, and, in a train, the base's tip against the one it expects and the rebase past the
    `Close` commits before it. The exit of a stop, or None to go on."""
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
    found = re.search(rf"^{factory.run_records.LANDED}: by=(auto|autopilot)\b", said, re.M)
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
    # included, and so does a nit a done patch round fixed (660 R14); with neither, carry's file
    # stands as it is.
    landing, _ = factory.read_rounds(folder, [], "land")
    for r in landing:
        r["complete"] = bool(r["reviews"])
    patched = factory.patch_fixed_nits(root, folder)
    if any(r["complete"] for r in landing) or patched:
        rounds = factory._rounds_at_depth(root, folder, cfg)[0] + landing
        factory.write_findings(folder, rounds, patched)
    named = factory.train.train_names(root, folder)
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
        if (first := factory.train.train_live(state)[0]) != folder.name:
            why = f"{folder.name} isn't the next change to close: {first} is"
            return factory.emit({"change": folder.name, "refusals": [why]}, 1)
        base = state["base"]
        tip = factory._git(root, "rev-parse", f"refs/heads/{base}") or ""
        head = factory._git(root, "rev-parse", "HEAD") or ""
        _write_train_record(root, folder, state, folder.name)
        merged = _is_ancestor(root, head, tip)  # a close that stopped after its merge, rerun
        if tip != state["expected"] and not merged:
            live = [state["changes"][n] for n in factory.train.train_live(state)]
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
            factory.train.write_train(root, state)
    return None


def _close_here(root: Path, main: Path, folder: Path, ident: str, named: tuple | None) -> int:
    """`sdlc.py close <ident>` alone, the change landing on the local base branch: once the
    base's tip is its `Close`, the train records it landed; a move racing the close is followed;
    each hold it released is reported; a failed close is recorded as a stop and amended in."""
    code, closed, said = factory._sdlc(["close", ident], main)
    if named is not None:
        # Landed once the base's tip is this change's `Close`; the next change's close expects
        # that tip, and stacks on this change's stacked commit as it did.
        state, mine = named
        tip = factory._git(main, "rev-parse", f"refs/heads/{state['base']}") or ""
        if tip and factory._git(main, "log", "-1", "--format=%s", tip) == f"Close {folder.name}":
            mine["landed"] = state["expected"] = tip
            state["base_tip"] = mine["stacked"]
            factory.train.write_train(main, state)
        elif code and not (closed or {}).get("done") and tip != state["expected"]:
            # A move racing the close, read from the base, never from close's words.
            live = [state["changes"][n] for n in factory.train.train_live(state)]
            if not register_only(main, state["expected"], tip, live):
                return _train_moved(root, folder, state, tip)
            _train_followed(main, state, tip)
            return factory.emit({"change": folder.name, "state": "moved", "register_only": True,
                                 "moves": state["moves"]})  # fmt: skip
    if closed is not None and (not code or closed.get("done")):
        _report_released(main, folder.name, closed)
    if code and named is not None and named[1].get("landed"):
        return _landed_stop(folder.name, named[0]["base"], _close_failed(closed, said, code),
                            (closed or {}).get("skipped") or [], closed)  # fmt: skip
    if code and not (closed or {}).get("done") and folder.is_dir():
        plain = (closed or {}).get("refusals") or [
            f"sdlc.py close failed: run /sdlc:close {ident} by hand to see why"
        ]
        factory._record_land(root, folder, "stop", plain)
        _amend_record(root, folder)
    return factory.emit(closed or {"refusals": [said.strip()[-500:]]}, code)


def _report_released(main: Path, name: str, closed: dict) -> None:
    """Each hold closing change `name` released (303 R8), put on close's report as `released`:
    reported, never started, here, and only by the close that landed it (555 R21)."""
    problems: list[str] = []
    try:
        closed["released"] = released_by(main, name, problems)
    except Exception as e:  # noqa: BLE001 - the change has landed: a report never fails it
        closed["released"] = []
        problems.insert(0, f"couldn't read the holds it released: {e}")
    if problems:
        closed["released_problem"] = "; ".join(problems)


# ---------------------------------------------------------------- landing through a pull request
#
# Where the base branch's `[git] land` is `"pr"` (555), a train proposes each change in order
# through `sdlc.py close`'s own pull-request path, of the factory's own version, and finishes it
# with the same close once GitHub has merged it: the factory never copies close's code, never
# pushes, and never merges, approves or reviews a pull request. Once a change is proposed, nothing
# here writes in its worktree or moves its branch (R9): its waiting is in the train's state alone.


def _way_on(num: str) -> str:
    return f"/sdlc:close {num} by hand, or train --stop, which leaves a proposed change as it is"


def _pr_first(root: Path, folder: Path, state: dict | None, member: str | None) -> int | None:
    """What refuses a proposal before anything is written, or None: a change outside a train (the
    train is what proposes, one at a time), one while another waits, one that isn't next, and,
    before each proposal, any prerequisite `sdlc.py pr-check` doesn't find met (R8): recorded as a
    stop on a change not yet handed to close, never written on one that was (`proposing`)."""
    name, num = folder.name, folder.name.split("-")[0]
    if state is None or member != "live":
        why = (
            'the base branch lands through pull requests ([git] land = "pr"), which a landing '
            f"train proposes: run /sdlc-factory:land {num}, or /sdlc:close {num} by hand"
        )
        return factory.emit({"change": name, "refusals": [why]}, 1)
    member_state = factory.run_records.member_state
    if waits := [n for n in state["order"] if member_state(state, n) == "proposed"]:
        why = f"{waits[0]} waits on its pull request: one change is proposed at a time"
        return factory.emit({"change": name, "refusals": [why]}, 1)
    if (first := factory.train.train_live(state)[0]) != name:
        why = f"{name} isn't the next change to close: {first} is"
        return factory.emit({"change": name, "refusals": [why]}, 1)
    if refused := pr_refusals(root):
        if state["changes"][name].get("proposing"):
            return factory.emit({"change": name, "refusals": refused}, 1)
        return _close_stopped(root, folder, "; ".join(refused))
    return None


def _close_check(main: Path, num: str) -> tuple[int, dict | None, str]:
    """`sdlc.py close <num> --check`: what close's next run would do, read and written nowhere."""
    return factory._sdlc(["close", num, "--check"], main)


def _approved(state: dict, name: str, shown: dict) -> tuple[list[str] | None, str | None]:
    """The flag a close runs with (R6, R7): none when `--check` doesn't ask; `--approved` with
    the key its question gave when the deploy and cleanup it names are those the landing's yes
    named for this change (`close_plans`, `train --begin`'s); else why not, naming both."""
    if not shown.get("asks"):
        return [], None
    plans = state.get("close_plans") or {}
    want = {k: _deploy_for(plans[k], name) if plans.get(k) else None for k in ("deploy", "cleanup")}
    wipe = shown.get("cleanup") or {}
    have = {"deploy": (shown.get("deploy") or {}).get("command"),
            "cleanup": wipe.get("command") if wipe.get("runs") else None}  # fmt: skip
    if have == want and shown.get("approves"):
        return ["--approved", shown["approves"]], None

    def said(plan: dict) -> str:
        return " and ".join(f"{k} {v}" for k, v in plan.items() if v) or "no deploy or cleanup"

    return None, (
        f"close names {said(have)}, where the landing's yes named {said(want)}: "
        f"/sdlc:close {name.split('-')[0]} asks with them"
    )


def _proposal(shown: dict) -> dict:
    """The pull request close reports, as the train records it: its `number` and `url`."""
    pr = shown.get("pr") or {}
    return {"number": pr.get("number"), "url": pr.get("url")}


def _pr_propose(root: Path, main: Path, folder: Path, named: tuple | None) -> int:
    """Propose the change through `sdlc.py close` (R6): `close --check` read first, a close that
    goes the local way followed (R17), a refusal, a fold or another deploy or cleanup than the yes
    named stopped before anything is proposed (R7), then `close` with `--approved` only as
    `_approved()` allows, and `proposed` recorded in the train's state alone, with how many
    commits of its own it proposed (R13), and close's `fixes_unknown` (780), which it prints and
    the state keeps for the run that finishes the change. `proposing` is set before close runs, so
    a rerun after a kill resumes close's own proposal and never writes in the worktree again
    (R16): a `stale` one only when `--check` says `unfinished`, close's own push or text left
    undone, and any other stale stops for `/sdlc:close NNN` (588). A change put back on a red
    check (`reproposes`, 708 R9) is proposed again only by close's own refresh of its stale
    proposal, the same pull request: never recorded `proposed` from the stale reading."""
    name, num = folder.name, folder.name.split("-")[0]
    state, mine = named
    code, shown, said = _close_check(main, num)
    if shown is not None and shown.get("land") != "pr":
        return _close_here(root, main, folder, num, named)
    stand = shown.get("state") if shown else None
    resuming = bool(mine.get("proposing"))
    again = bool(mine.get("reproposes"))

    def stop(why: str) -> int:
        if stand is None and not resuming:
            return _close_stopped(root, folder, why)
        return factory.emit({"change": name, "refusals": [why], "way_on": _way_on(num)}, 1)

    if shown is None:
        return stop(f"sdlc.py close {num} --check couldn't be read: {said.strip()[-300:]}")
    if code or shown.get("refusals"):
        return stop("; ".join(shown.get("refusals") or []) or f"close --check exited {code}")
    if stand == "stale" and resuming and not again and not shown.get("unfinished"):
        # Close's own push left unfinished is resumed below; a stale for anything else is a base
        # or a branch that moved under a proposal the yes didn't see (588).
        return stop(f"close --check calls {name}'s proposal stale for more than its own "
                    "unfinished push: the base or the branch moved under what the landing's yes "
                    f"saw, so /sdlc:close {num} asks about it")  # fmt: skip
    if stand is not None and not (stand == "stale" and (resuming or again)):
        # Proposed already, by close's own record: the train records it and waits (R16).
        mine["proposed"] = {**_proposal(shown), "commits": _own_commits(root, state["base"])}
        mine.pop("proposing", None)
        mine.pop("reproposes", None)
        factory.train.write_train(main, state)
        return _pr_waiting(root, folder, state, shown)
    if shown.get("fold"):
        return stop(f"others pushed to {name}'s branch: /sdlc:close {num} asks to fold them in")
    flags, why = _approved(state, name, shown)
    if why:
        return stop(why)
    commits = _own_commits(root, state["base"])
    mine["proposing"] = True
    factory.train.write_train(main, state)
    code, closed, said = factory._sdlc(["close", num, *flags], main)
    if code or (closed or {}).get("state") != "proposed":
        why = "; ".join((closed or {}).get("refusals") or []) or said.strip()[-300:]
        return factory.emit({"change": name, "refusals": [why or f"close exited {code}"],
                             "way_on": _way_on(num)}, 1)  # fmt: skip
    mine["proposed"] = {**_proposal(closed), "commits": commits}
    mine.pop("proposing", None)
    mine.pop("reproposes", None)
    out = {"change": name, "state": "proposed", "pr": closed.get("pr"),
           "next": closed.get("next"), "done": closed.get("done") or []}  # fmt: skip
    # A fixed bug close couldn't read (780), kept until the run that finishes the change says it.
    if unknown := closed.get("fixes_unknown"):
        mine["fixes_unknown"] = out["fixes_unknown"] = unknown
    factory.train.write_train(main, state)
    return factory.emit(out)


def _own_commits(tree: Path, base: str) -> int:
    """How many commits the change's branch holds past the base branch: what close proposes."""
    count = factory._git(tree, "rev-list", "--count", f"refs/heads/{base}..HEAD")
    return int(count) if count and count.isdigit() else 0


def _pr_waiting(root: Path, folder: Path, state: dict, shown: dict | None = None) -> int:
    """A proposed change's step (R10–R12, R14): its pull request read once, through `close
    --check`, nothing written in its worktree (R9). Open, or `stale` (the base moved under it,
    which GitHub's rebase merge may still take, R11), it is `waiting`, exit 0; closed unmerged, a
    stop with close's two ways on, nothing put back (R14); a refusal or a fold, a stop; merged, it
    is finished by `close`, `--approved` only as `_approved()` allows, and recorded `landed`
    (`finished()`), the holds it released reported then and only then (R21), and the fixed bugs
    its proposal's close recorded as `unknown` (`fixes_unknown`, 780) named again. Where the pull
    requests' named checks are the gate (`pr_gated()`, 708), close's `pr_gate` decides: an open
    one at `red` is put back in line (`_pr_red()`, R8), and a merged one is finished only at
    `passed`, else a stop naming each check's state, close run for nothing (R7)."""
    name, num = folder.name, folder.name.split("-")[0]
    mine = state["changes"][name]
    main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
    said = ""
    if shown is None:
        code, shown, said = _close_check(main, num)
    pr = {k: v for k, v in (mine.get("proposed") or {}).items() if k != "commits"}

    def stop(why: str, way_on: str | None = None) -> int:
        return factory.emit({"change": name, "pr": pr, "refusals": [why],
                             "way_on": way_on or _way_on(num)}, 1)  # fmt: skip

    if shown is None:
        return stop(f"sdlc.py close {num} --check couldn't be read: {said.strip()[-300:]}")
    stand = shown.get("state")
    if stand == "closed":
        return stop(shown.get("next") or f"#{pr.get('number')} was closed without merging",
                    shown.get("next"))  # fmt: skip
    if shown.get("refusals"):
        return stop("; ".join(shown["refusals"]))
    if shown.get("fold"):
        return stop(f"others pushed to {name}'s branch: /sdlc:close {num} asks to fold them in")
    gate = shown.get("pr_gate") if pr_gated(root, state) else None
    if stand in ("proposed", "stale") and gate == "red":
        return _pr_red(root, main, folder, state, shown)
    if stand in ("proposed", "stale"):
        return factory.emit({"change": name, "state": "waiting", "pr": pr,
                             "stale": stand == "stale", "next": shown.get("next")})  # fmt: skip
    if stand != "merged":
        return stop(f"close has no pull request for {name}, which the train recorded as #"
                    f"{pr.get('number')}")  # fmt: skip
    if pr_gated(root, state) and gate != "passed":
        # Merged past its gate, by an admin or a rule that didn't hold: never finished here (R7).
        return stop(f"#{pr.get('number')} merged with its named checks {_checks_said(shown)}, "
                    f"not all passing, so the train doesn't finish {name}",
                    f"/sdlc:close {num} finishes it by hand once you have read them")  # fmt: skip
    flags, why = _approved(state, name, shown)
    if why:
        return stop(why)
    code, closed, said = factory._sdlc(["close", num, *flags], main)
    if close := closed_on_base(main, state, name):
        finished(main, state, mine, close)
        if closed is not None and (not code or closed.get("done")):
            _report_released(main, name, closed)
            if mine.get("fixes_unknown") and not closed.get("fixes_unknown"):
                closed["fixes_unknown"] = mine["fixes_unknown"]
        if code:
            return _landed_stop(name, state["base"], _close_failed(closed, said, code),
                                (closed or {}).get("skipped") or [], closed)  # fmt: skip
    if closed is None:
        return stop(said.strip()[-500:] or f"close exited {code}")
    return factory.emit({**closed, "change": name}, code)


def _checks_said(shown: dict) -> str:
    """Close's `pr_checks` as a stop names them, each with its state (708)."""
    checks = shown.get("pr_checks") or {}
    return ", ".join(f"{n} {s}" for n, s in checks.items()) or "unread"


def _pr_red(root: Path, main: Path, folder: Path, state: dict, shown: dict) -> int:
    """A named check red on an open pull request (708 R8): the change put back in line, three
    writes in this order, so a rerun after a kill finds a state it resumes from. It is recorded
    `live` with its pull request under `reproposes`, a train write alone; then a FAIL attempt,
    `Scope: pr`, naming each failing check, is appended to its landing gate record on its stacked
    commit, vouched as `train._reuse_gate()` vouches one, which the train's next reading reads as
    its red; then `state: red`, exit 0. Nothing is pushed, nothing on GitHub changes and close's
    record is left as it is: a train of the person's or a self-approving batch patches it in place
    (R9), autopilot's stops (R10)."""
    name = folder.name
    mine = state["changes"][name]
    pr = {k: v for k, v in (mine.get("proposed") or {}).items() if k != "commits"}
    checks = shown.get("pr_checks") or {}
    mine["reproposes"] = {**pr, "checks": checks}
    mine.pop("proposed", None)
    factory.train.write_train(main, state)
    out = {"change": name, "state": "red", "pr": pr, "checks": checks}
    links = shown.get("pr_check_links")
    links = links if isinstance(links, dict) else {}
    if why := _pr_red_attempt(root, folder, mine.get("stacked"), pr, checks, links):
        out["problems"] = [why]
    return factory.emit(out)


def _pr_red_attempt(
    tree: Path, folder: Path, stacked: str | None, pr: dict, checks: dict, links: dict | None = None
) -> str | None:
    """Append the red a pull request's named checks gave as a FAIL attempt, `Scope: pr`, to change
    `folder`'s landing gate record on its `stacked` commit (708 R8), vouched before it is written;
    `Exit: red`, nothing run here. Each failing check by its name, its state and where GitHub shows
    it: its own link in `links` (close's `pr_check_links`, 688) where `_safe_link()` keeps it, else
    the pull request's checks. Why it couldn't, or None."""
    path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
    built = stacked or factory._git(tree, "rev-parse", "HEAD") or ""
    attempt = len((factory.read_gate_file(path) or {"attempts": []})["attempts"]) + 1
    page = f"{pr['url']}/checks" if pr.get("url") else f"#{pr.get('number')}"
    red = [f"{n}: {s}, {_safe_link((links or {}).get(n)) or page}"
           for n, s in checks.items() if s == "failing"]  # fmt: skip
    # 839: the tracker's words are cleaned as a command's output is, the block a reader checks.
    said = [f"gate: #{pr.get('number')}'s named checks are red on the commit close pushed", *red]
    block = factory.run_records.cleaned_block(said, factory.evidence_redact(tree))
    section = (
        f"## Attempt {attempt}\n\nVerdict: FAIL\nCommand: the named checks of #{pr.get('number')}\n"
        f"Scope: pr\nBuild: {built[:16]}\nExit: red\nTree: unchanged\n\n"
        f"Last {factory.GATE_TAIL} lines of its output:\n\n"
        + "".join(f"    {line}\n" for line in block)
    )
    earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
    earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
    text = f"GATE: FAIL\n{earlier}\n{section}"
    try:
        factory._vouch(tree, folder, path, text)
    except OSError as e:
        return f"couldn't vouch for {path.relative_to(folder).as_posix()}, so recorded no red: {e}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return None


# The longest link a red attempt names (688), as the GitHub tracker's `LINK_MAX`.
LINK_MAX = 500


def _safe_link(value: object) -> str | None:
    """`value` when it is a plain `https://` address of at most `LINK_MAX` characters, with no
    whitespace or control character, else None (688): a host's own tracker may give any text, and
    a red attempt is a vouched record an agent reads, where a link must never add a line. A copy
    of the GitHub tracker's `safe_link()`, pinned to it by `tests/test_land_pr.py`. Pure."""
    if not isinstance(value, str) or not value.startswith("https://") or len(value) > LINK_MAX:
        return None
    if any(c.isspace() or not c.isprintable() for c in value):
        return None
    return value


# ---------------------------------------------------------------- landing directly (686)
#
# A train begun on the person's `yes, land directly` (`way: direct` in its state) closes each
# change it didn't add through `sdlc.py close --way direct`, core's own direct landing (682),
# which pushes the change's `Close` to the remote's base before anything here moves. The factory
# pushes nothing: it hands close the key close's own `--check` printed. A change handed to close
# carries `direct` in the train's state until close's record settles it.


def _direct_way_on(num: str) -> str:
    return f"/sdlc:close {num}, which asks, or train --stop"


def _direct_close(root: Path, main: Path, folder: Path, named: tuple) -> int:
    """Land the change directly (686 R8, R9, R12): `close --check` read straight after the train's
    guards and rebase; a close that goes the local way followed, one proposed by hand left to
    `_pr_propose()`; a refusal, a fold, an offer gone or another deploy or cleanup than the yes
    named stopped before anything is handed to close, never proposed instead; then the mark,
    with the change's own commits, and `close --way direct --approved <direct.approves>`."""
    name, num = folder.name, folder.name.split("-")[0]
    state, mine = named
    code, shown, said = _close_check(main, num)
    if shown is not None and shown.get("land") != "pr":
        return _close_here(root, main, folder, num, named)
    if shown is not None and shown.get("state") not in (None, "direct"):
        return _pr_propose(root, main, folder, named)

    def stop(why: str) -> int:
        return _close_stopped(root, folder, f"{why}: {_direct_way_on(num)}")

    if shown is None:
        return stop(f"sdlc.py close {num} --check couldn't be read: {said.strip()[-300:]}")
    if code or shown.get("refusals"):
        return stop("; ".join(shown.get("refusals") or []) or f"close --check exited {code}")
    if shown.get("fold"):
        return stop(f"others pushed to {name}'s branch, which close asks to fold in")
    offer = shown.get("direct") or {}
    if shown.get("state") is None:
        if not (shown.get("asks") and offer.get("offered") and offer.get("approves")):
            why = offer.get("why") or "close --check doesn't offer it"
            return stop(f"a direct landing of {name} isn't offered now: {why}")
        _, why = _approved(state, name, shown)
        if why:
            return stop(why)
        flags = ["--way", "direct", "--approved", offer["approves"]]
    else:
        flags = []  # close's own record of a direct landing, which it finishes asking nothing
    mine["direct"] = {"commits": _own_commits(root, state["base"])}
    factory.train.write_train(main, state)
    code, closed, said = factory._sdlc(["close", num, *flags], main)
    return _direct_closed(root, main, folder, state, code, closed, said)


def _direct_closed(
    root: Path, main: Path, folder: Path, state: dict, code: int, closed: dict | None, said: str
) -> int:
    """After a direct close: landed once the base holds its `Close` (`finished()`, the holds it
    released reported); else `--check` read again: with no record nothing landed, so the mark goes
    and the stop is recorded with `git pull --ff-only` as the way on (R12); with a record, or
    none readable, the mark stays for close to settle (R11)."""
    name, num = folder.name, folder.name.split("-")[0]
    mine = state["changes"][name]
    if close := closed_on_base(main, state, name):
        finished(main, state, mine, close)
        if closed is not None and (not code or closed.get("done")):
            _report_released(main, name, closed)
        if code:
            return _landed_stop(name, state["base"], _close_failed(closed, said, code),
                                (closed or {}).get("skipped") or [], closed)  # fmt: skip
        return factory.emit({**(closed or {}), "change": name}, code)
    why = "; ".join((closed or {}).get("refusals") or []) or said.strip()[-300:]
    why = why or f"close exited {code}"
    _, shown, _ = _close_check(main, num)
    nothing = shown is not None and not shown.get("refusals") and shown.get("state") is None
    if nothing and folder.is_dir():
        mine.pop("direct", None)
        factory.train.write_train(main, state)
        return _close_stopped(root, folder, f"{why}. Nothing landed: run `git pull --ff-only` in "
                              "the main checkout, then /sdlc-factory:land again")  # fmt: skip
    return factory.emit({"change": name, "refusals": [why], "way_on": f"/sdlc:close {num}"}, 1)


def _direct_resume(root: Path, folder: Path, state: dict) -> int | None:
    """A change the train handed to a direct close, read again (686 R11), before `_pr_first()` and
    `_close_guards()`: close's `direct` record finished by plain `close <NNN>`, with no second
    push or question; no record, the mark cleared and None, so the step goes on as a first direct
    close; an unreadable reading, the mark kept and a stop naming `/sdlc:close <NNN>`."""
    name, num = folder.name, folder.name.split("-")[0]
    main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
    mine = state["changes"][name]
    code, shown, said = _close_check(main, num)
    stand = (shown or {}).get("state")
    if shown is not None and stand is None and not shown.get("refusals"):
        mine.pop("direct", None)
        factory.train.write_train(main, state)
        return None
    if shown is None or stand != "direct":
        why = (shown or {}).get("refusals") or [said.strip()[-300:] or f"--check exited {code}"]
        return factory.emit({"change": name, "refusals": ["; ".join(why)],
                             "way_on": f"/sdlc:close {num}"}, 1)  # fmt: skip
    code, closed, said = factory._sdlc(["close", num], main)
    return _direct_closed(root, main, folder, state, code, closed, said)


# The trailer close writes on a `Close` it proposes (`closing.LANDED_VIA`), read here by
# `factory._words()`, as `closing.proposed_entry()` reads it with `metrics.parse_trailers`.
LANDED_VIA = "Sdlc-LandedVia"


def closed_on_base(main: Path, state: dict, name: str) -> str | None:
    """The `Close <name>` commit close proposed for change `name`, on the base branch's own line
    since the tip the train expects, or None: how a train finds a change close finished, its
    worktree gone (R12, R16). A subject alone isn't enough (580 R10, nit 2026-12-25-25): the
    commit has one parent and `Sdlc-LandedVia: way=pr commits=<n>`, `n` the train's
    `proposed.commits` where that is recorded and not 0, the shape `closing.proposed_entry()`
    checks on the remote's; for a change handed to a direct close (`direct`, 686 R8),
    `way=direct`, as close writes it."""
    base, since = state["base"], state.get("expected")
    span = f"{since}..refs/heads/{base}" if since else f"refs/heads/{base}"
    lines = factory._git(main, "log", "--first-parent", "--format=%H %s", span) or ""
    mine = (state.get("changes") or {}).get(name) or {}
    proposed, direct = mine.get("proposed") or {}, bool(mine.get("direct"))
    want = str(proposed.get("commits") or "")
    for line in lines.splitlines():
        sha, _, subject = line.partition(" ")
        if subject != f"Close {name}":
            continue
        shown = factory._git(main, "show", "-s", "--format=%P%x00%B", sha) or ""
        parents, _, body = shown.partition("\0")
        if len(parents.split()) != 1:
            continue
        for said in body.splitlines():
            key, _, rest = said.partition(":")
            if key.strip() != LANDED_VIA:
                continue
            fields = factory._words(rest)[1]
            count = fields.get("commits", "")
            if direct and fields.get("way") == "direct":
                return sha
            if fields.get("way") == "pr" and count.isdigit() and want in ("", "0", count):
                return sha
    return None


def finished(main: Path, state: dict, mine: dict, close: str) -> None:
    """A proposed change GitHub merged and close finished, or one a direct close landed (686 R8),
    recorded `landed` at its `Close` commit (R12), the direct close's mark gone. The train expects
    that commit as the base's tip only when the change's merged commits sit right on the tip it
    expected before and nothing came after (R13), or only a move of the register alone
    (`register_only()`); else the base moved under it, counted against `[land] moves`, and every
    live change stacks and is gated again on the new tip, as `_train_moved()` does, before the
    next is proposed."""
    base = state["base"]
    tip = factory._git(main, "rev-parse", f"refs/heads/{base}") or ""
    k = int((mine.get("proposed") or mine.get("direct") or {}).get("commits") or 0)
    on = factory._git(main, "rev-parse", f"{close}~{k + 1}") if k else None
    mine["landed"] = close
    mine.pop("direct", None)
    live = [state["changes"][n] for n in factory.train.train_live(state)]
    if on and on == state["expected"] and (tip == close or register_only(main, close, tip, live)):
        if tip != close:
            state["register_moves"] = state.get("register_moves", 0) + 1
        state["expected"] = tip
        state["base_tip"] = mine["stacked"]
    else:
        state["moves"] += 1
        state["base_tip"] = state["expected"] = tip
        for name in factory.train.train_live(state):
            state["changes"][name]["stacked"] = None
    factory.train.write_train(main, state)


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
        approves = factory.run_records.held_approves(folder)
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
    they were, since this train's yes is the one that passed it (311 D2), but for its `signals=`,
    rewritten in the same amend from this train's entry (`_signals_set()`, 817 R6), and so is an
    earlier person's train's `signals=` (835). Nothing else in the message moves; it is amended
    only when the text changes, so a rerun finds nothing to do. Never a change the marshal
    added (`joined`, 604 R11): the person never saw it. Why not, or None."""
    named = factory.train.train_names(root, folder)
    if not named or named[0].get("by") != "person" or not named[1].get("relanded"):
        return None
    if named[1].get("joined"):
        return None
    landed_by = re.compile(
        rf"^({re.escape(factory.run_records.LANDED)}: by=)(auto|autopilot|person)\b", re.M
    )
    message = factory._git(root, "log", "-1", "--format=%B")
    if message is None or not landed_by.search(message):
        return None
    text = landed_by.sub(r"\1person", message.strip())
    text = _signals_set(text, *landed_signals_field("person", named[1])) + "\n"
    if text == message.strip() + "\n":
        return None
    # `--only` with no paths rewrites the message alone: whatever is staged stays out, for
    # `_amend_record()` to refuse as a stray, never landed unreviewed under `by=person`.
    done = _git_run(
        root, ["commit", "-q", "--amend", "--only", "--cleanup=whitespace", "-F", "-"], input=text
    )
    if done.returncode:
        return f"the landing couldn't be recorded as the person's: {done.stderr.strip()[-300:]}"
    return None


SIGNALS_FIELD_RE = re.compile(r" signals=\S*")
SIGNALS_UNREAD_RE = re.compile(r"^Landing signals unrecorded: .*\n\n", re.M)


def _signals_set(message: str, value: str, why: str | None) -> str:
    """`message`, a landing commit's, its `Sdlc-Landed` line's `signals=` made `value` (817 R6):
    any earlier one dropped, the new one before any `gate=`, else last; and its `Landing signals
    unrecorded:` paragraph made `why`'s, just before the trailers, or removed with no `why`."""
    message = SIGNALS_UNREAD_RE.sub("", message)
    found = re.search(rf"^{re.escape(factory.run_records.LANDED)}: .*$", message, re.M)
    if found is None:
        return message
    line = SIGNALS_FIELD_RE.sub("", found.group(0))
    field = f" signals={value}"
    line = line.replace(" gate=", f"{field} gate=", 1) if " gate=" in line else line + field
    head, tail = message[: found.start()], message[found.end() :]
    if why:
        at = head.rfind("\n\n") + 2 if "\n\n" in head else 0
        head = f"{head[:at]}{SIGNALS_UNREAD_SAID.format(why=why)}\n\n{head[at:]}"
    return head + line + tail


# How a landed change was gated (484 R11), the last field of its `Sdlc-Landed` line.
GATE_KINDS = ("full", "reused", "rest", "train", "pr", "none")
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
    (asked only then, 326), else None: no covering attempt to read. Where the pull requests' named
    checks are the gate (`pr_gated()`), `pr`, whatever covered it at the tip (708 R11)."""
    named = factory.train.train_names(root, folder)
    if pr_gated(root, named[0] if named else None):
        return "pr"
    if named:
        took = factory.train._train_took_part(root, named[0], folder.name)
        # A bisect's pass covers nothing (564 R9).
        tip = next((g for g in reversed(took) if factory.train.covers(g)), None)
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
    found = re.search(rf"^{re.escape(factory.run_records.LANDED)}: .*$", message or "", re.M)
    text = None
    if found is not None:
        line = GATE_FIELD_RE.sub("", found.group(0)).rstrip() + f" gate={kind}"
        if line != found.group(0):
            text = (message[: found.start()] + line + message[found.end() :]).strip() + "\n"
    return _amend_record(root, folder, message=text)


def untracked_outside(entries: list[tuple[str, str]], root: Path, own: Path) -> list[str]:
    """Every untracked path in `_status_entries()`'s `entries` for checkout `root` outside folder
    `own` and `STATE_FILES`, those the base branch ignores included (515 R1): the one reader of
    both. The folder is named by its resolved path, so a worktree reached through a symlink still
    leaves it out. Each caller names its exemption, and the two differ on purpose. The landing
    (`_ship_args()`, `_amend_record()`, `round_edits.unmade_edits()`) passes the change's own
    folder, since it decides what this change's commit may take: a file in another change's
    folder is a stray, refused by name. The build gate passes `.sdlc/work` whole, since its
    `Untracked:` count says whether a check reading git's index ran blind to a code path, and
    leaves out every change folder as `SDLC_CHANGED` does (`_changed_with_fork()`)."""
    rel = own.resolve().relative_to(root.resolve()).as_posix() + "/"
    state = {f".sdlc/{name}" for name in STATE_FILES}
    return [p for xy, p in entries if xy == "??" and not p.startswith(rel) and p not in state]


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


def persons_impact(root: Path, folder: Path) -> str | None:
    """The impact the person gave change `folder` at the landing, stored on its entry in the
    train under way (`train --begin --impact`, 275 R3), read as `read_impact()` reads the
    approver's; None when they gave none."""
    named = factory.train.train_names(root, folder)
    given = named[1].get("impact") if named else None
    return given and factory.run_records.impact_now(given)


def _train_cleared(root: Path, folder: Path) -> None:
    """The step a landing command refused on, since done (a `resolve --continue` that finished, a
    commit made on a rerun): the train that names the change forgets the refusal, its print and
    any retry (400 R7, R10), and the fault its reading made of it, so its next reading goes on
    (279). Read afresh, and only while the
    change is live: an ejection, the person's choice, is never undone."""
    named = factory.train.train_names(root, folder)
    if named is None:
        return
    state, mine = named
    if not mine.get("failed") and mine.get("fault_cause") != "refusal" and not mine.get("retried"):
        return
    mine.update(failed=None, failed_print=None, failed_in_rebase=None, retried=None)
    if mine.get("fault_cause") == "refusal":
        mine["fault"], mine["fault_cause"] = None, None
    factory.train.write_train(root, state)


def _is_ancestor(root: Path, older: str, newer: str) -> bool:
    return (
        bool(older and newer)
        and factory._git(root, "merge-base", "--is-ancestor", older, newer) is not None
    )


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


def _write_train_record(root: Path, folder: Path, state: dict, name: str) -> None:
    text = factory.train.train_record(
        state, name, factory.train._train_took_part(root, state, name), pr_gated(root, state)
    )
    (folder / factory.run_records.LAND_TRAIN).parent.mkdir(parents=True, exist_ok=True)
    (folder / factory.run_records.LAND_TRAIN).write_text(text, encoding="utf-8", newline="\n")


def carried_fix(root: Path, folder: Path) -> dict | None:
    """The fix change `folder` carries from an earlier landing (400 R3): `{"ask": "R<n>", "words":
    …}`, its words from the person's ticked line in `decisions.md` (`read_fix_words()`), never from
    the file. None with no file, one the records ledger doesn't vouch for, or one naming no ticked
    `(person, fix)` line."""
    path = folder / factory.train.LAND_FIX_CARRIED
    if not path.is_file() or not factory.vouched(root, folder, path):
        return None
    ask = path.read_text(encoding="utf-8").strip()
    words = read_fix_words(folder, ask) if ask else None
    return {"ask": ask, "words": words} if words is not None else None


def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    """The landing review of round `land-<n>`, and the step it takes next: `gate` (the script's
    gate on the change as rebased, before any reviewer, while the base branch names one),
    `accept` (a change with acceptance checks runs them again on its commit as rebased, through
    `factory.py accept`, after the gate; a train's reading adds whether they're cleared to run
    unattended, `checks_clearance()`),
    `review` for the `missing` reviewers (behaviour alone after a clean rebase, every reviewer at
    the run's depth after a resolved conflict or a fix the person asked for, `fixed`; none, each
    named in `left_out` with why, where a full-depth behaviour review already passed the code and
    the gate was green on its first run, `landing_reviewers()`, 651), `arbitrate`
    when one asks for changes, `pass` when none is kept, `mend` when every problem is one the
    agent that wrote it can answer again (a behaviour check's evidence the script can't accept,
    a reply with no verdict read, its lines disagreeing or none at all (301), the arbiter's
    unread answers), with the roles in `mend`, each once a landing round (`land_mended()`),
    `reask` once a role's mend is used, with the roles to ask afresh in `reask`, each once a
    landing round (`land_reasked()`, 264), or `stop`, with why: a red gate or check, a kept
    change, a mendable problem beside one of those, or one still there after its mend and its
    reask, which names `/sdlc:ship`.
    It writes nothing but with `record`, which the land skill passes: then a `stop` is written to
    `runs/land-step.md` with its problems, for the board, and a pass that left a reviewer out
    (`left_out`, 651 R3) its `review` step naming it. git's answers are kept for this call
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
    if record and out["next"] == "pass" and out["left_out"]:
        record_left_out(root, folder, out["left_out"])
    return factory.emit(out)


def unskipped(run: dict) -> list[str]:
    """The run's reviewers with the builder's skipped ones put back (569 R9), in `REVIEWERS`
    order: a resolved conflict's landing round, whose code the builder's reasons never read. A
    run with no skips keeps its reviewers as they are, in its own order."""
    gone = [s["role"] for s in ((run.get("panel") or {}).get("skipped")) or []]
    if not gone:
        return list(run["reviewers"])
    wanted = {*run["reviewers"], *gone}
    return [r for r in factory.run_records.REVIEWERS if r in wanted]


# Why a landing leaves its behaviour review out (651 R3), naming the round whose review passed.
TRIMMED_WHY = (
    "a full-depth behaviour review passed round {n}, the rebase was clean and the gate green on "
    "its first run"
)
# The landing question's line for a change that meets 651 R1 but for its gate (R4).
TRIMMED_SAID = (
    "Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth "
    "behaviour review passed round {n})"
)


def trim_round(root: Path, folder: Path, run: dict, rounds: list[dict]) -> int | None:
    """The round whose behaviour review lets the landing leave its own out (651 R1), as far as the
    build's records say before any rebase: the run reviewed at the full depth, the newest round of
    the run (from its restart or upgrade, `_rounds_at_depth()`'s `run`) holds a behaviour reply
    whose verdict reads `PASS` and that `runs/unrun` doesn't list, and no patch round of the
    change is done, a person's or a train's. None when any of them fails, or can't be read."""
    if run.get("depth") != "full":
        return None
    first = max((run.get(k) or {}).get("round") or 1 for k in ("restart", "upgrade"))
    newest = max([factory.build_round(folder), *(r["round"] for r in rounds)])
    if newest < first:
        return None
    found = next((r for r in rounds if r["round"] == newest), None)
    reply = ((found or {}).get("reviews") or {}).get("behaviour")
    if not reply or reply.get("verdict") != "PASS":
        return None
    if f"reviews/round-{newest}/behaviour.md" in (run.get("unrun") or {}):
        return None
    if factory.done_patches(root, folder):
        return None
    return newest


def red_at_landing(root: Path, folder: Path) -> bool:
    """Whether any gate attempt on change `folder` at landing read other than `PASS` (651 R1), a
    bisect's left out: in any landing round's `build/land-<n>.gate.md`, or among the live train's
    gate entries for the change."""
    for path in (folder / "build").glob("land-*.gate.md"):
        if not path.name[5:-8].isdigit():
            continue
        record = factory.read_gate_file(path) or {"attempts": []}
        if any(a["scope"] != "bisect" and a["verdict"] != "PASS" for a in record["attempts"]):
            return True
    named = factory.train.train_names(root, folder)
    gates = named[0]["gates"] if named else []
    return any(
        g["change"] == folder.name and g.get("scope") != "bisect" and g["verdict"] != "PASS"
        for g in gates
    )


def landing_reviewers(
    root: Path, folder: Path, run: dict, rounds: list[dict], resolved: bool, gate: dict | None
) -> tuple[list[str], list[dict]]:
    """The reviewers landing round wants and those it leaves out, each `{"role", "why"}`: every
    reviewer of the panel before skips after a resolved conflict (`unskipped()`); none when 651
    R1 holds (`trim_round()`, the base branch's gate a current `PASS`, no red at landing,
    `red_at_landing()`); else the behaviour review. Before the gate has run it isn't a `PASS`, so
    behaviour is wanted until the reading after it."""
    if resolved:
        return unskipped(run), []
    n = trim_round(root, folder, run, rounds)
    if n is None or not gate or gate["current"] != "PASS" or red_at_landing(root, folder):
        return ["behaviour"], []
    return [], [{"role": "behaviour", "why": TRIMMED_WHY.format(n=n)}]


def record_left_out(root: Path, folder: Path, left_out: list[dict]) -> None:
    """The reviewers a passed landing round left out (651 R3), on its step record as the landing's
    `review` step, for the board: once, a record already naming them, or a stop, left as it is."""
    try:
        text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    except OSError:
        text = ""
    old = factory.run_records.read_land_step(text)
    if old and (old["left_out"] == left_out or old["step"] in ("stop", "eject")):
        return
    factory._record_land(root, folder, "review", left_out=left_out)


def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    """Landing round `n`'s verdicts and the step it takes next, as `land-verdicts` emits them for
    the round under way: the one reading of whether a landing review passed, which
    `resolution_signals()` asks too, `settled` (see `_land_gate_state()`). Its `timed_out` names
    the acceptance checks that ran out of time when nothing else failed among them, else None: a
    problem still, worded apart from a failure, since running them again may be all it needs
    (529 R11)."""
    path = folder / "reviews" / f"land-{n}"
    # Every reviewer at the run's depth only for a resolved conflict (456 R19): an old fix's ask
    # file is read as none, since the landing never edits code.
    resolved = (folder / "runs" / "land-resolved").is_file()
    rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
    # The rebased change is gated by the script before any reviewer reads it, as each build was.
    gate = _land_gate_state(root, folder, n, settled)
    # The panel before the builder's skips (569 R9): its reasons never covered the resolver's code.
    # A clean landing of a change a full-depth behaviour review passed wants none (651 R1).
    wanted, left_out = landing_reviewers(root, folder, run, rounds, resolved, gate)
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
        path / factory.run_records.VERIFIED,
        n,
        reviews,
        f"reviews/land-{n}/{factory.run_records.VERIFIED}",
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
    # Red is a stop, never a fix: the landing has no builder round, so the person ships it.
    if gate and gate["current"] == "FAIL":
        problems.append(
            f"the gate failed on the change as rebased (exit {gate['exit']}), in "
            f"build/land-{n}.gate.md: ship it by hand"
        )
    # So are its acceptance checks, on its commit as rebased, after the gate and before review.
    has_checks = (folder / "checks.md").is_file()
    accept = _accept_state(root, folder, settled) if has_checks else "PASS"
    late = accept == "FAIL" and _accept_last(root, folder, settled)
    timed_out = late["timed_out"] if late else None
    where = factory.accept_path(folder).relative_to(folder).as_posix()
    if timed_out:
        problems.append(
            f"its acceptance checks ran out of time on the change as rebased: {timed_out}, in "
            f"{where}: run them again, or raise the limit ([checks] timeout on the base branch, or "
            "the check's own Timeout: line)"
        )
    elif accept == "FAIL":
        problems.append(
            f"its acceptance checks failed on the change as rebased, in {where}: ship it by hand"
        )
    out = {"change": folder.name, "round": n, "reviews": reviews, "missing": missing,
           "resolved": resolved, "gate": gate, "accept": accept, "timed_out": timed_out,
           "problems": problems, "mend": [], "reask": [], "kept": [],
           "left_out": left_out}  # fmt: skip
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
    elif verified and verified["kept"] and kept_answered(root, folder, n):
        # A landing train's done patch round built them, and kept nothing more (581 R9).
        out["next"] = "pass"
    elif verified and verified["kept"]:
        num, kept = folder.name.split("-", 1)[0], len(verified["kept"])
        # Back to the factory (456 R19): a patch round builds the kept lines, then it lands; in a
        # person's or an auto batch's train, one the train opens in place (581 R2).
        why = (
            f"the landing review kept {kept} change(s): build them with /sdlc-factory:build "
            f"{num}, then land it"
        )
        out["next"], out["problems"] = "stop", [why]
        out["kept"] = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
    else:
        out["next"] = "pass"
    return out


def kept_answered(root: Path, folder: Path, n: int) -> bool:
    """Whether landing round `n`'s kept lines are answered by a landing train's patch rounds (581
    R9): a done round the train opened names one of them in its ask, and the newest done round
    the train opened keeps nothing of its own."""
    asks = factory.patch_asks(root, folder)
    done = factory.done_patches(root, folder)
    done = sorted(k for k in done if (asks.get(k) or {}).get("opened"))
    if not any(c["round"] == f"land-{n}" for k in done for c in asks[k]["kept"]):
        return False
    newest = factory.patch_round.done_record(root, folder, done[-1])
    return not (newest and newest["kept"])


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
        if found := factory.run_records.opening(lines, factory.run_records.VERDICT_RE):
            at, m = found
            changes = [
                c.group(1) for c in map(factory.run_records.CHANGE_RE.match, lines[at + 1 :]) if c
            ]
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
        roles = sorted(p.stem for p in path.glob("*.md") if p.name != factory.run_records.VERIFIED)
        if not roles:
            continue
        k = int(path.name[5:])
        reviews = land_reviews(path, roles)
        verified, wrong = factory.read_verified(path / factory.run_records.VERIFIED, k, reviews)
        if wrong or not verified or not verified["kept"]:
            return None
        lines = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
        return {"round": k, "lines": lines}
    return None
