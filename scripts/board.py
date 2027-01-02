"""board — the dashboard of every open change, served on localhost by `sdlc.py board`.

`sdlc.py` loads this file by path, only when `board` runs, and binds `sdlc` to a live view of its
own globals, as it does `retro.py`: every reader the board shares with `status` (`change_dirs`,
`load_change`, `open_items`, …) is called as `sdlc.<name>`, so a test's stand-in reaches it.

The page (`board.html`, beside this file) polls `/state.json`, which is rebuilt from the change
folders on every request, so the board and the folders can't disagree. A change the factory ran
on (its folder holds `runs/`) adds its rounds, decisions and cost, read from the files the run
left through `sdlc.run_records` (`scripts/run_records.py`, the core's one reader of them,
its copies of `factory.py`'s parsing pinned by a test): the core never imports or runs the
factory. A run the factory stopped (`runs/stopped.md`, at `stage: build`) needs the person, with
the record's problems and its way on, read by `run_records.read_stop()` as `status` reads
it, but for a `mend` stop its supervisor is mending (`run_records.mending()`,
`sdlc.mend_running()`), which stays Building, its track at the mended role's step. Its card's step
track is the step the
supervisor's last reading named (`runs/step.md`, a pause after a mend at the mended role's step),
timed against the median of that step in closed
factory runs, read from history once per base-branch tip and kept in memory; while a builder acts
on the person's answer (a `decided` or `direct` session whose busy lock is held,
`sdlc.answer_running()`, 638), the builder's step instead, running, untimed. A first spec draft
records no step: a card at `plan` or `design` whose spec is still a scaffold shows a `spec` step,
running while its newest spec-writer session hasn't returned, else waiting on the person once its
draft is in (`_spec_progress()`, 319). A change landing (at
`test` or `shipped` with a `runs/land-step.md`) shows the landing's track instead, from the step
its last landing command recorded, a stop with its problems, and its `land_clock`, how long the
landing has taken (`_land_clock()`, 849); a train card that isn't stopped says
it runs unattended only while another process holds the train's run lock
(`run_records.TRAIN_RUN_LOCK`, in the git common dir, the name `train.py` locks,
tried by `sdlc.train_run_held()`), opened read-only and never created, and tried only while such
a card exists, so `land-step.md` alone never claims a live loop; with the lock free, the card is
under Needs you, its loop not running (401), as `status` reads it. Nothing
here writes: four GET routes, every other method refused, `/file` serves only a file inside an
open change's own folder, and `/autopilot` only the current autopilot run's `escalations.md` or
`summary.md`, for a run id that is a stamp. A change `/sdlc:ship` works on carries `shipping`,
its marker's step (`sdlc.shipping_of()`), which keeps it under Landing until ship asks its
question. While `/sdlc-factory:autopilot` has run, `autopilot` is its band (`autopilot_band()`):
its state and run lock in the git common dir, read through `sdlc.run_records`'s copies,
opened read-only, never created, and the lock tried only when the state exists. `gate_queue` is
the gates waiting for a slot, in the order a freed slot goes to them, as `status` lists them
(`sdlc.gate_queue()`): each ticket lock opened read-only, and no ticket made or removed (309).
`register` is the register as `status` ranks it, one `sdlc.next_up()` call reshaped and never
ranked again (`register()`), and `seed_drafts` each seed group `/sdlc-factory:build <register id>`
is drafting before any change exists, read from its folder under `.sdlc/reports/seeds/` by
`run_records.seed_drafts()`, by the register's standing that same `next_up()` call read (846),
so a draft whose seeds have all left the register shows no card and one whose read failed keeps
every card: a card the page puts in Designing, never a change (so never given to `column()` or
`needs_of()`), and never a file `/file` serves. `instructions` is the person's
open instructions about the queue, as `status` lists them (`sdlc.instructions()`, 434), ranked
first, each with its `rank` and `check` (485) and `name` (494) and `clarified_from` (497), the
first of which the page shows in a panel above the Machine strip and the second it doesn't: the
supervisor ledger read, never locked or written.
A proposed change's card says what GitHub says of its pull request now (`pull_readings()`, 536):
the newer of `status`'s cache, read and never written, and this process's own memory, which one
background thread refreshes at most once in `pr_reading.PR_EVERY`, through the tracker, so no poll
waits for the network. It is the one call the board makes, and a reload of this file starts that
memory again. `remote_changes` is each teammate's change open there with no folder here, from the
same reading's listing (`sdlc.remote_proposals()`), and `remote_note` why some may be missing: a
card in a section of its own under the flow, never a change. `unowned` is the open pull requests
no change owns, from the same listing, `{listed, quiet}` as `status` lists them
(`sdlc.unowned_proposals()`, 784): each listed one a card in a section of its own after that one,
never a change, so never given to `column()` or `needs_of()`.
`deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448,
488): the deploy record read, never written, and each deploy's lock tried read-only, never made;
each a card, never a change, the page puts in Landing while its close runs it and in the attention
band otherwise.
`/state.json` names its repo by `repo_id`, a hash of the main checkout's path, never the path, so
a second `board` on a taken port calls the board there its own only when the ids match; another
repo's, or one too old to say, is a refusal.

A running board serves this file and `sdlc.py` as they are on disk: each request compares the
mtimes of the scripts beside it, and a change loads a fresh `sdlc.py` by path and the `board.py`
its own `_load_board()` binds to it (`_Live`), routing with that pair's `route()`, so the board
never runs on names its `sdlc.py` lacks. A pair that won't load (half written, broken, or needing
what the running interpreter lacks) keeps the pair the board had, whole, and `/state.json`'s
`reload_error` says so, and to restart the board. The handler that checks the Host header and
sends is the first one's, so `route(root, path, notice)` is the contract between a running server
and a reloaded module.
"""

from __future__ import annotations

import functools
import hashlib
import importlib.util
import itertools
import json
import os
import re
import statistics
import threading
import urllib.request
from datetime import UTC, date, datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file

SOURCE = Path(__file__)
PAGE = SOURCE.with_name("board.html")
HOST = "127.0.0.1"
# What `/state.json` carries so a second `board` knows the port is already a board's.
MARKER = "sdlc"
CLOSED = ("shipped", "dropped")

# A factory card's step track: the six positions of a round, and where each step the record names
# sits on it (`fix` is the gate, fixing; `parked` the gate, waiting on a host resource; `direct`
# the rework, the builder sent the person's direction (273); a step
# from before the verifier became the arbiter is read as its name now, `run_records.RENAMED`).
# A pause (`run_records.PAUSES`, `factory.py`'s) keeps the position it paused at; `done`, and
# `handback`, the decision in and only the move to `stage: test` owed, are past them all. An
# estimate never fills its bar past `CAP` while the step runs.
TRACK = ("build", "gate", "review", "arbitrate", "rework", "approve")
AT = {
    "build": 0, "gate": 1, "fix": 1, "parked": 1, "review": 2, "arbitrate": 3, "rework": 4,
    "direct": 4, "approve": 5,
}  # fmt: skip
CAP = 0.95
# Where a stop being mended sits on the track (233), by the role mended: a reviewer at `review`,
# the builder at its own build (`_mend_progress()`).
MEND_AT = {"arbiter": "arbitrate", "approver": "approve"}
# A landing's track, from `runs/land-step.md`: its seven positions, and where each step the record
# names sits (`factory.py`'s `LAND_STEPS`, pinned by a test), labelled `acceptance` where the
# record says `checks` or `recheck`, which the landing writes. The acceptance checks and the
# skills' cases run before the commit, at the ship's position, and the checks again after the
# commit (`recheck`) at a position of their own after the gate; an agent resolving a conflict
# sits at the rebase, as does a train stacking the change or a change
# waiting its turn in one, a mend at the review, and the slow gate (`build`, 470) and a patch round
# the train opened (`patch`, 581) at the gate's, each with its own label. A `stop`, and a train's
# `eject`, mark the step it stopped after (an `eject` naming none sits at the gate, where most
# come from).
LAND_TRACK = ("ship", "rebase", "gate", "acceptance", "review", "arbitrate", "close")
LAND_AT = {
    "checks": 0, "cases": 0, "ship": 0, "rebase": 1, "stack": 1, "wait": 1, "resolve": 1,
    "gate": 2, "build": 2, "recheck": 3, "review": 4, "mend": 4, "arbitrate": 5, "close": 6,
    "eject": 2, "patch": 2,
}  # fmt: skip
LAND_LABEL = {
    "build": "slow gate",
    "checks": "acceptance",
    "cases": "cases",
    "resolve": "resolving",
    "mend": "mending",
    "stack": "stacking",
    "wait": "waiting",
    "recheck": "acceptance",
    "patch": "patching",
}
# The steps whose figures come from the review and gate records history already holds, and those
# `runs/land-times.jsonl` times. An open-ended step (a conflict, a mend, a paid case run, a
# turn in a train) has no typical length: its card shows elapsed time and `running`, never a bar.
LAND_TIMED = ("gate", "review", "arbitrate")
LAND_TIMES_STEPS = ("ship", "rebase", "stack", "checks", "build", "recheck", "close")
LAND_OPEN = ("resolve", "mend", "cases", "wait", "patch")
# Typical times come from the newest `WINDOW` closed factory changes, and a step's figure at a tier
# only from `MIN_CHANGES` of them or more. Read once per base-branch tip, kept in memory only.
WINDOW = 20
MIN_CHANGES = 3
# How long an ended autopilot run's band stays up after it ended, saying why and where its
# summary is (245 R14).
AUTOPILOT_ENDED_SHOWN = 24 * 3600
# An autopilot run's id, as `--begin` stamps it: the only one whose report folder is served.
RUN_ID_RE = re.compile(r"^\d{8}T\d{6}Z$")
# The change's notes, whose undone items `sdlc.open_items()` reads: its note in the drawer.
NOTES = "notes.md"
_HISTORY: dict[tuple[str, str], tuple[str, dict]] = {}
_HISTORY_LOCK = threading.Lock()

# What GitHub said of each proposed change, and its listing (536), by main checkout, as
# `pr_reading.newest()` gives it: this process's own, never written. And the main checkouts whose
# reading is under way.
_PULLS: dict[str, dict] = {}
_PULLS_READING: set[str] = set()
_PULLS_LOCK = threading.Lock()

# The issue links' base by the remote's URL, None for one with none (`_issue_base()`), kept because
# the page polls every two seconds and an SSH alias is read by running `ssh`.
_ISSUES: dict[str, str | None] = {}


# ---------------------------------------------------------------- the state


def _copy_only(read):
    """A board reading of the register on GitHub issues as `status` last read it, never from
    GitHub itself (558 R10), and of the base branch, and its `[register] backend`, as they are
    now (833): held for the reading alone, so nothing it sets outlives it."""

    @functools.wraps(read)
    def reading(root: Path) -> dict:
        sdlc._TRUNKS.clear()
        sdlc._BASE_CONFIGS.clear()
        with sdlc.register_github.copy_only():
            return read(root)

    return reading


@_copy_only
def state(root: Path) -> dict:
    """Every open change this checkout can see, as `status` finds them, each a card's worth, and
    each shipped or dropped one still waiting on `/sdlc:close`."""
    home = sdlc.main_root(root)
    cfg = sdlc.load_config(home)[0]
    trunk = cfg["git"]["base"]
    issues = _issue_base(home, cfg)
    now = datetime.now(UTC).timestamp()
    history = typical_times(home, trunk)
    # One `worktree list` for the reading, the same from any checkout (671 R8).
    listed = sdlc._checkouts(home)
    rebasing = sdlc.rebasing_branches(home, listed=listed)
    # Autopilot's run lock tried once a state read, at the first change it opened (435 R10).
    stall = sdlc._stall_reading(home)
    folders = _on_board(root, rebasing, listed)
    pulls = pull_readings(home, cfg, [f.name for f in folders if sdlc._stage(f) == "shipped"])
    # The base branch's `factory.toml`, shown once for the machine's budget and the park
    # deadline, which is read the first time a card asks for it (671 R9); and each checkout's
    # `git status`, read once however many cards it holds (R10). Both this reading's alone.
    factory_text = sdlc._base_factory_text(home, trunk)
    deadline = functools.cache(lambda: sdlc._park_deadline_at(home, trunk, factory_text))
    statuses: dict = {}
    changes = [
        _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing,
               stall=stall, pull=pulls.get(f.name), deadline=deadline, statuses=statuses)
        for f in folders
    ]  # fmt: skip
    _mark_proposed(home, changes)
    _mark_loops(home, changes)
    _mark_waits(changes, now)
    queue = sdlc.gate_queue(home)
    _mark_machine_waits(changes, queue)
    # Teammates' changes (536 R16): never among `changes`, so in no column, count or need.
    listing = pulls.get(sdlc.pr_reading.LISTING)
    remote_changes, remote_note = sdlc.remote_proposals(root, cfg, listing)
    # The register's standing this reading already took (846 R12); none when it failed, so a
    # failed read hides no draft.
    reg = register(root, home, cfg, listed)
    standing = reg.pop("standing", None)
    return {
        "board": MARKER, "repo": home.name, "repo_id": _repo_id(home), "trunk": trunk, "at": now,
        "changes": changes, "autopilot": autopilot_band(home, now),
        "register": reg,
        "seed_drafts": sdlc.run_records.seed_drafts(home, now, standing),
        "gate_queue": queue, "machine": sdlc.machine_use(home, trunk, factory_text),
        # The person's open instructions about the queue (434 R9), as `status` reads them.
        "instructions": sdlc.instructions(home, trunk, _open_names(changes))[0],
        # Each landed change's open deploy (448 R11), as `status` lists them: a card under Needs
        # you, never a change, so it enters neither `column()` nor `needs_of()`.
        "deploys": sdlc.deploys_of(home),
        "remote_changes": remote_changes, "remote_note": remote_note,
        # The open pull requests no change owns (784 R13), from the same listing: never a change.
        "unowned": sdlc.unowned_proposals(
            listing, sdlc.owned_changes(root, remote_changes, listed)
        ),
    }  # fmt: skip


def pull_readings(home: Path, cfg: dict, names: list[str]) -> dict[str, dict | None]:
    """What GitHub says of each proposed change in `names` (536), and its listing of the open ones,
    from what is held now: the newer of `status`'s cache and this board's own memory. It never
    waits: where one is due it starts one background reading, none while another runs, for a later
    poll to show. {} where nothing is read."""
    reading = sdlc.pr_reading
    found = reading.reader(home, cfg)
    entries = reading.asked(home, cfg, found, names) if found else {}
    if not entries:
        return {}
    key = str(home)
    with _PULLS_LOCK:
        held = _PULLS[key] = reading.newest(entries, reading.load(home), _PULLS.get(key, {}))
        if key not in _PULLS_READING and reading.due(entries, held):
            _PULLS_READING.add(key)
            args = (key, found, entries, held)
            threading.Thread(target=_read_pulls, args=args, daemon=True).start()
    return {name: reading.shown(entry, held.get(name)) for name, entry in entries.items()}


def _read_pulls(key: str, found, entries: dict, held: dict) -> None:
    """Read what is due again and keep it in memory: `pull_readings()`'s one thread."""
    got = held
    try:
        got = sdlc.pr_reading.refresh(found, entries, held)
    finally:
        with _PULLS_LOCK:
            _PULLS[key] = {**_PULLS.get(key, {}), **got}
            _PULLS_READING.discard(key)


def _open_names(changes: list[dict]) -> list[str]:
    """The cards' changes still open: every one but a dropped one."""
    return [c["change"] for c in changes if c.get("stage") != "dropped"]


def _mark_machine_waits(changes: list[dict], queue: list[dict]) -> None:
    """Set `machine_wait` on each card whose folder name is a live ticket's `change` (359 R8):
    its first ticket's place in `queue`'s order, counted from 1, its `kind`, the slots it waits to
    take (`weight`, 455 R21), `waited` seconds and `cause`, and which wait it is in `status`'s
    words, `said` (665 R14). A card with no ticket gets none."""
    for place, ticket in enumerate(queue, 1):
        for card in changes:
            if card["change"] == ticket["change"] and "machine_wait" not in card:
                card["machine_wait"] = {
                    "place": place, "kind": ticket["kind"], "weight": ticket["weight"],
                    "waited": ticket["waited"], "cause": ticket["cause"],
                    "said": ticket.get("said"),
                }  # fmt: skip


def _mark_waits(changes: list[dict], now: float) -> None:
    """Set `waits_on` on each card (291): what its `depends_on` names among the cards still open
    (`sdlc.waiting_on()`, the rule `status` reads), and a held card's next step from it. A card
    that waits, by a hold or on its `depends_on`, gets `waited`, the seconds to `now`, and
    `waited_from` (455 R7): a hold from its `SINCE:` (`held`), else from the card's `opened`, its
    intent's stamp (`opened`) or its `created:` date's midnight UTC (`created`); with none, both
    None."""
    alive = [c["change"] for c in changes if c["stage"] != "dropped"]
    for card in changes:
        card["waits_on"] = sdlc.waiting_on(card, alive)
        if card.get("held"):
            card["next"] = next_action(card)
            card["yours"] = yours(card)
        if card["waits_on"] or card.get("held"):
            since, source = _waited_since(card)
            card["waited"] = None if since is None else max(0, round(now - since))
            card["waited_from"] = source if since is not None else None


def _waited_since(card: dict) -> tuple[float | None, str | None]:
    """When a waiting card began to wait, and from what: `_mark_waits()`'s rule."""
    if card.get("held") and card.get("held_since"):
        return _since(card["held_since"]), "held"
    opened = card.get("opened")
    if not opened:
        return None, None
    try:
        return datetime.strptime(opened, sdlc.OPENED_FORMAT).replace(tzinfo=UTC).timestamp(), (
            "opened"
        )
    except ValueError:
        day = date.fromisoformat(opened)
        return datetime(day.year, day.month, day.day, tzinfo=UTC).timestamp(), "created"


def register(root: Path, home: Path, cfg: dict, listed: list | None = None) -> dict:
    """The register as `status` ranks it (287): one `next_up()` call on the changes `status`
    passes it (`analyze()`'s `holding`), reshaped and never re-ranked. `count` is its
    `not_started` (675 R6: every open entry no seed draft and no open change holds, a waiting seed
    included), `groups` its `all`, in order, each nit row given the `ready` group, so the drawer
    lists every open entry, its ready and waiting rows and the `held` ones a change holds, each
    row's `taken_by` saying what holds it, so its Not started filter lists exactly the rows
    `count` counts (661, 675), and `next` its first item whose
    command isn't `held by seed <lead>'s draft` (667: `seed_command()` words that prefix for no
    other row, and a draft's lead stays eligible), or None. `listed` is `sdlc._checkouts()`'s,
    when the reading holds it. `standing` is the register's as `next_up()` read it (846 R12),
    which `state()` takes off for the seed drafts.
    A register that won't read is a `problem`, never a 500."""
    try:
        a = sdlc.analyze(root, listed=sdlc._UNREAD if listed is None else listed)
        found = sdlc.next_up(
            home, cfg, a["holding"], date.fromisoformat(a["today"]),
            sdlc.analyzed_ignores(a, root, home),
        )  # fmt: skip
    except Exception as e:
        return {"problem": f"the register couldn't be read: {e}"}
    # Every nit row is ready, as `status` counts nits under `READY_RULES` (450 R3): copied, so
    # `next_up()`'s own rows are never changed, and in its order.
    groups = [
        {**g, "items": [{**r, "group": "ready"} if r["kind"] == "nit" else {**r}
                        for r in g["items"]]}
        for g in found["all"]
    ]  # fmt: skip
    return {
        "count": found["not_started"],
        "groups": groups,
        "next": next((r for r in found["items"] if not r["command"].startswith("held by ")), None),
        "standing": found["standing"],
    }


def _mark_proposed(home: Path, changes: list[dict]) -> None:
    """Each train card whose change the train names `proposed` (555 R19), from the train's state
    as `status` reads it (`train_members()`), read once and only when a train card exists: its
    track waits `on #<number>` and its next step says so. Nothing is read from GitHub."""
    train = [c for c in changes if c.get("in_train")]
    members = sdlc.run_records.train_members(sdlc._train_text(home)) if train else None
    proposed = {m["change"]: m.get("number") for m in members or [] if m["state"] == "proposed"}
    for card in train:
        if card["change"] not in proposed:
            continue
        card["waiting_on"] = proposed[card["change"]] or "?"
        if card.get("progress"):
            card["progress"]["wait"] = f"waiting on #{card['waiting_on']}"
        card["next"] = next_action(card)


def _mark_loops(home: Path, changes: list[dict]) -> None:
    """Whether a loop runs each train card in flight (`in_train`, `run_records.in_train()`),
    the lock tried only when such a card exists, once a read. Held by a `train --run`: its track
    is `unattended`. Free (401): it is `loop_idle`, and its needs, next step and column are read
    again, under Needs you, since `land-step.md` alone never says a loop is live: a loop that
    died, or a stop it never recorded, leaves it at the step it took last."""
    train = [c for c in changes if c.get("in_train")]
    if not train:
        return
    if train_run_held(home):
        for card in train:
            if card.get("progress"):
                card["progress"]["unattended"] = True
        return
    for card in train:
        card["loop_idle"] = True
        card["needs"] = sdlc.needs_of(card)
        card["answered"] = sdlc.answered(card)
        card["next"] = next_action(card)
        card["column"] = sdlc.column(card)
        card["yours"] = yours(card)


def train_run_held(home: Path) -> bool:
    """Whether another process holds the train's run lock now (`sdlc.train_run_held()`, which
    `status` asks too)."""
    return sdlc.train_run_held(home)


def _common_dir(home: Path) -> Path | None:
    """`home`'s git common dir, None outside git: `sdlc.git_common_dir()`, the one reader (413)."""
    return sdlc.git_common_dir(home)


def _lock_held(home: Path, name: str) -> bool:
    """Whether another process holds the lock `name` in the git common dir now. The file is
    opened read-only, never created; a free lock is taken and let go at once, as `train.py`'s
    `train_running()` tries it. Anything that stops the reading reads as not held: the board
    never claims a loop it can't see."""
    common = _common_dir(home)
    if common is None:
        return False
    try:
        fd = os.open(common / name, os.O_RDONLY)
    except OSError:
        return False
    try:
        if not sdlc._try_lock(fd):
            return True
        _release(fd)
        return False
    except OSError:
        return False
    finally:
        os.close(fd)


def _autopilot_read(home: Path) -> tuple[dict | None, str | None]:
    """Autopilot's state, read-only: `(None, None)` with no state file, `(None, why)` for one
    that won't read, else `(state, None)` (`run_records.autopilot_state()`)."""
    records = sdlc.run_records
    common = _common_dir(home)
    if common is None:
        return None, None
    try:
        text = (common / records.AUTOPILOT_STATE).read_text(encoding="utf-8")
    except FileNotFoundError:
        return None, None
    except (OSError, UnicodeDecodeError) as e:
        return None, f"autopilot's state couldn't be read: {e}"
    return records.autopilot_state(text)


def autopilot_band(home: Path, now: float) -> dict | None:
    """What the band at the top of the page shows of an autopilot run (245 R11–R15): None with no
    state, or an ended run past `AUTOPILOT_ENDED_SHOWN`; `{"problem"}` for a state that won't
    read. Only then is the run lock tried, once: held by another process, the run's figures,
    each autopilot's own (`running: true`); free, how the run ended, or that it was
    interrupted, its loop gone with no end written."""
    state, problem = _autopilot_read(home)
    if problem:
        return {"problem": problem}
    if state is None:
        return None
    records = sdlc.run_records
    if _lock_held(home, records.AUTOPILOT_RUN_LOCK):
        # A figure the parser's checks let by is still the band's problem, never the page's.
        try:
            return _autopilot_running(home, state, now)
        except Exception as e:
            return {"problem": f"autopilot's figures couldn't be read ({type(e).__name__}: {e})"}
    if "ended" in state:
        end = state["ended"]
        if now - _since(end["at"]) >= AUTOPILOT_ENDED_SHOWN:
            return None
        summary = records.REPORTS / "autopilot" / state["id"] / "summary.md"
        return {"running": False, "ended": {"at": end["at"], "reason": end.get("reason")},
                "summary": summary.as_posix()}  # fmt: skip
    return {"running": False, "interrupted": True}


def _autopilot_running(home: Path, state: dict, now: float) -> dict:
    """A live run's figures: its time against `bounds.hours`, its cost against `bounds.usd` (the
    run's own sessions and each change it opened, as `run_usd()` sums them: a change's folder,
    never below the figure its entry kept, 729), its two budgets, the wave under way, what it
    opened, built, landed and parked, and the calls it made."""
    records = sdlc.run_records

    def usd_of(folder: Path) -> float:
        return (records.cost(folder) or {"usd": 0.0})["usd"] if folder.is_dir() else 0.0

    bounds, changes = state["bounds"], state["changes"]
    used = max(0.0, (now - _since(state["started"])) / 3600)
    limit = bounds.get("hours") if isinstance(bounds.get("hours"), int | float) else None
    usd = usd_of(home / records.REPORTS / "autopilot" / state["id"])
    for mine in changes.values():
        tree = Path(mine["worktree"])
        kept = mine.get("usd") if isinstance(mine.get("usd"), int | float) else 0.0
        usd += max(usd_of(tree / sdlc.work_rel(tree) / mine["name"]), kept)
    debt, risk = records.review_debt(state), records.change_risk(state)
    places = [m["place"] for m in changes.values()]
    return {
        "running": True, "id": state["id"], "started": state["started"],
        "hours": {"used": round(used, 2), "limit": limit,
                  "left": round(max(0.0, limit - used), 2) if limit is not None else None},
        "usd": {"spent": round(usd, 4), "limit": bounds.get("usd")},
        "debt": {"spent": debt["spent"], "limit": debt["limit"]},
        "risk": {"spent": risk["spent"], "limit": risk["limit"]},
        "wave": len(state["waves"]),
        "counts": {
            "opened": len(changes),
            "built": sum(p in ("ready", "landed") for p in places),
            "landed": places.count("landed"),
            "parked": sum(m["place"] == "building" and bool(m.get("retry"))
                          for m in changes.values()),
        },
        "calls": len(state["calls"]),
    }  # fmt: skip


def autopilot_file(root: Path, name: str) -> Path | None:
    """The run's `escalations.md` or `summary.md` (`run_records.AUTOPILOT_FILES`) in the main
    checkout's report folder, for the state's own id, only when the id is a run's stamp
    (`RUN_ID_RE`); None for any other name, a missing file or state, or any other id."""
    records = sdlc.run_records
    if name not in records.AUTOPILOT_FILES:
        return None
    home = sdlc.main_root(root)
    state, _ = _autopilot_read(home)
    if state is None or not RUN_ID_RE.match(state["id"]):
        return None
    path = home / records.REPORTS / "autopilot" / state["id"] / f"{name}.md"
    return path if path.is_file() else None


def _release(fd: int) -> None:
    """The factory's `_unlock()`: Windows unlocks the byte; elsewhere the flock is let go here,
    never left to the descriptor's close (317)."""
    if os.name == "nt":
        import msvcrt

        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
        return
    import fcntl

    fcntl.flock(fd, fcntl.LOCK_UN)


def _repo_id(home: Path) -> str:
    """Which repo a board shows, without its path: the first 16 hex digits of the SHA-256 of the
    main checkout's resolved POSIX path, the same from every worktree, which a second `board`
    compares before it calls a port's board its own."""
    return hashlib.sha256(home.resolve().as_posix().encode("utf-8")).hexdigest()[:16]


def _on_board(
    root: Path, rebasing: set[str] | None = None, listed: list | None = None
) -> list[Path]:
    """The folders the board shows: every open change's, and a shipped or dropped one's while its
    worktree stands, which is what `status` lists under Landing, or while a rebase is stopped
    in it (a landing's, on a conflict its agent resolves), when `ready_to_close()` can't see
    its branch. `listed` is `sdlc._checkouts()`'s, read here when not given."""
    listed = sdlc._checkouts(root) if listed is None else listed
    closing = {r["branch"] for r in sdlc.ready_to_close(root, listed)}
    closing |= sdlc.rebasing_branches(root, listed=listed) if rebasing is None else rebasing
    folders = sdlc.change_dirs(root, listed)
    return [f for f in folders if sdlc._stage(f) not in CLOSED or f.name in closing]


def _issue_base(home: Path, cfg: dict) -> str | None:
    """`https://github.com/<owner>/<repo>/issues/` when changes take their GitHub issue's number,
    read from the remote's URL by the tracker, which knows an SSH alias of GitHub's (547): nothing
    records an issue's link, and no call to the network is made for one. A URL is asked about once,
    so a changed `~/.ssh/config` shows once the board restarts."""
    try:
        if sdlc.ids_mode(home, cfg) != "github":
            return None
    except Exception:
        return None
    url = sdlc._git(home, "remote", "get-url", cfg["release"]["remote"] or "origin") or ""
    if url not in _ISSUES:
        found = sdlc.tracker(home, cfg)
        _ISSUES[url] = found.issues_url(url) if hasattr(found, "issues_url") else None
    return _ISSUES[url]


def _entry(
    root: Path,
    home: Path,
    folder: Path,
    trunk: str | None,
    issues: str | None,
    now: float,
    history: dict | None = None,
    rebasing: bool = False,
    stall=None,
    pull: dict | None = None,
    deadline=None,
    statuses: dict | None = None,
) -> dict:
    """One change's card. A file that can't be read is a `problems` line, never a crash. `stall`
    is the state read's `sdlc._stall_reading()`, one of its own when none is given; `pull` what
    GitHub says of its pull request, `pull_readings()`'s; `deadline` the reading's park deadline,
    asked only of a card that needs it, and `statuses` its checkouts' `git status`
    (`sdlc.last_touched()`), each read here when not given."""
    problems: list[str] = []

    def read(what: str, fn, default):
        try:
            return fn()
        except Exception as e:
            problems.append(f"{what} couldn't be read: {e}")
            return default

    rec = read("intent.md", lambda: sdlc.load_change(folder, root), None) or {
        "id": folder.name.split("-", 1)[0], "slug": folder.name.split("-", 1)[1], "tier": None,
        "stage": None, "title": "", "artifacts": [], "open_questions": 0, "depends_on": [],
        "serves": None, "dir": str(folder), "errors": [],
    }  # fmt: skip
    problems += rec["errors"]
    name = f"{rec['id']}-{rec['slug']}"
    findings = read("findings.md", lambda: sdlc.findings_entries(folder), {"entries": []})
    problems += findings.get("problems", [])
    counts: dict[str, int] = {}
    for f in findings.get("entries", []):
        counts[f["disposition"]] = counts.get(f["disposition"], 0) + 1
    touched = read("its history", lambda: sdlc.last_touched(root, rec, trunk, statuses), None)
    # A factory build's plan left the template is no file of its card (597).
    shown = read("its artifacts", lambda: sdlc.shown_artifacts(folder, rec["artifacts"]),
                 (rec["artifacts"], []))  # fmt: skip
    entry = {
        "change": name, "id": rec["id"], "slug": rec["slug"], "title": rec["title"],
        "tier": rec["tier"], "stage": rec["stage"], "serves": rec["serves"],
        "depends_on": [f"{d:03d}" for d in rec["depends_on"]],
        "artifacts": shown[0],
        "unfilled": shown[1],
        "open_questions": rec["open_questions"],
        "undone": [i["text"] for i in read("notes.md", lambda: sdlc.open_items(folder), [])],
        "findings": counts,
        "checks": len(read("checks.md", lambda: sdlc.acceptance(folder), {"checks": []})["checks"]),
        "behind": read("the base branch", lambda: sdlc.behind_trunk(home, name, trunk), None),
        "touched_ago": None if touched is None else round(now - touched),
        "issue": f"{issues}{int(rec['id'])}" if issues else None,
        "files": read("the folder", lambda: _files(folder), []),
        "mode": sdlc.run_mode(folder),
        "rebasing": rebasing,
        # Opened with no person's yes (216): the page marks autopilot's.
        "opened_by": rec.get("opened_by"),
    }  # fmt: skip
    # A shipped change a stopped train put back (487), as `status` reads it: landed again through
    # the factory, never closed by hand.
    entry["put_back"] = rec["stage"] == "shipped" and read(
        "its branch", lambda: sdlc.put_back(home, name, trunk), False
    )
    # What it waits on through a pull request (527), as `status` says it, from close's record and
    # what GitHub says now (536): words alone, so no reading moves a card.
    entry["proposal"] = read(
        "its proposal",
        lambda: sdlc.proposal_said(name, sdlc.proposals(home).get(name), entry["behind"], pull)
        if rec["stage"] == "shipped" else None,
        None,
    )  # fmt: skip
    # When it was opened (455 R9), for its foot and its wait.
    entry["opened"], opened = read("intent.md", lambda: _opened(folder, rec), (None, None))
    entry["opened_ago"] = None if opened is None else round(now - opened)
    # Quiet as `status` calls it (455 R17): touched longer ago than `QUIET_HOURS`, or never.
    entry["quiet_ago"] = (
        True if touched is None
        else entry["touched_ago"] if entry["touched_ago"] > sdlc.QUIET_HOURS * 3600 else None
    )  # fmt: skip
    # Its size at a glance (455 R15): tier, requirements, review depth and builder model.
    entry["size"] = read("its size", lambda: _size(folder, rec, entry["mode"] == "factory"),
                         {"tier": rec["tier"], "requirements": None, "depth": None,
                          "model": None, "effort": None})  # fmt: skip
    if entry["mode"] == "manual" or rec["stage"] == "test":
        # The record a gate run by hand left (`sdlc.py gate`); a factory run's gate is its own
        # while it builds, and at `test` the hand gate clears the approver's `gate` reasons.
        entry["gate"] = read(
            sdlc.run_records.HAND_GATE.as_posix(),
            lambda: sdlc.hand_gate(folder, home, trunk),
            None,
        )
        problems += (entry["gate"] or {}).get("problems", [])
    # The records ledger vouches for the note of replies that couldn't run (421), and for each
    # gate record a file's note reads (450 R2).
    where = sdlc._ledger_dir(home)
    ledger = where / sdlc.run_records.RECORDS_LEDGER if where else None
    if entry["mode"] == "factory":
        entry.update(read(
            "its run's records",
            lambda: sdlc.run_records.card_reading(folder, problems, ledger),
            sdlc.run_records.empty_card_reading(),
        ))  # fmt: skip
        # A stopped run sits at `build`; past it the record is history, and read past.
        entry["stopped"] = (
            read(sdlc.run_records.STOPPED.as_posix(), lambda: _stopped(folder), None)
            if rec["stage"] == "build"
            else None
        )
        # The mend its supervisor started on that stop (233), which keeps it off Needs you.
        entry["mending"] = (
            read(sdlc.run_records.STEP.as_posix(),
                 lambda: sdlc.run_records.mending(folder), None)
            if entry["stopped"]
            else None
        )  # fmt: skip
        # A builder acting on the person's answer now (638), off the step record's pause.
        entry["answering"] = (
            read("its running session", lambda: sdlc.answer_running(home, name), None)
            if rec["stage"] == "build"
            else None
        )
        # A park the run left at `build` (222 R16): its track's gate, and past its deadline, cut
        # by the base branch's `[park] deadline` as `verdicts` cuts it (229), a need.
        entry["parked"] = (
            read(sdlc.run_records.PARKED.as_posix(),
                 lambda: sdlc.run_records.park(
                     folder, deadline() if deadline else sdlc._park_deadline_at(home, trunk)
                 ),
                 None)
            if rec["stage"] == "build"
            else None
        )  # fmt: skip
        entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        entry["progress"] = read(
            sdlc.run_records.STEP.as_posix(),
            lambda: _gate_as_recorded(
                _progress(entry, folder, problems, history, now), folder, ledger
            ),
            None,
        )
        if entry["progress"] and entry["progress"]["kind"] == "build":
            entry["progress"]["plan"] = read(
                "plan.md", lambda: _plan_hint(entry, folder, home, trunk), None
            )
        # A patch round under way (516 R14), beside `progress`, never in it: `land_stop`,
        # `column()` and `status` read what they read before.
        entry["patching"] = _patching(entry)
    # The run's clock (450 R1): a factory run's start and end, counted to the state's clock
    # while it runs; a change built by hand has no run to time.
    span = (
        read("its run's times", lambda: sdlc.run_records.run_span(
            folder, rec["stage"], bool(entry.get("decision"))), None)
        if entry["mode"] == "factory"
        else None
    )  # fmt: skip
    entry["run"] = (
        {**span, "elapsed": max(0, round((span["ended"] or now) - span["started"]))}
        if span
        else None
    )
    # The landing's own clock (849 R10), beside the run's, only on a landing's track.
    entry["land_clock"] = (
        read("its landing's times", lambda: _land_clock(folder, now), None)
        if (entry.get("progress") or {}).get("kind") == "land"
        else None
    )
    # Each file's note for the drawer (450 R2): the run's records by the module's parsers, and
    # `notes.md` and `findings.md` from what this card already read.
    entry["file_notes"] = read(
        "its files' notes", lambda: _file_notes(entry, folder, ledger, counts), {}
    )
    # A ship by hand under way (245), from its marker, as `status` reads it.
    entry["shipping"] = read(
        "its ship marker", lambda: sdlc.shipping_of(home, name, rec["stage"], now), None
    )
    # A landing in flight, as `status` reads it (`run_records.landing()`); its problem is the
    # track's own, already added where the track was read.
    entry["in_flight"] = sdlc.run_records.landing(folder, rec["stage"])[0]
    # And whether it has a place in a train, whose run lock `_mark_loops()` tries (401).
    entry["in_train"] = entry["in_flight"] and sdlc.run_records.in_train(folder, rec["stage"])
    entry["seen"] = read("its progress", lambda: sdlc.seen_stage(entry, folder, home, trunk), None)
    # A landing that stopped, as `run_records.read_land_stop()` reads it for `status`: from
    # the track already read, so the card and its column come from one reading of the record.
    landing = entry.get("progress") or {}
    entry["land_stop"] = (
        {"after": landing["after"], "problems": landing["problems"],
         "patched": landing.get("patched")}
        if landing.get("kind") == "land" and landing.get("stopped")
        else None
    )  # fmt: skip
    # Whether a put-back change's newest done round is in its landing commit (846 R3).
    entry["patch_amended"] = _patch_amended(entry, folder, ledger)
    # A hold (291) at `plan` or `design`: what it waits on is set once every card is read.
    entry["held"] = (
        read(sdlc.run_records.HELD.as_posix(),
             lambda: sdlc.run_records.held(folder), None)
        if rec["stage"] in ("plan", "design")
        else None
    )  # fmt: skip
    # When the hold was made (455 R7), for how long it has waited.
    entry["held_since"] = sdlc.run_records.held_since(folder) if entry["held"] else None
    # A run upgraded to Tier 2 (401): at `plan`, its factory run drafts the spec, never a hand.
    entry["upgraded"] = rec["stage"] == "plan" and sdlc.run_records.upgraded(folder)
    # What an approving hold approves (303), so its next step names the approved run.
    entry["held_approves"] = sdlc.run_records.held_approves(folder) if entry["held"] else None
    entry["problems"] = problems
    entry["spec_filled"] = "spec.md" in entry["artifacts"] and "spec.md" not in entry["unfilled"]
    # A step its supervisor owes, with nothing running on it (435 R11), as `status` reads it.
    if entry["mode"] == "factory":
        entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    fields = read(
        sdlc.run_records.OWED.as_posix(),
        lambda: (stall or sdlc._stall_reading(home))(folder, entry),
        {"owed": None, "live": None, "autopilot_held": False},
    )
    entry.update(fields)
    entry["stalled"] = sdlc.stalled_of(entry)
    # What it needs from the person, by the rules `status` reads too, and whether an escalation
    # is answered: read from its files on every request, never stamped.
    entry["needs"] = sdlc.needs_of(entry)
    entry["answered"] = sdlc.answered(entry)
    entry.update(unbuilt_row(entry))
    entry["next"] = next_action(entry)
    entry["column"] = sdlc.column(entry)
    # Its one row of what it waits on (457), read last, from what is set above.
    entry["yours"] = yours(entry)
    return entry


def _patch_amended(entry: dict, folder: Path, ledger: Path | None) -> bool:
    """Whether a change a train put back has its newest patch round done and amended into its
    landing commit (`run_records.round_amended()`), as `status` reads it; false for any other."""
    patch = entry.get("patch") or {}
    if not entry.get("put_back") or patch.get("state") != "done":
        return False
    return sdlc.run_records.round_amended(folder, patch["round"], ledger)


def _opened(folder: Path, rec: dict) -> tuple[str | None, float | None]:
    """When the change was opened (455 R9), as text and as a timestamp: its intent's `opened:`
    stamp when it parses (`sdlc.opened_at()`), else its `created:` date from its midnight UTC,
    else `(None, None)`."""
    text = (folder / "intent.md").read_text(encoding="utf-8", errors="replace")
    if (at := sdlc.opened_at(text)) is not None:
        return (sdlc.frontmatter_list(text, "opened") or [""])[0], at.timestamp()
    try:
        day = date.fromisoformat(str(rec.get("created") or ""))
    except ValueError:
        return None, None
    return day.isoformat(), datetime(day.year, day.month, day.day, tzinfo=UTC).timestamp()


def _size(folder: Path, rec: dict, factory: bool) -> dict:
    """A card's size (455 R15): its `tier`; `requirements`, a Tier 2's numbered requirements in a
    filled `spec.md` (`metrics.requirements()`) or a Tier 1's top-level `## Outcome` list items;
    and for a factory run the review `depth` its step record names and the builder's `model` and
    `effort` (`run_records.builder_model()`). A part not known yet is None."""
    count = 0
    if rec["tier"] == 2:
        spec = folder / "spec.md"
        if spec.is_file() and not sdlc.is_unfilled(spec):
            count = len(sdlc.metrics.requirements(spec.read_text(encoding="utf-8",
                                                                  errors="replace")))  # fmt: skip
    elif rec["tier"] == 1:
        text = (folder / "intent.md").read_text(encoding="utf-8", errors="replace")
        outcome = sdlc._section(sdlc._body_of(text), "Outcome")
        count = sum(1 for line in outcome.splitlines() if re.match(r"^[-*+]\s+", line))
    depth = None
    model = sdlc.run_records.builder_model(folder) if factory else None
    step = folder / sdlc.run_records.STEP
    if factory and step.is_file():
        found = sdlc.run_records.read_step(step.read_text(encoding="utf-8", errors="replace"))
        depth = found["depth"] if found else None
    return {"tier": rec["tier"], "requirements": count or None, "depth": depth,
            "model": (model or {}).get("model"), "effort": (model or {}).get("effort")}  # fmt: skip


# The card's row for answers the build doesn't follow (456 R6), and its hover, one line an answer.
UNBUILT_ROW = "Answers not built · build it first"


def unbuilt_row(entry: dict) -> dict:
    """`unbuilt_row`, the row's text, and `unbuilt_hover`, `D<n> (<source>): <question>` for each
    answer, at `test` while `unbuilt` (`run_records.unbuilt()`) names any; None and [] else."""
    found = (entry.get("unbuilt") or []) if entry.get("stage") == "test" else []
    return {
        "unbuilt_row": UNBUILT_ROW if found else None,
        "unbuilt_hover": [f"{u['id']} ({u['source']}): {u['question']}" for u in found],
    }


# The three columns whose card waits on the person (457 R1), and so carries the row.
WAITING = ("needs-you", "stalled", "ready")
# An escalation's own needs at `test` (`sdlc.needs_of()`'s words), the open escalation's row.
ESCALATION_NEEDS = ("decide ", "confirm ", "reconsider", "acknowledge ")
ESCALATION_ONLY = ("gate it green", "read the escalation")
# Each state's hover (457 R5): one fixed sentence.
YOURS_WHY = {
    "landing-stopped": "The landing stopped at a step, and waits for you to fix what it names.",
    "fixed": "A patch round opened since its landing stopped is done: only the landing is left.",
    "escalated": "The approver escalated it to you, and it waits on your answer.",
    "unbuilt": "You answered after its build, and those answers aren't built yet.",
    "answered": "The approver escalated it, and you have answered all it asked.",
    "approved": "The approver called it READY with nothing escalated and every answer built.",
    "stalled": "A step its supervisor owes has sat idle with nothing running on it.",
    "ready-by-hand": "Its review is written or its gate is green, so it is yours to ship.",
    "other": "It waits on you for what the row names.",
}
# A stopped landing's hover while a patch round runs on it (516), by the round's number.
PATCHING_WHY = "The landing stopped, and patch round {} is running to fix it: wait for it."


def yours(entry: dict) -> dict | None:
    """The card's one row of what it waits on (457), from fields `_entry()` has already set, so
    the card and the drawer read one answer: None unless its `column` is Needs you, Stalled or
    Ready; else `{state, icon, words, path, why, detail, problems, command}`. The state is the
    first that holds of a stopped landing (while no patch round opened since answers it,
    `sdlc.land_fix()`, 846), a patch round done since it or since a train put it back (`fixed`),
    an open escalation, answers not built, an answered
    escalation, an approved READY, a stall, a Ready built by hand, and any other need, whose words
    are `needs_of()`'s own, its `fix:` ones counted as one; a need a named state's words leave out
    is counted, ` · N more`. While a patch round runs on a stopped landing (`patching`, 516), its
    words and `why` say to wait for the round, never to fix it and land. `path`
    reads a factory run at `test` with a decision and no stopped landing, `detour` off the happy
    path (an ESCALATE, or an answer not built), else `straight`.
    `detail` is every need but the `fix:` ones, each pending decision, each unbuilt answer's line
    and a stall's, which says how long it has sat from the entry's `now` (`sdlc.idle_for()`);
    `problems` the card's own, its stop's and a landing track's; `command` its next
    step, or a stall's own. It reads no file and no clock."""
    column = entry.get("column")
    if column not in WAITING:
        return None
    needs = entry.get("needs") or []
    fixes = [n for n in needs if n.startswith("fix: ")]
    own = [n for n in needs if not n.startswith("fix: ")]
    stall = entry.get("stalled")
    # How long it has sat (501), from the stall's `since` to the entry's own `now`.
    idle = sdlc.idle_for(stall["since"], entry.get("now")) if stall else None
    fix = sdlc.land_fix(entry)
    # A stop a patch round opened since answers is no longer the row's (846 R8).
    stop = entry.get("land_stop") if fix is None else None
    escalation = [
        n for n in own if n.startswith(ESCALATION_NEEDS) or n in ESCALATION_ONLY
    ] if entry.get("stage") == "test" and entry.get("decision") == "ESCALATE" else []  # fmt: skip
    unbuilt = [n for n in own if n.startswith("build answers ")] if entry.get("unbuilt_row") else []
    icon, covered, why = None, [], None
    if stop:
        state, icon = "landing-stopped", "stop"
        words = f"Landing stopped at {stop.get('after') or 'a step'} · "
        if patching := entry.get("patching"):
            words += f"patch round {patching['round']} is fixing it, wait"
            why = PATCHING_WHY.format(patching["round"])
        else:
            words += "fix it, then land again"
        covered = [n for n in own if n.startswith("landing stopped at ")]
    elif column == "ready" and fix and fix["state"] == "done":
        state, words = "fixed", f"Fixed in patch round {fix['round']} · land it"
    elif escalation:
        state, icon, covered = "escalated", "flag", escalation
        ids = [n.removeprefix("decide ") for n in escalation if n.startswith("decide ")]
        parts: list[str] = []
        for n in escalation:
            if not n.startswith("decide "):
                parts.append(n)
            elif ids:
                parts.append(f"answer {', '.join(ids)}")
                ids = []
        words = "Escalated · " + " · ".join(parts)
    elif unbuilt:
        state, icon, words, covered = "unbuilt", "wrench", UNBUILT_ROW, unbuilt
    elif column == "ready" and entry.get("answered"):
        state, icon, words = "answered", "flag-check", "Escalated, answered · land it"
    elif column == "ready" and entry.get("mode") == "factory" and entry.get("decision") == "READY":
        state, icon, words = "approved", "check", "Approved · land it"
    elif column == "stalled" and stall:
        state, words = "stalled", f"Stalled at {stall['step']} for {idle}"
    elif column == "ready" and entry.get("mode") == "manual":
        state, words = "ready-by-hand", "Ready · ship it"
    else:
        state = "other"
        counted = [f"fix its {len(fixes)} problem" + ("s" if len(fixes) != 1 else "")]
        words = " · ".join((counted if fixes else []) + own)
        covered = needs
    if more := len(needs) - len(covered):
        words += f" · {more} more"
    factory_test = entry.get("mode") == "factory" and entry.get("stage") == "test"
    path = None
    if factory_test and entry.get("decision") and not stop:
        detour = entry.get("decision") == "ESCALATE" or bool(entry.get("unbuilt"))
        path = "detour" if detour else "straight"
    detail = [
        *own,
        *(f"{d['id']}: {d['text']}" for d in entry.get("pending") or []),
        *(entry.get("unbuilt_hover") or []),
        *([f"stalled at {stall['step']} for {idle}"] if stall else []),
    ]
    landing = entry.get("progress") or {}
    problems = [
        *(entry.get("problems") or []),
        *((entry.get("stopped") or {}).get("problems") or []),
        *((landing.get("problems") or []) if landing.get("kind") == "land" else []),
    ]
    return {
        "state": state, "icon": icon, "words": words, "path": path,
        "why": why or YOURS_WHY[state],
        "detail": detail, "problems": problems,
        "command": stall["command"] if stall else entry.get("next"),
    }  # fmt: skip


def _plan_named(text: str) -> list[str]:
    """The paths `plan.md`'s `## Files to change` names: each list item's first backtick-quoted
    span, else its first word, less a trailing `:`, `,` or ` (new)`; only one holding a `/` or a
    `.` and no `<`, so a prompt, a line of prose or an item's wrapped line names nothing."""
    named = []
    for line in sdlc._section(sdlc._body_of(text), "Files to change").splitlines():
        item = re.match(r"^(?:[-*+]|\d+[.)])\s+", line)
        if not item:
            continue
        line = line[item.end() :].strip()
        quoted = re.search(r"`([^`]+)`", line)
        token = quoted.group(1) if quoted else (line.split() or [""])[0]
        token = token.strip()
        token = token.removesuffix(" (new)").rstrip(":,").strip()
        if token and ("/" in token or "." in token) and "<" not in token:
            named.append(token)
    return list(dict.fromkeys(named))


def _plan_hint(entry: dict, folder: Path, home: Path, trunk: str | None) -> dict | None:
    """`{"named", "touched"}` for a Tier 2 factory change whose filled `plan.md` names a path:
    how many of those its branch has touched so far (a named directory, by any path under it)."""
    path = folder / "plan.md"
    if entry["tier"] != 2 or not path.is_file() or sdlc.is_unfilled(path):
        return None
    named = _plan_named(path.read_text(encoding="utf-8", errors="replace"))
    if not named:
        return None
    paths = set(sdlc.touched_paths(entry, folder, home, trunk))
    hit = [
        n for n in named if n in paths or n.endswith("/") and any(p.startswith(n) for p in paths)
    ]
    return {"named": len(named), "touched": len(hit)}


def _file_notes(entry: dict, folder: Path, ledger: Path | None, counts: dict) -> dict:
    """The card's `file_notes` (450 R2): `run_records.file_notes()` for the run's records,
    then `notes.md`'s undone items and `findings.md`'s findings by disposition, each only while
    it has any, from the card's own reading."""
    notes = sdlc.run_records.file_notes(folder, entry["files"], ledger)
    if NOTES in entry["files"] and entry["undone"]:
        notes[NOTES] = {"note": f"{len(entry['undone'])} undone", "tone": None}
    if sdlc.FINDINGS in entry["files"] and counts:
        said = ", ".join(f"{n} {k}" for k, n in counts.items())
        notes[sdlc.FINDINGS] = {"note": said, "tone": None}
    return notes


def _files(folder: Path) -> list[str]:
    return sorted(
        p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() and not
        p.is_symlink()
    )  # fmt: skip


def _stopped(folder: Path) -> dict | None:
    """The stop `factory.py verdicts --record` left in `runs/stopped.md`, as `status` reads it:
    `run_records.read_stop()` itself, so the card and `status` can't say two things. None
    without one; a record that won't read is still a stop, whose way on is to read it."""
    return sdlc.run_records.read_stop(folder)


def _since(text: str | None) -> float | None:
    if not text:
        return None
    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp()


def _land_clock(folder: Path, now: float) -> dict | None:
    """How long a landing has taken (849 R10), `{since, elapsed}`: from the earliest `since` in
    `runs/land-times.jsonl` (`run_records.land_sinces()`, the mark close times a landing from),
    else its land-step record's `SINCE:`, to `now`, stops and restarts included. None with
    neither."""
    times = folder / sdlc.run_records.LAND_TIMES
    text = times.read_text(encoding="utf-8", errors="replace") if times.is_file() else ""
    sinces = sdlc.run_records.land_sinces(text)
    if sinces:
        since = min(sinces).strftime(sdlc.run_records.RUN_TIME_FORMAT)
    else:
        step = folder / sdlc.run_records.LAND_STEP
        rec = sdlc.run_records.read_land_step(step.read_text(encoding="utf-8", errors="replace"))
        since = rec["since"] if rec else None
    start = _since(since)
    return None if start is None else {"since": since, "elapsed": max(0, round(now - start))}


def _gate_as_recorded(track: dict | None, folder: Path, ledger: Path | None) -> dict | None:
    """`_progress()`'s `track`, a build's gate step `done` only on the round's own gate record, a
    `PASS` the records `ledger` vouches for (`run_records.gate_of()`), else `todo`, labelled
    `gate –` or `gate FAIL`; past the gate, the step carries that record's `verdict` (None
    without one), from which the page draws the cell an earlier round's row draws (`✓ gate`,
    `✗ gate`, `gate –`, 849 R5), since it has no round record for a round with no review yet."""
    if not track or track["kind"] != "build":
        return track
    rnd = track["round"]
    for step in track["steps"]:
        if step["name"] == "gate" and step["state"] == "done":
            verdict = (
                sdlc.run_records.gate_of(folder, "round", rnd, ledger)
                if rnd else None
            )  # fmt: skip
            step["verdict"] = verdict
            if verdict != "PASS":
                step.update(state="todo", label=f"gate {verdict or '–'}")
    return track


def _progress(
    entry: dict, folder: Path, problems: list[str], history: dict | None, now: float
) -> dict | None:
    """A factory card's step track, the current step's time against the typical one, and the plan
    hint, from the supervisor's last reading (`runs/step.md`) and the run's files: None for a
    stopped run, a record that won't read, or a run with neither a record nor a first build under
    way (`runs/builder.sessions`, no builder report yet)."""
    if mend := sdlc.mend_running(entry):
        return _mend_progress(entry, mend, now)
    if entry.get("stopped") or (
        (folder / sdlc.run_records.STOPPED).is_file() and entry["stage"] == "build"
    ):
        return None
    if answer := entry.get("answering"):
        return _answer_progress(answer, now)
    # A landing's record is the track from its first step, before its commit, until close removes
    # the folder: at any other stage it is history, and read past.
    if entry["stage"] in ("test", "shipped") and (folder / sdlc.run_records.LAND_STEP).is_file():
        return _land_progress(entry, folder, problems, history, now)
    if spec := _spec_progress(entry, folder, now):
        return spec
    path = folder / sdlc.run_records.STEP
    # The approver's decision is the run's end only at the stages it belongs to, as in `column()`:
    # a change put back to `build` is building again, whatever `decision.md` still says.
    blank = {"round": None, "limit": None, "reviewers": [], "since": None, "stuck": [],
             "untestable": []}  # fmt: skip
    if entry.get("decision") and entry["stage"] in ("test", *CLOSED):
        rec = {**blank, "step": "done"}
    elif path.is_file():
        rec = sdlc.run_records.read_step(path.read_text(encoding="utf-8", errors="replace"))
        if rec is None:
            problems.append(f"{sdlc.run_records.STEP.as_posix()} doesn't open with STEP:")
            return None
    elif (mtime := sdlc.run_records.builder_started(folder)) is not None and not entry.get("built"):
        rec = {**blank, "step": "build", "round": 1, "at": mtime}
    else:
        return None
    renamed = sdlc.run_records.RENAMED
    step = renamed.get(rec["step"], rec["step"])
    if step == "stop":
        return None
    paused = step in sdlc.run_records.PAUSES
    after = renamed.get(rec.get("after") or "", rec.get("after") or "")
    rnd = rec["round"] or (max(entry.get("built") or [0]) or None)
    at = AT.get(after) if paused else AT.get(step)
    if paused and after == "mend":
        # A pause a mend's reply raised (638): where the mended role sits, as a mend is placed.
        at = TRACK.index(_role_at(rec.get("role"), rnd))
    if step in ("handback", "done"):
        at = len(TRACK)
    if at is None:
        return None
    # A run stopped early: the record's reasons, and the words the approve step says them in.
    early = (
        {"stuck": rec["stuck"], "untestable": rec["untestable"]}
        if rec["stuck"] or rec["untestable"]
        else None
    )
    kinds = [k for k in ("stuck", "untestable") if early and early[k]]
    steps = []
    for i, name in enumerate(TRACK):
        state = "done" if i < at else "todo" if i > at else "paused" if paused else "current"
        label = name
        if name == "gate" and step == "fix":
            label = "fixing"
        if name == "rework" and step == "direct":
            label = "directed"
        if name == "gate" and step == "parked":
            state = "parked"
            label = sdlc.park_line(entry["parked"]) if entry.get("parked") else "parked"
        title = None
        if name == "review" and rnd and rec["reviewers"]:
            label = f"reviews {sdlc.run_records.reviewed(folder, rnd)}/{len(rec['reviewers'])}"
            # The reviewers the builder's panel left out (569 R11), named, their reasons the
            # step's title.
            if skipped := rec.get("skipped"):
                label += f", builder skipped {', '.join(s['role'] for s in skipped)}"
            # The UI reviewers the round left out, their shots the base's (651 R14), named the same
            # way, after the builder's skips.
            if left := rec.get("left_out"):
                label += f", left out {', '.join(s['role'] for s in left)}"
            if skipped or left:
                said = [*(skipped or []), *(left or [])]
                title = "; ".join(f"{s['role']}: {s['why']}" for s in said)
        if name == "approve" and kinds:
            label = f"approve ({', '.join(kinds)})"
        step_row = {"name": name, "state": state, "label": label}
        steps.append({**step_row, "title": title} if title else step_row)
    running = step in AT
    start = rec.get("at") or _since(rec["since"])
    elapsed = max(0, round(now - start)) if running and start is not None else None
    key = "rework" if step in ("fix", "direct") else step
    found, basis = (
        _typical(history, key, entry["tier"], rec.get("depth")) if running else (None, None)
    )
    typical = found["seconds"] if found else None
    fraction = None
    if typical and elapsed is not None:
        fraction = round(min(elapsed / typical, CAP), 3)
    return {
        "kind": "build", "steps": steps, "round": rnd, "limit": rec["limit"], "step": step,
        "paused": paused, "stopped": False, "problems": [], "moves": None, "early": early,
        "elapsed": elapsed, "typical": typical if fraction is not None else None,
        "fraction": fraction, "samples": found["samples"] if fraction is not None else None,
        "basis": basis if fraction is not None else None, "plan": None,
    }  # fmt: skip


def _typical(
    history: dict | None, key: str, tier: int | None, depth: str | None
) -> tuple[dict | None, dict | None]:
    """The typical time of step `key` at `tier` (455 R24): `<key>/<tier>/<depth>` when the run's
    review depth has a figure, else `<key>/<tier>`; and its `basis`, `{samples, tier, depth,
    window}`, `depth` None when the tier's figure was used. `(None, None)` with neither."""
    table = history or {}
    if depth and (found := table.get(f"{key}/{tier}/{depth}")):
        return found, {"samples": found["samples"], "tier": tier, "depth": depth, "window": WINDOW}
    if found := table.get(f"{key}/{tier}"):
        return found, {"samples": found["samples"], "tier": tier, "depth": None, "window": WINDOW}
    return None, None


def _spec_progress(entry: dict, folder: Path, now: float) -> dict | None:
    """A card under Designing whose spec is being drafted (319): at `plan` or `design`, its
    `spec.md` missing or a scaffold, a one-step `spec` track from the records the run already
    writes, none written for it. `current`, timed from the session's start and `running`, while
    a spec-writer session runs, a first draft or a revision (`run_records.spec_running()`);
    `paused`,
    the page's `waiting on you:`, once its draft waits for the person's yes
    (`runs/spec-draft.md`). A recheck (`agent --task spec --recheck`) resumes the spec-writer
    with no `(person, revise)` line and appends no session id, so `spec_running()` sees nothing
    running and the card reads `waiting on you: spec draft` while it runs.
    None otherwise, so the card reads as it did, and always once
    `runs/step.md` exists: only a first draft records no step, and an upgraded run's spec keeps
    its paused build track (112 R13)."""
    if entry["stage"] not in ("plan", "design") or (folder / sdlc.run_records.STEP).exists():
        return None
    if "spec.md" in entry["artifacts"] and "spec.md" not in entry["unfilled"]:
        return None
    started = sdlc.run_records.spec_running(folder, now)
    waits = started is None and (folder / sdlc.run_records.SPEC_DRAFT).is_file()
    if started is None and not waits:
        return None
    step = {"name": "spec", "state": "paused" if waits else "current",
            "label": "spec draft" if waits else "spec"}  # fmt: skip
    return {
        "kind": "spec", "steps": [step], "round": None, "limit": None, "step": "spec",
        "paused": waits, "stopped": False, "problems": [], "moves": None, "early": None,
        "elapsed": None if waits else max(0, round(now - started)), "typical": None,
        "fraction": None, "samples": None, "plan": None, "running": not waits,
    }  # fmt: skip


def _role_at(role: str | None, rnd: int | None) -> str:
    """The track's step a role sits at (233, 638): `MEND_AT`'s, a reviewer's `review`, the
    builder's (no role is the builder's) `build` in round 1 and `rework` after."""
    if (role or "builder") == "builder":
        return "build" if (rnd or 1) <= 1 else "rework"
    return MEND_AT.get(role, "review")


def _open_ended(name: str, label: str, step: str, rnd: int | None, since: str, now: float) -> dict:
    """A track whose one running step, `name`, is labelled `label`, its time running since
    `since`, with no typical figure, since the step is open-ended."""
    at = TRACK.index(name)
    steps = [
        {"name": n, "state": "done" if i < at else "todo" if i > at else "current",
         "label": label if i == at else n}
        for i, n in enumerate(TRACK)
    ]  # fmt: skip
    start = _since(since)
    return {
        "kind": "build", "steps": steps, "round": rnd, "limit": None, "step": step,
        "paused": False, "stopped": False, "problems": [], "moves": None, "early": None,
        "elapsed": max(0, round(now - start)) if start is not None else None, "typical": None,
        "fraction": None, "samples": None, "plan": None,
    }  # fmt: skip


def _mend_progress(entry: dict, mend: dict, now: float) -> dict:
    """A stopped run's track while its supervisor mends the stop (233, `sdlc.mend_running()`):
    the step of the role mended (`_role_at()`), labelled `mending <role>`, timed since the mend
    started."""
    role = mend["role"] or "builder"
    name = _role_at(role, mend["round"])
    return _open_ended(name, f"mending {role}", "mend", mend["round"], mend["since"], now)


def _answer_progress(answer: dict, now: float) -> dict:
    """A run's track while its builder acts on the person's answer (638, `sdlc.answer_running()`):
    the builder's step, labelled `decided D<n>` or `directed`, timed since its session started."""
    label = f"decided {answer['decided']}" if answer["task"] == "decided" else "directed"
    if answer["task"] == "decided" and not answer["decided"]:
        label = "decided"
    name = _role_at("builder", answer["round"])
    return _open_ended(name, label, answer["task"], answer["round"], answer["since"], now)


def _land_progress(
    entry: dict, folder: Path, problems: list[str], history: dict | None, now: float
) -> dict | None:
    """A landing's track, from the step its last command recorded (`runs/land-step.md`): the
    landing round, the base branch's moves followed out of `[land] moves`, the change's place in
    a train (`k of n`) and what it waits on there (`wait`), the current step's time against the
    typical one where history has it, else its elapsed time alone and `running` (always, for an
    open-ended step, `LAND_OPEN`), and on a stop (a train's `eject` too) the step it stopped after
    and its problems. None for a step this board doesn't know; a record that won't read is a
    problem."""
    path = folder / sdlc.run_records.LAND_STEP
    rec = sdlc.run_records.read_land_step(path.read_text(encoding="utf-8", errors="replace"))
    if rec is None:
        problems.append(f"{sdlc.run_records.LAND_STEP.as_posix()} doesn't open with STEP:")
        return None
    renamed = sdlc.run_records.RENAMED
    step = renamed.get(rec["step"], rec["step"])
    rec["after"] = renamed.get(rec["after"], rec["after"]) if rec["after"] else rec["after"]
    stopped = step in sdlc.run_records.LAND_STOPS
    at = LAND_AT.get(rec["after"] or "", LAND_AT.get(step, 0)) if stopped else LAND_AT.get(step)
    if at is None:
        return None
    named = rec["after"] if stopped else step
    steps = []
    for i, name in enumerate(LAND_TRACK):
        state = "done" if i < at else "todo" if i > at else "stopped" if stopped else "current"
        label = LAND_LABEL.get(named or "", name) if i == at else name
        row = {"name": name, "state": state, "label": label}
        # The reviewers the landing round left out by the script's reading (651 R3), named as a
        # builder's skip is, their reasons the step's title.
        if name == "review" and (out := rec.get("left_out")):
            row["label"] = f"{label}, left out {', '.join(s['role'] for s in out)}"
            row["title"] = "; ".join(f"{s['role']}: {s['why']}" for s in out)
        steps.append(row)
    start = _since(rec["since"])
    elapsed = max(0, round(now - start)) if not stopped and start is not None else None
    timed = step not in LAND_OPEN and not stopped
    # The run's review depth, from its build's step record (455 R24).
    record = folder / sdlc.run_records.STEP
    built = (
        sdlc.run_records.read_step(record.read_text(encoding="utf-8", errors="replace"))
        if record.is_file()
        else None
    )
    depth = built["depth"] if built else None
    found, basis = (
        _typical(history, f"land-{step}", entry["tier"], depth) if timed else (None, None)
    )
    typical = found["seconds"] if found else None
    fraction = None
    if typical and elapsed is not None:
        fraction = round(min(elapsed / typical, CAP), 3)
    # The change it waits on by its number, as a card names a change.
    waits = re.sub(r"\b(\d{3,})-[a-z0-9][a-z0-9-]*", r"\1", rec["waits"] or "")
    return {
        "kind": "land", "steps": steps, "round": rec["round"], "limit": rec["limit"],
        "moves": rec["moves"], "step": step, "after": rec["after"] if stopped else None,
        "patched": rec["patched"] if stopped else None,
        "train": f"{rec['train']['k']} of {rec['train']['n']}" if rec["train"] else None,
        "wait": f"waiting to {waits}" if step == "wait" and waits else None,
        "paused": False, "stopped": stopped, "early": None,
        "problems": rec["problems"], "elapsed": elapsed,
        "typical": typical if fraction is not None else None, "fraction": fraction,
        "samples": found["samples"] if fraction is not None else None, "plan": None,
        "basis": basis if fraction is not None else None,
        "running": not stopped and fraction is None, "unattended": False,
    }  # fmt: skip


def typical_times(home: Path, trunk: str | None) -> dict:
    """`{"<step>/<tier>": {"seconds", "samples"}}`: the median seconds of each step at each tier
    over the closed factory changes `history_samples()` reads, where `MIN_CHANGES` or more give a
    sample; and beside it `"<step>/<tier>/<depth>"` from the changes run at that review depth
    alone, by the same bar (455 R23), a change with no depth counted only in the first. Each call
    runs one `rev-parse`; history is read again only when the tip has moved. Empty without a base
    branch, or when git fails: the card then shows elapsed time alone."""
    if not trunk:
        return {}
    tip = sdlc._git(home, "rev-parse", "--verify", "--quiet", f"refs/heads/{trunk}")
    if not tip:
        return {}
    key = (str(home), trunk)
    with _HISTORY_LOCK:
        cached = _HISTORY.get(key)
        if cached and cached[0] == tip:
            return cached[1]
        try:
            samples = history_samples(home, trunk)
        except Exception:
            samples = {}
        # One pass: each sample under its tier's key and, with a depth, under that depth's too.
        keyed: dict[str, dict[str, list[float]]] = {}
        for (step, tier, depth), by in samples.items():
            for name in [f"{step}/{tier}"] + ([f"{step}/{tier}/{depth}"] if depth else []):
                for change, values in by.items():
                    keyed.setdefault(name, {}).setdefault(change, []).extend(values)
        table = {}
        for name, by in keyed.items():
            if len(by) >= MIN_CHANGES:
                values = [v for vs in by.values() for v in vs]
                table[name] = {"seconds": round(statistics.median(values)), "samples": len(by)}
        _HISTORY[key] = (tip, table)
        return table


def history_samples(
    home: Path, trunk: str
) -> dict[tuple[str, int, str | None], dict[str, list[float]]]:
    """Each step's seconds at each tier and review depth, by change, from the newest `WINDOW`
    `Close` commits on the base branch's first-parent line that removed a `runs/costs.jsonl`: the
    change's own files, read at the `Close` commit's parent, where its folder last stood, its
    landing's step times (`runs/land-times.jsonl`) among them, and its depth the `DEPTH:` of its
    `runs/step.md` there (455 R23), None without one."""
    work = sdlc.work_rel(home)
    out = sdlc._git(
        home, "log", "--first-parent", "--format=%H%x00%s", f"refs/heads/{trunk}", "--",
        f"{work}/*/{sdlc.run_records.COSTS.as_posix()}",
    ) or ""  # fmt: skip
    closes = []
    for line in out.splitlines():
        sha, _, subject = line.partition("\0")
        name = subject[len("Close ") :].strip() if subject.startswith("Close ") else ""
        if sdlc.DIR_RE.match(name):
            closes.append((sha, name))
        if len(closes) == WINDOW:
            break
    found: dict[tuple[str, int, str | None], dict[str, list[float]]] = {}
    for sha, name in closes:
        at = f"{sha}^:{work}/{name}"
        costs = sdlc._git(home, "show", f"{at}/{sdlc.run_records.COSTS.as_posix()}")
        tier = (sdlc.frontmatter_list(sdlc._git(home, "show", f"{at}/intent.md") or "", "tier")
                or [""])[0]  # fmt: skip
        if costs is None or not tier.isdigit():
            continue
        gates: dict[str, list[float]] = {"round": [], "land": []}
        for gate in (sdlc._git(home, "ls-tree", "--name-only", f"{at}/build") or "").splitlines():
            if (kind := sdlc.run_records.gate_kind(gate)) in gates:
                text = sdlc._git(home, "show", f"{at}/build/{gate}") or ""
                gates[kind] += sdlc.run_records.gate_seconds(text)
        times = sdlc._git(home, "show", f"{at}/{sdlc.run_records.LAND_TIMES.as_posix()}") or ""
        record = sdlc.run_records.read_step(
            sdlc._git(home, "show", f"{at}/{sdlc.run_records.STEP.as_posix()}") or ""
        )
        depth = record["depth"] if record else None
        for step, values in step_samples(costs, gates["round"], gates["land"], times).items():
            if values:
                found.setdefault((step, int(tier), depth), {})[name] = values
    return found


def step_samples(
    costs: str, gates: list[float], land_gates: list[float] = (), land_times: str = ""
) -> dict[str, list[float]]:
    """One run's seconds by step, from its `costs.jsonl` rows in the order its sessions ended: the
    first builder's is the build, every later one before the approver a rework (a gate fix among
    them); each run of reviewer rows one review round, as long as its slowest, since they run
    together; each arbiter's (a `verifier` row from before the rename too) an arbitration; the
    first approver's the approval. What follows the approver is the landing's: its review rounds
    and arbitrations as `land-review` and `land-arbitrate`, its gates (`land_gates`) as
    `land-gate`, and its builder and resolver rows (a resolve or a fix) not at all. A row without
    an integer `duration_ms` is skipped. The landing's other steps (`LAND_TIMES_STEPS`) come from
    `land_times`, its `runs/land-times.jsonl`; an open-ended one is never timed."""
    out: dict[str, list[float]] = {s: [] for s in TRACK}
    out.update({f"land-{s}": [] for s in (*LAND_TIMED, *LAND_TIMES_STEPS)})
    for row in sdlc.run_records.read_land_times(land_times):
        if row["step"] in LAND_TIMES_STEPS:
            out[f"land-{row['step']}"].append(row["seconds"])
    out["gate"] = list(gates)
    out["land-gate"] = list(land_gates)
    together: list[float] = []
    built = approved = False
    pre = ""
    for line in costs.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        ms = row.get("duration_ms") if isinstance(row, dict) else None
        if not isinstance(ms, int) or isinstance(ms, bool):
            continue
        role, seconds = row.get("role"), ms / 1000
        role = sdlc.run_records.RENAMED.get(role, role) if isinstance(role, str) else role
        if role in sdlc.run_records.REVIEWERS:
            together.append(seconds)
            continue
        if together:
            out[f"{pre}review"].append(max(together))
            together = []
        if role == "builder" and not approved:
            out["rework" if built else "build"].append(seconds)
            built = True
        elif role == "arbiter":
            out[f"{pre}arbitrate"].append(seconds)
        elif role == "approver" and not approved:
            out["approve"].append(seconds)
            approved, pre = True, "land-"
    if together:
        out[f"{pre}review"].append(max(together))
    return out


PATCH_STEPS = ("build", "gate", "review")


def _patching(entry: dict) -> dict | None:
    """The patch round under way, as the card's track shows it (516 R14): the newest of
    `patch_rounds` while it runs, at `test` or on a change a train put back at `shipped`, its live
    step from its records alone (no report `build`; no vouched gate `gate`; a red last gate `gate`
    labelled `fixing`; a green one `review` labelled `reviews <n>`), as `{round, steps, step,
    label, builds}`, each step before it done and each after it to do; else None."""
    rows = entry.get("patch_rounds") or []
    stage = entry.get("stage")
    if not rows or rows[-1]["state"] != "running":
        return None
    if not (stage == "test" or stage == "shipped" and entry.get("put_back")):
        return None
    row = rows[-1]
    if not row["built"]:
        step, label = "build", "build"
    elif row["gate"] is None:
        step, label = "gate", "gate"
    elif row["gate"] != "PASS":
        step, label = "gate", "fixing"
    else:
        step, label = "review", f"reviews {len(row['reviews'])}"
    at = PATCH_STEPS.index(step)
    steps = [
        {"name": name, "state": "done" if i < at else "current" if i == at else "todo",
         "label": label if i == at else name}
        for i, name in enumerate(PATCH_STEPS)
    ]  # fmt: skip
    return {"round": row["round"], "steps": steps, "step": step, "label": label,
            "builds": row["builds"]}  # fmt: skip


def next_action(entry: dict) -> str:
    """What a person runs next on the change, from its stage and tier, and for a factory run its
    decision and the decisions its `needs` still holds (`sdlc.needs_of()`, so the step follows what
    the card's row says it needs): the step `status` and each skill's report name. The first state a
    card holds names it, highest first: a factory landing's agent resolving a conflict, a
    stopped rebase, a missing stage, any other problem (with
    a decision that still waits named before it), a ship by hand under way (at its question, the
    question), a patch round under way (at `test`, or put back at `shipped`, 516), a patch round
    done since a stopped or put-back landing (`sdlc.land_fix()`, 846), a stopped landing, a
    train landing no loop runs (`loop_idle`, 401), a landing under way, a pull request it waits
    on (527), shipped or dropped, a factory stop, a decision still to make (a look's among them),
    a restart the person chose (465 R9), a gate reason the hand gate clears, the approver's
    decision, a factory build, a red gate, a hold, an upgraded run's spec, drafted in its
    factory run (`upgraded`, 401), then the stage's own step
    (`PRECEDENCE` and `BOTH` in `tests/test_board.py` pin every pair)."""
    stage, tier = entry.get("seen") or entry["stage"], entry["tier"]
    landing = entry.get("progress") or {}
    # A stopped rebase comes first: until it ends, no step of the stage's applies, and its
    # conflicted files may be what won't read. A factory landing's agent resolves its own
    # (the record names `resolve`, no stop): the person waits, or lands it again if its session
    # ended. Any other, `sdlc.py resolve` finishes or undoes, and an undo keeps what was resolved
    # under `refs/sdlc/end/<branch>` (`sdlc.RESOLVE_REFS`).
    resolving = landing.get("kind") == "land" and landing.get("step") == "resolve"
    if entry.get("rebasing") and resolving and not landing.get("stopped"):
        return (
            "its agent is resolving a conflict: wait for it, or "
            f"/sdlc-factory:land {entry['id']} if its session ended"
        )
    if entry.get("rebasing"):
        ident = entry["id"]
        return (
            "a rebase is stopped in its worktree: resolve its conflicts, then "
            f"sdlc.py resolve {ident} --continue, or sdlc.py resolve {ident} --abort, which keeps "
            f"the resolved work under refs/sdlc/end/{entry['change']}"
        )
    if entry["problems"] and stage is None:
        return "fix intent.md's frontmatter"
    # The decisions its `needs` still holds: a blocking one at `build`, answered in the session
    # running `/sdlc-factory:build` (which asks it again when rerun; `/sdlc-factory:decide`
    # refuses a run still building), or one an escalation at `test` still needs, answered in
    # `decide`.
    ids = [n.removeprefix("decide ") for n in entry.get("needs") or [] if n.startswith("decide ")]
    decide = f"decide {', '.join(ids)}" + (
        f" in the session running /sdlc-factory:build {entry['id']} (rerun it if that session "
        "ended)"
        if stage == "build"
        else ""
    )
    # A problem is the card's column at any stage (`column()`), so it is the next step too.
    if entry["problems"]:
        return f"{decide}, and fix what its problems name" if ids else "fix what its problems name"
    # A ship by hand under way (245): ship's session has it, and asks the person only its question.
    if ship := entry.get("shipping"):
        if ship["step"] == "asking":
            return (
                f"answer ship's question in the session running /sdlc:ship {entry['id']} (rerun "
                "it if that session ended)"
            )
        return (
            f"ship is at {ship['step']}: wait for it, or /sdlc:ship {entry['id']} if its session "
            "ended"
        )
    # A patch round under way, at `test` or on a change a train put back, in `status`'s words (519):
    # the factory's, ahead of the landing it stopped and of `shipped`'s own step.
    if step := sdlc.patching_step(entry):
        return step
    # A patch round done since the landing stopped, or since a train put it back (846 R8): the
    # landing is all that is left, never while one is in flight (`land_fix()` is None then).
    if (sdlc.land_fix(entry) or {}).get("state") == "done":
        return f"/sdlc-factory:land {entry['id']}"
    # A landing under way is the factory's, before its commit and after: never the hand-run
    # close or ship, until it stops, when the person takes it on.
    # A change already shipped, as a landing that stopped at its close is, is closed by hand, not
    # shipped again.
    if landing.get("kind") == "land" and landing.get("stopped"):
        ident = entry["id"]
        if landing.get("after") == sdlc.run_records.BEGIN_AFTER:
            # A change `train --begin` left out (601): its branch is behind the base branch, so
            # no close or ship by hand lands it. Its first problem says why and the way on, as
            # its need does; the landing follows, unless the problem already names it.
            said = next(iter(landing.get("problems") or []), None) or (
                f"the train left it out: bring it up to date with /sdlc:ship {ident} from its "
                "worktree, or sdlc.py resolve"
            )
            land = f"/sdlc-factory:land {ident}"
            return f"the landing stopped at begin: {said}" + (
                "" if land in said else f", then {land}"
            )
        hand = f"/sdlc:close {ident}" if stage in CLOSED else f"/sdlc:ship {ident}"
        return (
            f"the landing stopped at {landing.get('after') or 'a step'}: fix what it names, then "
            f"/sdlc-factory:land {ident}, or {hand} by hand"
        )
    if landing.get("kind") == "land" and entry.get("waiting_on"):
        # Proposed by a train, its pull request open (555 R19): GitHub's to merge, then the
        # landing's to finish, whether or not a loop runs it now.
        return (
            f"waiting on #{entry['waiting_on']}: once GitHub merges it, /sdlc-factory:land "
            f"{entry['id']} finishes it"
        )
    if landing.get("kind") == "land" and entry.get("loop_idle"):
        # A train landing no loop runs (401): the person reruns it, from the step it took last.
        return (
            f"the landing loop isn't running: /sdlc-factory:land {entry['id']} takes it from its "
            "last step"
        )
    if landing.get("kind") == "land" and landing.get("wait"):
        # A change in a train waiting its turn: what it waits on, never the step it last finished.
        return (
            f"{landing['wait']}: wait for it, or /sdlc-factory:land {entry['id']} if its session "
            "ended"
        )
    if landing.get("kind") == "land":
        return (
            f"the factory is landing it, at {landing.get('step')}: wait for it, or "
            f"/sdlc-factory:land {entry['id']} if its session ended"
        )
    if stage in CLOSED and entry.get("proposal"):
        # Waiting on its pull request (527): what close last saw, and the step past it if any.
        return entry["proposal"]["said"]
    if stage in CLOSED:
        return (
            f"/sdlc-factory:land {entry['id']}"
            if entry.get("put_back")
            else f"/sdlc:close {entry['id']}"
        )
    if entry.get("stopped"):
        if mend := sdlc.mend_running(entry):
            # A stop its supervisor is mending (233): the person waits, unless its session ended.
            return (
                f"the factory is mending the {mend['role']}: wait for it, or "
                f"/sdlc-factory:build {entry['id']} if its session ended"
            )
        return entry["stopped"]["next"]
    if ids and stage == "build":
        return decide
    if (answer := entry.get("answering")) and stage == "build":
        return sdlc.answer_words(answer)
    if step := sdlc.decide_step(entry):
        # An escalation at `test` is answered one item at a time in the factory's `decide`, a
        # look decided there too (465 R11).
        asked = [n.removeprefix("confirm ") for n in entry["needs"] if n.startswith("confirm ")]
        what = " and ".join(filter(None, [", ".join(ids), *asked]))
        return f"{step} for {what}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
    if stage == "test" and (restart := [n for n in entry.get("needs") or []
                                        if n.startswith("restart it: ")]):  # fmt: skip
        # The approach to reconsider, answered with a restart (465 R9): its build offers it.
        return f"{restart[0].removeprefix('restart it: ')} restarts it from its spec"
    if stage == "test" and entry.get("unbuilt"):
        # Answers the build doesn't follow (456 R6): a patch round builds them first.
        return f"/sdlc-factory:build {entry['id']} builds them, then /sdlc-factory:land"
    if "gate it green" in (entry.get("needs") or []):
        # A `gate` reason alone is left: the hand gate, green on the change as it stands, clears it.
        return f"sdlc.py gate {entry['id']}, once its gate's fault is fixed"
    if ids:
        return f"{decide}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
    if entry.get("decision") and stage == "test":
        return "/sdlc:ship, or /sdlc-factory:land with the others ready"
    if entry["mode"] == "factory" and stage in ("design", "build") and entry.get("built"):
        return "the factory is building it: wait for its decision"
    # A spec the factory is drafting (319): never a second one by hand.
    if landing.get("kind") == "spec":
        if landing.get("paused"):
            return (
                "answer the spec draft's question in the session running /sdlc-factory:build "
                f"{entry['id']} (rerun it if that session ended)"
            )
        return (
            "the factory is drafting its spec: wait for it, or "
            f"/sdlc-factory:build {entry['id']} if its session ended"
        )
    gate = entry.get("gate")
    if gate and gate["current"] and gate["verdict"] == "FAIL":
        return f"the gate is red: read build/gate.md, fix it, then sdlc.py gate {entry['id']}"
    if step := sdlc.held_step(entry):
        # A change held until what it waits on lands (291): the wait, then the factory's build.
        return step
    if stage == "plan" and tier == 2 and entry.get("upgraded"):
        # A run upgraded to Tier 2 (401): its spec-writer drafts the spec, asked in its build.
        return (
            "its factory run drafts the spec: follow it in the session running "
            f"/sdlc-factory:build {entry['id']} (rerun it if that session ended)"
        )
    if stage == "plan":
        return "/sdlc:spec" if tier == 2 else "plan mode, then build it"
    if stage == "design":
        return "plan mode, then build it"
    if stage == "build":
        return "build it, then /sdlc:ship"
    return "/sdlc:ship"


def file_at(root: Path, change: str, rel: str) -> Path | None:
    """The file `rel` of the folder of change `change`, one the board shows, or None: a path that
    leaves the folder, by `..`, by being absolute or through a link, is never served."""
    if not change or not rel or Path(rel).is_absolute() or ".." in Path(rel).parts:
        return None
    folders = {f.name: f for f in _on_board(root)}
    folder = folders.get(change)
    if folder is None:
        return None
    target = (folder / rel).resolve()
    if not target.is_relative_to(folder.resolve()) or not target.is_file():
        return None
    return target


# ---------------------------------------------------------------- the server


def route(root: Path, path: str, notice: str | None = None) -> tuple[int, bytes, str]:
    """The answer to a GET of `path`, a Host already checked: (status, body, content type).
    `notice` is the server's word that this file changed and wouldn't load."""
    url = urlparse(path)
    if url.path == "/":
        return 200, PAGE.read_bytes(), "text/html"
    if url.path == "/state.json":
        st = state(root) | ({"reload_error": notice} if notice else {})
        return 200, json.dumps(st, ensure_ascii=False).encode("utf-8"), "application/json"
    if url.path == "/file":
        q = parse_qs(url.query)
        found = file_at(root, q.get("change", [""])[0], q.get("path", [""])[0])
        if found is not None:
            return 200, found.read_bytes(), "text/plain"
    if url.path == "/autopilot":
        found = autopilot_file(root, parse_qs(url.query).get("file", [""])[0])
        if found is not None:
            return 200, found.read_bytes(), "text/plain"
    return 404, b"not found\n", "text/plain"


# Each fresh `sdlc.py` a running board loads gets a module name of its own.
_FRESH = itertools.count()


def _signature() -> tuple | None:
    """What a reload watches: each `*.py` beside this file, `sdlc.py` and every module it loads at
    import included, by name and mtime. None when the folder can't be read."""
    try:
        return tuple(sorted((p.name, p.stat().st_mtime_ns) for p in SOURCE.parent.glob("*.py")))
    except OSError:
        return None


def _load_pair():
    """A fresh `sdlc.py` from beside this file, loaded by path under a name of its own and never
    put in `sys.modules`, and the `board.py` its own `_load_board()` binds to it: the pair's
    `route()`. Raises `_Unloadable` naming the file that wouldn't load."""
    path = SOURCE.with_name("sdlc.py")
    try:
        spec = importlib.util.spec_from_file_location(f"sdlc_live_{next(_FRESH)}", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    except Exception as e:
        raise _Unloadable(path.name, e) from e
    try:
        fresh = mod._load_board()
        if not callable(getattr(fresh, "route", None)):
            raise ImportError("it defines no route()")
    except Exception as e:
        raise _Unloadable(SOURCE.name, e) from e
    return fresh.route


class _Unloadable(Exception):
    def __init__(self, name: str, error: Exception) -> None:
        super().__init__(
            f"{name} changed but won't load ({type(error).__name__}: {error}): the board serves "
            "the code it had; restart the board to pick it up"
        )


class _Live:
    """The `route()` a request is answered with: this module's, until a script beside it changes
    on disk (`_signature()`), then a fresh `sdlc.py`'s and the `board.py` it binds, once both
    load (245 R1). A pair that won't load keeps the last pair that did, whole, and says why
    until the files change again (R2)."""

    def __init__(self) -> None:
        self.route, self.error, self.signature = route, None, _signature()
        self.lock = threading.Lock()

    def current(self) -> tuple:
        with self.lock:
            now = _signature()
            if now != self.signature:
                self.signature = now
                try:
                    self.route, self.error = _load_pair(), None
                except _Unloadable as e:
                    self.error = str(e)
            return self.route, self.error


class _Server(ThreadingHTTPServer):
    # Windows lets a second socket take a port another one holds when this is on; elsewhere it
    # only lets a restart take a port its last run left in TIME_WAIT.
    allow_reuse_address = os.name != "nt"
    daemon_threads = True


def _handler(root: Path, port: int) -> type[BaseHTTPRequestHandler]:
    hosts = {f"{HOST}:{port}", f"localhost:{port}"}
    live = _Live()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            # A page elsewhere that points its own name at 127.0.0.1 reads nothing here.
            if self.headers.get("Host") not in hosts:
                return self._send(404, b"not found\n", "text/plain")
            answer, notice = live.current()
            return self._send(*answer(root, self.path, notice))

        def _refuse(self) -> None:
            self._send(405, b"the board only reads\n", "text/plain", {"Allow": "GET"})

        do_POST = do_PUT = do_PATCH = do_DELETE = do_HEAD = do_OPTIONS = _refuse

        def _send(self, code: int, body: bytes, kind: str, extra: dict | None = None) -> None:
            self.send_response(code)
            self.send_header("Content-Type", f"{kind}; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header(
                "Content-Security-Policy",
                "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; "
                "connect-src 'self'; img-src 'self' data:; frame-ancestors 'none'",
            )
            for key, value in (extra or {}).items():
                self.send_header(key, value)
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)

        def log_message(self, *args) -> None:
            pass

    return Handler


def serve(root: Path, port: int) -> ThreadingHTTPServer:
    """The board's server on 127.0.0.1:`port`, bound but not yet serving, answering only to the
    port it bound: port 0 takes one the OS picks, read back from `server_address`. Raises OSError
    when the port is taken."""
    server = _Server((HOST, port), BaseHTTPRequestHandler)
    server.RequestHandlerClass = _handler(root, server.server_address[1])
    return server


def _board_on(port: int) -> dict | None:
    """The `state.json` whatever holds `port` answers with, or None when it answers nothing a
    board would."""
    try:
        with urllib.request.urlopen(f"http://{HOST}:{port}/state.json", timeout=10) as r:
            found = json.loads(r.read().decode("utf-8"))
    except (OSError, ValueError, AttributeError):
        return None
    return found if isinstance(found, dict) else None


def cmd_board(root: Path, port: int) -> int:
    """Serve the board until stopped. This repo's board already on `port` is reported, not
    doubled; another repo's board (or one too old to name its repo) is a refusal naming the port,
    as is anything else on it."""
    url = f"http://{HOST}:{port}/"
    try:
        server = serve(root, port)
        url = f"http://{HOST}:{server.server_address[1]}/"  # port 0's is the one the OS picked
    except OSError:
        found = _board_on(port)
        if found is not None and found.get("board") == MARKER:
            if found.get("repo_id") == _repo_id(sdlc.main_root(root)):
                print(json.dumps({"url": url, "serving": "already"}, indent=2))
                return 0
            refusal = f"port {port} holds another repo's board: pass --port <N>"
        else:
            refusal = f"port {port} is in use by something other than a board: pass --port <N>"
        print(json.dumps({"refusals": [refusal]}, indent=2))
        return 1
    print(json.dumps({"url": url, "serving": True}, indent=2), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0
