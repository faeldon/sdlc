"""closing — close, the push and the main lock, apart from `sdlc.py` so a review can name them.

What lives here is where a mistake costs a host its work or its history: `cmd_close()` (the merge,
the `Close` commit, the register's entries filed and retired in it, the measure step's trailers, the
cleanup, the handoff to the merged script), run as named steps (`_step_merge()` … `_step_cleanup()`,
each taking the `_Close` that holds what they share, listed by `_close_steps()` and run under the
lock by `_run_close_steps()`, which then tells the issues and removes the filed notes of what the
change retired, `_step_remove_notes()`), `_main_lock()` and its family (`_lock_path()`,
`_lock_depth()`, `_inherit_lock()`, `LOCK_HELD_ENV`, `LOCK_RELEASE_ENV`, `_hand_back()`), and
`_push()` with `_push_plan()`. Where changes land through a pull request (527, `[git] land = "pr"`,
which `_through_pr()` reads), `cmd_close()` hands the change to `land_change.py`'s `_close_pr()`
(726), which holds that landing and the direct one (682), and `pr-check`'s reading of what a repo
needs first; what those share with close (`_save()`, `_forget_proposal()`, the remote's readers, the
drop's clause) stays here. This repo lists the file in `[review] sensitive`, read from the base
branch, so a change touching it is reviewed at full depth with the security reviewer, while a change
elsewhere in `sdlc.py` can stay light.

The ways of landing. A change lands here by its local merge, and in `land_change.py` by its pull
request or its direct landing, from `_close_pr()` (726); a release through a pull request (534)
lands in `land_release.py`, from `_release_pr()`, and a retrospective's, a setup refresh's or a
register move's commit through one (554) in `land_record.py`, from `_record_pr()` (690). Each pull
request's entry (`_close_pr()`, `_release_pr()`, `_record_pr()`) keeps one contract: an entry takes
its holder (`_Close`, `_ReleasePr`, `_RecordPr`), goes one step on (or, with `check_only`, says what
the step is and asks its question, writing nothing), prints one report and gives the exit code. A
release's or a record's entry gives None instead when the landing is local after all, having made no
commit, push or pull request; a change's never does, since `_through_pr()` has chosen before. No
code picks one way over another: each is reached by its own command, so the contract is written
here, not built. The three modules read what they share with close (the lock, the refusals, the
base's readers, the pushes) as `sdlc.closing.<name>`, so the lock stays this module's state alone.

The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is one of the named entries of close, the push or the lock, or when only code here
calls it; anything `sdlc.py` (or `retro.py`,
`board.py`) also calls stays there. A constant moves only when it is named or its whole commented
block moves, so a family of pinned copies never splits.

`sdlc.py` loads this file by path, as it loads `retro.py`, and binds `sdlc` here to a live view of
its own names right after: every name this code shares with the rest of the script (`_git`,
`load_config`, `work_rel`, `tracker` …) is read as `sdlc.<name>` when it runs, so a test's stand-in
on the loaded `sdlc` module reaches it. `sdlc.py` calls this file's names as `closing.<name>`
(`claim()` and `inbox-commit` take the lock, release and publish push, `main()` runs close), and
the tests as `sdlc.closing.<name>`. `sdlc` is unbound while this file loads, so nothing evaluated
at load (a default argument, a module-level statement) may read it.

What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
`cmd_publish`, by `cmd_close`, `cmd_release` and `land_release.py`'s `_push_tags()` through
`_push_plan()`, and by `land_change.py`'s `_push_direct()`, a direct landing's (682) one push of its
`Close` to the base branch, behind close's own answer. `_push_change()` is the one forced push,
called by `land_change.py`'s `_propose()` for a change's own branch, by `land_release.py`'s
`_propose_release()` and `_drop_release_branch()` for `sdlc.RELEASE_BRANCH`, and by
`land_record.py`'s `_push_record()` and `_drop_record_branch()` for a record's own
(`sdlc.RECORD_BRANCH_RE`): never the base's, with a lease naming the exact commit expected there.
The branch a release's closed pull request left is deleted only by the local release after it, on a
yes that named it and with `git.push` naming release. While a change waits on its pull request, its
`Close` commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local
branch, whose folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop
is safe to rerun, and close never merges, approves or rebases on GitHub. `sdlc.py checkout` (535)
writes that record too, on another machine: `proposed_entry()` reads it back from the `Close` commit
close made, and `adopt_proposal()` keeps it. Close holds `_main_lock()` from its merge to its
`Close` commit, reentrant within a thread and inherited by a handed-off close through
`LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so and
the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the functions that
need them. The measure step reads a factory run's files on the change's branch through
`sdlc.run_records` (`scripts/run_records.py`): the git reads are here (`_branch_files()`), the
parsing is the module's.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import re
import secrets
import subprocess
import sys
import threading
from collections.abc import Callable, Iterator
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


def register_plan(main: Path, intent: str, held: dict, at: str | None = None) -> dict:
    """What close makes of `main`'s register, now or at the commit `at`, for a change whose intent
    is `intent`, holding `held` (`held_entries()`): the backend's `plan()` as a landing, so a rerun
    is read as one, with every seed its `idea:` names (by id or title, as ship matches them), every
    bug its `fixes:` names and every nit a `Retire` line names, retired, and each held entry filed.
    `retire` and `gone` name each as the change does, and `refusals` adds a held file that can't be
    read and a title naming two entries."""
    refusals = [f"{sdlc.ENTRIES}: {p}" for p in held["problems"]]
    register = sdlc.register_of(main)
    was = register.read(main, at)
    entries = sdlc.parse_entries(was or "")
    named: list[tuple[str, str | None]] = []
    for idea in sdlc.intent_ideas(intent):
        found = [e["id"] for e in entries if sdlc.ref_matches(idea, e)]
        if len(found) > 1:
            refusals.append(
                f"the register has {len(found)} entries named {sdlc.entry_ref(idea)[1]!r}: retitle "
                "one, or name the seed by its id"
            )
        else:
            named.append((idea, found[0] if found else None))
    by_id = [f for f in sdlc.frontmatter_list(intent, "fixes") or [] if sdlc.ENTRY_ID_RE.match(f)]
    by_id += [i for i, _ in held["retire"]]
    named += [(i, i) for i in dict.fromkeys(by_id)]
    edits = sdlc.register_edits(
        retire=dict.fromkeys(i for _, i in named if i), file=held["ids"], chunks=held["chunks"]
    )
    if register is sdlc.register_file:
        # The text just read, so the file is read once (672 R1); the issues one reads GitHub.
        plan = register.plan_text(main, was, edits, landing=True)
    else:
        plan = register.plan(main, edits, at, landing=True)
    gone = [ref for ref, i in named if i is None or i in plan["gone"]]
    # By id, for a backend whose `write()` reads them, as the issues one does (558).
    taken = {i: int(sdlc.frontmatter_list(intent, "id")[0]) for i in plan["retire"]
             if sdlc.frontmatter_list(intent, "id")}  # fmt: skip
    return {**plan, "retire": [ref for ref, _ in named if ref not in gone], "gone": gone,
            "retired_ids": plan["retire"], "taken": taken,
            "refusals": refusals + plan["refusals"]}  # fmt: skip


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
    `asked`, each dialog naming the change, as `_ready_split()` reads it; and from the branch too
    (692), `hold`, its span held on another change, when it has a readable one, and `stall`, each
    gap longer than `run_records.STALL_MINUTES` that the gates' and checks' runs leave."""
    records = sdlc.run_records
    waits = records.idle_waits(*_branch_files(main, branch, folder), ready)
    timed = {"decide": waits["decide"], "asked": _asked(events), "pool": waits["pool"],
             "memory": waits["memory"]}  # fmt: skip
    if "hold" in waits:
        timed["hold"] = waits["hold"]
    return sdlc.metrics.idle_split(first, ready, intervals, timed, waits["gate"], waits["slot"],
                                   records.STALL_MINUTES * 60, waits["busy"])  # fmt: skip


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
    hand gets its drift from `sdlc.with_hand_spec()` (307). `plan=` says whether the branch's
    `plan.md` is written, by `sdlc.unfilled_text()`'s rule (597)."""
    if tier != 2 or sdlc.frontmatter_list(text, "stage") == ["dropped"]:
        return None
    try:
        show, listing = _branch_files(main, branch, folder)
        counts = sdlc.run_records.spec_counts(show, listing)
        # A spec written by hand: drift against the blob `mark-spec` recorded (307 R8, D1).
        counts = sdlc.with_hand_spec(counts, main, branch, folder)
        plan = show("plan.md")
        written = isinstance(plan, str) and not sdlc.unfilled_text(plan, "plan.md")
        return sdlc.metrics.spec_line(show("spec.md"), counts, tier, written)
    except Exception:
        summary["coverage"] += " spec=failed"
        return None


def _use_lines(
    main: Path, branch: str, folder: str, way: str, summary: dict, intent: str
) -> list[str]:
    """A factory change's `Sdlc-Use` lines (360 R12), from its branch's `MACHINE_USE` summed by
    step (`run_records.use_by_step()`, `metrics.use_trailers()`): none with no rows, for a
    change built by hand (`way` not `factory`) or for a dropped one (its `intent`, as
    `measure_change()` read it). A failure drops only these lines, and `Sdlc-Coverage` gains
    ` use=failed`."""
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


def _machine_line(summary: dict, intent: str) -> list[str]:
    """The `Sdlc-Machine` line of a change that isn't dropped (372 R6), by its `intent` as
    `measure_change()` read it, built by the factory or by hand: the machine close runs on
    (`machine_facts()`), which stands for the change's,
    since every timed record close reads counts only while this clone's ledger vouches for it
    (372 D1). Reading it never fails close or changes another line (R7): a partial reading
    writes what it has and `Sdlc-Coverage` gains ` machine=partial`, none read writes no line
    and ` machine=none`, and an exception no line and ` machine=failed`."""
    try:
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


def _last_lines(
    main: Path, branch: str, folder: str, way: str, summary: dict, intent: str
) -> list[str]:
    """The lines measuring writes last: `Sdlc-Use` (`_use_lines()`), then `Sdlc-Machine`
    (`_machine_line()`), the last of all, so no line before it moves (372 R6)."""
    used = _use_lines(main, branch, folder, way, summary, intent)
    return used + _machine_line(summary, intent)


def _spike_keys(main: Path, at: str, events: list[dict], summary: dict) -> dict | None:
    """`Sdlc-Spike`'s keys: the change's own `stage: spike`, and the spikes run on its seeds before
    it existed (584 R16), read from the rows `open-seed` carried into its folder at `at`
    (`<branch>:<folder>`)."""
    rows = sdlc._git(main, "show", f"{at}/{sdlc.run_records.SPIKE_ROWS.as_posix()}")
    seeded = sdlc.run_records.spike_rows(rows or "")
    return sdlc.metrics.spike(events, summary, seeded=seeded)


def _landed_by(main: Path, branch: str) -> tuple[dict, str | None]:
    """The branch's tip's trailers, and who passed the gate of a change `/sdlc-factory:land`
    landed: `person`, `auto` when the batch had no risk signal, or `autopilot` (216), written on
    the change's own commit, the branch's tip; None for any other word or none."""
    tip = (
        sdlc.metrics.parse_trailers(sdlc._git(main, "show", "-s", "--format=%B", branch) or "")
        or {}
    )
    landed = (tip.get("landed") or {}).get("by") if isinstance(tip.get("landed"), dict) else None
    return tip, landed if landed in ("auto", "person", "autopilot") else None


def measure_change(
    main: Path, branch: str, cfg: dict, intent: str | None = None
) -> tuple[dict, list[str]]:
    """What a change cost, as a summary and its `Sdlc-*` trailer lines: from this repo's
    transcripts when `metrics.transcripts` allows and they hold the change, else what history gives
    (elapsed since `created`, the way of running), saying why. Never raises: measuring must never
    stop a change landing. The summary's `errors` hold raw exception text for the person running
    close (`_lead_line()`), shown in its report and never turned into a trailer line. `intent` is
    close's kept text (672 R17); without it the intent is read on the branch."""
    settings = cfg["metrics"]
    folder = f"{sdlc.work_rel(main)}/{branch}"
    if intent is None:
        intent = sdlc._git(main, "show", f"{branch}:{folder}/intent.md")
    text = intent or ""
    decision = sdlc.run_records.DECISION_FILE
    decided = sdlc._git(main, "cat-file", "-e", f"{branch}:{folder}/{decision}")
    way = "factory" if decided is not None else "manual"
    try:
        post = frontmatter.loads(text)
        tier = int(post.get("tier") or 2)
        created = date.fromisoformat(str(post.get("created")))
    except Exception:
        tier, created = 2, None
    tip, landed = _landed_by(main, branch)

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
                done, first_time, _spike_keys(main, f"{branch}:{folder}", events, summary)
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
        last = _last_lines(main, branch, folder, way, summary, text)
        tail = [x for x in (lead, ran, spec) if x] + last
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


def fix_fields(entry: dict | None) -> dict[str, str]:
    """A fixed bug's details as an `Sdlc-Fixes:` line words them, from its register entry as
    `parse_entries()` reads it, or None: `severity`, `reported`, `introduced_by` and `paths`, each
    `unknown` where the entry has none. Close writes them, and the retrospective fills a past
    line's `unknown` from them (771). Pure."""
    fields = entry["fields"] if entry else {}
    # The register loses the entry with the fix, so retro reads its paths here.
    paths = ",".join(
        p.strip().strip("`").replace(" ", "")
        for p in (fields.get("Paths") or "").split(",")
        if p.strip()
    )
    return {
        "severity": (fields.get("Severity") or "unknown").replace(" ", "-"),
        "reported": entry["date"] if entry else "unknown",
        "introduced_by": (fields.get("Introduced by") or "unknown").strip(),
        "paths": paths or "unknown",
    }


def fix_trailers(
    main: Path, branch: str, intent: str | None = None, report: dict | None = None
) -> list[str]:
    """An `Sdlc-Fixes:` line for each bug the change's intent names on `fixes:`, with its
    severity, reported date, introducing change and paths as the register held them: on issues,
    its entry on GitHub, open or retired (`register_github.entries_of()`, 771); else, or where
    GitHub holds none, the newest commit on the branch that still had the entry; `unknown` where
    neither did. On issues, a bug left `unknown` is named in `report["fixes_unknown"]` with why.
    Never raises on a git, read or GitHub failure: a fix that can't be described is still
    recorded. A coding error raises. The intent is `intent`, close's kept text, or read on the
    branch."""
    try:
        rel = sdlc.work_rel(main)
        if intent is None:
            intent = sdlc._git(main, "show", f"{branch}:{rel}/{branch}/intent.md")
        intent = intent or ""
        fixes = sdlc.frontmatter_list(intent, "fixes") or []
        found: dict[str, dict] = {}
        on_issues = bool(fixes) and sdlc.register_of(main) is sdlc.register_github
        unread = None
        if on_issues:
            try:
                found = sdlc.register_github.entries_of(main, fixes)
            except OSError as e:
                unread = str(e)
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
            d = fix_fields(found.get(f))
            lines.append(
                f"Sdlc-Fixes: {f} severity={d['severity']} reported={d['reported']} "
                f"introduced_by={d['introduced_by']} paths={d['paths']}"
            )
        missing = [f for f in fixes if f not in found]
        if on_issues and missing and report is not None:
            why = unread or "GitHub holds no entry for it"
            report["fixes_unknown"] = {"ids": missing, "why": why}
        return lines
    except (OSError, ValueError):
        return []


UNKNOWN_FIX_WHY = "its Close commit records it as reported=unknown"


def unknown_fixes(c: _Close, close: str | None) -> None:
    """Name the fixed bugs the change's `Close` commit `close` records as `reported=unknown` in
    `c.report["fixes_unknown"]` (792 R13, R14), while the register is on GitHub issues and this
    run named none itself: their ids from its `Sdlc-Fixes:` lines, or, with no commit to read,
    the ones close kept in the change's `PROPOSALS` entry; their why the entry's kept one, else
    `UNKNOWN_FIX_WHY`."""
    if c.report.get("fixes_unknown") or sdlc.register_of(c.main) is not sdlc.register_github:
        return
    kept = (c.entry or {}).get("fixes_unknown") or {}
    body = sdlc._git(c.main, "show", "-s", "--format=%B", close) if close else None
    if body is None:
        ids = list(kept.get("ids") or [])
    else:
        fixes = (sdlc.metrics.parse_trailers(body) or {}).get("fixes") or {}
        ids = [f for f, said in fixes.items() if str(said.get("reported")) == "unknown"]
    if ids:
        c.report["fixes_unknown"] = {"ids": ids, "why": kept.get("why") or UNKNOWN_FIX_WHY}


def origin_trailer(main: Path, branch: str, intent: str | None = None) -> list[str]:
    """An `Sdlc-Origin:` line for where the change's finding came from, its intent's `origin:`
    on the branch (or `intent`, close's kept text); none for no line or a word outside `ORIGINS`,
    never one guessed. Never raises on a git or read failure: an origin that can't be read is
    unknown. A coding error raises."""
    try:
        if intent is None:
            rel = sdlc.work_rel(main)
            intent = sdlc._git(main, "show", f"{branch}:{rel}/{branch}/intent.md")
        intent = intent or ""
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


def _branch_register_plan(
    main: Path,
    branch: str,
    at: str | None = None,
    kept: tuple | None = None,
    given: dict[str, str] | None = None,
) -> dict:
    """`register_plan()` for the shipped change on `branch`, on the register as it is now or at the
    commit `at`: its intent and its `entries.md` as the change's own commit holds them, so what
    lands is what was shipped, never a worktree's later edit. `kept` is the two texts as close
    kept them (`_kept()`); without it they are read on the branch.

    A held id the register gives to another entry is filed under its day's next free id however
    the change lands (739), and what the change's other held entries say of it follows. With the
    register on issues, each id an earlier run of this close gave is applied first, read from the
    backend's record (`register_github.given()`), so a rerun after any stop plans the same id and
    files nothing twice; one the register now holds with other text is refused, never given a
    third. Where no record is there (another clone), an open entry holding the held text under
    another id is the one an earlier run filed, and its id is taken. `given` passed in is a fixed
    renaming instead, with no new id given (`_register_beside()`). The plan says each rename as
    `renumbered`, `{old: new}`, and `fresh`, the ones no record held, which only the step that
    writes the register records (`register_github.give()`). A plan with no clash is made once."""
    if kept is None:
        rel = f"{sdlc.work_rel(main)}/{branch}"
        kept = (
            sdlc._git(main, "show", f"{branch}:{rel}/intent.md"),
            sdlc._git(main, "show", f"{branch}:{rel}/{sdlc.ENTRIES}"),
        )
    intent, text = kept
    held = sdlc.held_entries(text or "")
    on_issues = sdlc.register_of(main) is sdlc.register_github
    fixed = given is not None
    if given is None:
        given = sdlc.register_github.given(main, branch) if on_issues else {}
    given = {old: new for old, new in given.items() if old in held["ids"]}
    plan = register_plan(main, intent or "", _renamed(held, given), at)
    plan.update(renumbered=dict(given), fresh={})
    if fixed or not plan["clash"]:
        return plan
    back = {new: old for old, new in given.items()}
    if refused := [i for i in plan["clash"] if i in back]:
        holders = (plan.get("view") or {}).get("entries") or {}
        said = [
            f"{sdlc.ENTRIES} holds {back[i]}, which an earlier close of {branch} gave {i}, and the "
            f"register now holds {i} with other text (#{(holders.get(i) or {}).get('issue')}): "
            f"give the held entry a new id from `next-entry`, ship again, then close again"
            for i in refused
        ]
        token = _ids_named(refused)
        return {**plan, "refusals": [r for r in plan["refusals"] if not token.search(r)] + said}
    fresh: dict[str, str] = {}
    filed = _entry_texts(plan.get("was") or "") if on_issues else {}
    for i in plan["clash"]:
        taken = {*given.values(), *fresh.values()}
        mine = {*held["ids"], *given.values(), *fresh.values()}
        found = next((j for j, chunk in filed.items() if j not in mine
                      and chunk == _renamed(held, {**given, i: j})["chunks"][j]), None)  # fmt: skip
        if found is None:
            day = i.rsplit("-", 1)[0]
            skip = {t for t in taken if t.rsplit("-", 1)[0] == day}
            found = next(n for n in sdlc.next_entry_ids(main, day, len(skip) + 1) if n not in skip)
        fresh[i] = found
    plan = register_plan(main, intent or "", _renamed(held, {**given, **fresh}), at)
    plan.update(renumbered={**given, **fresh}, fresh=fresh)
    return plan


def _renamed(held: dict, ids: dict[str, str]) -> dict:
    """`held` (`held_entries()`) with each id `ids` names, `{old: new}`, made the new one, in its
    heading and wherever any held entry names it, in one pass, so an id just given is never taken
    for one to replace."""
    if not ids:
        return held
    chunks = {ids.get(i, i): _ids_renamed(chunk, ids) for i, chunk in held["chunks"].items()}
    return {**held, "ids": [ids.get(i, i) for i in held["ids"]], "chunks": chunks}


def _ids_named(ids) -> re.Pattern:
    """Any of the entry ids `ids`, whole: never the start of a longer id."""
    return re.compile(rf"(?<![\w-])(?:{'|'.join(map(re.escape, ids))})(?![\w-])")


def _ids_renamed(text: str, ids: dict[str, str]) -> str:
    """`text` with each id `ids` names, `{old: new}`, made the new one, in one pass, so an id just
    given is never taken for one to replace: close's held entries (`_renamed()`) and a record's
    added lines (`land_record._replayed_register()`)."""
    return _ids_named(ids).sub(lambda m: ids[m.group()], text) if ids else text


def _entry_texts(text: str) -> dict[str, str]:
    """Each entry's text in a register's `text`, by id, as a held entry's chunk gives it."""
    lines = text.replace("\r\n", "\n").splitlines(keepends=True)
    return {i: "".join(lines[s:e]).rstrip("\n") + "\n" for i, s, e in sdlc._entry_spans(lines)}


RENUMBERED_NOTE = (
    "Each new id is given when the change lands, and can still change if someone files another "
    "entry under it first."
)


def _say_renumbered(report: dict, renumbered: dict[str, str], final: bool) -> None:
    """Put the held entries filed under another id in `report` as `renumbered`, and, before the
    run that writes them, `renumbered_note` saying the ids can still change (739 R10)."""
    report.pop("renumbered_note", None)
    if not renumbered:
        report.pop("renumbered", None)
        return
    report["renumbered"] = renumbered
    if not final:
        report["renumbered_note"] = RENUMBERED_NOTE


def _composed(renumbered: dict[str, str], renamed: dict[str, str]) -> dict[str, str]:
    """Close's renames, `{held: planned}`, followed by the backend's same-moment ones, `{planned:
    final}` (`plan["renamed"]`): each held entry filed under another id, `{held: final}`."""
    out = {old: renamed.get(new, new) for old, new in renumbered.items()}
    planned = set(renumbered.values())
    out.update({i: new for i, new in renamed.items() if i not in planned})
    return out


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
    kept: tuple | None = None,
) -> str | None:
    """Remove the change's folder from `main` in a commit of its own, with the change's register
    edits (`_branch_register_plan()`, from the texts close `kept`): why not, or None. Under
    `_main_lock()`, which `inbox-commit` takes, the register committed is the plan run on `HEAD`'s
    committed copy, its `files()` staged as blobs, never `git add` of one, so an edit another
    session made to the working copy and hasn't committed yet never rides in a `Close` commit
    (243). The working copy gets close's edits beside that one, the plan run on it, for the other
    session's `inbox-commit` to file alone; when the plan refuses on it, or it changed while close
    read it, it is left as it was, and `left` (the report) says why under `register_left`. A
    folder `main` no longer tracks was removed by an earlier run, register and all, which is done,
    so a rerun writes no second set of trailers or entries. `trailers` end the message, where git
    reads them as trailers; `closes`, the tracker's line for closing its issue on the push, ends
    the paragraph before. With the register on GitHub issues (558), its writes are made there
    first, after the merge and before this commit, each id the plan gives a held entry recorded
    before the first (739); through a pull request, by `_step_register()` once GitHub merged. The
    commit, made once those ids are final, says each one (`Filed <old> as <new>`), and `left`
    names them under `renumbered`."""
    folder = f"{sdlc.work_rel(main)}/{branch}"
    if not sdlc._git(main, "ls-files", folder):
        return None
    said = f"Its artifacts are in {sha}" + (f", and archived to {where}." if where else ".")
    register = sdlc.register_of(main)

    def git(*args: str, data: bytes | None = None) -> subprocess.CompletedProcess:
        # Bytes in and out where a blob is written, so no newline is translated.
        return subprocess.run(["git", "-C", str(main), *args], input=data, capture_output=True,
                              env=sdlc.git_env())  # fmt: skip

    with _main_lock(main):
        try:
            plan = _branch_register_plan(main, branch, "HEAD", kept)
        except OSError as e:
            return f"the register can't be read: {e}. Close again once it can"
        if plan["refusals"]:
            return "; ".join(plan["refusals"])
        renumbered = plan["renumbered"]
        if register is sdlc.register_github:
            # On GitHub issues (558): the writes, made after the merge and before the commit,
            # which then holds no register; a stop here leaves the commit to a rerun, whose
            # landing plan reads what was written as written, under the ids recorded first.
            register.give(main, branch, plan["fresh"])
            _, why = register.write(main, plan)
            renumbered = _composed(renumbered, plan.get("renamed") or {})
            if left is not None:
                _say_renumbered(left, renumbered, True)
            if why:
                return f"the register on GitHub issues wasn't all written ({why}): close again"
            if left is not None:
                left["register_issues"] = plan.get("issues") or []
            staged, put_back = {}, None
        else:
            staged, put_back, why = _register_beside(main, branch, register, plan, kept)
            if left is not None:
                _say_renumbered(left, renumbered, True)
        for old, new in renumbered.items():
            said += f"\nFiled {old} as {new}: the register had given {old} to another entry."
        if why and left is not None:
            left["register_left"] = (
                f"the register has uncommitted edits close left as they were ({why}); its `Close` "
                "commit holds close's edits on the committed one"
            )

        def undo(step: str, err: bytes | str) -> str:
            # Put the folder, the index and the working register back as close found them, or
            # the rerun that finishes this would find main dirty, and the other session's edit
            # would be lost.
            sdlc._git(main, "reset", "-q", "HEAD", "--", folder, *staged)
            sdlc._git(main, "checkout", "-q", "--", folder)
            if put_back is not None:
                put_back()
            why = err.decode("utf-8", "replace") if isinstance(err, bytes) else err
            return f"git {step} failed: {why.strip()}"

        steps: list[list[str]] = []
        for path, text in staged.items():
            made = git("hash-object", "-w", "--stdin", "--path", path, data=text.encode("utf-8"))
            blob = made.stdout.decode("utf-8").strip()
            if made.returncode or not blob:
                return undo("hash-object", made.stderr or made.stdout)
            steps.append(["update-index", "--add", "--cacheinfo", f"100644,{blob},{path}"])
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


def _register_beside(main: Path, branch: str, register, plan: dict, kept: tuple | None = None):
    """The file register's half of `_close_commit()`: what the commit stages (`files()`, even
    unchanged, so the index holds close's text and nothing another session may have staged
    meanwhile), and close's edits made on the working copy beside another session's: `(staged,
    put_back, why the working copy was left as it was)`."""
    staged = register.files(plan)
    beside = _branch_register_plan(main, branch, None, kept, plan.get("renumbered") or {})
    put_back, why = None, "; ".join(beside["refusals"])
    if not why:
        put_back, why = register.write(main, beside)
    return staged, put_back, why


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
        print(sdlc._json_text(out))
        return code
    why = said[-1].strip() if said else f"exited {code}"
    if ran == "home":
        report["refusals"].append(f"main's sdlc.py didn't run: {why}")
    else:
        number = str(report.get("change") or "").split("-")[0]
        report["refusals"].append(
            f"merged code didn't run: {why}; main is merged, rerun /sdlc:close {number}"
        )
    print(sdlc._json_text(report))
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
        self.unavailable = unavailable  # why there is no archive: past `_close_target()`, `none`'s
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
        self.way = "pr"  # `--way`: `direct` for the answer `yes, land it directly` (682)
        # Whether a direct landing is offered (682), `_direct_offer()`'s; None with the key unset.
        self.direct: dict | None = None
        # The branch's tip `--unrecorded`, or a drop recorded on its issue alone, read at `verify`.
        self.verified: str | None = None
        self.apart = False  # a drop with no commit on the base branch (554), `_drops_apart()`'s
        # The branch's tip `_step_verify()` read, and the folder's files read there (`_kept()`).
        self.read_at: str | None = None
        self.texts: dict[str, str | None] = {}


def cmd_close(
    root: Path,
    ident: str | None,
    check_only: bool = False,
    unrecorded: bool = False,
    approved: str | None = None,
    way: str = "pr",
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
    shipped or a dropped change, and `_run_close_steps()` runs them under the lock. Before the
    merge of a shipped change, and outside the lock, `_pull_refusals()` reads the remote's base
    and brings the local one up through `pull_base()` (685), so the rest is checked against the base
    the merge moves from.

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
    pull request instead (`_close_pr()`); `unrecorded` and `approved` are that way's flags, and
    `way` `direct` its answer `yes, land it directly` (682, `_land_direct()`)."""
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
        argv += ["--way", way] if way != "pr" else []
        report = {"change": ident, "main_checkout": str(main), "refusals": [], "done": []}
        return _handoff(main, argv, "home", report | {"skipped": []})
    c = _close_target(root, main, ident, check_only, own)
    c.tidy, c.asked, c.way = unrecorded, approved, way
    if not c.branch:
        return _emit(c.report, 1)
    if _through_pr(c):
        return sdlc.land_change._close_pr(c)
    if way == "direct":
        return _refuse(c, f"--way direct is a way to land a change where {c.cfg['git']['base']} "
                          "lands through a pull request, and it lands here: close it without "
                          "--way. Nothing was written")  # fmt: skip
    return _close_here(c)


def _close_here(c: _Close) -> int:
    """Close the change in this checkout, or with `--check` say what that would do: `cmd_close()`'s
    steps, for a local landing and for every drop."""
    refused = _close_refusals(c)
    if c.kind == "shipped" and c.landed:
        # A rerun past the merge names what its `Close` commit recorded, never a fresh read.
        unknown_fixes(c, sdlc.close_on_trunk(c.main, c.branch, c.trunk) or None)
    if refused:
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
    """Print close's report, its keys in the order the steps wrote them, and return `code`. A name
    that isn't UTF-8, which a release reads (593), prints as JSON's escape."""
    print(sdlc._json_text(report))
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
    # No archive is an answer only where the target is `none`; any other that can't run here is a
    # refusal, `github`'s included, whose issue would otherwise be left open for good (666).
    if unavailable and cfg["archive"]["target"] == "none":
        report["archive"]["kept_because"] = unavailable
    elif unavailable and cfg["archive"]["target"] == "github":
        report["refusals"].append(
            f"archive: {unavailable}. archive.target is github, so the change can't land without "
            "its issue archived and closed. Nothing was written: close again once gh is on this "
            "process's PATH and a remote points at GitHub, and it lands archived"
        )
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
    # Only before the merge, and only for a change nothing else refuses (685): a rerun, a drop and
    # a close refused anyway never reach the remote. The checks below then read the base as the
    # pull left it.
    if kind == "shipped" and not landed and not report["refusals"]:
        report["refusals"] += _pull_refusals(c)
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
        try:
            planned = _branch_register_plan(main, branch, trunk)
        except OSError as e:
            planned = {"file": [], "retire": [], "gone": [], "refusals": [f"can't be read: {e}"]}
        report["register"] = {k: planned[k] for k in ("file", "retire", "gone")}
        _say_renumbered(report, planned.get("renumbered") or {}, False)
        if sdlc.register_of(main) is sdlc.register_github:
            # Close's question names these as GitHub writes, not part of its commit (558 R11).
            report["register"]["on"] = "issues"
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


def _pull_refusals(c: _Close) -> list[str]:
    """What the remote's base refuses of a local landing not yet merged (685), the reading put in
    the report as `pull` (`landing_pull()`; none with no remote): a base diverged from the
    remote's, one the pull left behind, a remote that can't be read where close would push to
    it, and a pull that changed the deploy or cleanup command the question named
    (`_commands_changed()`). `--check` also refuses what the run's pull would leave refused: a
    branch that doesn't hold the remote's tip."""
    main, trunk, branch = c.main, c.trunk, c.branch
    before = sdlc._git(main, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}")
    pull = landing_pull(main, c.cfg, c.check_only)
    if pull is None:
        return []
    c.report["pull"] = pull
    state, remote, tip = pull["state"], pull["remote"], pull["tip"]
    kept = "Nothing has landed"
    if state == "pulled" and before and (changed := _commands_changed(c, before)):
        return [
            f"{trunk} was brought up to {remote}'s, which changes close's {changed}, so the yes "
            f"didn't name what this close would run. {kept}: run /sdlc:close --check again, so "
            "the question names it"
        ]
    if state == "diverged":
        return [
            f"{pull['why']}. {kept}: publish {trunk}'s own commits (/sdlc:publish) if {remote} "
            f"takes them, or set them aside and move {trunk} back to {remote}'s (`git branch "
            f"<name> {trunk}`, then `git reset --keep {tip[:12]}`), then close again"
        ]
    if state == "left":
        command = f": {pull['command']}" if pull["command"] else ""
        return [
            f"{trunk} is behind {remote}'s, and the pull left it: {pull['why']}{command}. {kept}: "
            "close again once it is brought up"
        ]
    if state == "unreadable" and "close" in c.cfg["git"]["push"]:
        why = f"close pushes {trunk} there, so it lands once it can be read"
        return [f"{pull['why']}. {why}. {kept}"]
    if state == "behind" and not (
        _held_here(main, tip)
        and sdlc._git(main, "merge-base", "--is-ancestor", tip, branch) is not None
    ):
        return [
            f"{trunk} is behind {remote}'s, and {branch} isn't on its tip: the close would bring "
            f"{trunk} up and refuse it. Run /sdlc:ship again, whose base step brings it up, then "
            "close"
        ]
    return []


def _commands_changed(c: _Close, before: str) -> str | None:
    """The deploy and cleanup commands a pull changed (D4), worded `deploy command from 'a' to
    'b'`, or None: the question named those of the base at `before`, and the run reads them at the
    base the pull brought in (`_close_preview()`, `_config_at()`)."""
    number = c.branch.split("-")[0]

    def named(at: dict | None) -> dict:
        return _commands({"deploy": _deploy_plan(at, c.cfg, number),
                          "cleanup": _cleanup_plan(at, c.cfg, number)})  # fmt: skip

    was = named(sdlc._config_at(c.main, before))
    now = named(sdlc._config_at(c.main, f"refs/heads/{c.trunk}"))
    said = [f"{k} command from {was[k] or 'none'!r} to {now[k] or 'none'!r}"
            for k in ("deploy", "cleanup") if was[k] != now[k]]  # fmt: skip
    return " and ".join(said) or None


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


def _kept(c: _Close, name: str) -> str | None:
    """The change's file `name` (`intent.md` or `entries.md`) as its own commit holds it: read once
    at the tip `_step_verify()` read and kept on `c` for every later reader of the run (672 R17),
    or by the branch's name where no verify has run."""
    at = getattr(c, "read_at", None)
    if not at:
        return _read_by_name(c, name)
    if name not in c.texts:
        c.texts[name] = sdlc._git(c.main, "show", f"{at}:{sdlc.work_rel(c.main)}/{c.branch}/{name}")
    return c.texts[name]


def _read_by_name(c: _Close, name: str) -> str | None:
    """The change's file `name` on its branch, read by the branch's name."""
    return sdlc._git(c.main, "show", f"{c.branch}:{sdlc.work_rel(c.main)}/{c.branch}/{name}")


def _step_verify(c: _Close) -> str | None:
    # The copy that counts: the change's own commit, in main's history once it lands. Read at the
    # branch's tip as it is now, after the last move this run makes, and kept for the rest.
    intent = f"{sdlc.work_rel(c.main)}/{c.branch}/intent.md"
    c.read_at = sdlc._git(
        c.main, "rev-parse", "--verify", "-q", f"refs/heads/{c.branch}^{{commit}}"
    )
    c.texts = {}
    text = _kept(c, "intent.md")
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
        summary, lines = measure_change(c.main, c.branch, c.cfg, _kept(c, "intent.md"))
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
    # Its `Close` commit is on the remote already, so no push is coming to close its issues: merged
    # by GitHub, or pushed there by a direct landing (682).
    change["pull_request"] = c.state in ("merged", "direct")
    change["direct"] = c.state == "direct"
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
    intent = _kept(c, "intent.md")
    folder = f"{sdlc.work_rel(c.main)}/{c.branch}"
    tracked = bool(sdlc._git(c.main, "ls-files", folder))
    # Once the `Close` commit is made, its own lines say which bugs were unknown (792 R14).
    fixes = fix_trailers(c.main, c.branch, intent, c.report if tracked else None)
    if fixes:
        c.report["fixes"] = fixes
    at = sdlc._git(c.main, "rev-parse", "--verify", "-q", c.start)
    based = [f"{sdlc.BASE_KEY}: {at}"] if at else []
    trailers = c.captured + based + fixes + origin_trailer(c.main, c.branch, intent)
    kept = (intent, _kept(c, sdlc.ENTRIES))
    err = _close_commit(c.main, c.branch, c.sha, where, trailers, closes, c.report, kept)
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
    named = sdlc.seeds_named(_kept(c, "intent.md") or "")
    register = sdlc.register_of(c.main).read(c.main, "HEAD") if named else None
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


def worktree_lock(root: Path, tree: Path) -> str | None:
    """The reason `git worktree list --porcelain` gives `tree`'s lock, "" for a lock with none,
    or None when it isn't locked or isn't listed."""
    entry = None
    for line in (sdlc._git(root, "worktree", "list", "--porcelain") or "").splitlines():
        if line.startswith("worktree "):
            entry = Path(line[len("worktree ") :]).resolve() == tree.resolve()
        elif entry and (line == "locked" or line.startswith("locked ")):
            return line[len("locked ") :]
    return None


def _step_remove_worktree(c: _Close) -> str | None:
    """Unlock the worktree when its lock is the change's own (`sdlc.lock_worktree()`), never
    another's, then remove it unforced; when git refuses, lock it again and give git's refusal."""
    lock = worktree_lock(c.main, c.tree)
    ours = lock is not None and lock.startswith(sdlc.WORKTREE_LOCK)
    if ours and (why := sdlc._git_err(c.main, "worktree", "unlock", str(c.tree))):
        return why
    why = sdlc._git_err(c.main, "worktree", "remove", str(c.tree))
    if why and ours:
        sdlc._git_err(c.main, "worktree", "lock", "--reason", lock, str(c.tree))
    return why


def _step_delete_branch(c: _Close) -> str | None:
    main, branch, start, report = c.main, c.branch, c.start, c.report
    if c.tidy and sdlc._git(main, "merge-base", "--is-ancestor", branch, c.trunk) is None:
        # A squash holds none of the change's own commits, so `branch -d` would refuse them as
        # unmerged: the branch goes to the commit that carries their files, from the tip checked at
        # `verify` alone. That is the branch's own, which a stopped refresh leaves ahead of the
        # record's; one a commit has reached since is neither moved nor deleted.
        sdlc._git(main, "update-ref", f"refs/heads/{branch}", c.answer["sha"], c.verified)
    if c.apart:
        # `sdlc.KEPT_REF` holds its commits now, so the branch goes to the base branch's tip, from
        # the commit kept alone, where `branch -d` accepts it. A branch somebody pushed by hand may
        # have an upstream, which `-d` would measure it against instead.
        tip = sdlc._git(main, "rev-parse", f"refs/heads/{c.trunk}")
        sdlc._git(main, "update-ref", f"refs/heads/{branch}", tip, c.verified)
        sdlc._git(main, "branch", "--unset-upstream", branch)
    err = sdlc._git_err(main, "branch", "-d", branch)
    if err is not None:
        return err
    # A resolution's refs (`cmd_resolve()`) go with the branch, the work they kept landed. A full
    # refname as the pattern lists that ref, or one under it, never a sibling branch's.
    resolve = [sdlc._resolve_ref(which, branch) for which in sdlc.RESOLVE_REFS]
    named = (start, *resolve)
    listing = sdlc._git(main, "for-each-ref", "--format=%(refname)", *named) or ""
    there = set(listing.splitlines()) & set(named)
    # Its start is on the `Close` commit now; a ref left behind is said, never refused.
    if start in there and (gone := sdlc._git_err(main, "update-ref", "-d", start)):
        report["base_ref"] = f"{start} kept: {gone}"
    if c.entry is not None:
        _forget_proposal(c)
    for ref in resolve:
        if ref in there and (left := sdlc._git_err(main, "update-ref", "-d", ref)):
            report.setdefault("resolve_refs", []).append(f"{ref} kept: {left}")
    return None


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
    """The base branch's `land_deploy`, read from its config as it was before the merge: the one
    host command close runs for a landed change, after the push and before the cleanup, never
    retried, and nothing read into what it prints but a handover exit's one `command` line. Never
    a refusal, like the push and the cleanup: the change has landed, so `stopped` is a report key,
    never a failed close. It runs at most once per close, a rerun included (448 R5, R8; 488 R6):
    only while this close holds `DEPLOY_LOCK`, its entry in `DEPLOY_RECORD` is `deploying` (moved
    by `DEPLOY_LIFECYCLE`) and no close has started it."""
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
        *(["--way", c.way] if c.way != "pr" else []),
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
    by publish, by close and release when `git.push` names them, and by a direct landing's
    `_push_direct`, of its `Close` to the base branch alone, whatever `git.push` says (682).
    Never --force: a remote that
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
    know, a base config that won't parse (`sdlc._land_unread()`, 679), or `--unrecorded` with
    nothing proposed, is a refusal, and says so by going this way. A drop never proposed goes this
    way only to make no commit (`c.apart`)."""
    main, branch, trunk = c.main, c.branch, c.cfg["git"]["base"]
    c.entry = sdlc.proposals(main).get(branch)
    c.apart = c.kind == "dropped" and _drops_apart(main, c.cfg, branch)
    if c.entry is not None:
        return True
    if c.tidy:
        c.report["refusals"].append(
            f"--unrecorded: {branch} has no pull request recorded, so close it without the flag"
        )
        return True
    if c.kind not in ("shipped", "dropped") or sdlc.trunk_refusal(
        main, trunk, c.cfg["git"]["base_source"]
    ):
        return c.apart
    landed = sdlc._git(main, "merge-base", "--is-ancestor", branch, trunk) is not None
    # A merge already made here was made on a config that parsed; anything else refuses (679).
    if not landed and (why := sdlc._land_unread(main, f"refs/heads/{trunk}", trunk)):
        c.apart = False
        c.report["refusals"].append(why)
        return True
    if c.kind != "shipped":
        return c.apart
    # The branch's full name: a tag with its name would win over it (682 R7).
    at = sdlc._config_at(main, sdlc.BASE_REF + branch if landed else f"refs/heads/{trunk}")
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


def _refuse(c: _Close, *why: str) -> int:
    """Close's report with each `why` refused, and exit 1."""
    c.report["refusals"] += why
    return _emit(c.report, 1)


# ------------------------------------------------ what it reads


def _ask_remote(
    main: Path, *args: str, env: dict | None = None, timeout: float | None = None
) -> subprocess.CompletedProcess:
    """A git command that reads the remote. As a push does, it never asks: no terminal prompt and
    stdin closed, so a remote that wants a password fails at once. With `timeout`, git runs in a
    process group of its own, ended whole past it (`sdlc._communicate_whole()`), so a transport
    helper git started can't hold the wait open; that run answers exit -1, saying so."""
    if timeout is None:
        return subprocess.run(
            ["git", "-C", str(main), *args], capture_output=True, encoding="utf-8",
            errors="replace", stdin=subprocess.DEVNULL,
            env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0", **(env or {})}),
        )  # fmt: skip
    proc = subprocess.Popen(
        ["git", "-C", str(main), *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
        env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0", **(env or {})}), **sdlc._own_group(),
    )  # fmt: skip
    try:
        stdout, stderr = sdlc._communicate_whole(proc, timeout)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(proc.args, -1, "", f"timed out after {timeout}s")
    return subprocess.CompletedProcess(proc.args, proc.returncode, stdout, stderr)


def _remote_tip(c: _Close, branch: str) -> tuple[str | None, str | None]:
    """(the commit `branch` is at on the remote, or None with no such branch; why it can't be
    read)."""
    made = _ask_remote(c.main, "ls-remote", c.remote, f"refs/heads/{branch}")
    if made.returncode != 0:
        return None, f"couldn't read {branch} on {c.remote}: {made.stderr.strip()}"
    return _listed_tip(made.stdout, branch), None


def _listed_tip(listed: str, branch: str) -> str | None:
    """The commit `ls-remote`'s output `listed` gives `refs/heads/<branch>` itself, or None: its
    pattern matches any ref ending in it (`refs/heads/a/refs/heads/main`), listed first (708
    R14)."""
    named = [line.split() for line in listed.splitlines()]
    return next((w[0] for w in named if w[1:] == [f"refs/heads/{branch}"]), None)


def _held_here(main: Path, *shas: str | None) -> bool:
    """Whether every one of `shas` is a commit this repo holds: `--check` never brings one in."""
    return all(s and sdlc._git(main, "cat-file", "-e", f"{s}^{{commit}}") is not None
               for s in shas)  # fmt: skip


def _read_base(c: _Close) -> str | None:
    """Set `c.tip`, the base branch's commit on the remote: why it can't be read, or None. A close
    fetches it into the remote-tracking ref; `--check` only asks."""
    if c.check_only:
        c.tip, why = _remote_tip(c, c.trunk)
        return why or (None if c.tip else f"{c.remote} has no {c.trunk}")
    c.tip, why = _fetch_base(c.main, c.remote, c.trunk)
    return why


def _fetch_base(
    main: Path, remote: str, trunk: str, timeout: float | None = None
) -> tuple[str | None, str | None]:
    """Fetch the base branch from `remote` into its remote-tracking ref: (its tip, why it
    couldn't be read), past `timeout` seconds stopped when one is given."""
    ref = f"refs/remotes/{remote}/{trunk}"
    made = _ask_remote(main, "fetch", "-q", remote, f"+refs/heads/{trunk}:{ref}", timeout=timeout)
    if made.returncode != 0:
        return None, f"couldn't fetch {trunk} from {remote}: {made.stderr.strip()}"
    tip = sdlc._git(main, "rev-parse", "--verify", "-q", ref)
    return tip, None if tip else f"{remote} has no {trunk}"


# 681: how long the pull's fetch may take before it leaves the base as it is, with a note.
PULL_BASE_TIMEOUT = 30
# 681 R12: what a process of the plugin's own, read in place, runs from its main checkout: every
# directory autopilot's `code_digests()` hashes, the factory's included, so a pull never changes
# the code under a running process.
RUNNING_CODE = ("scripts/", "guide/", "templates/", "hooks/", ".claude-plugin/", "plugins/factory/")


def pull_base(main: Path, cfg: dict) -> dict | None:
    """Bring the local base branch up to the remote's before a change starts from it (681): `new
    --worktree`, `base` and `resolve`'s start call it, and a local landing's run through
    `landing_pull()` (685). None, having done nothing, where
    `[release] remote` isn't a remote here. Else the report: `state` `current`, `pulled`, `ahead`
    or `left`, `from` and `to` the local base before and after, `commits` (pulled in; for `ahead`
    those the remote lacks; for `left` those the remote has beyond the local base), `why` for
    `ahead` and `left`, and `command`, the hand command where there is one.

    For `new`, `base`, `resolve` and `pull-base`, a write before its WAIT, by a named exception
    (a landing's, after its yes, is inside its approval): the local base moves only
    forward, only to what the remote already holds, only from a main checkout that has it out with
    no uncommitted tracked change, by `merge --ff-only` (`_ff_base()`, close's own). It decides
    nothing a yes hasn't seen: every landing brings the same commits in, and nothing of the
    person's is touched. The fetch runs outside `_main_lock()`, bounded by `PULL_BASE_TIMEOUT`;
    what it read is checked again under the lock before the move. A base that is ahead, has
    diverged, or can't be read is left as it is, with why, never a refusal. In the plugin's own
    repo read in place, a range touching `RUNNING_CODE` is left for the person, with the command.
    No push, no deploy, no host command: a pull is not a landing, and there is no undo, since the
    next pull would bring the same commits in again."""
    remote, trunk = cfg["release"]["remote"], cfg["git"]["base"]
    if not trunk or sdlc._git(main, "remote", "get-url", remote) is None:
        return None
    head = f"refs/heads/{trunk}"
    before = sdlc._git(main, "rev-parse", "--verify", "-q", head)
    report = {"remote": remote, "branch": trunk, "state": "current", "from": before,
              "to": before, "commits": 0, "why": None, "command": None}  # fmt: skip

    def count(span: str) -> int:
        said = sdlc._git(main, "rev-list", "--count", span) or "0"
        return int(said) if said.isdigit() else 0

    def holds(older: str, newer: str) -> bool:
        return sdlc._git(main, "merge-base", "--is-ancestor", older, newer) is not None

    def left(why: str, commits: int = 0, command: str | None = None) -> dict:
        now = sdlc._git(main, "rev-parse", "--verify", "-q", head)
        report.update(state="left", why=why, commits=commits, command=command, to=now)
        return report

    tip, why = _fetch_base(main, remote, trunk, timeout=PULL_BASE_TIMEOUT)
    if why:
        return left(why)
    if before is None:
        return left(f"there is no local {trunk} to bring up to {remote}'s")
    with _main_lock(main):
        local = sdlc._git(main, "rev-parse", "--verify", "-q", head) or before
        report["from"] = report["to"] = local
        if local == tip:
            return report
        if holds(tip, local):
            n = count(f"{tip}..{local}")
            report.update(state="ahead", commits=n,
                          why=f"{trunk} has {n} commit(s) {remote} lacks")  # fmt: skip
            return report
        if not holds(local, tip):
            return left(
                f"{trunk} and {remote}'s have diverged: publish {trunk}'s own commits "
                "(/sdlc:publish) or set them aside, and the next pull brings it up",
                count(f"{local}..{tip}"),
            )  # fmt: skip
        n = count(f"{local}..{tip}")
        on = sdlc._git(main, "symbolic-ref", "-q", "--short", "HEAD")
        if on != trunk:
            return left(f"the main checkout has {on or 'no branch'} out, not {trunk}", n)
        if any(code != "??" for code, _ in sdlc._status_entries(main)):
            return left("the main checkout has uncommitted changes to tracked files", n)
        own = sdlc.PLUGIN_DIR.resolve() == main.resolve() and sdlc._own_repo(main)
        if own and sdlc._git(main, "diff", "--name-only", local, tip, "--", *RUNNING_CODE):
            return left(
                f"{remote}'s brings new code under the running plugin: pull it by hand",
                n, f"git -C {main.as_posix()} merge --ff-only {remote}/{trunk}",
            )  # fmt: skip
        if err := _ff_base(main, trunk, tip):
            return left(f"git refused the fast-forward: {err}", n)
    report.update(state="pulled", commits=n, to=tip)
    return report


def landing_pull(main: Path, cfg: dict, check_only: bool) -> dict | None:
    """What a local landing finds of the remote's base before it writes (685): close's
    (`_pull_refusals()`) and release's reading. None, having done nothing, where `[release]
    remote` isn't a remote here. Else `remote`, `branch`, `state`, `tip` (the remote's base, None
    while unknown), `commits`, `why` and `command`. The remote is asked by `ls-remote` first, which
    tells one with no base branch (`absent`) from one that can't be read (`unreadable`), and
    settles `current` and `ahead` (`commits`: the local base's own) with no fetch. `--check` stops
    there and fetches nothing: `behind`, `commits` those the remote has, None while its tip isn't
    held here, where diverged can't be told from behind; or `diverged`. A run brings the base up
    through `pull_base()`, whose rule for when it may move is the only one: `pulled`, or, with the
    tip it fetched, `current`, `ahead`, `diverged` (`commits`: the remote's own, both counts in
    `why`), or `left` with its `why` and `command`. It decides no refusal: each caller does."""
    remote, trunk = cfg["release"]["remote"], cfg["git"]["base"]
    if not trunk or sdlc._git(main, "remote", "get-url", remote) is None:
        return None
    report = {"remote": remote, "branch": trunk, "state": "current", "tip": None, "commits": 0,
              "why": None, "command": None}  # fmt: skip
    asked = _ask_remote(main, "ls-remote", remote, f"refs/heads/{trunk}", timeout=PULL_BASE_TIMEOUT)
    if asked.returncode != 0:
        why = asked.stderr.strip() or f"exited {asked.returncode}"
        report.update(state="unreadable", commits=None, why=f"couldn't read {remote}: {why}")
        return report
    tip = _listed_tip(asked.stdout, trunk)
    if tip is None:
        why = f"{remote} has no {trunk} yet: a push makes it"
        report.update(state="absent", commits=None, why=why)
        return report
    report["tip"] = tip

    def count(span: str) -> int:
        said = sdlc._git(main, "rev-list", "--count", span) or "0"
        return int(said) if said.isdigit() else 0

    def holds(older: str, newer: str) -> bool:
        return sdlc._git(main, "merge-base", "--is-ancestor", older, newer) is not None

    def ours(local: str, there: str) -> dict | None:
        """The reading where the remote's tip `there` is held here, as far as it settles one."""
        if local == there:
            return {"state": "current", "commits": 0}
        if holds(there, local):
            return {"state": "ahead", "commits": count(f"{there}..{local}")}
        if holds(local, there):
            return {"state": "behind", "commits": count(f"{local}..{there}")}
        mine, theirs = count(f"{there}..{local}"), count(f"{local}..{there}")
        return {"state": "diverged", "commits": theirs, "why": (
            f"{trunk} and {remote}'s have diverged: {trunk} has {mine} commit(s) {remote} lacks, "
            f"and {remote} has {theirs} commit(s) {trunk} lacks"
        )}  # fmt: skip

    local = sdlc._git(main, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}")
    found = ours(local, tip) if local and _held_here(main, tip) else None
    if found and (check_only or found["state"] in ("current", "ahead")):
        return {**report, **found}
    if check_only:
        return {**report, "state": "behind", "commits": None}
    pulled = pull_base(main, cfg) or {}
    if pulled.get("state") == "pulled":
        report.update(state="pulled", tip=pulled["to"], commits=pulled["commits"])
        return report
    now = sdlc._git(main, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}")
    found = ours(now, tip) if now and _held_here(main, tip) else None
    if found is None:
        # The fetch never brought the tip `ls-remote` named: the remote can't be read after all.
        why = pulled.get("why") or f"couldn't fetch {trunk} from {remote}"
        report.update(state="unreadable", commits=None, why=why)
        return report
    if found["state"] == "behind":
        why = pulled.get("why") or f"{trunk} is behind {remote}'s and wasn't brought up"
        found = {"state": "left", "commits": found["commits"], "why": why,
                 "command": pulled.get("command")}  # fmt: skip
    return {**report, **found}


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
    reading, so close never takes a commit on a remote branch as its own unasked. The entry is
    never made with the pull request's number, so the first close on that machine asks."""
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
    """Push the commit `sha` to a change's own branch on the remote, to the release's
    (`sdlc.RELEASE_BRANCH`) or to a retrospective's, a setup refresh's or a register move's
    (`sdlc.RECORD_BRANCH_RE`), or with an empty `sha` delete that branch; why not, or None. The
    plugin's only forced push, and only this far: with a lease naming the exact commit expected
    there (`expected`, None for no branch yet), so a commit anyone else pushed since is refused and
    never lost, and never the base branch or a branch of another name. It never asks for a
    password either."""
    ours = sdlc.DIR_RE.match(branch) or branch == sdlc.RELEASE_BRANCH
    if branch == trunk or not (ours or sdlc.RECORD_BRANCH_RE.fullmatch(branch)):
        return (
            f"{branch} isn't a change's own branch, {sdlc.RELEASE_BRANCH}, a retrospective's or a "
            "setup refresh's: nothing else is pushed this way"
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
        return _ff_base(c.main, c.trunk, c.tip)


def _ff_base(main: Path, trunk: str, tip: str | None) -> str | None:
    """Fast-forward the base branch the main checkout has out to `tip`: why not, or None, and
    nothing when it is there already. Under the caller's `_main_lock()`. Close's move and the
    pull's (`pull_base()`) alike, never forced."""
    if sdlc._git(main, "rev-parse", trunk) == tip:
        return None
    return sdlc._git_err(main, "merge", "--ff-only", "-q", tip)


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


# ------------------------------------------------ a drop recorded on its issue alone
#
# Where the base branch takes changes only through a pull request, a `Drop` commit can't reach it
# (554): GitHub's rebase would replay the dropped code. The change's closed issue is the record, and
# `sdlc.KEPT_REF` keeps the branch's commits in this clone, before the worktree or the branch goes.


def _drops_apart(main: Path, cfg: dict, branch: str) -> bool:
    """Whether dropping `branch` makes no commit: `[git] land` is `"pr"` on the base branch, which
    holds no `Drop` commit of it. One recorded there before the key was set finishes as it began."""
    trunk = cfg["git"]["base"]
    if sdlc.trunk_refusal(main, trunk, cfg["git"]["base_source"]):
        return False
    return sdlc._base_land(main, cfg) == "pr" and not _drop_commit(main, branch, trunk)


def drop_clause(main: Path, cfg: dict, branch: str) -> str:
    """What closing a drop that makes no commit does, once any pull request is withdrawn, as close's
    question and `drop --check`'s both say it."""
    wipe = _cleanup_plan(cfg, cfg, branch.split("-")[0])
    return (
        f"archive it to its GitHub issue #{int(branch.split('-')[0])} and close that as not "
        f"planned, its only record, with no commit on {cfg['git']['base']}, keep its last commit "
        f"in this clone under {sdlc.KEPT_REF}{branch}, then remove its worktree and delete its "
        "branch" + (f", then run {wipe['command']}" if wipe and wipe["runs"] else "")
    )
