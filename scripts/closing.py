"""closing — close, the push and the main lock, apart from `sdlc.py` so a review can name them.

What lives here is where a mistake costs a host its work or its history: `cmd_close()` (the
merge, the `Close` commit, the register's entries filed and retired in it, the measure step's
trailers, the cleanup, the handoff to the merged script), run as named steps (`_step_merge()` …
`_step_cleanup()`, each taking the `_Close` that holds what they share, listed by
`_close_steps()` and run under the lock by `_run_close_steps()`, which then tells the issues and
removes the filed notes of what the change retired, `_step_remove_notes()`), `_main_lock()` and
its family (`_lock_path()`, `_lock_depth()`, `_inherit_lock()`, `LOCK_HELD_ENV`,
`LOCK_RELEASE_ENV`, `_hand_back()`), and `_push()` with `_push_plan()`. Landing through a pull
request (527, `[git] land = "pr"`) is here too, from `_through_pr()` down: `cmd_close()` hands such
a change to `_close_pr()`, which proposes it (`_propose()`), waits on it, or finishes it once GitHub
merged it (`_finish()`, whose steps are `_finish_steps()`). A local close runs none of it, and
`cmd_pr_check()` says what a repo needs first. A release through one (534) is here for the same
reason, from `_release_pr()` down: `sdlc.cmd_release()` hands it a `_ReleasePr` and the plan, and it
proposes (`_propose_release()`), waits (`_wait_release()`) or tags what GitHub merged
(`_finish_release()`), or gives the release back to be made locally, which ends a closed one with
`_leave_proposal()` (543). This repo lists the file in
`[review] sensitive`, read from the base branch, so a change touching it is reviewed at full depth
with the security reviewer, while a change elsewhere in `sdlc.py` can stay light.

The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is one of the named entries of close, the push, the lock or a release through a pull
request, or when only code here calls it; anything `sdlc.py` (or `retro.py`, `board.py`) also calls
stays there. A constant moves only when it is named or its whole commented block moves, so a family
of pinned copies never splits.

`sdlc.py` loads this file by path, as it loads `retro.py`, and binds `sdlc` here to a live view of
its own names right after: every name this code shares with the rest of the script (`_git`,
`load_config`, `work_rel`, `tracker` …) is read as `sdlc.<name>` when it runs, so a test's stand-in
on the loaded `sdlc` module reaches it. `sdlc.py` calls this file's names as `closing.<name>`
(`claim()` and `inbox-commit` take the lock, release and publish push, `main()` runs close), and
the tests as `sdlc.closing.<name>`. `sdlc` is unbound while this file loads, so nothing evaluated
at load (a default argument, a module-level statement) may read it.

What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
`cmd_publish`, and by `cmd_close`, `cmd_release` and `_push_tags()` through `_push_plan()`.
`_push_change()` is the one forced push, called by `_propose()` for a change's own branch, and by
`_propose_release()` and `_drop_release_branch()` for `sdlc.RELEASE_BRANCH`: never the base's, with
a lease naming the exact commit expected there. The branch a closed pull request left is deleted
only by the local release after it, on a yes that named it and with `git.push` naming release. On a
change's branch that may be a teammate's: plain commits on top of what close pushed are folded into
the change's own commit first (`_folded()`, 533), only behind a yes that named each (`_agreed()`),
and any other is refused (`_sort_fixups()`). While a change waits on its pull request, its `Close`
commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local branch, whose
folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
rerun, and close never merges, approves or rebases on GitHub. `sdlc.py checkout` (535) writes that
record too, on another machine: `proposed_entry()` reads it back from the `Close` commit close made,
and `adopt_proposal()` keeps it. Close holds `_main_lock()` from its merge to its `Close` commit,
reentrant within a thread and inherited by a handed-off close through `LOCK_HELD_ENV` until that
child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so and the parent lets its own
lock go; `fcntl` and `msvcrt` are imported only inside the functions that need them.
The measure step reads a factory run's files on the change's branch through
`sdlc.run_records` (`scripts/run_records.py`): the git reads are here (`_branch_files()`),
the parsing is the module's.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import re
import secrets
import shlex
import subprocess
import sys
import tempfile
import threading
from collections.abc import Callable, Iterator
from contextlib import ExitStack, contextmanager, suppress
from datetime import UTC, date, datetime, timedelta
from datetime import time as dtime
from functools import partial
from pathlib import Path

import frontmatter

sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


def _msvcrt_lock(fd: int) -> None:
    """Wait for byte 0 of the lock file, on Windows. `LK_LOCK` gives up after ten tries, so it
    can't be the wait: retry the non-blocking form until the holder lets go. Only a held lock
    (EACCES, or EDEADLOCK, 36, the C runtime's) is retried; any other failure raises, as a
    `flock` would, rather than hang."""
    import errno
    import msvcrt
    import time

    held = {errno.EACCES, getattr(errno, "EDEADLOCK", 36)}
    os.lseek(fd, 0, os.SEEK_SET)
    while True:
        try:
            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
            return
        except OSError as e:
            if e.errno not in held:
                raise
            time.sleep(0.05)


def _msvcrt_unlock(fd: int) -> None:
    import msvcrt

    os.lseek(fd, 0, os.SEEK_SET)
    msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)


def _flock_lock(fd: int) -> None:
    import fcntl

    fcntl.flock(fd, fcntl.LOCK_EX)


def _flock_unlock(fd: int) -> None:
    """Let go of the flock on `fd` here, never leaving it to the descriptor's close (317), as
    `factory.py`'s `_unlock()` does: a lock held past its use is the trap 309 hit."""
    import fcntl

    fcntl.flock(fd, fcntl.LOCK_UN)


# Each module is imported only where it exists: neither is at the top of the file.
_lock, _unlock = (_msvcrt_lock, _msvcrt_unlock) if os.name == "nt" else (_flock_lock, _flock_unlock)


def _lock_path(home: Path) -> Path:
    """The file `_main_lock()` locks: `sdlc.lock` in the git common dir, which every worktree
    shares and no tree or `git status` shows, or `.sdlc/lock` outside git. A file, since Windows
    won't open a directory to lock it. The common dir is `sdlc.git_common_dir()`'s, the one
    reader (413)."""
    common = sdlc.git_common_dir(home)
    return common / "sdlc.lock" if common else sdlc.main_root(home) / ".sdlc" / "lock"


# How deep each thread holds each lock file: only the outermost hold takes the OS lock, so a
# hold can nest (`_close_commit()` inside close's) and never waits on itself, while another thread
# or process still waits. A close handed off (`_handoff()`) tells its child the parent holds it,
# through `LOCK_HELD_ENV`, naming the lock file; the child takes none for that file until its
# `Close` commit is made, when, asked by `LOCK_RELEASE_ENV`, it stops counting the hold and says
# so (`_hand_back()`), and the parent lets its own OS lock go. A hold inherited is kept apart
# (`_inherited()`), so a process never asks a child to end a hold it didn't take itself.
_LOCK_DEPTH = threading.local()


LOCK_HELD_ENV = "SDLC_LOCK_HELD"
# Set beside `LOCK_HELD_ENV` by a parent that took the lock itself, to a token of its own: the
# child writes `RELEASE_LINE` and the token, one line on its stderr, once its `Close` commit is
# made, and the parent lets go when it reads it (451).
LOCK_RELEASE_ENV = "SDLC_LOCK_RELEASE"
RELEASE_LINE = "SDLC-LOCK-RELEASED "


def _lock_depth() -> dict[str, int]:
    held = getattr(_LOCK_DEPTH, "held", None)
    if held is None:
        held = _LOCK_DEPTH.held = {}
    return held


def _inherited() -> dict[str, str]:
    """This thread's holds `_inherit_lock()` recorded, each lock file with the token its parent
    asked to be told on (empty when it asked nothing): a hold this process never took itself."""
    kept = getattr(_LOCK_DEPTH, "inherited", None)
    if kept is None:
        kept = _LOCK_DEPTH.inherited = {}
    return kept


@contextmanager
def _main_lock(home: Path) -> Iterator[None]:
    """An exclusive lock on `_lock_path()`, which every worktree shares, held for the `with`
    block: what `claim()` takes a number under, `inbox-commit` the register, and `close` its
    span from its merge to its `Close` commit. Reentrant within a thread (`_lock_depth()`): a
    nested `with` counts, and the OS lock is taken once, by the outermost. The file stays after:
    removing it would let a waiter hold a lock on a name the next caller makes anew."""
    lock = _lock_path(home)
    depth, key = _lock_depth(), str(lock)
    if depth.get(key, 0):
        depth[key] += 1
        try:
            yield
        finally:
            depth[key] -= 1
        return
    lock.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        _lock(fd)
        depth[key] = 1
        try:
            yield
        finally:
            depth[key] = 0
            _unlock(fd)
    finally:
        os.close(fd)


def _inherit_lock(home: Path, held: str | None, release: str | None = None) -> bool:
    """The hold a parent process passed down: with `held` naming this repo's lock file (the
    value of `LOCK_HELD_ENV`, popped by the caller before any other process starts), every
    `_main_lock()` of this thread nests on it and takes no OS lock, since the parent holds it and
    waits on this process: a handed-off close is a process of its own. It stands until
    `_hand_back()` ends it, which it does only when `release` (the value of `LOCK_RELEASE_ENV`,
    popped beside it) names a token; with none, as an older parent passes it, it stands for the
    life of the process. Anything else is no hold. True when inherited."""
    key = str(_lock_path(home))
    if held != key:
        return False
    depth = _lock_depth()
    depth[key] = max(depth.get(key, 0), 1)
    _inherited()[key] = release or ""
    return True


def _hand_back(home: Path) -> None:
    """End the hold `_inherit_lock()` recorded for this repo's lock file, when its parent asked to
    be told: the depth goes to 0 first, so every later `_main_lock()` of this thread takes the OS
    lock, then one line, `RELEASE_LINE` and the parent's token, goes to stderr, on which the
    parent lets its own lock go (`_handoff()`). Called by close once its `Close` (or `Drop`)
    commit is made and its own hold closed. With no token, or a depth other than 1 (a hold of
    this thread's still open), it does nothing, and the parent's hold stands until this process
    ends. Once only: the token is taken out."""
    key = str(_lock_path(home))
    token = _inherited().get(key)
    if not token:
        return
    depth = _lock_depth()
    if depth.get(key) != 1:
        return
    depth[key] = 0
    del _inherited()[key]
    print(f"{RELEASE_LINE}{token}", file=sys.stderr, flush=True)


def _without_entry(lines: list[str], start: int) -> list[str]:
    """`lines` without the entry whose heading is line `start`, through the line before the next
    `## ` (or the end): no blank line left trailing the one before it when it was the last."""
    end = next((n for n in range(start + 1, len(lines)) if lines[n].startswith("## ")), len(lines))
    before, after = lines[:start], lines[end:]
    if not after:
        while before and not before[-1].strip():
            before.pop()
    return before + after


def register_plan(register: str, intent: str, held: dict) -> dict:
    """What close makes of the register text `register` for a change whose intent is `intent`,
    holding `held` (`held_entries()`): every seed its `idea:` names (by id or title, as ship
    matches them), every bug its `fixes:` names and every nit a `Retire` line names, removed, then
    each held entry appended, every other line byte for byte. Returns the new `text`, the refs
    retired (`retire`), the ids filed (`file`), what was already gone (`gone`), the held entries
    the register holds word for word already (`skipped`, a rerun's), and `refusals`: a held file
    that can't be read, a title naming two entries, a held id the register holds otherwise."""
    plan: dict = {"text": register, "retire": [], "file": [], "gone": [], "skipped": [],
                  "refusals": [f"{sdlc.ENTRIES}: {p}" for p in held["problems"]]}  # fmt: skip
    lines = register.splitlines(keepends=True)
    spans = sdlc._entry_spans(lines)
    starts: list[int] = []
    for idea in sdlc.intent_ideas(intent):
        found = [n for n, line in enumerate(lines)
                 if (h := sdlc._heading_entry(line.rstrip("\n")))
                 and sdlc.ref_matches(idea, h)]  # fmt: skip
        if len(found) > 1:
            plan["refusals"].append(
                f"the register has {len(found)} entries named {sdlc.entry_ref(idea)[1]!r}: retitle "
                "one, or name the seed by its id"
            )
        elif found:
            plan["retire"].append(idea)
            starts.append(found[0])
        else:
            plan["gone"].append(idea)
    by_id = [f for f in sdlc.frontmatter_list(intent, "fixes") or [] if sdlc.ENTRY_ID_RE.match(f)]
    by_id += [i for i, _ in held["retire"]]
    for i in dict.fromkeys(by_id):
        if i in spans:
            plan["retire"].append(i)
            starts.append(spans[i][0])
        else:
            plan["gone"].append(i)
    for start in sorted(set(starts), reverse=True):
        lines = _without_entry(lines, start)
    text = "".join(lines)
    left = sdlc._entry_spans(lines)
    for i in held["ids"]:
        chunk = held["chunks"].get(i, "")
        if i in left:
            s, e = left[i]
            if "".join(lines[s:e]).rstrip("\n") + "\n" == chunk:
                plan["skipped"].append(i)
            else:
                plan["refusals"].append(
                    f"{sdlc.ENTRIES} holds {i}, which the register holds with other text: give the "
                    "held entry a new id from `next-entry`"
                )
            continue
        text = text.rstrip("\n")
        text = f"{text}\n\n{chunk}" if text else chunk
        plan["file"].append(i)
    plan["text"] = text
    return plan


def _close_times(main: Path, trunk: str) -> dict[str, datetime]:
    """When each change's `Close` commit landed on the base branch, by the change's name."""
    log = sdlc._git(main, "log", "--first-parent", "--format=%cI%x00%s", trunk) or ""
    found = {}
    for line in log.splitlines():
        when, _, subject = line.partition("\x00")
        name = (
            subject[len(sdlc.CLOSE_PREFIX) :].strip()
            if subject.startswith(sdlc.CLOSE_PREFIX)
            else ""
        )
        if sdlc.DIR_RE.match(name):
            found[name] = datetime.fromisoformat(when)
    return found


def _branch_files(main: Path, branch: str, folder: str):
    """`show` and `listing` over the change's folder on its branch, as `run_records` takes
    them: `show(rel)` the file `<folder>/<rel>`, or None; `listing(rel)` every path under
    `<folder>/<rel>`, one a line, relative to the folder. Close's measure step is the only place
    those git reads run."""

    def show(rel: str) -> str | None:
        return sdlc._git(main, "show", f"{branch}:{folder}/{rel}")

    def listing(rel: str) -> str:
        listed = sdlc._git(main, "ls-tree", "-r", "--name-only", branch, f"{folder}/{rel}") or ""
        return "\n".join(path[len(folder) + 1 :] for path in listed.splitlines())

    return show, listing


def _factory_files(main: Path, branch: str) -> dict | None:
    """What the factory left in the change's commit, as counts (`run_records.run_counts()`):
    None for a change built by hand."""
    show, listing = _branch_files(main, branch, f"{sdlc.work_rel(main)}/{branch}")
    return sdlc.run_records.run_counts(show, listing)


def _change_diff(main: Path, branch: str) -> int | None:
    """Lines added to code and tests by the change, from `_change_base()` to the branch's tip.
    Files are named by `metrics.artifact`, as the edits were; the plugin's own state in `.sdlc/`
    (the counter `new` writes in the change's worktree) is nobody's code."""
    base = sdlc._change_base(main, branch)
    numstat = sdlc._git(main, "diff", "--numstat", "--no-renames", base, branch) if base else None
    if numstat is None:
        return None
    total = 0
    for row in numstat.splitlines():
        plus, _, rest = row.partition("\t")
        path = rest.partition("\t")[2]
        if path.startswith(".sdlc/"):
            continue
        if plus.isdigit() and sdlc.metrics.artifact(path, branch) in ("code", "test"):
            total += int(plus)
    return total


def _agent_sessions(main: Path, branch: str, folder: str) -> dict[str, str]:
    """The sessions the factory ran as its agents, by session id, from the change's
    `runs/<role>.sessions` on its branch (`run_records.session_roles()`). A transcript names
    no `--agent` role, so this is how measuring tells a builder's session from the person's."""
    return sdlc.run_records.session_roles(*_branch_files(main, branch, folder))


def _agent_models(main: Path, branch: str, folder: str) -> dict[str, str]:
    """The model each factory session ran on, by session id, from the change's `runs/costs.jsonl`
    on its branch (`run_records.session_models()`)."""
    return sdlc.run_records.session_models(_branch_files(main, branch, folder)[0])


def _lead_marks(
    main: Path, branch: str, folder: str, factory: bool, events: list[dict]
) -> tuple[datetime | None, datetime | None, datetime | None, list, str]:
    """`(first, ready, landing, intervals, source)` for `metrics.lead_time()`, from the first
    source that has them. A factory change: its committed run files (`runs`), its landing from
    the earliest `since`, else the tip's author date; else the factory sessions' runs in
    `events` (`transcripts`). A change built by hand: ready at ship's commit (the tip's author
    date, which a rebase keeps), no landing but close; its first event and turns from `events`
    (`transcripts`). Without either, `git`: no first, so no split."""
    authored = sdlc._git(main, "show", "-s", "--format=%aI", branch)
    tip = datetime.fromisoformat(authored) if authored else None
    landing = None
    if factory:
        records = sdlc.run_records
        times = sdlc._git(main, "show", f"{branch}:{folder}/{records.LAND_TIMES.as_posix()}")
        sinces = records.land_sinces(times or "")
        landing, ready = min(sinces) if sinces else tip, None
    else:
        ready = tip

    def before_landing(role: str, rows: list[tuple[datetime, datetime, str]]):
        done = [r for r in rows if r[2] == role and (landing is None or r[0] < landing)]
        return max(done)[1] if done else None

    if factory:
        costs = sdlc._git(main, "show", f"{branch}:{folder}/{sdlc.run_records.COSTS.as_posix()}")
        timed = sdlc.run_records.timed_rows(costs or "")
        source = "runs"
        if not timed:
            timed = [
                (e["ts"], e["ts"] + timedelta(milliseconds=e["ms"]), e["role"])
                for e in events
                if e["kind"] == "subagent"
            ]
            source = "transcripts"
        if timed:
            first = min(r[0] for r in timed)
            return first, before_landing("approver", timed), landing, [r[:2] for r in timed], source
        return None, None, landing, [], "git"
    if not events:
        return None, ready, None, [], "git"
    intervals = [
        (e["ts"] - timedelta(milliseconds=e["ms"]), e["ts"])
        if e["kind"] == "turn"
        else (e["ts"], e["ts"] + timedelta(milliseconds=e["ms"]))
        for e in events
        if e["kind"] in ("turn", "subagent")
    ]
    first = next((e["ts"] for e in events if e["kind"] != "runtime"), events[0]["ts"])
    return first, ready, None, intervals, "transcripts"


def _asked(events: list[dict]) -> list[tuple[datetime, datetime]]:
    """Each dialog naming the change, as the span its `answer` event waited for the person."""
    return [
        (e["ts"] - timedelta(seconds=e.get("waited") or 0), e["ts"])
        for e in events
        if e.get("kind") == "answer" and e.get("ts") is not None
    ]


def _late_spans(
    main: Path, text: str, waits: str, ready: datetime, end: datetime, trunk: str | None
) -> dict[str, list[tuple[datetime, datetime]]]:
    """The spans of `metrics.READY_LATE` (518 R6, R7), from records with times in them:
    `depends`, from `ready` to each `depends_on:` change's `Close` commit on the base branch
    (`_close_times()`, read only when there is one), or to `end` when that is earlier, nothing for
    an id with no `Close` commit or closed before `ready`, since at close such a change was
    dropped or never was; and `handed`, from the later of `ready` and the latest handback mark in
    `waits` at or before `end` (`run_records.handbacks()`), to `end`, left out with no such mark.
    `trunk` is the base branch, the config's when None."""
    depends = []
    ids = sdlc.depends_on(text)
    if ids:
        closes = _close_times(main, trunk or sdlc.load_config(main)[0]["git"]["base"])
        for ident in ids:
            at = next((t for n, t in closes.items() if sdlc.names_change(n, ident)), None)
            if at is not None and at > ready:
                depends.append((ready, min(at, end)))
    out: dict[str, list[tuple[datetime, datetime]]] = {"depends": depends}
    marks = [t for t in sdlc.run_records.handbacks(waits) if t <= end]
    if marks:
        out["handed"] = [(max(ready, max(marks)), end)]
    return out


def _ready_split(
    main: Path,
    branch: str,
    folder: str,
    events: list[dict],
    ready: datetime,
    end: datetime,
    closed: datetime,
    text: str = "",
    errors: list[str] | None = None,
    trunk: str | None = None,
) -> dict:
    """A factory change's `ready_wait`, `ready` to `end`, by cause (`metrics.ready_split()`, 308
    R3), each from its record: `checks`, `precheck`'s rows on the branch
    (`run_records.ready_waits()`); `asked`, each dialog naming the change, its `answer`
    event's wait; `train`, every train's span in the train log in the git common dir, one still
    under way open until `closed`; `pool` and `memory`, the branch's waits for the machine
    (`run_records.machine_spans()`, 359 R13); on the branch, `gate`, the hand gate's
    `Seconds:` (343 R7), and `slot`, its `Waited:`; and `depends` and `handed`, from the intent's
    `text` and the branch's handback marks (`_late_spans()`, 518). When reading those two raises,
    both are left out and why is added to `errors` (518 R8)."""
    records = sdlc.run_records

    def show(rel) -> str:
        return sdlc._git(main, "show", f"{branch}:{folder}/{rel.as_posix()}") or ""

    asked = _asked(events)
    where = sdlc._ledger_dir(main)
    log = where / records.TRAIN_LOG if where else None
    trains = log.read_text(encoding="utf-8", errors="replace") if log and log.is_file() else ""
    waits = show(records.READY_WAITS)
    timed = {
        "checks": records.ready_waits(waits).get("checks", []),
        "asked": asked,
        "train": records.train_spans(trains, closed),
        **records.machine_spans(records.machine_waits(show(records.MACHINE_WAITS))),
    }
    try:
        timed.update(_late_spans(main, text, waits, ready, end, trunk))
    except Exception as e:
        if errors is not None:
            errors.append(f"lead: {type(e).__name__}: {str(e)[:200]}")
    attempts = records.read_gate_attempts(show(records.HAND_GATE))
    slot = sum(a["waited"] or 0 for a in attempts)
    gate = sum(a["seconds"] or 0 for a in attempts)
    return sdlc.metrics.ready_split(ready, end, timed, slot, gate)


def _idle_split(
    main: Path,
    branch: str,
    folder: str,
    events: list[dict],
    first: datetime,
    ready: datetime,
    intervals: list,
) -> dict:
    """A factory change's `idle`, `first` to `ready` less the agents' `intervals`, by cause
    (`metrics.idle_split()`, 343 R4), each from its record: `decide`, `gate` and `slot`, and the
    machine's `pool` and `memory` (359 R13), from its branch (`run_records.idle_waits()`), and
    `asked`, each dialog naming the change, as `_ready_split()` reads it."""
    waits = sdlc.run_records.idle_waits(*_branch_files(main, branch, folder), ready)
    timed = {"decide": waits["decide"], "asked": _asked(events), "pool": waits["pool"],
             "memory": waits["memory"]}  # fmt: skip
    return sdlc.metrics.idle_split(first, ready, intervals, timed, waits["gate"], waits["slot"])


def _lead_line(
    main: Path,
    branch: str,
    folder: str,
    text: str,
    factory: bool,
    events: list[dict],
    errors: list[str] | None = None,
    trunk: str | None = None,
) -> tuple[str | None, str | None]:
    """The `Sdlc-Lead` line for a landing change, or None and the word `Sdlc-Coverage` gains
    instead (`lead=none`, `lead=bad-opened`, `lead=failed`), or the line and `idle_split=failed`
    when only its idle split failed (343 R6), which drops the `idle_*` fields alone; or the line
    without `wait_depends` and `wait_handed` when only reading those failed (518 R8), which adds
    no coverage word. `trunk` is the base branch whose `Close` commits `depends` reads. Never
    raises: what made it fail is added to `errors`, as `lead: <type>: <message>`, so a programming
    error is seen in close's report rather than hidden behind `lead=failed`. That message is the
    exception's raw text, for the person running close: it must never become a trailer, which
    holds numbers and names only."""
    if sdlc.frontmatter_list(text, "opened") is None:
        return None, "lead=none"
    opened = sdlc.opened_at(text)
    if opened is None:
        return None, "lead=bad-opened"
    try:
        first, ready, landing, intervals, source = _lead_marks(
            main, branch, folder, factory, events
        )
        closed = datetime.now(UTC)
        parts = sdlc.metrics.lead_time(opened, closed, first, ready, landing, intervals)
        if not parts:
            return None, "lead=bad-opened"
        split = None
        if factory and events and ready is not None and "ready_wait" in parts:
            split = _ready_split(main, branch, folder, events, ready, landing or closed, closed,
                                 text, errors, trunk)  # fmt: skip
        # 343 R4: `idle` by cause, only from the run's own times, with events for the person's.
        idle, word = None, None
        if factory and events and source == "runs" and "idle" in parts:
            try:
                # `lead_time()` starts the clock at `opened` when the first run began before it.
                start = max(first, opened)
                idle = _idle_split(main, branch, folder, events, start, ready, intervals)
            except Exception as e:
                if errors is not None:
                    errors.append(f"lead: {type(e).__name__}: {str(e)[:200]}")
                word = "idle_split=failed"
        return sdlc.metrics.lead_trailer(parts, source, split, idle), word
    except Exception as e:
        if errors is not None:
            errors.append(f"lead: {type(e).__name__}: {str(e)[:200]}")
        return None, "lead=failed"


def _day_start(created: date | None, now: datetime) -> datetime:
    """When a change's `created:` day began, for its elapsed time: midnight in this machine's
    timezone, since `created:` is the local day `new` stamped (`date.today()`), never after `now`
    (east of UTC, UTC midnight of that day can still lie ahead), and `now` when there is no day.
    A day the platform can't place falls back to UTC midnight."""
    if not created:
        return now
    try:
        start = datetime.combine(created, dtime()).astimezone()
    except (OverflowError, OSError, ValueError):
        start = datetime.combine(created, dtime(), UTC)
    return min(start, now)


def _spec_trailer(
    main: Path, branch: str, folder: str, text: str, tier: int, summary: dict
) -> str | None:
    """The `Sdlc-Spec` line of a Tier 2 change that isn't dropped (240), from its branch alone
    (`_branch_files()`), so a change measured from history gets it too; None for any other. A
    failure drops only this line, and `Sdlc-Coverage` gains ` spec=failed`. A spec written by
    hand gets its drift from `sdlc.with_hand_spec()` (307)."""
    if tier != 2 or sdlc.frontmatter_list(text, "stage") == ["dropped"]:
        return None
    try:
        show, listing = _branch_files(main, branch, folder)
        counts = sdlc.run_records.spec_counts(show, listing)
        # A spec written by hand: drift against the blob `mark-spec` recorded (307 R8, D1).
        counts = sdlc.with_hand_spec(counts, main, branch, folder)
        return sdlc.metrics.spec_line(show("spec.md"), counts, tier)
    except Exception:
        summary["coverage"] += " spec=failed"
        return None


def _use_lines(main: Path, branch: str, folder: str, way: str, summary: dict) -> list[str]:
    """A factory change's `Sdlc-Use` lines (360 R12), from its branch's `MACHINE_USE` summed by
    step (`run_records.use_by_step()`, `metrics.use_trailers()`): none with no rows, for a
    change built by hand (`way` not `factory`) or for a dropped one. A failure drops only these
    lines, and `Sdlc-Coverage` gains ` use=failed`."""
    intent = sdlc._git(main, "show", f"{branch}:{folder}/intent.md") or ""
    if way != "factory" or sdlc.frontmatter_list(intent, "stage") == ["dropped"]:
        return []
    records = sdlc.run_records
    try:
        rel = f"{folder}/{records.MACHINE_USE.as_posix()}"
        rows = records.machine_use(sdlc._git(main, "show", f"{branch}:{rel}") or "")
        return sdlc.metrics.use_trailers(records.use_by_step(rows))
    except Exception:
        summary["coverage"] += " use=failed"
        return []


def _physical_memory() -> int | None:
    """The machine's physical memory in bytes, or None: `GlobalMemoryStatusEx` on Windows, its
    `ctypes` imported here alone, else `sysconf`'s page size times its physical pages, which
    macOS and Linux both give. Never a subprocess."""
    if sys.platform == "win32":
        import ctypes  # Windows' alone

        class Status(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                        ("ullTotalPhys", ctypes.c_ulonglong),
                        ("ullAvailPhys", ctypes.c_ulonglong),
                        ("ullTotalPageFile", ctypes.c_ulonglong),
                        ("ullAvailPageFile", ctypes.c_ulonglong),
                        ("ullTotalVirtual", ctypes.c_ulonglong),
                        ("ullAvailVirtual", ctypes.c_ulonglong),
                        ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]  # fmt: skip

        status = Status()
        status.dwLength = ctypes.sizeof(Status)
        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
            return None
        return int(status.ullTotalPhys) or None
    page, pages = os.sysconf("SC_PAGE_SIZE"), os.sysconf("SC_PHYS_PAGES")
    return page * pages if page and pages and page > 0 and pages > 0 else None


def machine_facts() -> dict:
    """The machine close runs on, for `Sdlc-Machine` (372 R5): `cores`, its logical cores
    (`cpu_count()`, never `usable_cores()`, which a process's affinity changes), `mem_gb`, its
    whole GiB of physical memory, and `arch`, `metrics.arch_word()` of `platform.machine()`. Each
    fact that can't be read is None, on its own: never an exception, never a subprocess, and
    never a host name, user or path."""
    out: dict = {"cores": None, "mem_gb": None, "arch": None}
    try:
        cores = os.cpu_count()
        out["cores"] = cores if isinstance(cores, int) and cores > 0 else None
    except Exception:
        pass
    try:
        total = _physical_memory()
        out["mem_gb"] = total // (1 << 30) if total else None
    except Exception:
        pass
    with suppress(Exception):
        out["arch"] = sdlc.metrics.arch_word(platform.machine())
    return out


def _machine_line(main: Path, branch: str, folder: str, summary: dict) -> list[str]:
    """The `Sdlc-Machine` line of a change that isn't dropped (372 R6), built by the factory or by
    hand: the machine close runs on (`machine_facts()`), which stands for the change's,
    since every timed record close reads counts only while this clone's ledger vouches for it
    (372 D1). Reading it never fails close or changes another line (R7): a partial reading
    writes what it has and `Sdlc-Coverage` gains ` machine=partial`, none read writes no line
    and ` machine=none`, and an exception no line and ` machine=failed`."""
    try:
        intent = sdlc._git(main, "show", f"{branch}:{folder}/intent.md") or ""
        if sdlc.frontmatter_list(intent, "stage") == ["dropped"]:
            return []
        facts = machine_facts()
        line = sdlc.metrics.machine_trailer(facts)
    except Exception:
        summary["coverage"] += " machine=failed"
        return []
    if line is None:
        summary["coverage"] += " machine=none"
        return []
    if any(facts.get(k) is None for k in ("cores", "mem_gb", "arch")):
        summary["coverage"] += " machine=partial"
    return [line]


def _last_lines(main: Path, branch: str, folder: str, way: str, summary: dict) -> list[str]:
    """The lines measuring writes last: `Sdlc-Use` (`_use_lines()`), then `Sdlc-Machine`
    (`_machine_line()`), the last of all, so no line before it moves (372 R6)."""
    return _use_lines(main, branch, folder, way, summary) + _machine_line(
        main, branch, folder, summary
    )


def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]:
    """What a change cost, as a summary and its `Sdlc-*` trailer lines: from this repo's
    transcripts when `metrics.transcripts` allows and they hold the change, else what history gives
    (elapsed since `created`, the way of running), saying why. Never raises: measuring must never
    stop a change landing. The summary's `errors` hold raw exception text for the person running
    close (`_lead_line()`), shown in its report and never turned into a trailer line."""
    settings = cfg["metrics"]
    folder = f"{sdlc.work_rel(main)}/{branch}"
    text = sdlc._git(main, "show", f"{branch}:{folder}/intent.md") or ""
    decision = sdlc.run_records.DECISION_FILE
    decided = sdlc._git(main, "cat-file", "-e", f"{branch}:{folder}/{decision}")
    way = "factory" if decided is not None else "manual"
    try:
        post = frontmatter.loads(text)
        tier = int(post.get("tier") or 2)
        created = date.fromisoformat(str(post.get("created")))
    except Exception:
        tier, created = 2, None
    # Who passed the gate of a change `/sdlc-factory:land` landed: `person`, `auto` when the
    # batch had no risk signal, or `autopilot` (216), written on the change's own commit, the
    # branch's tip.
    tip = (
        sdlc.metrics.parse_trailers(sdlc._git(main, "show", "-s", "--format=%B", branch) or "")
        or {}
    )
    landed = (tip.get("landed") or {}).get("by") if isinstance(tip.get("landed"), dict) else None
    landed = landed if landed in ("auto", "person", "autopilot") else None

    def finish(summary: dict, events: list[dict]) -> tuple[dict, list[str]]:
        # Rework within the change, on lines of its own. A failure here drops only those lines.
        try:
            factory = _factory_files(main, branch)
            done = sdlc.metrics.rework(events, summary, factory, _change_diff(main, branch), tier)
            review = sdlc._git(main, "show", f"{branch}:{folder}/{sdlc.FINDINGS}")
            fixed = sum(
                e["disposition"] == "fixed" for e in sdlc._findings_from_text(review or "")[0]
            )
            first_time = sdlc.metrics.happy(events, summary, factory, tier, done, fixed, landed)
            extra = sdlc.metrics.in_change_trailers(
                done, first_time, sdlc.metrics.spike(events, summary)
            )
        except Exception:
            summary["coverage"] += " rework=failed"
            extra = []
        # What changed after the landed change's last review, carried from its tip to the totals.
        sdlc.metrics.landed_unreviewed(summary, tip)
        # Lead time, only for a change that lands: a dropped one never did.
        lead = None
        if sdlc.frontmatter_list(text, "stage") != ["dropped"]:
            lead, missing = _lead_line(main, branch, folder, text, way == "factory", events,
                                       errors := [], cfg["git"]["base"])  # fmt: skip
            if missing:
                summary["coverage"] += f" {missing}"
            if errors:
                summary["errors"] = errors
        # What ran underneath: Claude Code's versions and the models, from the events and the
        # factory roles' rows, and this plugin's version. A failure drops only this line.
        try:
            models = _agent_models(main, branch, folder).values()
            ran = sdlc.metrics.runtime_trailer(events, list(models), sdlc.plugin_version())
        except Exception:
            summary["coverage"] += " runtime=failed"
            ran = None
        spec = _spec_trailer(main, branch, folder, text, tier, summary)
        tail = [x for x in (lead, ran, spec) if x] + _last_lines(main, branch, folder, way, summary)
        return summary, sdlc.metrics.trailers(summary) + extra + tail

    def from_history(reason: str) -> tuple[dict, list[str]]:
        now = datetime.now(UTC)
        start = _day_start(created, now)
        summary = sdlc.metrics.history_summary(
            (now - start).total_seconds(), way, tier, settings, reason
        )
        return finish(summary, [])

    if not settings["transcripts"]:
        return from_history("metrics.transcripts is off")
    try:
        dirs = sdlc._project_dirs(main)
        files = sum(1 for d in dirs for _ in d.glob("*.jsonl"))
        if not files:
            return from_history("no transcripts for this repo")
        roles = _agent_sessions(main, branch, folder)
        models = _agent_models(main, branch, folder)
        events = sdlc.metrics.read_events(
            dirs, branch, branch, cfg["commands"]["check"], roles, models
        )
        if not events:
            return from_history("no transcripts for this change")
        closes = _close_times(main, cfg["git"]["base"])
        dep_closes = {}
        for ident in sdlc.depends_on(text):
            name = next((n for n in closes if sdlc.names_change(n, ident)), ident)
            dep_closes[name] = closes.get(name)
        summary = sdlc.metrics.summarize(events, dep_closes, settings, way, tier, landed)
        summary["coverage"] = f"transcripts={files} {summary['coverage']}"
        summary["by_hand"] = sdlc.metrics.by_hand(events)  # Stages run by hand, `Sdlc-ByHand`.
        return finish(summary, events)
    except Exception as e:
        return from_history(f"capture failed: {type(e).__name__}")


def fix_trailers(main: Path, branch: str) -> list[str]:
    """An `Sdlc-Fixes:` line for each bug the change's intent names on `fixes:`, with its
    severity, reported date and introducing change as the register held them in the newest commit
    on the branch that still had the entry; `unknown` where none did. Never raises on a git or
    read failure: a fix that can't be described is still recorded. A coding error raises."""
    try:
        rel = sdlc.work_rel(main)
        intent = sdlc._git(main, "show", f"{branch}:{rel}/{branch}/intent.md") or ""
        fixes = sdlc.frontmatter_list(intent, "fixes") or []
        found: dict[str, dict] = {}
        paths = [f"{rel}/{sdlc.INBOX}", f"{rel}/{sdlc.OLD_INBOX}"]
        shas = (sdlc._git(main, "log", "--format=%H", branch, "--", *paths) or "").split()
        for sha in shas:
            if all(f in found for f in fixes):
                break
            for rel in paths:
                for e in sdlc.parse_entries(sdlc._git(main, "show", f"{sha}:{rel}") or ""):
                    if e["id"] in fixes and e["id"] not in found:
                        found[e["id"]] = e
        lines = []
        for f in fixes:
            e = found.get(f)
            fields = e["fields"] if e else {}
            severity = (fields.get("Severity") or "unknown").replace(" ", "-")
            introduced = (fields.get("Introduced by") or "unknown").strip()
            reported = e["date"] if e else "unknown"
            # The register loses the entry with the fix, so retro reads its paths here.
            paths = ",".join(
                p.strip().strip("`").replace(" ", "")
                for p in (fields.get("Paths") or "").split(",")
                if p.strip()
            )
            lines.append(
                f"Sdlc-Fixes: {f} severity={severity} reported={reported} "
                f"introduced_by={introduced} paths={paths or 'unknown'}"
            )
        return lines
    except (OSError, ValueError):
        return []


def origin_trailer(main: Path, branch: str) -> list[str]:
    """An `Sdlc-Origin:` line for where the change's finding came from, its intent's `origin:`
    on the branch; none for no line or a word outside `ORIGINS`, never one guessed. Never raises
    on a git or read failure: an origin that can't be read is unknown. A coding error raises."""
    try:
        rel = sdlc.work_rel(main)
        intent = sdlc._git(main, "show", f"{branch}:{rel}/{branch}/intent.md") or ""
        origin = sdlc.frontmatter_list(intent, "origin") or []
        if len(origin) == 1 and origin[0] in sdlc.ORIGINS:
            return [f"Sdlc-Origin: {origin[0]}"]
        return []
    except (OSError, ValueError):
        return []


def _drop_commit(main: Path, branch: str, trunk: str) -> str | None:
    """The `Drop <branch>` commit on the base's first-parent line whose second parent is the
    branch's tip: a rerun's sign that `record` is done. None when there is none."""
    tip = sdlc._git(main, "rev-parse", branch)
    log = sdlc._git(main, "log", "--first-parent", "--format=%H%x00%P%x00%s", trunk) or ""
    for line in log.splitlines():
        sha, parents, subject = (line.split("\x00") + ["", ""])[:3]
        if subject == f"{sdlc.DROP_PREFIX}{branch}" and parents.split()[1:2] == [tip]:
            return sha
    return None


def _drop_record(
    main: Path,
    branch: str,
    sha: str,
    where: str | None,
    reached: str,
    reason: str,
    trailers: list[str] | None = None,
) -> str | None:
    """Record a dropped change on main: `Drop <branch>`, a merge that keeps main's tree, so the
    branch's commits stay reachable and `branch -d` can delete it. Only the state `new` wrote
    comes along: the higher counter, so the number stays spent. `measure`'s trailers end the
    message, as on a `Close` commit. Returns why it failed, or None once the commit is made; a
    failure aborts the merge and leaves main as it was."""
    steps = [["merge", "-q", "-s", "ours", "--no-ff", "--no-commit", branch]]
    shown = sdlc._git(main, "show", f"{branch}:.sdlc/{sdlc.LAST_ID}") or ""
    theirs = int(shown) if shown.isdigit() else None
    if theirs is not None and theirs > (sdlc.read_last_id(main) or 0):
        steps.append(["write", sdlc.LAST_ID, f"{theirs:03d}\n"])
    note = f"Dropped at {reached}; its artifacts are in {sha}" + (
        f", and archived to {where}." if where else "."
    )
    message = ["-m", f"{sdlc.DROP_PREFIX}{branch}", "-m", reason, "-m", note]
    if trailers:
        message += ["-m", "\n".join(trailers)]
    steps.append(["commit", "-q", *message])
    for args in steps:
        if args[0] == "write":
            sdlc._write_state(main, args[1], args[2])
            args = ["add", "--", f".sdlc/{args[1]}"]
        err = sdlc._git_err(main, *args)
        if err:
            sdlc._git(main, "merge", "--abort")
            return f"git {args[0]} failed: {err}"
    return None


def _branch_register_plan(main: Path, branch: str, register: str) -> dict:
    """`register_plan()` for the shipped change on `branch`, against the register text
    `register`: its intent and its `entries.md` as the change's own commit holds them, so what
    lands is what was shipped, never a worktree's later edit."""
    rel = f"{sdlc.work_rel(main)}/{branch}"
    intent = sdlc._git(main, "show", f"{branch}:{rel}/intent.md") or ""
    held = sdlc._git(main, "show", f"{branch}:{rel}/{sdlc.ENTRIES}")
    return register_plan(register, intent, sdlc.held_entries(held or ""))


def _close_message(
    branch: str, said: str, closes: str | None, trailers: list[str] | None
) -> list[str]:
    """A `Close` commit's message as `-m` arguments, one a paragraph: the subject every reader of
    the base branch's line looks for, where the artifacts are (`said`) with `closes` under it, and
    the trailers last, where git reads them. The one shape, whichever way the change lands."""
    return [
        "-m", f"Close {branch}",
        "-m", said + (f"\n{closes}" if closes else ""),
        *(["-m", "\n".join(trailers)] if trailers else []),
    ]  # fmt: skip


def _close_commit(
    main: Path,
    branch: str,
    sha: str,
    where: str | None,
    trailers: list[str] | None = None,
    closes: str | None = None,
    left: dict | None = None,
) -> str | None:
    """Remove the change's folder from `main` in a commit of its own, with the change's register
    edits (`_branch_register_plan()`): why not, or None. Under `_main_lock()`, which
    `inbox-commit` takes, the register committed is the plan run on `HEAD`'s committed copy,
    staged as a blob, never `git add` of the file, so an edit another session made to the working
    copy and hasn't committed yet never rides in a `Close` commit (243). The working copy gets
    close's edits beside that one, for the other session's `inbox-commit` to file alone; when the
    plan refuses on it, or it changed while close read it, it is left as it was, and `left` (the
    report) says why under `register_left`. A folder `main` no longer tracks was removed by an
    earlier run, register and all, which is done, so a rerun writes no second set of trailers or
    entries. `trailers` end the message, where git reads them as trailers; `closes`, the
    tracker's line for closing its issue on the push, ends the paragraph before."""
    folder = f"{sdlc.work_rel(main)}/{branch}"
    if not sdlc._git(main, "ls-files", folder):
        return None
    said = f"Its artifacts are in {sha}" + (f", and archived to {where}." if where else ".")
    register = sdlc.register_path(sdlc.work_dir(main))
    reg = f"{sdlc.work_rel(main)}/{register.name}"

    def git(*args: str, data: bytes | None = None) -> subprocess.CompletedProcess:
        # Bytes in and out where a blob is read or written, so no newline is translated.
        return subprocess.run(["git", "-C", str(main), *args], input=data, capture_output=True,
                              env=sdlc.git_env())  # fmt: skip

    def read() -> str | None:
        return register.read_text(encoding="utf-8") if register.is_file() else None

    with _main_lock(main):
        shown = git("show", f"HEAD:{reg}")
        head = shown.stdout.decode("utf-8") if shown.returncode == 0 else ""
        plan = _branch_register_plan(main, branch, head)
        if plan["refusals"]:
            return "; ".join(plan["refusals"])
        work = read()
        if work == head or (work is None and shown.returncode != 0):
            text, why = plan["text"], None
        else:
            other = _branch_register_plan(main, branch, work or "")
            text, why = other["text"], None
            if other["refusals"]:
                why = "; ".join(other["refusals"])
            elif read() != work:
                why = "it changed while close read it"
        wrote = why is None and text != (work or "")
        if wrote:
            register.parent.mkdir(parents=True, exist_ok=True)
            register.write_text(text, encoding="utf-8", newline="\n")
        elif why is not None and left is not None:
            left["register_left"] = (
                f"{reg} has uncommitted edits close left as they were ({why}); its `Close` "
                "commit holds close's edits on the committed register"
            )
        # Staged whenever there is a register, even unchanged, so the index holds close's text
        # and nothing another session may have staged meanwhile.
        staged = shown.returncode == 0 or plan["text"] != ""

        def undo(step: str, err: bytes | str) -> str:
            # Put the folder, the index and the working register back as close found them, or
            # the rerun that finishes this would find main dirty, and the other session's edit
            # would be lost.
            sdlc._git(main, "reset", "-q", "HEAD", "--", folder, *([reg] if staged else []))
            sdlc._git(main, "checkout", "-q", "--", folder)
            if wrote and work is None:
                register.unlink(missing_ok=True)
            elif wrote:
                register.write_text(work, encoding="utf-8", newline="\n")
            why = err.decode("utf-8", "replace") if isinstance(err, bytes) else err
            return f"git {step} failed: {why.strip()}"

        steps: list[list[str]] = []
        if staged:
            made = git("hash-object", "-w", "--stdin", "--path", reg,
                       data=plan["text"].encode("utf-8"))  # fmt: skip
            blob = made.stdout.decode("utf-8").strip()
            if made.returncode or not blob:
                return undo("hash-object", made.stderr or made.stdout)
            steps.append(["update-index", "--add", "--cacheinfo", f"100644,{blob},{reg}"])
        steps += [
            ["rm", "-r", "-q", folder],
            ["commit", "-q", *_close_message(branch, said, closes, trailers)],
        ]  # fmt: skip
        for args in steps:
            made = subprocess.run(["git", "-C", str(main), *args], capture_output=True,
                                  encoding="utf-8", env=sdlc.git_env())  # fmt: skip
            if made.returncode != 0:
                return undo(args[0], made.stderr.strip() or made.stdout.strip())
    return None


# Set on a close that another close handed off to: `home` once it runs main's script, `merged` once
# it runs the code its own merge brought. Read only here, so a handoff never loops.
HANDOFF_ENV = "SDLC_CLOSE_RAN"


RAN = {"home": "main's code", "merged": "merged code"}


def _handoff(main: Path, argv: list[str], ran: str, report: dict, release=None) -> int:
    """Run this close again with the main checkout's `scripts/sdlc.py`, as the skills run it, and
    give its report and exit code as this one's. A close is safe to rerun at any step, so the
    second one finds what this one did and carries on. If it prints no report (it didn't start),
    say so in `report` and stop: never carry on with the code this process loaded.

    Holding `_main_lock()` (after the merge, `_run_close_steps()`), it tells the child so in
    `LOCK_HELD_ENV`, and the child takes none of its own, or the two would deadlock on the one
    file. With `release` given (what lets this hold go), and the hold this thread's own OS lock at
    depth 1, never one it inherited or nests in, it asks the child to say when its `Close` commit
    is made (`LOCK_RELEASE_ENV`, a fresh token), reads the child's stderr as it comes, and calls
    `release` once on the first line that is exactly `RELEASE_LINE` and that token: from then the
    lock is free while the child finishes. A child that never says so holds it until it exits, as
    before. Any exception while it waits, an interrupt included, kills the child and waits for
    it before going on, so no child runs on under a hold no process holds."""
    script = main / "scripts" / "sdlc.py"
    lock = str(_lock_path(main))
    depth = _lock_depth().get(lock, 0)
    passed = {LOCK_HELD_ENV: lock} if depth else {}
    token = None
    if release is not None and depth == 1 and lock not in _inherited():
        token = secrets.token_hex(8)
        passed[LOCK_RELEASE_ENV] = token
    child = subprocess.Popen(
        [*sdlc._script_cmd(), str(script), "close", *argv],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        encoding="utf-8",
        # Read as it comes: a byte that isn't UTF-8 must never stop the wait, killing the child.
        errors="replace",
        env={**sdlc.host_env(), HANDOFF_ENV: ran, **passed},
    )
    printed: list[str] = []
    reader = threading.Thread(target=lambda: printed.append(child.stdout.read()), daemon=True)
    said: list[str] = []
    released = False
    try:
        reader.start()
        # On the thread that holds the lock, so `release` lets it go where it was taken. The
        # line is never the child's last word: a child that fails after it says why before it.
        for line in child.stderr:
            if token and line == f"{RELEASE_LINE}{token}\n":
                if not released:
                    released = True
                    release()
                continue
            if line.strip():
                said.append(line)
        reader.join()
        code = child.wait()
    except BaseException:
        child.kill()
        child.wait()
        raise
    finally:
        child.stderr.close()
    child.stdout.close()
    try:
        out = json.loads("".join(printed))
    except ValueError:
        out = None
    if isinstance(out, dict):
        out.setdefault("ran", RAN[ran])  # the innermost close says what ran it
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return code
    why = said[-1].strip() if said else f"exited {code}"
    if ran == "home":
        report["refusals"].append(f"main's sdlc.py didn't run: {why}")
    else:
        number = str(report.get("change") or "").split("-")[0]
        report["refusals"].append(
            f"merged code didn't run: {why}; main is merged, rerun /sdlc:close {number}"
        )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 1


CLEANUP_TIMEOUT = 600  # seconds for the host's cleanup; a hung one is reported, never waited out


def _cleanup_plan(cfg: dict | None, fallback: dict, number: str) -> dict | None:
    """What close's last step runs: `close_cleanup` with `{id}` filled and a leading `!` (the
    prompt's prefix, which `sh` reads as negation) dropped, and whether it `runs`, from `cfg`, the
    base branch's config from before the merge. With that unreadable (None), the command comes
    from `fallback` and nothing runs: it is handed over. None when no cleanup is set."""
    command = (cfg or fallback)["commands"]["close_cleanup"]
    if not command:
        return None
    plan = {"command": re.sub(r"^!\s*", "", command.replace("{id}", number)), "runs": False}
    if cfg is None:
        plan["because"] = "the base branch's config from before the merge can't be read"
    else:
        plan["runs"] = bool(cfg["commands"]["close_cleanup_runs"])
    return plan


DEPLOY_TIMEOUT = 1800  # seconds for the host's deploy; a hung one is stopped, never run again
DEPLOY_LINE = 300  # characters of a stopped deploy's last line, and of each tail line, kept
DEPLOY_TAIL = 20  # non-empty lines of each stream a stopped deploy's record keeps (463 R4)


def _tail(text: str) -> list[str]:
    """`text`'s last `DEPLOY_TAIL` non-empty lines, in order, each rstripped and cut to
    `DEPLOY_LINE`."""
    lines = [ln.rstrip() for ln in text.splitlines() if ln.strip()]
    return [ln[:DEPLOY_LINE] for ln in lines[-DEPLOY_TAIL:]]


def _stopped(code: int | None, stdout: str, stderr: str, handover=()) -> dict:
    """What a deploy's run was (488 R2), pure, its outcome by its exit alone: `done` on exit 0;
    else `stopped` with its `exit`, `line`, the last non-empty line of stderr, else of stdout (`no
    output` with neither), cut to `DEPLOY_LINE`, and `tail`, each stream's last lines kept apart
    (`_tail()`); `waiting` with the same fields on an exit `handover` lists (516 R2), the one
    outcome that reads its output, for `person_command` (`_person_command()`). Done carries
    nothing."""
    if code == 0:
        return {"state": "done"}
    said = [ln.strip() for ln in stderr.splitlines() if ln.strip()]
    said = said or [ln.strip() for ln in stdout.splitlines() if ln.strip()]
    out = {
        "state": "stopped",
        "exit": code,
        "line": (said[-1] if said else "no output")[:DEPLOY_LINE],
        "tail": {"stdout": _tail(stdout), "stderr": _tail(stderr)},
    }
    if code is not None and code in handover:
        out["state"] = "waiting"
        if command := _person_command(out["tail"]):
            out["person_command"] = command
    return out


def _person_command(tail: dict) -> str | None:
    """The person's step a handover printed (516 R3): from the kept tail alone, the newest line of
    stdout, then of stderr, that parses as a JSON object whose `command` is a non-empty string,
    stripped; no other key is read. Shown as text, never run."""
    for stream in ("stdout", "stderr"):
        for line in reversed(tail[stream]):
            try:
                said = json.loads(line)
            except ValueError:
                continue
            command = said.get("command") if isinstance(said, dict) else None
            if isinstance(command, str) and command.strip():
                return command.strip()
    return None


def _deploy_plan(cfg: dict | None, fallback: dict, number: str) -> dict | None:
    """What close's deploy runs: `land_deploy` with `{id}` filled and a leading `!` dropped, as
    `_cleanup_plan()` does, from `cfg`, the base branch's config from before the merge. With that
    unreadable (None), the command comes from `fallback` with `because`: it isn't run, and is
    stopped with that why (488 R4). Its `handover` exits come from `cfg` alone, so a change never
    sets its own (516 R5), and only when it lists any. None when no deploy is set."""
    command = (cfg or fallback)["commands"]["land_deploy"]
    if not command:
        return None
    plan = {"command": re.sub(r"^!\s*", "", command.replace("{id}", number))}
    if cfg is None:
        plan["because"] = "the base branch's config from before the merge can't be read"
    elif handover := cfg["commands"].get("land_deploy_handover"):
        plan["handover"] = list(handover)
    return plan


def _open_deploys(c: _Close) -> list[str]:
    """Close's refusals for another change's open deploy (448 R9, 488 R11): one for each entry in
    the deploy record that isn't this change's, in every state `DEPLOY_LIFECYCLE`'s `closes`
    leaves out (523), a running one included."""
    records, refusals = sdlc.run_records, []
    for name, entry in sorted(sdlc.deploy_record(c.main).items()):
        if name == c.branch:
            continue
        running = _running(c, name, entry)
        if records.deploy_state(entry, running) not in records.DEPLOY_LIFECYCLE["closes"]:
            line = sdlc.deploy_line(name, entry, running=running)
            refusals.append(f"{line}; no other change closes until then")
    return refusals


def _running(c: _Close, name: str, entry: dict) -> bool:
    """Whether another change's `deploying` entry is running now, its lock tried read-only."""
    return entry.get("state") == "deploying" and sdlc.deploy_running(c.main, name)


def _carries_others(main: Path, branch: str, trunk: str) -> list[str]:
    """The other changes whose folders a commit in `<trunk>..<branch>` adds or changes: a branch
    stacked on another change's commit by a landing train that didn't finish."""
    names = sdlc._git(main, "log", "--format=", "--name-only", f"{trunk}..{branch}") or ""
    prefix = sdlc.work_rel(main) + "/"
    found = set()
    for line in names.splitlines():
        if not line.startswith(prefix):
            continue
        head = line[len(prefix) :].split("/", 1)[0]
        if head != branch and sdlc.DIR_RE.match(head):
            found.add(head)
    return sorted(found)


class _Close:
    """What close's steps share, in place of the locals one long function held: the change and
    its settings, the refs and plans the preview works out, and the report every step writes
    into. Each `_step_*` takes it and returns an error, or None. A plain class, not a dataclass:
    this file is loaded by path and never registered in `sys.modules`, where `dataclass` looks
    up a class's module."""

    def __init__(
        self,
        main: Path,
        report: dict,
        check_only: bool,
        cfg: dict,
        own_repo: bool,
        unavailable: str | None,
    ) -> None:
        self.main, self.report, self.check_only, self.cfg = main, report, check_only, cfg
        self.own_repo = own_repo  # the plugin's own repo, where close hands off
        self.unavailable = unavailable  # why there is no archive, or None
        self.tree: Path | None = None
        self.branch = ""  # empty while no one change is found
        self.folder: Path | None = None
        self.kind: str | None = None
        self.trunk = ""
        self.landed = False
        self.sha = "?"
        self.start = ""  # the start ref, `BASE_REF` + the branch
        self.plan: dict = {}  # the push plan
        self.wipe: dict | None = None  # the cleanup plan
        self.deploy: dict | None = None  # the deploy plan (448)
        self.unrecorded: str | None = None  # why its `deploying` entry couldn't be written
        self.deploy_fd: int | None = None  # its deploy lock's descriptor, while held (488 R5)
        self.unheld = False  # its deploy lock couldn't be taken at its `Close` commit
        self.kept: dict = {}  # a drop's `reached` and `reason`
        self.captured: list[str] = []  # the measure step's trailers
        # Landing through a pull request (527), each set by that way's own steps.
        self.entry: dict | None = None  # the change's entry in `sdlc.PROPOSALS`
        self.tidy = False  # `--unrecorded`: finish a change merged in the wrong shape
        self.answer: dict | None = None  # the tracker's reading of the pull request
        self.state: str | None = None  # `run_records.proposal_state()`'s
        self.remote = ""  # `release.remote`
        self.tip: str | None = None  # the base branch's commit on the remote
        self.remote_branch: str | None = None  # the change's branch on the remote
        self.fold: dict | None = None  # the fixups there to fold (533), `_sort_fixups()`'s
        self.foreign: list[str] = []  # the refusal for commits there that can't be folded
        self.shown: dict = {}  # the deploy and cleanup plans `--check` could show
        self.asked: str | None = None  # `--approved`: the commands its question named, a key
        self.verified: str | None = None  # the branch's tip `--unrecorded` checked, at `verify`


def cmd_close(
    root: Path,
    ident: str | None,
    check_only: bool = False,
    unrecorded: bool = False,
    approved: str | None = None,
) -> int:
    """Land a shipped change, mirror it, remove its folder, its worktree and its branch; or, for
    a dropped one, mirror it, record it on main in a `Drop` commit, and remove its worktree and
    branch.

    The steps, in order: `merge` (`--ff-only`), `verify`, `measure`, `archive` (the tracker's
    `archive()`, read back), `remove folder` (`_close_commit()`), `remove worktree`, `delete
    branch`; then `push` when `git.push` names close (`_push_plan()`), a refusal of which is
    `push_failed`, never a failed close, and last `cleanup`. A dropped change's `record`
    (`_drop_record()`) stands in for the merge and the folder's removal. The fast-forward
    deletes from the main checkout's disk each tracked file the change removed
    (`_ff_deletions()`), which close's question names; close never restores one. Each step is
    its own function (`_step_merge()` … `_step_cleanup()`) on a `_Close`, which holds what they
    share; `_close_target()` finds the change, `_close_refusals()` and `_close_preview()` check
    and work out everything before anything is written, `_close_steps()` lists the steps for a
    shipped or a dropped change, and `_run_close_steps()` runs them under the lock.

    Every git step is one git refuses when something would be lost: `merge --ff-only`,
    `worktree remove` without --force, `branch -d`. The folder is removed only once the change's
    commit, which holds it, is on `main`: history is the copy, and the tracker a mirror of it. A
    dropped change's folder never reaches main's tree; its `Drop` merge makes its commits
    reachable from main before the branch goes. A rerun resumes: the merge is a no-op, the archive
    reuses its issue, a removed folder or a recorded drop is skipped.

    In the plugin's own repo, the close is run by main's script, then by the code its merge
    brought (`_handoff()`), so a change to close runs on its own close, and a stale copy of the
    plugin never closes anything.

    With `commands.close_cleanup_runs`, the host's `close_cleanup` runs last, once all of that
    and the push are done, read from the base branch's config before the merge
    (`_cleanup_plan()`). A failure is `cleanup_failed`, never a failed close: it has landed.

    `_main_lock()` is held from before the merge until `_close_commit()` has committed (the
    `record` step, for a drop), and let go before the issues are told, the worktree's removal,
    the push and the cleanup: no `File` commit can come between the change's commit and its
    `Close`, where `closed_changes()` reads the `Close`'s first parent as the change. A rerun that
    finds the change merged takes it before its `remove folder` step. A close handed off after
    its merge runs under the parent's hold (`_inherit_lock()`), told by `LOCK_HELD_ENV`, until
    its own `Close` commit is made: asked by `LOCK_RELEASE_ENV`, it then stops counting the hold
    and says so, and the parent lets go (`_hand_back()`, `_handoff()`), so the rest of it runs
    with the lock free, as a close that isn't handed off does. Both variables are cleared here
    before any other process starts.

    A branch carrying another change's commits (`_carries_others()`: a train that stopped part
    way leaves one stacked) is refused before anything is written: its fast-forward would put the
    other change on the base branch with no `Close`.

    With `[git] land = "pr"` on the base branch, or a change already proposed, it goes through a
    pull request instead (`_close_pr()`); `unrecorded` and `approved` are that way's flags."""
    # Before `main_root()`'s own git: no process this close starts carries either variable.
    held = os.environ.pop(LOCK_HELD_ENV, None)
    token = os.environ.pop(LOCK_RELEASE_ENV, None)
    main = sdlc.main_root(root)
    _inherit_lock(main, held, release=token)
    own = sdlc._own_repo(main)
    if own and sdlc.PLUGIN_DIR.resolve() != main.resolve() and not os.environ.get(HANDOFF_ENV):
        argv = [*([ident] if ident else []), *(["--check"] if check_only else [])]
        argv += ["--unrecorded"] if unrecorded else []
        argv += ["--approved", approved] if approved else []
        report = {"change": ident, "main_checkout": str(main), "refusals": [], "done": []}
        return _handoff(main, argv, "home", report | {"skipped": []})
    c = _close_target(root, main, ident, check_only, own)
    c.tidy, c.asked = unrecorded, approved
    if not c.branch:
        return _emit(c.report, 1)
    return _close_pr(c) if _through_pr(c) else _close_here(c)


def _close_here(c: _Close) -> int:
    """Close the change in this checkout, or with `--check` say what that would do: `cmd_close()`'s
    steps, for a local landing and for every drop."""
    if _close_refusals(c):
        return _emit(c.report, 1)
    _close_preview(c)
    steps = _close_steps(c)
    if c.check_only:
        names = [name for name, _ in steps] + (["push"] if c.plan["on"] else [])
        names += ["deploy"] if c.deploy else []
        names += ["cleanup"] if c.wipe and c.wipe["runs"] else []
        c.report["skipped"] = [f"{name} (--check)" for name in names]
        return _emit(c.report, 0)
    # Every way out lets the deploy's lock go, a stop at `remove worktree` and a raise included
    # (488 R5): a crashed close then reads as one, never as a deploy still running.
    try:
        return _run_close_steps(c, steps)
    finally:
        _let_deploy_go(c)


def _emit(report: dict, code: int) -> int:
    """Print close's report, its keys in the order the steps wrote them, and return `code`."""
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return code


def _close_target(
    root: Path, main: Path, ident: str | None, check_only: bool, own_repo: bool
) -> _Close:
    """The change close was asked for, in a `_Close` with the report begun; its `branch` is
    empty when no change was named or the name matches no worktree, or several, which the
    report's refusals then say. An archive set up wrong is a refusal said here, checked with
    the rest by `_close_refusals()`."""
    cfg, _, _ = sdlc.load_config(main)
    trees = [(t, b) for t, b in sdlc.worktrees(root) if sdlc.DIR_RE.match(b)]
    if ident is None:
        here = sdlc._git(root, "branch", "--show-current") or ""
        ident = here if sdlc.DIR_RE.match(here) else None
    found = [(t, b) for t, b in trees if sdlc.names_change(b, ident)] if ident else []
    unavailable = sdlc.archive_unavailable(main, cfg)
    report: dict = {
        "change": ident,
        "main_checkout": str(main),
        "archive": {"target": cfg["archive"]["target"], "location": None},
        "refusals": [],
        "done": [],
        "skipped": [],
    }
    c = _Close(main, report, check_only, cfg, own_repo, unavailable)
    # Nowhere to mirror to is an answer; a target set up wrong is a refusal.
    if unavailable and cfg["archive"]["target"] in ("none", "github"):
        report["archive"]["kept_because"] = unavailable
    elif unavailable:
        report["refusals"].append(f"archive: {unavailable}")

    if not ident:
        report["refusals"].append(
            "no change named, and this checkout isn't on an NNN-slug branch: give its number"
        )
        return c
    if len(found) != 1:
        report["refusals"].append(
            f"{ident!r} matches {'no' if not found else len(found)} worktree(s)"
            + (f": {', '.join(b for _, b in found)}" if found else "")
        )
        return c
    c.tree, c.branch = found[0]
    c.folder = sdlc.work_dir(c.tree) / c.branch
    c.kind = sdlc._stage(c.folder)
    report.update(change=c.branch, worktree=str(c.tree), branch=c.branch, kind=c.kind)
    return c


def _close_refusals(c: _Close) -> bool:
    """Whether close refuses the change, each reason added to the report's refusals: not shipped
    or dropped with its reason, a worktree or main checkout not clean, a base branch close
    can't use, a branch that can't fast-forward or carries another change, or a register its
    `Close` commit couldn't write. Checked before anything is written; merged already is a
    rerun's state, not a refusal."""
    main, branch, kind = c.main, c.branch, c.kind
    report = c.report
    if _checkout_refusals(c):
        return True
    trunk = c.trunk
    # Merged already is a rerun's state, not a refusal.
    c.landed = landed = sdlc._git(main, "merge-base", "--is-ancestor", branch, trunk) is not None
    if kind == "dropped":
        # A dropped change is recorded whatever the base has done since: nothing of it lands.
        if landed and not _drop_commit(main, branch, trunk):
            report["refusals"].append(
                f"{branch} is already on {trunk} with no {sdlc.DROP_PREFIX}{branch} commit: it "
                "landed, so it isn't a drop"
            )
    elif not landed and sdlc.behind_trunk(main, branch, trunk) != 0:
        report["refusals"].append(
            f"{trunk} has moved past {branch}'s base, so it can't fast-forward; rebase {branch} "
            f"onto {trunk} in its worktree and ship again"
        )
    elif not landed and (others := _carries_others(main, branch, trunk)):
        report["refusals"].append(
            f"{branch} carries another change's commits ({', '.join(others)}): a landing train "
            f"left it stacked. Put it back with git reset --keep <its commit before the train> "
            "in its worktree, or finish the train with /sdlc-factory:land"
        )
    # What the change lacks that its skills write (428), and what its held entries lack, only
    # before its merge: once merged, it is on the base branch already, and a rerun finishes.
    if kind == "shipped" and not landed:
        report["refusals"] += _output_refusals(c)
        # Another change's deploy still open holds every merge (448 R9), checked again under the
        # lock before the merge (`_step_merge()`). A drop lands nothing, so it is never held.
        report["refusals"] += _open_deploys(c)
    # What the `Close` commit does to the register, checked before anything is written: against
    # the base's register now, and again under the lock when it is written.
    if kind == "shipped" and not (
        landed and not sdlc._git(main, "ls-files", f"{sdlc.work_rel(main)}/{branch}")
    ):
        reg = f"{sdlc.work_rel(main)}/{sdlc.register_path(sdlc.work_dir(main)).name}"
        planned = _branch_register_plan(
            main, branch, sdlc._git(main, "show", f"{trunk}:{reg}") or ""
        )
        report["register"] = {k: planned[k] for k in ("file", "retire", "gone")}
        report["refusals"] += [f"register: {r}" for r in planned["refusals"]]
    return bool(report["refusals"])


def _checkout_refusals(c: _Close) -> bool:
    """The refusals every close shares, whichever way the change lands: not shipped or dropped
    with its reason, a worktree or main checkout not clean, or not on the base branch. True when
    the base branch can't be used at all, so nothing else can be checked. Sets `c.trunk`."""
    main, tree, branch, folder, kind = c.main, c.tree, c.branch, c.folder, c.kind
    report = c.report
    if kind not in sdlc.run_records.STAGE_LIFECYCLE["closes"]:
        report["refusals"].append(
            f"{branch} isn't shipped: {folder}/intent.md with stage: shipped is missing. Run "
            "/sdlc:ship first, or /sdlc:drop to drop it."
        )
    elif kind == "dropped" and not sdlc.dropped_reason((folder / "intent.md").read_text("utf-8")):
        report["refusals"].append(
            f"{branch} is dropped with no `## {sdlc.DROPPED}` section saying why: run /sdlc:drop"
        )
    if sdlc._git(tree, "status", "--porcelain") not in ("", None):
        report["refusals"].append(f"{tree} has uncommitted or untracked files")
    c.trunk = trunk = c.cfg["git"]["base"]
    if why := sdlc.trunk_refusal(main, trunk, c.cfg["git"]["base_source"]):
        report["refusals"].append(why)
        return True
    if sdlc._git(main, "branch", "--show-current") != trunk:
        report["refusals"].append(f"the main checkout ({main}) isn't on {trunk}")
    if sdlc._git(main, "status", "--porcelain", "--untracked-files=no") not in ("", None):
        report["refusals"].append(f"the main checkout ({main}) has uncommitted changes")
    return False


def _output_refusals(c: _Close) -> list[str]:
    """The output checks' refusals for a shipped change not yet merged: the gaps
    `artifact_gaps()` finds at ship's bar, and each problem `entry_problems()` finds in the
    entries its `entries.md` holds."""
    folder = c.folder
    found = [
        f"{folder.name}/{g['file']}: {g['detail']}. {g['step']} supplies it"
        for g in sdlc.artifact_gaps(folder, c.main, "ship")
    ]
    held = folder / sdlc.ENTRIES
    text = held.read_text(encoding="utf-8") if held.is_file() else ""
    entries = sdlc.parse_entries(text)
    words = sdlc.severities(c.main, c.cfg) if any(sdlc.is_bug(e) for e in entries) else []
    for problems in sdlc.entry_problems(entries, words, entries).values():
        found += [f"{sdlc.ENTRIES}: {p}" for p in problems]
    return found


def _close_preview(c: _Close) -> None:
    """What close will do, worked out before any step runs, into `c` and its report: the start
    ref (written unless `--check`), the cleanup's plan, what the fast-forward deletes, whom the
    change reaches, and the push's plan with what it sends."""
    main, tree, branch, kind, trunk, landed = c.main, c.tree, c.branch, c.kind, c.trunk, c.landed
    report, cfg = c.report, c.cfg
    c.start = start = sdlc.BASE_REF + branch
    tip = sdlc._git(main, "rev-parse", "--verify", "-q", trunk)
    if kind == "shipped" and not c.check_only and not landed and tip:
        # Until the merge, `trunk`'s tip is where the change starts, so a ref an earlier run left
        # before a failed merge is brought up to it; once merged, a rerun keeps it. A failure
        # only leaves the trailer out.
        sdlc._git(main, "update-ref", start, tip)
    # The cleanup's config is the base branch's before the merge: the start ref's once there is
    # one, main's own while nothing has landed, and none to go by after. A drop lands nothing.
    if kind == "dropped" or (
        not landed and not sdlc._git(main, "rev-parse", "--verify", "-q", start)
    ):
        at = cfg
    else:
        at = sdlc._config_at(main, start)
    if wipe := _cleanup_plan(at, cfg, branch.split("-")[0]):
        report["cleanup"] = c.wipe = wipe
    # The deploy's config is the same `at`: a change never turns on its own (448 R3).
    if kind == "shipped" and (deploy := _deploy_plan(at, cfg, branch.split("-")[0])):
        report["deploy"] = c.deploy = deploy
    # What the fast-forward deletes from the main checkout, for the question to name: a file the
    # change stopped tracking goes from disk there too, whatever the ignore rules now say.
    if kind == "shipped" and not landed:
        report["deletes"] = _ff_deletions(main, tree, trunk, branch)
    # A check writes no start ref, so it previews from where the close would write it.
    preview = tip if c.check_only and not landed else None
    if c.own_repo and kind == "shipped" and (reaches := _reaches(main, branch, preview)):
        report["reaches"] = reaches
    # What the push of the base branch sends, newest first: the Close or Drop commit while this run
    # has yet to write it, the change's own commits not on the base branch yet, then everything the
    # base branch already holds that the remote doesn't. A dropped branch may be behind the base
    # branch, and a rerun may find the merge done, so it's never read from the branch's tip alone.
    report["push"] = c.plan = plan = _push_plan(main, cfg, "close")
    if plan["on"] and plan["unpushed"] is not None:
        if kind == "dropped":
            written = bool(_drop_commit(main, branch, trunk))
        else:
            written = landed and not sdlc._git(main, "ls-files", f"{sdlc.work_rel(main)}/{branch}")
        ahead = (sdlc._git(main, "log", "--format=%h %s", f"{trunk}..{branch}") or "").splitlines()
        coming = [] if written else [f"(new) {'Drop' if kind == 'dropped' else 'Close'} {branch}"]
        plan["unpushed"]["ahead"] = coming + ahead + plan["unpushed"]["ahead"]
    c.sha = sdlc._git(main, "rev-parse", "--short", branch) or "?"


def _close_steps(c: _Close) -> list[tuple[str, object]]:
    """The steps for the change's kind, as `(name, step)`, the names the report shows. Built on
    each call, never at load, so nothing evaluated at load reads `sdlc`."""
    if c.kind == "dropped":
        landing = [("verify", _step_verify), ("measure", _step_measure), ("archive", _step_archive)]
        landing.append(("record", _step_record))
    else:
        landing = [("merge", _step_merge), ("verify", _step_verify), ("measure", _step_measure)]
        landing += [("archive", _step_archive), ("remove folder", _step_remove_folder)]
    return [
        *landing,
        ("remove worktree", _step_remove_worktree),
        ("delete branch", _step_delete_branch),
    ]


def _run_close_steps(c: _Close, steps: list[tuple[str, object]]) -> int:
    """Run the steps in order, under `_main_lock()` from the first until the `Close` or `Drop`
    commit; then the push, or the nudge, and the cleanup. A step that fails stops the close with
    what's left skipped (exit 1), a close run from inside the worktree stops before removing it
    (exit 3), and a merge that brings new scripts hands the rest to them (`_handoff()`), its hold
    let go when the child says its `Close` commit is made (`LOCK_RELEASE_ENV`), or when it exits.
    A close that was handed off says so itself once its own hold is closed (`_hand_back()`)."""
    main, tree, branch, trunk, report = c.main, c.tree, c.branch, c.trunk, c.report
    inside = Path.cwd().resolve().is_relative_to(tree.resolve())
    before = sdlc._git(main, "rev-parse", trunk)
    # The lock, from the first landing step (the merge) until the `Close` or `Drop` commit is
    # made: let go once the folder is removed, before the worktree, the push and the cleanup. A
    # handoff after the merge runs inside it, so the child's commit is still under this hold,
    # which goes once the child says so (`_hand_back()` there, `release` here).
    with ExitStack() as hold:
        for i, (name, step) in enumerate(steps):
            if i == 0:
                hold.enter_context(_main_lock(main))
            if name == "remove worktree":
                hold.close()
                _hand_back(main)
            if name == "remove worktree" and inside:
                report["skipped"] = [n for n, _ in steps[i:]]
                report["refusals"].append(
                    f"worktree kept: this process runs inside {tree}. Run /sdlc:close "
                    f"{branch.split('-')[0]} from the main checkout to finish."
                )
                return _emit(report, 3)
            if name == "archive" and c.unavailable:
                continue
            err = step(c)
            if err:
                report["skipped"] = [n for n, _ in steps[i:]]
                report["refusals"].append(f"{name} failed: {err}")
                return _emit(report, 1)
            report["done"].append(name)
            if name in ("remove folder", "record landing"):
                hold.close()
                _hand_back(main)
                _step_tell_issues(c)
                _step_remove_notes(c)
            if name == "merge" and c.own_repo and _merged_scripts(main, before, trunk):
                # The rest runs as the code this merge brought, which says when its `Close`
                # commit is made, and this hold is let go then (`_hand_back()`).
                report["skipped"] = [n for n, _ in steps[i + 1 :]]
                return _handoff(main, _same_run(c), "merged", report, release=hold.close)
    if c.plan["on"]:
        _step_push(c)
    elif nudge := sdlc._nudge(main, c.cfg):
        report["unpushed"] = nudge
    if c.deploy:
        _step_deploy(c)
    if c.wipe and c.wipe["runs"]:
        _step_cleanup(c)
    return _emit(report, 0)


def _step_merge(c: _Close) -> str | None:
    # Under `_main_lock()`: a deploy another close recorded since `_close_refusals()` read it
    # still holds this merge (448 R9), since each close writes its `pending` under the same lock.
    if not c.landed and (held := _open_deploys(c)):
        return "; ".join(held)
    return sdlc._git_err(c.main, "merge", "--ff-only", "-q", c.branch)


def _step_verify(c: _Close) -> str | None:
    # The copy that counts: the change's own commit, in main's history once it lands.
    intent = f"{sdlc.work_rel(c.main)}/{c.branch}/intent.md"
    text = sdlc._git(c.main, "show", f"{c.branch}:{intent}")
    try:
        ok = text is not None and frontmatter.loads(text).get("stage") == c.kind
    except Exception:
        ok = False
    if not ok:
        return f"{c.branch}'s commit doesn't hold {intent}, {c.kind}"
    if c.kind == "dropped":
        if not sdlc.dropped_reason(text):
            return f"{c.branch}'s commit has no `## {sdlc.DROPPED}` section in its intent.md"
        c.kept["reached"] = (sdlc.frontmatter_list(text, "dropped_at") or [""])[0] or "unknown"
        c.kept["reason"] = sdlc.first_paragraph(sdlc._body_of(text), sdlc.DROPPED)
    return None


def _step_measure(c: _Close) -> str | None:
    # Never a refusal: a change that can't be measured still lands, and says why.
    try:
        summary, lines = measure_change(c.main, c.branch, c.cfg)
    except Exception as e:
        summary, lines = {"coverage": f"none: capture failed: {type(e).__name__}"}, []
        lines = [f"Sdlc-Coverage: {summary['coverage']}"]
    c.captured[:] = lines
    c.report["measure"] = {"coverage": summary["coverage"], "trailers": lines}
    # What failed while measuring, only when something did, so a healthy report is unchanged.
    if summary.get("errors"):
        c.report["measure"]["errors"] = summary["errors"]
    return None


def _step_archive(c: _Close) -> str | None:
    if c.unavailable:
        return None
    change = sdlc._tracker_change(c.main, c.folder, c.sha)
    # Its `Close` commit is on the remote already, so no push is coming to close its issues.
    change["pull_request"] = c.state == "merged"
    mirror_to = sdlc.tracker(c.main, c.cfg)
    where, err = mirror_to.archive(change)
    c.report["archive"]["location"] = where
    # What the tracker says about closing its issue: a line for the Close commit, so the
    # push closes it, or why it closed it now, and any issue on the change's `closes:` line
    # it couldn't close or let go. Only a tracker that has them sets them.
    for key in ("closes", "closed_because", "closes_errors"):
        if getattr(mirror_to, key, None):
            c.report["archive"][key] = getattr(mirror_to, key)
    return err


def _step_remove_folder(c: _Close) -> str | None:
    where, closes = c.report["archive"]["location"], c.report["archive"].get("closes")
    fixes = fix_trailers(c.main, c.branch)
    if fixes:
        c.report["fixes"] = fixes
    at = sdlc._git(c.main, "rev-parse", "--verify", "-q", c.start)
    based = [f"{sdlc.BASE_KEY}: {at}"] if at else []
    trailers = c.captured + based + fixes + origin_trailer(c.main, c.branch)
    folder = f"{sdlc.work_rel(c.main)}/{c.branch}"
    tracked = bool(sdlc._git(c.main, "ls-files", folder))
    err = _close_commit(c.main, c.branch, c.sha, where, trailers, closes, c.report)
    if err is None and tracked and c.deploy:
        _note_deploying(c)
    return err


def _note_deploying(c: _Close) -> None:
    # This run landed the change: the deploy is `deploying` from now, inside the same hold of
    # `_main_lock()`, so a close that stops before it ends still leaves it seen (448 R8), and
    # under its own lock, held until its outcome is written (488 R5).
    entry = {"state": "deploying", "command": c.deploy["command"], "at": sdlc._checked_now()}
    if not _hold_deploy(c):
        c.unheld = True
        entry = {"state": "stopped", "command": c.deploy["command"], "exit": None,
                 "why": "its lock couldn't be taken", "at": entry["at"]}  # fmt: skip
    c.unrecorded = sdlc._write_deploy_record(c.main, c.branch, entry)
    if c.unrecorded:
        c.report["deploy_record_failed"] = c.unrecorded


def _hold_deploy(c: _Close) -> bool:
    """Take the change's deploy lock (`sdlc.DEPLOY_LOCK` in the git common dir) without waiting,
    and keep its descriptor on `c` until `_let_deploy_go()`: True when held, now or already;
    False when another process holds it, or it can't be opened (488 R5)."""
    if c.deploy_fd is not None:
        return True
    common = sdlc.git_common_dir(c.main)
    if common is None:
        return False
    try:
        fd = os.open(common / sdlc.DEPLOY_LOCK.format(c.branch), os.O_RDWR | os.O_CREAT, 0o644)
    except OSError:
        return False
    try:
        taken = sdlc._try_lock(fd)
    except OSError:
        taken = False
    if not taken:
        os.close(fd)
        return False
    c.deploy_fd = fd
    return True


def _let_deploy_go(c: _Close) -> None:
    """Let the change's deploy lock go, if `c` holds it, and remove its file: unlocked and closed
    first, since Windows can't remove an open file (488 R5). Its outcome is written before, so a
    reader that takes the lock after finds it."""
    fd, c.deploy_fd = c.deploy_fd, None
    if fd is None:
        return
    with suppress(OSError):
        _unlock(fd)
    with suppress(OSError):
        os.close(fd)
    common = sdlc.git_common_dir(c.main)
    if common is not None:
        with suppress(OSError):
            (common / sdlc.DEPLOY_LOCK.format(c.branch)).unlink(missing_ok=True)


def _step_tell_issues(c: _Close) -> None:
    # The entries the change brought to main, a seed split off at ship among them, are
    # committed now, so their issues are told where to follow. Never a refusal, and after the
    # lock is let go: the tracker's calls are no part of the span it guards.
    if c.unavailable:
        return
    found = sdlc.tracker(c.main, c.cfg)
    if hasattr(found, "mark"):
        marked = sdlc.mark_issues(c.main, found)
        if marked["done"] or marked["failed"]:
            c.report["intake"] = marked


def _step_remove_notes(c: _Close) -> None:
    """Remove the design notes still filed (545) for a seed or bug the change names, which it never
    took: autopilot opened it, or it was built with none. With the host's `close_cleanup`, which
    alone waits on the question's yes naming it, they are all close deletes beyond the change's own
    folder, worktree and branch. Only once the committed register has let the entry go, and never
    when that can't be read: no history has a copy. A drop never comes here. A file that won't go is
    a report key, never a refusal: the change has landed."""
    rel = sdlc.work_rel(c.main)
    named = sdlc.seeds_named(
        sdlc._git(c.main, "show", f"{c.branch}:{rel}/{c.branch}/intent.md") or ""
    )
    register = sdlc._git(c.main, "show", f"HEAD:{rel}/{sdlc.INBOX}") if named else None
    if register is not None:
        held = {e["id"] for e in sdlc.parse_entries(register)}
        c.report.update(sdlc.remove_filed_notes(c.main, [i for i in named if i not in held]))


def _step_record(c: _Close) -> str | None:
    if _drop_commit(c.main, c.branch, c.trunk):
        return None  # recorded by an earlier run that stopped before removing the worktree
    where = c.report["archive"]["location"]
    return _drop_record(
        c.main, c.branch, c.sha, where, c.kept["reached"], c.kept["reason"], c.captured
    )


def _step_remove_worktree(c: _Close) -> str | None:
    return sdlc._git_err(c.main, "worktree", "remove", str(c.tree))


def _step_delete_branch(c: _Close) -> str | None:
    main, branch, start, report = c.main, c.branch, c.start, c.report
    if c.tidy and sdlc._git(main, "merge-base", "--is-ancestor", branch, c.trunk) is None:
        # A squash holds none of the change's own commits, so `branch -d` would refuse them as
        # unmerged: the branch goes to the commit that carries their files, from the tip checked at
        # `verify` alone. That is the branch's own, which a stopped refresh leaves ahead of the
        # record's; one a commit has reached since is neither moved nor deleted.
        sdlc._git(main, "update-ref", f"refs/heads/{branch}", c.answer["sha"], c.verified)
    err = sdlc._git_err(main, "branch", "-d", branch)
    # Its start is on the `Close` commit now; a ref left behind is said, never refused.
    if err is None and sdlc._git(main, "rev-parse", "--verify", "-q", start):
        gone = sdlc._git_err(main, "update-ref", "-d", start)
        if gone:
            report["base_ref"] = f"{start} kept: {gone}"
    if err is None and c.entry is not None:
        _forget_proposal(c)
    # A resolution's refs (`cmd_resolve()`) go with the branch, the work they kept landed.
    for which in sdlc.RESOLVE_REFS if err is None else ():
        ref = sdlc._resolve_ref(which, branch)
        left = sdlc._git(main, "rev-parse", "--verify", "-q", ref) and sdlc._git_err(
            main, "update-ref", "-d", ref
        )
        if left:
            report.setdefault("resolve_refs", []).append(f"{ref} kept: {left}")
    return err


def _step_push(c: _Close) -> None:
    # Never a refusal: the change has landed, and publish pushes what this couldn't. In `done`
    # only once it went, so `done` never says main is on the remote when it isn't.
    sent = sdlc._unpushed(c.main, c.cfg)
    if err := _push(c.main, c.plan["remote"], f"refs/heads/{c.trunk}"):
        c.report["push_failed"] = (
            f"{err}; /sdlc:publish pushes it, or set [git] push = [] to leave it to publish"
        )
        return
    c.plan["closed"] = sent["closes"] if sent else []
    c.report["done"].append("push")


def _step_deploy(c: _Close) -> None:
    # Never a refusal, like the push and the cleanup: the change has landed. It runs at most once
    # per close, a rerun included (448 R5, R8; 488 R6): only while this close holds its lock, its
    # entry is `deploying` and no close has started it.
    plan, report = c.deploy, c.report
    command = plan["command"]

    def stopped(why: str, **more) -> dict:
        return {"state": "stopped", "exit": None, "command": command, "why": why, **more}

    if c.unrecorded:
        # No entry to keep: the report alone says it never ran (488 R4).
        report["deploy"] = stopped("the deploy record couldn't be written")
        return
    if c.unheld:
        # Its entry was written stopped with its `Close` commit (R5).
        report["deploy"] = stopped("its lock couldn't be taken")
        return
    if not _hold_deploy(c):
        report["deploy"] = {**plan, "ran": False, "why": "its deploy is running in another close"}
        return
    # Read only once the lock is this close's (R6): an outcome is written before a lock goes.
    entry = sdlc.deploy_record(c.main).get(c.branch)
    if not entry or entry.get("state") != "deploying":
        # Done, or stopped, in an earlier close: never run again.
        report["deploy"] = {**plan, "ran": False, "why": "its record holds no deploy to run"}
        return
    if entry.get("started"):
        # A close ended between starting it and writing how it ended: it may have run, so it is
        # never run again, and its start is kept (R6).
        outcome = stopped(
            "its close ended before recording how the deploy ended", started=entry["started"]
        )
    elif "push_failed" in report:
        outcome = stopped("the push was refused")
    elif plan.get("because"):
        outcome = stopped(plan["because"])
    else:
        with _main_lock(c.main):
            # Read again where `started` is written (D4): a close that took the lock as another
            # let it go, before its file was removed, may since have started it. Never run twice.
            now = sdlc.deploy_record(c.main).get(c.branch)
            if not now or now.get("state") != "deploying" or now.get("started"):
                why = "another close started its deploy"
                report["deploy"] = {**plan, "ran": False, "why": why}
                return
            started = {**now, "started": sdlc._checked_now()}
            if err := sdlc._write_deploy_record(c.main, c.branch, started):
                report["deploy_record_failed"] = err
                report["deploy"] = stopped("the deploy record couldn't be written")
                return
        outcome = _run_deploy(c.main, command, plan.get("handover", ()))
        if outcome["state"] != "done":
            outcome["command"] = command
    report["deploy"] = outcome
    if outcome["state"] == "done":
        report["done"].append("deploy")
    with _main_lock(c.main):
        kept = None if outcome["state"] == "done" else {**outcome, "at": sdlc._checked_now()}
        if err := sdlc._write_deploy_record(c.main, c.branch, kept):
            report["deploy_record_failed"] = err


def _run_deploy(main: Path, command: str, handover=()) -> dict:
    """Run the host's deploy once from the main checkout, in a process group of its own
    (`sdlc._own_group()`), and say how it ended (`_stopped()`, an exit `handover` lists
    `waiting`). Past `DEPLOY_TIMEOUT` its whole
    group is killed, never its `sh` alone (`sdlc._communicate_whole()`), and it is stopped with no
    exit, keeping what it said before the kill (463 R5, 488 R3). One that can't start is stopped
    with `why` and no tail: it said nothing (R4)."""
    try:
        proc = subprocess.Popen(
            sdlc._sh(command), cwd=main, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, encoding="utf-8", errors="replace", env=sdlc.host_env(),
            **sdlc._own_group(),
        )  # fmt: skip
    except OSError as e:
        return {"state": "stopped", "exit": None, "why": f"didn't run: {e}"[:DEPLOY_LINE]}
    try:
        stdout, stderr = sdlc._communicate_whole(proc, DEPLOY_TIMEOUT)
    except subprocess.TimeoutExpired as e:
        tail = {"stdout": _tail(_said(e.stdout)), "stderr": _tail(_said(e.stderr))}
        line = f"timed out after {DEPLOY_TIMEOUT}s"
        return {"state": "stopped", "exit": None, "line": line, "tail": tail}
    return _stopped(proc.returncode, stdout or "", stderr or "", handover)


def _said(captured: bytes | str | None) -> str:
    """What a timed-out run captured, as text: `TimeoutExpired` holds bytes whatever the text
    mode, so they are decoded as UTF-8 with `errors="replace"`."""
    if isinstance(captured, bytes):
        return captured.decode("utf-8", errors="replace")
    return captured or ""


def _step_cleanup(c: _Close) -> None:
    # Never a refusal, like the push: the change has landed and its worktree is gone, so a
    # rerun can't find it to run this twice. In `done` only once it exited 0.
    err = None
    try:
        ran = subprocess.run(
            sdlc._sh(c.wipe["command"]), cwd=c.main, capture_output=True, encoding="utf-8",
            errors="replace", timeout=CLEANUP_TIMEOUT, stdin=subprocess.DEVNULL,
            env=sdlc.host_env(),
        )  # fmt: skip
        if ran.returncode != 0:
            said = (ran.stderr.strip() or ran.stdout.strip())[-500:] or "no output"
            err = f"exited {ran.returncode}: {said}"
    except subprocess.TimeoutExpired:
        err = f"timed out after {CLEANUP_TIMEOUT}s"
    except OSError as e:
        err = f"didn't run: {e}"
    if err:
        c.report["cleanup_failed"] = err
    else:
        c.report["done"].append("cleanup")


def _reaches(main: Path, branch: str, start: str | None = None) -> dict | None:
    """`landing_reach()` over everything the change's branch touched, from `start` when given (the
    base branch's tip, which close's `--check` writes no ref for); None when it touched
    nothing that reaches anyone. Never a refusal: a change whose paths can't be read lands, and
    `unknown` says why, so "nothing to do" is never a guess."""
    try:
        base = start or sdlc._change_base(main, branch)
        if base is None:
            return {"unknown": f"no commit on {branch} holds its intent"}
        names = sdlc._git(main, "diff", "--name-only", "--no-renames", base, branch)
        if names is None:
            return {"unknown": f"git couldn't diff {branch} against its base"}
        return sdlc.landing_reach(names.splitlines()) or None
    except Exception as e:
        return {"unknown": f"reading the change's paths failed: {type(e).__name__}"}


def _ff_deletions(main: Path, tree: Path, trunk: str, branch: str) -> dict:
    """The tracked paths close's fast-forward of `trunk` to `branch` deletes from the main
    checkout, `ignored` (the branch's ignore rules now cover them, read in its worktree) apart
    from the `other`, sorted; a rename is a move, never a deletion. Never a refusal: when git
    can't say, `unknown` says why, and close goes ahead."""
    try:
        names = sdlc._git(
            main, "diff", "--name-only", "-z", "--diff-filter=D", "--find-renames", trunk, branch
        )
        if names is None:
            return {"unknown": f"git couldn't diff {branch} against {trunk}"}
        paths = [p for p in names.split("\0") if p]
        ignored: set[str] = set()
        if paths:
            # Exit 1 is "none of them", which `_git` can't tell from a failure.
            made = subprocess.run(
                ["git", "-C", str(tree), "check-ignore", "--no-index", "-z", "--stdin"],
                input="\0".join(paths), capture_output=True, encoding="utf-8",
                env=sdlc.git_env(),
            )  # fmt: skip
            if made.returncode not in (0, 1):
                said = made.stderr.strip().splitlines()[-1:] or [f"exited {made.returncode}"]
                return {"unknown": f"git couldn't read {branch}'s ignore rules: {said[0]}"}
            ignored = {p for p in made.stdout.split("\0") if p}
        return {
            "ignored": sorted(p for p in paths if p in ignored),
            "other": sorted(p for p in paths if p not in ignored),
        }
    except Exception as e:
        return {"unknown": f"reading the deletions failed: {type(e).__name__}"}


def _same_run(c: _Close) -> list[str]:
    """This run's arguments, for the script it hands the rest to."""
    return [
        c.branch, *(["--unrecorded"] if c.tidy else []),
        *(["--approved", c.asked] if c.asked else []),
    ]  # fmt: skip


def _merged_scripts(main: Path, before: str | None, trunk: str) -> bool:
    """Whether a merge just brought this plugin's scripts into the main checkout it runs from, so
    the rest of the close must run as the merged code. Never twice for one close."""
    after = sdlc._git(main, "rev-parse", trunk)
    return (
        sdlc.PLUGIN_DIR.resolve() == main.resolve()
        and os.environ.get(HANDOFF_ENV) != "merged"
        and before is not None
        and after != before
        and bool(sdlc._git(main, "diff", "--name-only", before, after, "--", "scripts"))
    )


def _push(home: Path, remote: str, ref: str) -> str | None:
    """Push one ref; why not, or None. The plugin's only push of the base branch and tags, called
    by publish, and by close and release when `git.push` names them. Never --force: a remote that
    has moved refuses, and that refusal is the answer. It never asks: no terminal prompt for
    credentials and stdin closed, so a remote that wants a password fails at once and is
    reported, rather than waiting on nobody."""
    made = subprocess.run(
        ["git", "-C", str(home), "push", "-q", remote, ref], capture_output=True, encoding="utf-8",
        errors="replace", stdin=subprocess.DEVNULL, env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),
    )  # fmt: skip
    if made.returncode == 0:
        return None
    return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"


def _push_plan(home: Path, cfg: dict, point: str) -> dict:
    """Whether `point` (close or release) pushes, and what: `on`, the remote and branch, and the
    commits and issues `_unpushed()` reads, or `off_because` when `git.push` doesn't name it or
    there's no remote. A missing tracking ref leaves `unpushed` None: the push still goes."""
    remote = cfg["release"]["remote"]
    plan: dict = {"on": False, "remote": remote, "branch": cfg["git"]["base"]}
    if point not in cfg["git"]["push"]:
        plan["off_because"] = f"git.push doesn't name {point}"
    elif sdlc._git(home, "remote", "get-url", remote) is None:
        plan["off_because"] = f"no remote {remote!r}: set release.remote"
    else:
        plan["on"] = True
        plan["unpushed"] = sdlc._unpushed(home, cfg)
    return plan


# ---------------------------------------------------------------- landing through a pull request
#
# `[git] land = "pr"` (527). The change's branch here stays at the change's own commit while it
# waits, so everything that reads its folder still finds it; its `Close` commit is on the remote
# branch alone, built without a checkout, and `sdlc.PROPOSED_REF` keeps it. Close pushes that branch
# and no other, never merges or approves, and tidies up only once GitHub has merged the two commits
# by rebase, one after the other, on the base branch.

LANDED_VIA = "Sdlc-LandedVia"
# The trailers a new `Close` for a moved base works out again; every other one is the first's, whose
# numbers were measured when the change was proposed.
REMADE = ("Sdlc-Base", "Sdlc-Fixes", "Sdlc-Origin", LANDED_VIA)


def _through_pr(c: _Close) -> bool:
    """Whether this close goes through a pull request: a change already proposed always does,
    whatever the key says now; else `[git] land` as the base branch held it before this change,
    read from its commit, so a change that turns the key on still lands here. A value close doesn't
    know, or `--unrecorded` with nothing proposed, is a refusal, and says so by going this way."""
    main, branch, trunk = c.main, c.branch, c.cfg["git"]["base"]
    c.entry = sdlc.proposals(main).get(branch)
    if c.entry is not None:
        return True
    if c.tidy:
        c.report["refusals"].append(
            f"--unrecorded: {branch} has no pull request recorded, so close it without the flag"
        )
        return True
    if c.kind != "shipped" or sdlc.trunk_refusal(main, trunk, c.cfg["git"]["base_source"]):
        return False
    landed = sdlc._git(main, "merge-base", "--is-ancestor", branch, trunk) is not None
    at = sdlc._config_at(main, sdlc.BASE_REF + branch if landed else trunk)
    land = at["git"]["land"] if at else "local"
    if land == "local":
        return False
    if land not in sdlc.LAND_MODES:
        c.report["refusals"].append(
            f"[git] land is {land!r} on {trunk}, and close knows only "
            f"{' and '.join(sdlc.LAND_MODES)}: set one, commit it, and close again"
        )
    elif landed:
        c.report["refusals"].append(
            f"{branch} is already on {trunk} with no pull request recorded, so there is nothing "
            'to propose: set [git] land = "local" on it to record the change here'
        )
    return True


def _close_pr(c: _Close) -> int:
    """Take the change one step further through its pull request, or with `--check` say what that
    step is and ask its question, writing nothing here: all it fetches is what others pushed to the
    change's own branch, into a folder it removes (`_read_fixups()`), never the base branch.

    One run: refuse what this checkout or the tracker can't do, read the pull request, fetch the
    base branch, read what others pushed to the change's own (`_read_fixups()`), and act on
    `run_records.proposal_state()`: none or `stale` proposes the change (`_propose()`), `proposed`
    waits (`_wait()`), `merged` finishes (`_finish()`), `closed` says the two ways on
    (`_say_closed()`). A dropped change withdraws its pull request first (`_close_dropped()`). Every
    stop is safe to run again: the record says how far it got, and the remote and GitHub are read
    before they are written."""
    c.report["land"] = "pr"  # said on a refusal too, so the skill knows which way this is
    if c.report["refusals"]:
        return _emit(c.report, 1)
    if c.kind == "dropped":
        return _close_dropped(c)
    if not _checkout_refusals(c):
        c.report["refusals"] += _tracker_refusals(c)
    if c.report["refusals"] or (why := _read_proposal(c)):
        return _refuse(c, *([] if c.report["refusals"] else [why]))
    # What `--check` shows, read before the fetch. Only what a yes named is ever recorded as
    # approved or run (`_agreed()`), whatever the fetch, here or anyone's, brings.
    c.shown = _plans(c)
    if why := _read_base(c):
        return _refuse(c, why)
    entry = c.entry or {}
    commit = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}")
    said = (c.answer or {}).get("state")
    if said not in ("merged", "closed"):
        _read_fixups(c)
    moved = (c.tip, commit) != (entry.get("base"), entry.get("commit")) or _unfinished(entry)
    moved = moved or c.fold is not None
    c.state = sdlc.run_records.proposal_state(c.entry, said, moved)
    c.report["state"] = c.state
    if c.answer:
        c.report["pr"] = {k: v for k, v in c.answer.items() if k not in ("state", "head", "sha")}
    if c.tidy and c.state != "merged":
        return _refuse(c, f"--unrecorded: {c.branch}'s pull request is {c.state}, not merged")
    if c.check_only:
        return _check_pr(c)
    table = sdlc.run_records.PROPOSAL_LIFECYCLE
    if c.state is None or c.state in table["refreshes"]:
        return _propose(c)
    if c.state in table["finishes"]:
        return _finish(c)
    return _wait(c) if c.state == "proposed" else _say_closed(c)


def _refuse(c: _Close, *why: str) -> int:
    """Close's report with each `why` refused, and exit 1."""
    c.report["refusals"] += why
    return _emit(c.report, 1)


def _unfinished(entry: dict) -> bool:
    """Whether a proposal's last run stopped before its branch was pushed or its text sent."""
    return (entry.get("pushed"), entry.get("told")) != (entry.get("close"), entry.get("commit"))


def _number(c: _Close) -> str:
    return c.branch.split("-")[0]


# ------------------------------------------------ what it reads


def _tracker_refusals(c: _Close) -> list[str]:
    """What this repo lacks for a pull request, read here alone: a tracker with both methods, the
    change's number from it, and a remote. Sets `c.remote`."""
    c.remote = c.cfg["release"]["remote"]
    target = c.cfg["archive"]["target"]
    found = sdlc.tracker(c.main, c.cfg)
    if not (hasattr(found, "propose") and hasattr(found, "proposal")):
        return [f'[git] land = "pr" needs a tracker that opens pull requests, and '
                f"archive.target {target!r} doesn't: set that to github, or land to local"
                ]  # fmt: skip
    if c.unavailable:
        return [f"no pull request can be opened from here: {c.unavailable}"]
    if sdlc.ids_mode(c.main, c.cfg) != "github":
        return ['[git] land = "pr" needs changes numbered by GitHub\'s issues, which its pull '
                f"request closes, and archive.target {target!r} doesn't number them"]  # fmt: skip
    if sdlc._git(c.main, "remote", "get-url", c.remote) is None:
        return [f"no remote {c.remote!r} to push {c.branch} to: set release.remote"]
    return []


def _ask_remote(main: Path, *args: str, env: dict | None = None) -> subprocess.CompletedProcess:
    """A git command that reads the remote. As a push does, it never asks: no terminal prompt and
    stdin closed, so a remote that wants a password fails at once."""
    return subprocess.run(
        ["git", "-C", str(main), *args], capture_output=True, encoding="utf-8", errors="replace",
        stdin=subprocess.DEVNULL, env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0", **(env or {})}),
    )  # fmt: skip


def _remote_tip(c: _Close, branch: str) -> tuple[str | None, str | None]:
    """(the commit `branch` is at on the remote, or None with no such branch; why it can't be
    read)."""
    made = _ask_remote(c.main, "ls-remote", c.remote, f"refs/heads/{branch}")
    if made.returncode != 0:
        return None, f"couldn't read {branch} on {c.remote}: {made.stderr.strip()}"
    return (made.stdout.split() or [None])[0], None


def _held_here(main: Path, *shas: str | None) -> bool:
    """Whether every one of `shas` is a commit this repo holds: `--check` never brings one in."""
    return all(s and sdlc._git(main, "cat-file", "-e", f"{s}^{{commit}}") is not None
               for s in shas)  # fmt: skip


def _read_proposal(c: _Close) -> str | None:
    """Read the change's pull request into `c.answer`: why it can't be, or None. Once close has
    begun to finish the change the record's own reading stands. A first run that stopped between
    opening the pull request and recording it finds it by the branch, and takes it as its own when
    its head is the commit close pushed, or it is open: others may have pushed on top since, and
    `propose()` would bring that one up to date. One a checkout recorded (535) has the link and no
    number: the link says it is this one, whatever its head, and GitHub unreadable is a refusal
    there too, since a pull request is known to be open."""
    entry = c.entry or {}
    if entry.get("landed"):
        c.answer = dict(entry.get("seen") or {})
        return None
    ref = entry.get("number") or (c.branch if entry.get("pushed") else None)
    if ref is None:
        return None
    answer = sdlc.tracker(c.main, c.cfg).proposal(ref)
    opened = entry.get("number") is not None or entry.get("url")
    if answer["state"] == "unknown" and opened:
        shown = f"#{ref}" if entry.get("number") else entry["url"]
        return (
            f"couldn't read pull request {shown}: {answer['why']}. Nothing was changed; close "
            "again once it can be read"
        )
    if entry.get("number") is None:
        link = entry.get("url")
        ours = answer["url"] == link if link else answer["state"] == "open"
        if answer["state"] == "unknown" or not (ours or answer["head"] == entry["pushed"]):
            return None
        c.entry = {**entry, "number": answer["number"], "url": answer["url"]}
    c.answer = answer
    return None


def _read_base(c: _Close) -> str | None:
    """Set `c.tip`, the base branch's commit on the remote: why it can't be read, or None. A close
    fetches it into the remote-tracking ref; `--check` only asks."""
    if c.check_only:
        c.tip, why = _remote_tip(c, c.trunk)
        return why or (None if c.tip else f"{c.remote} has no {c.trunk}")
    ref = f"refs/remotes/{c.remote}/{c.trunk}"
    made = _ask_remote(c.main, "fetch", "-q", c.remote, f"+refs/heads/{c.trunk}:{ref}")
    if made.returncode != 0:
        return f"couldn't fetch {c.trunk} from {c.remote}: {made.stderr.strip()}"
    c.tip = sdlc._git(c.main, "rev-parse", "--verify", "-q", ref)
    return None if c.tip else f"{c.remote} has no {c.trunk}"


def _landed_on(c: _Close) -> str | None:
    """The base branch's commit the merged change sits on, or None while this repo doesn't hold
    it: the one before the change's first commit, or before the one commit a wrong merge made."""
    sha = (c.answer or {}).get("sha")
    if not _held_here(c.main, sha):
        return None
    ours = sdlc._git(c.main, "show", "-s", "--format=%s", sha) == f"Close {c.branch}"
    back = int((c.entry or {}).get("commits") or 1) + 1 if ours else 1
    return sdlc._git(c.main, "rev-parse", "--verify", "-q", f"{sha}~{back}")


def _plans(c: _Close) -> dict:
    """The deploy and the cleanup this change's landing runs, `{deploy, cleanup}`, each its plan
    or None, from the config on the base branch as it was before the change: where it merged, or,
    until it has, the newest base branch this repo holds."""
    merged = (c.answer or {}).get("state") == "merged"
    held = c.tip if _held_here(c.main, c.tip) else c.trunk
    at = sdlc._config_at(c.main, (_landed_on(c) if merged else None) or held)
    return {
        "deploy": _deploy_plan(at, c.cfg, _number(c)),
        "cleanup": _cleanup_plan(at, c.cfg, _number(c)),
    }


def _commands(plans: dict) -> dict:
    """The commands `_plans()` runs, `{deploy, cleanup}`, each None when none runs: what a yes to
    the question covers, kept in the record's `approved`."""
    wipe = plans["cleanup"]
    return {
        "deploy": plans["deploy"]["command"] if plans["deploy"] else None,
        "cleanup": wipe["command"] if wipe and wipe["runs"] else None,
    }


def _commands_key(commands: dict, fold: dict | None = None) -> str:
    """`commands`, and the tip of the `fold` the question named with them, as the key `--check`
    prints with that question and the run takes back in `--approved`, so the run knows what the yes
    was given on: one tip fixes every commit under it."""
    named = {**commands, "fold": fold["tip"]} if fold else commands
    return hashlib.sha256(json.dumps(named, sort_keys=True).encode("utf-8")).hexdigest()[:16]


def _agreed(c: _Close, commands: dict) -> bool:
    """Whether a yes named exactly `commands`, and the fixups to fold when there are any: the one
    just given, when the run carries its key, else the one the record keeps, which never covers a
    fold and where none at all is a yes to no command."""
    if c.asked:
        return c.asked == _commands_key(commands, c.fold)
    return c.fold is None and commands == (
        (c.entry or {}).get("approved") or {"deploy": None, "cleanup": None}
    )


def _approving(c: _Close, commands: dict) -> dict:
    """What a run that carries a yes adds to the record: `approved`, those `commands`, or nothing
    when the yes was given on others or the run carries none."""
    return {"approved": commands} if c.asked and _agreed(c, commands) else {}


# ------------------------------------------------ what it refuses


def _local_ahead(c: _Close) -> list[str]:
    """The refusal for commits the local base branch has and the remote lacks, listed with the
    ways on: close moves the base branch only to the remote's, and a pull request carries one
    change. Never a rebase, which would replay a `Drop` merge as the code it dropped."""
    since = c.tip if _held_here(c.main, c.tip) else f"refs/remotes/{c.remote}/{c.trunk}"
    ahead = (sdlc._git(c.main, "log", "--format=%h %s", f"{since}..{c.trunk}") or "").splitlines()
    if not ahead:
        return []
    return [
        f"{c.trunk} has {len(ahead)} commit{'s' if len(ahead) > 1 else ''} {c.remote} lacks, "
        f"which no pull request carries: {'; '.join(ahead)}. If {c.remote} accepts a push of "
        f"{c.trunk}, run /sdlc:publish. If it refuses one, or has moved too, set them aside, then "
        f"move {c.trunk} back: `git branch <name> {c.trunk}`, then `git reset --keep "
        f"{c.remote}/{c.trunk}`"
    ]


def _others_commits(
    c, branch: str, sha: str, pushed: str | None, *ours: str | None
) -> tuple[str, str]:
    """(the commits somebody else put on the remote's `branch`, now at `sha`, listed; the command
    that puts it back to what was `pushed` here, or takes it off the remote). What `ours` hold is
    not somebody else's either. `--check` never fetches them, so it may name the tip alone."""
    if not c.check_only and not _held_here(c.main, sha):
        _ask_remote(c.main, "fetch", "-q", c.remote, f"refs/heads/{branch}")
    listed = ""
    if _held_here(c.main, sha):
        known = [s for s in (pushed, c.tip, *ours) if _held_here(c.main, s)]
        listed = sdlc._git(c.main, "log", "--format=%h %an: %s", sha, "--not", *known) or ""
    back = (f"git push --force-with-lease={branch}:{sha} {c.remote} "
            f"{pushed or ''}:refs/heads/{branch}")  # fmt: skip
    return "; ".join(listed.splitlines()) or sha, back


def _no_rebase_merge(c) -> str | None:
    """Why the repo can't merge a pull request by rebase, or None."""
    allows = sdlc.tracker(c.main, c.cfg).proposal(None)
    if allows["rebase"] is None:
        return f"couldn't read how {c.remote} merges a pull request: {allows['why']}"
    if not allows["rebase"]:
        return (
            "the repo doesn't allow rebase merging, the one way that lands what is proposed as it "
            'was committed: turn on "Allow rebase merging" in its settings on GitHub'
        )
    return None


def _read_fixups(c: _Close) -> None:
    """Read the change's branch on the remote into `c.remote_branch`, the one commit the push's
    lease names, and what others put there since close last pushed into `c.fold` or `c.foreign`
    (`_sort_fixups()`). A run fetches it; `--check` fetches it into a folder that goes once it is
    read, with git told to write no ref, no `FETCH_HEAD` and no object here. A fetch that fails is
    said as that: with the commits unread, nothing can say whose they are, so no command to force
    them away goes with it."""
    c.fold, c.foreign = None, []
    c.remote_branch, why = _remote_tip(c, c.branch)
    sha, ref = c.remote_branch, f"refs/heads/{c.branch}"
    if why or sha is None or sha in _pushed_last(c):
        c.foreign = [why] if why else []
    elif _held_here(c.main, sha):
        _sort_fixups(c, sha)
    elif not c.check_only:
        made = _ask_remote(c.main, "fetch", "-q", c.remote, ref)
        c.foreign = _unfetched(c, made)
        if not c.foreign:
            _sort_fixups(c, sha)
    else:
        with tempfile.TemporaryDirectory(prefix="sdlc-close-") as tmp:
            apart = {
                "GIT_OBJECT_DIRECTORY": tmp,
                "GIT_ALTERNATE_OBJECT_DIRECTORIES": str(sdlc.git_common_dir(c.main) / "objects"),
            }
            made = _ask_remote(
                c.main, "fetch", "-q", "--no-write-fetch-head", "--no-tags", "--refmap=",
                "--no-auto-maintenance", "--no-recurse-submodules", c.remote, ref, env=apart,
            )  # fmt: skip
            c.foreign = _unfetched(c, made)
            if not c.foreign:
                _sort_fixups(c, sha, env=apart)


def _unfetched(c: _Close, made: subprocess.CompletedProcess) -> list[str]:
    """The refusal for the change's branch when the fetch `made` of it failed, or nothing."""
    if made.returncode == 0:
        return []
    return [f"couldn't fetch {c.branch} from {c.remote}: {made.stderr.strip()}. Nothing there was "
            "changed; close again once it can be read"]  # fmt: skip


def _pushed_last(c: _Close) -> list[str]:
    """The commits the change's remote branch may be at with nobody else's on it: its `Close`
    commit, and what close last left or took in there, `folded` until the fold is pushed."""
    entry = c.entry or {}
    return [s for s in (entry.get("close"), entry.get("folded") or entry.get("pushed")) if s]


def _sort_fixups(c: _Close, sha: str, env: dict | None = None) -> None:
    """Sort the commits `sha`, the change's remote branch, holds that close didn't push. Plain ones
    on top of what it last pushed for an open pull request are fixups, `c.fold`: `{tip, start,
    commits, deletes}`, oldest first, each commit `{sha, author, email, subject, paths}`, and the
    main checkout's files they delete between them. Any other is `c.foreign`, today's refusal with
    the reason in front: a rewritten branch, a merge, which would carry other changes' work into
    this one, or a path in the work folder or in its place (`_overlaps()`), read commit by commit,
    so one a later commit takes back still counts."""
    main, rel, why = c.main, sdlc.work_rel(c.main), ""
    start = next((s for s in _pushed_last(c) if _git_said(
        main, "merge-base", "--is-ancestor", s, sha, env=env) is not None), None)  # fmt: skip
    rows = _git_said(main, "rev-list", "--reverse", "--topo-order", "--parents",
                     f"{start}..{sha}", env=env) if start else ""  # fmt: skip
    commits: list[dict] = []
    if (c.entry or {}).get("number") is None:
        pass  # nothing is proposed, so there is no pull request to push a fixup to
    elif not rows:
        why = f"Somebody rewrote {c.branch} on {c.remote} since close pushed it. "
    elif merge := next((row[:10] for row in rows.splitlines() if row.count(" ") > 1), None):
        why = f"{merge} is a merge commit, which would put other changes' work into this one. "
    else:
        commits = [_read_commit(main, row.split()[0], env=env) for row in rows.splitlines()]
        for f in commits:
            held = [p for p in f["paths"] or () if _overlaps(p, rel)]
            if f["paths"] is None:
                why = why or f"{f['sha'][:10]} couldn't be read. "
            elif held:
                why = why or (f"{f['sha'][:10]} changes {_one_line(held[0])}, which is in or "
                              f"replaces {rel}/, and close takes nothing there from a pull "
                              "request. ")  # fmt: skip
    if commits and not why:
        gone = _git_said(main, "diff", "--name-only", "-z", "--diff-filter=D", "--find-renames",
                         start, sha, env=env) or ""  # fmt: skip
        here = [p for p in gone.split("\0") if p and _holds(main, f"{c.trunk}:{p}")]
        c.fold = {"tip": sha, "start": start, "commits": commits, "deletes": here}
        return
    entry = c.entry or {}
    known = [s for s in (entry.get("folded"), entry.get("pushed"), c.tip)
             if s and _holds(main, f"{s}^{{commit}}", env=env)]  # fmt: skip
    listed = _git_said(main, "log", "--format=%h %an: %s", sha, "--not", *known, env=env) or ""
    c.foreign = [
        f"{why}{c.branch} on {c.remote} holds commits close didn't push, which it never "
        f"overwrites: {'; '.join(listed.splitlines()) or sha}. {_by_hand(c)}"
    ]


def _overlaps(path: str, folder: str) -> bool:
    """Whether a file at `path` is in `folder`, or takes the place of it or of a folder it is in.
    Case is ignored, since a filesystem that ignores it has one folder for every spelling: a
    symlink at `.SDLC` there replaces `.sdlc/` with all it holds, what git ignores included."""
    one, other = f"{path.casefold()}/", f"{folder.casefold()}/"
    return one.startswith(other) or other.startswith(one)


def _holds(main: Path, what: str, env: dict | None = None) -> bool:
    """Whether git finds the object `what` names, under `env`."""
    return _git_said(main, "cat-file", "-e", what, env=env) is not None


def _read_commit(main: Path, sha: str, env: dict | None = None) -> dict:
    """A commit's `{sha, author, email, subject, paths}`, a rename as both its paths; `paths` is
    None when git can't read it, never an empty list. The words are each one line: git keeps a
    carriage return or a Unicode line break in a name, and one written into the change's message
    would start a line `metrics.parse_trailers()` reads as a trailer of its own."""
    said = _git_said(main, "log", "-1", "--no-show-signature", "--no-renames", "--name-only", "-z",
                     "--format=%an%x00%ae%x00%s", sha, env=env)  # fmt: skip
    author, email, subject, *paths = (said or "\0\0").split("\0")
    # Git puts one newline between what it says of the commit and its first path.
    paths = [p.removeprefix("\n") if i == 0 else p for i, p in enumerate(paths)]
    return {"sha": sha, "author": " ".join(author.split()), "email": "".join(email.split()),
            "subject": " ".join(subject.split()),
            "paths": None if said is None else [p for p in paths if p]}  # fmt: skip


def _one_line(path: str) -> str:
    """`path` as one line shows it: quoted, all but ASCII escaped, when it holds anything that
    doesn't print, so a name can't add lines to a preview and push others past its cut."""
    return path if path.isprintable() else json.dumps(path)


def _by_hand(c: _Close) -> str:
    """The way on past commits on the change's remote branch that close won't take: the person's,
    down to the forced push."""
    entry = c.entry or {}
    kept = entry.get("folded") or entry.get("pushed") or ""  # none pushed: the branch goes
    back = (f"git push --force-with-lease={c.branch}:{c.remote_branch} {c.remote} "
            f"{kept}:refs/heads/{c.branch}")  # fmt: skip
    return (f"Bring what you want to keep into {c.tree} and ship it again, then take them off "
            f"{c.remote} yourself with `{back}`, and close again")  # fmt: skip


def _named(fold: dict) -> str:
    """Each fixup by author and subject, oldest first."""
    return "; ".join(f"{f['author']}: {f['subject']}" for f in fold["commits"])


def _foreign_commits(c: _Close) -> list[str]:
    """The refusal for what `_read_fixups()` found on the change's remote branch: commits that
    can't be folded, or, in a run, fixups the yes it carries didn't name."""
    if c.fold and not c.check_only and not _agreed(c, _commands(c.shown)):
        return [
            f"{c.branch} on {c.remote} holds commits close didn't push: {_named(c.fold)}. Nothing "
            "there was changed: close again, and it asks to fold them into the change's own commit"
        ]
    return c.foreign


def _proposal_refusals(c: _Close) -> list[str]:
    """Everything that stops the change from being proposed or brought up to date, read before any
    commit or push."""
    found = _local_ahead(c) + _foreign_commits(c)
    mirror = sdlc.tracker(c.main, c.cfg)
    if why := _no_rebase_merge(c):
        found.append(why)
    if c.entry is None and hasattr(mirror, "owns"):
        # Its number would close somebody else's issue as the pull request merged.
        change = {"id": _number(c), "name": c.branch, "slug": c.branch.partition("-")[2]}
        if why := mirror.owns(change):
            found.append(f"{c.branch} wasn't numbered from a GitHub issue ({why}): close it with "
                         '[git] land = "local"')  # fmt: skip
    found += _open_deploys(c)
    if others := _carries_others(c.main, c.branch, c.trunk):
        found.append(f"{c.branch} carries another change's commits ({', '.join(others)}): put it "
                     "back on its own before proposing it")  # fmt: skip
    found += _output_refusals(c)
    plan, renamed = _pr_register(c, c.tip if _held_here(c.main, c.tip) else c.trunk)
    c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
    if renamed:
        c.report["renumbered"] = renamed
    return found + [f"register: {r}" for r in plan["refusals"]]


# ------------------------------------------------ the `Close` commit


def _git_bytes(main: Path, *args: str, data: bytes | None = None, env: dict | None = None):
    """A git command whose blobs go in and come out as bytes, so no newline is translated."""
    return subprocess.run(
        ["git", "-C", str(main), *args], input=data, capture_output=True, env=sdlc.git_env(env)
    )


def _git_said(main: Path, *args: str, env: dict | None = None) -> str | None:
    """What a git command says, run under `env`, unstripped; None when it fails."""
    made = _git_bytes(main, *args, env=env)
    return made.stdout.decode("utf-8", "replace") if made.returncode == 0 else None


def _pr_register(c: _Close, at: str) -> tuple[dict, dict[str, str]]:
    """`register_plan()` for the change on the register commit `at` holds, and the held entries it
    filed under another id, `{old: new}`: two proposals can each hold an id the other lands first,
    so one the register gives to another entry takes its day's next free one instead of a refusal,
    and what the change's own held entries say of it follows."""
    main, rel = c.main, sdlc.work_rel(c.main)
    shown = _git_bytes(main, "show", f"{at}:{rel}/{sdlc.INBOX}")
    register = shown.stdout.decode("utf-8") if shown.returncode == 0 else ""
    intent = sdlc._git(main, "show", f"{c.branch}:{rel}/{c.branch}/intent.md") or ""
    text = sdlc._git(main, "show", f"{c.branch}:{rel}/{c.branch}/{sdlc.ENTRIES}") or ""
    held = sdlc.held_entries(text)
    # What is left once the change's own are retired, since one of those ids may be filed again.
    lines = register_plan(register, intent, {**held, "ids": []})["text"].splitlines(keepends=True)
    spans = sdlc._entry_spans(lines)
    renamed: dict[str, str] = {}
    for i in held["ids"]:
        if i not in spans:
            continue
        s, e = spans[i]
        if "".join(lines[s:e]).rstrip("\n") + "\n" == held["chunks"].get(i, ""):
            continue  # this very entry, filed by an earlier run
        day = i.rsplit("-", 1)[0]
        taken = sum(old.rsplit("-", 1)[0] == day for old in renamed)
        renamed[i] = sdlc.next_entry_ids(main, day, taken + 1)[-1]
    if renamed:
        # One pass, so an id just given is never taken for one to replace.
        olds = re.compile(rf"(?<![\w-])(?:{'|'.join(map(re.escape, renamed))})(?![\w-])")
        chunks = {renamed.get(i, i): olds.sub(lambda m: renamed[m.group()], chunk)
                  for i, chunk in held["chunks"].items()}  # fmt: skip
        held = {**held, "ids": [renamed.get(i, i) for i in held["ids"]], "chunks": chunks}
    return register_plan(register, intent, held), renamed


def _pr_tree(main: Path, commit: str, folder: str, reg: str, text: str) -> tuple[str, str | None]:
    """(the tree of `commit` without `folder` and with the register `reg` reading `text`, why not):
    built in an index of its own, so no checkout and no other session's index is touched."""
    with tempfile.TemporaryDirectory(prefix="sdlc-close-") as tmp:
        env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
        listed = _git_bytes(main, "ls-tree", "-r", "-z", "--name-only", commit, "--", folder)
        blob = _git_bytes(main, "hash-object", "-w", "--stdin", data=text.encode("utf-8"))
        sha = blob.stdout.decode("utf-8").strip()
        steps: list[tuple[list[str], bytes | None]] = [(["read-tree", commit], None)]
        steps.append((["update-index", "--force-remove", "-z", "--stdin"], listed.stdout))
        if text:
            steps.append((["update-index", "--add", "--cacheinfo", f"100644,{sha},{reg}"], None))
        steps.append((["write-tree"], None))
        made = blob
        for args, data in steps:
            made = _git_bytes(main, *args, data=data, env=env) if not made.returncode else made
        if made.returncode or listed.returncode:
            said = (listed if listed.returncode else made).stderr.decode("utf-8", "replace")
            return "", f"building its `Close` commit's files failed: {said.strip()}"
        return made.stdout.decode("utf-8").strip(), None


def _kept_trailers(main: Path, close: str) -> list[str]:
    """An earlier `Close` commit's measured trailers, as it says them: every one of them but
    `REMADE`."""
    lines = (sdlc._git(main, "show", "-s", "--format=%B", close) or "").splitlines()
    return [
        line for line in lines
        if line.startswith("Sdlc-") and line.partition(":")[0] not in REMADE
    ]  # fmt: skip


def _pr_commit(c: _Close, commit: str, again: bool) -> tuple[dict, str | None]:
    """(the record's `{commit, commits, base, close}` for the change at `commit` on `c.tip`, why
    not). Its `Close` commit is made on `commit` with the message, the register edits and the
    trailers a local close writes, and a last trailer saying how many commits to count back past.
    With `again`, only the base moved: the numbers and the author date stay the first `Close`'s, the
    day the change was proposed. One a stopped run already made for the same two commits is used."""
    main, branch, entry = c.main, c.branch, c.entry or {}
    count = sdlc._git(main, "rev-list", "--count", f"{c.tip}..{commit}") or "0"
    made = {"commit": commit, "commits": int(count), "base": c.tip}
    if all(entry.get(k) == v for k, v in made.items()) and _held_here(main, entry.get("close")):
        return {**made, "close": entry["close"]}, None
    folder = f"{sdlc.work_rel(main)}/{branch}"
    reg = f"{sdlc.work_rel(main)}/{sdlc.INBOX}"
    plan, renamed = _pr_register(c, commit)
    if plan["refusals"]:
        return {}, "; ".join(plan["refusals"])
    c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
    if renamed:
        c.report["renumbered"] = renamed
    tree, why = _pr_tree(main, commit, folder, reg, plan["text"])
    if why:
        return {}, why
    if again:
        c.captured[:] = _kept_trailers(main, entry["close"])
    else:
        _step_measure(c)
    fixes = fix_trailers(main, branch)
    if fixes:
        c.report["fixes"] = fixes
    trailers = [*c.captured, f"{sdlc.BASE_KEY}: {c.tip}", *fixes, *origin_trailer(main, branch),
                f"{LANDED_VIA}: way=pr commits={count}"]  # fmt: skip
    # Never a sha: GitHub gives every commit it rebases a new one.
    said = "Its artifacts are in the commit before it."
    for old, new in renamed.items():
        said += f"\nFiled {old} as {new}: the register had given {old} to another entry."
    message = _close_message(branch, said, None, trailers)
    args = ["commit-tree", tree, "-p", commit, *message]
    if again:
        proposed = sdlc._git(main, "show", "-s", "--format=%aI", entry["close"]) or ""
        dated = {"GIT_AUTHOR_DATE": proposed}
        done = _git_bytes(main, *args, env=dated)
    else:
        done = _git_bytes(main, *args)
    if done.returncode:
        return {}, f"git commit-tree failed: {done.stderr.decode('utf-8', 'replace').strip()}"
    return {**made, "close": done.stdout.decode("utf-8").strip()}, None


def _same_change(main: Path, old: tuple[str, str], new: tuple[str, str]) -> bool:
    """Whether two `(base, tip)` spans hold the same change: the same commits, by author, date and
    message, with the same lines added and removed. A rebase onto a moved base keeps all of that;
    shipping again changes some of it. Read from the commits, so a close that stopped between its
    rebase and its record still knows. A span that can't be read is another change, never this."""

    def told(span: tuple[str, str]) -> str | None:
        log = sdlc._git(
            main, "log", "--reverse", "--no-color", "--no-ext-diff", "--no-textconv",
            "--no-renames", "--binary", "--full-index", "-p", "-U0",
            "--format=%an%n%ae%n%aI%n%B", "..".join(span),
        )  # fmt: skip
        # Where a hunk sits and which blob it came from move with the base; what it says doesn't.
        return log and re.sub(r"^(?:@@ .*|index [0-9a-f]+\.\.[0-9a-f]+.*)$", "", log, flags=re.M)

    first = told(old)
    return first is not None and first != "" and first == told(new)


def _shipped_again(c: _Close) -> bool:
    """Whether the change's branch holds another change than the one proposed: it was shipped
    again since, or was never proposed."""
    entry = c.entry or {}
    if not entry.get("commit"):
        return True
    tip = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") or ""
    if tip == entry["commit"]:
        return False
    if not _held_here(c.main, entry["commit"], entry["base"]):
        return True
    since = sdlc._git(c.main, "merge-base", tip, c.tip) if _held_here(c.main, c.tip) else None
    since = since or sdlc._git(c.main, "merge-base", tip, c.trunk) or ""
    return not _same_change(c.main, (entry["base"], entry["commit"]), (since, tip))


# ------------------------------------------------ a teammate's fixups

# Who is never credited: nothing public names an agent. An address, or a mark any of them carries.
AGENT_EMAILS = ("noreply@anthropic.com", "cursoragent@cursor.com")
AGENT_MARK = "[bot]"
CREDIT_RE = re.compile(r"^co-authored-by:.*<([^<>]*)>\s*$", re.I | re.M)
TRAILER_LINE_RE = re.compile(r"[A-Za-z0-9-]+:\s|\s+\S")


def _an_agent(name: str, email: str) -> bool:
    """Whether a commit's author is an agent, by address or mark: a person may share its name."""
    return email.lower() in AGENT_EMAILS or AGENT_MARK in f"{name} {email}".lower()


def _credited(message: str, own: str, authors: list[tuple[str, str]]) -> str:
    """The change's `message` with a `Co-authored-by:` line for each of `authors`, `(name, email)`,
    in its trailer block when it ends in one, else in a new last paragraph. Each address is credited
    once, whatever its case, and never an agent, `own` (the change's author) or one the message
    credits already; with nobody to add, the message as it is. Pure."""
    held = {own.lower(), *(m.group(1).lower() for m in CREDIT_RE.finditer(message))}
    lines = []
    for name, email in authors:
        if email.lower() not in held and not _an_agent(name, email):
            held.add(email.lower())
            lines.append(f"Co-authored-by: {name} <{email}>")
    if not lines:
        return message
    body = message.rstrip("\n")
    _, many, last = body.rpartition("\n\n")  # a lone paragraph is the subject, never trailers
    block = many and all(TRAILER_LINE_RE.match(line) for line in last.splitlines())
    return body + ("\n" if block else "\n\n") + "\n".join(lines) + "\n"


def _folded(c: _Close, commit: str) -> tuple[str, str | None]:
    """(the change's commit with the fixups of `c.fold` in it, why not): `commit`, the change's
    newest on the base branch, made again with their files, its own author, date and message and
    their credit lines, and its branch moved to it in its worktree by a reset git refuses when work
    there would be lost. The files are git's merge of the two since the `start` they sit on, whose
    tree lacks the change's folder, so that and the register stay the change's own. A fold already
    in `commit`, which a stopped run leaves, keeps it."""
    main, fold = c.main, c.fold
    made = _git_bytes(main, "merge-tree", "--write-tree", "--name-only", "--no-messages", "-z",
                      f"--merge-base={fold['start']}", commit, fold["tip"])  # fmt: skip
    tree, *both = [p for p in made.stdout.decode("utf-8", "replace").split("\0") if p] or [""]
    if made.returncode:
        said = made.stderr.decode("utf-8", "replace").strip()
        what = f"conflicts in {', '.join(both)}" if both else f"failed: {said}"
        return "", (f"folding what others pushed to {c.branch} {what}, so nothing was pushed. "
                    f"{_by_hand(c)}")  # fmt: skip
    said = _git_said(main, "show", "-s", "--no-show-signature",
                     "--format=%an%x00%ae%x00%aI%x00%B", commit)  # fmt: skip
    if said is None:
        return "", f"{commit} couldn't be read, so nothing was folded into it"
    name, email, dated, message = said.split("\0", 3)
    message = message.rstrip("\n") + "\n"
    credited = _credited(message, email, [(f["author"], f["email"]) for f in fold["commits"]])
    new = commit
    if (tree, credited) != (sdlc._git(main, "rev-parse", f"{commit}^{{tree}}"), message):
        authored = {"GIT_AUTHOR_NAME": name, "GIT_AUTHOR_EMAIL": email,
                    "GIT_AUTHOR_DATE": dated}  # fmt: skip
        done = _git_bytes(main, "commit-tree", tree, "-p", f"{commit}^", "-F", "-",
                          data=credited.encode("utf-8"), env=authored)  # fmt: skip
        if done.returncode:
            said = done.stderr.decode("utf-8", "replace").strip()
            return "", f"folding what others pushed failed: git commit-tree: {said}"
        new = done.stdout.decode("utf-8").strip()
        if err := sdlc._git_err(c.tree, "reset", "-q", "--keep", new):
            return "", f"{c.branch} couldn't be moved to its commit with the fixups: {err}"
    c.report["folded"] = [
        {"sha": f["sha"], "author": f["author"], "subject": f["subject"],
         "credited": not _an_agent(f["author"], f["email"])} for f in fold["commits"]
    ]  # fmt: skip
    c.report["done"].append("fold")
    return new, None


# ------------------------------------------------ the pull request's text


def _pr_text(c: _Close) -> tuple[str, str]:
    """The pull request's (title, body), from the change's own commit: the issues it closes first,
    where no unclosed fence or comment below can hide them, then the intent, then what ship's
    review found, both with their closing keywords defused by the tracker. Cut by line at GitHub's
    limit, naming the folder that holds the rest."""
    main, branch = c.main, c.branch
    folder = f"{sdlc.work_rel(main)}/{branch}"
    text = sdlc._git(main, "show", f"{branch}:{folder}/intent.md") or ""
    intent = sdlc._body_of(text).strip()
    heading = next((ln[2:] for ln in intent.splitlines() if ln.startswith("# ")), branch)
    title = sdlc.TITLE_ID_RE.sub("", heading.strip()) or branch
    issues = [int(_number(c)), *(int(n) for n in sdlc.frontmatter_list(text, "closes") or []
                                 if n.isdigit())]  # fmt: skip
    mirror = sdlc.tracker(main, c.cfg)
    closes = mirror.closing(list(dict.fromkeys(issues))) if hasattr(mirror, "closing") else ""
    # Without the heading, which is the title, and the template's note under it on the file itself.
    intent = re.sub(rf"\A# {re.escape(heading)}\n+(?:>.*\n)*\n*", "", intent)
    found = sdlc._git(main, "show", f"{branch}:{folder}/{sdlc.FINDINGS}")
    entries = sdlc._findings_from_text(found)[0] if found else []
    listed = [f"- {e['id']} ({e['rank']}, {e['pass']}): {e['title']} — {e['disposition']}"
              for e in entries]  # fmt: skip
    review = "\n".join(listed) or "No findings recorded."
    prose = f"{intent}\n\n## Review\n\n{review}\n"
    # Theirs to write, never to close an issue by: only the lines on top do that (532).
    prose = mirror.defused(prose) if hasattr(mirror, "defused") else prose
    return title, _fitted(f"{closes}\n\n{prose}".lstrip(), folder)


def _fitted(body: str, folder: str) -> str:
    """`body` whole, or its lines up to GitHub's limit, any fence left open closed, and a line
    naming `folder`, which holds the rest."""
    if len(body) <= sdlc.ISSUE_LIMIT:
        return body
    closing = f"\n\n*Too long for GitHub: the rest is in `{folder}/` on this branch.*\n"
    kept: list[str] = []
    room, fence = sdlc.ISSUE_LIMIT - len(closing) - 8, None
    for line in body.splitlines():
        # One line can be over the limit by itself.
        if len(line) + 1 > room:
            kept += [line[:room]] if not kept else []
            break
        room -= len(line) + 1
        kept.append(line)
        if mark := sdlc.FENCE_RE.match(line):
            fence = None if fence else mark.group(1)
    return "\n".join([*kept, *([fence] if fence else [])]) + closing


# ------------------------------------------------ a proposal made on another machine


def proposed_entry(main: Path, close: str) -> tuple[dict | None, str | None]:
    """(the entry close keeps for a proposed change in `sdlc.PROPOSALS`, read from its `Close`
    commit `close` on the remote, what is wrong with that commit): one parent, the change's own
    commit, and trailers saying it goes through a pull request, on a base commit held here, with
    exactly as many commits between the two as they count. Pure: it writes nothing."""
    shown = sdlc._git(main, "show", "-s", "--format=%P%x00%B", close) or ""
    parents, _, body = shown.partition("\0")
    if len(parents.split()) != 1:
        return None, f"has {len(parents.split())} parents, not the change's commit alone"
    said = sdlc.metrics.parse_trailers(body) or {}
    via, base, commit = said.get("landedvia") or {}, said.get("base") or "", parents.strip()
    count = via.get("commits")
    if via.get("way") != "pr" or not isinstance(count, int):
        return None, f"has no `{LANDED_VIA}: way=pr commits=<n>` line, so close never proposed it"
    # The whole sha, as close writes it: a branch's name would resolve too, and move.
    if sdlc._git(main, "rev-parse", "--verify", "-q", f"{base}^{{commit}}") != base:
        return None, f"names no commit held here on its `{sdlc.BASE_KEY}:` line ({base or 'none'})"
    between = sdlc._git(main, "rev-list", "--count", f"{base}..{commit}")
    if sdlc._git(main, "merge-base", "--is-ancestor", base, commit) is None:
        return None, f"says it sits on {base[:10]}, its `{sdlc.BASE_KEY}:`, which isn't under it"
    if between != str(count):
        return None, f"counts {count} commit(s) on {base[:10]}, where {between} lie"
    return {"commit": commit, "commits": count, "base": base, "close": close, "pushed": close}, None


def adopt_proposal(
    main: Path, name: str, entry: dict
) -> tuple[Callable[[], str | None], str | None]:
    """Keep change `name`'s proposal, made on another machine, as close keeps its own: its `Close`
    commit under `sdlc.PROPOSED_REF`, then `entry` in `sdlc.PROPOSALS`, in place of any there, under
    `_main_lock()`. (what puts both back as they were, saying why it couldn't; why they weren't
    written, when they already are). `sdlc.py checkout` alone calls it, with `proposed_entry()`'s
    reading, so close never takes a commit on a remote branch as its own unasked."""
    ref, common = sdlc.PROPOSED_REF + name, sdlc.git_common_dir(main)
    held = sdlc._git(main, "rev-parse", "--verify", "-q", ref)
    before = sdlc.proposals(main).get(name)

    def write(sha: str | None, kept: dict | None) -> str | None:
        with _main_lock(main):
            change = ["update-ref", ref, sha] if sha else ["update-ref", "-d", ref]
            if err := sdlc._git_err(main, *change):
                return f"{ref} couldn't be set: {err}"
            data = {k: v for k, v in sdlc.proposals(main).items() if k != name}
            data |= {name: kept} if kept else {}
            try:
                if data:
                    sdlc._replace_json(common, common / sdlc.PROPOSALS, data)
                else:
                    (common / sdlc.PROPOSALS).unlink(missing_ok=True)
            except OSError as e:
                return f"the proposal's record couldn't be written: {e}"
        return None

    def undo() -> str | None:
        return write(held, before)

    if why := write(entry["close"], entry):
        undo()
        return undo, why
    return undo, None


# ------------------------------------------------ proposing, and bringing one up to date


def _push_change(
    main: Path, remote: str, branch: str, sha: str, expected: str | None, trunk: str
) -> str | None:
    """Push the commit `sha` to a change's own branch on the remote, or to the release's
    (`sdlc.RELEASE_BRANCH`), or with an empty `sha` delete that branch; why not, or None. The
    plugin's only forced push, and only this far: with a lease naming the exact commit expected
    there (`expected`, None for no branch yet), so a commit anyone else pushed since is refused and
    never lost, and never the base branch or a branch of another name. It never asks for a
    password either."""
    ours = sdlc.DIR_RE.match(branch) or branch == sdlc.RELEASE_BRANCH
    if branch == trunk or not ours:
        return (
            f"{branch} isn't a change's own branch or {sdlc.RELEASE_BRANCH}: nothing else is "
            "pushed this way"
        )
    ref = f"refs/heads/{branch}"
    made = subprocess.run(
        ["git", "-C", str(main), "push", "-q", f"--force-with-lease={ref}:{expected or ''}",
         remote, f"{sha}:{ref}"],
        capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
        env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),
    )  # fmt: skip
    if made.returncode == 0:
        return None
    return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"


def _save(c: _Close, **more) -> str | None:
    """Set the change's entry in `sdlc.PROPOSALS`, `c.entry` with `more` laid on: why not, or
    None. Under `_main_lock()`, by temp file and replace, so no reader sees half of it and no two
    closes lose each other's."""
    common = sdlc.git_common_dir(c.main)
    c.entry = {**(c.entry or {}), **more}
    if common is None:
        return "no git common dir to keep the proposal in"
    try:
        with _main_lock(c.main):
            data = {**sdlc.proposals(c.main), c.branch: c.entry}
            sdlc._replace_json(common, common / sdlc.PROPOSALS, data)
    except OSError as e:
        return f"the proposal couldn't be recorded: {e}"
    return None


def _forget_proposal(c: _Close) -> None:
    """Take the change's entry out of `sdlc.PROPOSALS`, its file with the last one, and its ref: a
    failure is said, never refused, since the change is over. A change merged in the wrong shape
    keeps its ref, the one place left that holds its artifacts."""
    common = sdlc.git_common_dir(c.main)
    try:
        with _main_lock(c.main):
            data = {k: v for k, v in sdlc.proposals(c.main).items() if k != c.branch}
            if data:
                sdlc._replace_json(common, common / sdlc.PROPOSALS, data)
            elif common:
                (common / sdlc.PROPOSALS).unlink(missing_ok=True)
    except OSError as e:
        c.report["proposal_left"] = f"its record couldn't be removed: {e}"
    ref = sdlc.PROPOSED_REF + c.branch
    if c.tidy:
        c.report["artifacts_kept"] = ref
    elif sdlc._git(c.main, "rev-parse", "--verify", "-q", ref):
        sdlc._git(c.main, "update-ref", "-d", ref)


def _seen(answer: dict, **more) -> dict:
    """The tracker's `answer` as the record keeps it, with when it was read."""
    return {**answer, "at": sdlc._checked_now(), **more}


def _move_base(c: _Close) -> str | None:
    """Fast-forward the local base branch to the remote's: why not, or None. Under the lock, as
    every write to it."""
    with _main_lock(c.main):
        if sdlc._git(c.main, "rev-parse", c.trunk) == c.tip:
            return None
        return sdlc._git_err(c.main, "merge", "--ff-only", "-q", c.tip)


def _rebased(c: _Close) -> tuple[str, str | None]:
    """(the change's commit on top of the base branch, why not): rebased in its own worktree when
    the base has moved, as `cmd_base()` does it, and put back when it conflicts or when nothing of
    it is left to propose."""
    before = sdlc._git(c.tree, "rev-parse", "HEAD") or ""
    if sdlc._git(c.main, "merge-base", "--is-ancestor", c.tip, before) is not None:
        return before, None
    if err := sdlc._git_err(c.tree, "rebase", "-q", c.tip):
        both = (sdlc._git(c.tree, "diff", "--name-only", "--diff-filter=U") or "").splitlines()
        sdlc._git_err(c.tree, "rebase", "--abort")
        if c.entry:
            _save(c, seen={**(c.entry.get("seen") or {}), "problem": "conflict"})
        return "", (
            f"rebasing {c.branch} onto {c.trunk} conflicts{' in ' if both else ''}"
            f"{', '.join(both)}, so it was aborted and nothing was pushed: {err}. Run /sdlc:ship "
            f"{_number(c)} to resolve it, then /sdlc:close {_number(c)} again"
        )
    after = sdlc._git(c.tree, "rev-parse", "HEAD") or ""
    if sdlc._git(c.main, "rev-list", "--count", f"{c.tip}..{after}") in (None, "0"):
        sdlc._git_err(c.tree, "reset", "--keep", before)
        return "", (
            f"every change {c.branch} makes is on {c.trunk} already, so there is nothing to "
            "propose; its branch was put back"
        )
    return after, None


def _propose(c: _Close) -> int:
    """Push the change with its `Close` commit and open its pull request, or, when the base moved,
    it was shipped again or others pushed to its branch, bring both up to date: the base branch
    fast-forwarded, the change rebased onto it, their fixups folded in (`_folded()`), a new `Close`
    made, the branch pushed with its lease, then GitHub told. The record is written before the push
    and after each step past it, so a rerun picks up from any stop; the lock is held for the writes
    here, never across the push."""
    main, report = c.main, c.report
    if refusals := _proposal_refusals(c):
        return _refuse(c, *refusals)
    again = not _shipped_again(c)
    before = sdlc._git(main, "rev-parse", c.trunk)
    if err := _move_base(c):
        return _refuse(c, f"{c.trunk} couldn't be fast-forwarded to {c.remote}'s: {err}")
    if c.own_repo and _merged_scripts(main, before, c.trunk):
        return _handoff(main, _same_run(c), "merged", report)
    with _main_lock(main):
        if err := _make_proposal(c, again):
            return _refuse(c, err)
    entry = c.entry
    if c.remote_branch != entry["close"]:
        err = _push_change(
            main, c.remote, c.branch, entry["close"], c.remote_branch, c.trunk
        )  # fmt: skip
        if err:
            _read_fixups(c)
            arrived = _foreign_commits(c)
            return _refuse(c, f"pushing {c.branch} failed: {err}. Nothing is lost: close again "
                              "once the cause is fixed", *arrived)  # fmt: skip
        report["done"].append("push branch")
    c.entry = {k: v for k, v in entry.items() if k != "folded"}  # its fixups are in what is there
    if err := _save(c, pushed=entry["close"]):
        return _refuse(c, err)
    return _tell_github(c)


def _make_proposal(c: _Close, again: bool) -> str | None:
    """The change's commit on the base branch, its `Close` commit and the record of both, under
    `_main_lock()`: why not, or None."""
    # Read again under the lock: another close may have landed one since the refusals did.
    if held := _open_deploys(c):
        return "; ".join(held)
    old = (c.entry or {}).get("commit")
    before = sdlc._git(c.tree, "rev-parse", "HEAD") or ""
    commit, why = _rebased(c)
    if c.fold and not why:
        commit, why = _folded(c, commit)
        if why:
            sdlc._git_err(c.tree, "reset", "-q", "--keep", before)
    if why:
        return why
    if err := _step_verify(c):
        return err
    sdlc._git(c.main, "update-ref", sdlc.BASE_REF + c.branch, c.tip)
    made, why = _pr_commit(c, commit, again)
    if why:
        return f"its Close commit wasn't made: {why}"
    if err := sdlc._git_err(c.main, "update-ref", sdlc.PROPOSED_REF + c.branch, made["close"]):
        return f"its Close commit couldn't be kept: {err}"
    told = (c.entry or {}).get("told")
    seen = {k: v for k, v in ((c.entry or {}).get("seen") or {}).items() if k != "problem"}
    c.report["done"].append("commit")
    # Recorded only once the branch holds them: a stop before this leaves the fixups to be asked
    # about again, where a record ahead of the branch would have the next push drop them.
    folded = {"folded": c.fold["tip"]} if c.fold else {}
    # The text the pull request shows is still this change's when only its base moved.
    return _save(c, **made, **folded, **_approving(c, _commands(c.shown)), seen=seen,
                 told=commit if again and told == old else told)  # fmt: skip


def _tell_github(c: _Close) -> int:
    """Open or update the pull request for the branch just pushed, and record it: exit 0 once it is
    proposed, auto-merge or not."""
    entry, report = c.entry, c.report
    title, body = _pr_text(c)
    fresh = entry.get("told") != entry["commit"]
    said = sdlc.tracker(c.main, c.cfg).propose({
        "branch": c.branch, "base": c.trunk, "sha": entry["close"],
        "title": title if fresh else None, "body": body if fresh else None,
    })  # fmt: skip
    if said["error"]:
        return _refuse(c, f"{c.branch} is pushed, but its pull request isn't up to date: "
                          f"{said['error']}. Nothing is lost: close again")  # fmt: skip
    seen = {"state": "open", "head": entry["close"], "sha": None, "url": said["url"],
            "number": said["number"], "auto_merge": said["auto_merge"],
            "why": said["why"]}  # fmt: skip
    err = _save(c, number=said["number"], url=said["url"], told=entry["commit"], seen=_seen(seen))
    if err:
        return _refuse(c, err)
    report["done"].append("pull request")
    report.update(state="proposed", pr={**report.get("pr", {}), **{
        k: said[k] for k in ("number", "url", "auto_merge", "why")}})  # fmt: skip
    _say_next(c)
    return _emit(report, 0)


def _say_next(c: _Close) -> None:
    """What moves a proposed change on, in the report: GitHub by itself, or the person."""
    number = _number(c)
    if c.report["pr"].get("auto_merge"):
        c.report["next"] = f"GitHub merges it once the repo's rules pass; then /sdlc:close {number}"
    else:
        c.report["next"] = (f"auto-merge is off: once it is approved and its checks pass, "
                            f"{sdlc.BY_HAND_MERGE}, then /sdlc:close {number}")  # fmt: skip


def _wait(c: _Close) -> int:
    """Say how the pull request stands, turning auto-merge on when it is off: never a failed close,
    since nothing here waits on close."""
    if why := _foreign_commits(c):
        return _refuse(c, *why)
    answer = dict(c.answer)
    if not answer["auto_merge"]:
        said = sdlc.tracker(c.main, c.cfg).propose({
            "branch": c.branch, "base": c.trunk, "sha": c.entry["close"], "title": None,
            "body": None,
        })  # fmt: skip
        answer.update(auto_merge=said["auto_merge"], why=said["error"] or said["why"])
        c.report["pr"].update(auto_merge=answer["auto_merge"], why=answer["why"])
    if err := _save(c, seen=_seen(answer), **_approving(c, _commands(c.shown))):
        return _refuse(c, err)
    _say_next(c)
    return _emit(c.report, 0)


def _say_closed(c: _Close) -> int:
    """A pull request closed unmerged is the person's call: the two ways on, and nothing done."""
    if not c.check_only and (err := _save(c, seen=_seen(c.answer))):
        return _refuse(c, err)
    number, pr = _number(c), c.answer["number"]
    c.report["next"] = (
        f"#{pr} was closed without merging: /sdlc:drop {number} ends the change, or reopen #{pr} "
        f"on GitHub and /sdlc:close {number} again"
    )
    return _emit(c.report, 0)


# ------------------------------------------------ once it has merged


def _replayed(main: Path, commit: str, base: str, onto: str) -> tuple[str | None, str | None]:
    """(the tree `commit`, made on `base`, gives when it lands on `onto`, why git can't say): its
    own when the two are one, else git's merge of the two, which is what a rebase merge makes."""
    if base == onto:
        return sdlc._git(main, "rev-parse", f"{commit}^{{tree}}"), None
    made = _git_bytes(main, "merge-tree", "--write-tree", f"--merge-base={base}", onto, commit)
    if made.returncode not in (0, 1):
        said = made.stderr.decode("utf-8", "replace").strip().splitlines()[:1]
        return None, f"git merge-tree --write-tree, from git 2.40, failed: {''.join(said)}"
    tree = made.stdout.decode("utf-8", "replace").split("\n", 1)[0].split("\0", 1)[0]
    return (tree if made.returncode == 0 else None), None


def _merged_shape(c: _Close, trees: bool = True) -> str | None:
    """What is wrong with how the change merged, or None: the base branch's own line must hold the
    change's commits and then its `Close`, each with one parent, the pull request's head must be
    the commit close pushed, and each merged commit's files the ones it proposed. Only then do
    release, the retrospective and the metrics find it. `trees` False leaves the files out, since
    working them out writes to git's object store."""
    main, entry, sha = c.main, c.entry, c.answer.get("sha")
    pr, count = f"#{entry['number']}", int(entry["commits"])
    if not _held_here(main, sha):
        return f"GitHub says {pr} merged as {sha}, which {c.remote}'s {c.trunk} doesn't hold"
    subject = sdlc._git(main, "show", "-s", "--format=%s", sha)
    rows = [row.split() for row in (sdlc._git(
        main, "rev-list", "--first-parent", "--parents", "-n", str(count + 1), sha
    ) or "").splitlines()]  # fmt: skip
    if len(rows[0]) > 2:
        return f"{pr} was merged with a merge commit ({sha[:10]} {subject!r})"
    if subject != f"Close {c.branch}":
        return f"{pr} was squashed into one commit ({sha[:10]} {subject!r})"
    if len(rows) != count + 1 or any(len(row) != 2 for row in rows):
        return f"{pr} merged without {c.branch}'s {count} commit(s) right before its Close"
    if c.answer["head"] != entry["pushed"]:
        return (f"{pr} merged with {c.answer['head'][:10]} as its head, not "
                f"{entry['pushed'][:10]}, the commit close pushed")  # fmt: skip
    if sha not in (sdlc._git(main, "rev-list", "--first-parent", f"{sha}^..{c.tip}") or ""):
        return f"{sha[:10]} isn't on {c.trunk}'s own line"
    ours = sdlc._git(main, "rev-list", "--reverse", f"{entry['base']}..{entry['close']}") or ""
    for mine, row in zip(ours.split(), reversed(rows), strict=True) if trees else ():
        tree, why = _replayed(main, mine, entry["base"], rows[-1][1])
        if why:
            return why
        if tree != sdlc._git(main, "rev-parse", f"{row[0]}^{{tree}}"):
            return f"{row[0][:10]} on {c.trunk} doesn't hold the files {mine[:10]} proposed"
    return None


def _unmerged(c: _Close) -> list[str]:
    """The refusal for work on the change's branch that its pull request merged without, listed
    with the way on: it was shipped again, and GitHub merged the earlier head before close pushed
    the rest. Finishing would move or remove the branch, and those commits with it. Read against
    the commit close last pushed, since that is what merged; the same change on another base, which
    a stopped refresh leaves, loses nothing."""
    main, pushed, pr = c.main, c.entry["pushed"], f"#{c.entry['number']}"
    tip = sdlc._git(main, "rev-parse", f"refs/heads/{c.branch}") or ""
    ours = f"{pushed}^"
    for held in (ours, c.trunk, *([c.tip] if _held_here(main, c.tip) else [])):
        if sdlc._git(main, "merge-base", "--is-ancestor", tip, held) is not None:
            return []
    body = sdlc._git(main, "show", "-s", "--format=%B", pushed)
    said = (sdlc.metrics.parse_trailers(body) or {}).get("base")
    now = c.tip if _held_here(main, c.tip) else c.trunk
    since = sdlc._git(main, "merge-base", tip, now) or ""
    if said and _same_change(main, (said, ours), (since, tip)):
        return []
    listed = sdlc._git(main, "log", "--format=%h %s", "--cherry-pick", "--right-only",
                       f"{ours}...{tip}", "--not", now) or tip  # fmt: skip
    back = sdlc._git(main, "rev-parse", ours) or ours
    return [
        f"{pr} merged without work {c.branch} holds, which finishing would remove: "
        f"{'; '.join(listed.splitlines())}. Keep it on a branch of its own (`git -C {c.tree} "
        f"branch <name>`), put the change back to what merged with `git -C {c.tree} reset --keep "
        f"{back}`, and close again; then open a change for it and `git cherry-pick` those commits "
        "there"
    ]


UNCOUNTED = "so release, the retrospective and the metrics won't count the change"


def _finish(c: _Close) -> int:
    """Tidy up a change GitHub has merged: check that nothing on its branch stayed behind and the
    shape it merged in, bring the base branch here to the remote's, put the change's branch on its
    merged commit, then mirror it, open its deploy, and remove its worktree and branch as a local
    close does. It commits nothing, pushes nothing and forces nothing, runs only the deploy and
    the cleanup a yes named, and a rerun picks up where a stop left it."""
    refusals = _local_ahead(c) + ([] if c.entry.get("landed") else _open_deploys(c))
    if refusals := refusals + _unmerged(c):
        return _refuse(c, *refusals)
    if not c.tidy and (why := _merged_shape(c)):
        _save(c, seen=_seen(c.answer, problem="shape"))
        return _refuse(
            c, f"{why}, {UNCOUNTED}. Nothing here was changed. `sdlc.py close {_number(c)} "
               "--unrecorded` archives it and removes its worktree and branch, and says so on "
               "nothing else",
        )  # fmt: skip
    now = _plans(c)
    ran = _commands(now)
    if not _agreed(c, ran):
        named = " and ".join(v for v in ran.values() if v) or "none"
        return _refuse(
            c,
            f"{c.trunk} came with another deploy or cleanup than the last yes named (now {named}): "
            "close again, and it asks with the new one",
        )
    if (more := _approving(c, ran)) and (err := _save(c, **more)):
        return _refuse(c, err)
    c.deploy, c.wipe = now["deploy"], now["cleanup"]
    c.report.update({k: v for k, v in now.items() if v})
    c.plan = {"on": False, "remote": c.remote, "branch": c.trunk,
              "off_because": "GitHub has it already"}  # fmt: skip
    c.report["push"] = c.plan
    c.start = sdlc.BASE_REF + c.branch
    c.sha = sdlc._git(c.main, "rev-parse", "--short", c.branch) or "?"
    try:
        return _run_close_steps(c, _finish_steps(c))
    finally:
        _let_deploy_go(c)


def _finish_steps(c: _Close) -> list[tuple[str, object]]:
    return [
        ("merge", _step_take_base),
        ("verify", _step_unrecorded if c.tidy else _step_shape),
        ("archive", _step_archive),
        ("record landing", _step_record_landing),
        ("remove worktree", _step_remove_worktree),
        ("delete branch", _step_delete_branch),
    ]


def _step_take_base(c: _Close) -> str | None:
    if not c.entry.get("landed") and (held := _open_deploys(c)):
        return "; ".join(held)
    return _move_base(c)


def _step_shape(c: _Close) -> str | None:
    # Read again right before the branch moves: a session may have committed there since.
    if left := _unmerged(c):
        return left[0]
    # The branch goes to the commits that landed, whose folder is the same: `branch -d` then finds
    # it on the base branch, and nothing is forced.
    commit = f"{c.answer['sha']}^"
    if err := sdlc._git_err(c.tree, "reset", "-q", "--keep", commit):
        return f"{c.branch} couldn't be moved to its merged commit: {err}"
    sdlc._git(c.main, "update-ref", c.start, _landed_on(c) or c.tip)
    c.sha = sdlc._git(c.main, "rev-parse", "--short", commit) or "?"
    return _step_verify(c)


def _step_unrecorded(c: _Close) -> str | None:
    entry, sha = c.entry, c.answer.get("sha")
    # Before the checks: a commit made while they run is one they may not have seen.
    c.verified = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}")
    if left := _unmerged(c):
        return left[0]
    if _merged_shape(c) is None:
        return f"it merged as it was proposed, so nothing is lost: /sdlc:close {_number(c)} alone"
    parent = _landed_on(c)
    if parent is None:
        return f"{sha} isn't here to compare with what was proposed"
    tree, why = _replayed(c.main, entry["close"], entry["base"], parent)
    if why:
        return why
    if tree != sdlc._git(c.main, "rev-parse", f"{sha}^{{tree}}"):
        return (
            f"what merged isn't what close proposed: read `git diff {entry['pushed'][:10]} "
            f"{sha[:10]}`, keep what you need, then remove {c.tree} and {c.branch} by hand"
        )
    c.report["unrecorded"] = f"its commits aren't on {c.trunk}'s line, {UNCOUNTED}"
    return None


def _step_record_landing(c: _Close) -> str | None:
    # In the lock's one hold, the deploy first: a rerun that finds `landed` never writes it again,
    # and one that finds only the deploy's entry leaves that as it is (448 R8).
    if c.entry.get("landed"):
        return None
    if c.deploy and c.branch not in sdlc.deploy_record(c.main):
        _note_deploying(c)
    return _save(c, landed=c.answer["sha"], seen=_seen(c.answer))


def _landed_drop(c: _Close) -> str:
    """The refusal for a dropped change whose pull request merged, with the command that undoes the
    drop: back to the parent of the commit that recorded it, the first one when a second /sdlc:drop
    reworded it, never to the commit proposed. The branch then holds everything shipped, and
    `_unmerged()` compares that with what merged. A commit made since the drop would go with it, so
    each that isn't the change's folder alone is listed, to be kept first."""
    main, branch = c.main, c.branch
    folder = f"{sdlc.work_rel(main)}/{branch}"
    intent = f"{folder}/intent.md"
    drop = None
    for sha in (sdlc._git(main, "log", "--format=%H", branch, "--", intent) or "").splitlines():
        text = sdlc._git(main, "show", f"{sha}:{intent}") or ""
        if sdlc.frontmatter_list(text, "stage") != ["dropped"]:
            break
        drop = sha
    landed = f"its pull request merged, so {branch} landed and isn't a drop: "
    again = f"then /sdlc:close {_number(c)}"
    if drop is None:
        return (
            f"{landed}the drop was never committed, so undo the edit to {intent} in {c.tree}, "
            f"{again}"
        )
    undo = f"`git -C {c.tree} reset --keep {sdlc._git(main, 'rev-parse', f'{drop}^')}`, {again}"
    since = sdlc._git(
        main, "log", "--format=%h %s", f"{drop}..{branch}", "--", ".", f":(exclude){folder}"
    )
    if not since:
        return f"{landed}undo it with {undo}"
    return (
        f"{landed}undoing it takes the commits made since: {'; '.join(since.splitlines())}. Keep "
        f"them on a branch of their own first (`git -C {c.tree} branch <name>`), then undo it with "
        f"{undo}"
    )


def _close_dropped(c: _Close) -> int:
    """Close a dropped change that has a pull request: withdraw it, with the drop's reason, then
    record the drop as `_close_here()` does. A merged one landed, so it is no drop."""
    unread = None if c.unavailable else _read_proposal(c)  # said below, with the rest
    entry = c.entry or {}
    said = (c.answer or {}).get("state") or ("unknown" if unread else None)
    if c.unavailable or said == "unknown":
        why = c.unavailable or "GitHub couldn't be read"
        return _refuse(c, f"{c.branch}'s pull request can't be withdrawn: {why}. Close again")
    if said == "merged":
        return _refuse(c, _landed_drop(c))
    c.state = said
    c.report["state"] = sdlc.run_records.proposal_state(entry, said, False)
    if c.check_only:
        c.report.update(asks=True, question=_question(c, "drop"))
    elif said != "closed" and _checkout_refusals(c) is False and not c.report["refusals"]:
        text = (c.folder / "intent.md").read_text(encoding="utf-8")
        reason = sdlc.first_paragraph(sdlc._body_of(text), sdlc.DROPPED)
        gone = sdlc.tracker(c.main, c.cfg).propose({
            "branch": c.branch, "base": c.trunk, "title": None, "body": None,
            "sha": entry.get("close"), "withdraw": f"{c.branch} was dropped: {reason}",
        })  # fmt: skip
        if gone["error"]:
            return _refuse(c, f"its pull request wasn't withdrawn: {gone['error']}. Close again")
        # None open to withdraw, where one was just read: it was closed, or it merged, since.
        if gone["number"] is None and said is not None:
            if why := _read_proposal(c):
                return _refuse(c, why)
            if c.answer["state"] == "merged":
                return _refuse(c, _landed_drop(c))
        c.report["done"].append("withdraw pull request")
    c.report["refusals"] = []  # `_close_here()` finds every one again
    return _close_here(c)


# ------------------------------------------------ the question


def _question(c: _Close, step: str) -> str:
    """The question close's WAIT asks for this run, word for word: everything the run does, and,
    while the change isn't merged, everything a later run does without asking again."""
    b, base, remote, n = c.branch, c.trunk or c.cfg["git"]["base"], c.remote, _number(c)
    pr = f"#{(c.entry or {}).get('number')}"
    tidy = "archive it to its GitHub issue, remove its worktree and delete its branch"
    named = _named(c.fold) if c.fold else ""
    shipped = " and with what was shipped since" if step == "fold again" else ""
    later = (
        f"then, on a later /sdlc:close {n}, bring that branch up to date with a leased push if "
        f"{base} has moved, or, once merged, fast-forward {base}, {tidy}"
    )
    asked = {
        "propose": (
            f'Propose {b}: push its branch with its "Close {b}" commit to {remote} and open a pull '
            f"request into {base}, which GitHub merges by rebase once its rules pass; {later}"
        ),
        "again": (
            f"Propose {b} again: push what was shipped since to its branch on {remote} with a "
            f"lease and update {pr}, which GitHub merges by rebase once its rules pass; {later}"
        ),
        "fold": (
            f"Fold what others pushed to {b}'s branch on {remote} into its own commit, none of "
            f"them gated or reviewed here: {named}; then bring the branch up to date with "
            f"{base}{shipped}, push it with a lease and update {pr}, which GitHub merges by "
            f"rebase once its rules pass; {later}"
        ),
        "wait": f"Keep {b} waiting on {pr}; {later}",
        "finish": f"Finish {b}, merged as {pr}: fast-forward {base} to {remote}'s, {tidy}",
        "unrecorded": (
            f'Finish {b} without its record: {pr} merged without its own "Close {b}" commit, '
            f"{UNCOUNTED}. Fast-forward {base} to {remote}'s, {tidy}"
        ),
        "drop": (
            f"Close dropped {b}: withdraw {pr if pr != '#None' else 'any pull request it has'}, "
            f"archive it to its GitHub issue and close it as not planned, record a "
            f'"Drop {b}" commit on {base} that changes no files, then remove its worktree and '
            "delete its branch"
        ),
    }[step.removesuffix(" again")]
    if step == "drop":
        push = _push_plan(c.main, c.cfg, "close")
        asked += f", then push {base} to {push['remote']}" if push["on"] else ""
        wipe = _cleanup_plan(c.cfg, c.cfg, n)
        ran = {"deploy": None, "cleanup": wipe["command"] if wipe and wipe["runs"] else None}
    else:
        ran = _commands(c.shown)
    if ran["deploy"]:
        asked += f", then run its deploy {ran['deploy']} from the main checkout"
    if ran["cleanup"]:
        asked += f", then run {ran['cleanup']}"
    return f"{asked}? (yes / no)"


def _covered(c: _Close, again: bool) -> bool:
    """Whether the yes that proposed the change covers this run whole: the same change, with the
    deploy and the cleanup that yes named. `--unrecorded` is always a question of its own, and so
    is every fold (`_agreed()`)."""
    return (
        not c.tidy
        and sdlc.proposals(c.main).get(c.branch, {}).get("number") is not None
        and _agreed(c, _commands(c.shown))
        and (again or c.state != "stale")
    )


def _check_pr(c: _Close) -> int:
    """`--check` for a change that lands through a pull request: every refusal the run would give
    that can be read without fetching the base branch, then its question, whether it needs asking
    (`asks`), and the question's preview."""
    report, table = c.report, sdlc.run_records.PROPOSAL_LIFECYCLE
    if c.state == "closed":
        report["asks"] = False
        return _say_closed(c)
    proposing = c.state is None or c.state in table["refreshes"]
    again = not _shipped_again(c)
    if proposing:
        report["refusals"] += _proposal_refusals(c)
        step = "again" if c.state else "propose"
        names = ["commit", "push branch", "pull request"]
        if c.fold:
            step, names = "fold" if again else "fold again", ["fold", *names]
            report["fold"] = {"tip": c.fold["tip"], "commits": [
                {k: v for k, v in f.items() if k != "email"} for f in c.fold["commits"]
            ]}  # fmt: skip
    elif c.state == "proposed":
        report["refusals"] += _foreign_commits(c)
        step, names = "wait", []
        _say_next(c)
    else:
        report["refusals"] += _local_ahead(c)
        report["refusals"] += [] if c.entry.get("landed") else _open_deploys(c)
        report["refusals"] += _unmerged(c)
        held = _held_here(c.main, c.tip, c.answer.get("sha"))
        wrong = _merged_shape(c, trees=False) if held else None
        if wrong and not c.tidy:
            report["refusals"].append(f"{wrong}, {UNCOUNTED}. `sdlc.py close {_number(c)} "
                                      "--unrecorded` finishes it")  # fmt: skip
        step = "unrecorded" if c.tidy else "finish"
        names = [name for name, _ in _finish_steps(c)]
    ran = _commands(c.shown)
    if not proposing and c.state != "proposed":
        names += [name for name, command in ran.items() if command]
    report.update({k: v for k, v in c.shown.items() if v})
    report["skipped"] = [f"{name} (--check)" for name in names]
    if report["refusals"]:
        return _emit(report, 1)
    lines = []
    if proposing:
        title, body = _pr_text(c)
        report["pr"] = {**report.get("pr", {}), "title": title, "body": body}
        lines = [title, "", *body.splitlines()]
    elif c.state == "proposed":
        lines = [report["next"]]
    # First, so a long pull request never cuts them off.
    folds = [
        f"Folded into the change: {f['author']}: {f['subject']} "
        f"({', '.join(map(_one_line, f['paths']))})"
        for f in (c.fold or {}).get("commits", [])
    ]
    if moves := [*folds, *_base_moves(c)]:
        lines = [*moves, *([""] if lines else []), *lines]
    report["asks"] = not _covered(c, again)
    if report["asks"]:
        report["question"] = _question(c, step)
        report["approves"] = _commands_key(ran, c.fold)
        report["preview"] = sdlc._preview_cut("\n".join(lines), None)
    return _emit(report, 0)


def _base_moves(c: _Close) -> list[str]:
    """What this run and the one that finishes the change do to the main checkout, for the preview:
    that the base branch moves, when it does now, and each file its moves delete from the disk,
    the change's own and a fixup's among them, since the run that lands those asks nothing.
    `deletes` holds them, with `unknown` beside them while the remote's base branch isn't
    fetched."""
    moves = c.state != "proposed" and sdlc._git(c.main, "rev-parse", c.trunk) != c.tip
    held = _held_here(c.main, c.tip)
    since = sdlc._git(c.main, "merge-base", c.trunk, c.branch) or c.trunk
    found = [_ff_deletions(c.main, c.tree, since, c.branch)]
    found += [_ff_deletions(c.main, c.tree, c.trunk, c.tip)] if moves and held else []
    gone = {key: sorted({p for each in found for p in each.get(key, [])})
            for key in ("ignored", "other")}  # fmt: skip
    gone["other"] = sorted({*gone["other"], *(c.fold["deletes"] if c.fold else [])})
    # Another change's removal of a file this one ignores is the one deletion, said once.
    gone["other"] = [p for p in gone["other"] if p not in gone["ignored"]]
    unknown = [each["unknown"] for each in found if "unknown" in each]
    said = [f"{c.trunk} moves to {c.remote}'s {c.tip[:10]}."] if moves and held else []
    if moves and not held:
        unknown.append(f"{c.remote}'s {c.trunk} isn't fetched yet")
        said = [f"{c.trunk} moves to {c.remote}'s {c.tip[:10]}, not fetched yet, so what others' "
                "changes there delete from the main checkout can't be listed."]  # fmt: skip
    if moves or any(gone.values()) or unknown:
        c.report["deletes"] = {**gone, **({"unknown": "; ".join(unknown)} if unknown else {})}
    for key, why in (("ignored", "now ignored"), ("other", "removed")):
        said += [f"Deleted from the main checkout ({why}): {_one_line(p)}" for p in gone[key]]
    return said


# ---------------------------------------------------------------- a release through a pull request
#
# `[git] land = "pr"` (534). The release commit is made off the checkout, on the base branch's tip,
# and pushed as `sdlc.RELEASE_BRANCH` alone; there is no local branch, and `sdlc.PROPOSED_REF` keeps
# it. No tag is made before GitHub has merged it, and none on a commit the remote's base branch
# doesn't hold. The finishing run runs no host command: what `prepare` printed is in the record.


class _ReleasePr:
    """What the steps of a release through a pull request share. It has the names of `_Close` that
    the readers of a checkout, its base branch and its remote ask for, so those serve both."""

    def __init__(
        self, main: Path, cfg: dict, land: str, check_only: bool, asked: str | None
    ) -> None:
        self.main, self.cfg, self.land, self.check_only = main, cfg, land, check_only
        self.asked = asked  # `--approved`: the plan its question named, a key
        self.trunk = cfg["git"]["base"] or ""
        self.remote = cfg["release"]["remote"]
        self.entry: dict | None = sdlc.release_proposal(main)
        self.answer: dict | None = None  # the tracker's reading of the pull request
        self.stands: str | None = None  # `run_records.release_state()`'s
        self.tip: str | None = None  # the base branch's commit on the remote
        self.remote_branch: str | None = None  # the release's branch on the remote
        self.plan = None  # `sdlc._Release`, what this run would make
        self.key = ""  # what a yes to this run covers, `_release_covers()`'s
        self.late: list[dict] = []  # what landed after the proposal and before its merge
        self.due: list[dict] = []  # the merged release's units whose tag isn't made
        self.leftover: dict | None = None  # the branch a closed one left, `_release_leftover()`'s
        self.report: dict = {
            "version": None, "next": None, "tag": None, "files": [], "changes": [], "notes": "",
            "refusals": [], "done": [], "skipped": [], "undo": None, "land": "pr",
        }  # fmt: skip

    @property
    def fresh(self) -> bool:
        """Whether no release in flight counts for this run: none was proposed, or its pull request
        was closed unmerged. A first run that stopped before opening one still counts."""
        begins = sdlc.run_records.RELEASE_LIFECYCLE["begins"]
        return self.entry is None or (
            self.stands in begins and self.entry.get("number") is not None
        )


def _release_pr(r: _ReleasePr, refused: list[str], plan, flags: tuple) -> int | None:
    """Take the release one step further through its pull request, or with `--check` say what that
    step is and ask its question, writing nothing, not even a fetch. None when it is a local
    release after all: the key says `local`, and nothing is in flight.

    One run: refuse what this checkout or the tracker can't do, read the pull request, fetch the
    base branch, and act on `run_records.release_state()`. `plan(version, unit)` is
    `sdlc._release_plan()`'s, asked only while the release isn't merged, when the version files
    here say what it holds; a bare run asks for the `flags` it was proposed with."""
    table = sdlc.run_records.RELEASE_LIFECYCLE
    unknown = (
        f"[git] land is {r.land!r} on {r.trunk}, and release knows only "
        f"{' and '.join(sdlc.LAND_MODES)}: set one, commit it, and release again"
    )
    if r.entry is None and r.land not in sdlc.LAND_MODES:
        refused = [*refused, unknown]
    if refused := refused or _release_tracker(r):
        return _refuse(r, *refused)
    if why := _read_release(r):
        return _refuse(r, why)
    said = (r.answer or {}).get("state")
    r.stands = sdlc.run_records.release_state(r.entry, said, False)
    if r.stands in table["begins"] and r.land != "pr":
        if r.land != sdlc.LAND_MODES[0]:
            return _refuse(r, unknown)
        r.leftover = _release_leftover(r)
        return None
    if why := _read_base(r):
        return _refuse(r, why)
    if r.stands in table["finishes"]:
        r.report["state"] = r.stands
        return _finish_release(r)
    asked = (r.entry or {}).get("asked") or {}
    if not r.fresh and flags == (None, None):
        flags = (asked.get("version"), asked.get("unit"))
    r.plan = plan(*flags)
    r.plan.asked = {"version": flags[0], "unit": flags[1]}
    r.plan.proposed = True
    r.plan.report.update({k: r.report[k] for k in ("land", "pr") if k in r.report}, undo=None)
    r.report = r.plan.report
    r.key = _release_covers(r, _release_units(r.plan))
    entry = r.entry or {}
    moved = (r.tip, r.key) != (entry.get("base"), entry.get("approved"))
    moved = moved or sdlc.release_unfinished(entry)
    r.stands = sdlc.run_records.release_state(r.entry, said, moved)
    r.report["state"] = r.stands
    if "push" in r.report:
        # The base branch goes through the pull request: only the tag is ever pushed.
        r.report["push"] = {k: v for k, v in r.report["push"].items()
                            if k not in ("branch", "unpushed")}  # fmt: skip
    if r.stands in table["begins"] or r.stands in table["refreshes"]:
        return _propose_release(r)
    return _wait_release(r)


# ------------------------------------------------ what a release reads


def _release_tracker(r: _ReleasePr) -> list[str]:
    """What this repo lacks for a release's pull request: a tracker with both methods that can run
    here, and a remote."""
    target = r.cfg["archive"]["target"]
    found = sdlc.tracker(r.main, r.cfg)
    if not (hasattr(found, "propose") and hasattr(found, "proposal")):
        why = "is proposed already" if r.entry else 'goes through one, by [git] land = "pr"'
        return [f"this release {why}, which needs a tracker that opens pull requests, and "
                f"archive.target {target!r} doesn't: set that to github"]  # fmt: skip
    if why := sdlc.archive_unavailable(r.main, r.cfg):
        return [f"no pull request can be opened or read from here: {why}"]
    if sdlc._git(r.main, "remote", "get-url", r.remote) is None:
        return [f"no remote {r.remote!r} to push {sdlc.RELEASE_BRANCH} to: set release.remote"]
    return []


def _read_release(r: _ReleasePr) -> str | None:
    """Read the release's pull request into `r.answer`, and what it said into the record: why it
    can't be read, or None. A first run that stopped between opening it and recording it finds it
    by the branch, and takes it as its own only when its head is the commit release made. One that
    merged with the commit a remake was about to replace is that commit's release (`was`)."""
    entry = r.entry or {}
    ref = entry.get("number") or (sdlc.RELEASE_BRANCH if entry else None)
    if ref is None:
        return None
    answer = sdlc.tracker(r.main, r.cfg).proposal(ref)
    if entry.get("number") is None:
        ours = answer["state"] in ("open", "merged") and answer["head"] == entry.get("commit")
        if not ours:
            return None
        r.entry = {**entry, "number": answer["number"], "url": answer["url"]}
    elif answer["state"] == "unknown":
        return (
            f"couldn't read pull request #{ref}: {answer['why']}. Nothing was changed; release "
            "again once it can be read"
        )
    was = entry.get("was") or {}
    if answer["state"] == "merged" and answer["head"] == was.get("commit"):
        r.entry = {**r.entry, **was, "was": None}
    if not answer["auto_merge"]:
        # GitHub gives its reason only as auto-merge is asked for.
        answer = {**answer, "why": answer["why"] or (entry.get("seen") or {}).get("why")}
    r.answer = answer
    r.report["pr"] = {k: v for k, v in answer.items() if k not in ("state", "head", "sha")}
    return None if r.check_only else _save_release(r, seen=_seen(answer))


def _release_units(rel) -> list[dict]:
    """Each unit `rel` releases as the record keeps it."""
    units = []
    for p in rel.picks:
        unit = p["unit"]
        log = [unit["changelog"]] if unit["changelog"] else []
        units.append({
            **{k: p[k] for k in ("name", "version", "next", "tag", "notes")},
            "files": [*unit["version_files"], *log], "paths": unit["paths"],
            "after_bump": p.get("after_bump"), "prepare": p.get("prepare"),
        })  # fmt: skip
    return units


# What of a unit a yes names: its paths and what `prepare` printed are kept beside it.
COVERED = ("name", "version", "next", "tag", "notes", "files", "after_bump", "prepare")


def _release_covers(r: _ReleasePr, units: list[dict]) -> str:
    """The key of what a yes to this run covers: the plan, the branch its pull request goes into,
    where its tag goes, and each change that landed too late for it. "" with nothing planned, which
    no yes gives."""
    if not units:
        return ""
    push = _push_plan(r.main, r.cfg, "release")
    named = {"units": [{k: u[k] for k in COVERED} for u in units], "base": r.trunk,
             "remote": r.remote, "push": push["on"]}  # fmt: skip
    return _commands_key({**named, **({"late": r.late} if r.late else {})})


def _release_agreed(r: _ReleasePr) -> bool:
    """Whether a yes covers this run: the one just given, by its key, or the one the record keeps. A
    release with none in flight goes ahead without a key, as a local one does, and never on
    another plan's."""
    if r.asked == r.key:
        return True
    return r.asked is None if r.fresh else r.entry.get("approved") == r.key


# ------------------------------------------------ what a release refuses


def _release_foreign(r: _ReleasePr) -> list[str]:
    """The refusal for a commit on `sdlc-release` that release didn't push, listed; it also sets
    `r.remote_branch`, the one commit the push's lease names. With no release in flight, the commit
    its ref names is release's own too: a closed one's, left there by the local release after it."""
    entry, branch = r.entry or {}, sdlc.RELEASE_BRANCH
    r.remote_branch, why = _remote_tip(r, branch)
    if why:
        return [why]
    sha, pushed = r.remote_branch, entry.get("pushed")
    if not entry:
        pushed = sdlc._git(r.main, "rev-parse", "--verify", "-q", sdlc.PROPOSED_REF + branch)
    if sha in (None, entry.get("commit"), pushed):
        return []
    said, back = _others_commits(r, branch, sha, pushed)
    return [
        f"{branch} on {r.remote} holds commits release didn't push, which it never overwrites: "
        f"{said}. Keep what you want of them on a branch of its own, then take them off "
        f"{r.remote} yourself with `{back}`, and release again"
    ]


def _release_unready(r: _ReleasePr) -> list[str]:
    """Everything that stops the release from being proposed or made again, read before a file is
    written: the plan the person saw must be the plan of what the remote holds."""
    ahead = _local_ahead(r)
    found = ahead + _release_foreign(r)
    if not ahead and sdlc._git(r.main, "rev-parse", f"refs/heads/{r.trunk}") != r.tip:
        found.append(
            f"{r.trunk} is behind {r.remote}'s: `git pull --ff-only {r.remote} {r.trunk}`, and "
            "release again"
        )
    # Once the commit is made its new files leave the disk, so one that is there alone would have
    # its only copy in the pull request.
    if files := r.report["files"]:
        held = sdlc._git(r.main, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *files)
        known = set((held or "").split("\0"))
        if loose := [f for f in files if f not in known and (r.main / f).exists()]:
            found.append(
                f"{', '.join(loose)} isn't committed on {r.trunk}, and the release would take it "
                "off the disk: commit it there or move it away, and release again"
            )
    if why := _no_rebase_merge(r):
        found.append(why)
    return found


# ------------------------------------------------ proposing a release, or making it again


def _propose_release(r: _ReleasePr) -> int:
    """Make the release commit on the base branch's tip and open its pull request, or bring the
    open one up to date. The record is written before the push and after each step past it, so a
    rerun goes on from any stop, and a commit already made for this base and this plan is the one
    that goes. It is written before the ref moves too: until it names the leftover a closed release
    left, the ref alone does (`_release_foreign()`), and a rerun moves a ref a stop left behind
    (557)."""
    entry = r.entry or {}
    r.report["refusals"] += _release_unready(r)
    made = (entry.get("base"), entry.get("approved")) == (r.tip, r.key)
    made = made and _held_here(r.main, entry.get("commit"))
    edits = [] if made else sdlc._release_edits(r.plan)
    if r.report["refusals"] and not r.check_only:
        return _refuse(r)
    if r.check_only:
        names = [*(name for name, _ in edits), *([] if made else ["commit"])]
        return _ask_release(r, [*names, "push branch", "pull request"])
    if not _release_agreed(r):
        return _refuse(r, "this isn't the release the last yes named: run /sdlc:release again, "
                          "which shows what changed and asks")  # fmt: skip
    begun = {"number": None, "url": None, "told": None, "seen": {}} if r.fresh else {}
    if why := _save_release(r, **begun) if made else _make_release(r, edits, begun):
        return _refuse(r, why)
    commit, branch = r.entry["commit"], sdlc.RELEASE_BRANCH
    if err := sdlc._git_err(r.main, "update-ref", sdlc.PROPOSED_REF + branch, commit):
        return _refuse(r, f"the release's commit is made, but its ref couldn't be moved to it: "
                          f"{err}. Nothing is lost: release again")  # fmt: skip
    if r.remote_branch != commit:
        if err := _push_change(r.main, r.remote, branch, commit, r.remote_branch, r.trunk):
            return _refuse(r, f"pushing {branch} failed: {err}. Nothing is lost: release again "
                              "once the cause is fixed", *_release_foreign(r))  # fmt: skip
        r.report["done"].append("push branch")
    if err := _save_release(r, pushed=commit, was=None):
        return _refuse(r, err)
    return _tell_release(r)


def _make_release(r: _ReleasePr, edits: list, begun: dict) -> str | None:
    """Edit the files in the main checkout, as a local release does, make the commit from them, put
    the checkout back, and record it: why not, or None."""
    report, entry = r.report, r.entry or {}
    for i, (name, step) in enumerate(edits):
        if err := step():
            report["skipped"] = [n for n, _ in edits[i:]]
            return f"{name} failed: {err}"
        report["done"].append(name)
    # What `after_bump` staged of the person's own (`git add -A`) is never proposed, nor deleted.
    swept = [f for f in report["files"] if f in r.plan.strays and f not in r.plan.created]
    if swept:
        sdlc._restore_release(r.plan)
        return (f"after_bump staged {', '.join(swept)}, which was here untracked before the "
                "release: commit it, ignore it or move it away, or have the command stage only its "
                "own files, and release again")  # fmt: skip
    commit, why = _release_commit(r)
    sdlc._restore_release(r.plan, built=not why)
    if why:
        return why
    report["done"].append("commit")
    # GitHub may still merge the commit this one replaces, until the push.
    kept = ("commit", "base", "subject", "plan", "approved")
    was = entry.get("was")
    if not begun and entry.get("pushed") and entry["pushed"] == entry["commit"]:
        was = {k: entry[k] for k in kept}
    units = _release_units(r.plan)
    for unit, holder in zip(units, r.plan.holders, strict=True):
        unit["prepared"] = holder.get("prepared")
    return _save_release(
        r, **begun, base=r.tip, commit=commit, pushed=r.remote_branch, subject=r.plan.subject,
        plan=units, approved=r.key, asked=r.plan.asked, was=was,
    )  # fmt: skip


def _release_commit(r: _ReleasePr) -> tuple[str, str | None]:
    """(the release commit on the base branch's tip, why not): the files as the edits left them, in
    an index of its own, so the base branch here never moves and no hook of its commits runs."""
    report = r.report
    if sdlc._git(r.main, "rev-parse", "HEAD") != r.tip:
        return "", (f"{r.trunk} moved while the release's commands ran, so its files were put "
                    "back: release again")  # fmt: skip
    with tempfile.TemporaryDirectory(prefix="sdlc-release-") as tmp:
        env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
        # Forced: a file `after_bump` staged goes in as a local release takes it, ignored or not.
        for args in (["read-tree", r.tip], ["add", "-f", "--", *report["files"]], ["write-tree"]):
            made = _git_bytes(r.main, *args, env=env)
            if made.returncode:
                break
    if not made.returncode:
        tree = made.stdout.decode("utf-8").strip()
        said = ("-m", r.plan.subject, "-m", report["notes"])
        made = _git_bytes(r.main, "commit-tree", tree, "-p", r.tip, *said)
    if made.returncode:
        return "", f"commit failed: {made.stderr.decode('utf-8', 'replace').strip()}"
    return made.stdout.decode("utf-8").strip(), None


def _tell_release(r: _ReleasePr) -> int:
    """Open or update the pull request for the commit just pushed, and record it."""
    entry, report = r.entry, r.report
    body = (
        f"Merge it with *Rebase and merge*. The next `/sdlc:release` then tags the merged commit "
        f"{_tags_of(entry['plan'])}: a squash or a merge commit leaves the tag to be made by hand."
        f"\n\n{report['notes']}\n"
    )
    fresh = entry.get("told") != r.key
    said = sdlc.tracker(r.main, r.cfg).propose({
        "branch": sdlc.RELEASE_BRANCH, "base": r.trunk, "sha": entry["commit"],
        "title": entry["subject"] if fresh else None,
        "body": body[: sdlc.ISSUE_LIMIT] if fresh else None,
    })  # fmt: skip
    if said["error"]:
        return _refuse(r, f"{sdlc.RELEASE_BRANCH} is pushed, but its pull request isn't up to "
                          f"date: {said['error']}. Nothing is lost: release again")  # fmt: skip
    pr = {k: said[k] for k in ("number", "url", "auto_merge", "why")}
    seen = {"state": "open", "head": entry["commit"], "sha": None, **pr}
    err = _save_release(r, number=pr["number"], url=pr["url"], told=r.key, seen=_seen(seen))
    if err:
        return _refuse(r, err)
    report["done"].append("pull request")
    r.stands = sdlc.run_records.release_state(r.entry, "open", False)
    report.update(state=r.stands, pr={**report.get("pr", {}), **pr})
    return _said_waiting(r)


def _said_waiting(r: _ReleasePr) -> int:
    """Report a release that waits: what moves it on, GitHub by itself or a person, and that it has
    no tag yet."""
    tags = _tags_of(r.entry["plan"])
    if r.report["pr"].get("auto_merge"):
        how = "GitHub merges it once the repo's rules pass"
    else:
        how = f"auto-merge is off: once it is approved and its checks pass, {sdlc.BY_HAND_MERGE}"
    r.report["then"] = f"No tag was made yet. {how}; then /sdlc:release tags its commit {tags}"
    return _emit(r.report, 0)


def _wait_release(r: _ReleasePr) -> int:
    """Say how the pull request stands: nothing here waits on release, so nothing is made."""
    if why := _release_foreign(r):
        return _refuse(r, *why)
    if r.check_only:
        r.report.update(asks=False, question=None, preview=None, approves=None)
    return _said_waiting(r)


# ------------------------------------------------ once a release has merged


def _merged_wrong(r: _ReleasePr) -> str | None:
    """How the release merged, when it isn't as it was proposed, or None: one commit with one
    parent and the release's own subject, which a squash of one commit adds `(#N)` to, from the
    commit release pushed and holding the files it proposed. `--check` leaves the files out, since
    working them out writes to git's object store."""
    main, entry, sha = r.main, r.entry, r.answer["sha"]
    pr = f"#{entry['number']}"
    parents = (sdlc._git(main, "rev-list", "--parents", "-n", "1", sha) or "").split()[1:]
    subject = sdlc._git(main, "show", "-s", "--format=%s", sha)
    if len(parents) != 1:
        return f"{pr} was merged with a merge commit ({sha[:10]} {subject!r})"
    if r.answer["head"] != entry["commit"]:
        return (f"{pr} merged with {str(r.answer['head'])[:10]} as its head, which isn't the "
                "commit release pushed")  # fmt: skip
    if subject != entry["subject"]:
        return f"{pr} was squashed into another commit ({sha[:10]} {subject!r})"
    if r.check_only:
        return None
    tree, why = _replayed(main, entry["commit"], entry["base"], parents[0])
    if why:
        return why
    if tree != sdlc._git(main, "rev-parse", f"{sha}^{{tree}}"):
        return f"{sha[:10]} on {r.trunk} doesn't hold the files {pr} proposed"
    return None


def _landed_late(r: _ReleasePr) -> list[dict]:
    """Each change that landed after the release was proposed and before it merged, so its changelog
    and notes lack it: its name, impact and note, and the tags of the units it touches. One that
    touches no released unit is another release's."""
    github = sdlc.ids_mode(r.main, r.cfg) == "github"
    found = []
    for rec in sdlc.closed_changes(r.main, r.entry["base"], f"{r.answer['sha']}^"):
        paths = sdlc.change_paths(r.main, rec) if any(u["name"] for u in r.entry["plan"]) else []
        tags = [u["tag"] for u in r.entry["plan"]
                if not u["name"] or sdlc.risk_paths(paths, u["paths"])]  # fmt: skip
        if tags:
            found.append({"name": rec["name"], "impact": rec["impact"] or "no impact", "tags": tags,
                          "note": sdlc.release_note(rec, github)})  # fmt: skip
    return found


def _notes_of(r: _ReleasePr, unit: dict) -> str:
    """A unit's notes for its tag: the approved ones, with each late change's in its group."""
    return sdlc.late_notes(unit["notes"], [c for c in r.late if unit["tag"] in c["tags"]])


def _said_late(r: _ReleasePr) -> str:
    """The late changes, each with its impact, and any unit whose bump they are over."""
    said = ", ".join(f"{c['name']} ({c['impact']})" for c in r.late)
    said += ", which landed after it was proposed, so its changelog lacks "
    said += "them" if len(r.late) > 1 else "it"
    for unit in r.entry["plan"]:
        impacts = [c["impact"] for c in r.late if unit["tag"] in c["tags"]]
        needs = sdlc.next_version(unit["version"], impacts)[1]
        if needs and sdlc._semver(needs) > sdlc._semver(unit["next"]):
            said += f" (their impact is higher than {unit['tag']}'s bump, which would be {needs})"
    return said


def _release_landed(r: _ReleasePr) -> list[str]:
    """What stops a merged release from being tagged, and with none, `r.due`, `r.late` and the key
    of what a yes must cover. `--check` never fetches, so of a merge this repo doesn't hold yet it
    finds nothing, and the run does."""
    main, entry, sha = r.main, r.entry, r.answer["sha"]
    r.due, r.late = entry["plan"], []
    r.key = _release_covers(r, entry["plan"])
    if ahead := _local_ahead(r):
        return ahead
    if not _held_here(main, sha):
        return [] if r.check_only else [
            f"GitHub says #{entry['number']} merged as {sha}, which {r.remote}'s {r.trunk} "
            "doesn't hold"
        ]  # fmt: skip
    if _held_here(main, r.tip) and sha not in (
        sdlc._git(main, "rev-list", "--first-parent", f"{sha}^..{r.tip}") or ""
    ):
        return [f"{sha[:10]} isn't on {r.trunk}'s own line, so no tag may name it"]
    tags = [u["tag"] for u in entry["plan"]]
    at = {t: sdlc._git(main, "rev-parse", "-q", "--verify", f"refs/tags/{t}^{{commit}}")
          for t in tags}  # fmt: skip
    if others := [t for t, commit in at.items() if commit not in (None, sha)]:
        return [f"{' and '.join(others)} names another commit than {sha[:10]}, which #"
                f"{entry['number']} merged as: `git tag -d` it if it is wrong, and release again"
                ]  # fmt: skip
    r.due = [u for u in entry["plan"] if at[u["tag"]] is None]
    # With every tag made, nothing is left to list: what a yes named, if one did, stands.
    r.late = _landed_late(r) if r.due else entry.get("late") or []
    r.key = _release_covers(r, entry["plan"])
    if not r.due or not (why := _merged_wrong(r)):
        return []
    if not r.check_only:
        _save_release(r, seen=_seen(r.answer, problem="shape"))
    tag = " && ".join(
        "git tag -a " + shlex.join([u["tag"], "-m", u["tag"], "-m", _notes_of(r, u), sha])
        for u in r.due
    )
    late = f" It came with {_said_late(r)}: the command's notes list it." if r.late else ""
    return [f"{why}. Nothing was tagged and no branch moved.{late} If that commit is the release, "
            f"tag it yourself, and /sdlc:release does the rest: {tag}"]  # fmt: skip


def _finish_release(r: _ReleasePr) -> int:
    """Tag the release GitHub has merged: bring the base branch here to the remote's, tag the merged
    commit, never another, with the approved notes, push the tag when `git.push` names release, and
    remove the branch and the record. It runs no host command, and a rerun picks up where a stop
    left it, a tag that names the merged commit taken as made."""
    entry, report, main = r.entry, r.report, r.main
    units, sha = entry["plan"], r.answer["sha"]
    report["files"] = list(dict.fromkeys(f for u in units for f in u["files"]))
    report["push"] = {k: v for k, v in _push_plan(main, r.cfg, "release").items()
                      if k not in ("branch", "unpushed")}  # fmt: skip
    refusals = _release_landed(r)
    notes = [_notes_of(r, u) for u in units]
    if units[0]["name"]:
        report["units"] = [{**{k: u[k] for k in ("name", "version", "next", "tag")}, "notes": n}
                           for u, n in zip(units, notes, strict=True)]  # fmt: skip
        report["notes"] = "\n\n".join(f"{u['name']} {u['next']}:\n{n}"
                                      for u, n in zip(units, notes, strict=True))  # fmt: skip
    else:
        report.update({k: units[0][k] for k in ("version", "next", "tag")}, notes=notes[0])
    if refusals:
        return _refuse(r, *refusals)
    made: list[str] = []
    steps = [("fast-forward", partial(_move_base, r))]
    steps += [(sdlc._step_label(u, "tag"),
               partial(sdlc._make_tag, main, made, u["tag"], _notes_of(r, u), sha))
              for u in r.due]  # fmt: skip
    if r.check_only:
        pushes = ["push"] if report["push"]["on"] else []
        return _ask_release(r, [*(name for name, _ in steps), *pushes, "delete branch"])
    if not _release_agreed(r):
        why = f"{entry['subject']} merged with {_said_late(r)}" if r.late else (
            "where its tag goes isn't what the last yes named")  # fmt: skip
        return _refuse(r, f"{why}. Nothing was tagged: run /sdlc:release again, and it asks")
    if err := _save_release(r, approved=r.key, late=r.late):
        return _refuse(r, err)
    for i, (name, step) in enumerate(steps):
        if err := step():
            report["skipped"] = [n for n, _ in steps[i:]]
            return _refuse(r, f"{name} failed: {err}")
        report["done"].append(name)
    _note_release(r)
    _push_tags(r)
    _drop_release_branch(r)
    _forget_release(main, report)
    report["retro_due"] = sdlc.retro_due(main, r.cfg)
    return _emit(report, 0)


def _note_release(r: _ReleasePr) -> None:
    """Keep what `prepare` built for the proposal on each tag, only when the merged commit holds the
    very files it was built from: anything else on the base branch by then isn't in that build."""
    units = [u for u in r.entry["plan"] if u["prepare"]]
    if not units:
        return
    trees = [sdlc._git(r.main, "rev-parse", f"{c}^{{tree}}")
             for c in (r.entry["commit"], r.answer["sha"])]  # fmt: skip
    if trees[0] != trees[1]:
        r.report["prepared_stale"] = (
            f"{r.trunk} moved between the proposal and the merge, so what release.prepare built is "
            "of other files than the tag's: publish shows nothing prepared"
        )
        return
    for unit in units:
        holder = {"prepared": unit.get("prepared")}
        sdlc._note_prepared(r.main, unit["tag"], holder)
        if "note_error" in holder:
            r.report["note_error"] = holder["note_error"]


def _push_tags(r: _ReleasePr) -> None:
    """Push the release's tags, and never the base branch, when `git.push` names release. One the
    remote refuses is said, and publish pushes it."""
    plan = _push_plan(r.main, r.cfg, "release")
    if not plan["on"]:
        return
    for unit in r.entry["plan"]:
        if err := _push(r.main, r.remote, f"refs/tags/{unit['tag']}"):
            r.report["push_failed"] = f"{err}; /sdlc:publish pushes it"
            return
    r.report["done"].append("push")


def _drop_release_branch(r: _ReleasePr) -> None:
    """Delete the release's branch on the remote, unless GitHub did: with a lease naming the commit
    release itself pushed, so a commit anyone pushed there since is left and said. Called once a
    release has merged, and by the local release after a closed one, on a yes that named it."""
    if why := _release_foreign(r):
        r.report["branch_left"] = why[0]
    elif r.remote_branch:
        branch = sdlc.RELEASE_BRANCH
        if err := _push_change(r.main, r.remote, branch, "", r.remote_branch, r.trunk):
            r.report["branch_left"] = f"{branch} couldn't be deleted from {r.remote}: {err}"
        else:
            r.report["done"].append("delete branch")


def _release_leftover(r: _ReleasePr) -> dict | None:
    """The branch a proposal that ended unmerged left on the remote, as the local release after it
    is about to be made (543), or None with none there: `deletes`, the words its question adds,
    and `approves`, the key a yes to them gives back; or `why` it stays. Its `command` removes it,
    None when it couldn't be read. Deleted only when the commit there is release's own, GitHub said
    its pull request is closed (it has a `number`), and `git.push` names release."""
    entry, branch, remote = r.entry or {}, sdlc.RELEASE_BRANCH, r.remote
    foreign = _release_foreign(r)
    sha, number = r.remote_branch, entry.get("number")
    if sha is None and not foreign:
        return None
    left = {"branch": branch, "remote": remote, "sha": sha, "number": number}
    push, why, command = _push_plan(r.main, r.cfg, "release"), None, None
    if sha is None:
        why = " ".join(foreign[0].split())
    else:
        command = f"git push --force-with-lease={branch}:{sha} {remote} :refs/heads/{branch}"
        if foreign:
            # The remote's base isn't read on this path (`r.tip`), so the one here stands for it. A
            # push the record missed leaves release's own commit as its `commit` alone.
            ours = (entry.get("commit"), f"refs/heads/{r.trunk}")
            said, _ = _others_commits(r, branch, sha, entry.get("pushed"), *ours)
            why = (f"it holds commits release didn't push: {said}. Keep what you want of them on a "
                   "branch of its own first")  # fmt: skip
        elif number is None:
            why = "release knows no pull request of it, so none that GitHub says is closed"
        elif not push["on"]:
            why = push["off_because"]
    deletes = None if why else (
        f"delete {branch} from {remote}, where #{number}, closed without merging, left it"
    )  # fmt: skip
    approves = _commands_key(left) if deletes else None
    return {**left, "deletes": deletes, "why": why, "command": command, "approves": approves}


def _leave_proposal(r: _ReleasePr, report: dict) -> None:
    """End a proposal that never merged, its release now made here (543), in that release's
    `report`: delete the branch it left when the yes named that and `git.push` names release, else
    say why it stays and what removes it, and forget the proposal. Nothing here fails the release,
    which is made."""
    r.report, left, keep = report, r.leftover, None
    if left:
        why = left["why"] or "no yes named its deletion"
        agreed = left["approves"] is not None and r.asked == left["approves"]
        if agreed and _push_plan(r.main, r.cfg, "release")["on"]:
            _drop_release_branch(r)
            why = report.pop("branch_left", None)
            if why:  # read again: a commit pushed since is why, and the command names the tip now
                left = _release_leftover(r)
                why = left and (left["why"] or " ".join(why.split()))
        if why:
            entry = r.entry or {}
            # A run stopped between its push and recording it leaves `commit` alone.
            ours = [s for s in (entry.get("pushed"), entry.get("commit")) if s]
            keep = left["sha"] if left["sha"] in ours else next(iter(ours), None)
            where = "may still be" if left["command"] is None else "is still"
            report["branch_left"] = f"{left['branch']} {where} on {left['remote']}: {why}"
            if left["command"]:
                report["branch_left"] += f". Remove it with `{left['command']}`"
    _forget_release(r.main, report, keep)


def _save_release(r: _ReleasePr, **more) -> str | None:
    """Set the release's record, `r.entry` with `more` laid on: why not, or None. Under
    `_main_lock()`, by temp file and replace, so no reader sees half of it."""
    common = sdlc.git_common_dir(r.main)
    r.entry = {**(r.entry or {}), **more}
    if common is None:
        return "no git common dir to keep the release in"
    try:
        with _main_lock(r.main):
            sdlc._replace_json(common, common / sdlc.RELEASE_RECORD, r.entry)
    except OSError as e:
        return f"the release couldn't be recorded: {e}"
    return None


def _forget_release(main: Path, report: dict, keep: str | None = None) -> None:
    """Remove the release's record and its ref: a failure is said, never refused, since the release
    is over. With `keep`, release's own commit on a branch left on the remote, the ref stays on it,
    so the next proposal knows it for release's own (`_release_foreign()`)."""
    common = sdlc.git_common_dir(main)
    try:
        with _main_lock(main):
            if common:
                (common / sdlc.RELEASE_RECORD).unlink(missing_ok=True)
    except OSError as e:
        report["proposal_left"] = f"its record couldn't be removed: {e}"
    ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
    if keep:
        sdlc._git(main, "update-ref", ref, keep)
    elif sdlc._git(main, "rev-parse", "--verify", "-q", ref):
        sdlc._git(main, "update-ref", "-d", ref)


# ------------------------------------------------ a release's question


def _tags_of(units: list[dict]) -> str:
    return ", ".join(u["tag"] for u in units)


def _release_question(r: _ReleasePr) -> str:
    """The question release's WAIT asks for this run, word for word: everything the run does, and
    everything a later run does without asking again."""
    entry, base, remote, branch = r.entry or {}, r.trunk, r.remote, sdlc.RELEASE_BRANCH
    pr = f"#{entry.get('number')}"
    pushes = _push_plan(r.main, r.cfg, "release")["on"]
    if r.plan is None:
        late = f", with {_said_late(r)}" if r.late else ""
        noted = " with notes that list " + ("them" if len(r.late) > 1 else "it") + " too"
        tag = f"tag the merged commit {_tags_of(entry['plan'])}{noted if late else ''}"
        tag += (f", push that tag to {remote} and delete {branch} there" if pushes else
                f", which stays here for /sdlc:publish to push, and delete {branch} from {remote}"
                )  # fmt: skip
        return (f"Finish {entry['subject']}, merged as {pr}{late}: fast-forward {base} to "
                f"{remote}'s, {tag}? (yes / no)")  # fmt: skip
    units, subject = _release_units(r.plan), r.plan.subject
    files = list(dict.fromkeys(f for u in units for f in u["files"]))
    ran = [u[k] for k in ("after_bump", "prepare") for u in units if u[k]]
    asked, how = f"{subject}: ", f"and open a pull request into {base}"
    if r.fresh and entry:
        asked = f"{pr} was closed without merging. {subject} afresh: "
    elif entry.get("number"):
        asked = f"{subject} again, in place of the {entry['subject']} {pr} proposes: "
        how = f"with a lease and update {pr}, into {base}"
    elif not entry and r.remote_branch:
        how = f"in place of `{r.remote_branch[:7]}`, which an earlier release left there, {how}"
    asked += f"set it in {' and '.join(files)}, " if len(units) == 1 else (
        f"set them in {' and '.join(files)}, ")  # fmt: skip
    asked += "".join(f"run {command}, " for command in ran)
    tags = _tags_of(units)
    last = (f"tags the merged commit {tags}, pushes that tag to {remote} and deletes {branch} there"
            if pushes else f"tags the merged commit {tags}, which stays here for /sdlc:publish to "
            f"push, and deletes {branch} from {remote}")  # fmt: skip
    other = "release one unit alone" if len(units) > 1 else "release as another version"
    return (
        f'{asked}commit "{subject}" with these notes on a branch of its own, push it to {remote} '
        f"as {branch} {how}, which GitHub merges by rebase once its rules pass? No tag is made "
        f"yet. A later /sdlc:release does the rest without asking: while it waits, if {base} "
        f"moved, it makes that commit again{' (running those commands again)' if ran else ''} and "
        f"pushes it to {branch} with a lease; once merged, it fast-forwards {base} to {remote}'s, "
        f"{last}. (yes / {other} / no)"
    )


def _ask_release(r: _ReleasePr, names: list[str]) -> int:
    """`--check`'s end: the steps the run would take, `names`, and its question, whether it needs
    asking (`asks`) and what its yes is shown (`preview`)."""
    report = r.report
    report["skipped"] = [f"{name} (--check)" for name in names]
    if report["refusals"]:
        return _emit(report, 1)
    if r.plan is not None and (cases := sdlc._release_cases(r.main)) is not None:
        report["cases"] = cases
    report["asks"] = r.fresh or r.entry.get("approved") != r.key
    asked = dict.fromkeys(("question", "preview", "approves"))
    if report["asks"]:
        units = r.entry["plan"] if r.plan is None else _release_units(r.plan)
        # First, so long notes never cut them off.
        lines = [f"Tag, once merged: {_tags_of(units)}", f"Files: {', '.join(report['files'])}"]
        lines += ["", *report["notes"].splitlines()]
        asked = {"question": _release_question(r), "approves": r.key,
                 "preview": sdlc._preview_cut("\n".join(lines), None)}  # fmt: skip
    report.update(asked)
    return _emit(report, 0)


# ------------------------------------------------ what a repo needs first

GIT_NEEDED = (2, 40)  # `git merge-tree --write-tree --merge-base`, which the shape check runs


def _found(name: str, state: bool | None, do: str) -> dict:
    """One line of `pr-check`: `met`, `unmet` or, when it can't be told, `unknown`, with what to do
    unless it is met."""
    said = {True: "met", False: "unmet", None: "unknown"}[state]
    return {"name": name, "state": said, **({} if state else {"do": do})}


def _part_closed(main: Path, trunk: str) -> list[str]:
    """The changes a stopped close left part way: landed on the base branch with their folder still
    in its tree, or closed there with their worktree still here."""
    work = f"{trunk}:{sdlc.work_rel(main)}"
    held = (sdlc._git(main, "ls-tree", "--name-only", work) or "").splitlines()
    subjects = (sdlc._git(main, "log", "--first-parent", "--format=%s", trunk) or "").splitlines()
    left = [b for _, b in sdlc.worktrees(main) if b and f"Close {b}" in set(subjects)]
    return sorted({*(n for n in held if sdlc.DIR_RE.match(n)), *left})


def _base_line(main: Path, trunk: str, remote: str) -> dict:
    """Whether the local base branch is where the remote's is, by `ls-remote`: nothing is
    fetched."""
    name = "base branch"
    made = _ask_remote(main, "ls-remote", remote, f"refs/heads/{trunk}")
    if made.returncode != 0:
        return _found(name, None, f"{remote} couldn't be read: {made.stderr.strip()}")
    theirs, ours = (made.stdout.split() or [""])[0], sdlc._git(main, "rev-parse", trunk)
    if theirs == ours:
        return _found(name, True, "")
    since = theirs if _held_here(main, theirs) else f"refs/remotes/{remote}/{trunk}"
    ahead = (sdlc._git(main, "log", "--format=%h %s", f"{since}..{trunk}") or "").splitlines()
    if ahead:
        return _found(name, False, f"{trunk} has commits {remote} lacks ({'; '.join(ahead)}): "
                      "push them with /sdlc:publish, or set them aside on a branch")  # fmt: skip
    return _found(name, False, f"{trunk} is behind {remote}'s: run `git pull --ff-only` on it")


def cmd_pr_check(root: Path) -> int:
    """What a repo needs before `[git] land = "pr"` (527 R29), each `met`, `unmet` or `unknown`
    with what to do; then `advice`, what only helps. It reads the remote and GitHub, and changes
    nothing in either or here. Exit 1 when a prerequisite is unmet, whatever the advice says."""
    main = sdlc.main_root(root)
    cfg, _, _ = sdlc.load_config(main)
    trunk, remote, target = cfg["git"]["base"], cfg["release"]["remote"], cfg["archive"]["target"]
    found = sdlc.tracker(main, cfg)
    opens = hasattr(found, "propose") and hasattr(found, "proposal")
    away = found.unavailable() if opens else None
    allows = found.proposal(None) if opens and not away else {}
    why = allows.get("why") or away or f"archive.target {target!r} opens no pull requests"
    unread = f"GitHub couldn't be read: {why}"
    here = sdlc._git(main, "remote", "get-url", remote) is not None
    ours = re.search(r"(\d+)\.(\d+)", sdlc._git(main, "version") or "")
    needed = ".".join(map(str, GIT_NEEDED))
    based = sdlc.trunk_refusal(main, trunk)
    part = _part_closed(main, trunk) if not based else []
    open_ = [sdlc.deploy_line(name, entry, running=sdlc.deploy_running(main, name))
             for name, entry in sorted(sdlc.deploy_record(main).items())]  # fmt: skip
    signed = allows.get("signed_in")
    if based:
        base = _found("base branch", False, based)
    elif here:
        base = _base_line(main, trunk, remote)
    else:
        base = _found("base branch", None, f"there is no remote {remote!r} to compare it with")
    required = [
        _found("tracker", opens and not away,
               away or f'set [archive] target = "github": {target!r} opens no pull requests'),
        _found("numbers", sdlc.ids_mode(main, cfg) == "github",
               'number changes by GitHub\'s issues: set [archive] target = "github"'),
        _found("remote", here, f"add a remote named {remote!r}, or set release.remote"),
        _found("gh signed in", signed, "run `gh auth login`" if signed is False else unread),
        _found("rebase merging", allows.get("rebase"),
               'turn on "Allow rebase merging" in the repo\'s settings on GitHub'
               if allows.get("rebase") is False else unread),
        _found("git", bool(ours) and tuple(map(int, ours.groups())) >= GIT_NEEDED,
               f"update git to {needed} or later"),
        base,
        _found("closes", not part, "finish each change part way through a close: "
               + ", ".join(f"/sdlc:close {n.split('-')[0]}" for n in part)),
        _found("deploys", not open_, "; ".join(open_)),
    ]  # fmt: skip
    settings = "in the repo's settings on GitHub"
    auto = f'turn on "Allow auto-merge" {settings}, or merge each one by hand (Rebase and merge)'
    off = f"turn it off {settings}: no release or retro counts a change merged that way"
    twice = (
        "if your CI deploys when a pull request merges, unset commands.land_deploy: close runs it"
    )
    ways = {k: None if allows.get(k) is None else not allows[k] for k in ("squash", "merge")}
    delete = f'turn on "Automatically delete head branches" {settings}: close leaves them there'
    deletes = allows.get("delete_branch")
    advice = [
        _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),
        _found("squash merging off", ways["squash"], unread if ways["squash"] is None else off),
        _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
        _found("merged branches deleted", deletes, unread if deletes is None else delete),
        _found("land_deploy", None if cfg["commands"]["land_deploy"] else True, twice),
    ]
    _emit({"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}, 0)
    return 1 if any(p["state"] == "unmet" for p in required) else 0
