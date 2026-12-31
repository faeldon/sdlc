"""pr_reading — what GitHub says of each proposed change's pull request now, and which others are
open into the base branch, for `status`, the board and `intake`.

Read through the tracker's optional `proposal()` and `open_proposals()`, never by core calling a
service, and only where `[git] land` is `"pr"` (`reader()`). A proposed change is a shipped one here
whose entry in close's record, `sdlc.PROPOSALS`, names its pull request. That record stays close's:
nothing here writes it, and `closing.py`, like `land_change.py`, never reads a reading made here,
only its own. The listing is one more reading, under the key `LISTING`, of the newest `PR_LIMIT`
open into the base, a fork's among them; which of them are a teammate's change, and what is said
of each, is `sdlc.remote_proposals()`'s, and which no change owns `sdlc.unowned_proposals()`'s
(784), the listing's second use, which `status` and the board show and `intake` counts.

Each reading is kept in `sdlc-pull-requests.json` in the git common dir (`PR_CACHE`), state like the
CI cache, never in a tree: per change, the pull request's `number`, the `pushed` head the record
knows, when it was `checked`, and the `reading`; and for the listing, the `base` it is of, with the
same two. It serves for `PR_EVERY` seconds of the same
number and head, so a new push is read at once and nothing else is asked for sooner (`newest()`,
`due()`). A reading that failed is kept as one, `unknown` with a one-line why, so a tracker that
raises, hangs or can't run here is asked no more often than one that answers. One dated ahead of
now is no reading at all: kept, it would always look the newest. All the reads of one `refresh()`
share `PR_TIMEOUT` seconds, the least recently read first, the listing after a change as old; what
it didn't reach stays due, `UNREAD`.
One older than close's own last reading isn't shown (`shown()`).

`status` reads, writes the cache and shows (`for_status()`); `intake` reads the listing alone the
same way, keeping each change's reading that close's record still names. The board writes
nothing: it holds its own readings in memory, takes the newer of the two, and refreshes in a thread
of its own
(`board.pull_readings()`), so with both in use GitHub is asked at most twice an interval, once by
each. Two `status` runs at once can lose one reading, which costs one more call.

`sdlc.py` loads this file by path, as it loads `ci_reading.py`, and binds `sdlc` here to a live view
of its own names right after: every name this code shares with the rest of the script (`tracker`,
`proposals`, `git_common_dir`, `_replace_json`, `_checked_now`) is read as `sdlc.<name>` when it
runs, so a test's stand-in on the loaded `sdlc` module reaches it. `sdlc` is unbound while this file
loads, so nothing evaluated at load may read it. The words said of a reading are `sdlc.py`'s
(`proposal_said()`, `proposal_facts()`).

The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives here
when it is one of this job's named entries, or when only code here calls it; anything `sdlc.py`
(or another module bound to it) also calls stays there.
"""

from __future__ import annotations

import json
import time
from collections.abc import Iterable
from contextlib import suppress
from datetime import UTC, datetime
from pathlib import Path

sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


# Each proposed change's pull request as GitHub has it: a write with no WAIT, state like the main
# lock, in the git common dir, dirtying no checkout.
PR_CACHE = "sdlc-pull-requests.json"
PR_EVERY = 300  # seconds a reading serves
PR_TIMEOUT = 10  # seconds all the reads of one refresh share
PR_LIMIT = 100  # how many open pull requests the listing asks for, the newest first
LISTING = "listing"  # its key among the readings: a change's name starts with a digit
PR_STATES = ("open", "merged", "closed")  # a pull request's, when it could be read
WHY_MAX = 160  # characters of the tracker's own words a line carries
UNREAD = {"state": "unread"}


def reader(home: Path, cfg: dict):
    """The tracker whose `proposal()` reads a pull request, or None where nothing is read: the base
    branch lands locally, or there is no tracker, or it has none."""
    if cfg["git"]["land"] != "pr":
        return None
    found = sdlc.tracker(home, cfg)
    return found if hasattr(found, "proposal") else None


def asked(home: Path, cfg: dict, found, names: Iterable[str]) -> dict[str, dict]:
    """What there is to read, by key: for each shipped change in `names` whose pull request has a
    number, the `number`, `pushed` head and `seen` of its entry in the record; then, where the
    tracker `found` lists them, the listing's `base`."""
    entries = sdlc.proposals(home)
    out = {
        n: {k: entries[n].get(k) for k in ("number", "pushed", "seen")}
        for n in names
        if (entries.get(n) or {}).get("number") is not None
    }
    if cfg["git"]["base"] and hasattr(found, "open_proposals"):
        out[LISTING] = {"base": cfg["git"]["base"]}
    return out


def load(home: Path) -> dict[str, dict]:
    """The cached readings by key; {} with none, or a file that won't read."""
    where = sdlc.git_common_dir(home)
    try:
        data = json.loads((where / PR_CACHE).read_text(encoding="utf-8")) if where else {}
        found = {**data["changes"], LISTING: data.get(LISTING)}
        return {k: v for k, v in found.items() if isinstance(v, dict)}
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        return {}


def _at(stamp: object) -> float | None:
    """A stamp as a POSIX time, or None for one that is none."""
    try:
        return datetime.fromisoformat(stamp).timestamp()
    except (TypeError, ValueError):
        return None


def newest(entries: dict[str, dict], *held: dict[str, dict]) -> dict[str, dict]:
    """For each key in `entries`, the newest of the `held` readings of its number and pushed head,
    or its base branch, one dated ahead of now or misshapen left out; no key for one with none."""
    now, out = datetime.now(UTC).timestamp(), {}
    for name, entry in entries.items():
        found = [
            h
            for one in held
            if (h := one.get(name))
            and all(h.get(k) == entry.get(k) for k in ("number", "pushed", "base"))
            and isinstance(h.get("reading"), dict)
            and (at := _at(h.get("checked"))) is not None
            and at <= now
        ]
        if found:
            out[name] = max(found, key=lambda h: _at(h["checked"]))
    return out


def due(entries: dict[str, dict], held: dict[str, dict]) -> list[str]:
    """The keys to ask about, the least recently read first, in `entries`' order where two are
    alike: each with no usable reading in `held`, or one `PR_EVERY` seconds old."""
    usable = newest(entries, held)
    now = datetime.now(UTC).timestamp()
    at = {name: _at(usable[name]["checked"]) if name in usable else 0 for name in entries}
    return sorted((n for n in entries if now - at[n] >= PR_EVERY), key=at.get)


def _unknown(why: object) -> dict:
    """A reading that couldn't be made, with why on one cut line."""
    said = " ".join(str(why).split())
    return {"state": "unknown", "why": said if len(said) <= WHY_MAX else said[:WHY_MAX] + "…"}


def _ask(found, entry: dict, timeout: float) -> dict:
    """The tracker's reading of one pull request, or its listing of the open ones, `{open, more}`,
    whatever happens in it."""
    listing = "base" in entry
    call = "open_proposals" if listing else "proposal"
    try:
        if listing:
            got = found.open_proposals(entry["base"], PR_LIMIT, timeout)
        else:
            got = found.proposal(entry["number"], timeout=timeout)
    except Exception as e:  # a tracker's bug is an unknown reading, never a crash in status
        return _unknown(f"the tracker's {call}() raised {type(e).__name__}: {e}")
    got = got if isinstance(got, dict) else {}
    if listing and isinstance(got.get("open"), list) and not got.get("why"):
        return {"open": got["open"], "more": bool(got.get("more"))}
    if not listing and got.get("state") in PR_STATES:
        return got
    return _unknown(got.get("why") or f"the tracker's {call}() gave no reading")


def refresh(found, entries: dict[str, dict], held: dict[str, dict]) -> dict[str, dict]:
    """`held` with what is due read again through the tracker `found`, within `PR_TIMEOUT` seconds
    in all. None is started with under a tenth of that left, which would only time out and be kept
    as a failure. Reads the network; writes nothing."""
    out, waiting = newest(entries, held), due(entries, held)
    if not waiting:
        return out
    ends = time.monotonic() + PR_TIMEOUT
    try:
        away = found.unavailable()
    except Exception as e:
        away = f"the tracker's unavailable() raised {type(e).__name__}: {e}"
    for name in waiting:
        left = ends - time.monotonic()
        if left < PR_TIMEOUT / 10:
            break
        entry = entries[name]
        reading = _unknown(away) if away else _ask(found, entry, left)
        of = {k: entry[k] for k in ("number", "pushed", "base") if k in entry}
        out[name] = {**of, "checked": sdlc._checked_now(), "reading": reading}
    return out


def shown(entry: dict, held: dict | None) -> dict | None:
    """The reading to say of one of `asked()`'s, given its `entry` and what is `held` of it:
    `UNREAD` with none, and None, close's own words, when close read the pull request since."""
    if held is None:
        return UNREAD
    closes = _at((entry.get("seen") or {}).get("at"))
    return None if closes is not None and _at(held["checked"]) < closes else held["reading"]


def for_status(home: Path, cfg: dict, names: Iterable[str]) -> dict[str, dict | None]:
    """What `status` says of each change in `names` that is proposed, and the listing under
    `LISTING`: read again where it is due, kept in `PR_CACHE`, and `UNREAD` where the time ran out
    before it. {} where nothing is read."""
    found = reader(home, cfg)
    entries = asked(home, cfg, found, names) if found else {}
    if not entries:
        return {}
    was = load(home)
    held = refresh(found, entries, was)
    # A reading of a change not asked about this time, `intake`'s (784), is kept while close's
    # record still names it, so the next `status` finds it.
    record = sdlc.proposals(home)
    held = {**{n: h for n, h in was.items() if n not in entries and n in record}, **held}
    if held != was:
        with suppress(OSError):
            where = sdlc.git_common_dir(home)
            changes = {n: h for n, h in held.items() if n != LISTING}
            kept = {"changes": changes, LISTING: held.get(LISTING)}
            sdlc._replace_json(where, where / PR_CACHE, kept)
    left = due(entries, held)
    return {n: shown(e, None if n in left else held.get(n)) for n, e in entries.items()}
