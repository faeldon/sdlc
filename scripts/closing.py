"""closing — close, the push and the main lock, apart from `sdlc.py` so a review can name them.

What lives here is where a mistake costs a host its work or its history: `cmd_close()` (the merge,
the `Close` commit, the register's entries filed and retired in it, the measure step's trailers, the
cleanup, the handoff to the merged script), run as named steps (`_step_merge()` …
`_step_cleanup()`, each taking the `_Close` that holds what they share, listed by `_close_steps()`
and run under the lock by `_run_close_steps()`), `_main_lock()` and its family (`_lock_path()`,
`_lock_depth()`, `_inherit_lock()`, `LOCK_HELD_ENV`, `LOCK_RELEASE_ENV`, `_hand_back()`), and
`_push()` with `_push_plan()`. This
repo lists the file in `[review] sensitive`, read from the base branch, so a change touching it is
reviewed at full depth with the security reviewer, while a change elsewhere in `sdlc.py` can stay
light.

The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is one of close's, the push's or the lock's named entries, or when only code here
calls it; anything `sdlc.py` (or `retro.py`, `board.py`) also calls stays there. A constant moves
only when it is named or its whole commented block moves, so a family of pinned copies never
splits.

`sdlc.py` loads this file by path, as it loads `retro.py`, and binds `sdlc` here to a live view of
its own names right after: every name this code shares with the rest of the script (`_git`,
`load_config`, `work_rel`, `tracker` …) is read as `sdlc.<name>` when it runs, so a test's stand-in
on the loaded `sdlc` module reaches it. `sdlc.py` calls this file's names as `closing.<name>`
(`claim()` and `inbox-commit` take the lock, release and publish push, `main()` runs close), and
the tests as `sdlc.closing.<name>`. `sdlc` is unbound while this file loads, so nothing evaluated
at load (a default argument, a module-level statement) may read it.

What it keeps: `_push()` is the core's one git push, never forced, called only by `cmd_publish`,
and by `cmd_close` and `cmd_release` through `_push_plan()`; close holds `_main_lock()` from its
merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
`LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so
and the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the functions
that need them.
The measure step reads a factory run's files on the change's branch through
`sdlc.run_records` (`scripts/run_records.py`): the git reads are here (`_branch_files()`),
the parsing is the module's.
"""

from __future__ import annotations

import json
import os
import platform
import re
import secrets
import subprocess
import sys
import threading
from collections.abc import Iterator
from contextlib import ExitStack, contextmanager, suppress
from datetime import UTC, date, datetime, timedelta
from datetime import time as dtime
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
            [
                "commit", "-q", "-m", f"Close {branch}",
                "-m", said + (f"\n{closes}" if closes else ""),
                *(["-m", "\n".join(trailers)] if trailers else []),
            ],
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


def cmd_close(root: Path, ident: str | None, check_only: bool = False) -> int:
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
    other change on the base branch with no `Close`."""
    # Before `main_root()`'s own git: no process this close starts carries either variable.
    held = os.environ.pop(LOCK_HELD_ENV, None)
    token = os.environ.pop(LOCK_RELEASE_ENV, None)
    main = sdlc.main_root(root)
    _inherit_lock(main, held, release=token)
    own = sdlc._own_repo(main)
    if own and sdlc.PLUGIN_DIR.resolve() != main.resolve() and not os.environ.get(HANDOFF_ENV):
        argv = [*([ident] if ident else []), *(["--check"] if check_only else [])]
        report = {"change": ident, "main_checkout": str(main), "refusals": [], "done": []}
        return _handoff(main, argv, "home", report | {"skipped": []})
    c = _close_target(root, main, ident, check_only, own)
    if not c.branch or _close_refusals(c):
        return _emit(c.report, 1)
    _close_preview(c)
    steps = _close_steps(c)
    if check_only:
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
            if name == "remove folder":
                hold.close()
                _hand_back(main)
                _step_tell_issues(c)
            if name == "merge" and c.own_repo and _merged_scripts(main, before, trunk):
                # The rest runs as the code this merge brought, which says when its `Close`
                # commit is made, and this hold is let go then (`_hand_back()`).
                report["skipped"] = [n for n, _ in steps[i + 1 :]]
                return _handoff(main, [branch], "merged", report, release=hold.close)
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
        # This run made the `Close` commit: the deploy is `deploying` from now, inside the same
        # hold of `_main_lock()`, so a close that stops before it ends still leaves it seen (448
        # R8), and under its own lock, held until its outcome is written (488 R5).
        entry = {"state": "deploying", "command": c.deploy["command"], "at": sdlc._checked_now()}
        if not _hold_deploy(c):
            c.unheld = True
            entry = {"state": "stopped", "command": c.deploy["command"], "exit": None,
                     "why": "its lock couldn't be taken", "at": entry["at"]}  # fmt: skip
        c.unrecorded = sdlc._write_deploy_record(c.main, c.branch, entry)
        if c.unrecorded:
            c.report["deploy_record_failed"] = c.unrecorded
    return err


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
    err = sdlc._git_err(main, "branch", "-d", branch)
    # Its start is on the `Close` commit now; a ref left behind is said, never refused.
    if err is None and sdlc._git(main, "rev-parse", "--verify", "-q", start):
        gone = sdlc._git_err(main, "update-ref", "-d", start)
        if gone:
            report["base_ref"] = f"{start} kept: {gone}"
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
    """Push one ref; why not, or None. The plugin's only push, called by publish, and by close and
    release when `git.push` names them. Never --force: a remote that has moved refuses, and that
    refusal is the answer. It never asks: no terminal prompt for credentials and stdin closed, so a
    remote that wants a password fails at once and is reported, rather than waiting on nobody."""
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
