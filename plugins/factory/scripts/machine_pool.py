"""machine_pool — the machine's slots and admission, apart from `factory.py` (491).

Every heavy step the factory starts (a gate, `check`, `precheck`, `accept`, an agent's session or
each command it runs but a slot-free read, `slot_free()`, or a remote check, 664) holds a share
of one pool, the base branch's `[machine] slots` (else the usable cores), each slot a lock on a
file of its own in the git common dir (never the core's `sdlc.lock`), held on an open descriptor
the OS frees however the step ends (`_machine()`, `machine_slots()`).

**Weights.** A step's fixed weight is the plugin's alone, a pure function of the pool
(`step_weight()`): a gate and an accept `GATE_SHARE` of it, an agent 1, a UI reviewer 2, each
between 1 and the pool. A step admitted by measured fit takes `fit_weight()` instead, its cores'
share of the pool from the 90th percentile of its step and level's last runs in `MACHINE_HISTORY`
(an agent's command's of its size, 566; `measured_cores()`), never above its fixed weight, and
falls back to the fixed weight with no history or no CPU reading. A gate on its fixed weight
holds the gates' one turn, slot 0 (`gate_turns()`); an agent locks only the top of the pool, the
agents' room (`slot_range()`), so a check inside its session always finds the rest. The one
exception is an agent's `small` command where the base branch's round gates run remotely first
(`_machine()`'s `wide`, 598): it may take the wide room, every slot but the turn, since it never
waits on a check inside it, and while a gate or an accept waits in the queue it keeps to the
agents' room (`take_plan()`). Each step is told its share in `SDLC_CPUS` (`machine_share()`).

**The queue.** A step that waits leaves a ticket beside the slots, its lock taken before its
content is written, so a ticket no process holds is a step gone. A freed slot goes by
`queue_order()`: `land`, then `urgent` (the person's mark, or a `normal` ticket waiting
`URGENT_AFTER`), then `normal`; then more dependents, the longest wait, the token. `take_plan()`
gives each ticket ahead what `slot_pick()` would give it, so a light step never starves a heavy
one and none waits behind one that couldn't start. Those pure rules (the weights, the turns, the
slot picks, the queue's order) and the readers of a ticket, an urgent mark and a hold are
`run_records.py`'s alone, the one reader both scripts load, which this code reads as
`factory.run_records.<name>` and `sdlc.py`'s hand gate as `run_records.<name>` (495): no copy of
them is kept here.

**Holds and readings.** A step holding its slots keeps a hold beside them (`HOLD_NAME`, its lock
first, as a ticket's), which only `machine_slots()` removes once dead. Each memory reading is kept
in `MACHINE_READING`; a step that waited adds its wait to its change's `MACHINE_WAITS`, and what
its block used to `MACHINE_USE` and `MACHINE_HISTORY` (a block under `HISTORY_MIN_WALL` only when
its caller marks its work as run to its end, `done`, 574). Recording never stops a step nor
changes when it starts: every write goes through `factory._record_write()`, its `OSError` dropped.

**Pressure.** Slots found free while the machine reports memory pressure (`memory_pressure()`,
each platform's reader imported or run inside it alone) are let go and memory read again every
`MEMORY_POLL`; a step admitted by fit also waits while the CPU is stalled or its cores don't fit
(`cpu_reading()`). Every wait shares one clock, past which the step raises `SlotWaitExpired` or
`MemoryWaitExpired`, holding nothing. `outside_pressure()` alone decides from whose memory the
pressure is, read as an agent's session starts, as `command-run` gives up and for a memory wait's
words (`memory_wait()`, 665), never by admission.

The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is one of the pool's named entries or only code here calls it, and none here is one
`run_records.py` defines (its `test_no_record_reader_is_defined_twice`). So `factory.py` keeps
every constant, regex and path this code reads but a record's (the ticket, hold, urgent and
reading names, `GATE_SHARE`, `STEP_KINDS` …, read as `factory.run_records.<name>` from
`run_records.py`, the one reader both scripts load, as `sdlc.py`'s hand gate reads them), the
lock and write primitives the ledgers and run locks
share (`_slot_dir()`, `_try_lock()`, `_write_atomic()`), the busy locks, the two wait exceptions,
and the per-command slots (`command_slots()`), which reach the pool only through
`machine_slots()`.

`factory.py` loads this file by path and binds `factory` here to a live view of its own names right
after, as it does `holding.py` (the factory never imports `sdlc.py`, and neither does this file).
Every name this code shares with the rest of the script is read as `factory.<name>` when it runs,
so a test's stand-in on the loaded `factory` module (its `SLOT_WAIT`, its `_record_write`) reaches
it; `factory.py` calls `machine_pool.<name>`, its modules and the tests
`factory.machine_pool.<name>`. `factory` is unbound while this file loads, so nothing evaluated at
load may read it.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from collections.abc import Iterator
from contextlib import contextmanager, suppress
from pathlib import Path

factory = None


def _machine(root: Path) -> tuple[dict, list[str]]:
    """The machine's budget as the base branch holds it (355 R1, 475 R1): `machine_of()` its
    `[machine] slots`, else the usable cores, the gates' turns fixed at one, and the wide room
    open where its round gates run remotely first (598 R7). A change can't give its own steps more
    of the machine. A bad value or key is a warning that leaves the default."""
    base = factory._base_factory(root)
    table, warnings = base.get("machine", {}), []
    slots = None
    if not isinstance(table, dict):
        warnings.append("machine must be a table holding slots, a whole number of 1 or more")
        table = {}
    warnings += [
        f"unknown key machine.{key}" for key in table if key not in factory.DEFAULTS["machine"]
    ]
    if "slots" in table:
        value = table["slots"]
        if isinstance(value, int) and not isinstance(value, bool) and value >= 1:
            slots = value
        else:
            warnings.append(
                "machine.slots must be a whole number of 1 or more, so the usable cores run"
            )
    return machine_of(slots or usable_cores(), factory._round_remote(root)), warnings


def machine_of(slots: int, wide: bool = False) -> dict:
    """The machine's budget a step reads: `slots`, a gate's weight in the pool, and `wide`,
    whether an agent's `small` command may take the wide room (598 R7): `_machine()` sets it where
    the base branch's round gates run remotely first (`factory._round_remote()`), never from the
    checkout. The gates' turns are one, which no config sets (475), so no key holds them (481)."""
    slots = max(1, slots)
    return {
        "slots": slots, "gate_weight": factory.run_records.step_weight("gate", slots),
        "wide": wide,
    }  # fmt: skip


def gate_dependents(root: Path, change: str) -> int:
    """How many open changes wait on `change` (309 R6): each change worktree's own, not `stage:
    dropped` and not `change` itself, whose `depends_on:` or `runs/held.md` names it, matched by
    `names_change()`, each counted once. A tree whose `intent.md` won't read (not UTF-8, or gone
    under a close) is skipped: an ordering hint never stops a gate. Its own reading, never
    `_change_trees()`'s, so `dep_states()` keeps its own."""
    count = 0
    for path, name in factory.worktrees(root):
        if name == change or not factory.DIR_RE.match(name):
            continue
        folder = path / factory.work_rel(path) / name
        try:
            text = (folder / "intent.md").read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if factory.run_records.frontmatter(text).get("stage") == "dropped":
            continue
        ids = [*factory.depends_ids(text), *(factory.run_records.held(folder) or [])]
        count += any(factory.names_change(change, i) for i in ids)
    return count


def _take_ticket(
    where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1,
    turn: bool = True, wide: bool = False, step: str | None = None, task: str | None = None,
) -> tuple[str, int]:  # fmt: skip
    """Put a ticket in line: its lock taken first, then its content written, so a ticket is never
    readable without a live holder. `turn` False for a gate that needs no turn (370 R1); `wide`
    for an agent's `small` command that may take the wide room (598 R2). Its first wait is
    `deciding`, until its first check (665 R3), and it names its `step` key and an agent
    session's `task` when given (R11). Returns its token and the lock's descriptor."""
    token = f"{os.getpid()}-{os.urandom(4).hex()}"
    fd = os.open(
        where / factory.run_records.TICKET_LOCK.format(token), os.O_RDWR | os.O_CREAT, 0o644
    )
    try:
        factory._try_lock(fd)
        ticket = {"change": change, "level": level, "dependents": dependents,
                  "pid": os.getpid(), "since": time.time(), "kind": kind,
                  "weight": weight, "turn": turn, "wide": wide,
                  "wait": {"kind": "deciding"}, **({"step": step} if step else {}),
                  **({"task": task} if task else {})}  # fmt: skip
        factory._write_atomic(
            where / factory.run_records.TICKET_NAME.format(token), json.dumps(ticket)
        )
    except BaseException:
        os.close(fd)
        (where / factory.run_records.TICKET_LOCK.format(token)).unlink(missing_ok=True)
        raise
    return token, fd


def _drop_ticket(where: Path, token: str, fd: int | None) -> None:
    """Take a ticket out of line: its content first, then its lock let go and its file removed.
    `fd` None for a dead ticket's, whose lock the caller holds no descriptor of."""
    _drop_pair(
        where / factory.run_records.TICKET_NAME.format(token),
        where / factory.run_records.TICKET_LOCK.format(token),
        fd,
    )


def _drop_pair(content: Path, lock: Path, fd: int | None) -> None:
    """Remove a ticket's or a hold's `content`, then let its `lock` go (`fd`, when this process
    holds it) and remove it, each step on its own: a step that fails never stops the next."""
    for step in ("json", "fd", "lock"):
        try:
            if step == "json":
                content.unlink(missing_ok=True)
            elif step == "fd" and fd is not None:
                factory._unlock(fd)
                os.close(fd)
            elif step == "lock":
                lock.unlink(missing_ok=True)
        except OSError:
            pass  # another reader cleared it first, or Windows holds it open a moment longer


def _note_cause(where: Path, token: str, cause: str, wait: dict | None = None) -> None:
    """Rewrite ticket `token` with why it waits (359 R2), and which wait it is with `wait`, in the
    one rewrite, so no reader sees a wait without its cause (665 R10); everything else as
    written."""
    path = where / factory.run_records.TICKET_NAME.format(token)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            said = {"cause": cause, **({"wait": wait} if wait is not None else {})}
            factory._record_write(path, json.dumps({**data, **said}))
    except (OSError, ValueError):
        pass


def _note_ticket(where: Path, token: str, **fields: object) -> None:
    """Rewrite ticket `token` with `fields` over it, everything else as written: a step admitted
    by fit that falls back to its fixed weight rewrites its `weight` (366 R8)."""
    path = where / factory.run_records.TICKET_NAME.format(token)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            factory._record_write(path, json.dumps({**data, **fields}))
    except (OSError, ValueError):
        pass


def _read_memory(where: Path, cpu: dict | None = None) -> bool:
    """`_short_of_memory()`, with its reading kept in `MACHINE_READING` (359 R5), and beside it,
    with `cpu`, the last CPU reading the step took (`_read_cpu()`'s, as it entered or as it last
    polled), its 1-minute `load`, the usable `cores` and whether PSI said `stalled` (449): a
    record of a reading already taken, never a new one, nor an input to admission; with none, the
    memory reading alone. And memory wanted and has (464 R3), `memory_figures()`'s, as
    `mem_wanted`, `mem_has`, `mem_parts` and, where the platform names a level, `mem_critical`:
    a record too, left out when they won't read, and never passed back, so no ratio of them ever
    admits or holds a step. Under pressure alone, `mem_own`, the bytes the factory's own steps
    hold, and `mem_outside`, the largest process outside them by name and bytes (468 R4), left
    out when the process list won't read; the dict kept is left in `_LAST_READING` for
    `outside_pressure()`, the one rule that reads it, never for admission."""
    factory._READING.clear()
    short = _short_of_memory()
    kept: dict = {"pressure": factory._READING.pop("pressure", short), "at": factory._utc_now()}
    if cpu is not None:
        kept.update(load=cpu["load"], cores=usable_cores(), stalled=cpu["stalled"])
    figures = None
    with suppress(Exception):  # figures that won't read are left out, never a failed step
        figures = memory_figures()
    if isinstance(figures, dict):
        kept.update(mem_wanted=figures.get("wanted"), mem_has=figures.get("has"),
                    mem_parts=figures.get("parts"))  # fmt: skip
        if figures.get("critical") is not None:
            kept["mem_critical"] = figures["critical"]
    # Under pressure alone, whose memory it is (468 R4): the factory's own share and the largest
    # process outside it, left out when the list won't read.
    if kept["pressure"] is True:
        procs = None
        with suppress(Exception):
            procs = process_list()
        if procs:
            split = memory_split(procs, _factory_roots(where))
            kept.update(mem_own=split["own"], mem_outside=split["outside"])
    factory._LAST_READING["reading"] = kept
    with suppress(OSError):
        factory._record_write(where / factory.run_records.MACHINE_READING, json.dumps(kept))
    return short


def _take_hold(where: Path, hold: dict) -> tuple[str | None, int | None]:
    """Keep `hold` beside the slots (359 R4): its lock taken first, then its content written.
    Its token and the lock's descriptor, or `(None, None)` when it couldn't be kept."""
    token = f"{os.getpid()}-{os.urandom(4).hex()}"
    lock = where / factory.run_records.HOLD_LOCK.format(token)
    try:
        fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    except OSError:
        return None, None
    try:
        factory._try_lock(fd)
        factory._record_write(where / factory.run_records.HOLD_NAME.format(token), json.dumps(hold))
    except OSError:
        _drop_pair(where / factory.run_records.HOLD_NAME.format(token), lock, fd)
        return None, None
    return token, fd


def _clear_dead_holds(where: Path) -> None:
    """Remove every hold whose lock no process holds, json first: the factory's alone."""
    head, tail = factory.run_records.HOLD_NAME.split("{}")
    try:
        found = sorted(where.glob(factory.run_records.HOLD_GLOB))
    except OSError:
        return
    for path in found:
        lock = where / factory.run_records.HOLD_LOCK.format(path.name[len(head) : -len(tail)])
        if not factory._ticket_alive(lock):
            _drop_pair(path, lock, None)


def _append_wait(record: Path, row: dict) -> None:
    """Add a step's wait to its change's `MACHINE_WAITS` (359 R10), only into a `runs/` the change
    already has, as `_use_end()` writes (374 R13): core reads that folder as the mark of a factory
    run, so a `check` on a change built by hand that waits leaves it as it was. A factory run has
    its `runs/` before its first held step."""
    if not (record / factory.run_records.MACHINE_WAITS).parent.is_dir():
        return
    with suppress(OSError):
        factory._record_write(
            record / factory.run_records.MACHINE_WAITS, json.dumps(row) + "\n", append=True
        )


def _children_usage() -> tuple[float, int] | None:
    """The CPU seconds (user + system) of this process's children that have ended and been
    waited for, and the largest `ru_maxrss` among them in KiB (360 R2): the operating system's
    own accounting, `getrusage(RUSAGE_CHILDREN)`. `ru_maxrss` is bytes on macOS, KiB on Linux.
    None where there is none (`resource` is POSIX only, imported here alone, R5) or reading it
    fails in any way: measuring never stops a step (R6)."""
    try:
        import resource

        usage = resource.getrusage(resource.RUSAGE_CHILDREN)
        peak = int(usage.ru_maxrss)
        return (
            float(usage.ru_utime) + float(usage.ru_stime),
            peak // 1024 if sys.platform == "darwin" else peak,
        )
    except Exception:  # any failure to read is no reading, never a failed step
        return None


def _use_start() -> tuple[tuple[float, int] | None, float, str]:
    """What `_use_end()` measures a block from: the children's usage, the clock and the stamp."""
    return _children_usage(), time.monotonic(), factory._utc_now()


def _use_end(
    record: Path | None, start: tuple, fields: dict, where: Path | None = None,
    size: str | None = None, ran: bool = False, done: dict | None = None,
) -> None:  # fmt: skip
    """Add a held block's use to its change's `MACHINE_USE` (360 R1): `fields` (step, kind,
    level, share, weight, nested, pool, admitted) with when it ran, its `wall` and `cpu` seconds,
    and `peak_kb`, null unless the block raised the children's peak (R2). Nothing with no
    `record` or no accounting at either end (R5); a failure of any kind writes nothing (R6). Only
    into a `runs/` the change already has: core reads that folder as the mark of a factory run
    (the hand gate, the board, `status`), so a `check` on a change built by hand leaves it as it
    was. And, with `where`, the git common dir, its cores added to `MACHINE_HISTORY` first, with
    or without a `record` (366 R4), so a `check` by hand teaches the history too, but only for a
    block that held `HISTORY_MIN_WALL` or longer (375), or a shorter one its step says `ran` to
    its end (574: every acceptance check gave an exit), its `size` beside `step` when given
    (566), and whichever of `factory.HISTORY_FIELDS` its caller set in `done` (575: a command's
    `seconds` and `scope`, a remote's `remote` and `overhead`)."""
    keep = record is not None and (record / factory.run_records.MACHINE_USE).parent.is_dir()
    if not keep and where is None:
        return
    try:
        before, t0, since = start
        after = _children_usage()
        if before is None or after is None:
            return
        wall = round(time.monotonic() - t0, 3)
        cpu = round(max(0.0, after[0] - before[0]), 3)
        if where is not None and (wall >= factory.HISTORY_MIN_WALL or (ran and wall > 0)):
            _append_history(where, {"step": fields["step"], "level": fields["level"],
                                    **({"size": size} if size else {}),
                                    "cores": round(cpu / wall, 3),
                                    **{k: done[k] for k in factory.HISTORY_FIELDS
                                       if done and k in done},
                                    "at": factory._utc_now()})  # fmt: skip
        if not keep:
            return
        row = {
            **fields, "since": since, "until": factory._utc_now(), "wall": wall, "cpu": cpu,
            "peak_kb": after[1] if after[1] > before[1] else None,
        }  # fmt: skip
        factory._record_write(
            record / factory.run_records.MACHINE_USE, json.dumps(row) + "\n", append=True
        )
    except Exception:  # measuring never stops a step, nor masks what the step raised
        pass


def _ran(done: dict | None) -> bool:
    """Whether a held block's caller marked its work as run to its end (574)."""
    return bool(done and done.get("ran"))


def _append_history(where: Path, row: dict) -> None:
    """Add `row` to `MACHINE_HISTORY` in `where` (366 R4), and past `HISTORY_BYTES` rewrite it,
    atomically, keeping the last `HISTORY_ROWS` rows of each `(step, level, size, scope)` in order
    (566: a row with no size is its own key, so the old rows a suite reads are kept apart; 575 R5:
    and a round gate's rows never trim a full one's away). A trim that
    races another step's append may drop that row: history is a measure, never a verdict. A
    failure of any kind writes nothing more and raises nothing."""
    path = where / factory.MACHINE_HISTORY
    try:
        factory._record_write(path, json.dumps(row) + "\n", append=True)
        if path.stat().st_size <= factory.HISTORY_BYTES:
            return
        rows = _history_rows(where)
        counts: dict[tuple, int] = {}
        kept = []
        for old in reversed(rows):
            key = (old.get("step"), old.get("level"), old.get("size"), old.get("scope"))
            counts[key] = counts.get(key, 0) + 1
            if counts[key] <= factory.HISTORY_ROWS:
                kept.append(old)
        factory._record_write(path, "".join(json.dumps(r) + "\n" for r in reversed(kept)))
    except Exception:  # the history never stops a step
        pass


def _history_rows(where: Path) -> list[dict]:
    """`MACHINE_HISTORY`'s rows in `where`, each line a JSON object; a line that won't read is
    skipped, and a file that won't read is no rows."""
    try:
        text = (where / factory.MACHINE_HISTORY).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    rows = []
    for line in text.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict):
            rows.append(row)
    return rows


def _live_tickets(where: Path, mine: str | None = None, drop: bool = True) -> list[dict]:
    """Every live ticket in line, each with its `token`; a dead one is removed, json first
    (309 R9), unless `drop` is false, for a reader that writes nothing (614 R15). `mine` is this
    gate's own, never tried."""
    head, tail = factory.run_records.TICKET_NAME.split("{}")
    out = []
    for path in sorted(where.glob(factory.run_records.TICKET_GLOB)):
        token = path.name[len(head) : -len(tail)]
        if token != mine and not factory._ticket_alive(
            where / factory.run_records.TICKET_LOCK.format(token)
        ):
            if drop:
                _drop_ticket(where, token, None)
            continue
        try:
            ticket = factory.run_records.read_ticket(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            ticket = None
        if ticket is not None:
            out.append({**ticket, "token": token})
    return out


def gate_queue_at(where: Path, mine: str | None = None, drop: bool = True) -> list[dict]:
    """The queue now, in order: every live ticket, the person's urgent marks, the clock; a dead
    ticket removed unless `drop` is false (`_live_tickets()`)."""
    records = factory.run_records
    try:
        urgent = records.read_urgent((where / records.URGENT_FILE).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        urgent = set()
    return records.queue_order(_live_tickets(where, mine, drop), urgent, time.time())


def _short_of_memory() -> bool:
    """Whether the machine reports memory pressure now: a reading that is missing, or that fails
    in any way, is no pressure (237 R7). The raw reading is left in `_READING` (359 R5)."""
    try:
        reading = memory_pressure()
    except Exception:  # any failure to read is no reading, never a failed gate
        reading = None
    factory._READING["pressure"] = reading if isinstance(reading, bool) else None
    return reading is True


def _slots_text(kind: str, need: int) -> str:
    """What a step of `kind` waits for, in words: `a gate slot`, `7 gate slots`, `an agent slot`."""
    if need == 1:
        return f"{'an' if kind[0] in 'aeiou' else 'a'} {kind} slot"
    return f"{need} {kind} slots"


def _use_text(kind: str, free: list[int], slots: int, wide: bool = False) -> str:
    """How full the pool is, for a waiting step of `kind`: an agent's own room told first, since
    its room can be full with the pool half free; the wide room for one that waits in it (598)."""
    if kind != "agent":
        return f"{slots - len(free)} of {slots} in use"
    room = factory.run_records.slot_range(kind, slots, wide)
    busy = sum(k not in free for k in room)
    pool = f"{slots - len(free)} of {slots} in the pool"
    who = "small commands" if wide else "agents"
    return f"{busy} of the {len(room)} slots {who} may hold in use; {pool}"


def _place_line(change: str, place: int, ticket: dict, waited: float, what: str) -> str:
    """What a waiting step says of its place in line (309 R13), counted from 1."""
    return (
        f"{change}: place {place + 1} in line for {what} ({ticket['effective']}; "
        f"{ticket['dependents']} open changes wait on it; waited {int(waited)}s)"
    )


def _take_place(
    fds: list[int], queue: list[dict], mine: str, slots: int, strict: bool
) -> tuple[list[int] | None, list[int]]:
    """The slots `take_plan()` gives ticket `mine` now, held, and every slot found free: each slot
    is tried in turn, the free ones held for a moment while the plan is made, then all but the
    plan's let go. None while it waits: a ticket ahead of this one is owed them."""
    free = [k for k, fd in enumerate(fds) if factory._try_lock(fd)]
    plan = factory.run_records.take_plan(queue, mine, set(free), slots, strict)
    for k in free:
        if k not in (plan or []):
            factory._unlock(fds[k])
    return plan, free


@contextmanager
def machine_slots(
    root: Path, machine: dict, change: str, kind: str = "gate", level: str = "normal",
    held: int = 0, *, step: str | None = None, record: Path | None = None,
    wait: float | None = None, size: str | None = None, done: dict | None = None,
    wide: bool = False, fallback: bool = False, task: str | None = None,
) -> Iterator[tuple[int | None, float]]:  # fmt: skip
    """Hold a step's weight in the machine's pool for the `with` block (355 R4), waiting its turn
    in the queue (309) and until the machine reports no memory pressure, and yield the first slot
    held (`k`) and how many seconds the wait took (0.0 for none). `machine` is `_machine()`'s;
    the weight `step_weight(kind, ...)`, less `held`, what the step's caller already holds (an
    agent's, for a check inside its session, R7): a need of 0 takes nothing and doesn't wait.
    While it waits it keeps a ticket at `level` (`land` or `normal`), of its kind and need, with
    the dependents `gate_dependents()` counts once, and takes its slots only when `take_plan()`
    gives them; the ticket goes once it holds them, and on every other way out. Slots found free
    under pressure are let go at once and memory read again every `MEMORY_POLL` (237 R8, R10), by
    the head and by a step behind it alike (317): with none of its slots free, memory is not read.
    Each wait says so once, on stderr, and the place line again when the place or the level
    changes; the waits share one clock of at most `wait` seconds (`SLOT_WAIT` when not given; an
    agent's command waits `COMMAND_WAIT`, 363 R7): past it, `SlotWaitExpired`
    (`MemoryWaitExpired` when its slots were free but memory short) is raised as the block is
    entered, holding nothing. Outside a git repo there is no pool: `(None, 0.0)`, and the step
    runs unlimited, with no memory wait.

    What it publishes (359), none of which changes when the step starts: its ticket's `cause`
    each time the reason it waits changes (R2), each memory reading (R5), a hold for as long as
    it holds its slots (R4), and, for `step` (the command, `kind` when not given) with a change
    folder `record`, the wait's row once it waited past the grace, taken or run out (R10).
    And, with a `record`, what the block used once it held it, on every way out of it (360 R1,
    R3), by `_use_end()`: a wait that ran out held nothing and writes none (R4). Measuring adds
    no wait and no lock, and changes no weight, share or slot taken (R6). A caller whose work ran
    to its end sets `done["ran"]` inside the block, and a block that left without raising then
    teaches the history however short it was (574); the fields of `factory.HISTORY_FIELDS` it
    sets there go onto its history row (575).

    Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
    (and `size`, an agent's command's kind, 566, which its history row keeps) from
    `MACHINE_HISTORY` and a CPU reading (`cpu_reading()`), its weight is `fit_weight()` of them,
    never above the fixed one, and once its slots are free it starts only while the CPU is not
    stalled and the cores in use (the larger of the load and `_reserved_cores()`, with those the
    steps ahead of it in line wait for on CPU, `_waiting_cores()`, so it never overtakes them)
    plus its own fit `usable_cores()`; else it lets them go, says `cpu` and its cores on its
    ticket and `waiting for cores` once (the cores reserved and the load, 566), and reads again
    every `CPU_POLL`, on the same clock, past which it is a `SlotWaitExpired`. Alone in
    the pool it never waits on cores (R7) but behind a step ahead of it in line waiting for them,
    which then has none ahead and starts, so every CPU wait ends; nor does a check inside an
    agent's session (`held`).
    With no measure or no reading as it enters it admits by the fixed weight exactly as before,
    and a reading that fails mid-wait falls back to it for good (R5, R8). Its hold and its use
    row say `admitted`; its share stays the fixed weight's (R10). A gate the cores check governs
    (admitted by fit, `held` 0) takes no turn, its ticket saying `turn: false`, until a fallback
    to the fixed weight, which takes one again (370 R1, R5).

    With `wide`, an agent's `small` command on a remote-first base branch (`command_hold()`), its
    ticket says so and it may take the wide room while no gate or accept waits (598 R2, R5); no
    other caller passes it, so every hold that may wait on a check inside its session keeps the
    agents' room.

    Which wait it is (665): its ticket and its hold name its step's key (`step_label()`, with
    `fallback` for the local run after a remote's exit 75, and an agent session's `task` on the
    ticket), and each poll that leaves it waiting writes its `wait` beside its `cause`: the slots
    wait `slot_wait()` names, and when that says a step ahead is owed its slots (`behind`,
    `turn-kept`), that one whatever memory and CPU go on to say (R6); else the memory branch's
    `memory_wait()` and the CPU branch's `cpu_wait()`. A slots wait is written only when its kind or
    whom it names moves, a memory or CPU wait at each of its polls (`wait_moved()`, R10), and the
    holds a slots wait names are read at most once a `MEMORY_POLL`."""
    where = factory._slot_dir(root)
    limit = factory.SLOT_WAIT if wait is None else wait
    slots = machine["slots"]
    weight = factory.run_records.step_weight(kind, slots)
    need = max(0, weight - held)
    used = {
        "step": step or ("agent" if kind == "ui-agent" else kind),
        "kind": "agent" if kind == "ui-agent" else kind, "level": level,
        "share": machine_share(weight, slots), "weight": need, "nested": held, "pool": slots,
        "admitted": "weight",
    }  # fmt: skip
    # Its mode, decided once as it enters (366 R5): `fit` only with a measure for its step and
    # level and a CPU reading now; else `weight`, today's, with no CPU read past this one.
    # `seen`, the last CPU reading it took, is kept with each memory reading (449), never read
    # for it: a step admitted by weight reads none, and keeps none.
    cores, seen = None, None
    if where is not None and need > 0:
        cores = measured_cores(_history_rows(where), used["step"], level, size)
        if cores is not None and (seen := _read_cpu()) is None:
            cores = None
    fixed_need = need
    if cores is not None:
        need = max(0, fit_weight(cores, slots, weight) - held)
        used.update(weight=need, admitted="fit")
    if where is None or need == 0:
        measured, ended = _use_start(), False
        try:
            yield None, 0.0
            ended = True
        finally:
            _use_end(record, measured, used, where, size, ended and _ran(done), done)
        return
    label = factory.run_records.step_label(kind, used["step"], level, size, fallback)
    kind = "agent" if kind == "ui-agent" else kind
    what = _slots_text(kind, need)
    # A gate whose start the cores check governs takes no turn (370 R1, R2): its cores bound it.
    turn = not (kind == "gate" and cores is not None and held == 0)
    start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
    hold_token, hold_fd, since = None, None, factory._utc_now()
    # The seconds waited under each cause, each poll's time charged to the cause it decided.
    spent, cause, mark = {"slots": 0.0, "memory": 0.0, "cpu": 0.0}, None, start
    # The wait last written on the ticket, and the holds a slots wait names, with when read.
    written, holds, holds_at = None, [], None

    def charge(now_cause: str | None, now_wait: dict | None = None) -> None:
        nonlocal cause, mark, written
        now = time.monotonic()
        if now_cause or cause:
            spent[now_cause or cause] += now - mark
        mark = now
        if now_cause and now_cause != cause:
            cause, written = now_cause, now_wait
            _note_cause(where, token, now_cause, now_wait)
        elif now_cause and factory.run_records.wait_moved(written, now_wait):
            written = now_wait
            _note_ticket(where, token, wait=now_wait)

    def slots_wait(queue: list[dict], free: list[int]) -> dict | None:
        nonlocal holds, holds_at
        records = factory.run_records
        found = records.slot_wait(queue, token, set(free), slots, held > 0)
        if found is None or found["kind"] not in ("pool-full", "turn-held"):
            return found
        if holds_at is None or time.monotonic() - holds_at >= factory.MEMORY_POLL:
            holds, holds_at = _live_holds(where), time.monotonic()
        return records.slot_wait(queue, token, set(free), slots, held > 0, holds)

    def row(took: bool) -> None:
        if record is not None:
            _append_wait(record, {
                "step": step or kind, "kind": kind, "since": since, "until": factory._utc_now(),
                "pool": round(spent["slots"] + spent["cpu"], 1),
                "memory": round(spent["memory"], 1), "took": took,
            })  # fmt: skip

    try:
        for k in range(slots):
            fds.append(os.open(where / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
        dependents = gate_dependents(root, change)
        token, ticket_fd = _take_ticket(
            where, change, level, dependents, kind, need, turn, wide, label, task
        )
        said = short_said = cpu_said = False
        told = None
        while taken is None:
            queue = gate_queue_at(where, token)
            place = next(i for i, t in enumerate(queue) if t["token"] == token)
            taken, free = _take_place(fds, queue, token, slots, held > 0)
            if taken is None and not said and time.monotonic() - start < factory.SLOT_GRACE:
                time.sleep(factory.SLOT_GRACE_POLL)
                factory._git_forget()
                continue
            # Which slots wait it is, decided before memory and CPU are read (665 R6): one owed
            # its slots by a step ahead waits its turn, whatever they go on to say.
            in_slots = slots_wait(queue, free) if taken is None else None
            in_line = in_slots if in_slots and in_slots["kind"] in ("behind", "turn-kept") else None
            # A step behind the head reads memory too while it could take a free slot (317, 355
            # R10): under pressure the head lets its slots go, and the true reason to wait is
            # memory. A gate with no turn free could take none, so it waits on the slot.
            mine = factory.run_records.slot_pick(kind, need, set(free), slots, turn=turn, wide=wide)
            if (taken is not None or mine) and _read_memory(where, seen):
                for k in taken or []:
                    factory._unlock(fds[k])
                taken = None
                charge("memory", in_line or memory_wait(factory._LAST_READING.get("reading")))
                if not short_said:
                    print(f"{change}: waiting for memory (the machine reports memory pressure)",
                          file=sys.stderr, flush=True)  # fmt: skip
                    short_said = True
                if time.monotonic() - start >= limit:
                    charge(None)
                    row(False)
                    waited = round(time.monotonic() - start, 1)
                    raise factory.MemoryWaitExpired(waited, factory._LAST_READING.get("reading"))
                time.sleep(factory.MEMORY_POLL)
                factory._git_forget()
                continue
            # Admitted by fit, its cores must fit too, read where memory is (366 R6, R9). Never a
            # check inside an agent's session (`held > 0`): the session waits on it, so a CPU wait
            # behind another session doing the same could last until `SLOT_WAIT`, and the slots
            # its session holds already bound it.
            if cores is not None and held == 0 and (taken is not None or mine):
                seen = reading = _read_cpu()
                if reading is None:
                    # No reading now: the fixed weight for the rest of the wait (R8).
                    for k in taken or []:
                        factory._unlock(fds[k])
                    taken, cores, need, turn = None, None, fixed_need, True
                    used.update(weight=need, admitted="weight")
                    what = _slots_text(kind, need)
                    _note_ticket(where, token, weight=need, turn=True)
                    # Said once (411): `cores` is None now, so this branch never runs again.
                    print(f"{change}: no CPU reading now, so this step waits on its fixed "
                          f"weight: {what}", file=sys.stderr, flush=True)  # fmt: skip
                    continue
                live = _live_holds(where)
                reserved = _reserved_cores(where, slots, live)
                # A step waiting for cores ahead in line is owed them first: its declared cores
                # count as in use, so a lighter step behind never overtakes it on CPU (R9).
                owed = _waiting_cores(where, queue[:place])
                if reserved is None:
                    # Alone in the pool it starts whatever the reading says (R7), but only with
                    # no step ahead waiting for cores: the first of those has none ahead of it,
                    # so it starts, and every CPU wait still ends.
                    busy, short, stalled = reading["load"] + owed, owed > 0, False
                else:
                    busy, stalled = max(reading["load"], reserved) + owed, reading["stalled"]
                    short = stalled or busy + cores > usable_cores()
                if short:
                    for k in taken or []:
                        factory._unlock(fds[k])
                    taken = None
                    if cause != "cpu":
                        _note_ticket(where, token, cores=cores)
                    charge("cpu", in_line or cpu_wait(
                        cores, reading["load"], stalled, reserved, owed, usable_cores(),
                        [(h, _hold_cores(h, slots)) for h in live],
                        _first_waiting(where, queue[:place]) if owed else None,
                    ))  # fmt: skip
                    if not cpu_said:
                        stall = "; CPU is stalled" if stalled else ""
                        booked = (reserved or 0.0) + owed
                        print(f"{change}: waiting for cores ({booked:.1f} of {usable_cores()} "
                              f"reserved, load {reading['load']:.1f}; this step needs "
                              f"{cores:.1f}{stall})", file=sys.stderr, flush=True)  # fmt: skip
                        cpu_said = True
                    if time.monotonic() - start >= limit:
                        charge(None)
                        row(False)
                        bare = what.split(" ", 1)[1] if need == 1 else what
                        raise factory.SlotWaitExpired(round(time.monotonic() - start, 1), bare)
                    time.sleep(factory.CPU_POLL)
                    factory._git_forget()
                    continue
            if taken is None:
                charge("slots", in_slots)
                if not said:
                    use = _use_text(kind, free, slots, wide)
                    print(f"{change}: waiting for {what} ({use})", file=sys.stderr, flush=True)
                    said = True
                if (place, queue[place]["effective"]) != told:
                    told = (place, queue[place]["effective"])
                    waited = time.monotonic() - start
                    line = _place_line(change, place, queue[place], waited, what)
                    print(line, file=sys.stderr, flush=True)
                if time.monotonic() - start >= limit:
                    charge(None)
                    row(False)
                    bare = what.split(" ", 1)[1] if need == 1 else what
                    raise factory.SlotWaitExpired(round(time.monotonic() - start, 1), bare)
                time.sleep(factory.SLOT_POLL)
                factory._git_forget()
        _drop_ticket(where, token, ticket_fd)
        token = None
        charge(None)
        waited = round(time.monotonic() - start, 1) if said or short_said or cpu_said else 0.0
        if waited:
            row(True)
        _clear_dead_holds(where)
        hold_token, hold_fd = _take_hold(where, {
            "change": change, "kind": kind, "step": step or kind, "weight": need,
            "slots": taken, "since": time.time(), "admitted": used["admitted"],
            "cores": cores if cores is not None else used["share"], "label": label,
        })  # fmt: skip
        measured, ended = _use_start(), False
        try:
            yield taken[0], waited
            ended = True
        finally:
            _use_end(record, measured, used, where, size, ended and _ran(done), done)
            if hold_token is not None:
                records = factory.run_records
                _drop_pair(where / records.HOLD_NAME.format(hold_token),
                           where / records.HOLD_LOCK.format(hold_token), hold_fd)  # fmt: skip
            for k in taken:
                factory._unlock(fds[k])
    finally:
        if token is not None:
            _drop_ticket(where, token, ticket_fd)
        for fd in fds:
            os.close(fd)


def _read_cpu() -> dict | None:
    """`cpu_reading()`, with a stand-in's or a failing reading's answer checked: a dict with a
    finite number `load` and a bool `stalled`, else None (366 R3, R5, R8)."""
    try:
        reading = cpu_reading()
    except Exception:  # any failure to read is no reading, never a failed step
        return None
    if not isinstance(reading, dict):
        return None
    load, stalled = reading.get("load"), reading.get("stalled")
    if isinstance(load, bool) or not isinstance(load, int | float) or load != load:
        return None
    if load in (float("inf"), float("-inf")) or not isinstance(stalled, bool):
        return None
    return {"load": float(load), "stalled": stalled}


def _reserved_cores(where: Path, slots: int, holds: list[dict] | None = None) -> float | None:
    """The cores every other live hold declares, for a step admitted by fit (366 R6, R7):
    `read_hold()`'s, an older writer's estimated from its weight (R12), of `holds`, else of
    `_live_holds()`. The cores in use are the larger of these and the load; the wait's line names
    the two apart (566). None while no other live hold exists: a lone step waits on CPU only
    behind a step ahead in line waiting for cores (`_waiting_cores()`)."""
    holds = _live_holds(where) if holds is None else holds
    return sum(_hold_cores(h, slots) for h in holds) if holds else None


def _hold_cores(hold: dict, slots: int) -> float:
    """The cores a hold declares, an older writer's estimated from its weight (366 R12)."""
    cores = hold["cores"]
    return cores if cores is not None else usable_cores() * hold["weight"] / max(1, slots)


def _live_holds(where: Path) -> list[dict]:
    """Every live hold beside the slots, as `read_hold()` reads it: a dead one, or one that won't
    read, is left out, never removed."""
    head, tail = factory.run_records.HOLD_NAME.split("{}")
    try:
        paths = sorted(where.glob(factory.run_records.HOLD_GLOB))
    except OSError:
        paths = []
    found = []
    for path in paths:
        token = path.name[len(head) : -len(tail)]
        if not factory._ticket_alive(where / factory.run_records.HOLD_LOCK.format(token)):
            continue
        try:
            hold = factory.run_records.read_hold(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            hold = None
        if hold is not None:
            found.append(hold)
    return found


def _waiting_cores(where: Path, ahead: list[dict]) -> float:
    """The cores the tickets `ahead` (the queue before a step, `gate_queue_at()`'s) wait for on
    CPU: each whose `cause` is `cpu`, by the `cores` its writer put in it as it began to wait.
    A ticket that won't read, or has no such number, counts none."""
    return sum((cores for _, cores in _cores_waited(where, ahead)), 0.0)


def _first_waiting(where: Path, ahead: list[dict]) -> dict | None:
    """The first of the tickets `ahead` waiting for cores, as a wait names it (665 R9): its change,
    its step's key and the cores it waits for; None with none."""
    for ticket, cores in _cores_waited(where, ahead):
        return {"change": ticket["change"], "step": ticket.get("step"), "cores": cores}
    return None


def _cores_waited(where: Path, ahead: list[dict]) -> Iterator[tuple[dict, float]]:
    """Each of the tickets `ahead` whose `cause` is `cpu`, with the `cores` its writer put in it as
    it began to wait; one that won't read, or has no such number, is left out."""
    for ticket in ahead:
        if ticket.get("cause") != "cpu":
            continue
        try:
            data = json.loads(
                (where / factory.run_records.TICKET_NAME.format(ticket["token"])).read_text("utf-8")
            )
        except (OSError, ValueError, UnicodeDecodeError):
            continue
        value = data.get("cores") if isinstance(data, dict) else None
        if isinstance(value, int | float) and not isinstance(value, bool) and 0 <= value < 1e9:
            yield ticket, value


def memory_wait(reading: dict | None) -> dict:
    """Which memory wait a reading is (665 R8), from the reading `_read_memory()` kept:
    `mem-outside` when `outside_pressure()` says so, naming the process and its bytes beside the
    factory's own; else `mem-own` when memory wanted, has, the factory's own and the largest
    process outside it all read, the factory's bytes of the machine's; else `mem-unread`. Each
    with `critical` where the reading's `mem_critical` is true. Pure."""
    reading = reading if isinstance(reading, dict) else {}
    critical = {"critical": True} if reading.get("mem_critical") is True else {}
    records = factory.run_records
    if outside_pressure(reading):
        out = reading["mem_outside"]
        wait = {"kind": "mem-outside", "name": out.get("name"), "bytes": out["bytes"],
                "own": reading["mem_own"], **critical}  # fmt: skip
    elif all(records._whole(reading.get(k)) for k in ("mem_wanted", "mem_has", "mem_own")) and (
        isinstance(reading.get("mem_outside"), dict)
    ):
        wait = {"kind": "mem-own", "own": reading["mem_own"], "has": reading["mem_has"], **critical}
    else:
        wait = {"kind": "mem-unread", **critical}
    return records.read_wait(wait) or {"kind": "mem-unread", **critical}


def cpu_wait(
    need: float, load: float, stalled: bool, reserved: float | None, owed: float, cores: int,
    holds: list[tuple[dict, float]], ahead: dict | None,
) -> dict:  # fmt: skip
    """Which CPU wait a step admitted by fit is (665 R9), needing `need` cores of the usable
    `cores` at `load`: `cpu-behind` when cores are `owed` to a step ahead (`ahead`, the first) and
    without them it would fit; `cpu-stalled` when PSI says so; `cpu-booked` when the `reserved`
    cores are at least the load, naming the hold (of `holds`, each with the cores it declares)
    that declares the most and counting the others; else `cpu-busy`. Pure."""
    booked = reserved or 0.0
    if owed > 0 and ahead is not None and max(load, booked) + need <= cores:
        return {"kind": "cpu-behind", "ahead": ahead}
    if stalled:
        return {"kind": "cpu-stalled", "load": load, "cores": cores}
    if booked >= load:
        ranked = sorted(holds, key=lambda pair: (-pair[1], pair[0]["change"]))
        most = (
            {"holder": {"change": ranked[0][0]["change"], "step": ranked[0][0].get("label"),
                        "cores": ranked[0][1]}}
            if ranked else {}
        )  # fmt: skip
        return {"kind": "cpu-booked", "need": need, "reserved": booked, "cores": cores,
                "load": load, "owed": owed, "others": max(0, len(ranked) - 1), **most}  # fmt: skip
    return {"kind": "cpu-busy", "need": need, "load": load, "cores": cores}


def usable_cores() -> int:
    """The cores this process may use: `process_cpu_count()` where Python has it (affinity and
    limits), else the affinity's size where the platform has one, else `cpu_count()`, else 1."""
    count = getattr(os, "process_cpu_count", None)
    cores = count() if count else None
    if not cores and hasattr(os, "sched_getaffinity"):
        cores = len(os.sched_getaffinity(0))
    return cores or os.cpu_count() or 1


def machine_share(weight: int, slots: int) -> int:
    """A step's share of the machine (355 R11): the usable cores times its `weight` over the
    pool's `slots`, rounded down, never below 1."""
    return max(1, usable_cores() * weight // max(1, slots))


def held_weight() -> int:
    """The weight this process's agent session holds, from `MACHINE_HELD`: 0 when unset or not a
    whole number of 1 or more."""
    said = os.environ.get(factory.MACHINE_HELD, "")
    return int(said) if said.isdigit() and int(said) > 0 else 0


def _row_cores(row: object) -> float | None:
    """A history row's cores: its `cores`, else its `cpu / wall` with `wall` above 0; None for a
    row that gives neither as a finite number of 0 or more."""
    if not isinstance(row, dict):
        return None
    value = row.get("cores")
    if value is None:
        cpu, wall = row.get("cpu"), row.get("wall")
        numbers = all(isinstance(v, int | float) and not isinstance(v, bool) for v in (cpu, wall))
        if not numbers or wall <= 0:
            return None
        value = cpu / wall
    if isinstance(value, bool) or not isinstance(value, int | float):
        return None
    value = float(value)
    return value if value >= 0 and value != float("inf") and value == value else None


def measured_cores(rows: list, step: str, level: str, size: str | None = None) -> float | None:
    """The cores a step of `step` at `level` has used (366 R1): of the rows of that step and level
    whose cores read (`_row_cores()`), the last `HISTORY_ROWS`, and their `HISTORY_PERCENTILE`th
    percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure. An agent's command of a
    `size` (566) reads only rows of that size, but a `suite` also reads the rows with none, the
    ones written before commands had sizes, so it keeps their conservative measure. No other
    size's rows enter a `suite`'s: the `remote` rows held commands wrote before they ran unheld
    (577, 664), checks run off this machine, never pull the local suite's measure down."""
    sizes = {size, None} if size in (None, "suite") else {size}
    found = []
    for row in rows:
        if (isinstance(row, dict) and row.get("step") == step and row.get("level") == level
                and row.get("size") in sizes):  # fmt: skip
            cores = _row_cores(row)
            if cores is not None:
                found.append(cores)
    found = found[-factory.HISTORY_ROWS :]
    if len(found) < factory.HISTORY_MIN:
        return None
    ranked = sorted(found)
    rank = -(-factory.HISTORY_PERCENTILE * len(ranked) // 100)  # the ceiling, so nearest rank
    return ranked[max(1, rank) - 1]


def fit_weight(cores: float, slots: int, fixed: int) -> int:
    """The slots a step measured at `cores` takes from a pool of `slots` (366 R2): its cores'
    share of the pool, rounded up, never below 1 and never above `fixed`, `step_weight()`'s, so
    `slot_range()`'s room for a check inside an agent still holds."""
    share = -(-cores * slots // usable_cores())
    return max(1, min(int(share), fixed))


def pressure_of(system: str, text: str) -> bool | None:
    """Whether `text`, a platform's raw reading, says the machine is short of memory: `system` is
    `darwin` (the `sysctl` level), `linux-psi` (`/proc/pressure/memory`), `linux-meminfo`
    (`/proc/meminfo`) or `win32` (the memory load, as text). None for anything that won't parse,
    and for any other `system`."""
    try:
        if system == "darwin":
            return int(text.strip()) >= 2
        if system == "win32":
            return int(text.strip()) >= factory.MEMORY_LOAD
        if system == "linux-psi":
            for line in text.splitlines():
                if line.startswith("some "):
                    fields = dict(f.split("=", 1) for f in line.split()[1:] if "=" in f)
                    return float(fields["avg10"]) >= factory.MEMORY_PSI
            return None
        if system == "linux-meminfo":
            kb = {}
            for line in text.splitlines():
                name, _, rest = line.partition(":")
                if rest.split():
                    kb[name.strip()] = int(rest.split()[0])
            total, free = kb.get("MemTotal"), kb.get("MemAvailable")
            if not total or free is None:
                return None
            return free < factory.MEMORY_FREE * total
    except (ValueError, KeyError):
        return None
    return None


def memory_pressure() -> bool | None:
    """This machine's memory pressure (`pressure_of()`), None where it has no reading or reading
    fails: never an error. Each platform's means is imported or opened here only. None, unread,
    while `NO_MEMORY_READING` is `1`, the test suite's switch."""
    try:
        if os.environ.get(factory.NO_MEMORY_READING) == "1":
            return None
        if sys.platform == "darwin":
            done = subprocess.run(
                list(factory.MACOS_PRESSURE), capture_output=True, encoding="utf-8",
                errors="replace", stdin=subprocess.DEVNULL, timeout=10,
            )  # fmt: skip
            return pressure_of("darwin", done.stdout) if done.returncode == 0 else None
        if sys.platform.startswith("linux"):
            try:
                text = Path("/proc/pressure/memory").read_text(encoding="utf-8")
            except OSError:
                text = Path("/proc/meminfo").read_text(encoding="utf-8")
                return pressure_of("linux-meminfo", text)
            return pressure_of("linux-psi", text)
        if sys.platform == "win32":
            import ctypes

            class Status(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong)] + [
                    (name, ctypes.c_ulonglong) for name in (
                        "ullTotalPhys", "ullAvailPhys", "ullTotalPageFile", "ullAvailPageFile",
                        "ullTotalVirtual", "ullAvailVirtual", "ullAvailExtendedVirtual",
                    )
                ]  # fmt: skip

            status = Status()
            status.dwLength = ctypes.sizeof(Status)
            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                return None
            return pressure_of("win32", str(status.dwMemoryLoad))
    except Exception:  # any failure to read is no reading, never a failed gate
        return None
    return None


def figures_of(system: str, *texts: str) -> dict | None:
    """Memory `wanted` and `has`, in whole bytes, the `parts` of wanted and whether the kernel says
    `critical` (None where it names no level), from a platform's raw text (464 R1): `darwin`,
    `vm_stat`'s output and `MACOS_FIGURES`' (memory, swap and the pressure level), wanted the
    wired, anonymous and compressed pages plus swap used, over `hw.memsize`; `linux`,
    `/proc/meminfo`, `MemTotal − MemAvailable` plus swap used, over `MemTotal`; `win32`,
    `<ullTotalPageFile> <ullAvailPageFile> <ullTotalPhys>`, the commit charge over physical memory.
    None for text that won't parse, a has of 0, and any other `system`. Pure."""
    try:
        if system == "darwin":
            vm, sysctl = texts
            page = int(re.search(r"page size of (\d+) bytes", vm).group(1))
            counts = {}
            for line in vm.splitlines():
                name, _, rest = line.partition(":")
                if rest.strip():
                    counts[name.strip()] = rest.strip().rstrip(".")
            wired, anon, stored, occupied = (
                int(counts[k]) * page for k in (
                    "Pages wired down", "Anonymous pages", "Pages stored in compressor",
                    "Pages occupied by compressor",
                )
            )  # fmt: skip
            memsize, swap, level = sysctl.strip().splitlines()
            used = re.search(r"used = ([\d.]+)([KMG])", swap)
            swapped = round(float(used.group(1)) * factory._SWAP_UNITS[used.group(2)])
            has = int(memsize.strip())
            parts = {"in_use": wired + anon, "compressed": stored, "compressor": occupied,
                     "swapped": swapped}  # fmt: skip
            figures = {"wanted": wired + anon + stored + swapped, "has": has, "parts": parts,
                       "critical": int(level.strip()) >= factory.MACOS_CRITICAL}  # fmt: skip
        elif system == "linux":
            (text,) = texts
            kb = {}
            for line in text.splitlines():
                name, _, rest = line.partition(":")
                if rest.split():
                    kb[name.strip()] = int(rest.split()[0])
            total, free = kb["MemTotal"], kb["MemAvailable"]
            in_use = max(0, total - free) * 1024
            swapped = max(0, kb.get("SwapTotal", 0) - kb.get("SwapFree", 0)) * 1024
            parts = {"in_use": in_use, "swapped": swapped}
            figures = {"wanted": in_use + swapped, "has": total * 1024, "parts": parts,
                       "critical": None}  # fmt: skip
        elif system == "win32":
            (text,) = texts
            page_total, page_free, phys = (int(v) for v in text.split())
            figures = {"wanted": max(0, page_total - page_free), "has": phys, "parts": {},
                       "critical": None}  # fmt: skip
        else:
            return None
    except (ValueError, KeyError, AttributeError, TypeError):
        return None
    return figures if figures["has"] > 0 and figures["wanted"] >= 0 else None


def memory_figures() -> dict | None:
    """This machine's memory wanted and has (`figures_of()`, 464 R2): None where it has no
    reading, on any failure (a raise, a timeout, a non-zero exit), and while `NO_MEMORY_READING` is
    `1`, the test suite's switch. Never raises. Each platform's means is opened or imported here
    alone, `ctypes` only on Windows, and each subprocess runs with no shell and no stdin."""
    try:
        if os.environ.get(factory.NO_MEMORY_READING) == "1":
            return None
        if sys.platform == "darwin":
            texts = []
            for cmd in (factory.MACOS_VM_STAT, factory.MACOS_FIGURES):
                done = subprocess.run(
                    list(cmd), capture_output=True, encoding="utf-8", errors="replace",
                    stdin=subprocess.DEVNULL, timeout=factory.FIGURES_TIMEOUT,
                )  # fmt: skip
                if done.returncode != 0:
                    return None
                texts.append(done.stdout)
            return figures_of("darwin", *texts)
        if sys.platform.startswith("linux"):
            return figures_of("linux", Path("/proc/meminfo").read_text(encoding="utf-8"))
        if sys.platform == "win32":
            import ctypes

            class Status(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong)] + [
                    (name, ctypes.c_ulonglong) for name in (
                        "ullTotalPhys", "ullAvailPhys", "ullTotalPageFile", "ullAvailPageFile",
                        "ullTotalVirtual", "ullAvailVirtual", "ullAvailExtendedVirtual",
                    )
                ]  # fmt: skip

            status = Status()
            status.dwLength = ctypes.sizeof(Status)
            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                return None
            text = f"{status.ullTotalPageFile} {status.ullAvailPageFile} {status.ullTotalPhys}"
            return figures_of("win32", text)
    except Exception:  # any failure to read is no figures, never a failed step
        return None
    return None


def processes_of(text: str) -> list[dict] | None:
    """`PROCESS_LIST`'s output as `{pid, ppid, bytes, name}` a process (468 R1): `bytes` its rss
    KiB × 1024, `name` the last path part of `comm` (which may hold spaces), its C0 and C1
    control characters dropped, cut to `PROCESS_NAME_CUT`. A line that won't parse is skipped;
    None when none parses. Pure."""
    found = []
    # Split on `\n` alone: `splitlines()` would also break a name at a C1 `\x85`.
    for line in text.split("\n"):
        parts = line.split(None, 3)
        if len(parts) != 4 or not all(p.isdigit() for p in parts[:3]):
            continue
        name = factory.run_records.CONTROL_RE.sub("", parts[3].strip().rsplit("/", 1)[-1])[
            : factory.run_records.PROCESS_NAME_CUT
        ]
        if name:
            found.append({"pid": int(parts[0]), "ppid": int(parts[1]),
                          "bytes": int(parts[2]) * 1024, "name": name})  # fmt: skip
    return found or None


def memory_split(processes: list[dict], roots: set[int]) -> dict:
    """The factory's own share and the largest process outside it (468 R2): `own`, the bytes of
    every root and every process under one by `ppid`; `outside`, `{name, bytes}` of the process
    with the most bytes that is neither own nor pid 0, the lowest pid on a tie, or None. A root
    not listed adds nothing, and a `ppid` cycle still ends. Pure."""
    children: dict[int, list[int]] = {}
    for p in processes:
        children.setdefault(p["ppid"], []).append(p["pid"])
    own, todo = set(), list(roots)
    while todo:
        pid = todo.pop()
        if pid not in own:
            own.add(pid)
            todo.extend(children.get(pid, []))
    rest = [p for p in processes if p["pid"] not in own and p["pid"] != 0]
    top = min(rest, key=lambda p: (-p["bytes"], p["pid"]), default=None)
    return {
        "own": sum(p["bytes"] for p in processes if p["pid"] in own),
        "outside": {"name": top["name"], "bytes": top["bytes"]} if top else None,
    }


def outside_pressure(reading: dict | None) -> bool:
    """Whether a reading's memory pressure is outside the factory's own (468 R5): the one rule by
    which the reading decides anything, read only as `agent` starts a session, as `command-run`
    gives up and for the words of a memory wait (`memory_wait()`, 665 R8); `machine_slots()`'
    admission never reads it. True only under
    `pressure`, with `mem_wanted`, `mem_has`, `mem_own` and `mem_outside` all read, freeing all
    the factory holds still leaving more wanted than the machine has, and one process outside
    holding more than the whole factory. Any figure missing is False, today's behaviour. Pure."""
    if not isinstance(reading, dict) or reading.get("pressure") is not True:
        return False
    wanted, has, own = (reading.get(k) for k in ("mem_wanted", "mem_has", "mem_own"))
    outside = reading.get("mem_outside")
    size = outside.get("bytes") if isinstance(outside, dict) else None
    if not all(factory.run_records._whole(v) for v in (wanted, has, own, size)):
        return False
    return wanted - own > has and size > own


def process_list() -> list[dict] | None:
    """Every process now (`processes_of()` of one `PROCESS_LIST`, 468 R4), on macOS and Linux
    alone, with no shell and no stdin, in `FIGURES_TIMEOUT`: None on Windows and while
    `NO_MEMORY_READING` is `1`, running nothing, and None on any failure. Never raises."""
    try:
        if os.environ.get(factory.NO_MEMORY_READING) == "1":
            return None
        if sys.platform != "darwin" and not sys.platform.startswith("linux"):
            return None
        done = subprocess.run(
            list(factory.PROCESS_LIST), capture_output=True, encoding="utf-8", errors="replace",
            stdin=subprocess.DEVNULL, timeout=factory.FIGURES_TIMEOUT,
        )  # fmt: skip
        return processes_of(done.stdout) if done.returncode == 0 else None
    except Exception:  # any failure to read is no list, never a failed step
        return None


def _factory_roots(where: Path) -> set[int]:
    """The pids of the factory's live steps (468 R3), each read only while its lock is held
    (`_ticket_alive()`): every live hold's token, `<pid>-<hex>`, and every live busy lock's
    content, the pid `_busy()` writes once it holds it. A dead one, or one that won't read, adds
    none."""
    roots = set()
    head, tail = factory.run_records.HOLD_NAME.split("{}")
    with suppress(OSError):
        for path in where.glob(factory.run_records.HOLD_GLOB):
            token = path.name[len(head) : -len(tail)]
            pid = token.split("-", 1)[0]
            if pid.isdigit() and factory._ticket_alive(
                where / factory.run_records.HOLD_LOCK.format(token)
            ):
                roots.add(int(pid))
    with suppress(OSError):
        for path in where.glob(factory.run_records.BUSY_GLOB.format("*")):
            if not factory._ticket_alive(path):
                continue
            with suppress(OSError, UnicodeDecodeError):
                text = path.read_text(encoding="utf-8").strip()
                if text.isdigit():
                    roots.add(int(text))
    return roots


def cpu_of(text: str) -> bool | None:
    """Whether `/proc/pressure/cpu`'s `text` says CPU is stalled: its `some avg10` of `CPU_PSI` or
    more. None for text that won't parse. Pure."""
    for line in text.splitlines():
        if line.startswith("some "):
            fields = dict(f.split("=", 1) for f in line.split()[1:] if "=" in f)
            try:
                return float(fields["avg10"]) >= factory.CPU_PSI
            except (KeyError, ValueError):
                return None
    return None


def cpu_reading() -> dict | None:
    """This machine's CPU now (366 R3): `{"load": float, "stalled": bool}`, `load` from
    `os.getloadavg()` (reached by `getattr`: Windows has none), `stalled` True only on Linux when
    `cpu_of()` says so. None with no `getloadavg`, on any failure, with a load that is no finite
    number, and while `NO_CPU_READING` is `1`. Never a subprocess."""
    try:
        if os.environ.get(factory.NO_CPU_READING) == "1":
            return None
        loadavg = getattr(os, "getloadavg", None)
        if loadavg is None:
            return None
        load = float(loadavg()[0])
        if load != load or load in (float("inf"), float("-inf")):
            return None
        stalled = False
        if sys.platform.startswith("linux"):
            try:
                text = factory.CPU_PSI_FILE.read_text(encoding="utf-8")
            except OSError:
                text = ""
            stalled = cpu_of(text) is True
        return {"load": load, "stalled": stalled}
    except Exception:  # any failure to read is no reading, never a failed step
        return None
