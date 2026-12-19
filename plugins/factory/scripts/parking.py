"""parking — the factory's park and its readiness list, apart from `factory.py` (293).

A host whose check needs something one change at a time may use says so with the base branch's
`[park] exit` (`_park()`, a code from 2 to 255, unset by default, so nothing parks): a check that
exits with exactly that code is answered busy (`busy_of()`). It may print any of
`SDLC-BUSY-RESOURCE:`, `SDLC-BUSY-HOLDER:` and `SDLC-BUSY-UNTIL:`, the last line of each kind
counting; each is made one line, every C0 and C1 control character dropped, its paths marked as
placeholders, and cut to `BUSY_CUT` characters, marked before the cut. `RESOURCE` and `HOLDER` are
`unknown` when not given. `UNTIL` is a UTC time (`YYYY-MM-DDTHH:MM:SSZ`) or whole minutes from now,
and sets only the next retry, never the deadline; one that reads as neither is a note, and the
retry is `[park] retry`'s.

A build round's busy gate, with the tree as the check found it, records no attempt and parks the
change in `runs/parked.md` (`_gate_busy()`), vouched to the records ledger before it is written:
what is held, by whom, since when, the retry, the deadline and the attempts, then a `- NOTE:` line
each (`park_text()`, `read_park()`). The retry is the host's `UNTIL`, else `[park] retry` minutes
on, never under a minute from now nor past the deadline. The deadline is `[park] deadline` minutes
after the first busy answer of that step and round; a re-park of the same step and round keeps it
and its start, cut to the base branch's (`park_fields()`), and every reading cuts it again to
`SINCE` plus the base branch's `[park] deadline`, whatever the file says (`capped_park()`), so a
change can't give its own park a longer one. A record the ledger never vouched for is no park.

A gate's park ends at the next attempt that isn't busy, which `gate` removes it on, leaving an
agent's (`drop_gate_park()`); a park ends by `verdicts --record` once it is stale, and by `park
--clear`, which removes one past its deadline, or one never vouched for, and refuses a live one
(`cmd_park()`). `park --wait` writes nothing: it reads
the record every `PARK_POLL` seconds until its retry, its deadline, or `[park] deadline` minutes
from when it began, whichever comes first, or until the record is gone, then prints the reading
`verdicts` gives. A gate that waited past `SLOT_WAIT` for a slot parks on `SLOT_BUSY`, and one
that waited out the machine's memory on `MEMORY_BUSY`, with or without `[park] exit`. A landing's
busy gate writes nothing and gives a `problem` naming what is held, which stops the train rather
than ejecting or parking.

An agent step parks too (468): `agent`, for a task `TASK_STEP` names, reads memory once before
its hold, and when `outside_pressure()` reads that as memory held outside the factory (more
wanted than the machine has even with every factory step's memory freed, and one process outside
holding more than the whole factory) it starts no session and writes `PARKED: agent` for the
round `verdicts` named, on `OUTSIDE_BUSY` (`_agent_busy()`), by the same fields, deadline and
vouching as a gate's park, written atomically, and exits 0 with `parked`. The process's name is
never in the record, which reaches history with the change: only the machine's reading, `status`
and the board name it. `verdicts` reads an agent park in front of any step that starts a session
for its round (`run_state._read_agent_park()`): `parked` until the retry, the step from then on,
and a stop whose way is `parked` past the deadline; in front of any other step, or for another
round, it is stale. `agent` removes it as its session starts (`drop_agent_park()`), and never a
gate's park. A reviewer's park names its `ROLE:` (478), since reviewers start together: a sibling
reviewer's session of the same round leaves it, and the parked reviewer's re-park counts on from
its `ATTEMPTS`. A landing, a patch round, a spec draft, a mend, a reask and `decided` never park.

`ready` lists the changes ready to land (`ready()`, `cmd_ready()`): each open worktree's change at
`stage: test`, or `shipped` with its worktree still open (a landing stopped after its commit), with
a decision, its `depends_on:`, what its agent runs cost and the other ready changes its diff shares
a path with (`overlaps`). They are ordered by id, each after what it depends on among them; a cycle
is broken by id, and the overlaps say why.

The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is one of the park's or readiness's named entries or only code here calls it;
anything `factory.py` or another of its modules also calls stays there. So `factory.py` keeps every
constant, regex and path this code reads (`factory_records.py`'s copies of `PARKED` and its regexes
are pinned against `factory.py`'s globals), the clock (`_clock()`, `_stamp_time()`, `_stamp_of()`),
and the `park` and `ready` commands' adapters in its registry.

`factory.py` loads this file by path and binds `factory` here to a live view of its own names right
after, as it does `landing.py` (the factory never imports `sdlc.py`, and neither does this file).
Every name this code shares with the rest of the script is read as `factory.<name>` when it runs,
so a test's stand-in on the loaded `factory` module (its `_clock`) reaches it; `factory.py` calls
`parking.<name>`, its modules `factory.parking.<name>`, and the tests `factory.parking.<name>`.
`factory` is unbound while this file loads, so nothing evaluated at load may read it.
"""

from __future__ import annotations

import re
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

factory = None  # factory.py's own names, bound by factory.py right after it loads this file


def _park(root: Path) -> tuple[dict, list[str]]:
    """`[park]` as the base branch holds it (222 R1, R4): a change can neither turn busy on for
    itself nor give its own park a longer deadline. `exit` is a code from 2 to 255, unset by
    default: 0 is a pass and 1 every ordinary red check, which would make each one a wait (229);
    `deadline` and `retry` whole minutes in `PARK_MINUTES`, each bad value a warning
    that leaves its default."""
    table = factory._base_factory(root).get("park", {})
    out, warnings = dict(factory.DEFAULTS["park"]), []
    if not isinstance(table, dict):
        return out, ["park must be a table of exit, deadline and retry"]
    low, high = factory.PARK_MINUTES
    for key, value in table.items():
        whole = isinstance(value, int) and not isinstance(value, bool)
        if key == "exit" and whole and 2 <= value <= 255:
            out["exit"] = value
        elif key in ("deadline", "retry") and whole and low <= value <= high:
            out[key] = value
        elif key == "exit":
            warnings.append(
                "park.exit must be a whole number from 2 to 255 (75, EX_TEMPFAIL, is the one to "
                "use; 0 is a pass and 1 any red check), so nothing parks"
            )
        elif key in ("deadline", "retry"):
            warnings.append(
                f"park.{key} must be whole minutes from {low} to {high}, so "
                f"{factory.DEFAULTS['park'][key]} runs"
            )
        else:
            warnings.append(f"unknown key park.{key}")
    return out, warnings


def busy_of(code: int | None, output: str, cfg: dict, root: Path | None = None) -> dict | None:
    """The host's busy answer (R1, R3): None unless the base branch's `[park] exit` is set and
    the command exited with exactly it; else its `resource`, `holder` (each `unknown` when not
    given) and `until` (None when not given), each the last line of its kind, made to one line
    with every C0 and C1 control character dropped (it reaches a terminal, 229), marked
    (`_placeholders()` given `root`, which ends in `_defused()`; else `_defused()`) and cut to
    `BUSY_CUT` characters: marked first, so a cut never leaves half a path unmarked."""
    want = (cfg.get("park") or {}).get("exit")
    if want is None or code != want:
        return None
    found = {m.group(1).lower(): m.group(2) for m in factory.BUSY_RE.finditer(output or "")}

    def clean(value: str) -> str:
        value = factory.CONTROL_RE.sub("", " ".join(value.split()))
        return (factory._placeholders(value, root) if root else factory._defused(value))[
            : factory.BUSY_CUT
        ]

    out = {key: clean(found.get(key, "")) for key in ("resource", "holder", "until")}
    out["resource"] = out["resource"] or "unknown"
    out["holder"] = out["holder"] or "unknown"
    out["until"] = out["until"] or None
    return out


def _until(text: str | None, now: datetime) -> datetime | None:
    """A host's `UNTIL` as a time: a UTC stamp, or whole minutes from `now`; None for anything
    else."""
    if not text:
        return None
    if factory.UNTIL_RE.match(text):
        return factory._stamp_time(text)
    if text.isdigit() and len(text) <= 6:
        return now + timedelta(minutes=int(text))
    return None


def park_fields(
    old: dict | None, busy: dict, cfg: dict, now: datetime, step: str, rnd: int
) -> tuple[dict, list[str]]:
    """The park a busy answer leaves (R4), and its notes: the first for a (step, round) starts
    now and ends `[park] deadline` minutes on; a later one (`old`, the same step and round) keeps
    both, its deadline cut to the base branch's, and counts the attempt. `RETRY` is the host's
    `UNTIL`, or `[park] retry` minutes on, never under a minute from now nor past the deadline."""
    park = cfg["park"]
    same = bool(old) and old["step"] == step and old["round"] == rnd
    since = factory._stamp_time(old["since"]) if same else now
    cap = since + timedelta(minutes=park["deadline"])
    deadline = min(factory._stamp_time(old["deadline"]), cap) if same else cap
    notes = []
    until = _until(busy.get("until"), now)
    if busy.get("until") and until is None:
        notes.append(
            f"SDLC-BUSY-UNTIL {busy['until']!r} didn't read as a UTC time or whole minutes, so "
            f"the retry is [park] retry's {park['retry']} minutes"
        )
    retry = until or now + timedelta(minutes=park["retry"])
    retry = min(max(retry, now + timedelta(minutes=1)), deadline)
    fields = {
        "step": step, "round": rnd, "resource": busy["resource"], "holder": busy["holder"],
        "since": factory._stamp_of(since), "retry": factory._stamp_of(retry),
        "deadline": factory._stamp_of(deadline),
        "attempts": old["attempts"] + 1 if same else 1,
    }  # fmt: skip
    return fields, notes


def park_text(fields: dict, notes: list[str]) -> str:
    """`runs/parked.md`'s text: its key lines in order, a reviewer's agent park its `ROLE:` after
    `ROUND:` (478), then a `- NOTE:` line each."""
    lines = [
        f"PARKED: {fields['step']}", f"ROUND: {fields['round']}",
        *([f"ROLE: {fields['role']}"] if fields.get("role") else []),
        f"RESOURCE: {fields['resource']}", f"HOLDER: {fields['holder']}",
        f"SINCE: {fields['since']}", f"RETRY: {fields['retry']}",
        f"DEADLINE: {fields['deadline']}", f"ATTEMPTS: {fields['attempts']}",
    ]  # fmt: skip
    lines += [""] + [f"- NOTE: {' '.join(n.split())}" for n in notes] if notes else []
    return "\n".join(lines) + "\n"


def read_park(text: str) -> dict | None:
    """`runs/parked.md`'s fields, or None when it doesn't open with `PARKED:` or lacks any key
    line: `step`, `round`, `resource`, `holder`, `since`, `retry`, `deadline` (stamps, as text),
    `attempts` and its `notes`. The resource and holder reach a terminal, so a hand-edited
    record's C0 and C1 control characters are dropped from them (299), and from each note, for
    whatever shows one (318)."""
    lines = text.splitlines()
    step = factory.PARKED_RE.match(lines[0]) if lines else None
    if not step:
        return None

    def field(regex: re.Pattern) -> str | None:
        found = [m.group(1) for m in map(regex.match, lines) if m]
        return found[0] if found else None

    keys = {"round": factory.ROUND_RE, "resource": factory.RESOURCE_RE,
            "holder": factory.HOLDER_RE, "since": factory.SINCE_RE, "retry": factory.RETRY_RE,
            "deadline": factory.DEADLINE_RE, "attempts": factory.ATTEMPTS_RE}  # fmt: skip
    out = {key: field(regex) for key, regex in keys.items()}
    if not all(out.values()):
        return None
    out.update(step=step.group(1), round=int(out["round"]), attempts=int(out["attempts"]))
    for key in ("resource", "holder"):
        out[key] = factory.CONTROL_RE.sub("", out[key])
    out["notes"] = [
        factory.CONTROL_RE.sub("", m.group(1)) for m in map(factory.NOTE_RE.match, lines) if m
    ]
    return out


def capped_park(park: dict, cfg: dict) -> dict:
    """`park` with its deadline cut to `SINCE` plus the base branch's `[park] deadline`, whatever
    the file says (R8), and its retry to that deadline."""
    cap = factory._stamp_time(park["since"]) + timedelta(minutes=cfg["park"]["deadline"])
    deadline = min(factory._stamp_time(park["deadline"]), cap)
    retry = min(factory._stamp_time(park["retry"]), deadline)
    return {**park, "deadline": factory._stamp_of(deadline), "retry": factory._stamp_of(retry)}


def park_now(root: Path, folder: Path, cfg: dict, now: datetime) -> dict | None:
    """The change's park as it stands, for `start` and `park`: its fields with the deadline cut
    to the base branch's (`capped_park()`), whether it is `expired` at `now`, and whether the
    records ledger `vouched` for it; None without a record or for one that won't read."""
    path = folder / factory.PARKED
    try:
        park = read_park(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        return None
    if park is None:
        return None
    park = capped_park(park, cfg)
    park["expired"] = now >= factory._stamp_time(park["deadline"])
    park["vouched"] = factory.vouched(root, folder, path)
    return park


def busy_line(busy: dict) -> str:
    """One line for a busy answer: what is held, by whom, and until when the host said."""
    return f"busy: {busy['resource']} held by {busy['holder']} until {busy['until'] or 'unknown'}"


def _gate_busy(root: Path, folder: Path, n: int, busy: dict, cfg: dict, land: bool) -> int:
    """A gate the host answered busy with the tree as it found it, or that waited past
    `SLOT_WAIT` for a slot: no attempt is written. A landing's gate gives a `problem` naming what
    is held, which stops a train rather than ejecting (R13); a build round's parks the change in
    `runs/parked.md`, vouched before it is written, keeping the deadline of a park already on
    this round (R2, R4). Exit 1 always."""
    out = {"change": folder.name, "round": n, "verdict": "BUSY", "busy": busy}
    if land:
        out["problem"] = f"the landing's gate was answered {busy_line(busy)}: run it again then"
        return factory.emit(out, 1)
    path = folder / factory.PARKED
    old = None
    if path.is_file() and factory.vouched(root, folder, path):
        old = read_park(path.read_text(encoding="utf-8"))
    fields, notes = park_fields(old, busy, cfg, factory._clock(), "gate", n)
    text = park_text(fields, notes)
    try:
        factory._vouch(root, folder, path, text)
    except OSError as e:
        why = f"couldn't vouch for {factory.PARKED.as_posix()}, so wrote nothing: {e}"
        return factory.emit({**out, "refusals": [why]}, 1)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"{folder.name}: {busy_line(busy)}: parked until {fields['retry']}, deadline "
          f"{fields['deadline']}", file=sys.stderr, flush=True)  # fmt: skip
    out.update(parked=fields | {"notes": notes}, to=path.relative_to(root).as_posix())
    return factory.emit(out, 1)


def _agent_busy(
    root: Path, folder: Path, n: int, cfg: dict, out: dict, role: str | None = None
) -> int:
    """An agent step under memory pressure from outside the factory (468 R6), the twin of
    `_gate_busy()`: no session starts, and the change parks in `runs/parked.md` as `PARKED:
    agent` for round `n`, on `OUTSIDE_BUSY`, its retry and deadline the base branch's `[park]`,
    keeping those of an agent park already on this round and counting on from its attempts,
    vouched before it is written and written atomically. A reviewer's park names its `role`
    (478), so a sibling reviewer's session leaves it (`drop_agent_park()`). `out` is what `agent`
    prints, given `parked`. Exit 0: a park is no failed step."""
    path = folder / factory.PARKED
    old = None
    if path.is_file() and factory.vouched(root, folder, path):
        old = read_park(path.read_text(encoding="utf-8"))
    busy = dict(factory.OUTSIDE_BUSY)
    fields, notes = park_fields(old, busy, cfg, factory._clock(), "agent", n)
    if role:
        fields["role"] = role
    text = park_text(fields, notes)
    try:
        factory._vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        factory._write_atomic(path, text)
    except OSError as e:
        why = f"couldn't vouch for or write {factory.PARKED.as_posix()}, so no park: {e}"
        return factory.emit({**out, "refusals": [why]}, 1)
    print(f"{folder.name}: {busy_line(busy)}: parked until {fields['retry']}, deadline "
          f"{fields['deadline']}, no session started", file=sys.stderr, flush=True)  # fmt: skip
    out.update(parked=fields | {"notes": notes}, to=path.relative_to(root).as_posix())
    return factory.emit(out)


def drop_agent_park(folder: Path, task: str, role: str | None, rnd: int | None) -> None:
    """Remove an `agent` park as its step's session starts (468 R9); a gate's park, or a record
    that won't read, is left as it is. Reviewers start together, so a `review` session of round
    `rnd` leaves a park another reviewer of that round wrote, its `ROLE:` not `role` (478): that
    reviewer's own session removes it, or `verdicts --record` once it is stale."""
    path = folder / factory.PARKED
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return
    park = read_park(text)
    if park is None or park["step"] != "agent":
        return
    owner = next((m.group(1) for m in map(factory.ROLE_RE.match, text.splitlines()) if m), None)
    if task == "review" and owner and owner != role and park["round"] == rnd:
        return
    path.unlink(missing_ok=True)


def drop_gate_park(folder: Path) -> None:
    """Remove a gate's park at a build round's attempt that isn't busy (222 R5), or a record that
    won't read; an `agent` park is left for `verdicts --record`, which removes one gone stale
    (475 R7)."""
    path = folder / factory.PARKED
    try:
        park = read_park(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return
    except (OSError, UnicodeDecodeError):
        park = None
    if park is None or park["step"] != "agent":
        path.unlink(missing_ok=True)


def _pause(seconds: float) -> None:
    """Sleep `seconds`: `park --wait`'s one pause, which the tests stand in for; the memo is
    emptied after it (385 R3)."""
    time.sleep(max(0.0, seconds))
    factory._git_forget()


def cmd_park(root: Path, ident: str, wait: bool = False, clear: bool = False) -> int:
    """A parked change's two moves (222 R10). `--wait` reads `runs/parked.md` every `PARK_POLL`
    seconds until its `RETRY`, its deadline (cut to the base branch's, and to that many minutes
    from now, so a record can't hold it longer) or the record is gone, whichever comes first;
    writes nothing, and prints the reading `verdicts` gives then. `--clear` removes a park past
    its deadline, after a rerun's yes, and refuses one that isn't: a park clears itself at its
    next attempt. A record the ledger never vouched for is no park, so it goes whatever it says."""
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    cfg = factory.load_config(root)[0]
    path = folder / factory.PARKED
    if clear:
        out = {"change": folder.name, "cleared": False}
        if not path.is_file():
            return factory.emit(out)
        park = park_now(root, folder, cfg, factory._clock())
        if park is None:
            why = f"{factory.PARKED.as_posix()} won't read: remove it by hand, then rerun"
            return factory.emit({**out, "refusals": [why]}, 1)
        if park["vouched"] and not park["expired"]:
            why = (f"parked on {park['resource']} until {park['deadline']}: it clears itself at "
                   "its next attempt, or once past its deadline")  # fmt: skip
            return factory.emit({**out, "parked": park, "refusals": [why]}, 1)
        path.unlink()
        return factory.emit({**out, "cleared": True, "parked": park})
    bound = factory._clock() + timedelta(minutes=cfg["park"]["deadline"])
    while True:
        now = factory._clock()
        park = park_now(root, folder, cfg, now)
        if park is None or not park["vouched"]:
            break
        until = min(
            factory._stamp_time(park["retry"]), factory._stamp_time(park["deadline"]), bound
        )
        if now >= until:
            break
        _pause(min(factory.PARK_POLL, (until - now).total_seconds()))
    out, refusal = factory.run_state.loop_state(root, ident, None, factory._clock())
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    return factory.emit(out)


def _waits(change: dict, names: list[str]) -> bool:
    """Whether a ready change depends on another of `names` that hasn't shipped yet."""
    others = [n for n in names if n != change["change"]]
    return any(factory.names_change(n, d) for d in change["depends_on"] for n in others)


def cmd_ready(root: Path) -> int:
    """The changes ready to land: each open worktree's change at `stage: test` with a decision,
    its `depends_on:`, what its agent runs cost (`run_cost()`), and the other ready changes its
    diff shares a path with, ordered so a change comes after what it depends on. Read-only:
    `/sdlc-factory:land` lands them as a batch, in this order, and the person ships by hand, from
    its own worktree, only a change land refuses."""
    return factory.emit(
        {"ready": [{k: v for k, v in r.items() if k != "paths"} for r in ready(root)]}
    )


def ready(root: Path) -> list[dict]:
    """`cmd_ready`'s list, each change with its changed `paths` too."""
    base = factory._base(root)
    ready = []
    for path, branch in factory.worktrees(root):
        folder = path / factory.work_rel(path) / branch
        if not factory.DIR_RE.match(branch) or not (folder / "intent.md").is_file():
            continue
        meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        decision, _ = factory.read_decision(folder)
        # `shipped` with its worktree still open: a landing stopped after its commit, to finish.
        if meta.get("stage") not in ("test", "shipped") or decision is None:
            continue
        ready.append({
            "change": branch, "worktree": str(path), "decision": decision,
            "depends_on": re.findall(r"\d{3,}", meta.get("depends_on", "")),
            "cost": factory.run_cost(folder),
            "paths": set(factory._changed_paths(path, base)) if base else set(),
        })  # fmt: skip
    for r in ready:
        r["overlaps"] = sorted(o["change"] for o in ready if o is not r and r["paths"] & o["paths"])
    order, left = [], sorted(ready, key=lambda r: r["change"])
    while left:
        names = [o["change"] for o in left]
        free = [r for r in left if not _waits(r, names)]
        pick = free[0] if free else left[0]  # a cycle: by id, and the overlaps say why
        order.append(pick)
        left.remove(pick)
    return order
