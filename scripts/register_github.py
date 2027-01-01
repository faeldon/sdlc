"""register_github — the register kept as GitHub issues (558), for a repo whose base branch sets
`[register] backend = "issues"` with `archive.target = "github"`: `register_file.py`'s four calls,
with the same contract, and no edit to a caller but where a commit was the write.

Where an entry lives:

- Every entry is one comment, its first line `<!-- sdlc:entry:<id> -->`, then the entry's text as
  the file would hold it. Its holder is an open issue carrying a seed label (`KIND_LABELS`): one
  issue per idea or bug, its body marked `<!-- sdlc:seed:<id> -->`; one per theme for the nits,
  `Nits: <theme>`, marked `<!-- sdlc:nits:<theme> -->`. A body is a summary this module writes
  and never reads. An idea or a bug whose `Issue:` line's first issue someone filed is held on that
  issue itself (585, `_Run.filed()`, `adoptable()`): labelled, its entry posted, its body the
  filer's and never read, its seed's id read from the entry alone (`view()`), never from a marker
  in its body, even while a stopped run's `adopt:<id>:<N>` key waits on the entry (`adopting()`),
  and whether it was filed from itself too (`filed_from_itself()`); once a change takes it, the
  filer's body is kept below `FILED_MARK` (`adopt()`), and a drop gives it back as filed.
- A retired entry's comment keeps its text under `<!-- sdlc:retired:<id> -->` and a line saying
  why; a nit moved to another theme's issue, under `<!-- sdlc:moved:<id> -->`. A seed's design notes
  are a comment of their own, `<!-- sdlc:notes:<id> -->`, never part of what `read()` returns.
- Labels mirror the entry's lines (`sdlc:<kind>`, `theme:<name>`, `priority:<word>`) for people
  browsing GitHub: the text decides, and a label edited by hand is put back at the next write.

Issue text is untrusted: an entry is read only from a comment whose first line is its marker, on a
holder, by an `OWNER`, `MEMBER` or `COLLABORATOR`, no longer than `ENTRY_CAP`, holding one entry
whose id is the marker's and no fence left open (`view()`); each other comment carrying an entry
marker is a problem `vet` names, never an entry. A retired or moved mark is read only from a member
too, since a retirement's rerun closes the issue it names; anyone else's is a problem.

The calls:

- `read(root, at=None)`: the open entries rendered in the shape `sdlc.parse_entries()` reads, in id
  order, under one fixed heading. `at` is ignored: the register has one state, GitHub's. Served from
  `REGISTER_CACHE`, `sdlc-register.json` in the git common dir, for `REGISTER_EVERY` seconds, state
  like the pull requests' cache, written by readers with no question; a failed read keeps the copy,
  and with none it raises `OSError`. Inside `copy_only()`, which the board holds open for each
  reading, it never asks GitHub. The copy's `wrote` holds each issue number a register write
  touched in the last `REGISTER_EVERY` seconds, with when (783, `_touched()`): `fresh()` reads each
  directly in the listing's place, since the listing lags a write, so an entry just written shows
  at once, until the listing shows it as read. Each update to the copy loads, changes and saves
  it under `REGISTER_LOCK` (807, `_copy_lock()`), never around a call to GitHub, so two at once
  each keep the other's, and of two readings the copy keeps the one that asked GitHub later,
  whichever saves last (799, `_newer()`).
- `plan(home, edits, at=None, landing=False)`: GitHub read fresh (`fresh()`, raising when it can't
  answer), then `register_file.plan_text()` on the rendered text, so `file`, `update`, `retire`,
  `gone`, `skipped`, `clash` and `refusals` are the file's; an edit the record says a stopped run
  already sent is read as a rerun (`resumed`).
- `write(home, plan)`: the GitHub writes that make `before` into `after`, each keyed in
  `REGISTER_SENDS`, `sdlc-register-sends.json` in the git common dir, written only behind a yes
  (`sending` before the call, `done` after), so a rerun writes nothing twice. A write recorded as
  sent, either state, is skipped only when its issue shows it (`_Run.once()`, 737): the listing
  `plan()` read fresh first, then, when that disagrees, the issue read directly, which shows a
  write GitHub's listing lags (587). So another clone's edit, or one made by hand, is written
  over; a write whose issue can't be read fails, and a rerun finishes it. A write that sets a
  value forgets, once `done`, the records of the values it replaced (`SETS`), and a holder closed
  forgets the records that would hand it back, so an entry set back to an earlier value is sent
  with no read (715). A move records where it came from before its post, so a rerun finishes one
  stopped between post and mark (`_finish_move()`); a retire marks every copy holding the
  entry's text. An update leaving an idea or a bug under another title or kind rewrites its own
  issue's title and body (`_Run.retitle()`), never a filer's or a change's. A
  caller may name, by id, why each retired entry went: `plan["reasons"]` (a `RETIRE_REASONS` word,
  closed as not planned) or `plan["taken"]` (the change's issue number, closed as completed). It
  sets `plan["issues"]`, what it wrote with each URL, `plan["unlinked"]`, each "blocked by" link
  it couldn't set, and `plan["renamed"]`, R9's, whose own issue carries the new id after
  (`_renames()`), and a stopped one's rerun finishes under the id it recorded (`_renaming()`);
  with `plan["keep_ids"]`, a register move's (589), it renames nothing and stops at such an id,
  naming both comments. `undo` does nothing: a filed issue isn't unfiled.
- `files(plan)`: always `{}`: no commit holds a register.

Close asks two more, outside that contract (739): `give(home, change, ids)` records, before its
register step's first write, each held id it files under another, `given:<change>:<old>` holding
`{to: <new>}` in `REGISTER_SENDS`, and `given(home, change)` reads them back, so a rerun after any
stop files under the same id. `ids_used()` counts each `to`, and nothing forgets one.

A register moved here from its file (589) asks two more: `move_plan(home, text, retiring)`, what
filing the file's `text` would do, read fresh, each entry `file`, `filed` (there word for word),
`update` or `retire`, and its refusals; and `moving(home, ids)`, which records each id as the
move's own (`move:<id>` in `REGISTER_SENDS`) before it is sent, so its later edit on the base
branch is an `update`, never a clash.

Two more readers, the retrospective's alone (590), outside that contract, never cached:
`history(home, since)` reads every issue comment edited since `since` in one tracker call
(`register_history()`) and gives what the register's marks say (`history_of()`): each seed
`filed` by kind and when, each one `retired` by kind and reason (only a member's `→ retired:
<word>` its kind allows), triage's `verdicts`, and each entry's newest text, keeping no login and
raising `OSError` when GitHub can't answer; `retired_ever(home)` gives each entry ever retired,
open or closed, as `{id, title}`, for a milestone's seeds.

One more, close's and the retrospective's (771): `entries_of(home, ids)`, each id's entry open or
retired, a fixed bug's details, from the reading a close's register step just made when it holds
them all, else one listing of every holder; raising `OSError` when GitHub can't answer.

`sdlc.py` loads this file by path and binds `sdlc` here to a live view of its own names, as it does
`register_file.py`; `tests/test_modules.py` holds the line between the two. The tracker
(`scripts/trackers/github.py`) gets dicts and calls `gh`. This repo lists the file in `[review]
sensitive`.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import threading
from collections.abc import Collection
from contextlib import contextmanager, suppress
from datetime import UTC, datetime
from pathlib import Path

# Bound by `sdlc.py` right after it loads this file.
sdlc = None

# The issues register's reading (558): a write with no WAIT, state like the main lock, in the git
# common dir, dirtying no checkout.
REGISTER_CACHE = "sdlc-register.json"
REGISTER_SENDS = "sdlc-register-sends.json"
# What `_copy_lock()` locks (807), beside the copy: a write with no WAIT, state like the main lock.
REGISTER_LOCK = "sdlc-register.lock"
REGISTER_EVERY = 300  # seconds a reading serves the readers that only show
ENTRY_CAP = 20000  # characters an entry's comment may hold
TRUSTED = ("OWNER", "MEMBER", "COLLABORATOR")
KIND_LABELS = {"idea": "sdlc:idea", "bug": "sdlc:bug", "nit": "sdlc:nit"}
# What a retired idea or bug carries in its seed label's place, so `ids_used()` still finds it.
RETIRED_LABEL = "sdlc:retired"
# The labels a write may take off a holder: the kinds and the lines it mirrors.
MIRRORED = ("theme:", "priority:")
HEADING = "# Register\n"
NO_THEME = "other"
MARK_RE = re.compile(r"^<!-- sdlc:(entry|retired|moved|notes):(\d{4}-\d{2}-\d{2}-\d+) -->\s*$")
ANY_MARK_RE = re.compile(r"<!-- sdlc:(?:entry|retired|moved):(\d{4}-\d{2}-\d{2}-\d+) -->")
SEED_RE = re.compile(r"<!-- sdlc:seed:(\d{4}-\d{2}-\d{2}-\d+) -->")
NITS_RE = re.compile(r"<!-- sdlc:nits:([^\n]*?) -->")
# How many board readings are under way (`copy_only()`), each reading only the copy.
_COPY_ONLY = [0]
_COPY_LOCK = threading.Lock()


@contextmanager
def copy_only():
    """Readers inside it read only the copy and ask GitHub nothing, as the board's do (R10).
    Counted, so the board's threads overlap and one reading ending leaves another's alone, and
    nothing outlives the `with`, an exception included."""
    with _COPY_LOCK:
        _COPY_ONLY[0] += 1
    try:
        yield
    finally:
        with _COPY_LOCK:
            _COPY_ONLY[0] -= 1


def _mark(kind: str, ident: str) -> str:
    return f"<!-- sdlc:{kind}:{ident} -->"


# ------------------------------------------------------------ reading


def _tracker(home: Path):
    """The GitHub tracker the register is read and written through; raises `OSError` naming why
    it can't be reached from here."""
    backend, why = sdlc.register_backend(home)
    if why:
        raise OSError(why)
    cfg = sdlc.load_config(home)[0]
    cfg = {**cfg, "archive": {**cfg["archive"], "target": "github"}}
    found = sdlc.tracker(home, cfg)
    away = found.unavailable() if found is not None else "no GitHub tracker"
    if away:
        raise OSError(f"GitHub can't be reached from here: {away}")
    return found


def _common(home: Path) -> Path:
    where = sdlc.git_common_dir(home)
    if where is None:
        raise OSError(f"{home} isn't in a git repo")
    return where


def _load(home: Path, name: str) -> dict:
    with suppress(OSError, ValueError):
        data = json.loads((_common(home) / name).read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    return {}


def _save(home: Path, name: str, data: dict) -> None:
    where = _common(home)
    sdlc._replace_json(where, where / name, data)


@contextmanager
def _copy_lock(home: Path):
    """An exclusive lock on `REGISTER_LOCK`, held only while `REGISTER_CACHE` is loaded, changed
    and saved, never around a call to GitHub, so two updates at once each keep the other's. Not
    `_main_lock()`, which close holds through its GitHub writes. A lock file that can't be opened,
    or a lock the filesystem refuses (`ENOLCK` on NFS), leaves the update unlocked, so neither a
    write nor a reading fails for it."""
    fd = None
    with suppress(OSError):
        fd = os.open(_common(home) / REGISTER_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    if fd is None:
        yield
        return
    try:
        try:
            sdlc.closing._lock(fd)
        except OSError:
            locked = False
        else:
            locked = True
        try:
            yield
        finally:
            if locked:
                sdlc.closing._unlock(fd)
    finally:
        os.close(fd)


def _number(key: object) -> bool:
    """Whether `key` is an issue number `int()` reads: ASCII digits alone, never `'²'`."""
    return isinstance(key, str) and key.isascii() and key.isdigit()


def _now() -> float:
    return datetime.now(UTC).timestamp()


def _at(stamp: object) -> float | None:
    try:
        return datetime.fromisoformat(stamp).timestamp()
    except (TypeError, ValueError):
        return None


def fresh(home: Path) -> list[dict]:
    """The open holders as GitHub has them now, kept in `REGISTER_CACHE`; raises `OSError` when
    GitHub can't answer, the copy kept with the failure beside it. Each issue a write touched in
    the last `REGISTER_EVERY` seconds (`wrote`) is read directly and takes the listing's place,
    since the listing lags a write (783); one that can't be read keeps the listing's. One the
    listing shows as read (open and alike, or closed and absent) leaves `wrote` unless written
    again since, so it is read no more. Its `checked` is when it began asking GitHub, and a whole
    copy another reading saved meanwhile, begun later, is left as it is (799, `_newer()`); the
    caller still gets this reading."""
    home = sdlc.main_root(home)
    # To the microsecond, so two readings begun in one second are told apart.
    began = datetime.now(UTC).isoformat()
    try:
        tracker = _tracker(home)
        found, why = tracker.holders((*KIND_LABELS.values(), RETIRED_LABEL))
    except OSError as e:
        found, why = None, str(e)
    if found is None:
        with suppress(OSError), _copy_lock(home):
            kept = _load(home, REGISTER_CACHE)
            _save(home, REGISTER_CACHE, {**kept, "tried": sdlc._checked_now(), "why": why,
                                         "wrote": _wrote(kept)})  # fmt: skip
        raise OSError(f"GitHub couldn't be read: {why}")
    listed = {h["number"]: h for h in found}
    marks = {*KIND_LABELS.values(), RETIRED_LABEL}
    agreed: dict[str, str] = {}
    for number, at in _wrote(_load(home, REGISTER_CACHE)).items():
        issue, _ = tracker.issue(int(number))
        if issue is None:
            continue
        held = issue["state"] == "OPEN" and bool(marks & set(issue["labels"]))
        if listed.get(issue["number"]) == (issue if held else None):
            agreed[number] = at
        # A verdict's issue the register doesn't hold is left out, as the listing leaves it.
        if issue["number"] in listed or marks & set(issue["labels"]):
            listed[issue["number"]] = issue
    found = [listed[n] for n in sorted(listed)]
    with suppress(OSError), _copy_lock(home):
        kept = _load(home, REGISTER_CACHE)
        if _newer(kept, began):
            return found
        wrote = _wrote(kept)
        # R1: an issue the listing shows as read is read no more, unless written again since.
        wrote = {n: at for n, at in wrote.items() if agreed.get(n) != at}
        _save(home, REGISTER_CACHE, {"checked": began, "tried": began, "why": None,
                                     "holders": found, "wrote": wrote})  # fmt: skip
    return found


def _newer(kept: dict, began: str) -> bool:
    """Whether `kept`, the copy as loaded, holds a reading begun after `began`: whole, and its
    `checked` later than `began` and not in the future. A copy missing, damaged or stamped in
    the future is not, so it never blocks a save."""
    checked = _at(kept.get("checked"))
    return _whole(kept.get("holders")) and checked is not None and _at(began) < checked <= _now()


def _wrote(kept: dict) -> dict[str, str]:
    """A copy's `wrote`: each issue number a register write touched, as text, with when, kept
    only while younger than `REGISTER_EVERY` seconds; {} for none, or a damaged one."""
    held = kept.get("wrote")
    if not isinstance(held, dict):
        return {}
    now = _now()
    return {
        n: at for n, at in held.items()
        if _number(n) and (t := _at(at)) is not None and 0 <= now - t < REGISTER_EVERY
    }  # fmt: skip


def _touched(home: Path, *numbers: int | None) -> None:
    """Record each issue in `numbers` as written now in `REGISTER_CACHE`'s `wrote`, so the next
    `fresh()` reads it directly; a copy that can't be saved leaves the write as it is."""
    numbers = [n for n in numbers if isinstance(n, int)]
    if not numbers:
        return
    with suppress(OSError):
        home = sdlc.main_root(home)
    with suppress(OSError), _copy_lock(home):
        kept = _load(home, REGISTER_CACHE)
        # To the microsecond, so `fresh()` tells a write made since its read from the one it read.
        now = datetime.now(UTC).isoformat()
        wrote = {**_wrote(kept), **{str(n): now for n in numbers}}
        _save(home, REGISTER_CACHE, {**kept, "wrote": wrote})


def cached(home: Path) -> dict:
    """What `REGISTER_CACHE` holds: `checked`, when GitHub last answered, `tried`, when it was
    last asked, `why` it didn't answer then, or None, and `holders`; {} with none. `holders` is
    left out unless each is shaped as the tracker's `_holder()` gives it, where the readers
    subscript it, so a damaged copy is read as no copy (753)."""
    kept = _load(sdlc.main_root(home), REGISTER_CACHE)
    if "holders" in kept and not _whole(kept["holders"]):
        del kept["holders"]
    return kept


def _whole(holders: object) -> bool:
    """Whether `holders` is a list of holders as `_holder()` gives them, in every field a reader
    takes: an int `number`, a list of names as `labels`, text or None as `body`, `title` and
    `state`, and a list of comments as `comments`, each `_comment_whole()`."""
    return isinstance(holders, list) and all(
        isinstance(h, dict)
        and isinstance(h.get("number"), int)
        and isinstance(h.get("labels"), list)
        and all(isinstance(n, str) for n in h["labels"])
        and _texts(h, "body", "title", "state")
        and isinstance(h.get("comments"), list)
        and all(_comment_whole(c) for c in h["comments"])
        for h in holders
    )


def _comment_whole(comment: object) -> bool:
    """Whether `comment` is a mapping with an `id`, an int or None, which `view()` subscripts and
    `_comment_order()` sorts by, a `body` of text, and text or None in each other field read."""
    return (
        isinstance(comment, dict)
        and "id" in comment
        and (comment["id"] is None or isinstance(comment["id"], int))
        and isinstance(comment.get("body"), str)
        and _texts(comment, "created", "updated", "association", "author", "url")
    )


def _texts(fields: dict, *keys: str) -> bool:
    return all(isinstance(fields.get(k), str | None) for k in keys)


def _holders(home: Path) -> list[dict]:
    """The holders a reader that only shows reads: the copy while it is younger than
    `REGISTER_EVERY` seconds (or while the last ask is, when that failed), else GitHub, falling
    back to the copy; raises `OSError` with neither."""
    home = sdlc.main_root(home)
    kept = cached(home)
    tried = _at(kept.get("tried"))
    young = tried is not None and 0 <= _now() - tried < REGISTER_EVERY
    only = _COPY_ONLY[0] > 0
    if isinstance(kept.get("holders"), list) and (young or only):
        return kept["holders"]
    if only:
        raise OSError("the register hasn't been read from GitHub yet: `status` reads it")
    try:
        return fresh(home)
    except OSError:
        if isinstance(kept.get("holders"), list):
            return kept["holders"]
        raise


def _age(seconds: float) -> str:
    minutes = int(seconds // 60)
    if minutes < 60:
        return f"{minutes} minute{'' if minutes == 1 else 's'}"
    hours = minutes // 60
    if hours < 48:
        return f"{hours} hour{'' if hours == 1 else 's'}"
    return f"{hours // 24} days"


def status_line(home: Path) -> str | None:
    """What `status` says of the register on issues: nothing while GitHub answered its last ask;
    how old the copy is and why GitHub couldn't be reached when it didn't; and that the register
    couldn't be read at all with no copy (R10)."""
    kept = cached(home)
    if not kept.get("why"):
        return None
    if not isinstance(kept.get("holders"), list):
        return f"the register on GitHub issues couldn't be read: {kept['why']}"
    checked = _at(kept.get("checked"))
    age = _age(max(0.0, _now() - checked)) if checked is not None else "an unknown time"
    return (
        f"showing the register on GitHub issues as read {age} ago: GitHub couldn't be reached "
        f"({kept['why']})"
    )


def _entry_of(holder: dict, comment: dict) -> tuple[str, str] | str | None:
    """(id, text) for a comment that is an entry (`view()`'s rules), a problem's words for one
    carrying an entry marker that isn't, or None for any other comment."""
    body = (comment.get("body") or "").replace("\r\n", "\n")
    first, _, rest = body.partition("\n")
    where = f"#{holder['number']}'s comment {comment.get('id') or comment.get('url') or '?'}"
    m = MARK_RE.match(first)
    if not m:
        return (
            f"{where} holds an entry marker below its first line" if "sdlc:entry:" in body else None
        )
    kind, ident = m.group(1), m.group(2)
    if kind != "entry":
        return None
    if comment.get("association") not in TRUSTED:
        return f"{where} ({ident}) is by {comment.get('author') or 'someone'}, who isn't a member"
    if len(body) > ENTRY_CAP:
        return f"{where} ({ident}) is longer than {ENTRY_CAP} characters"
    lines = rest.splitlines(keepends=True)
    spans = sdlc._entry_spans(lines)
    lead = [line for line in lines[: spans[0][1]] if line.strip()] if spans else lines
    if not spans or spans[0][0] != ident or lead:
        return f"{where}: its text doesn't start with entry {ident}'s heading"
    _, start, end = spans[0]
    text = "".join(lines[start:end]).rstrip("\n") + "\n"
    if sum(bool(sdlc.FENCE_RE.match(line)) for line in text.splitlines()) % 2:
        return f"{where} ({ident}) leaves a fence open"
    if len(spans) > 1 or any(line.strip() for line in lines[end:]):
        return (ident, text, f"{where} ({ident}) holds more than one entry: only the first is read")
    return ident, text


def _theme_of(holder: dict) -> str | None:
    m = NITS_RE.search(holder.get("body") or "")
    return m.group(1).strip() if m else None


def _marked(out: dict, holder: dict, comment: dict, ident: str) -> None:
    """A comment marked retired or moved: where entry `ident` went, but only when a member wrote
    it, since a retirement's rerun closes the issue it names (R4); anyone else's is a problem."""
    if comment.get("association") not in TRUSTED:
        out["problems"].append(
            f"#{holder['number']}'s comment {comment.get('id') or comment.get('url') or '?'} "
            f"({ident}) is by {comment.get('author') or 'someone'}, who isn't a member"
        )
        return
    out["retired"].setdefault(ident, {"issue": holder["number"], "comment": comment["id"]})


def view(holders: list[dict], adopted: Collection[int] = ()) -> dict:
    """What the open holders hold: `entries` by id (`text`, `issue`, `comment`, `created`),
    `problems`, each naming its issue, `seeds` (an idea's or a bug's holder by its body's id),
    `nits` (each theme's open holders, lowest first), `retired` (the comments a member marked
    retired or moved, by id), `notes` by id (each entry's newest a member wrote), `issues` by
    number, and `copies`: by id, every member's entry comment holding it, in reading order, each
    `{issue, comment, text}`, the ones `entries` passes over as held again included (737).
    `adopted` is the issues an `adopt:<id>:<N>` key names (`adopting()`): someone filed each, so
    its body never names its seed, even before its entry is posted."""
    out: dict = {"entries": {}, "problems": [], "seeds": {}, "nits": {}, "retired": {},
                 "notes": {}, "issues": {}, "copies": {}}  # fmt: skip
    for h in sorted(holders, key=lambda h: h["number"]):
        seed = bool(set(h["labels"]) & set(KIND_LABELS.values()))
        if h.get("state") not in (None, "OPEN") or not (seed or RETIRED_LABEL in h["labels"]):
            continue
        out["issues"][h["number"]] = h
        if not seed:
            # Retired, and not closed yet: a stopped retirement's, read for its comments' marks.
            for c in h["comments"]:
                first = (c.get("body") or "").replace("\r\n", "\n").partition("\n")[0]
                if (m := MARK_RE.match(first)) and m.group(1) in ("retired", "moved"):
                    _marked(out, h, c, m.group(2))
            continue
        said = SEED_RE.search(h.get("body") or "")
        held = None  # the first entry a member wrote on it, which decides its seed (585 R4)
        if (theme := _theme_of(h)) is not None and KIND_LABELS["nit"] in h["labels"]:
            out["nits"].setdefault(theme, []).append(h["number"])
        ordered = sorted(h["comments"], key=_comment_order)
        for c in ordered:
            first = (c.get("body") or "").replace("\r\n", "\n").partition("\n")[0]
            if (m := MARK_RE.match(first)) and m.group(1) in ("retired", "moved"):
                _marked(out, h, c, m.group(2))
                continue
            if m and m.group(1) == "notes":
                if c.get("association") in TRUSTED:
                    out["notes"][m.group(2)] = {
                        "issue": h["number"],
                        "comment": c["id"],
                        "text": c["body"].partition("\n")[2],
                    }
                continue
            found = _entry_of(h, c)
            if isinstance(found, str):
                out["problems"].append(found)
            elif found:
                ident, text = found[0], found[1]
                if len(found) > 2:
                    out["problems"].append(found[2])
                out["copies"].setdefault(ident, []).append(
                    {"issue": h["number"], "comment": c.get("id"), "text": text})  # fmt: skip
                if ident in out["entries"]:
                    out["problems"].append(f"#{h['number']} holds {ident} again: only the "
                                           "first filed is read")  # fmt: skip
                    continue
                out["entries"][ident] = {
                    "text": text,
                    "issue": h["number"],
                    "comment": c.get("id"),
                    "created": c.get("created"),
                }
                held = held or ident
        if KIND_LABELS["nit"] in h["labels"]:
            continue
        # An idea's or a bug's seed is its member's entry; the body, which an issue's filer can
        # edit, decides only while no entry is posted yet (a stopped run's), and never against one.
        # A marker that disagrees is no problem: a rename (`_renames()`) edits only the entry.
        # An issue someone filed is named by its entry alone: between `filed()`'s label and
        # `post()`'s entry, a stopped run's window, a marker its filer planted takes no seed.
        if held:
            out["seeds"].setdefault(held, h["number"])
        elif h["number"] in adopted:
            out["problems"].append(
                f"#{h['number']} was labelled to hold a seed someone filed, and its entry isn't "
                "posted yet: the stopped run's rerun posts it"
            )
        elif said:
            out["seeds"].setdefault(said.group(1), h["number"])
        else:
            out["problems"].append(
                f"#{h['number']} carries a seed label with no seed marker and no entry a member "
                "wrote: it holds no seed"
            )
    return out


def _order(ident: str) -> tuple[str, int]:
    day, _, n = ident.rpartition("-")
    return day, int(n)


def render(seen: dict) -> str:
    """The entries `view()` read, as one register's text: the heading, then each in id order, a
    blank line between."""
    texts = [seen["entries"][i]["text"] for i in sorted(seen["entries"], key=_order)]
    return HEADING + "".join(f"\n{t}" for t in texts)


def read(root: Path, at: str | None = None) -> str | None:
    """The register as text, as this module's docstring says; raises `OSError` when it can't be
    read and there is no copy."""
    return render(view(_holders(root), adopting(root)))


def problems(root: Path) -> list[str]:
    """What `vet` names of the register on issues: each comment that carries an entry marker and
    isn't an entry. [] when it can't be read: `status` says that."""
    try:
        return view(_holders(root), adopting(root))["problems"]
    except OSError:
        return []


def holder_of(root: Path, ident: str) -> int | None:
    """The issue that holds entry `ident`, from the copy readers read; None with none."""
    try:
        return (view(_holders(root), adopting(root))["entries"].get(ident) or {}).get("issue")
    except OSError:
        return None


def notes_of(root: Path, ident: str) -> str:
    """Seed `ident`'s notes as its issue holds them, read fresh; "" with none. Raises `OSError`
    when GitHub can't answer."""
    return view(fresh(root), adopting(root))["notes"].get(ident, {}).get("text", "")


def ids_used(home: Path, day: str) -> list[int]:
    """Every `n` an entry marker dated `day` holds on GitHub, on open and closed holders, and on
    retired and moved comments alike, and each id a close recorded as given (`give()`, 739), so
    none is given twice; raises `OSError` when GitHub can't answer."""
    labels = (*KIND_LABELS.values(), RETIRED_LABEL)
    found, why = _tracker(sdlc.main_root(home)).holders(labels, every=True)
    if found is None:
        raise OSError(f"GitHub couldn't be read: {why}")
    used = []
    for h in found:
        for text in [h.get("body") or "", *(c.get("body") or "" for c in h["comments"])]:
            for ident in [*ANY_MARK_RE.findall(text), *SEED_RE.findall(text)]:
                if ident.rpartition("-")[0] == day:
                    used.append(int(ident.rpartition("-")[2]))
    for key, held in sends(home).items():
        on, _, n = str(held.get("to") or "").rpartition("-")
        if key.startswith("given:") and on == day and _number(n):
            used.append(int(n))
    return used


# ------------------------------------------------------------ the record


def _digest(*parts: object) -> str:
    return hashlib.sha256(json.dumps(parts).encode("utf-8")).hexdigest()[:12]


def sends(home: Path) -> dict:
    """`REGISTER_SENDS`: each write's key, to `{state, number, comment}`."""
    return _load(sdlc.main_root(home), REGISTER_SENDS)


def adopting(home: Path) -> set[int]:
    """Every issue an `adopt:<id>:<N>` key in `REGISTER_SENDS` names: one someone filed that a run
    labelled to hold its seed (`_Run.filed()`), for `view()`."""
    found = set()
    for key in sends(home):
        kind, _, rest = key.partition(":")
        number = rest.rpartition(":")[2]
        if kind == "adopt" and _number(number):
            found.add(int(number))
    return found


def given(home: Path, change: str) -> dict[str, str]:
    """Each id a held entry of `change` was filed under in place of its own, `{old: new}`, as a
    close's register step recorded it (739): `given:<change>:<old>` in `REGISTER_SENDS`."""
    head = f"given:{change}:"
    return {key[len(head) :]: held["to"] for key, held in sends(home).items()
            if key.startswith(head) and held.get("to")}  # fmt: skip


def give(home: Path, change: str, ids: dict[str, str]) -> None:
    """Record each id in `ids`, `{old: new}`, as given to `change`'s held entry, before the first
    write files it: only the step that writes the register calls this, behind close's yes."""
    for old, new in ids.items():
        _record(home, f"given:{change}:{old}", state="done", to=new)


def _record(home: Path, key: str, **fields: object) -> None:
    held = sends(home)
    held[key] = {**held.get(key, {}), **fields}
    _save(sdlc.main_root(home), REGISTER_SENDS, held)


# The writes that set a value, `<kind>:<target>:<value>`, by kind, each to the kinds whose records
# of another value for the same target it replaces once it is `done` (715): a post replaces the
# edits of the comment it leaves behind.
SETS = {
    "edit": ("edit",), "post": ("post", "edit"), "move": ("move",), "labels": ("labels",),
    "body": ("body",), "title": ("title",), "update": ("update", "set"), "set": ("update", "set"),
}  # fmt: skip


def _forget(home: Path, gone) -> None:
    """Take each record `gone(key, record)` says off `REGISTER_SENDS`."""
    held = sends(home)
    kept = {k: v for k, v in held.items() if not gone(k, v)}
    if len(kept) < len(held):
        _save(sdlc.main_root(home), REGISTER_SENDS, kept)


def _supersede(home: Path, key: str) -> None:
    """Forget the records of every other value `key`'s write replaced (`SETS`), so a return to
    one is sent again; `key`'s own stays, so a rerun still skips it."""
    kind, _, target = key.partition(":")
    target = target.rpartition(":")[0]
    if kind not in SETS or key.count(":") != 2:
        return
    _forget(home, lambda k, _: k != key and k.count(":") == 2
            and k.split(":")[0] in SETS[kind] and k.split(":")[1] == target)  # fmt: skip


def _forget_holder(home: Path, number: int) -> None:
    """Forget each record that would hand back issue `number` as an entry's holder, now that it is
    closed: its `open:`, `open-nits:` or `adopt:` key, so an entry that comes back opens anew."""
    _forget(home, lambda k, v: (k.startswith(("open:", "open-nits:")) and v.get("number") == number)
            or (k.startswith("adopt:") and k.rpartition(":")[2] == str(number)))  # fmt: skip


def _edit_keys(edits: dict) -> dict[str, str]:
    """Each id an edit names, to the key its own writes are recorded under: what it does, and a
    digest of the text it does it with, so the same edit given again reads as a rerun."""
    keys = {}
    for i in edits["file"]:
        keys[i] = f"file:{i}:{_digest(edits['chunks'].get(i, ''))}"
    for i in edits["update"]:
        keys[i] = f"update:{i}:{_digest(edits['chunks'].get(i, ''))}"
    for i, key, value in edits["set"]:
        keys[i] = f"set:{i}:{_digest(key, value)}"
    for i in edits["retire"]:
        keys[i] = f"retire:{i}"
    return keys


# ------------------------------------------------------------ planning


def plan(home: Path, edits: dict, at: str | None = None, landing: bool = False) -> dict:
    """What `edits` make of the register, read fresh, as this module's docstring says."""
    home = sdlc.main_root(home)
    seen = view(fresh(home), adopting(home))
    held = sends(home)
    keys = _edit_keys(edits)
    resumed = frozenset(i for i, k in keys.items() if k in held)
    renaming = _renaming(seen, held, edits, keys)
    if renaming:
        edits = {**edits, "file": [i for i in edits["file"] if i not in renaming]}
    out = sdlc.register_file.plan_text(home, render(seen), edits, landing, resumed)
    # A rename's rerun is this edit's to finish, as a filing a stop cut short is (`skipped`).
    out["skipped"] += list(renaming)
    out.update(view=seen, keys=keys, path=None, was=out["was"], renaming=renaming)
    return out


def _renaming(seen: dict, held: dict, edits: dict, keys: dict) -> dict[str, str]:
    """The ids `edits` files whose rename (`_renames()`) a stopped run began, by id, to the text
    filed: the edit sent before, its id held by an entry that isn't this one, and either a
    `rename:` record naming the id it takes, or a copy of this very text the register doesn't
    read, the post landed and the rename not begun (737 R9)."""
    out = {}
    for i in edits["file"]:
        chunk = _chunks(edits["chunks"].get(i, "")).get(i)
        first = seen["entries"].get(i)
        if chunk is None or first is None or keys.get(i) not in held:
            continue
        comment = (held.get(f"post:{i}:{_digest(chunk)}") or {}).get("comment")
        named = (held.get(f"rename:{i}:{comment}") or {}).get("to")
        landed = any(c["text"] == chunk and c["comment"] != first["comment"]
                     for c in seen["copies"].get(i, []))  # fmt: skip
        if named or landed:
            out[i] = chunk
    return out


def files(plan: dict) -> dict[str, str]:
    """Nothing: no commit holds a register on issues."""
    return {}


def _chunks(text: str) -> dict[str, str]:
    """Each entry's text in a register's `text`, by id, as a comment holds it."""
    lines = text.replace("\r\n", "\n").splitlines(keepends=True)
    return {i: "".join(lines[s:e]).rstrip("\n") + "\n" for i, s, e in sdlc._entry_spans(lines)}


def labels_of(entry: dict) -> set[str]:
    """The labels an entry's holder mirrors: its kind's, and its theme and priority. A nit's
    holder is its theme's, so a nit with none is `other`'s."""
    kind = sdlc.entry_kind(entry)
    out = {KIND_LABELS[kind]}
    theme = sdlc.entry_theme(entry)
    if kind == "nit":
        theme = theme or NO_THEME
    if theme:
        out.add(f"theme:{theme}")
    if kind != "nit" and (word := sdlc.entry_priority(entry)):
        out.add(f"priority:{word}")
    return out


def seed_body(ident: str, entry: dict) -> str:
    """An idea's or a bug's holder body: its marker and a summary, never read back."""
    kind = sdlc.entry_kind(entry)
    return (
        f"{_mark('seed', ident)}\nA{'n' if kind == 'idea' else ''} {kind} in this repo's "
        f"register, filed as {ident}: {entry['title']}\n\nIts entry is the comment below this "
        "one, which the register reads; this text is a summary, rewritten at each change.\n"
    )


def nits_body(theme: str, ids: list[str]) -> str:
    """A theme's nits holder body: its marker and the nits it holds open, never read back."""
    held = ", ".join(sorted(ids, key=_order)) or "none"
    return (
        f"{_mark('nits', theme)}\nThe nits of the theme `{theme}` in this repo's register, one "
        f"a comment below. Open: {held}.\n\nThis text is a summary, rewritten at each change; the "
        "issue closes once it holds no open nit.\n"
    )


# The labels an issue someone filed can't carry and still be adopted (585 R1): the register's, a
# change's (`CHANGE_LABEL`, below) and a landed change's.
NOT_ADOPTED = (*KIND_LABELS.values(), RETIRED_LABEL, "sdlc", "landed")


def adoptable(issue: dict) -> bool:
    """Whether an issue someone filed, as GitHub reads it now, can hold its own seed's entry
    (585 R1): open, carrying none of `NOT_ADOPTED`, and holding no comment the register marked."""
    if issue.get("state") not in (None, "OPEN") or set(issue["labels"]) & set(NOT_ADOPTED):
        return False
    firsts = ((c.get("body") or "").replace("\r\n", "\n").partition("\n")[0]
              for c in issue["comments"])  # fmt: skip
    return not any(MARK_RE.match(first) for first in firsts)


def entry_comment(ident: str, text: str) -> str:
    return f"{_mark('entry', ident)}\n{text}"


def retired_comment(ident: str, text: str, why: str, kind: str = "retired") -> str:
    return f"{_mark(kind, ident)}\n{why}\n\n{text}"


# ------------------------------------------------------------ what an issue shows (737)
#
# One check per kind of write, each taking an issue as `_holder()` gives it: the fields to record
# when the issue shows the write landed, or None when it doesn't. Only a member's comment counts.


def _plain(text: str | None) -> str:
    return (text or "").replace("\r\n", "\n")


def _comment_holds(comment: int | None, body: str):
    """A comment edit: the member's comment `comment` holds `body`."""

    def shows(issue: dict) -> dict | None:
        found = next((c for c in issue["comments"] if c.get("id") == comment), None)
        held = found is not None and found.get("association") in TRUSTED
        return {} if held and _plain(found.get("body")) == _plain(body) else None

    return shows


def _posted(ident: str, text: str):
    """A post: a member's comment on the issue holding entry `ident` with this very text, so a
    teammate's entry under the same id never stands for it."""

    def shows(issue: dict) -> dict | None:
        for c in sorted(issue["comments"], key=_comment_order):
            found = _entry_of(issue, c)
            if isinstance(found, tuple) and found[0] == ident and found[1] == text:
                return {"number": issue["number"], "comment": c.get("id"), "url": c.get("url")}
        return None

    return shows


def _labelled(wanted: set[str]):
    """A label edit: the labels the holder mirrors are `wanted`."""

    def shows(issue: dict) -> dict | None:
        mine = {lb for lb in issue["labels"]
                if lb in KIND_LABELS.values() or lb.startswith(MIRRORED)}  # fmt: skip
        return {} if mine == wanted else None

    return shows


def _unlabelled(issue: dict) -> dict | None:
    """A retired seed's issue: `RETIRED_LABEL` on, and no seed label left."""
    held = set(issue["labels"])
    return {} if RETIRED_LABEL in held and not held & set(KIND_LABELS.values()) else None


def _worded(title: str | None, body: str):
    """A title and body edit (`title` None for a body alone)."""
    same = lambda a, b: _plain(a).strip() == _plain(b).strip()  # noqa: E731

    def shows(issue: dict) -> dict | None:
        titled = title is None or same(issue.get("title"), title)
        return {} if titled and same(issue.get("body"), body) else None

    return shows


def _closed(issue: dict) -> dict | None:
    return {} if issue.get("state") not in (None, "OPEN") else None


def _holds_seed(label: str, marker: re.Pattern | None, value: str):
    """An issue opened, or adopted (`marker` None), to hold an entry: open, labelled `label`, and,
    for one this module opened, its body marked `value`."""

    def shows(issue: dict) -> dict | None:
        if _closed(issue) is not None or label not in issue["labels"]:
            return None
        said = marker.search(issue.get("body") or "") if marker else None
        if marker and (not said or said.group(1).strip() != value):
            return None
        return {"number": issue["number"], "url": issue.get("url")}

    return shows


# ------------------------------------------------------------ writing


class _Run:
    """One `write()`: the tracker, the record, and what this run made, so a step later in it finds
    the holder an earlier one opened."""

    def __init__(self, home: Path, plan: dict) -> None:
        self.home, self.plan = home, plan
        self.tracker = _tracker(home)
        self.view = plan["view"]
        self.done: list[dict] = []
        self.unlinked: list[str] = []
        # Each issue read directly this run, until the run writes to it.
        self.read: dict[int, dict] = {}

    def once(self, key: str, call, number: int | None = None,
             shows=None) -> tuple[dict, str | None]:  # fmt: skip
        """Run `call` unless the record says it was sent and issue `number` shows it landed:
        (what the record holds of it, why it failed). A write recorded `done` or `sending` is
        checked by `shows` (one of the checks above) against the listing first, then against the
        issue read directly, once between this run's writes to it; it is skipped only when the
        issue shows it, so another clone's edit, or one made by hand, is written over (737), and
        a write whose issue can't be read fails, its record as it was. With no `shows` (a "blocked
        by" link, which the tracker checks itself) or no number recorded, `done` is skipped."""
        held = sends(self.home).get(key) or {}
        if held.get("state") in ("done", "sending") and shows is not None and number is not None:
            found, why = self._shown(number, shows)
            if why:
                return held, why
            if found is not None:
                _record(self.home, key, state="done", **found)
                _supersede(self.home, key)
                _touched(self.home, number)
                return sends(self.home)[key], None
        elif held.get("state") == "done":
            return held, None
        _record(self.home, key, state="sending")
        found, why = call()
        for n in (number, (found or {}).get("number")):
            self.read.pop(n, None)
        if why:
            return held, why
        _record(self.home, key, state="done", **(found or {}))
        _supersede(self.home, key)
        _touched(self.home, number, (found or {}).get("number"))
        return sends(self.home)[key], None

    def _shown(self, number: int, shows) -> tuple[dict | None, str | None]:
        """What `shows` finds on issue `number`, in the listing or else read directly: (fields,
        None), (None, None) when it doesn't show, or (None, why) when it can't be read."""
        if (listed := self.view["issues"].get(number)) and (found := shows(listed)) is not None:
            return found, None
        if number not in self.read:
            issue, why = self.tracker.issue(number)
            if issue is None:
                return None, (f"#{number} couldn't be read to see whether a write recorded as "
                              f"sent there landed: {why}")  # fmt: skip
            self.read[number] = issue
        return shows(self.read[number]), None

    def holder(self, ident: str, entry: dict) -> tuple[int | None, str | None]:
        """The open issue entry `ident` goes on: its own for an idea or a bug, its theme's for a
        nit, opened when there is none."""
        if sdlc.entry_kind(entry) == "nit":
            theme = sdlc.entry_theme(entry) or NO_THEME
            if self.view["nits"].get(theme):
                return self.view["nits"][theme][0], None
            key = f"open-nits:{theme}:{ident}"

            def call():
                n, url, why = self.tracker.open_holder(
                    f"Nits: {theme}", {KIND_LABELS["nit"], f"theme:{theme}"},
                    nits_body(theme, [ident]),
                )  # fmt: skip
                return {"number": n, "url": url}, why

            shows = _holds_seed(KIND_LABELS["nit"], NITS_RE, theme)
            was = (sends(self.home).get(key) or {}).get("number")
            held, why = self.once(key, call, was, shows)
            if why:
                return None, why
            self.view["nits"].setdefault(theme, []).append(held["number"])
            self._opened(held, {KIND_LABELS["nit"], f"theme:{theme}"}, nits_body(theme, [ident]))
            return held["number"], None
        if ident in self.view["seeds"]:
            return self.view["seeds"][ident], None
        number, why = self.filed(ident, entry)
        if why or number is not None:
            return number, why

        def call():
            n, url, why = self.tracker.open_holder(
                entry["title"], labels_of(entry), seed_body(ident, entry)
            )
            return {"number": n, "url": url}, why

        shows = _holds_seed(KIND_LABELS[sdlc.entry_kind(entry)], SEED_RE, ident)
        was = (sends(self.home).get(f"open:{ident}") or {}).get("number")
        held, why = self.once(f"open:{ident}", call, was, shows)
        if why:
            return None, why
        self.view["seeds"][ident] = held["number"]
        self._opened(held, labels_of(entry), seed_body(ident, entry))
        return held["number"], None

    def filed(self, ident: str, entry: dict) -> tuple[int | None, str | None]:
        """585 R1–R3: the issue someone filed that idea or bug `ident` is held on, its `Issue:`
        line's first number N, labelled here (`adopt:<id>:<N>`) before `post()` puts the entry on
        it: `(N, None)`; `(None, None)` when N can't be adopted, so the entry opens its own; and
        `(None, why)` when GitHub can't say, never opening a copy in its place. The labels go
        first because a comment on an issue with no seed label is one no reading finds, so a rerun
        couldn't see it landed; a label with no entry yet is a `problems()` line the rerun ends."""
        first = (sdlc.entry_issues(entry) or [None])[0]
        if first is None:
            return None, None
        key = f"adopt:{ident}:{first}"
        if key not in sends(self.home):
            if first in self.view["issues"]:
                return None, None  # a seed's holder already, or a retired one's
            found, why = self.tracker.issue(first)
            if found is None:
                return None, f"#{first}, {ident}'s Issue:, can't be read: {why}"
            if not adoptable(found):
                return None, None
        else:
            found = None
        labels = labels_of(entry)
        # A stopped run's label that landed shows in `plan()`'s fresh read, which this step reads
        # before it writes (587): recorded done, with no second edit.
        have = (self.view["issues"].get(first) or {}).get("labels") or []
        if KIND_LABELS[sdlc.entry_kind(entry)] in have:
            _record(self.home, key, state="done", number=first)

        def call():
            return {"number": first}, self.tracker.edit_holder(first, add=labels)

        kind = KIND_LABELS[sdlc.entry_kind(entry)]
        _, why = self.once(key, call, first, _holds_seed(kind, None, ""))
        if why:
            return None, why
        found = found or self.view["issues"].get(first)
        if found is None:
            found, why = self.tracker.issue(first)
            if found is None:
                return None, f"#{first}, {ident}'s Issue:, can't be read: {why}"
        self.view["seeds"][ident] = first
        self.view["issues"][first] = {
            **found,
            "state": "OPEN",
            "labels": sorted(set(found["labels"]) | labels),
        }
        return first, None

    def _opened(self, held: dict, labels: set[str], body: str) -> None:
        """A holder this run opened, or found a stopped run had, as the listing would hold it."""
        self.view["issues"].setdefault(held["number"], {
            "number": held["number"], "url": held.get("url"), "state": "OPEN",
            "labels": sorted(labels), "body": body, "comments": [],
        })  # fmt: skip

    def post(self, ident: str, text: str, entry: dict) -> str | None:
        number, why = self.holder(ident, entry)
        if why:
            return why
        body = entry_comment(ident, text)
        key = f"post:{ident}:{_digest(text)}"

        def call():
            comment, url, why = self.tracker.post(number, body)
            return {"number": number, "comment": comment, "url": url}, why

        held, why = self.once(key, call, number, _posted(ident, text))
        if why:
            return why
        self.view["entries"][ident] = {
            "text": text,
            "issue": number,
            "comment": held.get("comment"),
            "created": None,
        }
        self.done.append({"id": ident, "action": "File", "issue": number,
                          "url": self._url(number) or held.get("url")})  # fmt: skip
        return self.labels(number, entry) if sdlc.entry_kind(entry) != "nit" else None

    def _url(self, number: int) -> str | None:
        return (self.view["issues"].get(number) or {}).get("url")

    def labels(self, number: int, entry: dict) -> str | None:
        """Bring an idea's or a bug's holder's labels in line with its entry's lines."""
        have = set((self.view["issues"].get(number) or {}).get("labels") or labels_of(entry))
        wanted = labels_of(entry)
        mine = {lb for lb in have if lb in KIND_LABELS.values() or lb.startswith(MIRRORED)}
        add, remove = wanted - have, mine - wanted
        if not add and not remove:
            return None
        key = f"labels:{number}:{_digest(sorted(wanted))}"
        held, why = self.once(key, lambda: (None, self.tracker.edit_holder(number, add, remove)),
                              number, _labelled(wanted))  # fmt: skip
        if not why and number in self.view["issues"]:
            self.view["issues"][number]["labels"] = sorted((have - remove) | add)
        return why

    def edit(self, ident: str, body: str, verb: str) -> str | None:
        found = self.view["entries"].get(ident) or {}
        comment = found.get("comment")
        if comment is None:
            return f"{ident}'s comment has no id to edit it by"
        key = f"{verb}:{ident}:{_digest(body)}"
        _, why = self.once(key, lambda: (None, self.tracker.edit_comment(comment, body)),
                           found.get("issue"), _comment_holds(comment, body))  # fmt: skip
        return why

    def block(self, ident: str, entry: dict, after: dict[str, dict]) -> None:
        """A "blocked by" link for each `After:` seed whose holder is an idea's or a bug's; one
        that can't be set is named in `unlinked`, never fatal."""
        number = self.view["seeds"].get(ident)
        if number is None:
            return
        for ref in sdlc.refs_in(entry["fields"].get("After", "")):
            target = next((i for i, e in after.items() if sdlc.ref_matches(ref, e)), None)
            by = self.view["seeds"].get(target) if target else None
            if by is None:
                continue
            _, why = self.once(f"block:{number}:{by}",
                               lambda by=by: (None, self.tracker.block(number, by)))  # fmt: skip
            if why:
                self.unlinked.append(f"#{number} blocked by #{by}: {why}")

    def retitle(self, number: int, ident: str, entry: dict, was: dict | None,
                renamed_from: str | None = None) -> str | None:  # fmt: skip
        """An idea's or a bug's own issue: its title and body brought in line with its entry's
        title and kind, when either differs from the issue as read fresh. Never one whose words
        aren't the register's: a change's (`CHANGE_LABEL`), or one someone filed, by an `adopt:`
        record or its entry as it was or becomes (`filed_from_itself()`). Nor one whose body lacks
        this seed's marker, or the one it was `renamed_from` (`_renames()`): once an edit drops its
        `Issue:` line, that is all another machine has to tell a filed issue by, and the body only
        ever stops a write."""
        have = self.view["issues"].get(number) or {}
        said = SEED_RE.search(have.get("body") or "")
        if (CHANGE_LABEL in (have.get("labels") or []) or number in adopting(self.home)
                or any(e and filed_from_itself(e, number) for e in (was, entry))
                or not said or said.group(1) not in (ident, renamed_from)):  # fmt: skip
            return None
        title, body = entry["title"].strip(), seed_body(ident, entry)
        same = lambda a, b: a.replace("\r\n", "\n").strip() == b.strip()  # noqa: E731
        if same(have.get("title") or "", title) and same(have.get("body") or "", body):
            return None
        _, why = self.once(
            f"title:{number}:{_digest(title, body)}",
            lambda: (None, self.tracker.edit_holder(number, body=body, title=title)),
            number, _worded(title, body),
        )  # fmt: skip
        if not why and have:
            have.update(title=title, body=body)
        return why

    def close(self, number: int, reason: str) -> str | None:
        _, why = self.once(f"close:{number}",
                           lambda: (None, self.tracker.close_holder(number, reason)),
                           number, _closed)  # fmt: skip
        if not why:
            _forget_holder(self.home, number)
        return why


def write(home: Path, plan: dict):
    """Make the plan GitHub's, as this module's docstring says: `(undo, None)`, or `(None, why)`
    at the first write that failed, the ones before it recorded `done`."""
    home = sdlc.main_root(home)
    try:
        run = _Run(home, plan)
    except OSError as e:
        return None, str(e)
    after = {e["id"]: e for e in plan["after"]}
    before = {e["id"]: e for e in plan["before"]}
    texts = _chunks(plan["text"])
    # Each edit's own key first, so a rerun of the same edit after any stop reads as one.
    for key in plan.get("keys", {}).values():
        if key not in sends(home):
            _record(home, key, state="sending")
    why = None
    touched: set[int] = set()
    # Close names a retirement as its change does (a title, say), and keeps the ids beside.
    for i in plan.get("retired_ids", plan["retire"]):
        why = why or _retire(run, i, before.get(i), plan, touched)
    for i in dict.fromkeys(plan["update"]):
        why = why or _update(run, i, after[i], before.get(i), texts[i], touched)
    for i in plan["file"]:
        why = why or run.post(i, texts[i], after[i])
    # A rename's rerun files nothing: the id `after` holds is the teammate's entry.
    renaming = plan.get("renaming") or {}
    filed = [i for i in [*plan["file"], *plan["skipped"]] if i not in renaming]
    for i in filed:
        if not why and sdlc.entry_kind(after[i]) == "nit" and i in run.view["entries"]:
            touched.add(run.view["entries"][i]["issue"])
    if not why:
        for i in [*filed, *plan["update"]]:
            if sdlc.entry_kind(after[i]) != "nit":
                run.block(i, after[i], after)
        why = _settle(run, touched)
    if not why and (plan["file"] or renaming):
        why = _renames(run, plan)
    plan.update(issues=run.done, unlinked=run.unlinked)
    if not why:
        for key in plan.get("keys", {}).values():
            _record(home, key, state="done")
            _supersede(home, key)
    with suppress(OSError):
        fresh(home)
    return (None, why) if why else ((lambda: None), None)


def _update(run: _Run, ident: str, entry: dict, was: dict | None, text: str,
            touched: set[int]) -> str | None:  # fmt: skip
    """Edit an entry's comment in place, its holder's labels following, and an idea's or a bug's
    own issue's title and body (`_Run.retitle()`). A nit whose theme changed, and an entry
    retagged into or out of `[nit]`, moves to the holder it now belongs on, marked moved on the
    old one, and a seed's own issue it leaves, holding nothing now, is closed."""
    found = run.view["entries"].get(ident)
    if found is None:
        return None  # a rerun's: the edit landed, and the entry moved
    kind = sdlc.entry_kind(entry)
    was_kind = sdlc.entry_kind(was) if was else kind
    old_theme = sdlc.entry_theme(was) if was else None
    crossed = (kind == "nit") != (was_kind == "nit")
    if crossed or (
        kind == "nit" and (sdlc.entry_theme(entry) or NO_THEME) != (old_theme or NO_THEME)
    ):
        new, why = run.holder(ident, entry)
        if why:
            return why
        # Where it comes from, before the post: a rerun that finds the entry on `new` already, a
        # holder numbered below the old one, finishes the move from it (`_finish_move()`).
        source = {"issue": found["issue"], "comment": found.get("comment"), "kind": was_kind}
        _record(run.home, f"move:{ident}:{new}", **{"from": source})
        run.view["entries"].pop(ident)
        if why := run.post(ident, text, entry):
            return why
        why = _mark_moved(run, ident, new, source, found["text"], kind, touched)
        run.done[-1]["action"] = "Update"
        return why
    if why := _finish_move(run, ident, found, kind, touched):
        return why
    if found["text"] != text and (why := run.edit(ident, entry_comment(ident, text), "edit")):
        return why
    run.done.append({"id": ident, "action": "Update", "issue": found["issue"],
                     "url": run._url(found["issue"])})  # fmt: skip
    if kind == "nit":
        touched.add(found["issue"])
        return None
    return run.labels(found["issue"], entry) or run.retitle(found["issue"], ident, entry, was)


def _mark_moved(run: _Run, ident: str, new: int, source: dict, text: str, kind: str,
                touched: set[int]) -> str | None:  # fmt: skip
    """The comment a move left, `source`'s, marked moved to `new` with its own `text`; then a
    theme's holder it left is settled, and a seed's own issue closed."""
    body = retired_comment(ident, text, f"→ moved to #{new}", "moved")
    comment, old = source["comment"], source["issue"]
    _, why = run.once(f"move:{ident}:{new}",
                      lambda: (None, run.tracker.edit_comment(comment, body)),
                      old, _comment_holds(comment, body))  # fmt: skip
    # Only a theme's holder is settled; a seed's own issue keeps its body.
    touched.update(n for n, k in ((old, source["kind"]), (new, kind)) if k == "nit")
    if not why and source["kind"] != "nit":
        why = run.close(old, "not planned")
    return why


def _finish_move(run: _Run, ident: str, found: dict, kind: str, touched: set[int]) -> str | None:
    """A move a stopped run left half made: the entry already on the holder `move:<id>:<holder>`
    names as its new one, and the comment that record says it came from still one of the id's
    copies. That comment is marked moved, by its comment id and its own text, never the id alone."""
    source = (sends(run.home).get(f"move:{ident}:{found['issue']}") or {}).get("from")
    if not source:
        return None
    copy = next((c for c in run.view["copies"].get(ident, [])
                 if c["comment"] == source["comment"] != found.get("comment")), None)  # fmt: skip
    if copy is None:
        return None
    return _mark_moved(run, ident, found["issue"], source, copy["text"], kind, touched)


def _retire(run: _Run, ident: str, was: dict | None, plan: dict, touched: set[int]) -> str | None:
    """Mark an entry's comment retired with why, and every other copy of it holding the same
    text (737: a teammate's under the same id has its own), then for an idea or a bug take its
    seed label off and close its issue, but where a change took the issue as its own (R12); a
    nit's theme holder is settled after (`_settle()`)."""
    found = run.view["entries"].get(ident)
    marked = run.view["retired"].get(ident)
    taken, reason = (plan.get("taken") or {}).get(ident), (plan.get("reasons") or {}).get(ident)
    holders = []
    if found is not None:
        why_line = f"→ taken in #{taken}" if taken else f"→ retired: {reason or 'retired'}"
        if why := run.edit(ident, retired_comment(ident, found["text"], why_line), "retire"):
            return why
        number = found["issue"]
        for c in run.view["copies"].get(ident, []):
            if c["comment"] == found.get("comment") or c["text"] != found["text"]:
                continue
            body = retired_comment(ident, c["text"], why_line)
            _, why = run.once(f"retire:{ident}:{_digest(body)}:{c['comment']}",
                              lambda c=c, body=body: (None, run.tracker.edit_comment(
                                  c["comment"], body)),
                              c["issue"], _comment_holds(c["comment"], body))  # fmt: skip
            if why:
                return why
            holders.append(c["issue"])
    elif marked is not None:
        number = marked["issue"]  # a rerun's: the comment is marked already
    else:
        return None  # its holder is closed already
    run.done.append({"id": ident, "action": "Retire", "issue": number, "url": run._url(number)})
    for n in dict.fromkeys([number, *holders]):
        nit = n == number and was is not None and sdlc.entry_kind(was) == "nit"
        if why := _shut(run, n, ident, taken, nit, touched):
            return why
    return None


def _shut(run: _Run, number: int, ident: str, taken: int | None, nit: bool,
          touched: set[int]) -> str | None:  # fmt: skip
    """Issue `number`, which held retired entry `ident`: a theme's holder (or one `nit` says was) is
    settled after; a seed's own loses its seed label and is closed, unless a change took it."""
    have = set((run.view["issues"].get(number) or {}).get("labels") or [])
    if KIND_LABELS["nit"] in have or nit:
        touched.add(number)
        return None
    gone = {lb for lb in have if lb in KIND_LABELS.values()}
    if gone or RETIRED_LABEL not in have:
        _, why = run.once(
            f"unlabel:{number}:{ident}",
            lambda: (None, run.tracker.edit_holder(number, {RETIRED_LABEL}, gone)),
            number, _unlabelled,
        )  # fmt: skip
        if why:
            return why
    if "sdlc" in have or number not in run.view["issues"]:
        return None  # a change's issue now, which the archive's `Closes #N` closes; or closed
    return run.close(number, "completed" if taken else "not planned")


def _settle(run: _Run, touched: set[int]) -> str | None:
    """Each nits holder a write touched: its summary rewritten to the nits it holds open, and
    closed once it holds none."""
    for number in sorted(n for n in touched if n in run.view["issues"]):
        holder = run.view["issues"][number]
        theme = _theme_of(holder) or next(
            (t for t, ns in run.view["nits"].items() if number in ns), NO_THEME
        )
        gone = {d["id"] for d in run.done if d["action"] == "Retire"}
        held = [i for i, e in run.view["entries"].items() if e["issue"] == number and i not in gone]
        if not held:
            if why := run.close(number, "completed"):
                return why
            continue
        body = nits_body(theme, held)
        if holder.get("body") == body:
            continue
        _, why = run.once(
            f"body:{number}:{_digest(body)}",
            lambda n=number, body=body: (None, run.tracker.edit_holder(n, body=body)),
            number, _worded(None, body),
        )  # fmt: skip
        if why:
            return why
    return None


def _renames(run: _Run, plan: dict) -> str | None:
    """R9: each entry this write filed whose id an older comment holds too, a teammate's filed at
    the same moment, takes its day's next free id: recorded (`to`) before its comment is edited,
    and taken from the record by every rerun, so a stop never spends a second one; then an idea's
    or a bug's own issue is given the new id's body (`_Run.retitle()`), so its title follows its
    entry from then on (737 R8). A rename's rerun (`_renaming()`) finishes the same way."""
    texts = _chunks(plan["text"])
    files = {**{i: texts[i] for i in plan["file"]}, **(plan.get("renaming") or {})}
    try:
        seen = view(fresh(run.home), adopting(run.home))
    except OSError:
        return None
    renamed = {}
    for i, chunk in files.items():
        key = f"post:{i}:{_digest(chunk)}"
        mine = sends(run.home).get(key) or {}
        first = seen["entries"].get(i)
        if mine.get("comment") is None and first is not None:
            # The post landed and its answer was lost: its copy is the one with its own text.
            copy = next((c for c in seen["copies"].get(i, [])
                         if c["text"] == chunk and c["comment"] != first["comment"]),
                        None)  # fmt: skip
            if copy is not None:
                _record(run.home, key, state="done", number=copy["issue"], comment=copy["comment"])
                mine = sends(run.home)[key]
        comment = mine.get("comment")
        if comment is None or first is None or first.get("comment") == comment:
            continue
        if plan.get("keep_ids"):
            return (
                f"{i} is held on GitHub twice: by #{first['issue']}'s comment {first['comment']}, "
                f"filed first, and by #{mine.get('number')}'s comment {comment}, which this move "
                "filed. It is never renamed: retire the one that isn't the register's on GitHub, "
                "then run it again"
            )
        rename = f"rename:{i}:{comment}"
        new = (sends(run.home).get(rename) or {}).get("to")
        if not new:
            new = sdlc.next_entry_ids(run.home, i.rpartition("-")[0])[0]
            _record(run.home, rename, to=new)
        text = chunk.replace(f"[{i}]", f"[{new}]", 1)
        body = entry_comment(new, text)
        number = mine.get("number")
        _, why = run.once(
            rename,
            lambda c=comment, body=body: (None, run.tracker.edit_comment(c, body)),
            number, _comment_holds(comment, body),
        )  # fmt: skip
        if why:
            return why
        entry = sdlc.parse_entries(text)[0]
        if number is not None and sdlc.entry_kind(entry) != "nit":
            run.view["issues"].update(seen["issues"])
            if why := run.retitle(number, new, entry, None, renamed_from=i):
                return why
        renamed[i] = new
    plan["renamed"] = renamed
    return None


# ------------------------------------------------------------ a register moved here (589)


def _reads_back(ident: str, chunk: str) -> str | None:
    """Why entry `ident`'s text wouldn't read back from its comment by `view()`'s rules (past
    `ENTRY_CAP` with its marker, a fence left open, a second entry), or None."""
    found = _entry_of({"number": 0}, {"id": 0, "body": entry_comment(ident, chunk),
                                      "association": "OWNER"})  # fmt: skip
    if isinstance(found, tuple) and len(found) == 2 and found[1] == chunk:
        return None
    said = found if isinstance(found, str) else found[2] if len(found) > 2 else "its text changes"
    said = said.replace(f"#0's comment 0 ({ident}) ", "").replace("#0's comment 0: ", "")
    return f"{ident} wouldn't read back from its issue comment ({said}): mend it in the register"


def move_plan(home: Path, text: str | None, retiring: bool = False) -> dict:
    """What moving the file register `text` here does, GitHub read fresh (589): each entry in id
    order under `entries`, with its `kind`, `title`, where it `goes` (`own issue`, or `Nits:
    <theme>`) and its `action`: `file` (not here), `filed` (here word for word, a stopped run's),
    `update` (here with other text, filed by a move, its `move:<id>` key says) or `retire` (filed by
    a move and gone from `text` since, read only when `retiring`). Then `already`, the entries
    here that `text` lacks, left alone; `refusals`, GitHub unreadable, each id another filed with
    other text, and each entry that wouldn't read back; and what `write()`'s plan is made of:
    `file` (the `filed` ones too, which a landing's plan skips), `update`, `retire` and the
    `chunks` by id. Writes nothing but `REGISTER_CACHE`."""
    home = sdlc.main_root(home)
    out: dict = {"entries": [], "already": [], "refusals": [], "file": [], "update": [],
                 "retire": [], "chunks": {}}  # fmt: skip
    found = sorted(sdlc.parse_entries(text or ""), key=lambda e: _order(e["id"]))
    chunks = _chunks(text or "")
    try:
        seen = view(fresh(home), adopting(home))
    except OSError as e:
        out["refusals"].append(f"{e}: nothing is filed until it can be")
        return out
    held = sends(home)
    for e in found:
        ident, chunk = e["id"], chunks[e["id"]]
        on = seen["entries"].get(ident)
        if on is None:
            action = "file"
        elif on["text"] == chunk:
            action = "filed"
        elif f"move:{ident}" in held:
            action = "update"
        else:
            action = "clash"
            out["refusals"].append(
                f"{ident} is on GitHub already, on #{on['issue']}, with other text than the "
                "register's, and this move didn't file it: retire one of the two, or give the "
                "register's a new id from `next-entry`, then run it again"
            )
        kind = sdlc.entry_kind(e)
        goes = f"Nits: {sdlc.entry_theme(e) or NO_THEME}" if kind == "nit" else "own issue"
        out["entries"].append({"id": ident, "kind": kind, "title": e["title"], "goes": goes,
                               "action": action})  # fmt: skip
        if action in ("file", "update") and (why := _reads_back(ident, chunk)):
            out["refusals"].append(why)
        if action != "clash":
            out["update" if action == "update" else "file"].append(ident)
            out["chunks"][ident] = chunk
    for ident in sorted(set(seen["entries"]) - set(chunks), key=_order):
        on = seen["entries"][ident]
        title = next(iter(sdlc.parse_entries(on["text"])), {}).get("title")
        if retiring and f"move:{ident}" in held:
            out["retire"].append(ident)
            out["entries"].append({"id": ident, "kind": None, "title": title, "goes": None,
                                   "action": "retire"})  # fmt: skip
        else:
            out["already"].append({"id": ident, "title": title, "issue": on["issue"]})
    return out


def moving(home: Path, ids: list[str]) -> None:
    """Record each of `ids` as filed by a register move (589), `move:<id>`, before it is sent: what
    tells the move's own entry, changed on the base branch since, from one someone else filed."""
    held = sends(home)
    for ident in ids:
        held.setdefault(f"move:{ident}", {"state": "done"})
    _save(sdlc.main_root(home), REGISTER_SENDS, held)


# ------------------------------------------------------------ a seed's issue, a change's (R12, R13)

# The labels a change's issue carries that a seed's never does: the tracker's own, and its groups.
CHANGE_LABEL = "sdlc"
# The line a change's issue someone filed holds alone, above their body (585 R7): `sync` and close's
# `archive` replace only the text above it (`keep_from`), and a drop gives back what is below it.
FILED_MARK = "<!-- sdlc:filed -->"
CHANGE_GROUPS = ("tier: ", "stage: ", "impact: ")


def adopt(home: Path, ident: str, slug: str, tier: int, used: set[int]):
    """Make seed `ident`'s open issue change `slug`'s, read fresh: `(number, URL, None)`, or
    `(None, None, why)` for an issue closed, a change's already, or missing, or a number an open
    change here holds; `(None, None, None)` for a nit, whose issue is its theme's."""
    home = sdlc.main_root(home)
    try:
        tracker, seen = _tracker(home), view(fresh(home), adopting(home))
    except OSError as e:
        return None, None, f"the seed's issue can't be read: {e}"
    found = seen["entries"].get(ident)
    if found is None:
        return None, None, (f"{ident} has no open issue on GitHub: it is retired, closed or "
                            "missing, so no change takes it")  # fmt: skip
    holder = seen["issues"][found["issue"]]
    number = holder["number"]
    if KIND_LABELS["nit"] in holder["labels"]:
        return None, None, None
    if CHANGE_LABEL in holder["labels"]:
        return None, None, f"#{number}, {ident}'s issue, is a change's already"
    if seen["seeds"].get(ident) != number:
        return None, None, f"#{number} isn't marked as {ident}'s issue"
    if number in used:
        return None, None, f"#{number} is a number an open change here holds already"
    was = holder.get("body") or ""
    # An issue someone filed keeps their words below the mark, which sync never rewrites (R7).
    # Which it is, the member's entry says, never the body its filer can edit.
    own = filed_from_itself(sdlc.parse_entries(found["text"])[0], number)
    kept = f"{FILED_MARK}\n" if own else ""
    body = f"<!-- sdlc:{slug} -->\n{kept}{was}"
    added = {CHANGE_LABEL, f"tier: {tier}", "stage: plan"}
    if why := tracker.edit_holder(number, added, body=body):
        return None, None, why
    _touched(home, number)
    with suppress(OSError):
        fresh(home)
    return number, holder["url"], None


def seed_of(root: Path, number: int) -> tuple[str, dict] | None:
    """The seed entry issue `number` holds, `(id, entry)`, from the copy readers read; None when
    it holds none."""
    try:
        seen = view(_holders(root), adopting(root))
    except OSError:
        return None
    for ident, found in seen["entries"].items():
        if found["issue"] == number and KIND_LABELS["nit"] not in seen["issues"][number]["labels"]:
            return ident, sdlc.parse_entries(found["text"])[0]
    return None


def filed_text(body: str) -> str | None:
    """The text below a `FILED_MARK` line alone in `body`, byte for byte: what someone filed on a
    change's issue the register adopted (585 R7); None with no such line."""
    lines = body.splitlines(keepends=True)
    at = next((k for k, ln in enumerate(lines) if ln.rstrip("\r\n") == FILED_MARK), None)
    return None if at is None else "".join(lines[at + 1 :])


def filed_from_itself(entry: dict, number: int) -> bool:
    """Whether seed `entry`, held on issue `number`, was filed from that issue itself (585): its
    `Issue:` line's first number is its holder's. Read from the member's entry comment, which the
    issue's filer can't edit, never from the body, which they can."""
    return (sdlc.entry_issues(entry) or [None])[0] == number


def filed_by_someone(root: Path, number: int) -> bool | None:
    """Whether issue `number` is a change's issue someone filed (585 R11): the seed entry it holds
    was filed from it (`filed_from_itself()`), or its body holds `FILED_MARK`, as the copy readers
    read has it. The entry decides even once the filer has edited the mark out of their body, or
    planted a seed marker in it. None when the issue isn't open in the register, which a filer
    closing their own issue makes so: it can't be told. Raises `OSError` when it can't be read."""
    seen = view(_holders(root), adopting(root))
    holder = seen["issues"].get(number)
    if holder is None:
        return None
    if KIND_LABELS["nit"] not in holder.get("labels", []) and any(
        filed_from_itself(sdlc.parse_entries(found["text"])[0], number)
        for found in seen["entries"].values()
        if found["issue"] == number
    ):
        return True
    return filed_text(holder.get("body") or "") is not None


def _given_body(body: str, ident: str, entry: dict) -> str:
    """What a seed's issue whose body is `body` goes back to: the filer's text below the mark; the
    body itself for an issue someone filed that holds neither mark, given back already; else the
    plugin's own seed's `seed_body()`."""
    kept = filed_text(body)
    if kept is not None:
        return kept
    return seed_body(ident, entry) if SEED_RE.search(body) or not body else body


def return_body(root: Path, number: int, ident: str, entry: dict) -> str:
    """The body issue `number` goes back to when its change is dropped (585 R9), as the copy
    readers read holds it (`_given_body()`)."""
    try:
        holder = view(_holders(root), adopting(root))["issues"].get(number) or {}
    except OSError:
        holder = {}
    return _given_body(holder.get("body") or "", ident, entry)


def give_back(home: Path, number: int) -> str | None:
    """Give issue `number` back to the seed it holds: the change's labels and marker off, the
    seed's body again (its filer's, for an issue someone filed, 585 R9), and left open, never
    closed as not planned (R13). None, or why not."""
    home = sdlc.main_root(home)
    try:
        tracker, seen = _tracker(home), view(fresh(home), adopting(home))
    except OSError as e:
        return str(e)
    holder = seen["issues"].get(number)
    found = seed_of(home, number)
    if holder is None or found is None:
        return f"#{number} holds no open seed"
    gone = {lb for lb in holder["labels"] if lb == CHANGE_LABEL or lb.startswith(CHANGE_GROUPS)}
    if why := tracker.edit_holder(number, remove=gone, body=_given_body(holder.get("body") or "",
                                                                        *found)):  # fmt: skip
        return why
    _touched(home, number)
    with suppress(OSError):
        fresh(home)
    return None


VERDICT_MARK = "<!-- sdlc:verdict -->"
VERDICT_RE = re.compile(r"^Triaged: verdict=(\S+) ref=(\S+)\s*$")


def verdict_comment(verdict: str, ref: str, why: str) -> str:
    """Triage's verdict on an issue, as the comment on it that records it (R15)."""
    return f"{VERDICT_MARK}\nTriaged: verdict={verdict} ref={ref}\n" + (f"\n{why}\n" if why else "")


def _comment_order(comment: dict) -> tuple:
    """The one order of an issue's comments, oldest first: by creation time, then by id, which
    GitHub hands out in the order comments are made, a comment with no id yet last among its
    time. `view()`, `_posted()` and `_newest()` all read by it (752)."""
    return (comment.get("created") or "", comment.get("id") is None, comment.get("id") or 0)


def _newest(issue: dict, mark: str) -> str | None:
    """The text below the mark line of issue `issue`'s newest member comment whose first line is
    `mark`, CRLF read as LF; None with none. Newest by `_comment_order()`."""
    found = None
    for c in sorted(issue["comments"], key=_comment_order):
        first, _, rest = _plain(c.get("body")).partition("\n")
        if first.strip() == mark and c.get("association") in TRUSTED:
            found = rest
    return found


def _post_once(
    home: Path, key: str, number: int, body: str, listed, newest
) -> tuple[str | None, str | None]:
    """Post `body` on issue `number` once under `key` in the send record: (its URL or None, why
    not). One recorded before, `sending` or `done`, is skipped only when the issue's newest
    member comment under its mark is this one: `listed()` says so from the listing its caller
    read, or else `newest(issue)` from the issue read directly. So text set back to an earlier
    value is posted again (737), a stopped post that landed is found (610), and an older one is
    never taken for it (621); an issue that can't be read fails it."""
    held = sends(home).get(key) or {}
    if held.get("state") in ("done", "sending"):
        shown = listed()
        if not shown:
            issue, why = _tracker(home).issue(number)
            if issue is None:
                return None, (f"#{number} couldn't be read to see whether a post recorded as "
                              f"sent there landed: {why}")  # fmt: skip
            shown = newest(issue)
        if shown:
            _record(home, key, state="done")
            return held.get("url"), None
    _record(home, key, state="sending")
    comment, url, why = _tracker(home).post(number, body)
    if why:
        return None, why
    _record(home, key, state="done", number=number, comment=comment, url=url)
    _touched(home, number)
    return url, None


def post_verdict(home: Path, number: int, verdict: str, ref: str, why: str):
    """Record triage's verdict on issue `number` as its comment, once: (its URL, why not)."""
    home = sdlc.main_root(home)
    body = verdict_comment(verdict, ref, why)
    # The newest verdict is this one, never merely an older one there (621), its why compared
    # by words, as `verdicts()` keeps spaces inside a line.
    words = lambda said: " ".join(said.split())  # noqa: E731
    this = (verdict, ref, words(why))
    same = lambda v: bool(v) and (v["verdict"], v["ref"], words(v["why"])) == this  # noqa: E731
    try:
        return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body,
                          lambda: same(verdicts(home).get(number)),
                          lambda issue: same(_verdict_of(issue)))  # fmt: skip
    except OSError as e:
        return None, str(e)


def verdicts(home: Path) -> dict[int, dict]:
    """Each issue's newest verdict comment by a member (`verdict_comment()`), by number: its
    `verdict`, the `ref` it rests on and the `why` it gives. {} when GitHub can't answer, as the
    trailers' reading is {} with no base branch."""
    try:
        found, _ = _tracker(sdlc.main_root(home)).verdict_comments()
    except OSError:
        return {}
    return {h["number"]: v for h in found or [] if (v := _verdict_of(h))}


def _verdict_of(issue: dict) -> dict | None:
    """Issue `issue`'s newest verdict comment by a member, as `verdicts()` gives it; None."""
    out = None
    ordered = sorted(issue["comments"], key=lambda c: (c.get("created") or "", c.get("id") or 0))
    for c in ordered:
        lines = (c.get("body") or "").replace("\r\n", "\n").split("\n")
        if lines[0].strip() != VERDICT_MARK or c.get("association") not in TRUSTED:
            continue
        m = VERDICT_RE.match(lines[1] if len(lines) > 1 else "")
        if m:
            why = " ".join(line.strip() for line in lines[2:] if line.strip())
            out = {"verdict": m.group(1), "ref": m.group(2), "why": why}
    return out


# ------------------------------------------------------------ history (590)

# The why line of a retirement a person made, `→ retired: <word>`; close's own `→ retired: retired`
# and `→ taken in #N` are a shipped entry's, as close's removal on a file register is no `Retire`.
RETIRED_WHY_RE = re.compile(r"^→ retired: (\S+)\s*$")


def _later(at: str, since: str | None) -> bool:
    """Whether time `at` is at `since` or after it: by their instants, or as text when either
    won't parse."""
    if since is None:
        return True
    a, b = _at(at), _at(since)
    return a >= b if a is not None and b is not None else at >= since


def history(home: Path, since: str | None) -> dict:
    """The register's history on GitHub since `since` (`history_of()`), from one read of every
    issue comment updated since (the tracker's `register_history()`); raises `OSError` naming why
    when GitHub can't answer, never an empty history. Asks GitHub every call, writes nothing."""
    found, why = _tracker(sdlc.main_root(home)).register_history(since)
    if found is None:
        raise OSError(f"GitHub couldn't be read: {why}")
    return history_of(found, since)


def history_of(comments: list[dict], since: str | None = None) -> dict:
    """What `comments` (the tracker's `register_history()`'s) say of the register, read from a
    member's marks alone, a marker on the first line, as `view()` reads them:

    - `filed`: each id whose earliest entry, retired or moved comment was made at `since` or
      after, with its `kind` and that time (`at`), so a nit moved between theme issues is filed
      once and an entry edited in the window isn't filed in it;
    - `retired`: each retirement a person made (`RETIRED_WHY_RE`, a word `RETIRE_REASONS` gives
      the entry's kind), with its `id`, `kind`, `reason`, the time of the edit that marked it
      (`at`), and the `reported` date and `severity` a `Sdlc-Retired:` line would carry;
    - `verdicts`: each verdict comment's `verdict` and the time it was made (`at`);
    - `texts` and `entries`: each id's title and prose (as `_bug_texts_at()` gives them) and
      its entry as `parse_entries()` reads it, from its newest mark.

    No author's login is kept. Pure."""
    first: dict[str, tuple[str, str]] = {}
    newest: dict[str, str] = {}
    retired: dict[str, dict] = {}
    out: dict = {"filed": {}, "retired": [], "verdicts": [], "texts": {}, "entries": {}}
    ordered = sorted(comments, key=lambda c: (c.get("created") or "", c.get("id") or 0))
    for c in ordered:
        if c.get("association") not in TRUSTED:
            continue
        lines = (c.get("body") or "").replace("\r\n", "\n").split("\n")
        if lines[0].strip() == VERDICT_MARK:
            if m := VERDICT_RE.match(lines[1] if len(lines) > 1 else ""):
                out["verdicts"].append({"verdict": m.group(1), "at": c.get("created") or ""})
            continue
        m = MARK_RE.match(lines[0])
        if not m or m.group(1) == "notes":
            continue
        mark, ident = m.group(1), m.group(2)
        why = lines[1] if mark != "entry" and len(lines) > 1 else ""
        text = "\n".join(lines[2:] if mark != "entry" else lines[1:])
        entry = next((e for e in sdlc.parse_entries(text) if e["id"] == ident), None)
        if entry is None:
            continue
        kind, made = sdlc.entry_kind(entry), c.get("created") or ""
        edited = c.get("updated") or made
        if ident not in first or made < first[ident][0]:
            first[ident] = (made, kind)
        if edited >= newest.get(ident, ""):
            newest[ident] = edited
            out["texts"][ident] = "\n".join([entry["title"], *entry["text"]])
            out["entries"][ident] = entry
        word = RETIRED_WHY_RE.match(why) if mark == "retired" else None
        if word and word.group(1) in sdlc.RETIRE_REASONS[kind]:
            severity = (entry["fields"].get("Severity") or "unset").replace(" ", "-")
            retired[ident] = {"id": ident, "kind": kind, "reason": word.group(1), "at": edited,
                              "reported": entry["date"], "severity": severity}  # fmt: skip
    out["filed"] = {
        ident: {"kind": kind, "at": made}
        for ident, (made, kind) in sorted(first.items(), key=lambda kv: _order(kv[0]))
        if _later(made, since)
    }
    out["retired"] = sorted(retired.values(), key=lambda r: (r["at"], _order(r["id"])))
    return out


def retired_ever(home: Path) -> list[dict]:
    """Every entry a member retired on GitHub, whenever (R5's rule, `history_of()`), as `id` and
    `title`, from one listing of the register's holders of any state (`holders(every=True)`):
    what a milestone's grouped seed needs once it has gone (590 R12), which no window bounds.
    Raises `OSError` naming why when GitHub can't answer."""
    found, why = _tracker(sdlc.main_root(home)).holders(
        (*KIND_LABELS.values(), RETIRED_LABEL), every=True
    )
    if found is None:
        raise OSError(f"GitHub couldn't be read: {why}")
    seen = history_of([c for h in found for c in h["comments"]])
    return [
        {"id": r["id"], "title": (seen["entries"].get(r["id"]) or {}).get("title") or ""}
        for r in seen["retired"]
    ]


def entries_of(home: Path, ids: Collection[str]) -> dict[str, dict]:
    """Each of `ids`' entries, open or retired, as `parse_entries()` reads it from a member's
    newest mark (`history_of()`'s rule), by id: a fixed bug's details, for close's `Sdlc-Fixes:`
    and the retrospective (771). From the open holders `REGISTER_CACHE` holds when it holds every
    one and GitHub answered within `REGISTER_EVERY` seconds, as a close's own register step leaves
    it, else from one listing of the holders of any state. An id GitHub holds no entry for is left
    out. Raises `OSError` naming why when GitHub can't answer. Writes nothing but the cache's own
    reading."""
    home = sdlc.main_root(home)
    wanted = set(ids)
    if not wanted:
        return {}
    kept = cached(home)
    checked = _at(kept.get("checked"))
    young = checked is not None and 0 <= _now() - checked < REGISTER_EVERY
    if isinstance(kept.get("holders"), list) and young:
        seen = history_of([c for h in kept["holders"] for c in h["comments"]])["entries"]
        if wanted <= set(seen):
            return {i: seen[i] for i in wanted}
    found, why = _tracker(home).holders((*KIND_LABELS.values(), RETIRED_LABEL), every=True)
    if found is None:
        raise OSError(f"GitHub couldn't be read: {why}")
    seen = history_of([c for h in found for c in h["comments"]])["entries"]
    return {i: seen[i] for i in wanted if i in seen}


def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:
    """Post seed `ident`'s design notes as a comment on its holder, once (R8's record): (its URL
    or None, why not)."""
    home = sdlc.main_root(home)
    try:
        seen = view(fresh(home), adopting(home))
        number = (seen["entries"].get(ident) or {}).get("issue")
        if number is None:
            return None, f"{ident} isn't on GitHub, so its notes have nowhere to go"
        mark = _mark("notes", ident)

        def shows(issue: dict) -> bool:
            said = _newest(issue, mark)
            return said is not None and said.strip() == text.strip()

        return _post_once(home, f"notes:{ident}:{_digest(text)}", number, f"{mark}\n{text}",
                          lambda: shows(seen["issues"][number]), shows)  # fmt: skip
    except OSError as e:
        return None, str(e)
