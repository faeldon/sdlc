"""retro — the retrospective's readers, apart from `sdlc.py` so a change to them reads on its own.

`sdlc.py` loads this file by path, as it loads `metrics.py`, and binds `sdlc` here to a live view of
its own names right after: every helper this code shares with the rest of the process (`_git`,
`load_config`, `closed_changes`, `inbox_entries` …) is read as `sdlc.<name>` when it runs, so a
test's stand-in on the loaded `sdlc` module reaches it. Unlike `metrics.py` and `indicators.py` it
is not pure, and it is never run on its own: `sdlc.py retro`, `retro-commit`, `tune` (each config
key beside its figures, for `/sdlc:setup tune`), `survey` and `survey-report` (the reading list and
the report's path, for `/sdlc:survey`), `records` (the change records' SQLite file, 811, whose
tables `change_records.py` builds), `hosts` and `harness` are its commands. The tests call this
file's own names as `sdlc.retro.<name>`.

The register's history is read from where the register was (590): the window is cut into spans
where the base branch's config moves it between the file and GitHub issues (`_spans()`), git read
for a file span and GitHub's marks for an issues span, through `_register_history()`, the one
place that asks, once a command (`_once()`, opened by `_memoised`). Where changes land through a
pull request, a drop is read back from its closed issue (`_issue_drops()`). Only `gh` reads are
sent, through the tracker; a file register that lands locally sends none; and a figure GitHub
couldn't give is null with its reason, never 0.

In the plugin's own repo alone, with a host list (`.sdlc/hosts.local`, gitignored), it also reads
the host repos the list names, by git reads alone (`hosts_figures()`, and `records`' host rows,
`_records_hosts()`). Every figure from them is a number, a bool, null or a word of a fixed
vocabulary (`_vocabulary()`: the plugin's own skill, command, key and template names, its stages
and tiers, a gate record's fixed words, and the section's own words), but for a `records` host
row's close time, versions, models and a fixed bug's reported day, each kept only in its shape
(`_shaped()`), and the `host-<k>:<n>` label of the change that introduced a bug; each host
record is reduced to that before anything sums it (`_host_safe()`), and a string outside it is
dropped as a last guard (`_scrub()`), so no host's name, path, title or prose reaches a figure,
an insight bundle or a report, and nothing from a host is pooled with this repo's own figures: a
saved question (813) reads a copy of the records with every host row removed
(`change_records.own_only()`).
Only `sdlc.py hosts` prints paths, to the terminal.

`sdlc` is unbound while this file loads, so a default argument here can't read it. What `status`
and release call on every run (`retro_due()`, `next_up()`, the doc readers, the history walks)
stays in `sdlc.py`.
"""

from __future__ import annotations

import ast
import functools
import hashlib
import importlib.util
import json
import math
import os
import re
import sqlite3
import statistics
import subprocess
import tempfile
import tomllib
from collections import Counter
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


# Fewer closed changes than this in either window, and the escape rate's trend is `unknown`.
RATE_MIN_CHANGES = 5
# The days past a change's close over which the escape rate by plugin version counts its bugs, the
# same for every version, so a version whose changes closed days ago is never set against one
# that has had weeks (429 R5). A constant, not a key, as `RETIRE_AFTER` is.
ESCAPE_HORIZON_DAYS = 28

# This many closed changes serving no outcome under one seed theme in the window, and the theme
# recurs: an aim the outcomes don't name, for the product pass to propose an outcome for.
NONE_THEME_RECURS = 3


# A path this many of the window's closed changes touched, their close dates this many days apart
# at most, is a repeat patch (430): something patched again and again, which a rethink may remove.
REPEAT_LEAST = 3
REPEAT_DAYS = 7
# From this many closed changes in the window, a path more than this share of them touched is a
# hotspot, `architecture.hotspots`' to read, never a repeat.
REPEAT_CROWD_FROM = 6
REPEAT_CROWD = 1 / 3


# The closed changes hotspots and co-change read, back past the retrospective's boundary: where
# changes land is structure, and one window is too few changes to show it.
ARCH_LOOKBACK = 30


# Each evidence command's limits: seconds before it's stopped, and characters of output kept.
EVIDENCE_TIMEOUT = 60


EVIDENCE_LIMIT = 20_000


# A `retro.test_times` command's limits: a suite's JUnit report runs to megabytes, and a run that
# makes it can take minutes. A report cut at the limit is a failure, never a partial read.
TIMES_TIMEOUT = 600


TIMES_LIMIT = 5_000_000


# A test is slow when it takes at least this many times the suite's median, and this many seconds.
SLOW_OVER = 10


SLOW_LEAST = 1.0


# The autonomy figure only a change landed since 693 records (`_autonomy()`'s `overturned`): an
# unmeasured signal while no change in the window carries the marks, see `UNMEASURED`.
OVERTURNED = "an approver's settled call the person overturned"
OVERTURNED_NEEDS = (
    "a settled call a person's landing yes marked shown, or one overturned in decide (693): no "
    "change in the window carries either mark"
)
# What autopilot's overturned figure (307) can't see: a call reversed after it landed.
AUTOPILOT_OVERTURN_MISSING = (
    "a later change's reversal of a landed call: no record names the call it reverses"
)


# Signals the process doc names that history doesn't record, and what would record them.
UNMEASURED = [
    {
        # Ship's side is recorded (`Sdlc-Findings` on its commit); "later" isn't yet.
        "signal": "findings caught at ship vs. found later",
        "needs": "a later change to say which earlier change it fixes",
    },
    {
        "signal": "a test a newer one repeats",
        "needs": "per-test coverage: which lines each test runs",
    },
    {
        "signal": "a test that passes for the wrong reason",
        "needs": "mutation results: which tests still pass when the code they test is broken",
    },
    {
        # Left out of a window whose changes carry the marks (`_unmeasured()`, 693 R18).
        "signal": OVERTURNED,
        "needs": OVERTURNED_NEEDS,
    },
    {
        # `runs/stopped.md` is removed when its cause clears, and `runs/step.md` overwritten.
        "signal": "a factory stop that cleared with nothing changed",
        "needs": "a committed log of each stop the factory records, and what cleared it",
    },
    {
        # A hand commit on the change's branch is the change's own (`_workarounds()`): nothing
        # tells it from what a command writes there.
        "signal": "a change's own records edited by hand before it landed",
        "needs": "a mark each command leaves on the records it writes, so an edit without one "
        "shows",
    },
    {
        # `simplicity.subtraction.rules` counts the rules at each end (430 R9); stops are counted
        # apart, and nothing joins the two.
        "signal": "the rule behind each stop",
        "needs": "a record naming the rule each refusal, ask or required field applied",
    },
    {
        # `start` words each refusal inline, and its run records none of them by name.
        "signal": "`start`'s refusals",
        "needs": "a name for each refusal `start` can give, recorded when it fires",
    },
]


# Added where `[git] land` is `"pr"` on the base branch while the drops' issues couldn't be read
# (590 R16): a drop there makes no commit (554), and a ref in one clone would give another other
# figures, so its closed issue is its one record (`_issue_drops()`).
DROPS_UNMEASURED = {
    "signal": "changes dropped",
    "needs": "the changes' GitHub issues, read: where changes land through a pull request a drop "
    "is on its closed issue alone",
}


# The report's own word for it, right after the drops it did count.
DROPS_UNCOUNTED = (
    " A drop made while changes land through a pull request is on its closed issue alone, which "
    "GitHub didn't answer for, and isn't in that count."
)


def _unmeasured(
    cfg: dict, drops_why: str | None = "", overturned_measured: bool = False
) -> list[dict]:
    """`UNMEASURED`, with the drops a repo landing through pull requests can't show while their
    issues couldn't be read (`drops_why`, 590 R16; None when they were): read from `cfg`, as
    every other key the retrospective reads, since it only words a figure, and a read of the base
    branch's own config would ask git again for what `load_config()` already asked; the settled
    calls overturned left out once the window measures them (`overturned_measured`, 693 R18)."""
    unread = cfg["git"]["land"] == "pr" and drops_why is not None
    kept = [u for u in UNMEASURED if not (overturned_measured and u["signal"] == OVERTURNED)]
    return [*kept, *([DROPS_UNMEASURED] if unread else [])]


def _load_indicators():
    """`scripts/indicators.py`, the architecture pass's counts, by path like `metrics.py`: beside
    this file, since it loads before `sdlc` is bound."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_indicators", Path(__file__).with_name("indicators.py")
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


indicators = _load_indicators()


def _load_change_records():
    """`scripts/change_records.py`, the change records' tables (811), by path like `indicators.py`
    and pure like it: nothing is bound into it, and `run_records` is handed to each call."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_change_records", Path(__file__).with_name("change_records.py")
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


change_records = _load_change_records()


# Side files a host's session never reads: ship's branch for the skills' cases, which
# `SHIP_BRANCHES` names only where a suite is (`_cases_report()`): this plugin's own repo, or a
# host whose base branch sets `[cases]` (`sdlc.has_cases()`, 313 R18).
OWN_REPO_BRANCHES = {"ship": ("cases.md",)}


def prose_metrics(home: Path, cfg: dict) -> dict:
    """How much each skill is, the plugin's: what every session in a host reads and follows. A
    skill's size is its `SKILL.md`'s, which every run reads; the files beside it, read only when
    their branch applies, are its `branches`, and its commands are counted across them all. And
    the host docs the skills read on top. Tokens are an estimate, bytes / 4. In a repo with no
    skills' cases (`sdlc.has_cases()`), the branches only a suite calls for (`OWN_REPO_BRANCHES`)
    are left out. Where the factory is in play (`_factory_in_play()`), its skills are sized the
    same way in `factory_skills`, their script calls `factory.py`'s (508)."""
    own = sdlc.has_cases(home)

    def size(text: str) -> dict:
        n = len(text.encode("utf-8"))
        return {"lines": len(text.splitlines()), "bytes": n, "est_tokens": n // 4}

    def sized(root: Path, script: str, skip: dict) -> dict:
        out = {}
        for path in sorted(root.glob("*/SKILL.md")):
            text = path.read_text(encoding="utf-8")
            side = {
                p.name: p.read_text(encoding="utf-8")
                for p in sorted(path.parent.glob("*.md"))
                if p.name != "SKILL.md" and (own or p.name not in skip.get(path.parent.name, ()))
            }
            commands = [c for t in (text, *side.values()) for c in sdlc.bash_commands(t)]
            out[path.parent.name] = {
                **size(text),
                "commands": len(commands),
                "script_calls": sum(f"scripts/{script}" in c for c in commands),
                **({"branches": {name: size(t) for name, t in side.items()}} if side else {}),
            }
        return out

    skills = sized(sdlc.PLUGIN_DIR / "skills", "sdlc.py", OWN_REPO_BRANCHES)
    factory = (
        {"factory_skills": sized(sdlc.PLUGIN_DIR / FACTORY_DIR / "skills", "factory.py", {})}
        if _factory_in_play(home)
        else {}
    )
    docs = {}
    wanted = [(k, cfg["docs"][k]) for k in ("process", "policy", "review") if cfg["docs"][k]]
    for key, rel in [*wanted, *(("context", rel) for rel in cfg["docs"]["context"])]:
        found = sdlc.doc_path(home, key, rel)
        path = Path(found["path"]) if Path(found["path"]).is_absolute() else home / found["path"]
        if found["exists"] and found["path"] not in docs:
            size = path.stat().st_size
            docs[found["path"]] = {"bytes": size, "est_tokens": size // 4}
    script = sdlc.PLUGIN_DIR / "scripts" / "sdlc.py"
    return {
        "estimate": "est_tokens is bytes / 4",
        "skills": skills,
        **factory,
        "docs": docs,
        "sdlc_py_lines": len(script.read_text(encoding="utf-8").splitlines()),
    }


def _release_of(home: Path, cfg: dict, sha: str, rec: dict | None = None) -> str | None:
    """The first release tag that holds a change's commit: when its users could have had it. None
    while no release does. In a repo with release units, the first tag of a unit the change
    belongs to, read from its diff when `rec` is given (`sdlc.change_paths()`), else any unit's;
    a repo without units reads no diff."""
    patterns = sdlc.release_tag_patterns(cfg)
    globs = list(dict.fromkeys(p["glob"] for p in patterns))
    tags = _tags_holding(home, cfg["git"]["base"], sha, globs)
    if tags is None:
        listed = sdlc._git(home, "tag", "--contains", sha, "--list", *globs, "--sort=creatordate")
        tags = (listed or "").splitlines()
    mine = None
    units = sdlc.named_units(cfg)
    if units and rec is not None:
        paths = sdlc.change_paths(home, rec)
        mine = {u["name"] for u in units if sdlc.risk_paths(paths, u["paths"])}
    for tag in tags:
        unit = sdlc._tag_unit(patterns, tag)
        if unit is not False and (mine is None or unit in mine):
            return tag
    return None


def _tags_holding(home: Path, trunk: str | None, sha: str, globs: list[str]) -> list[str] | None:
    """The release tags `globs` names that hold commit `sha`, oldest created first, as `tag
    --contains` lists them, placed by position on the base branch's first-parent line (672 R16): a
    tag there holds every commit at or before it. From one tag listing and one `rev-list`, both
    kept by the memo; None when a tag's commit or `sha` isn't on the line, or can't be read, where
    only `tag --contains` can say."""
    fmt = "--format=%(refname:strip=2)%00%(*objectname)%00%(objectname)"
    listed = sdlc._git(home, "tag", "--list", *globs, "--sort=creatordate", fmt)
    line = sdlc._git(home, "rev-list", "--first-parent", trunk) if trunk else None
    if listed is None or not line:
        return None
    newest_first = line.splitlines()
    place = {c: i for i, c in enumerate(newest_first)}
    mine = [i for i, c in enumerate(newest_first) if c.startswith(sha)] if sha else []
    if len(mine) != 1:
        return None
    held = []
    for row in listed.splitlines():
        tag, peeled, target = (row.split("\x00") + ["", ""])[:3]
        at = place.get(peeled or target)
        if at is None:
            return None
        if at <= mine[0]:
            held.append(tag)
    return held


def _evidence(
    home: Path, commands: list[str], timeout: float | None = None, limit: int | None = None
) -> list[dict]:
    """Each evidence command's output, run from the repo root, one after another. Passed through
    unread: what it means is the host's, and the retrospective's to judge. A command that fails or
    hangs is a row saying so, never a failed retrospective. The limits are `EVIDENCE_TIMEOUT` and
    `EVIDENCE_LIMIT` unless given, read when it runs."""
    timeout = EVIDENCE_TIMEOUT if timeout is None else timeout
    limit = EVIDENCE_LIMIT if limit is None else limit
    rows = []
    for command in commands:
        row: dict = {"command": command, "exit": None, "output": "", "truncated": False}
        row["error"] = None
        try:
            # Output that isn't UTF-8 (a binary export, a stray byte) is replaced, not raised.
            # The host's command may move a ref, so no read kept before it is served after (429).
            with sdlc.git_memo_off():
                ran = subprocess.run(
                    sdlc._sh(command), cwd=home, capture_output=True, encoding="utf-8",
                    errors="replace", timeout=timeout, env=sdlc.host_env(),
                )  # fmt: skip
        except subprocess.TimeoutExpired:
            row["error"] = f"timed out after {timeout}s"
            rows.append(row)
            continue
        except OSError as e:
            row["error"] = str(e)
            rows.append(row)
            continue
        row["exit"] = ran.returncode
        row["output"] = ran.stdout[:limit]
        row["truncated"] = len(ran.stdout) > limit
        if ran.returncode != 0:
            why = ran.stderr.strip()[:500] or "no output"
            row["error"] = f"exited {ran.returncode}: {why}"
        rows.append(row)
    return rows


def _times(home: Path, commands: list[str]) -> dict:
    """The suite's run times, from `retro.test_times`: each command's JUnit XML report through
    `_evidence()` at `TIMES_TIMEOUT` and `TIMES_LIMIT`, read by `indicators.junit_times()`, every
    command's cases pooled. `unset` with no command, `failed` when none gave a case, else `ok`
    with the counts, the median and the `TOP` slowest, `slow` those at least `SLOW_OVER` times
    the median and `SLOW_LEAST` seconds, and `files`, the `TOP` files by seconds
    (`indicators.junit_files()`, 674 R5), and its `cases`, each `CASE_FIELDS`, which the JSON run
    keeps (811 R7) and never prints. Each command's row says what it gave, never its output."""
    if not commands:
        return {"state": "unset", "commands": []}
    rows, cases = [], []
    for ran in _evidence(home, commands, timeout=TIMES_TIMEOUT, limit=TIMES_LIMIT):
        row = {k: ran[k] for k in ("command", "exit", "error", "truncated")} | {"cases": None}
        if ran["truncated"] and not row["error"]:
            row["error"] = f"truncated at {TIMES_LIMIT} characters"
        if not row["error"]:
            read = indicators.junit_times(ran["output"])
            row["error"] = read["error"]
            if not read["error"]:
                row["cases"] = len(read["cases"])
                cases += read["cases"]
        rows.append(row)
    if not cases:
        return {"state": "failed", "commands": rows}
    timed = [c for c in cases if not c["skipped"] and c["seconds"] is not None]
    total = sum(c["seconds"] for c in timed)
    mid = statistics.median(c["seconds"] for c in timed) if timed else None
    slowest = _slowest(cases)
    slow = [
        r for r in slowest if mid and r["seconds"] >= SLOW_OVER * mid and r["seconds"] >= SLOW_LEAST
    ]
    return {
        "state": "ok",
        "commands": rows,
        "tests": len(cases),
        "skipped": sum(1 for c in cases if c["skipped"]),
        "untimed": sum(1 for c in cases if not c["skipped"] and c["seconds"] is None),
        "seconds": round(total, 3),
        "median": None if mid is None else round(mid, 3),
        "slowest": slowest,
        "slow": slow,
        "files": indicators.junit_files(cases),
        "cases": [{k: c[k] for k in CASE_FIELDS} for c in cases],
    }


def _slowest(cases: list[dict]) -> list[dict]:
    """The `indicators.TOP` slowest timed cases, each its id, file, seconds and share of every
    timed second, the most seconds first, then by id."""
    timed = [c for c in cases if not c["skipped"] and c["seconds"] is not None]
    total = sum(c["seconds"] for c in timed)
    ranked = sorted(timed, key=lambda c: (-c["seconds"], c["test"]))[: indicators.TOP]
    return [
        {"test": c["test"], "file": c["file"], "seconds": round(c["seconds"], 3),
         "share": round(c["seconds"] / total, 3)}
        for c in ranked
    ]  # fmt: skip


def _reader(home: Path, ref: str):
    """A reader of a file's text at `ref`: None when git can't show it. Read as UTF-8, any byte
    that isn't replaced, since a test file's bytes are the host's."""

    def read(path: str) -> str | None:
        shown = subprocess.run(
            ["git", "-C", str(home), "show", f"{ref}:{path}"],
            capture_output=True, encoding="utf-8", errors="replace", env=sdlc.git_env(),
        )  # fmt: skip
        return shown.stdout if shown.returncode == 0 else None

    return read


def _tests(home: Path, cfg: dict, lookback: tuple | None, cases: list | None = None) -> dict:
    """What the retrospective's `tests` holds: the suite's run times (`_times()`); the tests whose
    code moved without them over `lookback` (`_lookback()`), each test read as the base branch
    holds it, None without one, as with no base branch; whether a survey is `due`, when any
    test is slow or drifted, which the retro skill's end line reads (676 R14). `retro()` adds
    `failures`, the recorded gates the slowest tests and the guards failed in (`_failures()`, 811
    R10), on the run's one reading of the records (813 R9). The reading's test cases go to `cases`
    when given, for that and for the JSON run to keep (811 R7), and never into the block, which
    holds aggregates alone (674 R6)."""
    times = _times(home, cfg["retro"]["test_times"])
    named = times.pop("cases", None)
    if cases is not None and named:
        cases.extend(named)
    drifted = None
    if lookback is not None:
        _, rows, present = lookback
        read = _reader(home, cfg["git"]["base"])
        drifted = indicators.drifted_tests(rows, _kind(cfg), _skip(home), present, read)
    return {"times": times, "drifted": drifted, "due": bool(times.get("slow") or drifted)}


def _product(
    home: Path,
    cfg: dict,
    doc: dict,
    changes: list[dict],
    open_recs: list[dict],
    direction: dict,
    bases: dict[str, str | None],
    marked: dict[str, dict] | None = None,
) -> dict:
    """What the product pass counts: for each open outcome, the changes closed since the last
    retrospective that serve it and the open ones that do; the closed changes that name no outcome
    (`unlinked`, no `serves:` line, kept apart from a deliberate `none`) or say `none`, and those
    by their seeds' themes; the open outcomes nothing serves; the open changes still naming one a
    retrospective has struck (`stale`); and the direction doc's open goals and milestones that
    reach no open outcome (`uncited`). Then the evidence."""
    open_ids = [i["id"] for i in doc["items"] if i["status"] == "open"]
    struck = {i["id"] for i in doc["items"] if i["status"] != "open"}
    outcomes: dict[str, dict] = {o: {"closed": [], "open": []} for o in open_ids}
    for rec in changes:
        for o in rec["serves"] or []:
            if o in outcomes:
                moves = [m["text"] for m in rec["moves"] if o in m["ids"]]
                outcomes[o]["closed"].append(
                    {"change": rec["name"], "release": rec["release"], "moves": moves}
                )
    stale = []
    for r in open_recs:
        name = f"{r['id']}-{r['slug']}"
        for o in r.get("serves") or []:
            if o in outcomes:
                outcomes[o]["open"].append(name)
            elif o in struck:
                stale.append({"change": name, "outcome": o})
    return {
        "items": doc["items"],
        "problems": doc["problems"],
        "next_ids": doc["next_ids"],
        "outcomes": outcomes,
        "unlinked": [c["name"] for c in changes if c["serves"] is None],
        "none": [c["name"] for c in changes if c["serves"] == ["none"]],
        "unserved": [o for o, rows in outcomes.items() if not rows["closed"] and not rows["open"]],
        "stale": stale,
        "uncited": _uncited(direction["items"], doc["items"]),
        "none_themes": _none_themes(home, changes, bases, marked),
        "evidence": _evidence(home, cfg["retro"]["evidence"]),
    }


def _uncited(items: list[dict], outcomes: list[dict]) -> list[dict]:
    """The open goals and milestones, in the direction doc's order, whose citations reach no open
    outcome: a goal through the outcomes it ends with, a milestone through its `Serves:` line's
    outcomes and the outcomes of each goal it names, at whatever status. `why` is `none` when it
    reaches no outcome at all, `closed` when all it reaches is struck, and `unknown` when it names
    an id neither doc holds."""
    open_o = {o["id"] for o in outcomes if o["status"] == "open"}
    every_o = {o["id"] for o in outcomes}
    goals = {i["id"]: i for i in items if i["kind"] == "goal"}
    rows = []
    for item in items:
        # A proposed intent cites nothing: the change that opens it does (341 R2).
        if item["status"] != "open" or item["kind"] == "intent":
            continue
        reaches: list[str] = []
        unknown = False
        for ref in item["serves"]:
            if ref.startswith("G"):
                unknown |= ref not in goals
                cited = goals[ref]["serves"] if ref in goals else []
            else:
                cited = [ref]
            reaches += [o for o in cited if o not in reaches]
        unknown |= any(o not in every_o for o in reaches)
        if any(o in open_o for o in reaches):
            continue
        why = "unknown" if unknown else "closed" if reaches else "none"
        rows.append({
            "id": item["id"], "kind": item["kind"], "name": item["name"], "title": item["title"],
            "serves": item["serves"], "reaches": reaches, "why": why,
        })  # fmt: skip
    return rows


# ---------------------------------------------------------------- the register's history (590)

# What sorts before any time: a drop whose time won't parse.
_NEVER = datetime.min.replace(tzinfo=UTC)

# Each reading of the register's history a command made, by what it asked: opened by the
# outermost `_memoised` call and emptied when it ends, as `sdlc.git_memo()` is, so a retrospective
# asks GitHub each thing once. None outside one: each call reads afresh.
_HISTORY: dict | None = None


def _once(key: tuple, read):
    """`read()`, once a command under `_memoised`, else each call."""
    if _HISTORY is None:
        return read()
    if key not in _HISTORY:
        _HISTORY[key] = read()
    return _HISTORY[key]


def _when_of(at: str | None) -> datetime | None:
    """An ISO time as an aware instant (a naive one read as UTC), None when it won't parse."""
    try:
        when = datetime.fromisoformat(str(at))
    except (TypeError, ValueError):
        return None
    return when if when.tzinfo else when.replace(tzinfo=UTC)


def _backend_at(home: Path, ref: str | None) -> tuple[str, str | None]:
    """Where the register was at commit `ref`, as `sdlc._config_at()` reads the config there:
    `issues` or `file`, and why an `issues` there can't stand (`backend_problem()`), or None. A
    ref with no config, or one that won't parse, is the defaults', as `base_config()` reads one."""
    cfg = sdlc._config_at(home, ref) if ref else None
    cfg = cfg or {section: dict(keys) for section, keys in sdlc.CONFIG_KEYS.items()}
    if cfg["register"]["backend"] != "issues":
        return "file", None
    return "issues", sdlc.backend_problem(cfg)


def _spans(home: Path, cfg: dict, since: dict | None) -> tuple[list[dict], str | None]:
    """The window cut where the register moved (R1): each first-parent commit that touched the
    config and put the register somewhere else starts a span. Each span's `backend` and `why`
    (`_backend_at()`), `from` (a date) and `start` (an instant, None for all of history), `end`
    (the next span's `start`, None for now) and `commits`, the full shas of the window's commits
    in it; a span holding none of them, before a switch that is the window's first commit, is
    left out. Then the date of the first commit in the window that put it on issues, or None.
    The window's own edge is the retrospective's `counted_at`, else its counted commit's time,
    as `hosts_figures()` reads it."""
    trunk = cfg["git"]["base"]
    if not trunk:
        return [], None
    start = sdlc.window_start(since)
    span = f"{start}..{trunk}" if start else trunk
    log = sdlc._git(home, "log", "--first-parent", "--reverse", "--format=%H%x00%cI%x00%cs", span)
    rows = [line.split("\x00") for line in (log or "").splitlines() if line.count("\x00") == 2]
    rel = f"{sdlc.HOST_DIR}/config.toml"
    touched = set((sdlc._git(home, "log", "--first-parent", "--format=%H", span, "--", rel)
                   or "").split())  # fmt: skip
    backend, why = _backend_at(home, start) if start else ("file", None)
    if since:
        edge = since.get("counted_at") or sdlc._git(home, "show", "-s", "--format=%cI", start)
        day = since["date"]
    else:
        edge, day = None, rows[0][2] if rows else None
    spans = [{"backend": backend, "why": why, "from": day, "start": edge, "end": None,
              "commits": set()}]  # fmt: skip
    was, switched = backend, None
    for sha, at, day in rows:
        if sha in touched:
            backend, why = _backend_at(home, sha)
            if backend == "issues" and was != "issues" and switched is None:
                switched = day
            was = backend
            if backend != spans[-1]["backend"] or why != spans[-1]["why"]:
                if not spans[-1]["commits"]:
                    spans.pop()
                else:
                    spans[-1]["end"] = at
                spans.append({"backend": backend, "why": why, "from": day, "start": at,
                              "end": None, "commits": set()})  # fmt: skip
        spans[-1].setdefault("first", sha)
        spans[-1]["commits"].add(sha)
    return spans, switched


def _in_spans(at: str | None, spans: list[dict]) -> bool:
    """Whether the instant `at` falls in one of `spans`, from its `start` (all of history when
    None) up to its `end` (now when None). A time that won't parse is in none."""
    when = _when_of(at)
    if when is None:
        return False
    for s in spans:
        start, end = _when_of(s["start"]), _when_of(s["end"])
        if (s["start"] is None or (start is not None and when >= start)) and (
            s["end"] is None or (end is not None and when < end)
        ):
            return True
    return False


def _github_since(at: str | None) -> str | None:
    """An instant as GitHub's `since` takes it, `YYYY-MM-DDTHH:MM:SSZ`, or None."""
    when = _when_of(at)
    return when.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ") if when else None


def _register_history(home: Path, cfg: dict, since: dict | None) -> dict:
    """Where the register was in the window and what happened to it there (590): the one place
    the retrospective asks, read once a command (`_once()`). `spans` and `switched` (`_spans()`);
    `issues`, the spans on issues; `marks`, `register_github.history()` read once from the first
    issues span's start, or None with `why` it couldn't be (a span whose config can't stand, or
    GitHub unreadable); `edge`, the window's start as an instant; and, where `[git] land` is
    `"pr"`, `drops`, every change dropped with no commit (`_issue_drops()`, R14), or [] with
    `drops_why`. A file register landing locally reads nothing from GitHub (R2). The register's
    history is read span by span from where it was, git for a file and GitHub's marks for issues,
    and drops through a pull request back from their issues; an unreadable GitHub nulls what
    needed it, never zeroes it."""

    def read() -> dict:
        spans, switched = _spans(home, cfg, since)
        issues = [s for s in spans if s["backend"] == "issues"]
        out = {"spans": spans, "switched": switched, "issues": issues, "marks": None, "why": None,
               "drops": [], "drops_why": None}  # fmt: skip
        if since:
            start = sdlc.window_start(since)
            out["edge"] = since.get("counted_at") or sdlc._git(
                home, "show", "-s", "--format=%cI", start
            )
        if cfg["git"]["land"] == "pr":
            out["drops"], out["drops_why"] = _issue_drops(home, cfg)
        if issues:
            bad = next((s["why"] for s in issues if s["why"]), None)
            if bad:
                out["why"] = bad
            else:
                try:
                    out["marks"] = sdlc.register_github.history(
                        home, _github_since(issues[0]["start"])
                    )
                except OSError as e:
                    out["why"] = str(e)
        return out

    return _once(("history", str(home), sdlc.window_start(since)), read)


# The figures that need GitHub wherever a span is on issues, null with their reason while it
# can't be read (R18): a part read as the whole is the zero this exists to stop.
REGISTER_FIGURES = (
    "bugs.retired", "bugs.triaged", "bugs.reported", "register.filed", "register.retired",
)  # fmt: skip
RETIRE_PART_RE = re.compile(r"^Retire (.+)$")
REASON_LINE_RE = re.compile(r"^Reason (\S+): (\S+)\s*$", re.M)


def _file_register(home: Path, cfg: dict, spans: list[dict]) -> tuple[Counter, dict]:
    """What the file spans of the window filed, by kind, and retired, by kind then reason (R7),
    from git alone: an id is filed when a first-parent commit in a file span adds its heading
    to the register and the commit before its span's first didn't hold it (one `git log -p`);
    one is retired when a commit's subject says `Retire` it, its reason from `Sdlc-Retired:` for
    a bug, else from a `Reason <id>:` line, its kind from the register just before."""
    filed: Counter = Counter()
    retired: dict[str, Counter] = {}
    trunk = cfg["git"]["base"]
    files = [s for s in spans if s["backend"] == "file" and s.get("first")]
    if not trunk or not files:
        return filed, retired
    rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
    # From the first file span's first commit: the root's has no parent to start after.
    first = files[0]["first"]
    root = sdlc._git(home, "rev-parse", "--verify", "-q", f"{first}^") is None
    span = trunk if root else f"{first}^..{trunk}"
    known: dict[str, set[str]] = {}

    def held(s: dict) -> set[str]:
        if s["first"] not in known:
            before = sdlc._git(home, "show", f"{s['first']}^:{rel}") or ""
            known[s["first"]] = {e["id"] for e in sdlc.parse_entries(before)}
        return known[s["first"]]

    def span_of(sha: str) -> dict | None:
        return next((s for s in files if sha in s["commits"]), None)

    log = sdlc._git(home, "log", "--first-parent", "-m", "-p", "-U0", "--reverse",
                    "--format=%x1e%H", span, "--", rel) or ""  # fmt: skip
    seen: set[str] = set()
    for block in log.split("\x1e"):
        sha, _, diff = block.partition("\n")
        s = span_of(sha.strip())
        if s is None:
            continue
        for line in diff.splitlines():
            if not line.startswith("+## ["):
                continue
            for e in sdlc.parse_entries(line[1:]):
                if e["id"] not in seen and e["id"] not in held(s):
                    seen.add(e["id"])
                    filed[sdlc.entry_kind(e)] += 1
    log = sdlc._git(home, "log", "--first-parent", "--format=%x1e%H%x00%s%x00%B", span) or ""
    for block in log.split("\x1e"):
        sha, _, rest = block.strip("\n").partition("\x00")
        subject, _, body = rest.partition("\x00")
        ids = [
            i.strip() for part in subject.split("; ") if (m := RETIRE_PART_RE.match(part))
            for i in m.group(1).split(",") if i.strip()
        ]  # fmt: skip
        if not ids or span_of(sha) is None:
            continue
        bugs = (sdlc.metrics.parse_trailers(body) or {}).get("retired") or {}
        reasons = dict(REASON_LINE_RE.findall(body))
        before = {e["id"]: e for e in sdlc.parse_entries(sdlc._git(home, "show", f"{sha}^:{rel}")
                                                          or "")}  # fmt: skip
        for i in ids:
            if i in bugs:
                kind, reason = "bug", str(bugs[i].get("reason") or "unset")
            else:
                kind = sdlc.entry_kind(before[i]) if i in before else "unknown"
                reason = reasons.get(i, "unset")
            retired.setdefault(kind, Counter())[reason] += 1
    return filed, retired


def _issue_drops(home: Path, cfg: dict) -> tuple[list[dict], str | None]:
    """Every change dropped through a pull request (590 R14): each closed issue the tracker's
    `dropped_issues()` lists that `sdlc.issue_drop()` reads as one (closed as not planned, its
    body opening with a change's marker) and no `Drop` commit on the base branch records, which
    counts it already; ([], why) when the issues can't be read."""
    found = sdlc.tracker(home, cfg)
    lister = getattr(found, "dropped_issues", None)
    if lister is None:
        return [], (
            "a drop through a pull request is on its GitHub issue, and no GitHub tracker is set"
        )
    if away := found.unavailable():
        return [], f"GitHub can't be reached from here: {away}"
    issues, why = lister()
    if issues is None:
        return [], f"GitHub couldn't be read: {why}"
    committed = {d["name"] for d in sdlc.dropped_changes(home, None, cfg["git"]["base"])}
    drops = [d for d in map(sdlc.issue_drop, issues) if d and d["name"] not in committed]
    return sorted(drops, key=lambda d: d["drop_at"]), None


def _issue_dropped(home: Path, cfg: dict, since: dict | None, every: bool = False) -> list[dict]:
    """The changes dropped through a pull request after the window's start (all of them with
    `every`), each a copy, so a reader may change its own (R15)."""
    reading = _register_history(home, cfg, since)
    edge = None if every else _when_of(reading.get("edge"))
    return [
        {**d, "problems": list(d["problems"])}
        for d in reading["drops"]
        if edge is None or ((when := _when_of(d["drop_at"])) is not None and when > edge)
    ]


def register_view(home: Path, cfg: dict, since: dict | None, today: date) -> dict:
    """The JSON's `register` block: each span's `backend`, `from` and `to` (today for the last)
    and `switched` (R1); what the window `filed`, by kind, and `retired`, by kind then reason,
    git's for the file spans and GitHub's marks for the issues spans (R7); and `unmeasured`, each
    figure GitHub was needed for and couldn't give, by its reason, those figures null (R18)."""
    reading = _register_history(home, cfg, since)
    spans, why = reading["spans"], reading["why"]
    unread = bool(reading["issues"]) and reading["marks"] is None
    filed: Counter = Counter()
    retired: dict[str, Counter] = {}
    if not unread:
        filed, retired = _file_register(home, cfg, spans)
        marks = reading["marks"] or {"filed": {}, "retired": []}
        for f in marks["filed"].values():
            if _in_spans(f["at"], reading["issues"]):
                filed[f["kind"]] += 1
        for r in marks["retired"]:
            if _in_spans(r["at"], reading["issues"]):
                retired.setdefault(r["kind"], Counter())[r["reason"]] += 1
    return {
        "spans": [
            {
                "backend": s["backend"],
                "from": s["from"],
                "to": spans[k + 1]["from"] if k + 1 < len(spans) else today.isoformat(),
            }
            for k, s in enumerate(spans)
        ],  # fmt: skip
        "switched": reading["switched"],
        "filed": None if unread else dict(filed),
        "retired": None if unread else {k: dict(v) for k, v in retired.items()},
        "unmeasured": dict.fromkeys(REGISTER_FIGURES, why) if unread else {},
    }


def _marked(home: Path, cfg: dict, since: dict | None) -> dict[str, dict]:
    """Each entry GitHub's marks hold in the window, by id (`_register_history()`), {} with none:
    what `_register_at()` adds on issues."""
    return (_register_history(home, cfg, since)["marks"] or {}).get("entries") or {}


def _retired_on_github(home: Path, cfg: dict, since: dict | None):
    """What `_milestone_verdicts()` takes as `retired` (590 R12): with a span on issues, a reader
    of every entry a member retired there (`register_github.retired_ever()`), read once a command
    and only when called; [] when GitHub can't answer. None with no span on issues."""
    if not _register_history(home, cfg, since)["issues"]:
        return None

    def read() -> list[dict]:
        try:
            return sdlc.register_github.retired_ever(home)
        except OSError:
            return []

    return lambda: _once(("retired", str(home)), read)


def _register_at(
    home: Path, base: str | None, cache: dict[str, list[dict]], marked: dict | None = None
) -> list[dict]:
    """The register's entries as `base` held them, read once a base into `cache`; [] with no
    base. A base on issues (`_backend_at()`) has no register in git: the register now, and each
    entry `marked` (`_marked()`) holds that it doesn't (590 R9)."""
    if not base:
        return []
    if base not in cache:
        if _backend_at(home, base)[0] == "issues":
            now = sdlc.inbox_entries(home)
            have = {e["id"] for e in now}
            cache[base] = [*now, *(e for i, e in (marked or {}).items() if i not in have)]
        else:
            rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
            cache[base] = sdlc.parse_entries(sdlc._git(home, "show", f"{base}:{rel}") or "")
    return cache[base]


def _none_themes(
    home: Path, changes: list[dict], bases: dict[str, str | None], marked: dict | None = None
) -> list[dict]:
    """The closed changes serving no outcome, by the `Theme:` of the seeds their `idea:` names, as
    the register held them at each change's base: ship deletes a change's seeds on its branch, so
    the base is the last the base branch saw of them. A change counts once under each theme, and
    under `(no theme)` when none of its seeds has one. Rows by count, then theme; `recurring` at
    NONE_THEME_RECURS changes, never for `(no theme)`."""
    registers: dict[str, list[dict]] = {}
    grouped: dict[str, list[str]] = {}
    for rec in changes:
        if rec["serves"] != ["none"]:
            continue
        entries = _register_at(home, bases.get(rec["name"]), registers, marked)
        themes: list[str] = []
        for ref in sdlc.ideas_of(rec):
            for e in entries:
                theme = sdlc.ref_matches(ref, e) and sdlc.entry_theme(e)
                if theme and theme not in themes:
                    themes.append(theme)
        for theme in themes or [sdlc.NO_THEME]:
            grouped.setdefault(theme, []).append(rec["name"])
    return [
        {"theme": theme, "changes": names,
         "recurring": theme != sdlc.NO_THEME and len(names) >= NONE_THEME_RECURS}
        for theme, names in sorted(grouped.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    ]  # fmt: skip


# A landed change's work class, the first of these whose rule applies (`_work_class()`).
WORK_CLASSES = ("fix", "capability", "process", "debt")


# The guide's nit themes (`guide/process.md`, *Nits*): the plugin's own words for small debt.
DEBT_THEMES = ("docs", "refactor", "robustness", "tests", "style")


def _is_process(home: Path, cfg: dict, paths: list[str]) -> bool:
    """Whether every path a change touched, past the change folders and the register, is under
    `.sdlc/` or is the configured process, review or policy doc; at least one. Setup's record
    (`.sdlc/setup.json`) counts like any other `.sdlc/` path. git's quoted paths are unquoted and
    the docs compared `as_posix()`, so a non-ASCII name matches."""
    skip = {f"{sdlc.work_rel(home)}/{sdlc.INBOX}"}
    docs = {
        Path(rel).as_posix()
        for rel in (cfg["docs"][k] for k in ("process", "review", "policy"))
        if rel and not Path(rel).is_absolute()
    }
    own = [indicators._unquote(p) for p in paths]
    own = [p for p in own if not p.startswith(sdlc.CHANGE_FOLDERS) and p not in skip]
    return bool(own) and all(p.startswith(f"{sdlc.HOST_DIR}/") or p in docs for p in own)


def _work_class(rec: dict, seeds: list[dict], process: bool) -> dict:
    """A change's `{class, by, also}`: the first class in WORK_CLASSES whose rule applies, the
    signal that decided it, and the other classes whose rules applied too. All None (`also` [])
    when none does. `seeds` are the register's entries its `idea:` and `fixes:` name, as its base
    held them."""
    impact = rec.get("impact") or ""
    signals: list[tuple[str, str]] = []
    if rec.get("fixes"):
        signals.append(("fix", "fixes"))
    if rec.get("reworks"):
        signals.append(("fix", "reworks"))
    if any(sdlc.is_bug(e) for e in seeds):
        signals.append(("fix", "bug seed"))
    if impact in ("breaking", "minor"):
        signals.append(("capability", f"impact: {impact}"))
    if process:
        signals.append(("process", "process paths"))
    if any(sdlc.is_nit(e) for e in seeds):
        signals.append(("debt", "nit seed"))
    theme = next((t for e in seeds if (t := sdlc.entry_theme(e)) in DEBT_THEMES), None)
    if theme:
        signals.append(("debt", f"theme: {theme}"))
    if impact in ("patch", "none"):
        signals.append(("debt", f"impact: {impact}"))
    if not signals:
        return {"class": None, "by": None, "also": []}
    first, by = signals[0]
    return {"class": first, "by": by,
            "also": list(dict.fromkeys(c for c, _ in signals if c != first))}  # fmt: skip


def _work_mix(
    home: Path,
    cfg: dict,
    changes: list[dict],
    bases: dict[str, str | None],
    paths: dict[str, list[str]],
    marked: dict | None = None,
) -> dict:
    """Each change's `work`, set on its record, and the window's mix: `n` classed, `unmeasured`
    no rule classes, the count and share of each class against `n` (shares None at 0), and
    `mixed`, the changes more than one rule applied to."""
    registers: dict[str, list[dict]] = {}
    for rec in changes:
        refs = [*sdlc.ideas_of(rec), *(rec.get("fixes") or [])]
        entries = _register_at(home, bases.get(rec["name"]), registers, marked) if refs else []
        seeds = [e for e in entries if any(sdlc.ref_matches(r, e) for r in refs)]
        process = _is_process(home, cfg, paths.get(rec["name"]) or [])
        rec["work"] = _work_class(rec, seeds, process)
    counts = Counter(rec["work"]["class"] for rec in changes if rec["work"]["class"])
    n = sum(counts.values())
    return {
        "n": n,
        "unmeasured": len(changes) - n,
        "classes": {c: counts[c] for c in WORK_CLASSES},
        "shares": {c: round(counts[c] / n, 2) for c in WORK_CLASSES} if n else None,
        "mixed": sum(bool(rec["work"]["also"]) for rec in changes),
    }


def _tag_times(home: Path, cfg: dict) -> dict[str, str]:
    """Each release tag's creation time, ISO 8601, from one `for-each-ref`."""
    globs = dict.fromkeys(p["glob"] for p in sdlc.release_tag_patterns(cfg))
    fmt = "--format=%(refname:short)%00%(creatordate:iso-strict)"
    listed = sdlc._git(home, "for-each-ref", *(f"refs/tags/{g}" for g in globs), fmt) or ""
    return dict(line.split("\x00", 1) for line in listed.splitlines() if "\x00" in line)


def _time_to_users(home: Path, cfg: dict, since: dict | None, changes: list[dict]) -> dict:
    """How long users waited: the median days, to one place, from each change's `Close` to the
    first release tag holding it (0 for a tag made before it), over the `n` released. A change no
    release holds, or whose tag's time can't be read, is `unmeasured`, by reason under `why`,
    never zero days. `releases` is the release tags in the window."""
    times = _tag_times(home, cfg)
    gaps: list[float] = []
    why: Counter = Counter()
    for rec in changes:
        tag = rec["release"] if "release" in rec else _release_of(home, cfg, rec["sha"], rec)
        if not tag:
            why["unreleased"] += 1
            continue
        try:
            gap = datetime.fromisoformat(times[tag]) - datetime.fromisoformat(rec["close_at"])
        except (KeyError, TypeError, ValueError):
            why["no date"] += 1
            continue
        gaps.append(round(max(gap.total_seconds(), 0) / 86400, 1))
    return {
        "n": len(gaps),
        "median_days": round(statistics.median(gaps), 1) if gaps else None,
        "unmeasured": sum(why.values()),
        "why": dict(why),
        "releases": len(sdlc._release_tags(home, cfg, since)),
    }


# A follow-through verdict, in the order its counts are given.
FOLLOWED = ("done", "dropped", "carried", "vanished")


def _followed(rows: list[dict]) -> dict:
    """A kind's follow-through: `n` the rows scored, each verdict's count, and the rows."""
    counts = Counter(r["verdict"] for r in rows)
    return {"n": sum(counts[v] for v in FOLLOWED), **{v: counts[v] for v in FOLLOWED},
            "rows": rows}  # fmt: skip


def _seed_follow(
    home: Path,
    since: dict,
    trunk: str,
    changes: list[dict],
    missing: list[str],
    cfg: dict | None = None,
) -> dict | None:
    """The seeds the retrospective at `since` added to the register, each `done` (a change in the
    window names it), `dropped` (a `Retire` subject since names it), `carried` (still in the
    register) or `vanished`. None, and a line in `missing`, when its register can't be read. A
    retrospective on issues (`_backend_at()`) is read by `_issue_seed_follow()` (590 R11)."""
    if cfg is not None and _backend_at(home, since["sha"])[0] == "issues":
        return _issue_seed_follow(home, cfg, since, changes, missing)
    rel = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
    at = sdlc._git(home, "show", f"{since['sha']}:{rel}")
    if at is None:
        missing.append(f"the register at the retrospective ({rel})")
        return None
    before = sdlc._git(home, "show", f"{since['sha']}^:{rel}") or ""
    known = {e["id"] for e in sdlc.parse_entries(before)}
    retired = {e["id"] for e in sdlc.retired_entries(home, trunk, sdlc.window_start(since))}
    current = {e["id"] for e in sdlc.inbox_entries(home)}
    rows = []
    for e in sdlc.parse_entries(at):
        if e["id"] in known:
            continue
        by = next(
            (c["name"] for c in changes
             if any(sdlc.ref_matches(r, e) for r in [*sdlc.ideas_of(c), *(c.get("fixes") or [])])),
            None,
        )  # fmt: skip
        if by:
            rows.append({"id": e["id"], "verdict": "done", "change": by})
        else:
            verdict = (
                "dropped" if e["id"] in retired else "carried" if e["id"] in current else "vanished"
            )
            rows.append({"id": e["id"], "verdict": verdict})
    return _followed(rows)


def _done_by(e: dict, changes: list[dict]) -> str | None:
    """The change in `changes` whose `idea:` or `fixes:` names entry `e`, or None."""
    return next(
        (c["name"] for c in changes
         if any(sdlc.ref_matches(r, e) for r in [*sdlc.ideas_of(c), *(c.get("fixes") or [])])),
        None,
    )  # fmt: skip


def _issue_seed_follow(
    home: Path, cfg: dict, since: dict, changes: list[dict], missing: list[str]
) -> dict | None:
    """`_seed_follow()` for a retrospective on issues (590 R11): its seeds are the ids its
    commit's `Sdlc-Seeds:` line names (`none`, none), each `done` as on a file, `dropped` when a
    member retired it on GitHub since the window started (R5's), `carried` when the register
    holds it now, else `vanished`. None, and a line in `missing`, with no line (a retrospective
    from before it was written) or no reading of GitHub."""
    line = sdlc._git(home, "show", "-s", f"--format=%(trailers:key={SEEDS_TRAILER},valueonly)",
                     since["sha"])  # fmt: skip
    if not (line or "").strip():
        missing.append(
            f"the seeds the retrospective of {since['date']} filed on GitHub issues: its commit "
            f"has no {SEEDS_TRAILER} line"
        )
        return None
    reading = _register_history(home, cfg, since)
    if reading["marks"] is None:
        why = reading["why"] or "the register isn't on GitHub issues in this window"
        missing.append(f"the seeds' retirements on GitHub issues: {why}")
        return None
    ids = [i.strip() for i in line.replace("\n", ",").split(",")]
    ids = list(dict.fromkeys(i for i in ids if i and i != "none"))
    marks = reading["marks"]
    retired = {r["id"] for r in marks["retired"]}
    current = {e["id"]: e for e in sdlc.inbox_entries(home)}
    rows = []
    for ident in ids:
        e = current.get(ident) or marks["entries"].get(ident) or {"id": ident, "title": ""}
        if by := _done_by(e, changes):
            rows.append({"id": ident, "verdict": "done", "change": by})
        else:
            verdict = (
                "dropped" if ident in retired else "carried" if ident in current else "vanished"
            )
            rows.append({"id": ident, "verdict": verdict})
    return _followed(rows)


def _milestone_follow(
    home: Path, cfg: dict, since: dict, trunk: str, missing: list[str]
) -> dict | None:
    """The milestones open in the direction doc at `since`, each by the first that holds: struck
    now (`done` for Done, `dropped` for Dropped or Revised), gone from the doc (`vanished`), every
    grouped row closed, shipped or dropped (`done` with one closed or shipped, else `dropped`), an
    unknown change among them (`unmeasured`, in no count), else `carried`. None, and a line in
    `missing`, when that doc can't be read."""
    rel = cfg["docs"]["direction"]
    text = sdlc._git(home, "show", f"{since['sha']}:{rel}") if rel else None
    if text is None:
        missing.append(f"the direction doc at the retrospective ({rel or 'not configured'})")
        return None
    then = [
        i for i in sdlc.direction_items(text)["items"]
        if i["kind"] == "milestone" and i["status"] == "open"
    ]  # fmt: skip
    now = {i["id"]: i for i in sdlc.direction_items(sdlc._direction_text(home, cfg))["items"]}
    still = [now[i["id"]] for i in then if now.get(i["id"], {}).get("status") == "open"]
    open_names = [p.name for p in sdlc.change_dirs(home)]
    retired = _retired_on_github(home, cfg, since)
    grouped = (
        sdlc._milestone_verdicts(home, still, open_names, trunk, retired=retired) if still else {}
    )
    rows = []
    for item in then:
        cur = now.get(item["id"])
        found = grouped.get(item["id"]) or []
        if cur is None:
            verdict = "vanished"
        elif cur["status"] == "done":
            verdict = "done"
        elif cur["status"] in ("dropped", "revised"):
            verdict = "dropped"
        elif found and all(r["verdict"] in ("closed", "shipped", "dropped") for r in found):
            built = any(r["verdict"] in ("closed", "shipped") for r in found)
            verdict = "done" if built else "dropped"
        elif any(r["kind"] == "change" and r["verdict"] == "unknown" for r in found):
            verdict = "unmeasured"
        else:
            verdict = "carried"
        rows.append({"id": item["id"], "verdict": verdict})
    return _followed(rows)


# A direction doc that records its proposed intents, even none: the section's heading.
PROPOSED_HEADING_RE = re.compile(r"^## Proposed intents\s*$", re.M)


def _same_title(a: str, b: str) -> bool:
    """Two titles the same once a `NNN — ` lead is gone and case is folded: a question, never a
    link (341 R6)."""
    return sdlc.TITLE_ID_RE.sub("", a).strip().casefold() == b.strip().casefold()


def _intent_follow(
    home: Path, cfg: dict, since: dict, trunk: str, changes: list[dict], missing: list[str]
) -> dict | None:
    """The proposed intents open in the direction doc at `since`, each by the first that holds: a
    change closed in the window or open now names it on `proposed:` (`done`, with `change`), only
    a dropped one does, since `since` or open at `stage: dropped` (`dropped`, with `change`),
    struck now (`done` for Done, `dropped` for Dropped or Revised), gone from the doc
    (`vanished`), else `carried`. A change whose title matches but names no proposal is only a
    question, under `same_title`. None when that doc can't be read (`_milestone_follow()` says
    so), and None with one line in `missing` when it has neither the `## Proposed intents`
    heading nor an `I` line: a retrospective from before they were recorded (341 R5–R8)."""
    rel = cfg["docs"]["direction"]
    text = sdlc._git(home, "show", f"{since['sha']}:{rel}") if rel else None
    if text is None:
        return None
    items = sdlc.direction_items(text)["items"]
    if not PROPOSED_HEADING_RE.search(text) and not any(i["kind"] == "intent" for i in items):
        missing.append(f"the retrospective of {since['date']} didn't record its intent titles")
        return None
    then = [i for i in items if i["kind"] == "intent" and i["status"] == "open"]
    now = {i["id"]: i for i in sdlc.direction_items(sdlc._direction_text(home, cfg))["items"]}
    opened = [sdlc.load_change(p, home, {}, None) for p in sdlc.change_dirs(home)]
    opened = [{**r, "name": f"{r['id']}-{r['slug']}"} for r in opened]
    built = [*changes, *(r for r in opened if r["stage"] != "dropped")]
    dropped = [
        *sdlc.dropped_changes(home, sdlc.window_start(since), trunk),
        *_issue_dropped(home, cfg, since),
        *(r for r in opened if r["stage"] == "dropped"),
    ]
    rows = []
    for item in then:
        row: dict = {"id": item["id"], "title": item["title"]}
        by = next((c["name"] for c in built if item["id"] in c.get("proposed", [])), None)
        gave_up = next((c["name"] for c in dropped if item["id"] in c.get("proposed", [])), None)
        cur = now.get(item["id"])
        if by:
            row.update(verdict="done", change=by)
        elif gave_up:
            row.update(verdict="dropped", change=gave_up)
        elif cur is None:
            row["verdict"] = "vanished"
        elif cur["status"] == "done":
            row["verdict"] = "done"
        elif cur["status"] in ("dropped", "revised"):
            row["verdict"] = "dropped"
        else:
            row["verdict"] = "carried"
        alike = [
            c["name"] for c in built
            if item["id"] not in c.get("proposed", []) and _same_title(c["title"], item["title"])
        ]  # fmt: skip
        if alike:
            row["same_title"] = alike
        rows.append(row)
    return _followed(rows)


def _follow_through(home: Path, cfg: dict, since: dict | None, changes: list[dict]) -> dict:
    """Whether the last retrospective's plans were kept: its seeds, and the milestones and
    proposed intents open at it, `share` (done + dropped) over the `n` scored, `unmeasured` the
    milestones that couldn't be, and under `missing` each source that couldn't be read. With no
    earlier retrospective, every figure is null and `n` 0."""
    missing: list[str] = []
    if not since:
        return {"since": None, "n": 0, "share": None, "unmeasured": 0, "seeds": None,
                "milestones": None, "intents": None,
                "missing": ["no earlier retrospective to follow through on"]}  # fmt: skip
    trunk = cfg["git"]["base"]
    seeds = _seed_follow(home, since, trunk, changes, missing, cfg)
    milestones = _milestone_follow(home, cfg, since, trunk, missing)
    intents = _intent_follow(home, cfg, since, trunk, changes, missing)
    kinds = [k for k in (seeds, milestones, intents) if k]
    n = sum(k["n"] for k in kinds)
    kept = sum(k["done"] + k["dropped"] for k in kinds)
    unmeasured = sum(r["verdict"] == "unmeasured" for r in (milestones or {}).get("rows", []))
    return {"since": since["date"], "n": n, "share": round(kept / n, 2) if n else None,
            "unmeasured": unmeasured, "missing": missing, "seeds": seeds,
            "milestones": milestones, "intents": intents}  # fmt: skip


def value_band(
    home: Path,
    cfg: dict,
    since: dict | None,
    changes: list[dict],
    bases: dict[str, str | None],
    paths: dict[str, list[str]],
) -> dict:
    """The Value band's figures, the one function `retro()` and `retro_report()` both call: work
    mix (setting each change's `work`), time to users and follow-through."""
    return {
        "work_mix": _work_mix(home, cfg, changes, bases, paths, _marked(home, cfg, since)),
        "time_to_users": _time_to_users(home, cfg, since, changes),
        "follow_through": _follow_through(home, cfg, since, changes),
    }


# The totals a retrospective compares, as medians per tier and way of running.
COMPARED = (
    "elapsed", "agent", "response", "away", "blocked", "stops", "required", "prompts",
    "ship_runs", "reenter", "in", "cache_read", "out",
)  # fmt: skip


def _coverage(changes: list[dict], measured, why) -> dict:
    """A headline's reach over the window's `changes`: how many `measured(c)` holds for, of how
    many, `greyed` when that is under half; and `missing_because`, each other change counted under
    `why(c)`, so its counts sum to the changes not measured."""
    missing = Counter(why(c) for c in changes if not measured(c))
    n = len(changes) - sum(missing.values())
    return {
        "coverage": {"measured": n, "of": len(changes), "greyed": 2 * n < len(changes)},
        "missing_because": dict(missing),
    }


def _none_reason(coverage: object) -> str | None:
    """Why close measured a change from history alone: `Sdlc-Coverage: none: <reason>`'s reason,
    without the `key=value` words close appends after it (` lead=failed`, ` runtime=failed`);
    None when the coverage isn't `none:`."""
    text = str(coverage or "")
    if not text.startswith("none:"):
        return None
    # A key holds no `=`, so each word splits one way: no backtracking on `a=b=c` words.
    return re.sub(r"(\s+[^\s=]+=\S*)+$", "", text.removeprefix("none:")).strip()


# Why a closed change has no lead time, by the word close left in `Sdlc-Coverage` (`_lead_why()`).
LEAD_MISSING = {
    "lead=none": "no opened: line",
    "lead=bad-opened": "opened: unreadable",
    "lead=failed": "timing failed",
}


def _lead_why(c: dict) -> str:
    """Why a closed change has no `Sdlc-Lead`, from what its `Close` commit carries alone."""
    m = c.get("metrics")
    if not m:
        return "not measured at close"
    words = str(m.get("coverage") or "").split()
    return next((why for w, why in LEAD_MISSING.items() if w in words),
                "closed before lead time was recorded")  # fmt: skip


def _minutes_measured(c: dict) -> bool:
    """Whether close measured the person's time on a change from its transcripts: its totals,
    and no `none:` coverage, which is elapsed from history alone."""
    m = c.get("metrics") or {}
    return bool(m.get("totals")) and _none_reason(m.get("coverage")) is None


def _minutes_why(c: dict) -> str:
    """Why the person's minutes on a change weren't measured: the `none:` reason, or nothing at
    close."""
    return _none_reason((c.get("metrics") or {}).get("coverage")) or "not measured at close"


def _stop_target(totals: dict, allowance: int) -> int | None:
    """The stops a change was measured against: its own gates plus the allowance. A `Close`
    commit from before `allowance=` was recorded carries one flat `target=` for every change, so
    its target is worked out again from its own `required=` and today's allowance."""
    if "allowance" in totals:
        return totals.get("target")
    required = totals.get("required")
    return required + allowance if isinstance(required, int) else None


def _summary_group(c: dict) -> str:
    """The group `metrics_summary()` counts a measured change in: its tier and way of running."""
    return f"tier {c['tier']}, {c['metrics'].get('mode') or 'manual'}"


def metrics_summary(changes: list[dict], allowance: int | None = None) -> dict:
    """What the `Close` trailers of the changes in range add up to: per tier and way of running,
    the median of each total, its stop target and the stops over it, tokens and agent time per
    stage and role, and ship's findings. Changes close couldn't measure are counted, not guessed
    at. `allowance` defaults to the config's, read when called: `sdlc` isn't bound at load."""
    if allowance is None:
        allowance = sdlc.CONFIG_KEYS["metrics"]["stop_allowance"]

    def median(values: list) -> float | None:
        values = [v for v in values if isinstance(v, int)]
        return statistics.median(values) if values else None

    def over(totals: dict) -> int | None:
        target, stops = _stop_target(totals, allowance), totals.get("stops")
        return stops - target if isinstance(stops, int) and isinstance(target, int) else None

    captured = [c for c in changes if (c.get("metrics") or {}).get("totals")]
    groups: dict[str, dict] = {}
    for c in captured:
        m = c["metrics"]
        g = groups.setdefault(_summary_group(c), {"changes": [], "findings": _no_findings()})
        g["changes"].append(m)
        _add_findings(g["findings"], c.get("findings") or {})
    out: dict = {
        "captured": len(captured),
        "uncaptured": len(changes) - len(captured),
        **_coverage(changes, _minutes_measured, _minutes_why),
        "prompts": _prompt_report(captured),
        "extra": _extra_report(captured),
        "groups": {},
    }
    for key, g in groups.items():
        ms = g["changes"]
        stages = sorted({s for m in ms for s in m["stages"]}, key=sdlc.metrics.STAGES.index)
        roles = sorted({r for m in ms for r in m["roles"]})
        out["groups"][key] = {
            "changes": len(ms),
            "median": {
                **{k: median([m["totals"].get(k) for m in ms]) for k in COMPARED},
                "over": median([over(m["totals"]) for m in ms]),
            },
            "target": median([_stop_target(m["totals"], allowance) for m in ms]),
            "stages": {
                s: {
                    k: median([(m["stages"].get(s) or {}).get(k) for m in ms])
                    for k in ("elapsed", "agent", "response", "away", "gate", "extra", "cache_read")
                }
                for s in stages
            },
            "roles": {
                r: {
                    k: sum((m["roles"].get(r) or {}).get(k) or 0 for m in ms)
                    for k in ("runs", "agent", "cache_read", "out")
                }
                for r in roles
            },
            "findings": g["findings"],
            "in_change": _in_change_summary(ms, median),
        }
    return out


def _prompt_report(captured: list[dict]) -> dict:
    """The tool prompts across the window, from each `Close` commit's `Sdlc-Prompt` lines: each
    name's asks and rejections and how many changes it came from, most asked first, and how many
    changes ran in each permission mode. Only commits that carry `prompts=` are `recorded`: an
    older one's `permission=` counted questions and plan approvals, and is never read here."""
    names: dict[str, dict] = {}
    modes: Counter = Counter()
    recorded = 0
    for c in captured:
        m = c["metrics"]
        if not isinstance(m["totals"].get("prompts"), int):
            continue
        recorded += 1
        for mode in str(m["totals"].get("prompt_modes") or "-").split(","):
            modes[mode] += 1
        for name, p in (m.get("prompts") or {}).items():
            row = names.setdefault(name, {"asked": 0, "rejected": 0, "changes": 0})
            row["asked"] += p.get("asked") or 0
            row["rejected"] += p.get("rejected") or 0
            row["changes"] += 1
    ordered = dict(sorted(names.items(), key=lambda kv: (-kv[1]["asked"], kv[0])))
    return {"recorded": recorded, "names": ordered, "modes": dict(sorted(modes.items()))}


def _extra_report(captured: list[dict]) -> dict:
    """The extra stops across the window, from each `Close` commit's `Sdlc-Extra` lines: each
    kind's count and how many changes it came from, and the harness entries and other commands
    left out of the stops. Only commits that carry `harness=` on `Sdlc-Totals` are `recorded`: an
    older one counted those as `extra`, unclassified, and is never read here as none. Each skill's
    `after_gate` stops come from the `Sdlc-AfterGate` lines (`after_gate_by`); a recorded commit
    without them names no skill, and its `after_gate` stops are `after_gate_unnamed`."""
    kinds = {k: {"count": 0, "changes": 0} for k in sdlc.metrics.EXTRA_KINDS}
    by_skill: dict[str, dict] = {}
    recorded = harness = command = unnamed = 0
    for c in captured:
        m = c["metrics"]
        if not isinstance(m["totals"].get("harness"), int):
            continue
        recorded += 1
        harness += m["totals"]["harness"]
        command += m["totals"].get("command") or 0
        for kind, row in kinds.items():
            n = sum((s.get(kind) or 0) for s in (m.get("extra") or {}).values())
            row["count"] += n
            row["changes"] += 1 if n else 0
        named = m.get("after_gate") or {}
        if not named:
            unnamed += sum((s.get("after_gate") or 0) for s in (m.get("extra") or {}).values())
        for skill, fields in named.items():
            row = by_skill.setdefault(skill, {"count": 0, "changes": 0})
            row["count"] += fields.get("stops") or 0
            row["changes"] += 1
    return {
        "recorded": recorded, "kinds": kinds, "harness": harness, "command": command,
        "after_gate_by": dict(sorted(by_skill.items())), "after_gate_unnamed": unnamed,
    }  # fmt: skip


# The records `_records_at()` reads in one batch a change (672 R8): every path constant of
# `run_records` its readers pass to `show()`, by name, with the spec writer's two its
# `spec_counts()` reads as `read()`, and the hand gate's record, which `tune()` reads; ship's
# findings join them (`_record_paths()`). But the one record nothing writes since 642, which
# `run_records.py` alone may name (490 R4): it is read alone.
RECORD_NAMES = (
    "DECISION_FILE", "LEDGER_FILE", "CONFLICTS", "COSTS", "EJECTIONS", "MEND_CAUSES", "MENDED",
    "AUTOPILOT_NOTES", "LAND_STEP", "LAND_TRAIN", "STEP", "LAND_ACCEPT",
    "LAND_TIMES", "MACHINE_WAITS", "MACHINE_USE", "SPEC_DRAFT", "SPEC_SESSIONS", "HAND_GATE",
    "HELD",
)  # fmt: skip


def _record_paths() -> list[str]:
    """`RECORD_NAMES`' paths relative to a change's folder, with `findings.md`."""
    named = [getattr(sdlc.run_records, n) for n in RECORD_NAMES]
    return [*(p if isinstance(p, str) else p.as_posix() for p in named), sdlc.FINDINGS]


def _records_at(home: Path, rec: dict, listed: list[str] | None = None):
    """`show` and `listing` over a closed change's folder at its own commit, as
    `run_records` takes them: `show(rel)` the file `<folder>/<rel>`, or None; `listing(rel)`
    every path under `<folder>/<rel>`, one a line, relative to the folder, from `listed`, every
    path in the folder, when given (`_records_readers()`). The first `show` of a
    path in `_record_paths()` reads all of them in one `sdlc._blobs()` call, which the memo keeps
    for every later reading of the same change; any other path is read alone."""
    sha, folder = rec["sha"], f"{sdlc.work_rel(home)}/{rec['name']}"
    fixed: dict[str, str | None] = {}

    def show(rel: str) -> str | None:
        # A change dropped through a pull request has no commit here (590 R15): nothing to read.
        if not sha:
            return None
        if not fixed and rel in (paths := _record_paths()):
            read = sdlc._blobs(home, [f"{sha}:{folder}/{p}" for p in paths])
            fixed.update({p: read[f"{sha}:{folder}/{p}"] for p in paths})
        if rel in fixed:
            return fixed[rel]
        spec = f"{sha}:{folder}/{rel}"
        return sdlc._blobs(home, [spec])[spec]

    def listing(rel: str) -> str:
        if not sha:
            return ""
        if listed is not None:
            return "\n".join(p for p in listed if p.startswith(f"{rel}/"))
        listed_now = sdlc._git(home, "ls-tree", "-r", "--name-only", sha, f"{folder}/{rel}") or ""
        return "\n".join(path[len(folder) + 1 :] for path in listed_now.splitlines())

    return show, listing


def _folders_removed(home: Path, ref: str | None) -> dict[str, list[str]]:
    """Every path each `Close` on `ref`'s first-parent line removed from its change's folder, by
    the `Close` commit's full id, relative to the folder: the folder as the change's own commit
    held it, since close removes it whole. One `git log`; {} when git fails."""
    if not ref:
        return {}
    work = sdlc.work_rel(home)
    log = sdlc._git(
        home, "log", "--first-parent", "--no-renames", "--diff-filter=D", "--name-only", "-z",
        "--format=%x01%H", ref, "--", f"{work}/",
    ) or ""  # fmt: skip
    found: dict[str, list[str]] = {}
    paths: list[str] = []
    for token in log.split("\x00"):
        token = token.strip("\n")
        if token.startswith("\x01"):
            paths = found.setdefault(token[1:], [])
        elif token.startswith(f"{work}/"):
            paths.append(token[len(work) + 1 :])
    return found


def _records_readers(home: Path, recs: list[dict], ref: str | None):
    """`records_of(rec)`: `_records_at()`'s pair for each of `recs`, closed on `ref`, with every
    folder listed by one `git log` (`_folders_removed()`) and every record a run leaves
    (`_record_paths()`, the gate records and the costs) read in one `sdlc._blobs()` call, which
    `sdlc.git_memo()`, open around it, keeps for each `show`. A change the log doesn't list is
    read as `_records_at()` reads it alone."""
    removed = _folders_removed(home, ref)
    wanted = {*_record_paths(), sdlc.run_records.COSTS.as_posix()}
    listed: dict[str, list[str]] = {}
    specs = []
    for rec in recs:
        full = next((k for k in removed if rec.get("close_sha") and k.startswith(rec["close_sha"])),
                    None)  # fmt: skip
        if full is None or not rec.get("sha"):
            continue
        prefix = f"{rec['name']}/"
        mine = [p[len(prefix) :] for p in removed[full] if p.startswith(prefix)]
        listed[rec["name"]] = mine
        gates = [p for p in mine if _gate_path(p)]
        folder = f"{sdlc.work_rel(home)}/{rec['name']}"
        specs += [f"{rec['sha']}:{folder}/{p}" for p in (*wanted, *gates)]
    sdlc._blobs(home, specs)
    return lambda rec: _records_at(home, rec, listed.get(rec["name"]))


def _gate_path(rel: str) -> bool:
    parts = rel.split("/")
    hand = sdlc.run_records.HAND_GATE.as_posix()
    return (
        len(parts) == 2
        and parts[0] == "build"
        and (rel == hand or sdlc.run_records.gate_kind(parts[1]) is not None)
    )


def _share(part: int, n: int) -> float | None:
    """`part / n` to two places, or None when there is nothing to divide by."""
    return round(part / n, 2) if n else None


def _cost_why(c: dict, waste: bool = False) -> str:
    """Why a change's cost (174 R8), or with `waste` its waste (R9), isn't measured: no rows (by
    hand, or a factory run that recorded none), rows from before purposes, or rows with no
    dollars, which are never read as $0."""
    if c["rec"].get("source") == "issue":
        return "dropped through a pull request: unrecorded"
    if not c["rows"]:
        factory = (c["rec"].get("metrics") or {}).get("mode") == "factory"
        return "no agent runs recorded" if factory else "built by hand"
    if waste and c["untagged"]:
        return "runs recorded before purposes"
    return "no cost reported"


def _sums(rows: list[dict]) -> dict:
    """Rows' dollars (a row with none adds nothing), minutes and count."""
    return {
        "usd": round(sum(r["usd"] or 0 for r in rows), 4),
        "minutes": round(sum(r["minutes"] for r in rows), 4),
        "runs": len(rows),
    }


def _cost_group(group: list[dict]) -> dict:
    """A group of landed changes with dollars as `per_change` and `per_version` give it: its `n`,
    and the median and total of its dollars and agent-minutes."""
    usd, minutes = [c["usd"] for c in group], [c["minutes"] for c in group]
    return {
        "n": len(group),
        "usd": {"median": round(statistics.median(usd), 4), "total": round(sum(usd), 4)},
        "minutes": {
            "median": round(statistics.median(minutes), 4), "total": round(sum(minutes), 4),
        },
    }  # fmt: skip


def _plugin_version(rec: dict) -> str:
    """The plugin version a change was closed with, its `Sdlc-Runtime` `plugin=` (split on `,` as
    `_underneath_side()` splits it): the version at close alone, so a change that spanned an
    upgrade counts under the later one. One value is the version, more than one (a line close
    doesn't write) `mixed`, and none `unrecorded`."""
    m = rec.get("metrics") or {}
    ran = m.get("runtime") if isinstance(m.get("runtime"), dict) else {}
    found = {v for v in str(ran.get("plugin") or "").split(",") if v}
    return found.pop() if len(found) == 1 else "mixed" if found else "unrecorded"


def _version_order(version: str) -> tuple:
    """`per_version`'s order within a tier: versions by their numbers (1.9.0 before 1.10.0), then
    `mixed`, then `unrecorded`."""
    if version in ("mixed", "unrecorded"):
        return (1, version == "unrecorded", ())
    parts = re.split(r"[.+-]", version)
    return (0, False, tuple((0, int(p), "") if p.isdigit() else (1, 0, p) for p in parts))


def _rework_causes(weighed: list[dict]) -> dict:
    """`cost.waste.rework_causes` (344 R7): over the `weighed` changes with a rework run, each
    cause's (`run_records.REWORK_CAUSES`, in its order) dollars, minutes, runs, `rounds` (the
    distinct change and round sent back that gave it a share; a share sent back by no round
    counts in none) and changes, its dollars to six places as each share is, from
    `run_records.rework_causes()`'s shares; with `n` and coverage, a change measured when none
    of its rework is `unattributed`, else missing under the first of `REWORK_MISSING` its runs
    give."""
    fr = sdlc.run_records
    reworked = [c for c in weighed if any(c["causes"])]
    causes: dict[str, dict] = {}
    for cause in fr.REWORK_CAUSES:
        shares = [(c, s) for c in reworked for s in c["causes"] if s and cause in s["usd"]]
        if shares:
            causes[cause] = {
                # Six places, as each share is, so the causes add up to the rework part.
                "usd": round(sum(s["usd"][cause] for _, s in shares), 6),
                "minutes": round(sum(s["minutes"][cause] for _, s in shares), 4),
                "runs": len(shares),
                "rounds": len(
                    {(c["rec"]["name"], s["sent"]) for c, s in shares if s["sent"] is not None}
                ),
                "changes": len({c["rec"]["name"] for c, _ in shares}),
            }

    def unattributed(c: dict) -> list[str]:
        return [s["why"] for s in c["causes"] if s and "unattributed" in s["usd"]]

    def why(c: dict) -> str:
        said = unattributed(c)
        return next(w for w in fr.REWORK_MISSING if w in said)

    return {
        "causes": causes,
        "n": len(reworked),
        **_coverage(reworked, lambda c: not unattributed(c), why),
    }


def _cost(home: Path, changes: list[dict], dropped: list[dict]) -> dict:
    """The Cost pillar's figures (174 R7–R9), from each closed change's own commit and each
    dropped change's tip, through `run_records.spend_rows()` alone: dollars and agent-minutes
    per landed change by tier, over the landed changes with dollars, and by tier and the plugin
    version each was closed with (`per_version`, `_plugin_version()`); the waste share and its
    parts, over the changes (landed and dropped) with dollars and no row from before purposes;
    spend by role and model, every run; the waste's rework by cause (`_rework_causes()`, 344),
    over the same changes as the waste; the rows with no dollars (`unknown`) and with no purpose
    (`untagged`); and `changes`, each change's own, which `cmd_retro()` prints only with
    `--metrics`. Each figure carries its `n` and coverage, and is null, never 0, with nothing to
    divide by. `_landed` is each landed change's read (`rec`, `usd`, `rows`), which `by_way()`
    weighs and its callers pop. Read-only."""
    fr = sdlc.run_records
    read = []
    for rec, gone in [*((c, False) for c in changes), *((d, True) for d in dropped)]:
        show = _records_at(home, rec)[0]
        spent = fr.spend_rows(show, dropped=gone)
        rows = spent["rows"]
        known = [r["usd"] for r in rows if r["usd"] is not None]
        read.append({
            "rec": rec, "dropped": gone, "rows": rows, "untagged": spent["untagged"],
            "causes": fr.rework_causes(show, rows),
            "unknown": spent["unknown"], "usd": round(sum(known), 4) if known else None,
            "minutes": round(sum(r["minutes"] for r in rows), 4),
        })  # fmt: skip
    landed = [c for c in read if not c["dropped"]]
    per_change: dict[str, dict] = {}
    per_version: dict[str, dict] = {}
    for c in landed:
        if c["usd"] is not None:
            tier = str(c["rec"]["tier"])
            per_change.setdefault(tier, []).append(c)
            per_version.setdefault(tier, {}).setdefault(_plugin_version(c["rec"]), []).append(c)
    per_change = {tier: _cost_group(group) for tier, group in per_change.items()}
    per_version = {
        tier: {v: _cost_group(vs[v]) for v in sorted(vs, key=_version_order)}
        for tier, vs in per_version.items()
    }

    def weighed(c: dict) -> bool:
        return c["usd"] is not None and not c["untagged"]

    measured = [r for c in read if weighed(c) for r in c["rows"]]
    parts = {p: _sums([r for r in measured if r["part"] == p]) for p in fr.PARTS}
    lost = [r for r in measured if r["part"] in fr.WASTE]
    usd, of_usd = _sums(lost)["usd"], _sums(measured)["usd"]
    minutes, of_minutes = _sums(lost)["minutes"], _sums(measured)["minutes"]
    waste = {
        "usd": usd, "of_usd": of_usd, "share": _share(usd, of_usd),
        "minutes": minutes, "of_minutes": of_minutes, "minutes_share": _share(minutes, of_minutes),
        "n": sum(1 for c in read if weighed(c)), "parts": parts,
        **_coverage(read, weighed, lambda c: _cost_why(c, waste=True)),
        "rework_causes": _rework_causes([c for c in read if weighed(c)]),
    }  # fmt: skip

    def split(key: str) -> dict:
        names = sorted({r[key] for c in read for r in c["rows"]})
        return {
            name: {
                **_sums([r for c in read for r in c["rows"] if r[key] == name]),
                "changes": sum(1 for c in read if any(r[key] == name for r in c["rows"])),
            }
            for name in names
        }

    untagged = [r for c in read for r in c["rows"] if r["part"] == "untagged"]
    return {
        # Each landed change's dollars, for `by_way()`; its callers pop it before showing `cost`.
        "_landed": landed,
        "per_change": per_change,
        "per_version": per_version,
        **_coverage(landed, lambda c: c["usd"] is not None, _cost_why),
        "waste": waste,
        "by_role": split("role"),
        "by_model": split("model"),
        "unknown": sum(c["unknown"] for c in read),
        "untagged": {
            "runs": len(untagged),
            "usd": _sums(untagged)["usd"],
            "changes": sum(1 for c in read if c["untagged"]),
        },  # fmt: skip
        "changes": [
            {
                "name": c["rec"]["name"],
                "tier": c["rec"]["tier"],
                "state": "dropped" if c["dropped"] else "landed",
                "usd": c["usd"],
                "minutes": c["minutes"],
                "runs": len(c["rows"]),
                "parts": {
                    p: _sums([r for r in c["rows"] if r["part"] == p])["usd"]
                    for p in fr.PARTS
                    if any(r["part"] == p for r in c["rows"])
                },
            }
            for c in read
            if c["rows"]
        ],  # fmt: skip
    }


def _stop_order(counts: Counter, names: tuple[str, ...] = ()) -> dict:
    """`counts` as a dict, commonest first (290 R6): ties in `names`' order, then by name, and
    `unknown`, a mend recorded before its cause was, last whatever its count."""
    rank = {name: i for i, name in enumerate(names)}

    def key(item: tuple[str, int]) -> tuple:
        name, count = item
        return name == "unknown", -count, rank.get(name, len(rank)), name

    return dict(sorted(counts.items(), key=key))


def _autonomy(home: Path, changes: list[dict]) -> tuple[dict, list[str]]:
    """How often the window's factory changes needed the person, from the records each run left
    in its change's commit (`run_records.autonomy_counts()`), and a problem for each decision
    file no answer reads. A change built by hand counts only in `by_hand`: every figure is over
    the factory changes, carries its `n`, and is null, never 0, when `n` is 0."""
    problems: list[str] = []
    found = []
    for rec in changes:
        counts = sdlc.run_records.autonomy_counts(*_records_at(home, rec))
        if counts is not None:
            found.append((rec, counts))
        for rel in (counts or {}).get("unread") or []:
            problems.append(
                f"{rec['name']}: {rel} holds no answer the script reads, so its escalations "
                "aren't counted"
            )
    n = len(found)
    read = [c for _, c in found if not c["unread"]]
    esc = sum(c["escalations"] for c in read)

    def get(part: str, key: str) -> int:
        return sum((c.get(part) or {}).get(key, 0) for _, c in found)

    # Every look mark the person gave (465 R13): `seen` and `checked` before 465, `accepted`,
    # `filed` and `fixed` since.
    looked = sum(get("looks", k) for k in sdlc.run_records.LOOK_ASKED)
    asked = get("blocking", "answered") + get("defaults", "kept") + get("defaults", "changed")
    asked += looked
    ruled = get("defaults", "kept") + get("defaults", "changed")
    by = Counter(((rec.get("landed") or {}).get("by") or "shipped") for rec, _ in found)
    mends = get("mends", "build") + get("mends", "landing")
    # Autopilot's calls the person overturned (307): over the calls that stood or were.
    called = get("autopilot_calls", "stood") + get("autopilot_calls", "overturned")
    # The approver's settled calls the person overturned (693 R18), over those they were shown:
    # a change from before 693 carries neither mark, so it adds nothing to either.
    shown, turned = get("settled_calls", "shown"), get("settled_calls", "overturned")
    causes, roles = Counter(), Counter()
    # The never-run mends by role and their refused citations by shape (490 R13).
    never_roles, never_shapes, unshaped = Counter(), Counter(), 0
    # The questions by who raised them, in which round and why (442), over `asked`'s questions.
    asked_by = {"roles": Counter(), "rounds": Counter(), "reasons": Counter()}
    for _, c in found:
        causes.update(c.get("causes") or {})
        roles.update(c.get("roles") or {})
        never = c.get("never_ran") or {}
        never_roles.update(never.get("roles") or {})
        never_shapes.update(never.get("shapes") or {})
        unshaped += never.get("unshaped") or 0
        for split, counts in asked_by.items():
            counts.update(c.get(f"asked_{split}") or {})
    reasons = (*sdlc.run_records.QUESTION_REASONS, "other", "look")
    return {
        "factory": n,
        "by_hand": len(changes) - n,
        "escalations": {
            "total": esc,
            "changes": sum(1 for c in read if c["escalations"]),
            "per_change": _share(esc, len(read)),
            "n": len(read),
        },
        "asked": {
            "blocking": get("blocking", "answered"),
            "default": ruled,
            "look": looked,
            "per_change": _share(asked, n),
            "n": n,
            # A hand-built change asks the person nothing the records count (189 R11).
            "missing_because": {"built by hand": len(changes) - n} if len(changes) > n else {},
            "questions": asked,
            "by_role": _stop_order(asked_by["roles"]),
            "by_round": _stop_order(asked_by["rounds"], ("first", "later")),
            "by_reason": _stop_order(asked_by["reasons"], reasons),
        },
        "kept_default": {
            "kept": get("defaults", "kept"),
            "changed": get("defaults", "changed"),
            "rate": _share(get("defaults", "kept"), ruled),
            "n": ruled,
            "confirmed": get("defaults", "confirmed"),
            "settled": get("defaults", "settled"),
        },
        "overturned": {
            "count": turned if shown else None,
            "n": shown,
            "rate": _share(turned, shown),
            "unmeasured": None if shown else OVERTURNED,
        },
        "autopilot_overturned": {
            "overturned": get("autopilot_calls", "overturned"),
            "stood": get("autopilot_calls", "stood"),
            "n": called,
            "rate": _share(get("autopilot_calls", "overturned"), called),
            "unread": get("autopilot_calls", "unread"),
            "missing": AUTOPILOT_OVERTURN_MISSING,
        },
        "auto_landed": {
            "auto": by["auto"],
            "person": by["person"],
            # Autopilot's landings (216), apart from both: never the person's, never `auto`.
            "autopilot": by["autopilot"],
            "shipped": n - by["auto"] - by["person"] - by["autopilot"],
            "share": _share(by["auto"], n),
            "n": n,
        },
        "spurious_stops": {
            "build": get("mends", "build"),
            "landing": get("mends", "landing"),
            "changes": sum(1 for _, c in found if any(c["mends"].values())),
            "per_change": _share(mends, n),
            "n": n,
            # Each mend under every cause its record names (290): `unknown` before it was kept.
            "by_cause": _stop_order(causes, sdlc.run_records.MEND_CAUSE_NAMES),
            "by_role": _stop_order(roles),
            "never_ran": {
                "mends": sum(never_roles.values()),
                "by_role": _stop_order(never_roles),
                "by_shape": _stop_order(never_shapes, sdlc.run_records.NEVER_RAN_SHAPES),
                "unshaped": unshaped,
            },
        },
        "looks": {
            **{k: get("looks", k) for k in sdlc.run_records.LOOK_ASKED},
            "open": get("looks", "open"),
            "seen_share": _share(get("looks", "seen"), looked),
            "n": looked,
        },
        # The reviewers' findings that rest on an evidence record (642 R9), where a false claim
        # of a report is caught now that no citation is judged.
        "record_findings": {
            "count": sum(c.get("record_findings") or 0 for _, c in found),
            "changes": sum(1 for _, c in found if c.get("record_findings")),
            "n": n,
        },
    }, problems


# A spec's size as the retrospective groups it (240 R9), by its requirement count.
SPEC_BANDS = (("0", 0, 0), ("1-5", 1, 5), ("6-10", 6, 10), ("11-20", 11, 20), ("21+", 21, None))
# Each group figure: its name, and the `Sdlc-Spec` field whose share above 0 it gives.
SPEC_FIGURES = (
    ("revised", "revisions"), ("drifted", "drift"), ("untestable", "untestable"),
    ("escalated", "escalations_cited"), ("restarted", "restarts_cited"),
)  # fmt: skip


def _spec_band(n: object) -> str | None:
    if not isinstance(n, int) or isinstance(n, bool):
        return None
    return next(name for name, low, high in SPEC_BANDS if n >= low and (high is None or n <= high))


def _spec_group(rows: list[dict]) -> dict:
    """One group's figures: its `n`, then each `SPEC_FIGURES` share over the changes that recorded
    its field (its own `n`), and the median drift over those that recorded drift; null where that
    `n` is 0, never 0."""

    def known(field: str) -> list[int]:
        return [r[field] for r in rows if isinstance(r.get(field), int)]

    out: dict = {"n": len(rows)}
    for name, field in SPEC_FIGURES:
        values = known(field)
        out[name] = {"share": _share(sum(1 for v in values if v > 0), len(values)),
                     "n": len(values)}  # fmt: skip
    drift = known("drift")
    out["drift_median"] = {"median": statistics.median(drift) if drift else None, "n": len(drift)}
    return out


def spec_view(home: Path, changes: list[dict]) -> dict:
    """Where the window's Tier 2 specs failed (240 R8, R9): each closed Tier 2 change's
    `Sdlc-Spec` from its `Close` commit (`source: trailer`), or, with none, worked out from its
    own commit by close's own `spec_counts()`, with `sdlc.with_hand_spec()`'s drift for a spec
    written by hand (307), and `spec_line()` (`source: history`), never a 0
    for a change it can't read: one with no `spec.md` is under `missing_because`. Grouped by tier,
    requirement-count band (`SPEC_BANDS`) and model, each group `_spec_group()`; `where` counts the
    changes that failed at the yes (revised), in the build (an untestable requirement, or an
    escalation or restart citing one) and after the yes (drift). `changes` is each change's own
    row, which `retro` prints only with `--metrics`. Git reads alone."""
    rows, missing = [], Counter()
    for rec in changes:
        if str(rec.get("tier")) != "2":
            continue
        fields = ((rec.get("metrics") or {}).get("spec")) or None
        source = "trailer"
        if not isinstance(fields, dict):
            source = "history"
            try:
                show, listing = _records_at(home, rec)
                counts = sdlc.run_records.spec_counts(show, listing)
                folder = f"{sdlc.work_rel(home)}/{rec['name']}"
                counts = sdlc.with_hand_spec(counts, home, rec["sha"], folder)
                plan = show("plan.md")
                written = isinstance(plan, str) and not sdlc.unfilled_text(plan, "plan.md")
                line = sdlc.metrics.spec_line(show("spec.md"), counts, 2, written)
                fields = (sdlc.metrics.parse_trailers(line) or {}).get("spec") if line else None
                if fields is None:
                    missing["no spec.md"] += 1
                    continue
            except Exception:
                missing["unreadable"] += 1
                continue
        rows.append({"name": rec["name"], "source": source, "tier": str(rec.get("tier")),
                     **fields})  # fmt: skip

    def grouped(key) -> dict:
        groups: dict[str, list[dict]] = {}
        for r in rows:
            if (k := key(r)) is not None:
                groups.setdefault(k, []).append(r)
        return {k: _spec_group(v) for k, v in groups.items()}

    def failed(r: dict, *fields: str) -> bool:
        return any(isinstance(r.get(f), int) and r[f] > 0 for f in fields)

    return {
        "n": len(rows),
        "from_history": sum(1 for r in rows if r["source"] == "history"),
        "missing_because": dict(missing),
        "where": {
            "at_yes": sum(1 for r in rows if failed(r, "revisions")),
            "in_build": sum(
                1 for r in rows if failed(r, "untestable", "escalations_cited", "restarts_cited")
            ),
            "after_yes": sum(1 for r in rows if failed(r, "drift")),
            "n": len(rows),
        },
        "by_tier": grouped(lambda r: r["tier"]),
        "by_band": dict(
            sorted(
                grouped(lambda r: _spec_band(r.get("requirements"))).items(),
                key=lambda kv: [b[0] for b in SPEC_BANDS].index(kv[0]),
            )
        ),  # fmt: skip
        "by_model": grouped(lambda r: str(r["model"]) if r.get("model") else None),
        "changes": [{k: v for k, v in r.items() if k != "tier"} for r in rows],
    }


# The causes a train ejects for (`train.py`'s `_record_ejection()`), each counted, 0 included:
# `marshal` for a change the marshal put back (596 R15).
EJECT_CAUSES = ("gate", "review", "refusal", "stop", "patch", "marshal")


def _spread(values: list[float]) -> dict:
    """`values`' count, median and nearest-rank 85th percentile, each null with none."""
    ordered = sorted(values)
    return {
        "n": len(ordered),
        "median": round(statistics.median(ordered), 2) if ordered else None,
        "p85": _p85(ordered),
    }


# A change whose `Close` commit names no machine class (closed before `Sdlc-Machine`, or read only
# in part) is in this group alone, never guessed into a class (372 R9).
UNKNOWN_MACHINE = "unknown"

# A gate kind's pooled median moving by this share between two windows is a trend worth telling
# apart from a change in which machines did the work (372 R12).
MIX_MOVE = 0.2


def _machine_of(rec: dict | None) -> dict:
    """A record's `Sdlc-Machine` fields, or `{}` with none."""
    machine = ((rec or {}).get("metrics") or {}).get("machine")
    return machine if isinstance(machine, dict) else {}


def _class_of(rec: dict | None) -> str:
    """A record's machine class as written, or `UNKNOWN_MACHINE` with no `class=`."""
    cls = _machine_of(rec).get("class")
    return cls if isinstance(cls, str) and cls else UNKNOWN_MACHINE


def _cores_of(rec: dict | None) -> int | None:
    """A record's machine's cores, or None when its line named none."""
    cores = _machine_of(rec).get("cores")
    return cores if type(cores) is int and cores > 0 else None


def _classes(changes: list[dict]) -> dict:
    """The window's machine classes (372 R9): each class's facts, from its first change, and the
    changes closed on it. A change with no class counts in none."""
    out: dict = {}
    for rec in changes:
        cls = _class_of(rec)
        if cls == UNKNOWN_MACHINE:
            continue
        if cls not in out:
            m = _machine_of(rec)
            out[cls] = {k: m.get(k) for k in ("cores", "mem_gb", "arch")} | {"changes": 0}
        out[cls]["changes"] += 1
    return out


def _grouped(items: list[tuple[str, object]]) -> dict[str, list]:
    """`(group, item)` pairs as each group's items, in the order each group first appears, the
    unknown machine last."""
    groups: dict[str, list] = {}
    for group, item in items:
        groups.setdefault(group, []).append(item)
    return {g: groups[g] for g in sorted(groups, key=lambda g: g == UNKNOWN_MACHINE)}


def _by_class(items: list[tuple[str, object]], figure) -> dict | None:
    """`figure` over each group's items (372 R10), or None when the items span one group or
    none: a window on one machine keeps its figure as it was."""
    groups = _grouped(items)
    return {g: figure(mine) for g, mine in groups.items()} if len(groups) >= 2 else None


def _kind_attempts(read: list[dict], recs: list[dict] | None, kind: str) -> list[tuple]:
    """Each `kind` gate attempt over `read`, as `(group, (attempt, cores))` by its change's
    record in `recs` (each unknown without one)."""

    def kind_of(g: dict) -> list[str]:
        return [g["kind"]] + (["round_check"] if g["kind"] == "round" == g["scope"] else [])

    recs = recs if recs is not None else [None] * len(read)
    return [(_class_of(rec), (g, _cores_of(rec))) for c, rec in zip(read, recs, strict=True)
            for g in c["gates"] if kind in kind_of(g)]  # fmt: skip


def _gate_figure(attempts: list[tuple]) -> dict:
    tried = [g for g, _ in attempts]
    return {
        "seconds": _spread([g["seconds"] for g in tried if g["seconds"] is not None]),
        "wait": _spread([g["waited"] for g in tried if g["waited"] is not None]),
    }


# The gate kinds the pipeline gives figures for: `run_records.gate_kind()`'s, a patch round's and
# the slow gate's among them (619), and the round attempts that ran a round check (321).
GATE_KINDS = ("round", "land", "round_check", "patch", "build")


def _gate_spreads(read: list[dict], recs: list[dict] | None = None) -> dict:
    """The round and landing gates' attempts over `read` (each a factory change's counts), as their
    seconds and slot waits, `round_check`, the round attempts that ran a round check (321), apart,
    and `patch` and `build`, a patch round's gates and the slow gate's (619); an attempt without a
    `Waited:` line counts in `seconds` alone. With `recs`, each change's record, `core_seconds` is
    each attempt's seconds times its change's cores, over the attempts whose cores are known (372
    R11), and `by_class` the same figures per machine class when the attempts span two or more
    (R10). The round gates' `from_check` is how many attempts were taken from a `factory.py check`
    (559), whose time is the builder's own and in neither spread."""
    out = {}
    for kind in GATE_KINDS:
        attempts = _kind_attempts(read, recs, kind)
        core = [g["seconds"] * cores for _, (g, cores) in attempts
                if g["seconds"] is not None and cores]  # fmt: skip
        out[kind] = {**_gate_figure([a for _, a in attempts]), "core_seconds": _spread(core)}
        if kind == "round":
            out[kind]["from_check"] = sum(1 for _, (g, _) in attempts if g["source"] == "check")
        split = _by_class(attempts, _gate_figure)
        if split:
            out[kind]["by_class"] = split
    return out


def _gate_seconds(read: list[dict], recs: list[dict]) -> dict:
    """Each gate kind's attempt seconds by machine group, for `_mix_notes()`."""
    return {
        kind: {g: [a["seconds"] for a, _ in mine if a["seconds"] is not None]
               for g, mine in _grouped(_kind_attempts(read, recs, kind)).items()}
        for kind in GATE_KINDS
    }  # fmt: skip


def _move(now: list[float], last: list[float]) -> float | None:
    """How far `now`'s median moved from `last`'s, as a share of `last`'s, or None with either
    empty or nothing to divide by."""
    if not now or not last or not statistics.median(last):
        return None
    before = statistics.median(last)
    return (statistics.median(now) - before) / before


def _mix_notes(window: dict, previous: dict | None) -> list[dict]:
    """A note per gate kind whose pooled median moved by `MIX_MOVE` or more between the last
    window and this one, when either spans two or more machine groups (372 R12), from
    `_gate_seconds()` of each: the pooled move, each class's own move where it ran in both,
    `mix` true when no class moved that far the same way, and each group's share of the
    attempts in each window. With no class's move in both windows (the first window after the
    line, its last all unknown), `mix` is None: nothing says whether the mix made it. None with
    no last window."""
    if previous is None:
        return []
    notes = []
    for kind, now in window.items():
        last = previous.get(kind, {})
        if len(now) < 2 and len(last) < 2:
            continue
        pooled = _move([s for v in now.values() for s in v], [s for v in last.values() for s in v])
        if pooled is None or abs(pooled) < MIX_MOVE:
            continue
        moves = {g: _move(now[g], last[g]) for g in now if g in last and g != UNKNOWN_MACHINE}
        followed = any(m is not None and abs(m) >= MIX_MOVE and (m > 0) == (pooled > 0)
                       for m in moves.values())  # fmt: skip

        def shares(groups: dict) -> dict:
            total = sum(len(v) for v in groups.values())
            return {g: round(len(v) / total, 2) for g, v in groups.items() if v}

        compared = any(m is not None for m in moves.values())
        notes.append({
            "kind": kind, "pooled_move": round(pooled, 2),
            "classes": {g: None if m is None else round(m, 2) for g, m in moves.items()},
            "mix": (not followed) if compared else None,
            "shares": {"window": shares(now), "previous": shares(last)},
        })  # fmt: skip
    return notes


# The steps that wait for the machine (359 R10), a landing's build its own (360 R7), in the order
# the report names them; a step a row names that isn't one of them is told after them.
WAIT_STEPS = ("gate", "build", "check", "precheck", "accept", "agent")


def _wait_seconds(row: dict) -> float:
    return row["pool"] + row["memory"] + row["unknown"]


def _machine_waits(found: list[dict], recs: list[dict] | None = None) -> dict:
    """The factory changes' waits for the machine (359 R15), from the rows each committed
    (`pipeline_counts()`' `machine_waits`): `steps`, per step that waited, its waits and the
    spread of their seconds; `seconds`, the seconds by cause (`pool`, `memory`, `unknown`);
    `dominant`, `slots` or `memory`, whichever held the more, or `none` when neither did;
    `changes`, the changes that waited, of `n`, the factory changes; and `per_change`, the
    seconds over them, null with none. With `recs`, each change's record, a step's waits over
    two or more machine groups gain `by_class`, the same figures per group (372 R10)."""
    recs = recs if recs is not None else [None] * len(found)
    tagged = [(_class_of(rec), r) for c, rec in zip(found, recs, strict=True)
              for r in c["machine_waits"]]  # fmt: skip
    rows = [r for _, r in tagged]
    named = {r["step"] for r in rows}

    def figure(mine: list[dict]) -> dict:
        return {"waits": len(mine), "seconds": _spread([_wait_seconds(r) for r in mine])}

    steps = {}
    for step in [*WAIT_STEPS, *sorted(named - set(WAIT_STEPS))]:
        mine = [(g, r) for g, r in tagged if r["step"] == step]
        if mine:
            steps[step] = figure([r for _, r in mine])
            split = _by_class(mine, figure)
            if split:
                steps[step]["by_class"] = split
    seconds = {cause: round(sum(r[cause] for r in rows), 1) for cause in ("pool", "memory",
                                                                         "unknown")}  # fmt: skip
    dominant = (
        "none" if not seconds["pool"] and not seconds["memory"]
        else "slots" if seconds["pool"] >= seconds["memory"] else "memory"
    )  # fmt: skip
    total = sum(seconds.values())
    return {
        "steps": steps, "seconds": seconds, "dominant": dominant,
        "changes": sum(1 for c in found if c["machine_waits"]), "n": len(found),
        "per_change": _share(total, len(found)) if found else None,
    }  # fmt: skip


def _ratio(part: float, whole: float) -> float | None:
    """`part / whole` to two places, or None when there is nothing to divide by."""
    return round(part / whole, 2) if whole else None


def _use_figures(sums: dict) -> dict:
    """One step's `use_by_step()` sums as rates over its wall time (360 R13): `cores` used,
    `share` given, `slots` held, `ratio` (cores over share) and the largest `peak_mb`; and
    `cpu_per_run`, its CPU seconds over its runs, which no machine's size changes (372 R11)."""
    cores, share = _ratio(sums["cpu"], sums["wall"]), _ratio(sums["share_s"], sums["wall"])
    return {
        "runs": sums["runs"], "cores": cores, "share": share,
        "cpu_per_run": _ratio(sums["cpu"], sums["runs"]),
        "slots": _ratio(sums["slots_s"], sums["wall"]),
        "ratio": _ratio(cores, share) if cores is not None and share is not None else None,
        "peak_mb": sums["peak_kb"] // 1024 if sums["peak_kb"] is not None else None,
    }  # fmt: skip


def _machine_use(found: list[dict], recs: list[dict] | None = None) -> dict:
    """What the factory changes' heavy steps used of the machine (360 R13), from the rows each
    committed (`pipeline_counts()`' `machine_use`), summed by `run_records.use_by_step()`:
    `steps`, per step that ran, `_use_figures()` with `changes`, the changes it ran in, of `n`,
    the factory changes; and `changes`, those with any row. A change with no rows is unmeasured,
    never a use of 0. Steps are never summed into one another, so there is no total. With
    `recs`, each change's record, a step run on two or more machine groups gains `by_class`, the
    same figures per group (372 R10)."""
    records = sdlc.run_records
    recs = recs if recs is not None else [None] * len(found)
    rows = [r for c in found for r in c["machine_use"]]
    sums = records.use_by_step(rows)

    def figure(step: str):
        def of(changes: list[dict]) -> dict:
            mine = [r for c in changes for r in c["machine_use"] if r["step"] == step]
            ran = sum(1 for c in changes if any(r["step"] == step for r in c["machine_use"]))
            return {**_use_figures(records.use_by_step(mine)[step]), "changes": ran}

        return of

    steps = {}
    for step in [*WAIT_STEPS, *sorted(set(sums) - set(WAIT_STEPS))]:
        if step in sums:
            ran = sum(1 for c in found if any(r["step"] == step for r in c["machine_use"]))
            steps[step] = {**_use_figures(sums[step]), "changes": ran, "n": len(found)}
            mine = [(_class_of(rec), c) for c, rec in zip(found, recs, strict=True)
                    if any(r["step"] == step for r in c["machine_use"])]  # fmt: skip
            split = _by_class(mine, figure(step))
            if split:
                steps[step]["by_class"] = split
    return {"steps": steps, "changes": sum(1 for c in found if c["machine_use"]), "n": len(found)}


def _figure(values: list) -> dict:
    """`values`' median and how many: `{"median", "n"}`, the median null with none."""
    return {"median": _median(values), "n": len(values)}


def _gated(window: list[dict], landings: list[dict]) -> dict:
    """How the window's landings were gated (484 R12), from history alone: `kinds`, each of
    `metrics.LANDED_GATES` and `unknown` (a `Sdlc-Landed` without `gate=`, every landing from
    before) over `landings`, the changes a factory landing made, a run's alone; `alone`, the landed
    changes in a train of one (`TRAIN: 1 of 1`) of those with a train line, a train whose mate was
    ejected not among them; `seconds`, the median seconds of the landing gate attempts that ran,
    `check`'s and `land_rest`'s apart, a bisect's and a pull request gate's `pr_rest` in neither
    (564 R10, 708); `saved_s`, an estimate:
    `reused` times `check`'s median, plus `rest` times `check`'s less `land_rest`'s, null when a
    median it needs is unknown; and
    `ready_wait`'s median for the changes that landed alone and in trains of two or more, from
    `Sdlc-Lead`. `check`'s and `land_rest`'s medians are of attempts run here alone; `seconds`'
    `land_remote` is the full landing attempts a `land_remote` decided (`Remote:`, 572 R9)."""
    # A factory run's landings alone: a change built by hand counts nowhere here.
    landings = [c for c in landings if c["counts"] is not None]
    kinds = dict.fromkeys((*sdlc.metrics.LANDED_GATES, "unknown"), 0)
    for c in landings:
        kind = (c["rec"].get("landed") or {}).get("gate")
        kinds[kind if kind in kinds and kind != "unknown" else "unknown"] += 1
    landed = [c for c in window if c["counts"] is not None and c["counts"]["landed"]]
    sized = [c for c in landed if c["counts"].get("train_size") is not None]
    ran = [g for c in landed for g in c["counts"]["gates"]
           if g["kind"] == "land" and g["seconds"] is not None]  # fmt: skip
    # A bisected prefix's `bisect_check` runs a part of `check`, so it is neither (564 R10). An
    # attempt a remote decided ran elsewhere, its time mostly a wait on the runners, so `check`'s
    # median, and the estimate made from it, stay local runs' (572 R9).
    here = [g for g in ran if g.get("remote") is None]
    check = [g["seconds"] for g in here if g["scope"] not in ("land_rest", "bisect", "pr_rest")]
    rest = [g["seconds"] for g in here if g["scope"] == "land_rest"]
    remote = [g["seconds"] for g in ran
              if g.get("remote") == "land_remote" and g["scope"] == "full"]  # fmt: skip
    full, part = _median(check), _median(rest)
    used = kinds["reused"] + kinds["rest"]
    if full is None or (kinds["rest"] and part is None):
        saved = None
    else:
        saved = kinds["reused"] * full + kinds["rest"] * (full - (part or 0))

    def waits(group: list[dict]) -> list:
        leads = [((c["rec"].get("metrics") or {}).get("lead") or {}) for c in group]
        return [lead["ready_wait"] for lead in leads
                if isinstance(lead.get("ready_wait"), (int, float))]  # fmt: skip

    alone = [c for c in sized if c["counts"]["train_size"] == 1]
    trains = [c for c in sized if c["counts"]["train_size"] >= 2]
    return {
        "kinds": {**kinds, "n": len(landings)},
        "alone": {"changes": len(alone), "n": len(sized)},
        "seconds": {
            "check": _figure(check),
            "land_rest": _figure(rest),
            "land_remote": _figure(remote),
        },  # fmt: skip
        "saved_s": {"estimate": saved, "n": used},
        "ready_wait": {"alone": _figure(waits(alone)), "trains": _figure(waits(trains))},
    }


# How many steps the running count of what would have cleared takes at most (817 R9).
CLEARING_STEPS = 7


def _clearing(recorded: list[list[str]]) -> list[dict]:
    """The running count of what would have cleared (817 R9), over the changes `recorded`, each
    the signal kinds its landing recorded; a change that raised none is never in it. Starting with
    no kind removed, each step removes the kind whose removal leaves the most of them with nothing
    raised, a tie going to the kind earlier in `LANDED_SIGNALS`; where no one kind clears another,
    the pair of standing kinds that clears the most, ties by the first kind's order then the
    second's, as one step. Each step is `{kinds, cleared}`, `cleared` the running total. It stops
    after `CLEARING_STEPS` steps, once every change is cleared, or once nothing more clears."""
    left = [set(kinds) for kinds in recorded if kinds]
    removed: set[str] = set()
    steps: list[dict] = []
    cleared = 0

    def clears(kinds: tuple[str, ...]) -> int:
        gone = removed | set(kinds)
        return sum(1 for s in left if s <= gone)

    while len(steps) < CLEARING_STEPS and cleared < len(left):
        standing = [k for k in sdlc.metrics.LANDED_SIGNALS
                    if k not in removed and any(k in s for s in left)]  # fmt: skip
        tries = [(k,) for k in standing]
        best = max(tries, key=clears, default=None)
        if best is None or clears(best) <= cleared:
            pairs = [(a, b) for i, a in enumerate(standing) for b in standing[i + 1 :]]
            best = max(pairs, key=clears, default=None)
            if best is None or clears(best) <= cleared:
                break
        removed |= set(best)
        cleared = clears(best)
        steps.append({"kinds": list(best), "cleared": cleared})
    return steps


def _signals(landings: list[dict], cases: bool = True) -> dict:
    """What made the window's factory landings ask (817 R9), from each `Sdlc-Landed` line's
    `signals=` (`metrics.landed_signals()`), over the same landings `_gated()` counts: `raised`,
    each of `metrics.LANDED_SIGNALS` by how many changes recorded it, `cases` only where the repo
    has skills' cases (`cases`, `sdlc.has_cases()`, 170 R11); `clearing`, the running count
    (`_clearing()`); `none`, those recorded with no signal; `unrecorded`, a line without the field,
    `unknown` or a word the kinds don't hold, every landing from before among them, never none;
    and `n`."""
    landings = [c for c in landings if c["counts"] is not None]
    read = [sdlc.metrics.landed_signals(c["rec"].get("landed")) for c in landings]
    recorded = [kinds for kinds in read if kinds is not None]
    return {
        "raised": {
            k: sum(k in kinds for kinds in recorded)
            for k in sdlc.metrics.LANDED_SIGNALS
            if cases or k != "cases"
        },
        "clearing": _clearing(recorded),
        "none": sum(1 for kinds in recorded if not kinds),
        "unrecorded": len(read) - len(recorded),
        "n": len(landings),
    }


def _accepts(window: list[dict]) -> dict:
    """The acceptance checks' times over `window`'s factory changes (619): `seconds`, each check
    line's that recorded them, and `untimed`, those from before they were kept, in no figure;
    `step`, the landing's `checks` steps' seconds; and `slowest`, the `indicators.TOP` checks by
    their median, each by `change` and `name`, with its `n`."""
    by_check: dict[tuple[str, str], list[float]] = {}
    untimed = 0
    for c in window:
        for check in c["counts"]["check_times"] if c["counts"] is not None else []:
            if check["seconds"] is None:
                untimed += 1
            else:
                by_check.setdefault((c["rec"]["name"], check["name"]), []).append(check["seconds"])
    ranked = sorted(
        ({"change": change, "name": name, "median": round(statistics.median(values), 2),
          "n": len(values)} for (change, name), values in by_check.items()),
        key=lambda r: (-r["median"], r["change"], r["name"]),
    )  # fmt: skip
    return {
        "seconds": _spread([s for values in by_check.values() for s in values]),
        "untimed": untimed,
        "step": _spread(
            [s for c in window if c["counts"] is not None for s in c["counts"]["check_steps"]]
        ),
        "slowest": ranked[: indicators.TOP],
    }


def _pipeline_memo(home: Path):
    """`counts(rec)`: a closed change's `run_records.pipeline_counts()`, read once a change however
    many readers ask (nit 2026-12-26-12): `report_figures()` hands one to `_pipeline()` and to
    `bugs_retro()`'s `by_panel`, and each makes its own when called alone."""
    seen: dict[tuple[str, str], object] = {}

    def counts(rec: dict):
        key = (rec["name"], rec["sha"])
        if key not in seen:
            seen[key] = sdlc.run_records.pipeline_counts(*_records_at(home, rec))
        return seen[key]

    return counts


def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None, counts=None) -> dict:
    """Where the pipeline spends time and takes risks (175), from the records each factory run
    left in its change's commit (`run_records.pipeline_counts()`) and its `Sdlc-Landed`: the
    gates' seconds and slot waits, this window and the one before (`previous`, None with no
    retrospective before it); the red-gate rate per build; the landing's gates, ejections,
    bisections, base moves, accept stops and conflicts, over the changes a factory landing made;
    the acceptance checks' times (`accepts`, 619);
    the share of runs at full depth; the landings with paths no review read; and `round_check`
    (321), over the landed changes whose round gate ran a round check, those a landing's gate
    then ejected: an upper bound on the round check's misses, since a train's prefix can fail on
    two changes meeting as well as on a test it skipped. A change built by hand counts only in
    `by_hand`, and in `classes` and `unknown`, which count every change; every figure carries
    its `n` and is null, never 0, with nothing to divide by. Mends are
    `autonomy.spurious_stops`', never counted twice. `changes`, each change's own figures, is
    printed only with `--metrics`. Each change's machine is its `Close` commit's
    `Sdlc-Machine` class (372): `classes` lists them, `unknown` counts the changes with none, the
    duration figures split by class only when mixed, and `gates.mix` notes a trend the machine
    mix may have made (`_mix_notes()`). `counts` is `_pipeline_memo()`'s, one made here without
    it. Read-only."""
    counts = counts or _pipeline_memo(home)
    window = [{"rec": rec, "counts": counts(rec)} for rec in changes]
    found = [c["counts"] for c in window if c["counts"] is not None]
    recs = [c["rec"] for c in window if c["counts"] is not None]
    before, before_seconds = None, None
    if previous is not None:
        read = [(counts(rec), rec) for rec in previous]
        last = [(c, rec) for c, rec in read if c is not None]
        before = _gate_spreads([c for c, _ in last], [rec for _, rec in last])
        before_seconds = _gate_seconds([c for c, _ in last], [rec for _, rec in last])

    builds = [red for c in found for red in c["builds"]]

    def landed(c: dict) -> bool:
        return c["counts"] is not None and c["counts"]["landed"]

    lands = [c["counts"] for c in window if landed(c)]
    n = len(lands)
    land_gates = sum(1 for c in lands for g in c["gates"] if g["kind"] == "land")
    causes = {cause: 0 for cause in EJECT_CAUSES}
    for c in lands:
        for cause, k in c["ejections"].items():
            causes[cause] = causes.get(cause, 0) + k
    bisected = {
        (commit, file) for c in lands for prefix, verdict, commit, file in c["train_gates"]
        if verdict == "FAIL" and prefix > 1
    }  # fmt: skip
    moves = [c["moves"] for c in lands if c["moves"] is not None]
    deep = [c["depth"] for c in found if c["depth"] is not None]

    def by_landing(c: dict) -> bool:
        return ((c["rec"].get("landed") or {}).get("by")) in ("auto", "person", "autopilot")

    def recorded(c: dict) -> bool:
        value = (c["rec"].get("landed") or {}).get("unreviewed")
        return value == "unknown" or isinstance(value, int)

    scoped = [c for c in lands if c["scoped"]]
    missed = [c for c in scoped if c["gate_ejections"]]
    machine = _machine_waits(found, recs)
    landings = [c for c in window if by_landing(c)]
    gated = _gated(window, landings)
    said = [c["rec"]["landed"]["unreviewed"] for c in landings if recorded(c)]
    paths = [v for v in said if isinstance(v, int) and v > 0]
    return {
        "factory": len(found),
        "by_hand": len(changes) - len(found),
        "classes": _classes(changes),
        "unknown": sum(1 for rec in changes if _class_of(rec) == UNKNOWN_MACHINE),
        "gates": {
            "window": _gate_spreads(found, recs),
            "previous": before,
            "mix": _mix_notes(_gate_seconds(found, recs), before_seconds),
        },
        "round_check": {
            "changes": len(scoped),
            "missed": len(missed),
            "ejections": sum(c["gate_ejections"] for c in scoped),
            "rate": _share(len(missed), len(scoped)),
            "n": len(scoped),
        },
        "machine": machine,
        "use": _machine_use(found, recs),
        "accepts": _accepts(window),
        "red_gate": {
            "builds": len(builds),
            "red": sum(builds),
            "rate": _share(sum(builds), len(builds)),
            "n": len(builds),
        },  # fmt: skip
        "landing": {
            "n": n,
            **_coverage(
                window,
                landed,
                lambda c: "built by hand" if c["counts"] is None else "no landing record",
            ),  # fmt: skip
            "gates": {"total": land_gates, "per_change": _share(land_gates, n)},
            "ejections": {
                **causes,
                "total": sum(causes.values()),
                "changes": sum(1 for c in lands if c["ejections"]),
            },  # fmt: skip
            "bisections": {"total": len(bisected), "per_change": _share(len(bisected), n)},
            "base_moves": {
                "total": sum(moves),
                "per_change": _share(sum(moves), len(moves)),
                "changes": sum(1 for m in moves if m),
            },  # fmt: skip
            "accept_stops": {
                "total": sum(c["accepts"] for c in lands),
                "changes": sum(1 for c in lands if c["accepts"]),
                "per_change": _share(sum(c["accepts"] for c in lands), n),
            },
            "conflicts": {
                "landing": sum(c["resolves"] for c in lands),
                "ship": sum(c["conflicts"] for c in lands),
            },
            "gated": gated,
            "signals": _signals(landings, sdlc.has_cases(home)),
        },
        "depth": {
            "full": deep.count("full"),
            "light": deep.count("light"),
            "share": _share(deep.count("full"), len(deep)),
            "n": len(deep),
            **_coverage(found, lambda c: c["depth"] is not None, lambda c: "depth not recorded"),
        },  # fmt: skip
        "unreviewed": {
            "with_paths": len(paths),
            "paths": sum(paths),
            "unknown": sum(1 for v in said if v == "unknown"),
            "none": sum(1 for v in said if v == 0),
            "n": len(said),
            **_coverage(landings, recorded, lambda c: "unreviewed not recorded"),
        },  # fmt: skip
        "changes": [
            {
                "name": c["rec"]["name"],
                "gates": {
                    kind: sum(1 for g in c["counts"]["gates"] if g["kind"] == kind)
                    for kind in ("round", "land")
                },
                "red_builds": sum(c["counts"]["builds"]),
                "landed": c["counts"]["landed"],
                "moves": c["counts"]["moves"],
                "ejections": c["counts"]["ejections"],
                "accepts": c["counts"]["accepts"],
                "resolves": c["counts"]["resolves"],
                "conflicts": c["counts"]["conflicts"],
                "depth": c["counts"]["depth"],
                "unreviewed": (c["rec"].get("landed") or {}).get("unreviewed"),
                "machine_wait": round(
                    sum(_wait_seconds(r) for r in c["counts"]["machine_waits"]), 1
                ),  # fmt: skip
                "use": {
                    step: _use_figures(sums)
                    for step, sums in sdlc.run_records.use_by_step(
                        c["counts"]["machine_use"]
                    ).items()
                },
            }
            for c in window
            if c["counts"] is not None
        ],
    }


def _no_findings() -> dict:
    """What a group's ship findings add up to before any change is counted."""
    return {
        "important": 0, "nit": 0, "preexisting": 0,
        "passes": dict.fromkeys(sdlc.FINDING_PASSES, 0),
        "dispositions": {d: dict.fromkeys(sdlc.FINDING_PASSES, 0) for d in sdlc.COUNTED},
        "answered": 0,
        "fresh": 0, "fresh_wrong": 0, "fresh_counted": 0,
    }  # fmt: skip


def _add_findings(total: dict, found: dict) -> None:
    """Add one change's `Sdlc-Findings` to `total`. Counts add whatever the trailer's age; its
    dispositions add only when it carries them, and `answered` counts those changes, so a
    trailer from before dispositions is unknown there, never zero."""
    for k in ("important", "nit", "preexisting"):
        total[k] += found.get(k) if isinstance(found.get(k), int) else 0
    for p in sdlc.FINDING_PASSES:
        total["passes"][p] += found.get(p) if isinstance(found.get(p), int) else 0
    # The fresh reviewer's count, only from trailers that carry it, as `fresh_counted` says.
    if isinstance(found.get("fresh"), int):
        total["fresh_counted"] += 1
        total["fresh"] += found["fresh"]
        total["fresh_wrong"] += found.get("fresh_wrong") or 0
    if not all(d in found for d in sdlc.COUNTED):
        return
    total["answered"] += 1
    for d in sdlc.COUNTED:
        # `fixed=correctness:2` reads as a dict, `fixed=0` as 0, and a lone `pass:n` as a dict.
        by = found[d] if isinstance(found[d], dict) else {}
        for p in sdlc.FINDING_PASSES:
            total["dispositions"][d][p] += by.get(p) or 0


def _in_change_summary(ms: list[dict], median) -> dict:
    """Rework within the changes of one group: how often each stage went through first time, the
    share of changes where every stage seen did, the median of each rework count, and what spikes
    cost. Retro's own `rework` (a later change fixing this one) is another measure."""
    happy = [m["happy"] for m in ms if m.get("happy")]
    first_time = {}
    # A ship that stopped only for its own review's findings (`fixed`) went through first time; a
    # trailer from before that value has only yes and no, read as they always were.
    for stage in sdlc.metrics.HAPPY_STAGES:
        marks = [h.get(stage) for h in happy if h.get(stage) in ("yes", "fixed", "no")]
        if marks:
            first_time[stage] = round(sum(m != "no" for m in marks) / len(marks), 2)
    ships = [h.get("ship") for h in happy if h.get("ship") in ("yes", "fixed", "no")]
    judged = [h for h in happy if h.get("of")]
    done = [m["rework"] for m in ms if m.get("rework")]
    spikes = [m["spike"] for m in ms if m.get("spike")]
    return {
        "first_time": first_time,
        "ship_fixed": round(ships.count("fixed") / len(ships), 2) if ships else None,
        "all_first": (
            round(sum(1 for h in judged if h["first"] == h["of"]) / len(judged), 2)
            if judged
            else None
        ),
        "rework": {
            k: median([d.get(k) for d in done]) for k in sorted({k for d in done for k in d})
        },
        "spike": {
            "changes": len(spikes),
            **{k: sum(s.get(k) or 0 for s in spikes) for k in ("segments", "agent", "edits")},
        },
    }


# What a dropped change's trailers add up to: the time and tokens spent on work that didn't ship.
DROPPED_COST = ("elapsed", "agent", "in", "cache_read", "out")


def dropped_cost(dropped: list[dict]) -> dict:
    """The `Drop` trailers in range summed by the stage each change reached, and by tier and way of
    running. Changes close couldn't measure are counted, not guessed at."""
    captured = [d for d in dropped if (d.get("metrics") or {}).get("totals")]
    by_stage: dict[str, dict] = {}
    by_group: dict[str, dict] = {}
    for d in captured:
        m = d["metrics"]
        group = f"tier {d['tier']}, {m.get('mode') or 'manual'}"
        for key, table in ((d.get("dropped_at", "unknown"), by_stage), (group, by_group)):
            sums = table.setdefault(key, {"changes": 0, **dict.fromkeys(DROPPED_COST, 0)})
            sums["changes"] += 1
            for k in DROPPED_COST:
                value = m["totals"].get(k)
                sums[k] += value if isinstance(value, int) else 0
    return {
        "captured": len(captured),
        "uncaptured": len(dropped) - len(captured),
        "by_stage": by_stage,
        "by_group": by_group,
    }


CLOCKS = ("agent", "response", "away", "blocked")


# The ways a change was built, as its `Close` commit's `Sdlc-Mode` records them, in the order
# every by-way figure gives them; `unknown` when it records none (`_way()`).
WAYS = ("factory", "manual", "unknown")
# Whether a change ran a stage outside its skill, from its `Sdlc-ByHand` line (428): one stage or
# more, none, or no line, which is never folded into either.
HANDS = ("hand", "skill", "unrecorded")


# Who approved a change's landing (493), from its own commit's `Sdlc-Landed: by=`: the person,
# the factory's own WAIT (`auto`), autopilot, each apart; `shipped` when its commit carries no
# `Sdlc-Landed` (`/sdlc:ship` by hand, or before the trailer existed); `unrecorded` when history
# holds no `Close` for it or the trailer names none of the three. Never folded into another.
APPROVALS = ("person", "auto", "autopilot", "shipped", "unrecorded")


def _approval(rec: dict | None) -> str:
    """A closed change's `APPROVALS` class, from its `landed` record alone, never guessed."""
    if rec is None:
        return "unrecorded"
    landed = rec.get("landed")
    if landed is None:
        return "shipped"
    by = landed.get("by") if isinstance(landed, dict) else None
    return by if by in ("person", "auto", "autopilot") else "unrecorded"


# Which review panel a closed change ran under (569 R15), from its own commit's records
# (`run_records.pipeline_counts()`): `chosen`, a light run with a skip its builder laid out that
# stood; `light`, a light run without one; `full`, a run at the full depth; `by hand`, no factory
# run; `unrecorded`, a factory run whose depth no record holds, or a change history doesn't hold.
# Never folded into another.
PANELS = ("chosen", "light", "full", "by hand", "unrecorded")


def _panel(rec: dict | None, counts: dict | None) -> str:
    """A closed change's `PANELS` class, from its history record `rec` and what its commit's run
    records read as (`counts`, None for a change built by hand), never guessed."""
    if rec is None:
        return "unrecorded"
    if counts is None:
        return "by hand"
    if counts.get("depth") == "full":
        return "full"
    if counts.get("depth") == "light":
        return "chosen" if counts.get("skipped") else "light"
    return "unrecorded"


def _hand(rec: dict | None) -> str:
    """A closed change's `HANDS` class, from its trailers' `by_hand`."""
    marked = ((rec or {}).get("metrics") or {}).get("by_hand")
    return "unrecorded" if marked is None else "hand" if marked else "skill"


def _by_hand_view(changes: list[dict]) -> dict:
    """For each stage a step belongs to, how many of `changes` ran it outside its skill, and how
    many carry a record at all."""
    marks = [(c.get("metrics") or {}).get("by_hand") for c in changes]
    stages = tuple(sdlc.metrics.BY_HAND_OPENERS)
    return {
        "stages": {s: sum(1 for m in marks if m and s in m) for s in stages},
        "recorded": sum(m is not None for m in marks),
        "unrecorded": sum(m is None for m in marks),
    }


def _way(c: dict) -> str:
    """A closed change's way of building, from `Sdlc-Mode` alone: `factory`, `manual`, or
    `unknown` when its `Close` commit records neither. Never guessed from its folder or branch."""
    mode = (c.get("metrics") or {}).get("mode")
    return mode if mode in ("factory", "manual") else "unknown"


# The parts of a change's lead time (`metrics.LEAD_PARTS`), as the report names them.
LEAD_NAMES = {
    "queued": "queued", "agents": "agents working", "idle": "idle",
    "ready_wait": "ready and waiting", "landing": "landing",
}  # fmt: skip


# What a ready change waited on (`metrics.READY_CAUSES`, 308, 343, 518), as the report names
# each.
READY_NAMES = {
    "checks": "its checks", "asked": "the person asked", "train": "a train",
    "pool": "the machine's slots", "memory": "memory", "gate": "the gate running",
    "slot": "a gate slot", "depends": "a change it depends on",
    "handed": "handed back, no landing started", "rest": "the rest",
}  # fmt: skip

# The fields that make a line's `ready_wait` split (308's five): `wait_gate` (343) came later, so
# a line without it is still split, and `gate`'s share is taken over the lines that carry it.
READY_SPLIT = ("checks", "asked", "train", "slot", "rest")

# What a factory change's idle time went on (`metrics.IDLE_CAUSES`, 343, 692), as the report
# names each: a decision, never "the person", since under autopilot the answer is autopilot's.
IDLE_NAMES = {
    "decide": "a decision", "asked": "the person asked", "pool": "the machine's slots",
    "memory": "memory", "gate": "the gate running", "slot": "a gate slot",
    "hold": "held on another change", "stall": "a step nothing took", "rest": "the rest",
}  # fmt: skip

# The fields that make a line's `idle` split (343's five): `idle_pool` and `idle_memory` (359),
# and `idle_hold` and `idle_stall` (692), came later, so a line without them is still split, and
# their shares are taken over the lines that carry them.
IDLE_SPLIT = ("decide", "asked", "gate", "slot", "rest")


def _p85(ordered: list):
    """The nearest-rank 85th percentile of `ordered`, already sorted; None when it is empty."""
    return ordered[math.ceil(0.85 * len(ordered)) - 1] if ordered else None


def _cause_shares(lines: list[dict], part: str, prefix: str, causes) -> dict:
    """Each of `causes`' share of `part` over the `lines` that carry its `<prefix><cause>` field,
    against those lines' `part` sum, with how many they are; a cause no line carries, or whose
    lines sum no `part`, is left out, never 0."""
    out = {}
    for c in causes:
        had = [lead for lead in lines if isinstance(lead.get(f"{prefix}{c}"), int)]
        total = sum(lead[part] for lead in had)
        if total:
            share = round(sum(lead[f"{prefix}{c}"] for lead in had) / total, 2)
            out[c] = {"share": share, "changes": len(had)}
    return out


def lead_view(changes: list[dict]) -> dict:
    """Lead time from each change's `Sdlc-Lead`: per tier and way of building (`Sdlc-Mode`)
    the count, median and nearest-rank 85th percentile of `lead`, and the same per way over every
    tier (`ways`, each of WAYS, n 0 and null with none); each part's share, its sum
    over the changes that recorded it against their leads' sum, with how many those are;
    `ready_causes`, each of `metrics.READY_CAUSES`' share of `ready_wait` over the changes whose
    line carries 308's five `wait_*` fields (`READY_SPLIT`), `gate`'s over those of them that
    also carry `wait_gate` (343), and so each later cause's (`pool` and `memory`, 359; `depends`
    and `handed`, 518), left out with none, each with its own count, {} with none; and
    how many changes have the line and how many don't, which move no figure."""
    led = []
    for c in changes:
        lead = (c.get("metrics") or {}).get("lead")
        if isinstance(lead, dict) and isinstance(lead.get("lead"), int):
            led.append((c, lead))
    groups: dict[tuple[str, str], list[int]] = {}
    for c, lead in led:
        groups.setdefault((str(c["tier"]), _way(c)), []).append(lead["lead"])
    rows = []
    for (tier, way), leads in sorted(groups.items()):
        leads.sort()
        rows.append({
            "tier": tier, "way": way, "n": len(leads), "median": statistics.median(leads),
            "p85": _p85(leads),
        })  # fmt: skip
    ways = {}
    for way in WAYS:
        leads = sorted(lead["lead"] for c, lead in led if _way(c) == way)
        ways[way] = {"n": len(leads), "median": statistics.median(leads) if leads else None,
                     "p85": _p85(leads)}  # fmt: skip
    shares = {}
    for part in LEAD_NAMES:
        had = [lead for _, lead in led if isinstance(lead.get(part), int)]
        total = sum(lead["lead"] for lead in had)
        if had and total:
            share = round(sum(lead[part] for lead in had) / total, 2)
            shares[part] = {"share": share, "changes": len(had)}
    # 308 R5, 343 R9: `ready_wait` by cause, over the changes whose line is split, a cause added
    # later over the split lines that carry it.
    split = [lead for _, lead in led
             if isinstance(lead.get("ready_wait"), int)
             and all(isinstance(lead.get(f"wait_{c}"), int) for c in READY_SPLIT)]  # fmt: skip
    causes = (
        _cause_shares(split, "ready_wait", "wait_", sdlc.metrics.READY_CAUSES)
        if sum(lead["ready_wait"] for lead in split)
        else {}
    )
    # 343 R9, 359 R14: `idle` by cause, over the changes whose line carries 343's five `idle_*`
    # fields, a cause added later over the split lines that carry it.
    idled = [lead for _, lead in led
             if isinstance(lead.get("idle"), int)
             and all(isinstance(lead.get(f"idle_{c}"), int) for c in IDLE_SPLIT)]  # fmt: skip
    idle_causes = _cause_shares(idled, "idle", "idle_", sdlc.metrics.IDLE_CAUSES)
    measured = {id(c) for c, _ in led}
    return {
        "measured": len(led), "unmeasured": len(changes) - len(led), "groups": rows,
        "ways": ways, "shares": shares, "ready_causes": causes, "idle_causes": idle_causes,
        **_coverage(changes, lambda c: id(c) in measured, _lead_why),
    }  # fmt: skip


def _lead_text(lead: dict) -> str:
    """The report's lead-time block: its table, then the shares and what isn't measured."""
    table = _table(
        ["Tier", "Way", "Changes", "Median lead", "85th percentile"],
        [[r["tier"], r["way"], r["n"], _hm(r["median"]), _hm(r["p85"])] for r in lead["groups"]],
    )
    said = [
        f"{LEAD_NAMES[k]} {round(v['share'] * 100)}% (of {v['changes']})"
        for k, v in lead["shares"].items()
    ]
    text = f"\n\nLead time's shares: {', '.join(said)}." if said else ""
    for title, key, names in (
        ("Ready and waiting by cause", "ready_causes", READY_NAMES),
        ("Idle by cause", "idle_causes", IDLE_NAMES),
    ):
        causes = lead.get(key) or {}
        if causes:
            # The count most causes share heads the sentence; a cause counted over fewer says so.
            n = Counter(v["changes"] for v in causes.values()).most_common(1)[0][0]
            by = ", ".join(
                f"{names[k]} {round(v['share'] * 100)}%"
                + (f" (of {v['changes']})" if v["changes"] != n else "")
                for k, v in causes.items()
            )
            text += f" {title} (of {n}): {by}."
    n = lead["unmeasured"]
    if n:
        text += f" {n} change{' has' if n == 1 else 's have'} no lead time recorded."
    return table + text


# What ran underneath a change, as its `Sdlc-Runtime` names each (`underneath()`).
UNDERNEATH = ("claude", "models", "plugin")


def _ran_on(c: dict) -> dict[str, set[str]]:
    """What a closed change ran on (811 R15): each of `UNDERNEATH`'s values its `Sdlc-Runtime`
    names, and for a change closed before that line, its models from its `Sdlc-Role` `model=`."""
    m = c.get("metrics") or {}
    ran = m.get("runtime") if isinstance(m.get("runtime"), dict) else None
    values = {k: {v for v in str((ran or {}).get(k) or "").split(",") if v} for k in UNDERNEATH}
    if not values["models"]:
        roles = m.get("roles") if isinstance(m.get("roles"), dict) else {}
        values["models"] = {
            v for r in roles.values() if isinstance(r, dict)
            for v in str(r.get("model") or "").split(",") if v
        }  # fmt: skip
    return values


def _underneath_side(changes: list[dict]) -> dict:
    """One window's `Sdlc-Runtime` values (`_ran_on()`), each with the changes that ran on it, and
    how many changes recorded the line. A change closed before it gives its models from its
    `Sdlc-Role` `model=`, and counts as unrecorded for the rest."""
    found = {k: Counter() for k in UNDERNEATH}
    recorded = 0
    for c in changes:
        m = c.get("metrics") or {}
        recorded += isinstance(m.get("runtime"), dict)
        for k, vs in _ran_on(c).items():
            found[k].update(vs)
    return {
        **{k: dict(sorted(found[k].items())) for k in UNDERNEATH},
        "recorded": recorded, "unrecorded": len(changes) - recorded,
    }  # fmt: skip


def underneath(changes: list[dict], previous: list[dict] | None) -> dict:
    """What the window's changes ran on against the last window's (`_previous_window()`, None
    with no earlier window): each side's values, and per dimension whether they changed, null
    when either side recorded none. Read from the `Close` trailers alone."""
    now = _underneath_side(changes)
    before = _underneath_side(previous) if previous is not None else None
    changed = {
        k: None if before is None or not now[k] or not before[k] else set(now[k]) != set(before[k])
        for k in UNDERNEATH
    }
    return {"window": now, "previous": before, "changed": changed}


def _previous_window(home: Path, trunk: str | None, since: dict | None) -> list[dict] | None:
    """The changes closed in the window before this one: from the retrospective before `since`
    (the start of history with none) to `since`; None when there is no `since`."""
    if not since:
        return None
    bounds = sdlc.retrospectives(home, trunk)
    at = next((i for i, b in enumerate(bounds) if b["sha"] == since["sha"]), 0)
    older = sdlc.window_start(bounds[at + 1]) if at + 1 < len(bounds) else None
    return sdlc.closed_changes(home, older, sdlc.window_start(since))


def rework_splits(
    changes: list[dict], rework: list[dict], history: list[dict], today: date
) -> dict:
    """The rework links split by the reworked (earlier) change (493), for `process.rework`:
    `by_approval`, the window's links (`rework`) under the reworked change's `_approval()` class
    (`unrecorded` for one history doesn't hold, a dropped one included), over that class's
    closed changes in the window, as `per_change` is over all of them; and `by_version`, every
    link `history` declares (`_declared_links()`), counted under the reworked change's plugin
    version within `ESCAPE_HORIZON_DAYS` of its close, by `_version_split()`'s rule."""
    of = {c["name"]: c for c in history}
    counts = Counter(_approval(of.get(r["reworks"])) for r in rework)
    by_approval = {}
    for a in APPROVALS:
        closed = sum(_approval(c) == a for c in changes)
        by_approval[a] = {"links": counts[a], "changes": closed,
                          "per_change": _share(counts[a], closed)}  # fmt: skip
    links, _ = _declared_links(history, {n: c["close_date"] for n, c in of.items()}, {})
    hits = [(r["reworks"], of[r["change"]]["close_date"]) for r in links]
    by_version = _version_split(of, hits, today, "links", "per_change")
    return {"by_approval": by_approval, "by_version": by_version}


def process_views(
    changes: list[dict], dropped: list[dict], rework: list[dict], questions: list[dict],
    bugs: dict, since: dict | None, today: date, previous: list[dict] | None = None,
    splits: dict | None = None,
) -> dict:  # fmt: skip
    """The retrospective's process views, the report's figures: cycle time, throughput, where the
    time went, how many changes ran at once and what that did to them, rework (with `splits`,
    `rework_splits()`'s, beside its counts) and escapes, and
    what ran underneath against `previous`, the last window's changes (`underneath()`). Only
    changes close measured (`Sdlc-Totals` with `elapsed`) are in the four timed views, which are
    None with none; the rest count every change. No figure combines them into one."""

    def median(values: list) -> float | None:
        values = [v for v in values if isinstance(v, int)]
        return statistics.median(values) if values else None

    def totals(c: dict) -> dict:
        return (c.get("metrics") or {}).get("totals") or {}

    def mode(c: dict) -> str | None:
        return (c.get("metrics") or {}).get("mode") or None

    measured = [c for c in changes if isinstance(totals(c).get("elapsed"), int)]
    factory = [c for c in changes if mode(c) == "factory"]
    by_tier = lambda rows: {str(t): [c for c in rows if c["tier"] == t]  # noqa: E731
                            for t in sorted({c["tier"] for c in rows}, key=str)}  # fmt: skip
    # Each week's tiers, ways and work classes (`unclassed` when no `work` was set on it).
    weeks: dict[str, tuple[Counter, Counter, Counter]] = {}
    for c in changes:
        day = date.fromisoformat(c["close_date"])
        week = (day - timedelta(days=day.weekday())).isoformat()
        tiers, ways, classes = weeks.setdefault(week, (Counter(), Counter(), Counter()))
        tiers[str(c["tier"])] += 1
        ways[_way(c)] += 1
        classes[(c.get("work") or {}).get("class") or "unclassed"] += 1
    out: dict = {
        "window": {
            "since": since["date"] if since else None,
            "today": today.isoformat(),
            "closed": len(changes),
            "tiers": dict(sorted(Counter(str(c["tier"]) for c in changes).items())),
            "dropped": len(dropped),
            "measured": len(measured),
            "unmeasured": len(changes) - len(measured),
            "factory": len(factory),
            "mode_unknown": sum(1 for c in changes if not mode(c)),
        },
        "throughput": [
            {"week": w, "tiers": dict(sorted(n.items())), "total": sum(n.values()),
             "ways": {k: ways[k] for k in WAYS},
             "classes": {k: classes[k] for k in (*WORK_CLASSES, "unclassed")}}
            for w, (n, ways, classes) in sorted(weeks.items())
        ],
        "rework": {
            "links": len(rework),
            "reworked": len({r["reworks"] for r in rework}),
            "per_change": round(len(rework) / len(changes), 2) if changes else None,
            "questions": len(questions),
            **(splits or {}),
        },
        "escapes": {
            # Null where GitHub held the reports and couldn't be read: never 0 (590 R18).
            "reported": None
            if bugs and bugs.get("reported") is None
            else sum((bugs.get("reported") or {}).values()),
            "fixed": sum((bugs.get("fixed") or {}).values()),
            "days_to_fix": (bugs.get("days_to_fix") or {}).get("median"),
            "rate": ((bugs.get("rate") or {}).get("window") or {}).get("rate"),
            "previous": ((bugs.get("rate") or {}).get("previous") or {}).get("rate"),
            "trend": (bugs.get("rate") or {}).get("trend"),
            # The rate's escapes, and those from changes closed before the window (815).
            "older": ((bugs.get("rate") or {}).get("window") or {}).get("older") or 0,
            "escapes": ((bugs.get("rate") or {}).get("window") or {}).get("escapes") or 0,
            # The same bugs by the window their change closed in (`bugs_retro()`'s `by_close`).
            "by_close": (bugs.get("rate") or {}).get("by_close"),
            # The rate rests on every closed change: none is left out of it.
            **_coverage(changes, lambda c: True, lambda c: ""),
        },
        "review_sources": bugs.get("review_sources") or {},
        # A window the factory built nothing in has no landing to catch anything: no figure.
        "landing_catches": bugs.get("landing_catches") if factory else None,
        "cycle": None, "time": None, "wip": None, "capacity": None,
        # Each tier's reach for the person's minutes, over all its changes, measured or not, so a
        # null median says why even when `time` is None (189 R11).
        "response": {tier: _coverage(rows, _minutes_measured, _minutes_why)
                     for tier, rows in by_tier(changes).items()},
        "lead": lead_view(changes),
        "underneath": underneath(changes, previous),
        "by_hand": _by_hand_view(changes),
    }  # fmt: skip
    if not measured:
        return out
    out["cycle"] = {
        tier: {
            "n": len(rows),
            "elapsed": median([totals(c)["elapsed"] for c in rows]),
            "max": max(totals(c)["elapsed"] for c in rows),
            "agent": median([totals(c).get("agent") for c in rows]),
            "days_open": median([c.get("days_open") for c in rows]),
        }
        for tier, rows in by_tier(measured).items()
    }
    sums = {k: sum(v for c in measured if isinstance(v := totals(c).get(k), int)) for k in CLOCKS}
    spent = sums["agent"] + sums["response"] + sums["away"]
    out["time"] = {
        "tiers": {
            tier: {k: median([totals(c).get(k) for c in rows]) for k in CLOCKS}
            for tier, rows in by_tier(measured).items()
        },
        "sums": sums,
        "agent_share": round(sums["agent"] / spent, 2) if spent else None,
    }
    # A change's span ends at its `Close` commit and starts `elapsed` minutes before it; its
    # concurrency is the most spans open at once while it was, its own included.
    spans = []
    for c in measured:
        # When its numbers were counted: days before it landed, for one a pull request held (527).
        at = c.get("measured_at") or c.get("close_at")
        end = datetime.fromisoformat(at) if at else None
        if end:
            spans.append((end - timedelta(minutes=totals(c)["elapsed"]), end, c))
    at_once = []
    for start, end, c in spans:
        points = sorted(s for s, _, _ in spans if start <= s <= end) or [start]
        most = max(sum(1 for s, e, _ in spans if s <= p <= e) for p in [start, *points])
        at_once.append((most, c))
    counts = [n for n, _ in at_once]
    out["wip"] = {
        "spans": len(at_once),
        "median": statistics.median(counts) if counts else None,
        "max": max(counts, default=None),
    }
    rows: dict[str, list[dict]] = {"1": [], "2": [], "3+": []}
    for n, c in at_once:
        rows["1" if n == 1 else "2" if n == 2 else "3+"].append(c)
    out["capacity"] = {
        key: {"n": len(cs), **{k: median([totals(c).get(k) for c in cs])
                               for k in ("elapsed", "agent", "response")}}
        for key, cs in rows.items()
    }  # fmt: skip
    return out


def pull_requests(changes: list[dict]) -> dict | None:
    """How the window's changes that landed through a pull request (527) did, None with none:
    `landed`, how many; `review_wait_hours`, the median time from the proposal (the `Close`
    commit's author date) to GitHub's merge (its committer date); and what no commit records, each
    `unmeasured`, never 0. Pure."""
    waits = [
        (datetime.fromisoformat(c["close_at"]) - datetime.fromisoformat(c["measured_at"]))
        for c in changes
        if ((c.get("metrics") or {}).get("landedvia") or {}).get("way") == "pr"
    ]
    if not waits:
        return None
    hours = round(_median([w.total_seconds() / 3600 for w in waits]), 1)
    return {"landed": len(waits), "review_wait_hours": hours, "approvals": "unmeasured",
            "rounds": "unmeasured"}  # fmt: skip


def _pull_text(pulls: dict | None) -> str:
    """Speed's line on the changes a pull request landed; "" with none in the window."""
    if not pulls:
        return ""
    return (
        f"Landed through a pull request: {pulls['landed']}, waiting a median "
        f"{pulls['review_wait_hours']} hours from the proposal to the merge. Approvals and review "
        "rounds are unmeasured: no commit records them."
    )


def _median(values: list):
    """The median of `values`, None with none."""
    return statistics.median(values) if values else None


def _no_way(way: str) -> dict:
    """Why a figure of one way is null when the window closed no change built that way: the one
    reason the escape rate and the lead time by way both give."""
    return {f"no {way} change in the window": 0}


def by_way(
    changes: list[dict], lead: dict, landed: list[dict], bugs: dict, since: dict | None,
    today: date,
) -> dict:  # fmt: skip
    """The window's figures by way of building (`_way()`), each of WAYS in every part, with its
    `n`: the closed `changes`; `lead`, `lead_view()`'s `ways`; `throughput`, each way's closed
    changes per week over the window's span (from `since`, or with none the first close, to
    `today`; at least a day), null with `why` under a week, where a day's changes would read as a
    week's; `cost`, tokens (`in + cache_read + out` over the changes whose
    totals came from transcripts) and dollars (over `landed`, `_cost()`'s, with dollars), each
    with its `missing_because`; and `escapes`, `bugs_retro()`'s rate by way. A median with `n` 0
    is null. Pure: no git."""
    of = {way: [c for c in changes if _way(c) == way] for way in WAYS}
    start = since["date"] if since else min((c["close_date"] for c in changes), default=None)
    days = (today - date.fromisoformat(start)).days if start else 0
    weeks = max(days, 1) / 7

    def tokens(c: dict) -> int:
        totals = c["metrics"]["totals"]
        return sum(v for k in ("in", "cache_read", "out") if isinstance(v := totals.get(k), int))

    def cost(way: str) -> dict:
        told = [c for c in of[way] if _minutes_measured(c)]
        spent = [c for c in landed if _way(c["rec"]) == way]
        usd = [c["usd"] for c in spent if c["usd"] is not None]
        median = _median(usd)
        return {
            "tokens": {
                "n": len(told), "median": _median([tokens(c) for c in told]),
                "missing_because": _coverage(of[way], _minutes_measured, _minutes_why)[
                    "missing_because"],
            },
            "usd": {
                "n": len(usd), "median": None if median is None else round(median, 4),
                "missing_because": _coverage(spent, lambda c: c["usd"] is not None, _cost_why)[
                    "missing_because"],
            },
        }  # fmt: skip

    rate = ((bugs.get("rate") or {}).get("window") or {}).get("by_way") or {}

    def escapes(way: str) -> dict:
        got = rate.get(way) or {"escapes": 0, "changes": 0, "rate": None}
        # A way with no change has no rate, and says so (189 R11).
        return {**got, "missing_because": {} if got["changes"] else _no_way(way)}

    return {
        "changes": {way: len(of[way]) for way in WAYS},
        "lead": {way: (lead.get("ways") or {}).get(way) for way in WAYS},
        "throughput": {
            way: {
                "closed": len(of[way]),
                "weeks": round(weeks, 1),
                "per_week": round(len(of[way]) / weeks, 2) if days >= 7 else None,
                "why": None if days >= 7 else "window under a week",
            }
            for way in WAYS
        },  # fmt: skip
        "cost": {way: cost(way) for way in WAYS},
        "escapes": {way: escapes(way) for way in WAYS},
    }


# Where a retrospective's report is committed, under the host's `.sdlc/`, one a day.
RETROS = "retros"


def report_rel(today: date) -> str:
    """The report `retro-commit` writes for `today`, as a repo path."""
    return f"{sdlc.HOST_DIR}/{RETROS}/{today.isoformat()}.md"


def insights_rel(today: date) -> str:
    """The insights draft the retro skill writes for `today` after its yes, which `retro-commit`
    renders into the report and removes, never commits (189 R6)."""
    return f"{sdlc.HOST_DIR}/{RETROS}/{today.isoformat()}.insights.md"


def experience_rel(today: date) -> str:
    """The experience draft the retro skill writes for `today` after its yes, holding the person's
    rating answer verbatim, which `retro-commit` renders into the report and removes, never
    commits (190 R3, R5)."""
    return f"{sdlc.HOST_DIR}/{RETROS}/{today.isoformat()}.experience.md"


def _hm(minutes: float | None) -> str:
    """Minutes as `1h 16m`, `—` for none."""
    if minutes is None:
        return "—"
    hours, mins = divmod(round(minutes), 60)
    return f"{hours}h {mins}m" if hours else f"{mins}m"


def _by_hand_text(view: dict | None, bugs: dict | None) -> str:
    """The stages run outside their skill (428): per stage, the closed changes that did, and the
    escape rate by whether the introducing change did, `unrecorded` a column of its own."""
    if not view:
        return ""
    rate = ((bugs or {}).get("rate") or {}).get("window", {}).get("by_hand") or {}
    stages = _table(["Stage", "Changes run by hand"], [[s, n] for s, n in view["stages"].items()])
    rows = [[h, *(rate.get(h, {}).get(k) for k in ("escapes", "changes", "rate"))] for h in HANDS]
    return (
        f"\n\nStages run outside their skill, over the {view['recorded']} changes recorded "
        f"({view['unrecorded']} unrecorded):\n\n{stages}\n\n"
        + _table(["Introduced by a change run", "Escapes", "Changes", "Rate"], rows)
    )


def _unknown_fixes_text(bugs: dict | None) -> str:
    """How many fixed bugs' details stayed unknown, and why (771): the figures they would move are
    lower bounds, never read as if those bugs weren't there; nothing when every fix was read."""
    seen = (bugs or {}).get("unknown_details") or {}
    n = seen.get("count") or 0
    if not n:
        return ""
    noun = "fixed bug has" if n == 1 else "fixed bugs have"
    return (
        f"\n\n{n} {noun} unknown details ({seen['why']}): the bugs reported, the days to fix, "
        "the escapes and their rates, and the declared rework are lower bounds."
    )


def _approval_text(bugs: dict | None) -> str:
    """The escape rate by who approved the introducing change's landing (493), a row each of
    `APPROVALS`; nothing before the split existed."""
    rate = ((bugs or {}).get("rate") or {}).get("window", {}).get("by_approval")
    if not rate:
        return ""
    rows = [[a, *(rate.get(a, {}).get(k) for k in ("escapes", "changes", "rate"))]
            for a in APPROVALS]  # fmt: skip
    return "\n\n" + _table(["Introduced by a change approved by", "Escapes", "Changes", "Rate"],
                            rows)  # fmt: skip


def _panel_text(bugs: dict | None) -> str:
    """The escape rate by the review panel the introducing change ran under (569 R15), a row
    each of `PANELS`; nothing before the split existed."""
    rate = ((bugs or {}).get("rate") or {}).get("window", {}).get("by_panel")
    if not rate:
        return ""
    rows = [[p, *(rate.get(p, {}).get(k) for k in ("escapes", "changes", "rate"))]
            for p in PANELS]  # fmt: skip
    return "\n\n" + _table(["Introduced by a change reviewed by", "Escapes", "Changes", "Rate"],
                            rows)  # fmt: skip


def _rework_splits_text(rework: dict) -> str:
    """The rework links by the reworked change's approval and by its plugin version at close
    (493), the young versions named on one line, as the escape rate's are; nothing without the
    splits."""
    text = ""
    if approval := rework.get("by_approval"):
        text += "\n\n" + _table(
            ["Reworked change approved by", "Links", "Changes", "Links per change"],
            [[a, *(approval[a][k] for k in ("links", "changes", "per_change"))]
             for a in APPROVALS],
        )  # fmt: skip
    versions = rework.get("by_version") or {}
    days = versions.get("horizon_days")
    if versions.get("shown"):
        text += (
            f"\n\nBy the reworked change's plugin version at close, the links declared within "
            f"{days} days of its close:\n\n"
            + _table(
                ["Version", "Changes", "Links", "Links per change"],
                [
                    [r[k] for k in ("version", "changes", "links", "per_change")]
                    for r in versions["shown"]
                ],
            )  # fmt: skip
        )
    if versions.get("not_yet"):
        named = ", ".join(f"{r['version']} (on {r['from']})" for r in versions["not_yet"])
        text += f"\n\nRework links not yet {days} days past their newest change: {named}."
    return text


def _table(head: list[str], rows: list[list]) -> str:
    """A Markdown table, `—` for a missing value."""
    cell = lambda v: "—" if v is None else str(int(v) if v == int(v) else v) if isinstance(  # noqa: E731
        v, float) else str(v)  # fmt: skip
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    return "\n".join([*lines, *("| " + " | ".join(cell(v) for v in r) + " |" for r in rows)])


# The spend measures as the report names them.
SPEND_NAMES = {
    "comment_share": "comment share",
    "out_per_line": "out tokens per code line",
    "tools_per_line": "tool calls per code line",
}


def _spend_text(spend: dict | None, closed: int) -> str:
    """`## Spend`: how many changes the token and call figures rest on and why the rest don't,
    each tier's medians, the changes over twice theirs, and the tools most called and failed."""
    if spend is None:
        return "Not counted."
    left = "; ".join(f"{why}: {n}" for why, n in sorted(spend.get("why", {}).items()))
    head = (
        f"{spend['recorded']} of the {closed} changes closed recorded their tool calls and words; "
        "the token and call figures rest on those alone, and comment lines come from every "
        "change's diff." + (f" Left out of them: {left}." if left else "")
    )
    tiers = _table(
        ["Tier", "Changes", *(f"Median {n}" for n in SPEND_NAMES.values())],
        [[t, r["changes"], *(r[k] for k in SPEND_NAMES)] for t, r in spend["tiers"].items()],
    )
    outliers = (
        _table(
            ["Change", "Tier", "Measure", "Value", "Tier median", "Times"],
            [
                [
                    o["change"],
                    o["tier"],
                    SPEND_NAMES[o["measure"]],
                    o["value"],
                    o["median"],
                    o["times"],
                ]
                for o in spend["outliers"]
            ],
        )  # fmt: skip
        if spend["outliers"]
        else "No change is over twice its tier's median on any measure."
    )
    head_tools = ["Tool", "Calls", "Errors", "Error share", "Changes"]
    rows = lambda ts: [[t[k] for k in ("name", "calls", "errors", "error_share", "changes")]  # noqa: E731
                       for t in ts]  # fmt: skip
    called, failed = spend["tools"]["most_called"], spend["tools"]["most_errors"]
    return "\n\n".join([
        head, tiers, outliers,
        "Most called:\n\n" + (_table(head_tools, rows(called)) if called else "No calls recorded."),
        "Most errors:\n\n" + (_table(head_tools, rows(failed)) if failed else "No call failed."),
        _agents_text(spend.get("agents")),
    ])  # fmt: skip


def _agents_text(agents: dict | None) -> str:
    """The "Agents by role and model" table: each group's changes, runs and per-change medians,
    then how many role lines were closed before the counts were."""
    groups = (agents or {}).get("groups") or []
    names = [k.replace("_", " ") for k in sdlc.metrics.BEHAVIOURS]
    table = (
        _table(
            ["Role", "Model", "Changes", "Runs", *(f"Median {n}" for n in names)],
            [
                [
                    g["role"],
                    g["model"],
                    g["changes"],
                    g["runs"],
                    *(g["median"][k] for k in sdlc.metrics.BEHAVIOURS),
                ]
                for g in groups
            ],
        )  # fmt: skip
        if groups
        else "No agent's counts recorded."
    )
    left = (agents or {}).get("unrecorded") or 0
    note = f"\n\n{left} role lines were closed before these were counted." if left else ""
    return "Agents by role and model:\n\n" + table + note


def _no_factory_text(window: dict) -> str:
    """Where the landing catches would be when the window holds no factory change: a sentence,
    never `0 of 0`, naming the changes that record no way of building."""
    if window.get("factory", 1):
        return ""
    n = window.get("mode_unknown") or 0
    unknown = (
        f" {n} change{' records' if n == 1 else 's record'} no way of building, so "
        f"{'it' if n == 1 else 'they'} may have been."
        if n
        else ""
    )
    return f"\n\nNo factory changes in this window.{unknown}"


def _readings_text(rate: dict) -> str:
    """The escape rate's other readings, under the table's by-report-date one (429 R3): by the
    window the introducing change closed in, this window's against the one before's as it stood
    when it ended, and that one with every bug reported since where it differs (815), and how
    many of this window's escapes came from changes closed before it or from none closed."""
    by_close, window = rate.get("by_close"), rate.get("window") or {}
    if not by_close:
        return ""

    def rate_of(r: dict) -> str:
        return "—" if r["rate"] is None else str(r["rate"])

    def count(r: dict) -> str:
        return f"({r['escapes']} over {r['changes']})"

    now, since = by_close["window"], by_close["previous"]
    then = by_close.get("previous_at_end")
    escapes = f"{now['escapes']} escape{'' if now['escapes'] == 1 else 's'}"
    closed = f"{now['changes']} change{'' if now['changes'] == 1 else 's'}"
    if since is None or then is None:
        before = "none the window before (no two retrospectives bound one)"
    else:
        # The scorecard's comparison (815): the window before as it stood when it ended.
        before = (
            f"against {rate_of(then)} the window before as it stood when it ended, by the bugs "
            f"reported by then {count(then)}"
        )
        if since != then:
            before += (
                f"; with every bug reported since, the window before reads {rate_of(since)} "
                f"{count(since)}"
            )
    n = window.get("escapes") or 0
    text = (
        "\n\nBy the window the introducing change closed in: "
        f"{rate_of(now)} this window ({escapes} over {closed}), {before}."
        f"\n\nOf this window's {n} escape{'' if n == 1 else 's'} by report date, "
        f"{window.get('older') or 0} came from changes closed before it and "
        f"{window.get('unplaced') or 0} from no closed change."
    )
    versions = rate.get("by_version") or {}
    days = versions.get("horizon_days")
    if versions.get("shown"):
        text += (
            f"\n\nBy plugin version at close, the bugs reported within {days} days of their "
            "change's close:\n\n"
            + _table(
                ["Version", "Changes", "Escapes", "Rate"],
                [
                    [r[k] for k in ("version", "changes", "escapes", "rate")]
                    for r in versions["shown"]
                ],
            )  # fmt: skip
        )
    if versions.get("not_yet"):
        named = ", ".join(f"{r['version']} (on {r['from']})" for r in versions["not_yet"])
        text += f"\n\nNot yet {days} days past their newest change: {named}."
    return text


def _sources_text(
    sources: dict[str, dict], catches: dict | None = None, window: dict | None = None
) -> str:
    """Who found what in the window's reviews, one line per source (`_review_sources()`), after
    the escapes: ship's own beside the fresh reviewer's and each factory role's; then how many of
    the factory-reviewed changes their landing caught out (`_landing_catches()`), or, with no
    factory change in the `window`, a sentence saying so (`_no_factory_text()`)."""
    none = _no_factory_text(window or {})
    if not sources:
        return none
    text = (
        "\n\nFindings by who raised them:\n\n"
        + _table(
            ["Source", "Changes", "Important", "Nit", "Pre-existing", "Wrong"],
            [[s, *(r[k] for k in ("changes", *REVIEW_KINDS))] for s, r in sources.items()],
        )
        + none
    )
    if catches:
        text += (
            f"\n\nLanding catches: {catches['caught']} of {catches['reviewed']} factory-reviewed "
            "changes"
        )
    return text


def _pct(share: float) -> str:
    return f"{round(share * 100)}%"


def _value_text(value: dict) -> str:
    """`value_band()`'s figures as three sentences, each with its `n` and what it left out."""
    mix, ttu, ft = value["work_mix"], value["time_to_users"], value["follow_through"]
    classed = sorted(
        (c for c in WORK_CLASSES if mix["classes"][c]),
        key=lambda c: (-mix["classes"][c], WORK_CLASSES.index(c)),
    )
    shown = ", ".join(f"{c} {mix['classes'][c]} ({_pct(mix['shares'][c])})" for c in classed)
    mix_text = (
        f"Work mix: {shown}, of {mix['n']} classed changes; {mix['unmeasured']} not classed."
        if mix["n"]
        else f"Work mix: no change was classed; {mix['unmeasured']} not classed."
    )
    left = [f"{ttu['why'].get('unreleased', 0)} not yet released"]
    if ttu["why"].get("no date"):
        left.append(f"{ttu['why']['no date']} with no tag date")
    ttu_text = (
        f"Time to users: a median {ttu['median_days']} days from landing to release, over "
        f"{ttu['n']} changes; {', '.join(left)}."
        if ttu["n"]
        else f"Time to users: no change in the window was released; {', '.join(left)}."
    ) + f" {ttu['releases']} releases in the window."
    if ft["since"] is None:
        ft_text = "Follow-through: no earlier retrospective to follow through on."
    else:
        kinds = {kind: ft.get(kind) for kind in ("seeds", "milestones", "intents")}
        done = {kind: k["done"] + k["dropped"] for kind, k in kinds.items() if k}
        parts = [
            f"{kind} {done[kind]} of {k['n']}" if k else f"{kind} unread"
            for kind, k in kinds.items()
        ]
        share = f" ({_pct(ft['share'])})" if ft["share"] is not None else ""
        kept = f"{sum(done.values())} of {ft['n']} done or dropped{share}"
        unmeasured = f"; {ft['unmeasured']} milestones not scored" if ft["unmeasured"] else ""
        listed = f"{', '.join(parts[:-1])} and {parts[-1]}"
        ft_text = (
            f"Follow-through on the retrospective of {ft['since']}: {kept}, {listed}{unmeasured}."
        )
    return f"{mix_text}\n\n{ttu_text}\n\n{ft_text}"


# `by_way()`'s ways as the report's columns name them.
WAY_NAMES = {"factory": "Factory", "manual": "By hand", "unknown": "Unknown"}


def _by_way_text(ways: dict) -> str:
    """The *By way of building* table: one row a figure, one column a way, each figure followed
    by its `n` in brackets and `–` where it is null, never 0."""

    def num(v: float) -> str:
        return str(int(v)) if v == int(v) else str(v)

    def cell(value, n: int, shown=num) -> str:
        return f"{'–' if value is None else shown(value)} ({n})"

    def row(name: str, figure) -> list:
        return [name, *(figure(w) for w in WAYS)]

    lead, cost = ways["lead"], ways["cost"]
    tput, esc = ways["throughput"], ways["escapes"]
    rows = [
        row("Changes", lambda w: ways["changes"][w]),
        row("Median lead", lambda w: cell(lead[w]["median"], lead[w]["n"], _hm)),
        row("85th percentile lead", lambda w: cell(lead[w]["p85"], lead[w]["n"], _hm)),
        row("Closed per week", lambda w: cell(tput[w]["per_week"], tput[w]["closed"])),
        row("Median tokens", lambda w: cell(
            cost[w]["tokens"]["median"], cost[w]["tokens"]["n"], lambda v: f"{round(v):,}")),
        row("Median dollars", lambda w: cell(
            cost[w]["usd"]["median"], cost[w]["usd"]["n"], lambda v: f"${v:.2f}")),
        row("Escape rate", lambda w: cell(esc[w]["rate"], esc[w]["changes"])),
    ]  # fmt: skip
    return _table(["By way of building", *(WAY_NAMES[w] for w in WAYS)], rows)


def _coverage_line(name: str, block: dict | None, note: str = "") -> str:
    """One headline's *Coverage* line: the changes it rests on and why the rest are missing, and
    `note` after them, in italics and marked a hint under half; `not given` without its block.
    Every reason is a phrase with no path (`metrics._word_text()`), whatever a hand-written
    trailer said."""
    if block is None or "coverage" not in block:
        return f"- Coverage, {name}: not given."
    cov = block["coverage"]
    why = sorted(block["missing_because"].items(), key=lambda kv: (-kv[1], kv[0]))
    said = ", ".join(f"{sdlc.metrics._word_text(str(k))} {n}" for k, n in why)
    line = f"Coverage, {name}: {cov['measured']} of {cov['of']} changes"
    line += f"; missing: {said}" if said else ""
    line += f"; {note}" if note else ""
    if cov["greyed"]:
        return f"- *{line}; a hint: under half the changes*"
    return f"- {line}."


# Each `underneath()` dimension as the report names it.
UNDERNEATH_NAMES = {"claude": "Claude Code", "models": "models", "plugin": "the plugin"}


def _underneath_text(under: dict) -> str:
    """The *What changed underneath* line: each dimension's values against the last window's,
    whether they changed, and how many changes recorded none. Every value is a word again
    (`metrics._word()`), so no trailer puts a path in the report."""
    now, before = under["window"], under["previous"]

    def values(side: dict, k: str) -> str:
        return ", ".join(sdlc.metrics._word(v) for v in side[k]) or "none recorded"

    def none(side: dict, where: str) -> str:
        total = side["recorded"] + side["unrecorded"]
        return f"{side['unrecorded']} of {total} changes {where} recorded none"

    if before is None:
        ran = "; ".join(f"{UNDERNEATH_NAMES[k]} {values(now, k)}" for k in UNDERNEATH)
        return (
            f"- What changed underneath: no earlier window to compare. This window ran {ran}; "
            f"{none(now, 'in this window')}."
        )
    state = {True: "changed", False: "unchanged", None: "not known"}
    said = "; ".join(
        f"{UNDERNEATH_NAMES[k]} {values(now, k)} against {values(before, k)} "
        f"({state[under['changed'][k]]})"
        for k in UNDERNEATH
    )
    return (
        f"- What changed underneath, against the last window: {said}. "
        f"{none(now, 'in this window')}, {none(before, 'in the last')}."
    )


def _coverage_lines(
    process: dict, spend: dict | None, metrics: dict | None, cost: dict | None = None,
    harness: dict | None = None,
) -> str:  # fmt: skip
    """The *Coverage* lines for the report's window, one a headline, then what changed underneath
    and what Claude Code offers (`harness`, 431); none with no change closed. `cost` is
    `_cost()`'s: its waste line names the runs recorded before purposes, which count in no share,
    and its rework-by-cause line follows it."""
    if not process["window"]["closed"]:
        return ""
    heads = [
        ("lead time", process["lead"]), ("escape rate", process["escapes"]),
        ("the person's minutes", metrics), ("spend", spend),
    ]  # fmt: skip
    lines = [_coverage_line(name, block) for name, block in heads]
    untagged = (cost or {}).get("untagged", {}).get("runs", 0)
    lines += [
        _coverage_line("cost per landed change", cost),
        _coverage_line(
            "waste share",
            (cost or {}).get("waste"),
            f"{untagged} runs untagged" if untagged else "",
        ),
        _coverage_line("rework by cause", (cost or {}).get("waste", {}).get("rework_causes")),
    ]
    if process.get("underneath"):
        lines.append(_underneath_text(process["underneath"]))
    if harness:
        lines.append(_harness_text(harness))
    return "\n\n" + "\n".join(lines)


NO_INDICATORS = (
    "No indicators set: name commands in retro.indicators (.sdlc/config.toml) to see them here."
)


def _code(text: str) -> str:
    """`text` as a Markdown code span, its fence longer than any backtick run inside it."""
    fence = "`" * (max((len(r) for r in re.findall(r"`+", text)), default=0) + 1)
    pad = " " if "`" in text else ""
    return f"{fence}{pad}{text}{pad}{fence}"


def _indicators_text(host: list[dict] | None) -> str:
    """`## Indicators`: each `retro.indicators` command by name, in config order, with its rows as
    a table under `indicators.HEADER`, which the next retrospective reads back, or one sentence
    saying why there are none. A command's raw output or stderr is never written here."""
    if not host:
        return NO_INDICATORS
    parts = []
    for row in host:
        if row["rows"] is not None:
            body = _table(list(indicators.INDICATOR_HEAD), [
                [indicators.cell(r["name"]), indicators.cell(r["unit"]) if r["unit"] else "—",
                 indicators.number(r["value"]),
                 "—" if r["last"] is None else indicators.number(r["last"]),
                 indicators.signed(r["change"])]
                for r in row["rows"]
            ])  # fmt: skip
        elif row["not_rows"].startswith(("failed", "timed out")):
            body = f"It {row['not_rows']}."
        else:
            body = (
                f"Its output isn't indicator rows ({row['not_rows']}), so it is in "
                "`sdlc.py retro`'s output only."
            )
        parts.append(f"{_code(row['command'])}\n\n{body}")
    return "\n\n".join(parts)


# ---------------------------------------------------------------- the Tests section (674)

# The test times `sdlc.py retro`'s JSON run keeps for the report to render, never run again (674
# R6), the host's `retro.test_times` having run once in `_evidence()`: aggregates
# alone, in the git common dir, never in a tree: a write with no WAIT, state like the main lock.
# Its `day` is what keeps an old one out of a later report, so it is never removed.
TESTS_READING = "sdlc-retro-tests.json"
TESTS_VERSION = 1
# The Tests table's header line, which the next retrospective reads back (`_last_rows()`).
TESTS_HEAD = ("Test figure", "Value", "Last retrospective", "Change")
TESTS_UNSET = (
    "No test times: name a command in retro.test_times (.sdlc/config.toml) to see them here."
)
TESTS_NONE = (
    "No test times: no reading of retro.test_times was kept on {day}, which `sdlc.py retro` keeps "
    "when it runs that day."
)
TESTS_FAILED = "No test times: retro.test_times gave no test case ({kinds})."


def _failure_kind(row: dict) -> str | None:
    """A `_times()` command row's kind of failure, None for one that gave cases: from its exit,
    its error's start and its `truncated` flag, never the error's text, which holds stderr."""
    if not row["error"]:
        return None
    if row["exit"] is None:
        return "timed out" if row["error"].startswith("timed out") else "could not start"
    if row["exit"] != 0:
        return f"exited {row['exit']}"
    return "truncated" if row["truncated"] else "not JUnit XML"


def _tests_reading_path(home: Path) -> Path | None:
    where = sdlc._ledger_dir(home)
    return where / TESTS_READING if where else None


def _keep_tests(home: Path, times: dict, day: date) -> None:
    """Keep `_times()`'s reading as `TESTS_READING` for `day` (674 R6): its state, counts, files
    and each failing command's kind, never a command's output, stderr or a test's id. Nothing for
    `unset`; a write that fails leaves the old one and raises nothing."""
    path = _tests_reading_path(home)
    if path is None or times["state"] == "unset":
        return
    reading = {
        "version": TESTS_VERSION, "day": day.isoformat(), "state": times["state"],
        "tests": times.get("tests"), "seconds": times.get("seconds"),
        "files": times.get("files") or [],
        "failed": [k for row in times["commands"] if (k := _failure_kind(row))],
    }  # fmt: skip
    tmp = path.with_name(f"{TESTS_READING}.{os.getpid()}.tmp")
    try:
        tmp.write_text(json.dumps(reading, indent=2) + "\n", encoding="utf-8", newline="\n")
        os.replace(tmp, path)
    except OSError:
        tmp.unlink(missing_ok=True)


def _number(value: object) -> bool:
    return isinstance(value, int | float) and type(value) is not bool and math.isfinite(value)


def _readable(data: object) -> bool:
    """A kept reading this version wrote whole: an unreadable one renders as none, never raises."""
    if not isinstance(data, dict) or data.get("version") != TESTS_VERSION:
        return False
    failed = data.get("failed")
    if not isinstance(failed, list) or not all(isinstance(k, str) for k in failed):
        return False
    if data.get("state") == "failed":
        return True
    files = data.get("files")
    return (
        data.get("state") == "ok" and _number(data.get("tests")) and _number(data.get("seconds"))
        and isinstance(files, list)
        and all(isinstance(f, dict) and isinstance(f.get("file"), str) and _number(f.get("seconds"))
                and _number(f.get("share")) for f in files)
    )  # fmt: skip


def _kept_tests(home: Path, cfg: dict, day: date) -> dict:
    """What `{{tests}}` renders for a report on `day` (674 R8): `{"state": "unset"}` without
    `retro.test_times`; the kept reading when it is `day`'s and reads whole; else `{"state":
    "none", "day"}`. It reads one file and runs nothing (R9)."""
    if not cfg["retro"]["test_times"]:
        return {"state": "unset"}
    path = _tests_reading_path(home)
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path else None
    except (OSError, ValueError):
        data = None
    if _readable(data) and data.get("day") == day.isoformat():
        return data
    return {"state": "none", "day": day.isoformat()}


def _tests_text(kept: dict | None, last: dict | None) -> str:
    """`## Tests` (674 R7, R8): an `ok` reading as a table under `TESTS_HEAD`, its cases, seconds
    and each file's seconds and share, each against `last` (`_last_rows()`'s `tests`), with the
    change `indicators.signed()` gives and `—` where there is no last value; else one sentence,
    a failure's naming each command's kind of failure alone. None reads as unset."""
    kept = kept or {"state": "unset"}
    if kept["state"] == "unset":
        return TESTS_UNSET
    if kept["state"] == "none":
        return TESTS_NONE.format(day=kept["day"])
    if kept["state"] == "failed":
        return TESTS_FAILED.format(kinds=", ".join(kept["failed"]) or "no kind kept")
    last = last or {}
    figures = [("Cases", kept["tests"]), ("Seconds", kept["seconds"])]
    for row in kept["files"]:
        name = " ".join(row["file"].split())
        figures += [(f"Seconds: {name}", row["seconds"]), (f"Share: {name}", row["share"])]
    rows = []
    for name, value in figures:
        before = last.get((name,))
        change = None if before is None else round(value - before, 3)
        rows.append(
            [
                indicators.cell(name),
                indicators.number(value),
                _num(before),
                indicators.signed(change),
            ]
        )
    return _table(list(TESTS_HEAD), rows)


# ---------------------------------------------------------------- the change records (811)

# The fields of a test case `retro.test_times` gave that `TEST_CASES` keeps: its id
# (`classname::name`), its file, its seconds and whether it was skipped.
CASE_FIELDS = ("test", "file", "seconds", "skipped")
# The test cases `sdlc.py retro`'s JSON run last read, with its day, for the change records'
# `failed_test` and the failure figures (811 R7): in the git common dir, never in a tree, a file
# apart from `TESTS_READING`, which holds aggregates alone; a write with no WAIT, state like the
# main lock. A `failed` or `unset` reading leaves it as it was.
TEST_CASES = "sdlc-retro-cases.json"
CASES_VERSION = 1
# The change records as one SQLite file, rebuilt whole from history when what it was built from
# changed (`_records_current()`, 812) and put in place by `os.replace`, so a run that fails leaves
# the old one whole (811 R1). In the git common dir, never committed: a write with no WAIT, state
# like the main lock. Deleting it loses nothing.
RECORDS_FILE = "sdlc-records.sqlite"
# The running plugin's code the file is built by: every `.py` under it is in the key (812 R7).
RECORDS_CODE = Path(__file__).resolve().parent
# The fixed words of a gate record a host's rows may hold beside `_vocabulary()`'s others (811 R8):
# its kinds, verdicts, scopes, remotes and a `factory.py check`'s source.
GATE_WORDS = (
    "round", "land", "patch", "build", "hand", "PASS", "FAIL", "full", "land_rest", "bisect",
    "pr_rest", "pr", "round_remote", "land_remote", "bisect_remote", "check",
)  # fmt: skip
# The shapes a host change's close time, versions and models are kept in (811 R8): anything else
# is null, so no name of the host's can ride in them.
HOST_DATE_RE = re.compile(
    r"\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})?)?"
)
HOST_VERSION_RE = re.compile(r"\d+(?:\.\d+){1,3}")
HOST_MODEL_RE = re.compile(r"claude-[a-z0-9][a-z0-9.-]*|opus|sonnet|haiku|fable")
FAILURES_NOTE = (
    "These are minimums: a failure fixed before a gate, or found outside one, leaves no record, a "
    "gate keeps only the last lines of its output, and a test another test's output names is "
    "counted too. A test with no recorded failure may still be catching mistakes."
)
# The failures table's header line: never `TESTS_HEAD`, so `_last_rows()` reads the times alone.
FAILURES_HEAD = ("Test", "Guard", "Recorded gates failed", "Last failed", "Claude Code", "Models")
FAILURES_UNSET = "Nothing recorded: no retro.test_times names the tests."
FAILURES_UNKEPT = (
    "Nothing recorded: no test names were kept on {day}, which `sdlc.py retro` keeps when it runs "
    "that day."
)
FAILURES_NO_GATES = "Nothing recorded: history holds no gate attempt."
FAILURES_COVERAGE = (
    "Over {attempts} recorded gate attempts, {failed} failed and {named} of those named a test."
)


def _cases_path(home: Path, name: str) -> Path | None:
    where = sdlc._ledger_dir(home)
    return where / name if where else None


def _keep_cases(home: Path, cases: list[dict] | None, day: date) -> None:
    """Keep `_times()`'s cases as `TEST_CASES` for `day` (811 R7). Nothing without cases, so a
    `failed` or `unset` reading leaves the kept file as it was; a write that fails leaves the old
    one and raises nothing."""
    path = _cases_path(home, TEST_CASES)
    if path is None or not cases:
        return
    kept = {"version": CASES_VERSION, "day": day.isoformat(),
            "cases": [{k: c.get(k) for k in CASE_FIELDS} for c in cases]}  # fmt: skip
    tmp = path.with_name(f"{TEST_CASES}.{os.getpid()}.tmp")
    try:
        tmp.write_text(json.dumps(kept) + "\n", encoding="utf-8", newline="\n")
        os.replace(tmp, path)
    except OSError:
        tmp.unlink(missing_ok=True)


def _kept_cases(home: Path) -> tuple[str | None, list[dict] | None]:
    """The kept cases' day and cases, `(None, None)` with none or one that doesn't read whole."""
    path = _cases_path(home, TEST_CASES)
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path else None
    except (OSError, ValueError):
        data = None
    if not isinstance(data, dict) or data.get("version") != CASES_VERSION:
        return None, None
    cases = data.get("cases")
    whole = isinstance(cases, list) and all(
        isinstance(c, dict) and isinstance(c.get("test"), str)
        and isinstance(c.get("file"), str | None) for c in cases
    )  # fmt: skip
    return (str(data.get("day")), cases) if whole else (None, None)


def _change_row(rec: dict) -> dict:
    """A closed change's `change` row (811 R2), what it ran on by `_ran_on()`."""
    ran = _ran_on(rec)
    return {
        "name": rec["name"], "host": None, "sha": rec.get("sha"), "close_sha": rec.get("close_sha"),
        "close_at": rec.get("close_at"),
        "tier": None if rec.get("tier") is None else str(rec["tier"]), "way": _way(rec),
        **{k: ",".join(sorted(ran[k])) or None for k in UNDERNEATH},
        "rec": rec,
    }  # fmt: skip


def _record_changes(home: Path, cfg: dict) -> list[dict]:
    """Every change closed on the base branch, oldest first, as `change` rows."""
    return [_change_row(r) for r in sdlc.closed_changes(home, None, cfg["git"]["base"])]


def _guide_severities() -> list[str]:
    """The guide's severity words, never a host's own (812 R6)."""
    return sdlc.severities(sdlc.GUIDE_DIR, {"docs": {"process": None}})


def _records_words(vocab: dict[str, set[str]]) -> set[str]:
    """The words a host's rows may hold (811 R8, 812 R6): `_vocabulary()`'s, a review's states
    and a finding's ranks, passes, dispositions and `FINDING_BY`, and the guide's severities."""
    return set().union(
        *vocab.values(), REVIEW_STATES, sdlc.FINDING_RANKS.values(), sdlc.FINDING_PASSES,
        sdlc.DISPOSITIONS, sdlc.FINDING_BY, _guide_severities(),
    )  # fmt: skip


def _records_hosts(home: Path) -> list[dict]:
    """The other repos' rows (811 R8, 812 R6), in the plugin's own repo with a host list alone,
    else none, the list read without discovery, so a rebuild never lists the installed plugins
    (813 R17): each read host's closed changes as `change` rows labelled `host-<k>`, `k` by the
    list's order, each change `host-<k>:<n>`, with its gate attempts' numbers, each stage's
    numbers, its review's state and counts, each finding's rank, pass, disposition and `by`, and
    each fixed bug's severity. Each is reduced by `_host_safe()`, and every string left outside
    `_records_words()` is dropped (`_scrub()`) before the labels go on; then its close time, what
    it ran on and each fixed bug's reported day, each value kept only in its shape (`_shaped()`),
    and the bug's introducer as the host's own label. No commit id, and no session, line or test
    row, finding's id or text, bug id, `Introduced by:` or path."""
    if not sdlc._own_repo(home):
        return []
    listed = _read_hosts(home, discover=False)
    if listed is None:
        return []
    vocab = _vocabulary(home)
    words = _records_words(vocab)
    out = []
    for k, (_, state, got) in enumerate(listed["rows"], 1):
        if state == "read":
            with sdlc.git_memo():
                out += _records_host(got, f"host-{k}", vocab, words)
    return out


def _numbers_only(fields: dict) -> dict:
    return {
        k: v for k, v in fields.items()
        if isinstance(v, int | float) and not isinstance(v, bool)
    }  # fmt: skip


def _records_host(got: dict, label: str, vocab: dict, words: set[str]) -> list[dict]:
    """One read host's rows for `_records_hosts()`, labelled `label`."""
    out = []
    ref = _read_at(got["checkout"], got["trunk"])[0]
    records_of = _records_readers(got["checkout"], got["closed"], ref)
    names = [rec["name"] for rec in got["closed"]]
    introducer = _introducer(names)
    severities = set(_guide_severities())
    kept = set(change_records.STAGE_FIELDS.values())
    for n, rec in enumerate(got["closed"], 1):
        safe = _host_safe(rec, vocab)
        row = {"tier": safe["tier"], "way": (safe["metrics"] or {}).get("mode") or "unknown"}
        attempts = []
        show, listing = records_of(rec)
        for record in change_records.gate_records(show, listing, sdlc.run_records):
            for i, a in enumerate(record["attempts"], 1):
                code = str(a["exit"] or "")
                attempts.append({
                    "kind": record["kind"], "n": record["n"], "attempt": i,
                    "verdict": a["verdict"], "exit": int(code) if code.isdigit() else None,
                    "seconds": a["seconds"], "waited": a["waited"], "scope": a["scope"],
                    "remote": a["remote"], "source": a["source"],
                })  # fmt: skip
        stages = {
            s: _numbers_only({k: v for k, v in f.items() if k in kept})
            for s, f in _stage_rows(rec).items() if s in sdlc.metrics.STAGES
        }  # fmt: skip
        seen = _review_at(show, rec.get("findings"))
        counts = seen["counts"] if isinstance(seen["counts"], dict) else {}
        review = {
            "state": seen["state"],
            "counts": _numbers_only({k: counts.get(k) for k in change_records.REVIEW_COUNTS}),
            "findings": [
                {k: f.get(k) for k in ("rank", "pass", "disposition")}
                | ({"by": f["by"]} if f.get("by") in sdlc.FINDING_BY else {})
                for f in seen["findings"]
            ],
        }  # fmt: skip
        fixed = _fixed_rows(rec, introducer)
        bugs = [{"severity": f["severity"]} if f["severity"] in severities else {} for f in fixed]
        (row, attempts, stages, review, bugs), _ = _scrub(
            [row, attempts, stages, review, bugs], words
        )
        for bug, f in zip(bugs, fixed, strict=True):
            bug["reported"] = _shaped(f["reported"], HOST_DATE_RE)
            by = f["introducer"]
            bug["introducer"] = f"{label}:{names.index(by) + 1}" if by else None
        ran = _ran_on(rec)
        row["close_at"] = _shaped(rec.get("close_at"), HOST_DATE_RE)
        row["claude"] = _shaped(",".join(sorted(ran["claude"])), HOST_VERSION_RE)
        row["models"] = _shaped(",".join(sorted(ran["models"])), HOST_MODEL_RE)
        row["plugin"] = _shaped(",".join(sorted(ran["plugin"])), HOST_VERSION_RE)
        out.append({"change": row | {"name": f"{label}:{n}", "host": label},
                    "attempts": attempts, "stages": stages, "review": review,
                    "fixed": bugs})  # fmt: skip
    return out


def _stage_rows(rec: dict) -> dict[str, dict]:
    """A closed change's stages as its `Close` commit's `Sdlc-Stage` lines give them
    (`parse_trailers()`' `stages`), each with its `stops` (`metrics.stops()`, 812 R1)."""
    stages = (rec.get("metrics") or {}).get("stages") or {}
    return {
        name: {**fields, "stops": sdlc.metrics.stops(fields)}
        for name, fields in stages.items() if isinstance(fields, dict)
    }  # fmt: skip


def _fix_detail(value: object) -> str | None:
    """A fixed bug's detail as its `Sdlc-Fixes:` line records it, as text; None for `unknown` or
    none (812 R4)."""
    if value is None or isinstance(value, bool):
        return None
    text = str(value)
    return None if text in ("", "unknown") else text


def _fixed_rows(rec: dict, introducer) -> list[dict]:
    """Each bug a closed change fixed (812 R4), each id once, its intent's `fixes:` first, then
    any more its `Close` commit's `Sdlc-Fixes:` lines name: the details as the line records them
    (`_fix_detail()`), all None with no line, and `introducer`, the closed change
    `introduced_by` names (`_introducer()`'s), or None. Never asks GitHub."""
    recorded = (rec.get("metrics") or {}).get("fixes") or {}
    rows = []
    for bug in dict.fromkeys([*(rec.get("fixes") or []), *recorded]):
        fields = recorded.get(bug) if isinstance(recorded.get(bug), dict) else {}
        said = {k: _fix_detail(fields.get(k)) for k in FIX_DETAILS}
        by = said["introduced_by"]
        rows.append({"bug": str(bug), **said, "introducer": introducer(by) if by else None})
    return rows


def _shaped(value: object, shape: re.Pattern) -> str | None:
    """The comma-joined parts of `value` `shape` matches whole, the rest dropped; None with
    none (811 R8)."""
    parts = [v for v in str(value or "").split(",") if shape.fullmatch(v)]
    return ",".join(parts) or None


def _records_conn(home: Path, cfg: dict, cases: list[dict] | None, conn=None, hosts=()):
    """The change records built into `conn`, an in-memory one unless given (811 R2), over every
    closed change and `cases` as the names: each change with its stages, its review at its own
    commit and the bugs it fixed (812 R1-R4)."""
    conn = conn if conn is not None else sqlite3.connect(":memory:")
    with sdlc.git_memo():
        changes = _record_changes(home, cfg)
        records_of = _records_readers(home, [c["rec"] for c in changes], cfg["git"]["base"])
        introducer = _introducer([c["name"] for c in changes])
        for c in changes:
            rec = c["rec"]
            c["stages"] = _stage_rows(rec)
            c["review"] = _review_at(records_of(rec)[0], rec.get("findings"))
            c["fixed"] = _fixed_rows(rec, introducer)
        change_records.build(conn, changes, records_of, cases, list(hosts), sdlc.run_records)
    return conn


def _code_digest(where: Path) -> str | None:
    """A digest of every `.py` file under `where`, by its path there and its bytes; None when one
    can't be read (812 R7, R10)."""
    digest = hashlib.sha256()
    try:
        for path in sorted(where.rglob("*.py"), key=lambda p: p.relative_to(where).as_posix()):
            digest.update(path.relative_to(where).as_posix().encode("utf-8") + b"\0")
            digest.update(path.read_bytes() + b"\0")
    except OSError:
        return None
    return digest.hexdigest()


def _records_hosts_key(home: Path) -> object:
    """The hosts' part of the key (812 R7): in the plugin's own repo with a host list, the list's
    text, each listed row's state and the commit a read one would be read at (`_host_at()`, no
    history read), and the words host rows are scrubbed to; `{}` elsewhere. None when it can't
    tell: a host `failed`, or the list couldn't be read."""
    if not sdlc._own_repo(home):
        return {}
    try:
        listed = _read_hosts(home, _host_at, discover=False)
        if listed is None:
            return {}
        text = (home / HOSTS_FILE).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    rows = []
    for _, state, got in listed["rows"]:
        if state == "failed":
            return None
        rows.append([state, got["head"] if state == "read" else None])
    return {"list": text, "rows": rows, "words": sorted(_records_words(_vocabulary(home)))}


def _records_key(home: Path, cfg: dict, cases: list[dict] | None) -> str | None:
    """What the change records are built from, as one SHA-256 (812 R7): the base branch and the
    commit it names, the test names matched by, `plugin_version()`, `RECORDS_CODE`'s digest, the
    resolved config whole and, in the plugin's own repo with a host list, the hosts' part
    (`_records_hosts_key()`). None when any part can't be told, which matches no file."""
    trunk = cfg["git"]["base"]
    head = sdlc._git(home, "rev-parse", "--verify", "-q", f"{trunk}^{{commit}}") if trunk else None
    code = _code_digest(RECORDS_CODE)
    hosts = _records_hosts_key(home)
    if head is None or code is None or hosts is None:
        return None
    parts = {
        "base": [trunk, head],
        "cases": [[c.get("test"), c.get("file")] for c in cases] if cases else None,
        "plugin": sdlc.plugin_version(), "code": code, "config": cfg, "hosts": hosts,
    }  # fmt: skip
    text = json.dumps(parts, sort_keys=True, ensure_ascii=False, default=str)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _records_path(home: Path) -> Path | None:
    """`RECORDS_FILE` in the git common dir; None outside a repo."""
    where = sdlc._ledger_dir(home)
    return where / RECORDS_FILE if where else None


def _records_reused(path: Path, key: str | None):
    """The file at `path` opened read-only when it was built from `key` (812 R8), else None: no
    key, no file, no `built` table, or no file SQLite reads (R10)."""
    if key is None or not path.is_file():
        return None
    try:
        conn = change_records.open_read_only(path)
    except sqlite3.Error:
        return None
    if change_records.read_key(conn) == key:
        return conn
    conn.close()
    return None


def _records_write(home: Path, cfg: dict, cases: list[dict] | None, path: Path, key) -> None:
    """Rebuild the file at `path` whole (811 R1), hosts included, with `key` in the same
    transaction as the rows, into a temporary name of this process put in place by
    `os.replace`. Raises `OSError` or `sqlite3.Error`, the old file left whole and no temporary
    name behind."""
    tmp = path.with_name(f"{RECORDS_FILE}.{os.getpid()}.tmp")
    try:
        tmp.unlink(missing_ok=True)
        conn = sqlite3.connect(tmp)
        try:
            _records_conn(home, cfg, cases, conn, _records_hosts(home))
            change_records.write_key(conn, key)
            conn.commit()
        finally:
            conn.close()
        os.replace(tmp, path)
    except (OSError, sqlite3.Error):
        tmp.unlink(missing_ok=True)
        raise


def _records_current(home: Path, cfg: dict, cases: list[dict] | None, write: bool):
    """The change records and whether they were rebuilt (812 R8, R11): the file, read-only, when
    `_records_key()` matches the one it keeps; else, with `write`, the file rebuilt as `records`
    rebuilds it; else, or where it can't be written or opened, built in memory as before."""
    path = _records_path(home)
    if path is not None:
        key = _records_key(home, cfg, cases)
        conn = _records_reused(path, key)
        if conn is not None:
            return conn, False
        if write:
            try:
                _records_write(home, cfg, cases, path, key)
                return change_records.open_read_only(path), True
            except (OSError, sqlite3.Error):
                pass
    return _records_conn(home, cfg, cases), True


def _guards(entry: str, test: str) -> bool:
    """Whether a `retro.guards` entry names the case `test` (811 R9): the id itself, or its start
    with `::` or `[` right after."""
    return test == entry or test.startswith(f"{entry}::") or test.startswith(f"{entry}[")


def _failures(
    home: Path, cfg: dict, cases: list[dict] | None, slowest: list[dict], conn=None
) -> dict:
    """`tests.failures` (811 R10): for each of `slowest` and each `retro.guards` entry, the
    recorded gate attempts naming it (`failed`) and the `last` (`change_records.failures()`), a
    guard no case in `cases` names a row `unmatched`; `coverage`; `FAILURES_NOTE`; and `state`:
    `unset` without `retro.test_times`, `none` with no gate attempt recorded, else `ok`. Read from
    `conn`, the run's one reading (813 R9), or without one from the file, rebuilt when stale
    (`_records_current()`, 812 R11), closed once read; never a list of the tests that never
    failed."""
    out = {"state": "unset", "rows": [], "coverage": None, "note": FAILURES_NOTE}
    if not cfg["retro"]["test_times"]:
        return out
    guards = cfg["retro"]["guards"]
    known = [c["test"] for c in cases or []]
    wanted = [(r["test"], r["file"], any(_guards(g, r["test"]) for g in guards), [r["test"]])
              for r in slowest]  # fmt: skip
    for g in guards:
        named = [t for t in known if _guards(g, t)]
        files = {c.get("file") for c in cases or [] if c["test"] in named}
        wanted.append((g, files.pop() if len(files) == 1 else None, True, named))
    own = conn is None
    conn = _records_current(home, cfg, cases, write=True)[0] if own else conn
    try:
        found = change_records.failures(conn, [ids for *_, ids in wanted])
    finally:
        if own:
            conn.close()
    for (test, file, guard, ids), row in zip(wanted, found["rows"], strict=True):
        said = {"test": test, "file": file, "guard": guard, **row}
        if not ids:
            said |= {"state": "unmatched", "failed": None, "last": None}
        out["rows"].append(said)
    out["coverage"] = found["coverage"]
    out["state"] = "ok" if found["coverage"]["attempts"] else "none"
    return out


def _report_cases(home: Path, cfg: dict, day: date) -> list[dict] | None:
    """The test cases a report on `day` reads the records with (811 R12, 813 R9): those kept for
    `day`, None without `retro.test_times` or with none kept that day, as `retro`'s JSON run that
    day had none."""
    if not cfg["retro"]["test_times"]:
        return None
    kept_day, cases = _kept_cases(home)
    return cases if kept_day == day.isoformat() else None


def _report_failures(home: Path, cfg: dict, day: date, conn=None) -> dict:
    """What `## Tests`' failures table renders for a report on `day` (811 R12): `unset` without
    `retro.test_times`; `unkept` with no cases kept that day; else `_failures()` over the kept
    cases and the slowest of them, read from `conn` when given. It runs no host command."""
    if not cfg["retro"]["test_times"]:
        return {"state": "unset"}
    cases = _report_cases(home, cfg, day)
    if cases is None:
        return {"state": "unkept", "day": day.isoformat()}
    return _failures(home, cfg, cases, _slowest(cases), conn)


def _failures_text(view: dict | None) -> str:
    """The failures table after the times (811 R12): under `FAILURES_HEAD`, each row's count of
    recorded gates and its last, then the coverage and `FAILURES_NOTE`; else one "Nothing
    recorded" sentence. None renders nothing."""
    if view is None:
        return ""
    state = view["state"]
    if state == "unset":
        return FAILURES_UNSET
    if state == "unkept":
        return FAILURES_UNKEPT.format(day=view["day"])
    if state == "none":
        return FAILURES_NO_GATES
    rows = []
    for r in view["rows"]:
        last = r["last"]
        failed = "no case matched" if r.get("state") == "unmatched" else r["failed"]
        rows.append([
            indicators.cell(r["test"]), "yes" if r["guard"] else "",
            indicators.cell(str(failed)),
            "—" if last is None else indicators.cell(f"{last['closed']}, {last['change']}"),
            "—" if last is None else indicators.cell(", ".join(last["claude"]) or "—"),
            "—" if last is None else indicators.cell(", ".join(last["models"]) or "—"),
        ])  # fmt: skip
    table = _table(list(FAILURES_HEAD), rows) if rows else ""
    said = FAILURES_COVERAGE.format(**view["coverage"])
    return "\n\n".join(p for p in (table, said, FAILURES_NOTE) if p)


def cmd_records(root: Path, query: str | None, schema: bool = False) -> int:
    """`sdlc.py records` (811 R1, R4, R5; 812 R8): with `schema`, each table's `CREATE`; else
    reuse `RECORDS_FILE` in the git common dir when `_records_key()` matches the one it keeps, or
    rebuild it from history (`_records_write()`), then run `query` on it read-only and print the
    file's path, whether it was `rebuilt`, each table's rows, the day of the kept test names (null
    with none) and the query's `columns`, `rows` (at most `change_records.ROWS_SHOWN`) and `more`.
    A query SQLite or the guard refuses is exit 1 with why, the file unchanged. Writes nothing in
    a checkout."""
    if schema:
        print(change_records.schema(), end="")
        return 0
    home = sdlc.main_root(root)
    cfg, warnings, parsed = sdlc.load_config(home)
    if not parsed:
        return sdlc._refused(warnings[0])
    if not query:
        return sdlc._refused("records: name a query, or --schema for the tables")
    where = sdlc._ledger_dir(home)
    if where is None:
        return sdlc._refused("records: not a git repository")
    day, cases = _kept_cases(home)
    path = where / RECORDS_FILE
    key = _records_key(home, cfg, cases)
    conn = _records_reused(path, key)
    rebuilt = conn is None
    if rebuilt:
        try:
            _records_write(home, cfg, cases, path, key)
        except (OSError, sqlite3.Error) as e:
            return sdlc._refused(
                f"records: the file could not be built, and the old one stays: {e}"
            )
        conn = change_records.open_read_only(path)
    try:
        held = change_records.counts(conn)
        out = change_records.run(conn, query, change_records.ROWS_SHOWN)
    finally:
        conn.close()
    if "error" in out:
        return sdlc._refused(f"records: the query was refused: {out['error']}")
    said = {"path": path.as_posix(), "rebuilt": rebuilt, "tables": held,
            "names": day if cases else None, **out}  # fmt: skip
    print(json.dumps(said, indent=2, ensure_ascii=False, default=str))
    return 0


# ---------------------------------------------------------------- saved questions (813)

# The plugin's questions, read in place (813 R1); a repo's are `HOST_QUESTIONS` at its base
# branch's commit, a file there replacing the plugin's of its name. Read before `sdlc` is bound.
QUESTIONS_DIR = Path(__file__).resolve().parent.parent / "questions"
HOST_QUESTIONS = ".sdlc/questions"
# How long one question may run, and how many of its rows are kept (813 R5, R10).
QUESTION_SECONDS = 10
QUESTION_ROWS = 20
QUESTION_NAME_RE = re.compile(r"[a-z0-9][a-z0-9-]*")
QUESTION_ASKS_RE = re.compile(r"--\s+(\S.*)")
QUESTION_FIELDS = ("name", "asks", "source", "state", "columns", "rows", "more", "why")
QUESTIONS_UNREAD = f"{HOST_QUESTIONS}/ was not read: there is no base branch to read it at"
QUESTIONS_NONE = "No questions: the plugin's are turned off here, and this repo saves none."


def _question_files(home: Path, cfg: dict) -> tuple[dict[str, dict], list[str]]:
    """Each question's file by name, its stem (813 R1): the plugin's `QUESTIONS_DIR/*.sql` from
    disk, then the repo's `HOST_QUESTIONS/*.sql` at the base branch's commit (`git ls-tree`, `git
    show`), never the checkout's, each replacing the plugin's of its name. Each is its `source`
    and `text`, or `why` it couldn't be read: not UTF-8. And the problems: with no base branch,
    or a listing that fails, the repo's aren't read."""
    files: dict[str, dict] = {}
    for path in sorted(QUESTIONS_DIR.glob("*.sql")):
        files[path.stem] = {"source": "plugin", **_question_text(path.read_bytes)}
    trunk = cfg["git"]["base"]
    if not trunk:
        return files, [QUESTIONS_UNREAD]
    try:
        listed = sdlc._git(home, "ls-tree", "-z", trunk, "--", f"{HOST_QUESTIONS}/")
    except UnicodeDecodeError:
        listed = None
    if listed is None:
        return files, [f"{HOST_QUESTIONS}/ was not read at {trunk}: git couldn't list it"]
    for entry in listed.split("\0"):
        meta, _, rel = entry.partition("\t")
        if meta.split()[1:2] != ["blob"] or not rel.endswith(".sql"):
            continue

        def shown(rel: str = rel) -> bytes:
            text = sdlc._git(home, "show", f"{trunk}:{rel}")
            return b"" if text is None else text.encode("utf-8")

        files[rel.rsplit("/", 1)[-1].removesuffix(".sql")] = {"source": "repo",
                                                              **_question_text(shown)}  # fmt: skip
    return files, []


def _question_text(read) -> dict:
    """`{"text": ...}` from the bytes `read()` gives, or `{"why": ...}` when they aren't UTF-8,
    which `_git()` raises on as the bytes would."""
    try:
        return {"text": read().decode("utf-8")}
    except UnicodeDecodeError:
        return {"why": "the file isn't UTF-8"}


def _parse_question(name: str, source: str, text: str = "", why: str | None = None) -> dict:
    """A question's file read (813 R1, R6): `off` when it holds no statement, only comments and
    blank lines; `failed` with `why` for a file that didn't read, a stem not of
    `QUESTION_NAME_RE`'s shape or a first line not `-- <what it answers>`; else its `asks`, that
    line's text, and its `sql`, the rest."""
    failed = dict.fromkeys(QUESTION_FIELDS) | {"name": name, "source": source, "state": "failed"}
    if why is not None:
        return failed | {"why": why}
    if not QUESTION_NAME_RE.fullmatch(name):
        return failed | {"why": f"its name isn't of the shape {QUESTION_NAME_RE.pattern}"}
    lines = text.strip().splitlines()
    if all(not ln.strip() or ln.strip().startswith("--") for ln in lines):
        return {"name": name, "source": source, "state": "off"}
    asks = QUESTION_ASKS_RE.fullmatch(lines[0].strip())
    if not asks:
        return failed | {"why": "its first line isn't `-- <what it answers>`"}
    return {"name": name, "source": source, "asks": asks[1], "sql": "\n".join(lines[1:])}


def _saved_questions(home: Path, cfg: dict) -> tuple[list[dict], list[str]]:
    """Every question in name order, read (`_question_files()`) and parsed (`_parse_question()`),
    and the problems reading them."""
    files, problems = _question_files(home, cfg)
    return [_parse_question(n, **files[n]) for n in sorted(files)], problems


def _records_for(home: Path, cfg: dict, cases: list | None, failures: bool, asked: list[dict]):
    """The one reading of the records a run shares (813 R9), `_records_current()`'s with `cases`,
    rebuilt when stale: when the failure figures need it (`failures`) or a question in `asked`
    runs; else None, opening nothing."""
    if not (failures or any("sql" in q for q in asked)):
        return None
    return _records_current(home, cfg, cases, write=True)[0]


def _questions(reading, asked: list[dict], window: list[str], since: dict | None,
               today: date) -> list[dict]:  # fmt: skip
    """`retro`'s `questions` (813 R2): each of `asked` that runs answered on one copy of
    `reading` holding this repo's rows alone, under the question guard
    (`change_records.questions_reading()`), closed once all have run. Each is bound `:window`, the
    JSON array of `window`'s names, `:since`, the last retrospective's day or null, and `:today`;
    it is `timed_out` past `QUESTION_SECONDS`, `failed` with SQLite's why or when its columns are
    a header the next retrospective reads back (R11), else `ok` with its first `QUESTION_ROWS`
    rows, a blob as its length in bytes, and `more`, the rest counted. The rest pass as they are."""
    params = {"window": json.dumps(window), "since": since["date"] if since else None,
              "today": today.isoformat()}  # fmt: skip
    runs = reading is not None and any("sql" in q for q in asked)
    copy = change_records.questions_reading(reading) if runs else None
    heads = {
        indicators.INDICATOR_HEAD: "Indicators",
        SCORECARD_HEAD: "Scorecard",
        TESTS_HEAD: "Tests",
        FAILURES_HEAD: "failures",
        EXPERIENCE_HEAD: "Experience",
    }
    out = []
    try:
        for q in asked:
            if "sql" not in q:
                out.append(q)
                continue
            got = change_records.run(copy, q["sql"], QUESTION_ROWS, params, QUESTION_SECONDS)
            entry = {"name": q["name"], "asks": q["asks"], "source": q["source"], "state": "ok",
                     "columns": None, "rows": None, "more": None, "why": None}  # fmt: skip
            shape = None if "error" in got else tuple(map(_question_cell, got["columns"]))
            if got.get("timed_out"):
                entry |= {
                    "state": "timed_out",
                    "why": f"it ran past {QUESTION_SECONDS:g} seconds and was stopped",
                }
            elif "error" in got:
                entry |= {"state": "failed", "why": f"SQLite refused it: {got['error']}"}
            elif shape in heads:
                entry |= {"state": "failed", "why": (
                    f"its columns are the {heads[shape]} table's header, which the next "
                    "retrospective reads back")}  # fmt: skip
            else:
                rows = [[f"{len(v)} bytes" if isinstance(v, bytes) else v for v in r]
                        for r in got["rows"]]  # fmt: skip
                entry |= {"columns": got["columns"], "rows": rows, "more": got["more"]}
            out.append(entry)
    finally:
        if copy is not None:
            copy.close()
    return out


def _question_cell(value) -> str:
    """A question's value as a report cell (813 R3): null as `—`, a number as the report writes
    one, any other text on one line, cut at `indicators.NAME_MAX` and escaped."""
    if value is None:
        return "—"
    if isinstance(value, int | float):
        return indicators.number(value)
    return indicators.cell(" ".join(str(value).splitlines())[: indicators.NAME_MAX])


def _questions_text(view: list[dict] | None) -> str:
    """`## Questions` (813 R3): each question that isn't off as `**<name>**: <asks>`, then its
    table, `…and <more> more rows.` after it when rows were cut, "No rows." with none, or one line
    saying why it has no answer; `QUESTIONS_NONE` with none on. None renders nothing."""
    if view is None:
        return ""
    parts = []
    for q in view:
        if q["state"] == "off":
            continue
        lead = f"**{q['name']}**" + (f": {' '.join(q['asks'].split())}" if q["asks"] else "")
        if q["state"] != "ok":
            body = f"No answer: {' '.join(q['why'].split())}."
        elif not q["rows"]:
            body = "No rows."
        else:
            body = _table([_question_cell(c) for c in q["columns"]],
                          [[_question_cell(v) for v in r] for r in q["rows"]])  # fmt: skip
            if q["more"]:
                body += f"\n\n…and {q['more']} more rows."
        parts.append(f"{lead}\n\n{body}")
    return "\n\n".join(parts) or QUESTIONS_NONE


# ---------------------------------------------------------------- the scorecard's sections (184)

NOT_GIVEN = "Not given."
GUARDED = (
    "Quality and Simplicity are guarded by Speed's lead time, and Cost by Quality's escape rate."
)
OUTCOMES_MOVED = (
    "Outcomes moved: scored by the retrospective's product pass, in the direction doc, not here."
)


def _num(value) -> str:
    """A figure as the report writes it, `—` for none."""
    return "—" if value is None else indicators.number(value)


def _scorecard_text(
    card: dict | None, value: dict | None, process: dict, spend: dict | None,
    metrics: dict | None, cost: dict | None, harness: dict | None = None,
    unmeasured: list[dict] | None = None,
) -> str:  # fmt: skip
    """`## Scorecard`: the Value band (`_value_text()`) and how outcomes are scored, the pillar
    table under `SCORECARD_HEAD`, which the next retrospective reads back, and what guards the
    pillars that have no guardrail row; then the Trust band: the coverage lines, what changed
    underneath, what Claude Code offers, and the signals no record holds."""
    parts = []
    if value:
        parts += [_value_text(value), OUTCOMES_MOVED]
    if card:
        parts.append(_table(list(SCORECARD_HEAD), [
            [indicators.cell(r["pillar"]), r["role"], indicators.cell(r["figure"]), r["unit"],
             _num(r["value"]), r["n"], _num(r["last"]), r["trend"], indicators.cell(r["note"])]
            for r in card["rows"]
        ]))  # fmt: skip
        parts.append(GUARDED)
    else:
        parts.append("No pillar table given.")
    trust = _coverage_lines(process, spend, metrics, cost, harness).strip()
    signals = "; ".join(u["signal"] for u in unmeasured or UNMEASURED)
    parts.append((trust + "\n" if trust else "") + f"- Unmeasured signals: {signals}.")
    return "\n\n".join(parts)


def _spread_text(spread: dict, unit: str = "s") -> str:
    if not spread["n"]:
        return "none recorded"
    return (
        f"median {_num(spread['median'])}{unit}, 85th percentile {_num(spread['p85'])}{unit}, "
        f"over {spread['n']}"
    )


def _pipeline_speed_text(pipeline: dict | None, window: dict) -> str:
    """Speed's pipeline part: the gates' seconds and slot waits (the round checks' apart, 321),
    this window's and the last's, and the landing's gates, ejections, bisections, base moves,
    accept stops and conflicts, each with its `n`; with no factory change, a sentence saying so
    (`_no_factory_text()`)."""
    if pipeline is None:
        return ""
    if not pipeline["factory"]:
        return _no_factory_text(window).strip()
    lines = _classes_text(pipeline)
    named = (("round", "round"), ("land", "landing"), ("round_check", "round check"),
             ("patch", "patch round"), ("build", "slow build"))  # fmt: skip
    for side, gates in (("this window", pipeline["gates"]["window"]),
                        ("the last", pipeline["gates"]["previous"])):  # fmt: skip
        if gates is None:
            lines.append(f"- Gates, {side}: no earlier window to compare.")
            continue
        for kind, said in named:
            # A report from before 619 gave no patch or slow-build figures.
            if (g := gates.get(kind)) is None:
                continue
            core = g.get("core_seconds")
            per_core = f"; core-seconds {_spread_text(core, '')}" if core and core["n"] else ""
            taken = g.get("from_check")
            more = f"; {taken} more taken from a check" if taken else ""
            lines.append(
                f"- {said.capitalize()} gates, {side}: {_spread_text(g['seconds'])}{per_core}; "
                f"slot wait {_spread_text(g['wait'])}{more}."
            )
            for group, f in (g.get("by_class") or {}).items():
                lines.append(
                    f"  - {_group_name(group)}: {_spread_text(f['seconds'])}; slot wait "
                    f"{_spread_text(f['wait'])}."
                )
    lines += [_mix_text(note, dict(named)[note["kind"]])
              for note in pipeline["gates"].get("mix") or []]  # fmt: skip
    land = pipeline["landing"]
    e, n = land["ejections"], land["n"]
    causes = ", ".join(f"{c} {e.get(c, 0)}" for c in EJECT_CAUSES)
    lines += [
        f"- Landing gates: {land['gates']['total']} over {n} factory landings "
        f"({_num(land['gates']['per_change'])} per change).",
        f"- Ejections: {e['total']} ({causes}), in {e['changes']} of {n} landings.",
        f"- Bisections: {land['bisections']['total']} "
        f"({_num(land['bisections']['per_change'])} per change), over {n}.",
        f"- Base moves: {land['base_moves']['total']} "
        f"({_num(land['base_moves']['per_change'])} per change), in "
        f"{land['base_moves']['changes']} of {n}.",
        f"- Accept stops: {land['accept_stops']['total']} "
        f"({_num(land['accept_stops']['per_change'])} per change), in "
        f"{land['accept_stops']['changes']} of {n}.",
        f"- Conflicts: {land['conflicts']['landing']} at landing, {land['conflicts']['ship']} at "
        "ship.",
        *_gated_text(land.get("gated")),
        *_signals_text(land.get("signals")),
        *_accepts_text(pipeline.get("accepts")),
        _coverage_line("landing", land),
        *_machine_text(pipeline.get("machine")),
        *_use_text(pipeline.get("use")),
    ]
    return "Pipeline:\n\n" + "\n".join(lines)


def _gated_text(gated: dict | None) -> list[str]:
    """The `Landings gated:` line (484 R12), each figure with its `n`; none for a report from
    before it was counted."""
    if not gated:
        return []
    k, s, w = gated["kinds"], gated["seconds"], gated["ready_wait"]
    kinds = ", ".join(f"{kind} {k[kind]}" for kind in (*sdlc.metrics.LANDED_GATES, "unknown"))
    saved = gated["saved_s"]["estimate"]
    # A report from before 572 counted no remote landing gate.
    far = s.get("land_remote")
    far = f", land_remote median {_secs(far['median'])} ({far['n']})" if far else ""
    return [
        f"- Landings gated: {kinds}, of {k['n']}; alone {gated['alone']['changes']} of "
        f"{gated['alone']['n']}; landing gates ran check median {_secs(s['check']['median'])} "
        f"({s['check']['n']}), land_rest median {_secs(s['land_rest']['median'])} "
        f"({s['land_rest']['n']}){far}; saved about {_secs(saved)} (an estimate); ready and "
        f"waiting alone median {_num(w['alone']['median'])} ({w['alone']['n']}), in trains "
        f"median {_num(w['trains']['median'])} ({w['trains']['n']})."
    ]


def _signals_text(signals: dict | None) -> list[str]:
    """The `Landing signals:` line (817 R10): each kind raised at least once, in
    `LANDED_SIGNALS` order, or `no signal recorded`; the running count, a pair joined by `+`; then
    `none`, `unrecorded` and `n`. None for a report from before it was counted."""
    if not signals:
        return []
    raised = [(k, n) for k, n in signals["raised"].items() if n]
    steps = ", ".join(f"{'+'.join(s['kinds'])} {s['cleared']}" for s in signals["clearing"])
    said = (
        f"raised {', '.join(f'{k} {n}' for k, n in raised)}; removed in turn, clearing "
        f"{steps or 'nothing'}"
        if raised
        else "no signal recorded"
    )
    return [
        f"- Landing signals: {said}; none {signals['none']}; unrecorded {signals['unrecorded']}; "
        f"of {signals['n']}."
    ]


def _accepts_text(accepts: dict | None) -> list[str]:
    """The `Acceptance checks:` line (619): their seconds, the untimed ones from before, the
    landing's `checks` step beside them, and the slowest by name; none for a report from
    before."""
    if not accepts:
        return []
    untimed = accepts["untimed"]
    before = f" ({untimed} untimed, from before their seconds were kept)" if untimed else ""
    slowest = ", ".join(
        f"{r['name']} ({r['change']}) {_secs(r['median'])}"
        + (f" over {r['n']}" if r["n"] > 1 else "")
        for r in accepts["slowest"]
    )
    named = f"; slowest {slowest}" if slowest else ""
    return [
        f"- Acceptance checks: {_spread_text(accepts['seconds'])}{before}; the landing's checks "
        f"step {_spread_text(accepts['step'])}{named}."
    ]


def _secs(value) -> str:
    """Seconds as the report prints them, `—` for null."""
    return "—" if value is None else f"{_num(value)}s"


def _group_name(group: str) -> str:
    return "machine unknown" if group == UNKNOWN_MACHINE else f"class {group}"


def _classes_text(pipeline: dict) -> list[str]:
    """The `Machines:` line (372 R13): each class with its facts and changes, then the changes
    on no known class; none for a report from before classes were counted."""
    if "classes" not in pipeline:
        return []

    def changes(k: int) -> str:
        return f"{k} change" + ("" if k == 1 else "s")

    said = [
        f"{_group_name(cls)} ({_num(c['cores'])} cores, {_num(c['mem_gb'])} GB, {c['arch']}), "
        f"{changes(c['changes'])}"
        for cls, c in pipeline["classes"].items()
    ]
    if pipeline.get("unknown"):
        said.append(f"machine unknown, {changes(pipeline['unknown'])}")
    return [f"- Machines: {'; '.join(said)}."] if said else []


def _mix_text(note: dict, said: str) -> str:
    """One mix note (372 R12) as a line: the pooled move, then each class's own move, that the
    mix made it, or, with no class in both windows, that it can't be told, the last two with
    each window's shares."""

    def pct(move: float | None, flat: bool = False) -> str:
        if move is None:
            return "unknown"
        if flat and not round(move * 100):
            return "flat"
        return f"{round(abs(move) * 100)}% {'slower' if move > 0 else 'faster'}"

    head = f"- {said.capitalize()} gates: {pct(note['pooled_move'])} than the last window"
    classes = ", ".join(f"{_group_name(g)} {pct(m, flat=True)}" for g, m in note["classes"].items())
    if note["mix"] is False:
        return f"{head}: {classes}."

    def shares(side: str) -> str:
        return ", ".join(f"{_group_name(g)} {round(s * 100)}%"
                         for g, s in note["shares"][side].items())  # fmt: skip

    both = f"attempts this window {shares('window')}, the last {shares('previous')}."
    if note["mix"] is None:
        return (
            f"{head}; no class ran in both windows, so whether the machine mix made it can't be "
            f"told; {both}"
        )
    return f"{head}, from the machine mix: no class moved as much ({classes}); {both}"


def _machine_text(machine: dict | None) -> list[str]:
    """The pipeline's lines on the waits for the machine (359 R15): how many, over how many
    changes, the seconds by cause and which dominates, then each step's waits."""
    if not machine:
        return []
    waits = sum(s["waits"] for s in machine["steps"].values())
    s = machine["seconds"]
    said = {"slots": "slots dominate", "memory": "memory dominates", "none": "nothing waited"}
    lines = [
        f"- Waits for the machine: {waits} over {machine['changes']} of {machine['n']} factory "
        f"changes ({_num(machine['per_change'])}s per change); slots {_num(s['pool'])}s, memory "
        f"{_num(s['memory'])}s, cause unknown {_num(s['unknown'])}s: "
        f"{said[machine['dominant']]}."
    ]
    for step, figures in machine["steps"].items():
        lines.append(f"  - {step}: {figures['waits']} waits, {_spread_text(figures['seconds'])}.")
        for group, f in (figures.get("by_class") or {}).items():
            lines.append(
                f"    - {_group_name(group)}: {f['waits']} waits, {_spread_text(f['seconds'])}."
            )
    return lines


def _use_text(use: dict | None) -> list[str]:
    """The pipeline's lines on what each kind of step used of the machine (360 R13): over how
    many changes, then a line a step, the cores it used against the share it was given."""
    if not use or not use["steps"]:
        return []
    lines = [f"- Machine use, by step, over {use['changes']} of {use['n']} factory changes:"]
    for step, f in use["steps"].items():
        peak = f"; peak {f['peak_mb']} MB" if f["peak_mb"] is not None else ""
        lines.append(
            f"  - {step}: {f['runs']} runs, {_num(f['cores'])} cores used of {_num(f['share'])} "
            f"given (ratio {_num(f['ratio'])}), {_num(f['slots'])} slots held{peak}"
            f"{_per_run(f)}."
        )
        for group, g in (f.get("by_class") or {}).items():
            lines.append(
                f"    - {_group_name(group)}: {g['runs']} runs, {_num(g['cores'])} cores used of "
                f"{_num(g['share'])} given{_per_run(g)}."
            )
    return lines


def _per_run(f: dict) -> str:
    """A use figure's CPU seconds per run (372 R11), or nothing for one from before it."""
    return f"; {_num(f['cpu_per_run'])} CPU s per run" if f.get("cpu_per_run") is not None else ""


def _pipeline_quality_text(pipeline: dict | None) -> str:
    """Quality's pipeline part: the red-gate rate per build, the round check's misses (321), the
    share of runs at full depth, and the landings with paths no review read, each with its `n`;
    nothing with no factory change, which the escapes' part already says."""
    if pipeline is None or not pipeline["factory"]:
        return ""
    red, depth, unread = pipeline["red_gate"], pipeline["depth"], pipeline["unreviewed"]
    fast = pipeline["round_check"]
    return "\n".join([
        f"- Red gates: {red['red']} of {red['builds']} builds (rate {_num(red['rate'])}).",
        f"- Round-check misses: {fast['missed']} of {fast['changes']} changes "
        f"(rate {_num(fast['rate'])}).",
        f"- Full-depth runs: {depth['full']} of {depth['n']} (share {_num(depth['share'])}); "
        f"light {depth['light']}.",
        f"- Landings with paths no review read: {unread['with_paths']} of {unread['n']} "
        f"({unread['paths']} paths); unknown {unread['unknown']}, none {unread['none']}.",
    ])  # fmt: skip


def _spec_text(spec: dict | None) -> str:
    """Quality's *Specs* paragraph (240 R10): where the window's Tier 2 specs failed, a table by
    model and one by requirement band, each figure a share with its own `n`, and the coverage."""
    if spec is None:
        return ""
    if not spec["n"] and not spec["missing_because"]:
        return "Specs: Not measured: no Tier 2 change closed."
    missing = spec["missing_because"]
    why = ", ".join(f"{k}: {n}" for k, n in missing.items())
    head = (
        f"Specs: {spec['n']} Tier 2 changes, {spec['from_history']} of them from history; "
        f"{sum(missing.values())} missing" + (f" ({why})." if why else ".")
    )
    w = spec["where"]
    where = (
        f"- Where they failed: at the yes {w['at_yes']}, in the build {w['in_build']}, after the "
        f"yes {w['after_yes']}, of {w['n']}."
    )

    def cell(figure: dict) -> str:
        return f"{_num(figure['share'])} ({figure['n']})"

    def table(first: str, groups: dict) -> str:
        return _table(
            [first, "Changes", "Revised", "Drifted", "Median drift", "Untestable", "Escalated",
             "Restarted"],
            [[k, g["n"], cell(g["revised"]), cell(g["drifted"]),
              f"{_num(g['drift_median']['median'])} ({g['drift_median']['n']})",
              cell(g["untestable"]), cell(g["escalated"]), cell(g["restarted"])]
             for k, g in groups.items()],
        )  # fmt: skip

    parts = [head, where]
    if spec["n"]:
        parts += [table("Model", spec["by_model"]), table("Requirements", spec["by_band"])]
    return "\n\n".join(parts)


def _autonomy_text(autonomy: dict | None, metrics: dict | None) -> str:
    """`## Autonomy`: how often the factory changes needed the person, each figure with its `n`
    and `—` where null; then the extra stops by kind (`metrics.extra`)."""
    if autonomy is None:
        return NOT_GIVEN
    a = autonomy
    esc, asked, kept = a["escalations"], a["asked"], a["kept_default"]
    auto, stops, looks = a["auto_landed"], a["spurious_stops"], a["looks"]
    head = (
        f"{a['factory']} factory changes, {a['by_hand']} built by hand; every figure is over the "
        "factory changes."
    )
    lines = [
        f"- Escalations: {esc['total']} in {esc['changes']} of {esc['n']} changes "
        f"({_num(esc['per_change'])} per change).",
        f"- Questions answered: blocking {asked['blocking']}, defaults {asked['default']}, looks "
        f"{asked['look']} ({_num(asked['per_change'])} per change, over {asked['n']}).",
        *_asked_by(asked),
        f"- Defaults kept: {kept['kept']} of {kept['n']} (rate {_num(kept['rate'])}); changed "
        f"{kept['changed']}, confirmed {kept['confirmed']}, settled {kept['settled']}.",
        f"- Auto-landed: {auto['auto']} of {auto['n']} (share {_num(auto['share'])}); by the "
        f"person {auto['person']}, by autopilot {auto['autopilot']}, shipped {auto['shipped']}.",
        f"- Spurious stops: build {stops['build']}, landing {stops['landing']}, in "
        f"{stops['changes']} of {stops['n']} changes ({_num(stops['per_change'])} per change)"
        f"{_stops_by(stops)}{_record_findings_text(a.get('record_findings'))}.",
        f"- Looks: seen {looks['seen']}, checked {looks['checked']}, accepted "
        f"{looks.get('accepted', 0)}, filed {looks.get('filed', 0)}, fixed "
        f"{looks.get('fixed', 0)}, open {looks['open']} (seen share "
        f"{_num(looks['seen_share'])}, over {looks['n']}).",
    ]
    # The approver's settled calls overturned (693 R18): unmeasured, never 0, with no marks.
    if turned := a.get("overturned"):
        lines.append(
            f"- Settled calls overturned: {turned['count']} of {turned['n']} (rate "
            f"{_num(turned.get('rate'))})."
            if turned.get("count") is not None
            else f"- Settled calls overturned: unmeasured ({OVERTURNED_NEEDS})."
        )
    # A report from before 307 has no autopilot figure, and gets no line.
    if over := a.get("autopilot_overturned"):
        lines.append(
            f"- Autopilot's calls overturned: {over['overturned']} of {over['n']} (rate "
            f"{_num(over['rate'])}); stood {over['stood']}, unread {over['unread']}."
        )
    extra = (metrics or {}).get("extra")
    if extra:
        kinds = ", ".join(
            f"{k.replace('_', ' ')} {r['count']} ({r['changes']} changes)"
            for k, r in extra["kinds"].items()
        )
        lines.append(f"- Extra stops by kind, over {extra['recorded']} recorded changes: {kinds}.")
    return head + "\n\n" + "\n".join(lines)


def _asked_by(asked: dict) -> list[str]:
    """The questions' line by role, round and reason (442 R10), as `asked` orders them; none with
    no question, or for a report from before they were split."""
    if not asked.get("questions") or "by_role" not in asked:
        return []

    def listed(counts: dict) -> str:
        return ", ".join(f"{k} {v}" for k, v in counts.items())

    return [
        f"- Questions by role: {listed(asked['by_role'])}; by round: "
        f"{listed(asked['by_round'])}; by reason: {listed(asked['by_reason'])} (over "
        f"{asked['questions']} questions)."
    ]


def _stops_by(stops: dict) -> str:
    """The spurious-stops line's causes and roles, as `by_cause` and `by_role` order them (290 R7),
    then, with a never-run mend in the window, those mends by role and their citations by shape
    (490 R13); empty with no mend, or for a report from before they were counted, and a report
    from before 490 has no never-ran clause."""
    if not stops.get("by_cause") or not stops["build"] + stops["landing"]:
        return ""

    def listed(counts: dict) -> str:
        return ", ".join(f"{k} {v}" for k, v in counts.items())

    text = (
        f"; by cause, a mend with two counted under each: {listed(stops['by_cause'])}; by role: "
        f"{listed(stops.get('by_role') or {})}"
    )
    never = stops.get("never_ran") or {}
    if never.get("mends"):
        shapes = never.get("by_shape") or {}
        text += (
            f"; never ran by role: {listed(never.get('by_role') or {})}; by shape, over "
            f"{sum(shapes.values())} citations: {listed(shapes) or 'none'}"
        )
    return text


def _record_findings_text(found: dict | None) -> str:
    """The spurious-stops line's clause for the reviewers' findings resting on an evidence record
    (642 R9); empty for a report from before they were counted."""
    if not found:
        return ""
    return (
        f"; review findings resting on an evidence record: {found['count']} in "
        f"{found['changes']} of {found['n']} changes"
    )


def _cost_text(cost: dict | None) -> str:
    """`## Cost`: dollars and agent-minutes per landed change by tier, then dollars by tier and
    plugin version at close (or a line when no change recorded one), the waste share with its
    parts, rework by cause (`_rework_text()`), and spend by role and by model, each with its
    `n`."""
    if cost is None:
        return NOT_GIVEN
    tiers = (
        _table(
            [
                "Tier",
                "Changes",
                "Median dollars",
                "Total dollars",
                "Median agent minutes",
                "Total agent minutes",
            ],
            [
                [
                    t,
                    r["n"],
                    r["usd"]["median"],
                    r["usd"]["total"],
                    r["minutes"]["median"],
                    r["minutes"]["total"],
                ]
                for t, r in sorted(cost["per_change"].items())
            ],
        )  # fmt: skip
        if cost["per_change"]
        else "No landed change reported dollars."
    )
    versions = cost.get("per_version") or {}  # a report from before 342 has none
    recorded = any(v != "unrecorded" for vs in versions.values() for v in vs)
    by_version = (
        ""
        if not cost["per_change"]
        else "By plugin version at close:\n\n" + _table(
            ["Tier", "Plugin at close", "Changes", "Median dollars", "Total dollars"],
            [[t, v, r["n"], r["usd"]["median"], r["usd"]["total"]]
             for t, vs in sorted(versions.items()) for v, r in vs.items()],
        )
        if recorded
        else "No landed change with dollars recorded its plugin version at close."
    )  # fmt: skip
    w = cost["waste"]
    parts = ", ".join(f"{p} ${r['usd']} ({r['runs']} runs)" for p, r in w["parts"].items()
                      if r["runs"])  # fmt: skip
    waste = (
        f"Waste share: {_num(w['share'])} of the dollars (${w['usd']} of ${w['of_usd']}), "
        f"{_num(w['minutes_share'])} of the minutes, over {w['n']} changes"
        + (f"; by part: {parts}." if parts else ".")
    )

    def split(name: str, rows: dict) -> str:
        if not rows:
            return f"By {name}: no runs recorded."
        return f"By {name}:\n\n" + _table(
            [name.capitalize(), "Runs", "Dollars", "Minutes", "Changes"],
            [[k, r["runs"], r["usd"], r["minutes"], r["changes"]] for k, r in rows.items()],
        )

    return "\n\n".join(p for p in [tiers, by_version, waste,
                                    _rework_text(w.get("rework_causes")),
                                    split("role", cost["by_role"]),
                                    split("model", cost["by_model"])] if p)  # fmt: skip


def _rework_text(block: dict | None) -> str:
    """The *Rework by cause* line (344 R9): each cause's dollars (to four places), rounds and
    runs, highest dollars first, `other` and `unattributed` last, then the block's `n`."""
    if not block:
        return "Rework by cause: not given."
    if not block["causes"]:
        return f"Rework by cause: no rework runs; n {block['n']}."
    last = ("other", "unattributed")
    rank = {c: last.index(c) + 1 if c in last else 0 for c in block["causes"]}
    ranked = sorted(block["causes"].items(), key=lambda kv: (rank[kv[0]], -kv[1]["usd"]))
    said = ", ".join(f"{c} ${round(r['usd'], 4)} ({r['rounds']} rounds, {r['runs']} runs)"
                     for c, r in ranked)  # fmt: skip
    return f"Rework by cause: {said}; n {block['n']}."


WORKAROUND_NAMES = {
    "outside": "Commits outside the loop",
    "hand_record": "Records edited by hand",
    "restored": "Register entries restored",
}


RULE_NAMES = {
    "review_bullets": "Review bullets",
    "host_rules": "Host rules",
    "required_fields": "Required fields",
}


def _subtraction_text(block: dict) -> list[str]:
    """What could go (430 R10): the repeat patches and the rework chains, each count beside its
    `n` with its rows, and the rules at each end of the window as a table."""
    r, c = block["repeats"], block["chains"]
    repeats = "".join(
        f"\n- {_code(x['path'])}: {', '.join(x['changes'])}, over {x['days']} days"
        for x in r["rows"]
    )
    chains = "".join(f"\n- {' → '.join(run)}" for run in c["rows"])
    named = lambda items: indicators.cell(", ".join(items)) or "none"  # noqa: E731
    return [
        f"Repeat patches, a path {REPEAT_LEAST} or more changes touched within {REPEAT_DAYS} "
        f"days: {_num(r['count'])} of {r['n']}.{repeats}",
        f"Rework chains of two links or more: {_num(c['count'])} of {c['n']}.{chains}",
        "The rules at each end of the window:\n\n" + _table(
            ["Rules", "At start", "At end", "Added", "Removed"],
            [[RULE_NAMES.get(x["kind"], x["kind"]), x["at_start"], x["at_end"],
              named(x["added"]), named(x["removed"])] for x in block["rules"]],
        ),
    ]  # fmt: skip


def _simplicity_text(
    workarounds: dict | None, shown: dict | None, subtraction: dict | None = None
) -> str:
    """`## Simplicity`: the workarounds, each count with its `n` and its rows, and the factory's
    overrides; then what could go (`subtraction`, `_subtraction_text()`); then, in the plugin's
    own repo alone (`shown`), its share used, retire candidates, footprint and growth. A host's is
    never the plugin's."""
    if workarounds is None:
        return NOT_GIVEN
    parts = []
    for kind, said in WORKAROUND_NAMES.items():
        block = workarounds[kind]
        rows = "".join(
            f"\n- {r['id'] + ' at ' if 'id' in r else ''}{_code(r['sha'])} {r['subject']}"
            for r in block["rows"]
        )
        parts.append(f"{said}: {_num(block['count'])} of {block['n']}.{rows}")
    o = workarounds["overrides"]
    causes = ", ".join(f"{c} {k}" for c, k in o["ejections"]["by_cause"].items())
    parts.append(
        f"Overrides, over {o['ejections']['n']} factory changes: ejections "
        f"{_num(o['ejections']['count'])}{f' ({causes})' if causes else ''}, stops "
        f"{_num(o['stops']['count'])}, fixes asked at landing {_num(o['fixes']['count'])}."
    )
    if subtraction:
        parts += _subtraction_text(subtraction)
    if shown:
        share = shown["share"]
        keys = [i for i in shown["items"] if i["kind"] == "key"]
        every = sum(1 for i in keys if i.get("read_on") == "every run")
        branch = sum(1 for i in keys if i.get("read_on") == "branch")
        parts.append(
            f"The plugin's surface used: {_num(share['overall'])} (skills {_num(share['skills'])}, "
            f"commands {_num(share['commands'])}, keys {_num(share['keys'])}); keys read on every "
            f"run {every}, only on a branch {branch}."
        )
        retire = shown["retire"]
        named = ", ".join(f"{i['kind']} {i['name']}" for i in retire["items"]) or "none"
        parts.append(
            f"Retire candidates, unused in {retire['after']} measured windows ({retire['windows']} "
            f"read): {named}."
        )
        foot = shown["footprint"]
        parts.append(
            f"Setup's footprint: {foot['created']} paths created, {foot['keys']} keys set, "
            f"{foot['lines']} lines."
            if foot
            else f"Setup's footprint: not read ({shown['why'].get('footprint')})."
        )
        growth = shown["growth"]
        if growth:
            parts.append("The surface's growth by release:\n\n" + _table(
                ["Tag", *(k.replace("_", " ").capitalize() for k in GROWTH_COUNTS)],
                [[g["tag"], *(g[k] for k in GROWTH_COUNTS)] for g in growth],
            ))  # fmt: skip
        else:
            why = shown["why"].get("growth") or "no release in the window"
            parts.append(f"The surface's growth by release: {why}.")
    return "\n\n".join(parts)


def _said(value, why: str | None):
    """A report cell: `value`, or `unmeasured: <why>` where it is null for a reason (590 R18)."""
    return f"unmeasured: {why}" if value is None and why else value


def _register_text(register: dict) -> str:
    """The window's sentence on the register, where any of the window had it on GitHub issues
    (`register_view()`'s, 590 R1, R7, R18): what it filed and retired, from where it was each
    day, the day it moved, or `unmeasured: <why>`. Nothing for a register kept in a file."""
    if not any(s["backend"] == "issues" for s in register.get("spans") or []):
        return ""
    moved = register.get("switched")
    where = (
        f" It moved to GitHub issues on {moved}; each part of the window is read from where the "
        "register was then."
        if moved
        else ""
    )
    if register.get("filed") is None:
        why = next(iter((register.get("unmeasured") or {}).values()), "")
        said = f"The register was on GitHub issues, which couldn't be read: unmeasured: {why}."
        return f" {said}{where}"
    filed = ", ".join(f"{kind} {n}" for kind, n in sorted(register["filed"].items())) or "none"
    retired = sum(sum(by.values()) for by in (register.get("retired") or {}).values())
    return f" The register filed {filed} and retired {retired}, read from GitHub issues.{where}"


def render_report(
    template: str,
    figures: dict,
    *,
    indicators: list[dict] | None = None,
    insights: list[dict] | None = None,
    experience: str | None = None,
    tests: dict | None = None,
    failures: dict | None = None,
    questions: list[dict] | None = None,
) -> str:
    """The report: `template` with each `{{key}}` replaced by its view as a table, or by
    "not measured" where close measured none of the window's changes. `figures` is
    `report_figures()`'s dict (189 R10): it must hold `process`, and any other key it lacks reads
    as None. Its `spend` is `_spend()`'s block, "not counted" without it. `value` is
    `value_band()`'s, its sentences after the window's paragraph; nothing is added without it.
    `metrics` is `metrics_summary()`'s, whose coverage line says "not given" without it, as
    `cost`'s (`_cost()`) two do. The coverage lines follow the window's sentence, in `{{window}}`.
    `indicators` is `_indicator_rows()`'s, and with none `{{indicators}}` says no indicators are
    set. `by_way` is `by_way()`'s, its table ending `{{window}}`; nothing is added without it.
    `insights` is `insight_answers()`'s, and with none `{{insights}}` says they weren't answered.
    `experience` is the person's rating answer (`_draft_experience()`'s), rendered into
    `{{experience}}` against `figures["experience_last"]` (`_experience_text()`); with none it
    says no rating was given. `hosts` is `hosts_figures()`'s, rendered into `{{hosts}}`
    (`_hosts_text()`), one line outside the plugin's own repo. `tests` is `_kept_tests()`'s,
    rendered into `{{tests}}` against `figures["tests_last"]` (`_tests_text()`, 674 R7), and
    `failures`, `_report_failures()`'s, after it (`_failures_text()`, 811 R12), nothing with none.
    `questions` is `_questions()`'s, rendered into `{{questions}}` (`_questions_text()`, 813 R3),
    nothing with none; a template without the placeholder renders as before.

    A template with `{{scorecard}}` (184) gets the scorecard there instead (`_scorecard_text()`,
    `scorecard` being `scorecard()`'s), `{{window}}` is the window's sentence alone, and each
    pillar's section is built from the same parts the old placeholders get: `{{speed}}` (cycle,
    throughput, time, capacity, the by-way table and the pipeline's landing), `{{quality}}`
    (escapes, rework, the pipeline's red gates), `{{autonomy}}`, `{{cost}}` and `{{simplicity}}`
    (`surface` only in the plugin's own repo). One without it renders as before, so each figure
    appears once either way."""
    process = figures["process"]
    spend, value, metrics, cost = (figures.get(k) for k in ("spend", "value", "metrics", "cost"))
    ways, autonomy, pipeline = (figures.get(k) for k in ("by_way", "autonomy", "pipeline"))
    workarounds, surface, card = (figures.get(k) for k in ("workarounds", "surface", "scorecard"))
    w = process["window"]
    register = figures.get("register") or {}
    unread = register.get("unmeasured") or {}
    unmeasured = f"Not measured: none of the {w['closed']} changes closed has its numbers."
    tiers = ", ".join(f"tier {t}: {n}" for t, n in w["tiers"].items()) or "none"
    values = {
        "since": w["since"] or "the start of history",
        "today": w["today"],
        "window": (
            f"From {w['since'] or 'the start of history'} to {w['today']}: {w['closed']} changes "
            f"closed ({tiers}), {w['dropped']} dropped. {w['measured']} of them were measured, and "
            f"the timed views rest on those alone; {w['unmeasured']} weren't."
            + (DROPS_UNCOUNTED if DROPS_UNMEASURED in (figures.get("unmeasured") or []) else "")
            + _register_text(register)
        ),
        "throughput": _table(
            ["Week of", "Tiers", "Ways", "Classes", "Closed"],
            [[r["week"], *(", ".join(f"{k}: {n}" for k, n in (r.get(part) or {}).items() if n)
                           for part in ("tiers", "ways", "classes")), r["total"]]
             for r in process["throughput"]],
        ),  # fmt: skip
        "rework": _table(
            ["Declared links", "Changes reworked", "Links per closed change", "Questions"],
            [[process["rework"][k] for k in ("links", "reworked", "per_change", "questions")]],
        ) + _rework_splits_text(process["rework"]),
        "escapes": _table(
            ["Reported", "Fixed", "Median days to fix", "Rate by report date",
             "Previous rate by report date", "Trend"],
            [[_said(process["escapes"][k], unread.get("bugs.reported") if k == "reported" else None)
              for k in ("reported", "fixed", "days_to_fix", "rate", "previous", "trend")]],
        ) + _readings_text((figures.get("bugs") or {}).get("rate") or {})
        + _sources_text(process.get("review_sources") or {},
                          process.get("landing_catches"), w)
        + _by_hand_text(process.get("by_hand"), figures.get("bugs"))
        + _approval_text(figures.get("bugs"))
        + _panel_text(figures.get("bugs"))
        + _unknown_fixes_text(figures.get("bugs")),  # fmt: skip

        "cycle": unmeasured, "time": unmeasured, "capacity": unmeasured,
        "spend": _spend_text(spend, w["closed"]),
        "indicators": _indicators_text(indicators),
        "insights": _insights_text(insights),
        "experience": _experience_text(experience, figures.get("experience_last")),
        "hosts": _hosts_text(figures.get("hosts")),
        "questions": _questions_text(questions),
        "tests": "\n\n".join(
            p
            for p in (_tests_text(tests, figures.get("tests_last")), _failures_text(failures))
            if p
        ),
    }  # fmt: skip
    scored = "{{scorecard}}" in template
    if not scored:
        values["window"] += _coverage_lines(process, spend, metrics, cost, figures.get("harness"))
        if value:
            values["window"] += "\n\n" + _value_text(value)
        if ways:
            values["window"] += "\n\n" + _by_way_text(ways)
    if process["cycle"]:
        values["cycle"] = _table(
            ["Tier", "Changes", "Median elapsed", "Longest", "Median agent", "Median days open"],
            [[t, r["n"], _hm(r["elapsed"]), _hm(r["max"]), _hm(r["agent"]), r["days_open"]]
             for t, r in process["cycle"].items()],
        )  # fmt: skip
        if process["lead"]["measured"]:
            values["cycle"] += "\n\n" + _lead_text(process["lead"])
        t = process["time"]
        values["time"] = _table(
            ["Tier", *(f"Median {k}" for k in CLOCKS)],
            [[tier, *(_hm(r[k]) for k in CLOCKS)] for tier, r in t["tiers"].items()],
        ) + (
            f"\n\nOver the window: agent {_hm(t['sums']['agent'])}, the person's response "
            f"{_hm(t['sums']['response'])}, away {_hm(t['sums']['away'])}, blocked "
            f"{_hm(t['sums']['blocked'])}. Agent share of agent, response and away: "
            f"{t['agent_share']}."
        )
        wip = process["wip"]
        values["capacity"] = (
            f"Changes open at once: median {wip['median']}, most {wip['max']}, over "
            f"{wip['spans']} changes.\n\n"
            + _table(
                ["Open at once", "Changes", "Median elapsed", "Median agent", "Median response"],
                [
                    [k, r["n"], _hm(r["elapsed"]), _hm(r["agent"]), _hm(r["response"])]
                    for k, r in process["capacity"].items()
                ],
            )  # fmt: skip
        )
    if not process["cycle"] and process["lead"]["measured"]:
        values["cycle"] = _lead_text(process["lead"])
    if scored:
        speed = [
            values["cycle"], "Throughput by week:\n\n" + values["throughput"],
            "Where the time went:\n\n" + values["time"],
            "Work in progress and capacity:\n\n" + values["capacity"],
            _by_way_text(ways) if ways else "",
            _pipeline_speed_text(pipeline, w), _pull_text(figures.get("pull_requests")),
        ]  # fmt: skip
        quality = [
            "Escapes:\n\n" + values["escapes"], "Rework:\n\n" + values["rework"],
            _pipeline_quality_text(pipeline), _spec_text(figures.get("spec")),
        ]  # fmt: skip
        values.update(
            scorecard=_scorecard_text(
                card,
                value,
                process,
                spend,
                metrics,
                cost,
                figures.get("harness"),
                figures.get("unmeasured"),
            ),
            speed="\n\n".join(p for p in speed if p),
            quality="\n\n".join(p for p in quality if p),
            autonomy=_autonomy_text(autonomy, metrics),
            cost=_cost_text(cost),
            simplicity=_simplicity_text(workarounds, surface, figures.get("subtraction")),
        )
    for key, value in values.items():
        template = template.replace("{{" + key + "}}", value)
    return template


NOT_ANSWERED = "Not answered: this report was written without the retrospective's insights."


def _insights_text(answers: list[dict] | None) -> str:
    """`## Insights` (189 R7): each answer as `### <title>: <headline>`, its question in italics,
    then its Evidence, Recommendation and Disposition as bullets; `NOT_ANSWERED` with none, never
    an empty section."""
    if not answers:
        return NOT_ANSWERED
    parts = []
    for a in answers:
        question = " ".join(a["question"].split())
        bullets = "\n".join(
            f"- {field}: {' '.join(a[field.lower()].split())}" for field in INSIGHT_FIELDS[1:]
        )
        parts.append(f"### {a['title']}: {' '.join(a['headline'].split())}\n\n*{question}*\n\n"
                     + bullets)  # fmt: skip
    return "\n\n".join(parts)


# ---------------------------------------------------------------- the experience (190)

# The Experience table's header line, which the next retrospective reads back (`_last_rows()`).
EXPERIENCE_HEAD = ("Figure", "Value", "Last retrospective", "Trend")
EXPERIENCE_FIGURE = "How working with the process felt (1 to 4)"
EXPERIENCE_LABELS = {4: "smooth", 3: "fine", 2: "rough", 1: "in the way"}
LINE_PREFIX = "Their line: "
NO_LINE = "No line given."
NOT_RATED = "Not rated: the person gave no rating at this retrospective's question."
RATING_RE = re.compile(r"([1-4])(?!\d)(.*)", re.S)


def experience_answer(text: str) -> tuple[int | None, str | None]:
    """The rating and the line in the person's answer (190 R4): a leading 1 to 4, not followed by
    another digit, is the rating, and the rest, its leading spaces and `—-:,.` stripped, the line,
    none when it is only that rating's option label; anything else is no rating and all of it the
    line. Empty is neither. Pure."""
    text = (text or "").strip()
    if not text:
        return None, None
    m = RATING_RE.match(text)
    if not m:
        return None, text
    rating = int(m.group(1))
    rest = m.group(2).lstrip(" \t—-:,.").strip()
    if not rest or rest.casefold() == EXPERIENCE_LABELS[rating]:
        return rating, None
    return rating, rest


def _experience_trend(rating: int | None, last: int | None) -> str:
    """`up`, `down` or `flat` from the rating against the last retrospective's, `unknown` without
    both. No minimum count, unlike `_trend()`: it is one person's single answer (190 R9)."""
    if rating is None or last is None:
        return "unknown"
    return "up" if rating > last else "down" if rating < last else "flat"


def _experience_text(answer: str | None, last: dict | None) -> str:
    """`## Experience` (190 R5, R6): the one-row table under `EXPERIENCE_HEAD`, the rating against
    `last` (`_last_rows()`'s `experience`), then the line, outside the table so a `|` in it can't
    break the read-back, its whitespace collapsed; `NO_LINE` with none, and `NOT_RATED` with no
    answer, never an empty section."""
    rating, line = experience_answer(answer) if answer is not None else (None, None)
    before = (last or {}).get("rating")
    table = _table(list(EXPERIENCE_HEAD), [
        [EXPERIENCE_FIGURE, _num(rating), _num(before), _experience_trend(rating, before)],
    ])  # fmt: skip
    if rating is None and line is None:
        return f"{table}\n\n{NOT_RATED}"
    said = LINE_PREFIX + " ".join(line.split()) if line else NO_LINE
    return f"{table}\n\n{said}"


def _draft_experience(home: Path, day: date) -> tuple[str | None, list[str]]:
    """The answer in `day`'s experience draft, its first `Answer:` line's text; None, with no
    problem, when there is no draft, and a problem when it has no such line (190 R7)."""
    rel = experience_rel(day)
    path = home / rel
    if not path.is_file():
        return None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("Answer:"):
            return line.removeprefix("Answer:").strip(), []
    return None, [f"experience: {rel} has no Answer: line"]


def _last_experience(text: str, day: str | None) -> dict | None:
    """The rating and line a report's `## Experience` shows, with the report's `day`; None for a
    report without the table. A rating cell that isn't a whole 1 to 4, as a hand edit may leave,
    reads as no rating (nit 2026-11-20-33)."""
    got = indicators.report_rows(text, EXPERIENCE_HEAD, (0,), 1)
    if (EXPERIENCE_FIGURE,) not in got:
        return None
    rating = got[(EXPERIENCE_FIGURE,)]
    section = text.split("\n## Experience\n", 1)[-1].split("\n## ", 1)[0]
    line = next(
        (ln.removeprefix(LINE_PREFIX).strip() for ln in section.splitlines()
         if ln.startswith(LINE_PREFIX)), None,
    )  # fmt: skip
    rating = int(rating) if rating in EXPERIENCE_LABELS else None
    return {"date": day, "rating": rating, "line": line or None}


# ---------------------------------------------------------------- the scorecard (184)

# The pillar table's header line, which the next retrospective reads back (`_last_rows()`).
SCORECARD_HEAD = (
    "Pillar", "Role", "Figure", "Unit", "Value", "n", "Last retrospective", "Trend", "Note",
)  # fmt: skip
# The table's key columns, Pillar and Figure, and its Value and n columns.
SCORECARD_KEYS = (0, 2)
SCORECARD_VALUE, SCORECARD_N = 4, 5
# The ways a by-way row names, as the figure says them; `unknown` has no row.
CARD_WAYS = {"factory": "factory", "manual": "by hand"}
GREYED_NOTE = "a hint: under half the changes"
NONE_NOTE = "none in the window"
# The escape rates' dating (815): the rows counted by report date say so, with how many came from
# changes closed earlier; the row by closing window, which the next retrospective reads back by
# name, gives what the window before has come to since it ended, when that differs.
REPORT_DATED = "by report date"
OLDER_NOTE = "from changes closed earlier"
CLOSING_FIGURE = "Escape rate, by closing window"
SINCE_NOTE = "the window before has come to {rate} since"


def _row_note(value, block: dict | None) -> str:
    """A row's Note: with no value, the source `block`'s most counted `missing_because` reason
    (`none in the window` without one); and the hint mark when the block is greyed."""
    notes = []
    if value is None:
        why = sorted(((block or {}).get("missing_because") or {}).items(),
                     key=lambda kv: (-kv[1], kv[0]))  # fmt: skip
        notes.append(sdlc.metrics._word_text(str(why[0][0])) if why and why[0][0] else NONE_NOTE)
    if ((block or {}).get("coverage") or {}).get("greyed"):
        notes.append(GREYED_NOTE)
    return "; ".join(notes)


def _trend(value, n: int, last: tuple | None) -> str:
    """`up`, `down` or `flat` from `value` against the last retrospective's, `unknown` without
    both, or when either side rests on fewer than `RATE_MIN_CHANGES`."""
    if value is None or not last or last[0] is None or last[1] is None:
        return "unknown"
    if min(n, last[1]) < RATE_MIN_CHANGES:
        return "unknown"
    # The value as the table writes it and the next retrospective reads it (nit 2026-11-19-65).
    shown = indicators._parsed(_num(value))
    if shown is None:
        return "unknown"
    return "up" if shown > last[0] else "down" if shown < last[0] else "flat"


def _minutes(value) -> float | None:
    """A median in minutes as the table writes it: to one decimal place, so a short response isn't
    flattened to a whole minute (nit 2026-11-19-66), and it reads back the same."""
    return None if value is None else round(value, 1)


def scorecard(
    process: dict, autonomy: dict, ways: dict, cost: dict, workarounds: dict,
    surface: dict | None, last: dict[tuple, tuple],
) -> dict:  # fmt: skip
    """The scorecard's pillar table (184 R3): each pillar's headline and guardrail figures, every
    one from a block `retro` already computes, one row a way or tier present where the block
    gives it only that way, with its unit, value, `n`, the last retrospective's value (`last`, by
    `(pillar, figure)`: `(value, n)` from its report), the trend and a note. The surface's share
    only with `surface`, which only the plugin's own repo passes. The escape rate's last and trend
    are `process.escapes`' own, and the rate by closing window's its `by_close` `previous_at_end`
    (815); the rates by report date note so. Pure."""
    rows: list[dict] = []

    def add(pillar, role, figure, unit, value, n, block=None, own_last=None, dated=None) -> None:
        mine = last.get((pillar, figure))
        note = "; ".join(x for x in (dated, _row_note(value, block)) if x)
        rows.append({
            "pillar": pillar, "role": role, "figure": figure, "unit": unit, "value": value,
            "n": n, "last": mine[0] if mine else None, "trend": _trend(value, n, mine),
            "note": note,
            **(own_last or {}),
        })  # fmt: skip

    def by_report(got: dict) -> str:
        """An escape rate's dating, with how many of its escapes came from older changes."""
        n = got.get("escapes") or 0
        return f"{REPORT_DATED}; {got.get('older') or 0} of {n} {OLDER_NOTE}" if n else REPORT_DATED

    w = process["window"]
    lead = process["lead"]
    for way, said in CARD_WAYS.items():
        got = (lead.get("ways") or {}).get(way) or {"n": 0, "median": None}
        # No change of the way: the escape rate's reason, not the coverage's (seed 2026-11-20-24).
        block = lead if ways["changes"][way] else {**lead, "missing_because": _no_way(way)}
        add("Speed", "headline", f"Median lead time, {said}", "minutes",
            _minutes(got["median"]), got["n"], block)  # fmt: skip
    add("Speed", "guardrail", "Rework links per closed change", "per change",
        process["rework"]["per_change"], w["closed"])  # fmt: skip
    esc = process["escapes"]
    add("Quality", "headline", "Escape rate", "per change", esc["rate"], w["closed"], esc,
        {"last": esc["previous"], "trend": esc["trend"]}, by_report(esc))  # fmt: skip
    closing = esc.get("by_close") or {}
    now = closing.get("window") or {"rate": None, "changes": 0}
    then, since = closing.get("previous_at_end"), closing.get("previous")
    add("Quality", "headline", CLOSING_FIGURE, "per change", now["rate"], now["changes"], None,
        {"last": then["rate"] if then else None,
         "trend": _trend(now["rate"], now["changes"], then and (then["rate"], then["changes"]))},
        SINCE_NOTE.format(rate=since["rate"]) if since and then and since != then else None,
    )  # fmt: skip
    tiers = list(w["tiers"])
    for tier in tiers or [None]:
        said = f"Median response, tier {tier}" if tier else "Median response"
        timed = ((process.get("time") or {}).get("tiers") or {}).get(tier) or {}
        n = ((process.get("cycle") or {}).get(tier) or {}).get("n", 0)
        reach = (process.get("response") or {}).get(tier)
        add("Autonomy", "headline", said, "minutes", _minutes(timed.get("response")), n, reach)
    asked = autonomy["asked"]
    add("Autonomy", "headline", "Questions answered per factory change", "per change",
        asked["per_change"], asked["n"], asked)  # fmt: skip
    for way, said in CARD_WAYS.items():
        got = ways["escapes"][way]
        add("Autonomy", "guardrail", f"Escape rate, {said}", "per change", got["rate"],
            got["changes"], got, dated=by_report(got))  # fmt: skip
    for tier in tiers or [None]:
        said = "Median dollars per landed change" + (f", tier {tier}" if tier else "")
        got = cost["per_change"].get(tier) or {"n": 0, "usd": {"median": None}}
        add("Cost", "headline", said, "USD", got["usd"]["median"], got["n"], cost)
    if surface is not None:
        measured = sum(1 for r in surface["items"] if r["state"] in ("used", "unused"))
        add("Simplicity", "headline", "Share of the surface used", "share",
            surface["share"]["overall"], measured, surface)  # fmt: skip
    for kind, said, unit in (
        ("outside", "Commits outside the loop", "commits"),
        ("hand_record", "Records edited by hand", "commits"),
        ("restored", "Register entries restored", "entries"),
    ):
        got = workarounds[kind]
        add("Simplicity", "headline", said, unit, got["count"], got["n"], got)
    return {"rows": rows, "since": w["since"]}


def _memoised(fn):
    """`fn` run under `sdlc.git_memo()` (429 R11), so one call reads each record once: worn by
    `retro()`, `retro_report()`, `retro_insights()` and `tune()` alone. `sdlc.git_memo` is read as
    the call starts, so a test's stand-in reaches it."""

    @functools.wraps(fn)
    def call(*args, **kwargs):
        global _HISTORY
        outer = _HISTORY is None
        if outer:
            _HISTORY = {}
        try:
            with sdlc.git_memo():
                return fn(*args, **kwargs)
        finally:
            if outer:
                _HISTORY = None

    return call


def report_figures(home: Path, cfg: dict, today: date, *, surface: bool) -> dict:
    """The figures the report shows, and `retro()` gives, worked out once for the window since the
    last retrospective, so the two never disagree: each closed change's start (`bases`), its rows
    and paths, `days_open` and `release`; the dropped changes; the rework, the bugs, the Value band
    (before the process views, so each change's `work` is set when the weeks are counted by it),
    the process views, the metrics, the cost (`_cost()`'s one call, `_landed` popped into
    `by_way()`), the figures by way, autonomy, the pipeline, the workarounds and the spend; with
    `surface`, the plugin's surface (a host's report leaves it out); and the `scorecard()`, its
    surface row only in the plugin's own repo; and the last retrospective's rating
    (`experience_last`, 190 R9) and test figures (`tests_last`, 674 R7), from the same read of its
    report. Each closed change keeps
    its `problems`, which `retro()` pops; `problems` here are what the passes found. Read-only."""
    trunk = cfg["git"]["base"]
    since = sdlc.last_retrospective(home, trunk)
    start = sdlc.window_start(since)
    changes = sdlc.closed_changes(home, start, trunk)
    fixed_bugs(home, changes)
    bases: dict[str, str | None] = {}
    rows: dict[str, list] = {}
    paths: dict[str, list[str]] = {}
    for rec in changes:
        # A change ships as one commit or several, and its size is all of them: its branch from
        # where it started. Without that start, the last commit still says what it touched.
        bases[rec["name"]], rows[rec["name"]] = _change_rows(home, rec)
        paths[rec["name"]] = [path for path, _, _ in rows[rec["name"]]]
        rec["days_open"] = sdlc._days_between(rec["created"], rec["close_date"])
    dropped = sdlc.dropped_changes(home, start, trunk)
    # And those dropped through a pull request, which no commit records (590 R14).
    if issued := _issue_dropped(home, cfg, since):
        dropped = sorted([*dropped, *issued], key=lambda d: _when_of(d["drop_at"]) or _NEVER)
    autonomy, unread = _autonomy(home, changes)
    spec = spec_view(home, changes)
    previous = _previous_window(home, trunk, since)
    diffs = _diffs(home, changes, bases)
    rework, questions, unnamed = _rework(
        home, trunk, changes, bases, diffs, _issue_dropped(home, cfg, since, every=True)
    )
    counts = _pipeline_memo(home)
    bugs = bugs_retro(home, cfg, since, changes, today, counts)
    cost = _cost(home, changes, dropped)
    pipeline = _pipeline(home, changes, previous, counts)
    # The passes above read each change's records, once under `retro()`'s memo (429); what
    # follows reads tags, kept since 438, and the working tree, which `sdlc._git()` never keeps,
    # a change's `release` first.
    for rec in changes:
        rec["release"] = _release_of(home, cfg, rec["sha"], rec)
    value = value_band(home, cfg, since, changes, bases, paths)
    workarounds, unknown = _workarounds(home, cfg, since, changes, dropped, bases)
    subtraction = _subtraction(home, cfg, since, changes, rows, rework)
    every = sdlc.closed_changes(home, None, trunk)
    fixed_bugs(home, every)
    splits = rework_splits(changes, rework, every, today)
    process = process_views(
        changes, dropped, rework, questions, bugs, since, today, previous, splits
    )
    ways = by_way(changes, process["lead"], cost.pop("_landed"), bugs, since, today)
    shown = _surface(home, cfg, changes, since) if surface else None
    last = _last_rows(home, since)
    harness, harness_problems = harness_figures(home)
    card = scorecard(
        process, autonomy, ways, cost, workarounds, shown if sdlc._own_repo(home) else None,
        last["scorecard"],
    )  # fmt: skip
    return {
        "since": since, "changes": changes, "dropped": dropped, "bases": bases, "rows": rows,
        "unmeasured": _unmeasured(
            cfg, _register_history(home, cfg, since)["drops_why"],
            not autonomy["overturned"]["unmeasured"],
        ),
        "paths": paths, "diffs": diffs, "rework": rework, "questions": questions, "bugs": bugs,
        "previous": previous, "value": value, "process": process,
        "metrics": metrics_summary(changes, cfg["metrics"]["stop_allowance"]),
        "cost": cost, "by_way": ways, "autonomy": autonomy, "spec": spec,
        "pull_requests": pull_requests(changes),
        "pipeline": pipeline, "workarounds": workarounds, "subtraction": subtraction,
        "spend": _spend(home, cfg, changes, diffs), "surface": shown, "scorecard": card,
        "experience_last": last["experience"], "tests_last": last["tests"],
        "hosts": hosts_figures(home, since),
        "harness": harness,
        "register": register_view(home, cfg, since, today),
        "problems": [*unread, *unnamed, *unknown, *harness_problems],
    }  # fmt: skip


@_memoised
def retro_report(
    home: Path, cfg: dict, today: date, insights: list[dict] | None = None,
    experience: str | None = None,
) -> str:  # fmt: skip
    """The report for the window since the last retrospective: `report_figures()`, without the
    product pass, the rest of the architecture or the prose, and the plugin's surface only in its
    own repo; and the host's `retro.indicators`, run through `_evidence()` as the architecture pass
    runs them, the only host command it runs. `insights` are the answers `{{insights}}` renders
    (`insight_answers()`'s), and `experience` the rating answer `{{experience}}` renders. The test
    times are the reading `retro` kept for `today` (`_kept_tests()`), never `retro.test_times`
    run again (674 R9), and the failures are rebuilt from the cases it kept for `today`
    (`_report_failures()`, 811 R12), on the one reading of the records the saved questions are
    answered on too, with those cases, as `retro()`'s JSON run read it that day (813 R9)."""
    f = report_figures(home, cfg, today, surface=sdlc._own_repo(home))
    template = sdlc.template_path(home, "retro.md")[0].read_text(encoding="utf-8")
    host = _indicator_rows(home, f["since"], _evidence(home, cfg["retro"]["indicators"]))
    cases = _report_cases(home, cfg, today)
    asked, _ = _saved_questions(home, cfg)
    reading = _records_for(home, cfg, cases, cases is not None, asked)
    try:
        failures = _report_failures(home, cfg, today, reading)
        window = [c["name"] for c in f["changes"]]
        questions = _questions(reading, asked, window, f["since"], today)
    finally:
        if reading is not None:
            reading.close()
    return render_report(
        template, f, indicators=host, insights=insights, experience=experience,
        tests=_kept_tests(home, cfg, today), failures=failures, questions=questions,
    )  # fmt: skip


# ---------------------------------------------------------------- the surface: what is used

# An item unused in this many measured windows running, the current one first, is a retire
# candidate. A constant, not a key: a key to say how many windows would grow the surface it counts.
RETIRE_AFTER = 3

# Whether a skill's run reaches a `Close` commit's trailers, for each skill that `metrics.py`'s
# `SKILL_STAGE` doesn't name or names wrongly: only a change's sessions are measured
# (`metrics.read_events()`). `outside`: run from the main checkout outside any change, or recorded
# on no `Close` commit (a drop's is a `Drop`), so neither it nor its calls are ever counted.
# `supervised`: the factory's supervisor, in the main checkout, keeps for a change only the typed
# command naming it (`metrics._supervised()`), so its run is counted and its calls never are.
# Every other skill is `inside`: its run and its calls are the change's. A side file a skill runs
# somewhere else of its own is keyed `plugin:skill/<file>.md` (345): `/sdlc:intent`'s batch never
# enters a worktree, so no change keeps its session, though the intent's own run is recorded.
SKILL_RUNS = {
    "sdlc:bug": "outside",
    "sdlc:dashboard": "outside",
    "sdlc:drop": "outside",
    "sdlc:health": "outside",
    "sdlc:idea": "outside",
    "sdlc:intent/batch.md": "outside",
    "sdlc:publish": "outside",
    "sdlc:release": "outside",
    "sdlc:retro": "outside",
    "sdlc:review-pr": "outside",
    "sdlc:setup": "outside",
    "sdlc:status": "outside",
    "sdlc:survey": "outside",
    "sdlc:triage": "outside",
    "sdlc:uninstall": "outside",
    "sdlc:update": "outside",
    "sdlc-factory:autopilot": "outside",
    "sdlc-factory:build": "supervised",
    "sdlc-factory:decide": "outside",
    "sdlc-factory:eval": "outside",
    "sdlc-factory:instruct": "outside",
    "sdlc-factory:land": "supervised",
    "sdlc-factory:review": "outside",
    # Before the change exists: what a spike costs is its row, carried into the change (584).
    "sdlc-factory:spike": "outside",
    "sdlc-factory:tune": "outside",
}

# A command's registration, read from a script's text: `@command("name"` or `@command(` with the
# name on the next line. `factory.py` is never imported; the copy is pinned to both registries.
COMMAND_RE = re.compile(r'@command\(\s*"([a-z][a-z0-9-]*)"')
# A plugin script's command in a skill's bash, `…/scripts/sdlc.py" ship 179`.
SCRIPT_CALL_RE = re.compile(r"scripts/(sdlc\.py|factory\.py)['\"]?\s+([a-z][a-z0-9-]*)")
# A plugin script's call as `Sdlc-Tool` names it (`metrics._prompt_name()`), through either shell
# (330): `Bash:sdlc.py:vet` and `PowerShell:sdlc.py:vet` are the same command.
TOOL_CALL_RE = re.compile(r"^(?:Bash|PowerShell):(sdlc\.py|factory\.py):([a-z][a-z0-9-]*)$")
FACTORY_DIR = "plugins/factory"
# The skills' cases' commands, like ship's branch for them (`OWN_REPO_BRANCHES`): a surface lists
# them only in a repo with a suite, `sdlc.has_cases()`.
OWN_REPO_COMMANDS = ("cases", "run-cases")
OUTSIDE_WHY = "runs outside a change's sessions"
NO_CALLER_WHY = "no skill runs it"
UNRECORDED_WHY = "no change recorded it"
# A key whose every reader, command or skill, runs where no record shows its use.
UNSEEN_READ_WHY = "read only where no record shows it"
# A command no call counted whose every caller that records its calls didn't run in the window
# (345): a window's why, like `UNRECORDED_WHY`, so the retire walk passes the window over.
IDLE_CALLER_WHY = "no skill that records its calls ran"


def _skill_where(name: str) -> str:
    """`inside`, `supervised` or `outside`: whether a skill's run, and its calls, are counted. A
    call site (`_callers()`) is looked up itself, then as its skill, the part before `/`."""
    return SKILL_RUNS.get(name) or SKILL_RUNS.get(name.partition("/")[0], "inside")


def _skill_dirs(factory: bool) -> list[tuple[str, Path]]:
    """Each skill's `plugin:name` and folder: the core's, then the factory's when in play."""
    roots = [("sdlc", sdlc.PLUGIN_DIR / "skills")]
    if factory:
        roots.append(("sdlc-factory", sdlc.PLUGIN_DIR / FACTORY_DIR / "skills"))
    return [
        (f"{plugin}:{p.parent.name}", p.parent)
        for plugin, root in roots
        for p in sorted(root.glob("*/SKILL.md"))
    ]


def _factory_in_play(home: Path) -> bool:
    """Whether the factory's surface is counted: enabled for the repo, or the plugin's own."""
    return sdlc._own_repo(home) or sdlc.factory_enabled(home)[0]


def _inventory(home: Path) -> list[dict]:
    """Every skill, script command and config key, from the code as it is now: `{kind, name,
    plugin}`, a command named as `Sdlc-Tool` names its call without its shell's prefix (`Bash:` or
    `PowerShell:`)."""
    factory = _factory_in_play(home)
    cases = sdlc.has_cases(home)
    items = [
        {"kind": "skill", "name": name, "plugin": name.split(":")[0]}
        for name, _ in _skill_dirs(factory)
    ]
    items += [
        {"kind": "command", "name": f"sdlc.py:{c}", "plugin": "sdlc"}
        for c in sorted(sdlc.COMMANDS)
        if cases or c not in OWN_REPO_COMMANDS
    ]
    script = sdlc.PLUGIN_DIR / FACTORY_DIR / "scripts" / "factory.py"
    if factory and script.is_file():
        found = sorted(set(COMMAND_RE.findall(script.read_text(encoding="utf-8"))))
        items += [{"kind": "command", "name": f"factory.py:{c}", "plugin": "sdlc-factory"}
                  for c in found]  # fmt: skip
    items += [
        {"kind": "key", "name": f"{section}.{key}", "plugin": "sdlc"}
        for section, keys in sdlc.CONFIG_KEYS.items()
        for key in keys
        if f"{section}.{key}" not in sdlc.RETIRED_KEYS
    ]
    return items


def _callers(factory: bool) -> dict[str, set[str]]:
    """Each script command's call sites: the skills whose bash blocks, `SKILL.md` and side files,
    run it (`sdlc.bash_commands()`, as `prose_metrics()` reads them), a side file `SKILL_RUNS`
    classes as its own site, `plugin:skill/<file>.md` (345 R1)."""
    found: dict[str, set[str]] = {}
    for skill, folder in _skill_dirs(factory):
        for path in sorted(folder.glob("*.md")):
            site = f"{skill}/{path.name}"
            site = site if site in SKILL_RUNS else skill
            for line in sdlc.bash_commands(path.read_text(encoding="utf-8")):
                for script, cmd in SCRIPT_CALL_RE.findall(line):
                    found.setdefault(f"{script}:{cmd}", set()).add(site)
    return found


def _text_of(node) -> str | None:
    """A string literal's value, or None for any other node."""
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None


def _callee(call: ast.Call) -> str | None:
    """The name a call calls: `f(...)`'s `f`, `x.f(...)`'s `f`."""
    f = call.func
    return f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else None


# What holds a site inside a function apart from its every run (307 R16): a nested scope, and a
# statement that can leave the block before what follows it runs.
_SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)
_EXITS = (ast.Return, ast.Raise, ast.Break, ast.Continue)
_COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)


def _exits(stmt: ast.AST) -> bool:
    """Whether a statement holds a `return`, `raise`, `break` or `continue`, nested definitions
    aside: a statement that is itself a definition never exits."""
    if isinstance(stmt, _SCOPES):
        return False
    todo = [stmt]
    while todo:
        n = todo.pop()
        if isinstance(n, _EXITS):
            return True
        todo += [c for c in ast.iter_child_nodes(n) if not isinstance(c, _SCOPES)]
    return False


def _unconditional(fn: ast.AST) -> set:
    """The nodes of function `fn` that run on each of its runs (307 R16): none under an `if`, a
    `?:`'s branches, a `for`'s or `while`'s body, a `match`'s cases, a `try`'s handlers, `else`
    or `finally`, a later operand of `and`/`or`, a comprehension or a lambda, nor in a nested
    definition; and none after a statement, in its block or an enclosing one, holding an exit
    (`_exits()`). A test, an iterable, a subject and a `with`'s items run each time."""
    out: set = set()

    def expr(n: ast.AST) -> None:
        out.add(n)
        if isinstance(n, ast.IfExp):
            expr(n.test)
        elif isinstance(n, ast.BoolOp):
            expr(n.values[0])
        elif not isinstance(n, _COMPREHENSIONS + (ast.Lambda,)):
            for c in ast.iter_child_nodes(n):
                expr(c)

    def block(stmts: list) -> None:
        for st in stmts:
            stmt(st)
            if _exits(st):
                return

    def stmt(st: ast.AST) -> None:
        out.add(st)
        if isinstance(st, _SCOPES):
            return
        if isinstance(st, ast.If | ast.While):
            expr(st.test)
        elif isinstance(st, ast.For | ast.AsyncFor):
            expr(st.iter)
        elif isinstance(st, ast.Match):
            expr(st.subject)
        elif isinstance(st, ast.With | ast.AsyncWith):
            for item in st.items:
                expr(item)
            block(st.body)
        elif isinstance(st, ast.Try | getattr(ast, "TryStar", ast.Try)):
            block(st.body)
        else:
            for c in ast.iter_child_nodes(st):
                expr(c)

    block(getattr(fn, "body", []))
    return out


def _code_reads(texts: tuple[str, ...], config: dict) -> dict[str, set[str]]:
    """Each `@command("name")` in `texts` with the `section.key`s of `config` it reads by name:
    the keys of `_code_read_kinds()`, whichever their label. Pure."""
    return {cmd: set(kinds) for cmd, kinds in _code_read_kinds(texts, config).items()}


def _code_read_kinds(texts: tuple[str, ...], config: dict) -> dict[str, dict[str, str]]:
    """Each `@command("name")` in `texts`, scripts sharing one namespace, with the `section.key`s
    of `config` it reads by name, it or any function it reaches by name (a method included):
    `x["section"]["key"]`, `x["section"].get("key")`, the same through a name bound to
    `x["section"]`, and through a parameter a section is handed to, followed from call to call.
    A key only written is not read; a whole section printed or iterated reads no key by name.
    Reaching a function is any mention of its name, so a key read on one branch counts: a read
    the scan wrongly finds keeps a key off the retire list, which is the safer error.

    Each key is labelled (307 R16): `every run` when it is read at a site `_unconditional()` in
    its function, and that function is the command's or reached from it by calls each at such a
    site, followed the same way; `branch` for every other read, a function reached only by being
    mentioned (a callback, a dispatch table) included. Pure."""
    defs: dict[str, list] = {}
    commands: dict[str, str] = {}
    for text in texts:
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
                defs.setdefault(node.name, []).append(node)
                for d in node.decorator_list:
                    name = _text_of(d.args[0]) if isinstance(d, ast.Call) and d.args else None
                    if name and _callee(d) == "command":
                        commands[name] = node.name
    info: dict = {}  # each function: its parents, calls, names it mentions, sections it binds
    for nodes in defs.values():
        for node in nodes:
            parent, calls, refs, local = {}, [], set(), {}
            for n in ast.walk(node):
                for child in ast.iter_child_nodes(n):
                    parent[child] = n
                if isinstance(n, ast.Name | ast.Attribute):
                    refs.add(n.id if isinstance(n, ast.Name) else n.attr)
                if isinstance(n, ast.Call) and _callee(n) in defs:
                    calls.append(n)
                if (
                    isinstance(n, ast.Assign) and len(n.targets) == 1
                    and isinstance(n.targets[0], ast.Name) and isinstance(n.value, ast.Subscript)
                    and _text_of(n.value.slice) in config
                ):  # fmt: skip
                    local[n.targets[0].id] = _text_of(n.value.slice)
            info[node] = (parent, calls, refs & defs.keys(), local)
    plain = {node: _unconditional(node) for node in info}
    bound: dict = {node: {} for node in info}  # each function's parameters handed a section

    def section(n, names: dict) -> str | None:
        if isinstance(getattr(n, "ctx", None), ast.Load):
            if isinstance(n, ast.Subscript) and _text_of(n.slice) in config:
                return _text_of(n.slice)
            if isinstance(n, ast.Name):
                return names.get(n.id)
        return None

    changed = True
    while changed:
        changed = False
        for node, (_, calls, _, local) in info.items():
            names = {**bound[node], **local}
            for call in calls:
                for target in defs[_callee(call)]:
                    params = [a.arg for a in target.args.posonlyargs + target.args.args]
                    if params[:1] in (["self"], ["cls"]) and isinstance(call.func, ast.Attribute):
                        params = params[1:]
                    given = list(zip(params, call.args, strict=False))
                    given += [(k.arg, k.value) for k in call.keywords if k.arg]
                    for param, arg in given:
                        sec = section(arg, names)
                        if sec and bound[target].get(param) != sec:
                            bound[target][param], changed = sec, True
    reads: dict = {}  # each function node: each key it reads, and whether at a plain site
    for node, (parent, _, _, local) in info.items():
        names, got = {**bound[node], **local}, reads.setdefault(node, {})
        for n in parent:
            sec = section(n, names)
            up = parent.get(n)
            key, site = None, up
            if sec and isinstance(up, ast.Subscript) and up.value is n:
                key = _text_of(up.slice) if isinstance(up.ctx, ast.Load) else None
            elif sec and isinstance(up, ast.Attribute) and up.attr == "get":
                site = parent.get(up)
                key = _text_of(site.args[0]) if isinstance(site, ast.Call) and site.args else None
            if key in config.get(sec or "", {}):
                name = f"{sec}.{key}"
                got[name] = got.get(name, False) or site in plain[node]
    out = {}
    for name, fn in commands.items():
        seen, todo = set(), [fn]
        while todo:
            if (at := todo.pop()) not in seen:
                seen.add(at)
                todo += [ref for node in defs[at] for ref in info[node][2]]
        every, todo = set(), list(defs[fn])
        while todo:
            if (node := todo.pop()) not in every:
                every.add(node)
                todo += [t for call in info[node][1] if call in plain[node]
                         for t in defs[_callee(call)]]  # fmt: skip
        kinds: dict[str, str] = {}
        for node in (n for f in seen for n in defs[f]):
            for key, at_plain in reads[node].items():
                if at_plain and node in every:
                    kinds[key] = "every run"
                else:
                    kinds.setdefault(key, "branch")
        out[name] = kinds
    return out


# Each key's readers and when its commands read it, by the plugin's folder, whether the factory
# is in play and the keys: the scan reads every script once a run.
_READERS: dict[tuple, tuple[dict[str, set[tuple[str, str]]], dict[str, str]]] = {}


def _key_readers(factory: bool) -> dict[str, set[tuple[str, str]]]:
    """Each config key's readers, from the code as it is now: the `sdlc.py` commands that read it
    by name (`_code_read_kinds()`, over the core's scripts and trackers as one namespace;
    `factory.py` reads its own settings, never these keys), and the skills, the factory's with
    `factory`, whose files name it as `section.key`, as `(kind, name)` like the surface's items."""
    return _key_scan(factory)[0]


def _key_read_on(factory: bool) -> dict[str, str]:
    """Each key a command reads (307 R18): `every run` when some command reads it on every run,
    else `branch`, by `_code_read_kinds()`' labels; a key only skills name is absent."""
    return _key_scan(factory)[1]


def _key_scan(factory: bool) -> tuple[dict[str, set[tuple[str, str]]], dict[str, str]]:
    """`_key_readers()` and `_key_read_on()` from one scan, cached."""
    cache = (sdlc.PLUGIN_DIR, factory, tuple((s, tuple(k)) for s, k in sdlc.CONFIG_KEYS.items()))
    if cache in _READERS:
        return _READERS[cache]
    found: dict[str, set[tuple[str, str]]] = {}
    read_on: dict[str, str] = {}
    paths = sorted(p for g in ("scripts/*.py", "scripts/trackers/*.py")
                   for p in sdlc.PLUGIN_DIR.glob(g))  # fmt: skip
    texts = tuple(p.read_text(encoding="utf-8") for p in paths)
    for cmd, kinds in _code_read_kinds(texts, sdlc.CONFIG_KEYS).items():
        for key, label in kinds.items():
            found.setdefault(key, set()).add(("command", f"sdlc.py:{cmd}"))
            if read_on.get(key) != "every run":
                read_on[key] = label
    names = [f"{s}.{k}" for s, keys in sdlc.CONFIG_KEYS.items() for k in keys]
    named = re.compile(r"(?<![\w.])(" + "|".join(map(re.escape, names)) + r")(?![\w])")
    for skill, folder in _skill_dirs(factory):
        for path in sorted(folder.glob("*.md")):
            for key in named.findall(path.read_text(encoding="utf-8")):
                found.setdefault(key, set()).add(("skill", skill))
    _READERS[cache] = found, read_on
    return _READERS[cache]


def _keys_set(home: Path, ref: str | None) -> set[str] | None:
    """The `section.key`s the config at `ref` sets itself, read raw, never merged over the
    defaults; None with no ref to read."""
    if not ref:
        return None
    text = sdlc._git(home, "show", f"{ref}:{sdlc.HOST_DIR}/config.toml")
    try:
        data = tomllib.loads(text) if text else {}
    except tomllib.TOMLDecodeError:
        data = {}
    return {f"{s}.{k}" for s, table in data.items() if isinstance(table, dict) for k in table}


def _recorded(c: dict, kind: str) -> bool:
    """Whether a closed change's `Close` commit carries the lines that would show `kind`'s use:
    `Sdlc-Skill` for a skill, `Sdlc-Tool` for a command."""
    return bool((c.get("metrics") or {}).get("skills" if kind == "skill" else "tools"))


def _counted_before(changes: list[dict], kind: str) -> bool:
    """Whether a window's changes closed before `kind`'s lines were written: none carries them,
    and one was measured from its transcripts (`_minutes_measured()`), so a run would have."""
    return not any(_recorded(c, kind) for c in changes) and any(
        _minutes_measured(c) for c in changes
    )


def _uses(changes: list[dict]) -> Counter:
    """Each skill's runs and each command's calls across `changes`: a command's from `Sdlc-Tool`
    alone, never `Sdlc-Calls`, which splits the same calls by role."""
    uses: Counter = Counter()
    for c in changes:
        m = c.get("metrics") or {}
        for name, fields in (m.get("skills") or {}).items():
            runs = fields.get("runs")
            uses[("skill", name)] += runs if isinstance(runs, int) else 0
        for name, fields in (m.get("tools") or {}).items():
            hit = TOOL_CALL_RE.match(name)
            n = fields.get("calls")
            if hit and isinstance(n, int):
                uses[("command", f"{hit[1]}:{hit[2]}")] += n
    return uses


def _states(
    items: list[dict],
    changes: list[dict],
    keys: set[str] | None,
    callers: dict[str, set[str]],
    readers: dict[str, set[tuple[str, str]]],
) -> list[dict]:
    """Each item with its `uses` and `state` in one window: `used` when anything counted it;
    `unmeasured`, with its `why`, when nothing could have (run outside a change, run by no skill,
    or recorded by no change in the window); `unused` only where a record could have shown it.
    A command nothing called is unused only when a caller that records its calls (an `inside`
    site of `callers`) ran in the window (345): with no `Sdlc-Skill` line in the window that can't
    be known (`UNRECORDED_WHY`), and with none of them run it is `IDLE_CALLER_WHY`.
    A key's uses are the config setting it (1) and its `readers`' uses (`_key_readers()`); unused
    is a reader a record could show not running, or no reader at all; unmeasured otherwise, with
    `no change recorded it` when that is a reader's why, else `IDLE_CALLER_WHY` when that is,
    else `UNSEEN_READ_WHY`."""
    uses = _uses(changes)
    recorded = {k: any(_recorded(c, k) for c in changes) for k in ("skill", "command")}

    def measured(kind: str, name: str) -> tuple[int, str | None]:
        n = uses[(kind, name)]
        inside = [s for s in callers.get(name, ()) if _skill_where(s) == "inside"]
        if kind == "skill" and _skill_where(name) == "outside":
            why = OUTSIDE_WHY
        elif kind == "command" and not callers.get(name):
            why = NO_CALLER_WHY
        elif kind == "command" and not inside:
            why = OUTSIDE_WHY
        elif not recorded[kind] or (kind == "command" and not n and not recorded["skill"]):
            why = UNRECORDED_WHY
        elif kind == "command" and not any(uses[("skill", s.partition("/")[0])] for s in inside):
            why = IDLE_CALLER_WHY
        else:
            why = None
        return n, why

    out = []
    for item in items:
        kind, name = item["kind"], item["name"]
        if kind == "key":
            seen = [measured(*r) for r in sorted(readers.get(name, ()))]
            n = (int(name in keys) if keys is not None else 0) + sum(u for u, _ in seen)
            whys = {w for _, w in seen}
            if keys is None:
                why = "no base branch"
            elif not seen or None in whys:
                why = None
            else:
                window = (UNRECORDED_WHY, IDLE_CALLER_WHY)
                why = next((w for w in window if w in whys), UNSEEN_READ_WHY)
        else:
            n, why = measured(kind, name)
        state = "used" if n else ("unmeasured" if why else "unused")
        out.append({**item, "uses": n, "state": state, **({"why": why} if state == "unmeasured"
                                                              else {})})  # fmt: skip
    return out


def _surface_share(states: list[dict]) -> dict:
    """`used / (used + unused)` per kind and overall: the unmeasured are in neither."""

    def share(rows: list[dict]) -> float | None:
        used = sum(r["state"] == "used" for r in rows)
        return _share(used, used + sum(r["state"] == "unused" for r in rows))

    kinds = {"skills": "skill", "commands": "command", "keys": "key"}
    return {
        **{k: share([r for r in states if r["kind"] == v]) for k, v in kinds.items()},
        "overall": share(states),
    }


def _surface_why(c: dict) -> str:
    """Why a closed change carries neither `Sdlc-Skill` nor `Sdlc-Tool` lines."""
    if not c.get("metrics"):
        return "not measured at close"
    reason = _none_reason(c["metrics"].get("coverage"))
    return reason or "closed before skills and calls were counted"


def surface(home: Path, cfg: dict, changes: list[dict], since: dict | None) -> dict:
    """The plugin's surface and how much of it the window used (the scorecard's Simplicity): every
    skill, script command and config key, built from the code, with each one's use (a key's
    `read_on` too, `_key_read_on()`, when a command reads it); the share
    used, the unmeasured left out; the retire candidates; setup's footprint; and, in the plugin's
    own repo, the surface's growth per release. Read-only."""
    trunk = cfg["git"]["base"]
    items = _inventory(home)
    factory = _factory_in_play(home)
    callers, readers = _callers(factory), _key_readers(factory)
    states = _states(items, changes, _keys_set(home, trunk), callers, readers)
    read_on = _key_read_on(factory)
    for state in states:
        if state["kind"] == "key" and state["name"] in read_on:
            state["read_on"] = read_on[state["name"]]
    footprint, footprint_why = _footprint(home, trunk)
    growth, growth_why = _growth(home, cfg, since)
    why = {"footprint": footprint_why, "growth": growth_why}
    return {
        "items": states,
        "share": _surface_share(states),
        **_coverage(
            changes, lambda c: _recorded(c, "skill") or _recorded(c, "command"), _surface_why
        ),
        "retire": _retire(home, trunk, items, states, callers, readers),
        "footprint": footprint,
        "growth": growth,
        "why": {k: v for k, v in why.items() if v},
    }


# `report_figures()` takes a `surface` flag, which shadows the function there.
_surface = surface


def _window_trailers(home: Path, older: str | None, newer: str) -> list[dict]:
    """The changes closed between two retrospectives with their `Close` commits' trailers alone,
    as `metrics`: `closed_changes()`'s walk without the intents, and every body in one git call."""
    recs = sdlc.closed_changes(home, older, newer, read=False)
    if not recs:
        return []
    shas = [r["close_sha"] for r in recs]
    out = sdlc._git(home, "show", "-s", "--format=%x1e%B", *shas) or ""
    # Every body holds its subject, so none is empty; `_git()`'s strip takes the first `\x1e`.
    bodies = [b for b in out.split("\x1e") if b.strip()]
    for rec, body in zip(recs, bodies + [""] * (len(recs) - len(bodies)), strict=False):
        rec["metrics"] = sdlc.metrics.parse_trailers(body)
    return recs


def _retire(
    home: Path, trunk: str | None, items: list[dict], current: list[dict], callers: dict,
    readers: dict,
) -> dict:  # fmt: skip
    """The items unused in each of the last `RETIRE_AFTER` windows they were measured in, the
    current one first. A window that couldn't measure an item is passed over, neither counting
    nor breaking its run (`UNRECORDED_WHY`, and `IDLE_CALLER_WHY`, a command whose recorded
    callers didn't run there); an item whose use is never recorded (`OUTSIDE_WHY`,
    `NO_CALLER_WHY`, and a key's `UNSEEN_READ_WHY`) is never a candidate. The walk back stops
    once every item is decided, and for a kind at a window closed before that kind was counted
    (`_counted_before()`), since no older one was either.
    `windows` is how many windows the answer rests on: the windows actually read, which is below
    `RETIRE_AFTER` when every item was decided early (each used, or never a candidate), and no
    candidate is hidden then."""
    never = (OUTSIDE_WHY, NO_CALLER_WHY, UNSEEN_READ_WHY)
    runs: dict[tuple, list[str]] = {
        (r["kind"], r["name"]): [] for r in current if r.get("why") not in never
    }
    bounds = sdlc.retrospectives(home, trunk)
    starts = [sdlc.window_start(b) for b in bounds] + [None]
    ends = [trunk, *starts[:-1]]
    spent: set[str] = set()  # the kinds no older window can have recorded
    read = 0

    def open_items() -> list[tuple]:
        return [
            k
            for k, seen in runs.items()
            if k[0] not in spent and len(seen) < RETIRE_AFTER and "used" not in seen
        ]

    for at, (older, newer) in enumerate(zip(starts, ends, strict=True)):
        if not trunk or not open_items():
            break
        if at == 0:
            states = current
        else:
            changes = _window_trailers(home, older, newer)
            for kind in ("skill", "command"):
                if _counted_before(changes, kind):
                    spent.add(kind)
            wanted = [i for i in items if (i["kind"], i["name"]) in open_items()]
            states = _states(wanted, changes, _keys_set(home, newer), callers, readers)
        read += 1
        for r in states:
            key = (r["kind"], r["name"])
            if key in runs and r["state"] != "unmeasured" and len(runs[key]) < RETIRE_AFTER:
                runs[key].append(r["state"])
    named = {(i["kind"], i["name"]): i for i in items}
    candidates = [
        {**named[k], "windows": len(seen)}
        for k, seen in runs.items()
        if len(seen) == RETIRE_AFTER and set(seen) == {"unused"}
    ]
    return {"after": RETIRE_AFTER, "windows": read, "items": candidates}


def _lines_under(home: Path, ref: str, paths: list[str]) -> dict[str, int]:
    """Lines per text file under `paths` at `ref`, in one git call."""
    out = sdlc._git(home, "grep", "-I", "-c", "", ref, "--", *paths) or ""
    return indicators.grep_counts(out, ref)


def _footprint(home: Path, trunk: str | None) -> tuple[dict | None, str | None]:
    """What setup left in the host, on the base branch: the paths `setup.json` says it created,
    the keys the config sets, and the lines of `.sdlc/`'s tracked files but the change folders,
    the reports and the retrospectives. None, with why, without a `setup.json`."""
    text = sdlc._git(home, "show", f"{trunk}:{sdlc.MANIFEST}") if trunk else None
    try:
        manifest = json.loads(text) if text else None
    except ValueError:
        manifest = None
    if not isinstance(manifest, dict):
        return None, f"no {sdlc.MANIFEST} on the base branch"
    left_out = (
        f"{sdlc.work_rel(home)}/",
        f"{sdlc.HOST_DIR}/{RETROS}/",
        f"{sdlc.REPORTS}/",
    )
    lines = _lines_under(home, trunk, [f"{sdlc.HOST_DIR}/"])
    created = manifest.get("created")
    return {
        "created": len(created) if isinstance(created, list) else 0,
        "keys": len(_keys_set(home, trunk) or ()),
        "lines": sum(n for p, n in lines.items() if not p.startswith(left_out)),
    }, None


# The prose a person or a session reads, counted at each release for `doc_lines`.
DOC_PATHS = (
    "skills/", f"{FACTORY_DIR}/skills/", "agents/", f"{FACTORY_DIR}/agents/", "guide/",
    "defaults/", "templates/", "docs/", "README.md",
)  # fmt: skip
SKILL_PATH_RE = re.compile(rf"^(?:{FACTORY_DIR}/)?skills/[^/]+/SKILL\.md$")
GROWTH_COUNTS = ("skills", "commands", "keys", "doc_lines")


def _surface_at(home: Path, tag: str) -> dict:
    """The surface's size at `tag`, each count None when it can't be read there: commands before
    the `@command` registry, keys without a `setup.json`."""
    listed = sdlc._git(home, "ls-tree", "-r", "--name-only", tag, "--", "skills", FACTORY_DIR)
    skills = sum(bool(SKILL_PATH_RE.match(p)) for p in (listed or "").splitlines())
    core = COMMAND_RE.findall(sdlc._git(home, "show", f"{tag}:scripts/sdlc.py") or "")
    more = COMMAND_RE.findall(
        sdlc._git(home, "show", f"{tag}:{FACTORY_DIR}/scripts/factory.py") or ""
    )
    try:
        manifest = json.loads(sdlc._git(home, "show", f"{tag}:{sdlc.MANIFEST}") or "null")
    except ValueError:
        manifest = None
    keys = manifest.get("config_keys") if isinstance(manifest, dict) else None
    return {
        "skills": skills if listed is not None else None,
        # `core` is empty only at a tag from before the `@command` registry (or with no
        # `sdlc.py`), where no command can be counted: None there, never the factory's alone.
        "commands": len(set(core)) + len(set(more)) if core else None,
        "keys": len(keys) if isinstance(keys, list) else None,
        "doc_lines": sum(_lines_under(home, tag, list(DOC_PATHS)).values()),
    }


def _growth(home: Path, cfg: dict, since: dict | None) -> tuple[list | None, str | None]:
    """The surface at each release tag in the window and the tag before the first, oldest first,
    each with its change since the one before and the `breaking` and `minor` changes between them.
    Only in the plugin's own repo: a host's tags are its own releases, not the plugin's."""
    if not sdlc._own_repo(home):
        return None, "only in the plugin's own repo"
    tags = [t["tag"] for t in sdlc._release_tags(home, cfg, since)]
    if not tags:
        return [], None
    every = [t["tag"] for t in sdlc._release_tags(home, cfg, None)]
    at = every.index(tags[0]) if tags[0] in every else 0
    rows: list[dict] = []
    prev: dict | None = None
    for tag in every[max(at - 1, 0) : at] + tags:
        counts = _surface_at(home, tag)
        row: dict = {"tag": tag, **counts, "change": None, "capability": None}
        if prev:
            row["change"] = {
                k: counts[k] - prev[k] if counts[k] is not None and prev[k] is not None else None
                for k in GROWTH_COUNTS
            }
            row["capability"] = [
                c["name"]
                for c in sdlc.closed_changes(home, prev["tag"], tag)
                if c["impact"] in ("breaking", "minor")
            ]
        rows.append(row)
        prev = row
    return rows, None


def rankable_entries(home: Path, today: date) -> list[dict]:
    """The register's entries a retrospective may re-rank: open ideas and bugs, each with its
    `Priority:` and `Theme:` as they stand. Nits are ranked by their `Cost:` and `Value:`, and an
    entry being built (tagged, or named by an open change's `idea:` or `fixes:`) is its change's,
    so neither is listed."""
    claims = [ref for ref, _ in sdlc._open_claims(home)]
    return [
        {"id": e["id"], "title": e["title"], "kind": sdlc.entry_kind(e),
         "priority": sdlc.entry_priority(e), "theme": sdlc.entry_theme(e),
         "age_days": sdlc._age_days({"created": e["date"]}, today)}
        for e in sdlc.inbox_entries(home)
        if not (sdlc.is_nit(e) or sdlc.is_building(e)
                or any(sdlc.ref_matches(r, e) for r in claims))
    ]  # fmt: skip


def _rework(
    home: Path,
    trunk: str | None,
    changes: list[dict],
    bases: dict[str, str | None],
    diffs: dict[str, str],
    issued: list[dict] | None = None,
) -> tuple[list[dict], list[dict], list[str]]:
    """Retro's rework, from what people declared, and the questions blame raises beside it.

    A link is declared on a change's own `reworks:` line, or by a bug it fixed whose
    `Introduced by:` names a change: `{change, reworks, days, via}`, the earlier change anywhere in
    history (`dropped` when it never landed), whatever the gap. A question is what blame finds and
    no link explains: lines an earlier change in the window wrote that a later one removed or
    replaced, blamed at the later change's start. Appending touches nothing, so it is never one.
    Questions are never counted: a planned follow-up replacing a first draft isn't a fix. Each id
    naming no change is a problem. `diffs` is `_diffs()`'s, read once for `_spend()` too, and
    `issued` the changes dropped through a pull request (`_issue_dropped()`)."""
    if not changes:
        return [], [], []
    closed = {
        c["name"]: c["close_date"] for c in sdlc.closed_changes(home, None, trunk, read=False)
    }
    # One this clone dropped with no commit has no date any other clone can read (554).
    gone = dict.fromkeys(sdlc.kept_drops(home), "")
    gone |= {d["name"]: d["drop_date"] for d in sdlc.dropped_changes(home, None, trunk)}
    # And each dropped through a pull request, read from its issue (590 R15).
    gone |= {d["name"]: d["drop_date"] for d in issued or []}
    links, problems = _declared_links(changes, closed, gone)

    # Which change wrote each commit in the window: its branch from where it started. A commit two
    # ranges share is the earlier change's.
    order = {rec["name"]: i for i, rec in enumerate(changes)}
    owners: dict[str, str] = {}
    for rec in changes:
        if base := bases.get(rec["name"]):
            for sha in (sdlc._git(home, "rev-list", f"{base}..{rec['sha']}") or "").split():
                owners.setdefault(sha, rec["name"])
    # The register and setup's record are rewritten by the script, never by one change's hand.
    written = {f"{sdlc.work_rel(home)}/{sdlc.INBOX}", sdlc.MANIFEST}
    hits: dict[tuple[str, str], dict] = {}
    for rec in changes:
        base = bases.get(rec["name"])
        if not base:
            continue
        diff = diffs[rec["name"]]
        for path, runs in indicators.removed_ranges(diff).items():
            if path.startswith(sdlc.CHANGE_FOLDERS) or path in written:
                continue
            spans = [arg for start, n in runs for arg in ("-L", f"{start},+{n}")]
            blame = sdlc._git(home, "blame", "--porcelain", *spans, base, "--", path) or ""
            for sha in indicators.blame_commits(blame):
                owner = owners.get(sha)
                if owner and order[owner] < order[rec["name"]]:
                    hit = hits.setdefault((rec["name"], owner), {
                        "change": rec["name"], "touches": owner, "files": [], "lines": 0,
                    })  # fmt: skip
                    hit["lines"] += 1
                    if path not in hit["files"]:
                        hit["files"].append(path)
    pairs = {(r["change"], r["reworks"]) for r in links}
    questions = [hit for pair, hit in hits.items() if pair not in pairs]
    return links, questions, problems


def _declared_links(
    changes: list[dict], closed: dict[str, str], gone: dict[str, str]
) -> tuple[list[dict], list[str]]:
    """The rework links `changes` declare (`_rework()`'s rule, and the version split's over all
    history, 493): each change's `reworks:` ids and its fixed bugs' `Introduced by:`, resolved
    against the `closed` and dropped (`gone`) changes' close or drop dates, one link a pair with
    every reason, and a problem for each `reworks:` id naming no change."""
    links: dict[tuple[str, str], dict] = {}
    problems: list[str] = []

    def link(later: dict, ident: str, why: str) -> bool:
        name = next((n for n in [*closed, *gone] if sdlc.names_change(n, ident)), None)
        if name is None:
            return False
        if name != later["name"]:
            row = links.setdefault((later["name"], name), {
                "change": later["name"], "reworks": name, "via": [],
                "days": sdlc._days_between(closed.get(name) or gone.get(name) or "",
                                      later["close_date"]),
            })  # fmt: skip
            if name not in closed:
                row["dropped"] = True
            if why not in row["via"]:
                row["via"].append(why)
        return True

    for rec in changes:
        for ident in rec.get("reworks") or []:
            if not link(rec, ident, "reworks"):
                problems.append(f"{rec['name']}: reworks {ident!r} names no change")
        for bug_id, fixed in ((rec.get("metrics") or {}).get("fixes") or {}).items():
            by = str(fixed.get("introduced_by") or "")
            if by and by != "unknown":
                link(rec, by, f"bug {bug_id}")
    return list(links.values()), problems


# ---------------------------------------------------------------- workarounds (180)
#
# What the process didn't plan for, read from history: a commit on the base branch no command
# made, a record edited there by hand, an entry the register held before and gained again, and
# the factory's overrides each change's own commit records. A reading, not a guard: a hand commit
# worded as a command's is counted as the command's.

# A release's commit, as `cmd_release` words it.
# With release units, `Release <name> <v>, <name> <v>`.
RELEASE_SUBJECT_RE = re.compile(
    r"^Release (?:\d+\.\d+\.\d+|[A-Za-z0-9._-]+ \d+\.\d+\.\d+(?:, [A-Za-z0-9._-]+ \d+\.\d+\.\d+)*)$"
)


def _commands_commit(subject: str) -> bool:
    """Whether a commit on the base branch is one the plugin's commands or skills make there:
    `Close` or `Drop` a change, a register commit (every `; ` part `File`, `Retire`, `Update` or
    `Triage`, or `Groom register`, 591), a release, a retrospective, or setup's and uninstall's own
    (`SETUP_SUBJECTS`)."""
    if _closing_subject(subject):
        return True
    words = tuple(f"{w} " for w in (*sdlc.INBOX_SUBJECTS, sdlc.TRIAGE_SUBJECT))
    parts = subject.split("; ")
    if all(part.startswith(words) or part == sdlc.GROOM_SUBJECT for part in parts):
        return True
    if RELEASE_SUBJECT_RE.match(subject) or sdlc.RETRO_RE.match(subject):
        return True
    return any(
        subject == s or (s.endswith(" ") and subject.startswith(s)) for s in sdlc.SETUP_SUBJECTS
    )


def _is_record(path: str) -> bool:
    """Whether a path git prints is one of the process's records: a change folder or the register
    (`CHANGE_FOLDERS`), a retrospective's report, the setup manifest or the change counter."""
    host = sdlc.HOST_DIR
    return path.startswith((*sdlc.CHANGE_FOLDERS, f"{host}/{RETROS}/")) or path in (
        sdlc.MANIFEST, f"{host}/{sdlc.LAST_ID}",
    )  # fmt: skip


def _log_blocks(home: Path, *args: str) -> list[tuple[str, str, str, str]]:
    """`git log --first-parent --reverse` with `args`, each commit as `(sha, short, subject,
    rest)`, `rest` whatever `args` asked git to print after it (paths, a patch). Paths come
    unescaped (`core.quotePath=false`), as the record prefixes they are compared with are."""
    fmt = "--format=%x01%H%x00%h%x00%s"
    first = ("-c", "core.quotePath=false", "log", "--first-parent", "--reverse", "--no-renames")
    log = sdlc._git(home, *first, fmt, *args) or ""
    found = []
    for block in log.split("\x01")[1:]:
        head, _, rest = block.partition("\n")
        sha, short, subject = (head.split("\x00") + ["", ""])[:3]
        found.append((sha, short, subject, rest))
    return found


# Why `restored` is null: nothing was added that could have been restored (189 R11).
NO_ENTRY_ADDED = {"no register entry added in the window": 0}


def _restored(home: Path, trunk: str, window: set[str]) -> dict:
    """The entries the register gained in the window that it held before (R3): every first-parent
    commit to the tip, read in order, keeps the ids the register holds and has ever held; an id a
    window commit adds that it held once and not now is restored. An id a commit removes and adds
    is an edit or a move. `n` is every id the window's commits added."""
    paths = [f"{w}{name}" for w in sdlc.CHANGE_FOLDERS for name in (sdlc.INBOX, sdlc.OLD_INBOX)]
    held: set[str] = set()
    ever: set[str] = set()
    rows, gained = [], 0
    for sha, short, subject, diff in _log_blocks(home, "-p", trunk, "--", *paths):
        added, removed = set(), set()
        for line in diff.splitlines():
            m = sdlc.ENTRY_RE.match(line[1:]) if line[:1] in ("+", "-") else None
            if m and not line.startswith(("+++", "---")):
                (added if line[0] == "+" else removed).add(f"{m.group(1)}-{m.group(2)}")
        new = added - removed
        if sha in window:
            gained += len(new)
            rows += [
                {"id": i, "sha": short, "subject": subject}
                for i in sorted(new)
                if i in ever and i not in held
            ]
        held = (held - removed) | added
        ever |= added
    return {"count": len(rows) if gained else None, "n": gained, "rows": rows,
            "missing_because": {} if gained else dict(NO_ENTRY_ADDED)}  # fmt: skip


def _overrides(home: Path, changes: list[dict], dropped: list[dict]) -> dict:
    """The factory's overrides (R6), from each closed change's own commit and each dropped one's
    tip, over the changes a factory run built (a `decision.md`): the train's ejections by cause
    and its stops by train, from `runs/ejections.jsonl` (a stop row from before it named its
    train counts once per change), and the fixes the person asked for at landing. Null over 0."""
    fr = sdlc.run_records
    n, fixes = 0, 0
    causes: Counter = Counter()
    trains: set = set()
    for rec in [*changes, *dropped]:
        show, listing = _records_at(home, rec)
        if show(fr.DECISION_FILE) is None:
            continue
        n += 1
        fixes += fr.land_asks(listing)
        for row in fr.ejections(show):
            cause = str(row.get("cause") or "unknown")
            if cause != "stop":
                causes[cause] += 1
            else:
                train = row.get("train")
                trains.add(train if isinstance(train, str) else ("change", rec["name"]))
    return {
        "ejections": {
            "count": sum(causes.values()) if n else None, "by_cause": dict(sorted(causes.items())),
            "n": n,
        },
        "stops": {"count": len(trains) if n else None, "n": n},
        "fixes": {"count": fixes if n else None, "n": n},
    }  # fmt: skip


def _workarounds(
    home: Path,
    cfg: dict,
    since: dict | None,
    changes: list[dict],
    dropped: list[dict],
    bases: dict[str, str | None],
) -> tuple[dict, list[str]]:
    """The Simplicity pillar's workarounds (180), from history alone, and a problem for each change
    whose start is unknown. Every first-parent commit from the last retrospective (else the
    adoption commit, else the start) to the base's tip is a closed change's own (`<its
    base>..<its commit>`), a command's (`_commands_commit()`), or outside the loop: `hand_record`
    when it touches a record (`_is_record()`), `outside` when not. A change with no start claims
    only its own commit, and the commits before it back to the last `Close` or `Drop` are
    `unknown`, never outside. Each count carries its `n` and is null, never 0, when `n` is 0.
    Read-only: git reads alone."""
    trunk = cfg["git"]["base"]
    problems: list[str] = []
    start = sdlc.window_start(since) or sdlc._adoption_commit(home)
    commits = _log_blocks(home, "--name-only", f"{start}..{trunk}" if start else trunk)
    commits = commits if trunk else []
    line = [sha for sha, *_ in commits]
    own: set[str] = set()
    unknown: dict[str, str] = {}
    for rec in changes:
        base = bases.get(rec["name"])
        if base:
            span = f"{base}..{rec['sha']}"
            own.update((sdlc._git(home, "rev-list", "--first-parent", span) or "").split())
            continue
        sha = sdlc._git(home, "rev-parse", "--verify", "-q", f"{rec['sha']}^{{commit}}")
        own.add(sha or "")
        i = line.index(sha) - 1 if sha in line else -1
        mine = 0
        while i >= 0 and not _closing_subject(commits[i][2]):
            if line[i] not in own and not _commands_commit(commits[i][2]):
                unknown[line[i]] = rec["name"]
                mine += 1
            i -= 1
        if mine:
            problems.append(
                f"{rec['name']}: its start is unknown, so {mine} commit(s) before it on {trunk} "
                "are counted as unknown, not outside"
            )
    rows: dict[str, list[dict]] = {"outside": [], "hand_record": [], "unknown": []}
    for sha, short, subject, paths in commits:
        if sha in own or _commands_commit(subject):
            continue
        row = {"sha": short, "subject": subject}
        if sha in unknown:
            rows["unknown"].append({**row, "change": unknown[sha]})
        elif any(_is_record(p) for p in paths.splitlines() if p):
            rows["hand_record"].append(row)
        else:
            rows["outside"].append(row)
    n = len(commits)
    # Why a count is null (189 R11): with no commit, nothing could be outside the loop.
    no_commit = {} if n else {"no commit on the base branch in the window": 0}
    block = {
        kind: {"count": len(rows[kind]) if n else None, "n": n, "rows": rows[kind],
               "missing_because": no_commit}
        for kind in ("outside", "hand_record", "unknown")
    }  # fmt: skip
    block["restored"] = (
        _restored(home, trunk, set(line))
        if trunk
        else {"count": None, "n": 0, "rows": [], "missing_because": dict(NO_ENTRY_ADDED)}
    )
    block["overrides"] = _overrides(home, changes, dropped)
    return block, problems


def _closing_subject(subject: str) -> bool:
    """Whether a commit closes or drops a change: where one change's commits end on the line."""
    return any(
        subject.startswith(p) and sdlc.DIR_RE.match(subject[len(p) :].strip())
        for p in (sdlc.CLOSE_PREFIX, sdlc.DROP_PREFIX)
    )


# ---------------------------------------------------------------- what a change could remove (430)

# The change templates whose `<…>` prompts are a change's required fields.
CHANGE_TEMPLATES = ("intent.md", "spec.md", "plan.md")
# Why `at_start` is null: the window has no start to read the rules at.
NO_START = {"no retrospective or adoption commit to start from": 0}


def _rule_paths(home: Path, cfg: dict) -> dict[str, list[str]]:
    """The files each kind of rule is counted in: the repo's own review, policy and process docs
    and its change templates' overrides; and in the plugin's own repo alone, its guides and
    `templates/`, which a host's history doesn't hold."""
    docs, own = cfg["docs"], sdlc._own_repo(home)
    guide = lambda key: [f"guide/{sdlc.GUIDES[key]}"] if own else []  # noqa: E731
    paths = {
        "review_bullets": [docs["review"], *guide("review")],
        "host_rules": [docs["policy"], docs["process"], *guide("process")],
        "required_fields": [
            *(f"{sdlc.HOST_DIR}/templates/{n}" for n in CHANGE_TEMPLATES),
            *((f"templates/{n}" for n in CHANGE_TEMPLATES) if own else ()),
        ],
    }
    return {kind: list(dict.fromkeys(p for p in where if p)) for kind, where in paths.items()}


def _rule_items(
    texts: dict[str, str | None], ref: str, kind: str, paths: list[str]
) -> tuple[list[str], list[str]]:
    """Each rule of `kind` in `paths` at `ref`, from `texts`, each `<ref>:<path>`'s text as
    `_rules()` read it, and the paths not there: a bullet by its lead, a prompt by its file and the
    block it sits in."""
    items: list[str] = []
    missing: list[str] = []
    for path in paths:
        text = texts[f"{ref}:{path}"]
        if text is None:
            missing.append(path)
            continue
        units = sdlc.doc_units(text)
        if kind == "required_fields":
            items += [f"{path}: {k}" for k in indicators.prompt_keys(units, sdlc.PROMPT_RE)]
        else:
            items += indicators.bullet_leads(units)
    return items, missing


def _rules(home: Path, cfg: dict, start: str | None) -> list[dict]:
    """`simplicity.subtraction.rules` (430 R8): per kind, its count at the window's `start` and at
    the base branch's tip, and what was added and removed by name. A file missing at one end counts
    0 there and is named in `missing_at`; with no `start`, `at_start` is null with its reason."""
    trunk = cfg["git"]["base"]
    rows = []
    kinds = _rule_paths(home, cfg)
    refs = [r for r in (trunk, start if trunk else None) if r]
    texts = sdlc._blobs(home, [f"{r}:{p}" for r in refs for ps in kinds.values() for p in ps])
    for kind, paths in kinds.items():
        end, gone = _rule_items(texts, trunk, kind, paths) if trunk else ([], paths)
        row = {
            "kind": kind, "at_start": None, "at_end": len(end) if trunk else None, "added": [],
            "removed": [], "missing_at": {"start": [], "end": gone}, "missing_because": {},
        }  # fmt: skip
        if not trunk:
            row["missing_because"] = {"no base branch": 0}
        elif not start:
            row["missing_because"] = dict(NO_START)
        else:
            then, row["missing_at"]["start"] = _rule_items(texts, start, kind, paths)
            row["at_start"] = len(then)
            row["added"] = list((Counter(end) - Counter(then)).elements())
            row["removed"] = list((Counter(then) - Counter(end)).elements())
        rows.append(row)
    return rows


def _subtraction(
    home: Path,
    cfg: dict,
    since: dict | None,
    changes: list[dict],
    rows: dict[str, list],
    rework: list[dict],
) -> dict:
    """The Simplicity pillar's question of what could go (430), from history alone: `repeats`,
    each path `REPEAT_LEAST` or more closed changes touched within `REPEAT_DAYS` (records, the
    register, tests and, from `REPEAT_CROWD_FROM` changes, a hotspot left out; R6); `chains`, each
    run of two or more declared rework links, never blame's questions (R7); and `rules`, the rules
    at each end of the window (`_rules()`, R8). `rows` and `rework` are `report_figures()`'s; the
    start is `_workarounds()`'s. Each count carries its `n`, null over too few. Read-only."""
    n = len(changes)
    kind, register = _kind(cfg), _skip(home)
    touched = [
        (rec["name"], rec["close_date"], [path for path, _, _ in rows[rec["name"]]])
        for rec in changes
    ]
    many = Counter(path for _, _, paths in touched for path in set(paths))
    crowded = {p for p, k in many.items() if n >= REPEAT_CROWD_FROM and k > n * REPEAT_CROWD}

    def skip(path: str) -> bool:
        return _is_record(path) or register(path) or kind(path) == "tests" or path in crowded

    enough = n >= REPEAT_LEAST
    found = indicators.repeat_runs(touched, REPEAT_LEAST, REPEAT_DAYS, skip) if enough else []
    chains = indicators.rework_chains([(r["change"], r["reworks"]) for r in rework])
    start = sdlc.window_start(since) or sdlc._adoption_commit(home)
    return {
        "repeats": {
            "count": len(found) if enough else None, "n": n, "rows": found,
            "missing_because": {} if enough else {
                f"fewer than {REPEAT_LEAST} closed changes in the window": n,
            },
        },
        "chains": {
            "count": len(chains) if n else None, "n": n, "rows": chains,
            "missing_because": {} if n else {"no closed change in the window": 0},
        },
        "rules": _rules(home, cfg, start),
    }  # fmt: skip


@_memoised
def retro(home: Path, cfg: dict, today: date | None = None, cases: list | None = None) -> dict:
    """What the retrospective counts: everything since the last one, from history. Read-only.
    `retro.test_times`' test cases go to `cases` when given (`_tests()`). The failure figures and
    the saved questions share one reading of the change records (813 R9), opened only when one
    of them needs it."""
    today = today or date.today()
    trunk = cfg["git"]["base"]
    f = report_figures(home, cfg, today, surface=True)
    since, changes, dropped, bases = f["since"], f["changes"], f["dropped"], f["bases"]
    problems: list[str] = (
        [] if trunk else [sdlc.trunk_refusal(home, trunk, cfg["git"]["base_source"])]
    )
    kind = _kind(cfg)
    for rec in changes:
        problems += rec.pop("problems")
        base, rows = bases[rec["name"]], f["rows"][rec["name"]]
        if not base:
            name, work = rec["name"], sdlc.work_rel(home)
            problems.append(
                f"{name}: no commit holds {work}/{name}/intent.md, so its size is unknown"
            )
        lines = sum((added or 0) + (deleted or 0) for _, added, deleted in rows)
        size = indicators.change_size(rows, kind)
        rec.update(
            files=len(rows) if base else None,
            lines=lines if base else None,
            added=size["added"] if base else None,
            deleted=size["deleted"] if base else None,
            by_kind=size["by_kind"] if base else None,
        )
    for rec in dropped:
        problems += rec.pop("problems")
        if not rec.get("drop_sha"):
            rec["files"] = None  # dropped through a pull request: no commit here to size (R15)
            continue
        # What the dropped branch touched: its tip against where it left the base.
        fork = sdlc._git(home, "merge-base", f"{rec['drop_sha']}^1", f"{rec['drop_sha']}^2")
        files = (
            (sdlc._git(home, "diff", "--name-only", fork, rec["sha"]) or "").split() if fork else []
        )
        rec["files"] = len(files)
    problems += f["problems"]
    rework, questions, bugs = f["rework"], f["questions"], f["bugs"]
    a = sdlc.analyze(home, today)
    ideas = [
        i
        for i in sdlc.inbox_entries(home)
        if not (sdlc.is_building(i) or sdlc.is_nit(i) or sdlc.is_bug(i))
    ]
    direction = sdlc.direction_items(sdlc._direction_text(home, cfg))
    open_names = [f"{r['id']}-{r['slug']}" for r in a["open"]]
    direction["milestones"] = sdlc._milestone_verdicts(
        home, direction["items"], open_names, trunk, retired=_retired_on_github(home, cfg, since)
    )
    doc = sdlc.product_doc(home, cfg)
    product = (
        None
        if doc is None
        else _product(
            home, cfg, doc, changes, a["open"], direction, bases, _marked(home, cfg, since)
        )
    )
    lookback = _lookback(home, trunk, f["rows"]) if trunk else None
    process = f["process"]
    named: list[dict] = []
    tests = _tests(home, cfg, lookback, named)
    if cases is not None:
        cases.extend(named)
    asked, unread = _saved_questions(home, cfg)
    problems += unread
    reading = _records_for(home, cfg, named or None, bool(cfg["retro"]["test_times"]), asked)
    try:
        slowest = tests["times"].get("slowest") or []
        tests["failures"] = _failures(home, cfg, named or None, slowest, reading)
        saved = _questions(reading, asked, [c["name"] for c in changes], since, today)
    finally:
        if reading is not None:
            reading.close()
    return {
        "since": since,
        "today": today.isoformat(),
        "changes": changes,
        "dropped": dropped,
        "dropped_at_counts": dict(Counter(d.get("dropped_at", "unknown") for d in dropped)),
        "dropped_cost": dropped_cost(dropped),
        "problems": problems,
        "rework": rework,
        "rework_questions": questions,
        "open": [
            {
                "name": f"{r['id']}-{r['slug']}",
                "title": sdlc.TITLE_ID_RE.sub("", r["title"]),
                "tier": r["tier"],
                "stage": r["stage"],
                "age_days": r.get("age_days"),
            }
            for r in a["open"]
        ],  # fmt: skip
        "ideas": {
            "open": len(ideas),
            "oldest": min((i["date"] for i in ideas), default=None),
        },
        "entries": rankable_entries(home, today),
        "nits": sdlc.nits_summary(sdlc.nit_entries(home)[0], today),
        "bugs": bugs,
        "process": process,
        "by_way": f["by_way"],
        # Only where one landed that way, so a repo that never proposes one reads as before.
        **({"pull_requests": f["pull_requests"]} if f["pull_requests"] else {}),
        "report": report_rel(today),
        "tiers": dict(Counter(str(c["tier"]) for c in changes)),
        "impacts": dict(Counter(c["impact"] or "unset" for c in changes)),
        "origins": _origins(changes),
        "releases": sdlc._release_tags(home, cfg, since),
        "unmeasured": f["unmeasured"],
        "autonomy": f["autonomy"],
        "spec": f["spec"],
        "pipeline": f["pipeline"],
        "direction": direction,
        "metrics": f["metrics"],
        "product": product,
        "prose": prose_metrics(home, cfg),
        "architecture": _architecture(home, cfg, since, changes, kind, lookback),
        "spend": f["spend"],
        "cost": f["cost"],
        "tests": tests,
        "questions": saved,
        "surface": f["surface"],
        "simplicity": {"workarounds": f["workarounds"], "subtraction": f["subtraction"]},
        "scorecard": f["scorecard"],
        "experience": {"last": f["experience_last"]},
        "hosts": f["hosts"],
        "harness": f["harness"],
        "register": f["register"],
        **f["value"],
    }


def _origins(changes: list[dict]) -> dict:
    """The window's closed changes by where their findings came from, each list their names:
    `unknown` for every change with no valid `origin:` line, never folded into `self`."""
    out: dict = {"host": [], "self": [], "unknown": []}
    for rec in changes:
        out[rec.get("origin") if rec.get("origin") in sdlc.ORIGINS else "unknown"].append(
            rec["name"]
        )
    return {**out, "n": len(changes)}


def _change_rows(home: Path, rec: dict) -> tuple[str | None, list]:
    """A closed change's numstat rows: its whole branch from where it started, or, with no start,
    its last commit alone. The start comes first, None when it couldn't be found."""
    base = sdlc._change_base(home, rec["name"], rec["sha"], rec["close_sha"], rec.get("metrics"))
    if base:
        numstat = sdlc._git(home, "diff", "--numstat", "--no-renames", base, rec["sha"]) or ""
    else:
        numstat = (
            sdlc._git(home, "diff-tree", "--no-commit-id", "--numstat", "-r", rec["sha"]) or ""
        )
    return base, indicators.numstat_rows(numstat)


def _added_diff(home: Path, rec: dict, base: str | None) -> str:
    """A closed change's `git diff -U0`, on the same base as `_change_rows()`: its whole branch
    from where it started, or its last commit alone without a start."""
    if base:
        return sdlc._git(home, "diff", "-U0", "--no-renames", base, rec["sha"]) or ""
    return sdlc._git(home, "diff-tree", "-U0", "-p", "--no-commit-id", "-r", rec["sha"]) or ""


def _diffs(home: Path, changes: list[dict], bases: dict[str, str | None]) -> dict[str, str]:
    """Each change's `_added_diff()`, by name: one git call per change, which `_rework()`'s blame
    and `_spend()`'s comment count share."""
    return {rec["name"]: _added_diff(home, rec, bases.get(rec["name"])) for rec in changes}


def _unrecorded(m: dict | None) -> str | None:
    """Why a change's `Close` commit carries no tool calls or words, None when it does."""
    totals = (m or {}).get("totals") or {}
    if isinstance(totals.get("tools"), int) and isinstance(totals.get("words"), int):
        return None
    if not totals:
        return "not measured at close"
    reason = _none_reason((m or {}).get("coverage"))
    return reason if reason is not None else "closed before tool calls and words were counted"


def _spend(home: Path, cfg: dict, changes: list[dict], diffs: dict[str, str]) -> dict:
    """What each change in the window spent beside its size: its added code lines and their line
    comments (`indicators.comment_lines()`, code alone as `_kind()` tells it), its agent `out`
    tokens, the person's words per stage and its tool calls from its `Close` commit, then
    `indicators.spend()`'s medians, outliers and tool ranking over them. A change whose commit has
    no `tools=` or `words=` is `recorded: false` with `why`, and its missing counts stay None.
    `diffs` is `_diffs()`'s. `changes` holds a change's own numbers: `cmd_retro()` prints them
    only with `--metrics`."""
    kind = _kind(cfg)
    register = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"

    def code(path: str) -> bool:
        return (
            not path.startswith(sdlc.CHANGE_FOLDERS) and path != register and kind(path) == "code"
        )

    rows = []
    for rec in changes:
        m = rec.get("metrics") or {}
        totals = m.get("totals") or {}
        why = _unrecorded(m)
        counted = indicators.comment_lines(diffs[rec["name"]], code)
        tools = m.get("tools") or {}
        rows.append({
            "change": rec["name"], "tier": rec["tier"],
            "code_added": counted["added"] + counted["unknown_lines"],
            "comment_lines": counted["comment_lines"], "comment_base": counted["added"],
            "out": totals.get("out") if isinstance(totals.get("out"), int) else None,
            "words": None if why else {
                s: v.get("words") for s, v in (m.get("stages") or {}).items()
                if isinstance(v.get("words"), int)
            },
            "tools": None if why else totals["tools"],
            "errors": None if why else sum(t.get("errors") or 0 for t in tools.values()),
            "by_tool": {} if why else {
                n: {"calls": t.get("calls") or 0, "errors": t.get("errors") or 0}
                for n, t in tools.items()
            },
            "recorded": why is None, "why": why,
        })  # fmt: skip
    out = indicators.spend(rows)
    out["why"] = dict(Counter(r["why"] for r in rows if r["why"]))
    out.update(_coverage(rows, lambda r: r["recorded"], lambda r: r["why"]))
    out["changes"] = rows
    out["agents"] = _agents(changes)
    return out


def _agents(changes: list[dict]) -> dict:
    """How the window's factory agents worked, from each `Close` commit's `Sdlc-Role` lines:
    grouped by role and model (`unknown` with no `model=`), each group's changes, runs, and the
    per-change median of each count in `metrics.BEHAVIOURS`, a role from before read as its name
    now (`run_records.RENAMED`: the verifier is the arbiter). A role line without `edits=` was
    closed before they were counted: `unrecorded`, in no group. `changes` holds each change's
    own rows, in close order: `cmd_retro()` prints them only with `--metrics`."""
    counts = sdlc.metrics.BEHAVIOURS
    rows: list[dict] = []
    unrecorded = 0
    renamed = sdlc.run_records.RENAMED
    for rec in changes:
        for role, fields in sorted(((rec.get("metrics") or {}).get("roles") or {}).items()):
            role = renamed.get(role, role)
            if not isinstance(fields.get("edits"), int):
                unrecorded += 1
                continue
            model = fields.get("model")
            rows.append({
                "change": rec["name"], "role": role,
                "model": str(model) if model not in (None, "") else "unknown",
                "runs": fields.get("runs") if isinstance(fields.get("runs"), int) else 0,
                **{k: fields.get(k) if isinstance(fields.get(k), int) else None for k in counts},
            })  # fmt: skip
    groups: dict[tuple[str, str], list[dict]] = {}
    for row in rows:
        groups.setdefault((row["role"], row["model"]), []).append(row)

    def median(values: list) -> float | None:
        values = [v for v in values if isinstance(v, int)]
        return statistics.median(values) if values else None

    return {
        "groups": [
            {
                "role": role, "model": model, "changes": len({r["change"] for r in rs}),
                "runs": sum(r["runs"] for r in rs),
                "median": {k: median([r[k] for r in rs]) for k in counts},
            }
            for (role, model), rs in sorted(groups.items())
        ],
        "unrecorded": unrecorded,
        "changes": rows,
    }  # fmt: skip


def _kind(cfg: dict):
    """A path's kind (code, tests or docs): `retro.test_paths` and `retro.doc_paths` where set,
    the conventions in `scripts/indicators.py` where not."""
    tests, docs = cfg["retro"]["test_paths"], cfg["retro"]["doc_paths"]
    is_tests = (lambda p: bool(sdlc.risk_paths([p], tests))) if tests else indicators.is_test
    is_docs = (lambda p: bool(sdlc.risk_paths([p], docs))) if docs else indicators.is_doc
    return lambda p: indicators.classify(p, is_tests, is_docs)


def _line_counts(home: Path, ref: str) -> dict[str, int]:
    """Lines per text file at `ref`, in one git call."""
    return indicators.grep_counts(sdlc._git(home, "grep", "-I", "-c", "", ref) or "", ref)


def _skip(home: Path):
    """The paths the architecture pass, the drifted tests and `survey()` leave out: change folders
    and the register."""
    register = f"{sdlc.work_rel(home)}/{sdlc.INBOX}"
    return lambda path: path.startswith(sdlc.CHANGE_FOLDERS) or path == register


def _lookback(
    home: Path, trunk: str, sized: dict[str, list] | None = None
) -> tuple[list[dict], list[tuple[str, list]], set | None]:
    """The last `ARCH_LOOKBACK` closed changes, past the boundary, oldest first; each one's name
    and numstat rows; and every path on the base branch, None when the listing fails. Read once
    for the architecture pass and the drifted tests both, and again by `survey()`. A change in
    `sized`, the window's own rows by name, takes them from there; only the rest are read (438)."""
    sized = sized or {}
    recent = sdlc.closed_changes(home, None, trunk, read=False)[-ARCH_LOOKBACK:]
    rows = [
        (rec["name"], sized[rec["name"]] if rec["name"] in sized else _change_rows(home, rec)[1])
        for rec in recent
    ]
    # Quoted as numstat quotes its paths (git's default), so the two compare.
    listed = sdlc._git(home, "ls-tree", "-r", "--name-only", trunk)
    return recent, rows, None if listed is None else set(listed.splitlines())


def _architecture(
    home: Path, cfg: dict, since: dict | None, changes: list[dict], kind, lookback=None
) -> dict | None:
    """What the architecture pass reads: size per tier over the window; hotspots and co-change
    over `lookback` (`_lookback()`, read here when not given), each keyed by `kind` (674 R3),
    co-change with `mixed` for a pair across kinds; the largest files and each kind's totals now
    and at the last retrospective; and the host's `retro.indicators` output,
    through `_evidence()`. None without a base branch."""
    trunk = cfg["git"]["base"]
    if not trunk:
        return None
    skip = _skip(home)
    recent, named, present = lookback or _lookback(home, trunk)
    lookback = [rows for _, rows in named]
    now = _line_counts(home, trunk)
    # `present`: every path on the base branch, so a hotspot with no lines to count reads as
    # binary or empty when it's there, and as gone when it isn't; None leaves `gone` unknown.
    then = _line_counts(home, sdlc.window_start(since)) if since else None
    tests, docs = cfg["retro"]["test_paths"], cfg["retro"]["doc_paths"]
    return {
        "lookback": {
            "changes": len(recent),
            "first": recent[0]["name"] if recent else None,
            "last": recent[-1]["name"] if recent else None,
        },
        "kinds": {"tests": tests or "conventions", "docs": docs or "conventions"},
        "size": indicators.size_by_tier(changes),
        "hotspots": indicators.hotspots(lookback, now, kind, skip, present=present),
        "co_change": indicators.co_change(lookback, kind, skip),
        "largest": indicators.largest(now, then, skip),
        "totals": {
            "now": indicators.totals(now, kind, skip),
            "then": None if then is None else indicators.totals(then, kind, skip),
        },
        "host": _indicator_rows(home, since, _evidence(home, cfg["retro"]["indicators"])),
    }


def _last_rows(home: Path, since: dict | None) -> dict[str, dict]:
    """The rows the last retrospective's report shows, read from its own commit by the one table
    reader: `indicators`, each indicator row's value by `(name, unit)`; and `scorecard`, each
    pillar row's `(value, n)` by `(pillar, figure)`; `tests`, each Tests row's value by its figure
    (674 R7). Each empty with no retrospective, none
    committed at that commit, or a report without that table. And `experience`, its rating and
    line (`_last_experience()`), None for any of those (190 R9)."""
    text = ""
    if since:
        rel = report_rel(date.fromisoformat(since["date"]))
        text = sdlc._git(home, "show", f"{since['sha']}:{rel}") or ""
    read = indicators.report_rows
    values = read(text, SCORECARD_HEAD, SCORECARD_KEYS, SCORECARD_VALUE)
    ns = read(text, SCORECARD_HEAD, SCORECARD_KEYS, SCORECARD_N)
    return {
        "indicators": read(text),
        "tests": read(text, TESTS_HEAD, (0,), 1),
        "scorecard": {k: (v, ns.get(k)) for k, v in values.items()},
        "experience": _last_experience(text, since["date"]) if since else None,
    }


def _indicator_rows(home: Path, since: dict | None, ran: list[dict]) -> list[dict]:
    """`_evidence()`'s rows for `retro.indicators`, each read as `indicators.host_rows()`: with
    `rows` (each against the last retrospective's report, `last` and `change`, null where it has
    no such row) and `output` null; or with `rows` null and `not_rows` saying why, its `output`,
    `exit`, `error` and `truncated` as they were. A failure, a timeout or a cut output is never
    read as rows."""
    last = None
    for row in ran:
        if row["error"]:
            timed_out = row["exit"] is None and row["error"].startswith("timed out")
            if timed_out:
                why = "timed out"
            elif row["exit"] is None:
                why = "failed: could not start"
            else:
                why = f"failed: exited {row['exit']}"
            row["rows"], row["not_rows"] = None, why
            continue
        if row["truncated"]:
            row["rows"], row["not_rows"] = None, f"truncated at {len(row['output'])} characters"
            continue
        row["rows"], row["not_rows"] = indicators.host_rows(row["output"])
        if row["rows"] is None:
            continue
        last = _last_rows(home, since)["indicators"] if last is None else last
        for r in row["rows"]:
            r["last"] = last.get((r["name"], r["unit"]))
            r["change"] = None if r["last"] is None else round(r["value"] - r["last"], 3)
        row["output"] = None
    return ran


FIX_DETAILS = ("severity", "reported", "introduced_by", "paths")


def fixed_bugs(home: Path, recs: list[dict]) -> dict | None:
    """The one place the retrospective reads a fixed bug's details (771): each fix `recs` record
    on their `Close` commits (`metrics.fixes`, from `Sdlc-Fixes:`) gets, in place, each detail
    it holds as `unknown`, or lacks, from the bug's own entry on GitHub (`entries_of()`, open or
    retired, `closing.fix_fields()`'s words), never replacing a recorded value. The bugs' figures,
    the escapes and their rates and the declared rework all read the records after it. Asks
    GitHub only where the base branch keeps the register on issues and a fix holds an unknown,
    once a command (`_once()`), and whatever the window, since a rate compares the one before.
    Gives `count`, the fixes among `recs` still unknown for want of an entry, and `why`, or None
    with the register in a file, where nothing is asked."""
    backend, problem = sdlc.register_backend(home)
    if backend != "issues":
        return None
    fixes = [
        (bug_id, f)
        for rec in recs
        for bug_id, f in ((rec.get("metrics") or {}).get("fixes") or {}).items()
        if isinstance(f, dict) and any(str(f.get(k, "unknown")) == "unknown" for k in FIX_DETAILS)
    ]
    if not fixes:
        return {"count": 0, "why": None}
    ids = tuple(sorted({bug_id for bug_id, _ in fixes}))

    def read() -> tuple[dict, str | None]:
        if problem:
            return {}, problem
        try:
            return sdlc.register_github.entries_of(home, ids), None
        except OSError as e:
            return {}, str(e)

    entries, why = _once(("fixed", str(home), ids), read)
    left = 0
    for bug_id, f in fixes:
        if bug_id not in entries:
            left += 1
            continue
        known = sdlc.closing.fix_fields(entries[bug_id])
        for k in FIX_DETAILS:
            if str(f.get(k, "unknown")) == "unknown":
                f[k] = known[k]
    return {"count": left, "why": (why or "GitHub holds no entry for them") if left else None}


def bugs_retro(
    home: Path, cfg: dict, since: dict | None, changes: list[dict], today: date, counts=None
) -> dict:
    """What retro counts about bugs in its window: each reported one once, by id and its reported
    date (open in the register, fixed on a `Close` commit's `Sdlc-Fixes:`, retired on a `Retire`
    commit's `Sdlc-Retired:`), the fixed by severity, the retired by reason, the days from report
    to fix, the open ones by age, and the escapes: each introducing change with its tier, and how
    many no one attributed. Each escape and the window's rate (`by_way`) are also given by the
    introducing change's way (`_way()`). Read from the register and history alone. `counts` is
    `_pipeline_memo()`'s, one made here without it."""
    trunk = cfg["git"]["base"]
    counts = counts or _pipeline_memo(home)
    start = since["date"] if since else None
    words = sdlc.severities(home, cfg)
    open_bugs = sdlc.bug_entries(home, words)[0]
    unknown = fixed_bugs(home, changes)
    fixed = []
    for rec in changes:
        for bug_id, f in ((rec.get("metrics") or {}).get("fixes") or {}).items():
            fixed.append({"id": bug_id, "change": rec["name"], "date": rec["close_date"],
                          "at": rec.get("sha"), **{k: str(v) for k, v in f.items()}})  # fmt: skip
    retired = []
    triaged: Counter = Counter()
    span = f"{sdlc.window_start(since)}..{trunk}" if since else trunk
    log = sdlc._git(home, "log", "--first-parent", "--format=%x1e%cs%x00%B", span) if trunk else ""
    for record in (log or "").split("\x1e"):
        day, _, body = record.partition("\x00")
        trailers = sdlc.metrics.parse_trailers(body) or {}
        for bug_id, f in (trailers.get("retired") or {}).items():
            retired.append({"id": bug_id, "date": day.strip(), **{k: str(v) for k, v in f.items()}})
        # Issues triage closed without a change: already resolved, or nothing will be done.
        for f in (trailers.get("triaged") or {}).values():
            triaged[str(f.get("verdict") or "unset")] += 1
    # On issues no commit records either (590 R6): the issues spans' marks do, and while GitHub
    # can't be read, every figure that needed it is null, never what git alone gave.
    reading = _register_history(home, cfg, since)
    unread = bool(reading["issues"]) and reading["marks"] is None
    for r in (reading["marks"] or {}).get("retired") or []:
        if r["kind"] == "bug" and _in_spans(r["at"], reading["issues"]):
            retired.append({**{k: r[k] for k in ("id", "reason", "reported", "severity")},
                            "date": r["at"][:10]})  # fmt: skip
    for v in (reading["marks"] or {}).get("verdicts") or []:
        if _in_spans(v["at"], reading["issues"]):
            triaged[v["verdict"]] += 1

    def in_window(reported: str | None) -> bool:
        return bool(reported) and reported != "unknown" and (start is None or reported >= start)

    reported: dict[str, str] = {}
    for b in open_bugs:
        if b["id"] and in_window(b["reported"]):
            reported.setdefault(b["id"], b["severity"] or "unset")
    for f in fixed + retired:
        if in_window(f.get("reported")):
            reported.setdefault(f["id"], f.get("severity") or "unset")
    days = sorted(
        d for f in fixed if (d := sdlc._days_between(f.get("reported", ""), f["date"])) is not None
    )
    history = {c["name"]: c for c in sdlc.closed_changes(home, None, trunk, read=True)}
    fixed_bugs(home, list(history.values()))
    reviews: dict[str, dict] = {}
    introducer = _introducer(list(history))

    def review(name: str) -> dict:
        """What the change's ship review left, read once."""
        if name not in reviews:
            rec = history.get(name)
            reviews[name] = (
                _review_at(_records_at(home, rec)[0], rec.get("findings"))
                if rec
                else {"state": "unknown", "counts": None, "findings": [], "problems": []}
            )
        return reviews[name]

    escapes: dict[str, dict] = {}
    unattributed = 0
    opened = [
        {"id": b["id"], "title": b["title"], "severity": b["severity"] or None,
         "paths": b["paths"] or None, "introduced_by": b["introduced_by"],
         "reported": b["reported"], "text": "\n".join(filter(None, [b["title"], b["text"]]))}
        for b in open_bugs
    ]  # fmt: skip
    # Each escaped bug's own text, for `_names()`: an open one's from the register now, a fixed
    # one's from the register as its fixing change's own commit held it (R8), each read once; on
    # issues, from GitHub's marks, none while GitHub can't be read (590 R8).
    registers: dict[str, dict[str, str]] = {}
    texts: dict[str, list[tuple[str | None, str | None]]] = {}

    def text_of(source: dict) -> str | None:
        if "text" in source:
            return source["text"]
        at = source.get("at")
        if not at:
            return None
        if at not in registers:
            on_issues = _backend_at(home, at)[0] == "issues"
            marked = ((reading["marks"] or {}).get("texts") or {}) if on_issues else None
            registers[at] = marked if marked is not None else _bug_texts_at(home, at)
        return registers[at].get(source.get("id") or "")

    for source in [*fixed, *opened]:
        if not in_window(source.get("reported")):
            continue
        by = source.get("introduced_by")
        if not by or by == "unknown":
            unattributed += 1
            continue
        name = introducer(by) or by
        row = escapes.setdefault(
            name,
            {"bugs": 0, "tier": (history.get(name) or {}).get("tier"),
             "way": _way(history[name]) if name in history else "unknown", "escaped": []},
        )  # fmt: skip
        row["bugs"] += 1
        row["escaped"].append(
            {"id": source.get("id"), "title": source.get("title"),
             "severity": source.get("severity"), "paths": _bug_paths(source.get("paths"))}
        )  # fmt: skip
        texts.setdefault(name, []).append((source.get("id"), text_of(source)))
    for name, row in escapes.items():
        known = [p for b in row["escaped"] for p in b["paths"] or []]
        paths = known if any(b["paths"] is not None for b in row["escaped"]) else None
        seen = review(name)
        marked = []
        for f in seen["findings"]:
            # Named by any of the change's escaped bugs; unknown while one couldn't be read.
            said = [_names(f, text, bug_id, name) for bug_id, text in texts[name]]
            names = True if True in said else None if None in said else False
            marked.append({**f, "on_paths": _on_paths(f["evidence"], paths), "names": names})
        row["review"] = {**seen, "findings": marked}
        row["named"] = sum(f["names"] is True for f in marked)

    # The escape rate, this window's against the one before: bugs reported in a window and tied
    # to a change, over the changes closed in it, whenever they're fixed. Retired ones never.
    ever_fixed = [
        f
        for rec in history.values()
        for f in ((rec.get("metrics") or {}).get("fixes") or {}).values()
    ]
    attributed = [
        (str(b["reported"]), str(b["introduced_by"]))
        for b in [*opened, *ever_fixed]
        if b.get("introduced_by") not in (None, "", "unknown")
        and str(b.get("reported") or "unknown") != "unknown"
    ]

    # Each attributed bug's introducer's way, from the names worked out above, before any rate.
    way_of = {by: _way(history[n]) if (n := introducer(by)) else "unknown" for _, by in attributed}

    # And whether it ran a stage by hand (428), `unrecorded` for one history doesn't hold.
    hand_of = {by: _hand(history[n]) if (n := introducer(by)) else "unrecorded"
               for _, by in attributed}  # fmt: skip

    # And who approved its landing (493), `unrecorded` for one history doesn't hold.
    approval_of = {by: _approval(history.get(introducer(by) or "")) for _, by in attributed}

    # And which review panel it ran under (569 R15), each change's records read once.
    panels: dict[str, str] = {}

    def panel_of(name: str | None) -> str:
        if name not in panels:
            rec = history.get(name or "")
            panels[name] = _panel(rec, counts(rec) if rec else None)
        return panels[name]

    panel_by = {by: panel_of(introducer(by)) for _, by in attributed}

    def window_rate(
        first: str | None, last: str | None, closed: int, way: str | None = None,
        hand: str | None = None, approval: str | None = None, panel: str | None = None,
    ):  # fmt: skip
        n = sum(
            (first is None or r >= first)
            and (last is None or r < last)
            and (way is None or way_of[by] == way)
            and (hand is None or hand_of[by] == hand)
            and (approval is None or approval_of[by] == approval)
            and (panel is None or panel_by[by] == panel)
            for r, by in attributed
        )
        return {"escapes": n, "changes": closed, "rate": round(n / closed, 2) if closed else None}

    now = window_rate(start, None, len(changes))
    # The same rate split by the introducing change's way, over that way's changes in the window.
    now["by_way"] = {
        way: window_rate(start, None, sum(_way(c) == way for c in changes), way) for way in WAYS
    }
    # And by whether the introducing change ran a stage by hand, over that class's changes.
    now["by_hand"] = {
        h: window_rate(start, None, sum(_hand(c) == h for c in changes), hand=h) for h in HANDS
    }
    # And by who approved the introducing change's landing, over that class's changes (493).
    now["by_approval"] = {
        a: window_rate(start, None, sum(_approval(c) == a for c in changes), approval=a)
        for a in APPROVALS
    }
    # And by the review panel the introducing change ran under, over that class's changes (569
    # R15): the measure of a builder laying out its own light review.
    now["by_panel"] = {
        p: window_rate(start, None, sum(panel_of(c["name"]) == p for c in changes), panel=p)
        for p in PANELS
    }
    bounds = sdlc.retrospectives(home, trunk)
    before = None
    before_names: set[str] | None = None
    before_end: str | None = None
    if len(bounds) >= 2:
        newer, older = bounds[0], bounds[1]
        span = (sdlc.window_start(older), sdlc.window_start(newer))
        closed = sdlc.closed_changes(home, *span, read=False)
        before_names = {c["name"] for c in closed}
        before_end = newer["date"]
        before = window_rate(older["date"], before_end, len(closed))
    trend = "unknown"
    if before and min(now["changes"], before["changes"]) >= RATE_MIN_CHANGES:
        a, b = now["rate"], before["rate"]
        trend = "up" if a > b else "down" if a < b else "flat"

    # The same bugs by the window their introducing change closed in (429 R1), whenever they
    # were reported: a window's changes are the ones it closed, so its bugs are theirs alone.
    # Beside it, the reported-window rate's escapes from changes closed before its window
    # (`older`), and those whose introducer is no closed change (`unplaced`, R2).
    now_names = {c["name"] for c in changes}

    def close_rate(names: set[str], end: str | None = None) -> dict:
        n = sum(introducer(by) in names and (end is None or r < end) for r, by in attributed)
        return {"escapes": n, "changes": len(names), "rate": _share(n, len(names))}

    in_now = [by for r, by in attributed if start is None or r >= start]
    now["older"] = sum(introducer(by) not in (None, *now_names) for by in in_now)
    now["unplaced"] = sum(introducer(by) is None for by in in_now)
    # And each way's own, for its scorecard row's note (815).
    for way, got in now["by_way"].items():
        got["older"] = sum(
            way_of[by] == way and introducer(by) not in (None, *now_names) for by in in_now
        )
    by_close = {
        "window": close_rate(now_names),
        "previous": close_rate(before_names) if before_names is not None else None,
        # The window before as it stood when it ended (815): only its bugs reported by then, so
        # an older window isn't read as worse only for having had longer to show them.
        "previous_at_end": close_rate(before_names, before_end)
        if before_names is not None
        else None,
    }
    by_version = _version_rates(history, attributed, introducer, today)

    # The window's Important findings, for a class that recurs across changes, each with who
    # raised it, and the findings by who raised them (`_review_sources()`).
    important, important_unknown = [], 0
    for rec in changes:
        seen = review(rec["name"])
        if seen["state"] != "file":
            important_unknown += 1
            continue
        if seen["problems"]:  # what parsed is listed, but the count isn't known
            important_unknown += 1
        important += [
            {"change": rec["name"], **{k: f[k] for k in ("id", "pass", "title", "class",
                                                         "disposition", "by")}}
            for f in seen["findings"]
            if f["rank"] == "important"
        ]  # fmt: skip
    sources, review_unknown = _review_sources(changes, review)
    catches = _landing_catches(changes, review)

    def by_severity(rows: list[dict] | list[str]) -> dict[str, int]:
        counts = Counter(r if isinstance(r, str) else r.get("severity") or "unset" for r in rows)
        order = [w for w in words if counts[w]] + sorted(k for k in counts if k not in words)
        return {k: counts[k] for k in order}

    return {
        "reported": None if unread else by_severity(list(reported.values())),
        "fixed": by_severity(fixed),
        "retired": None if unread else dict(Counter(r.get("reason") or "unset" for r in retired)),
        "triaged": None if unread else dict(triaged),
        "days_to_fix": {
            "median": days[len(days) // 2] if days else None,
            "max": days[-1] if days else None,
        },
        "open": sorted(
            (
                {
                    "id": b["id"],
                    "title": b["title"],
                    "severity": b["severity"],
                    "age_days": sdlc._age_days({"created": b["reported"]}, today),
                }
                for b in open_bugs
            ),
            key=lambda b: -(b["age_days"] or 0),
        ),
        "escapes": [{"change": n, **row} for n, row in sorted(escapes.items())],
        "unattributed": unattributed,
        # On issues alone (771): a file register's figures are as they were.
        **({"unknown_details": unknown} if unknown is not None else {}),
        "rate": {
            "window": now,
            "previous": before,
            "trend": trend,
            "by_close": by_close,
            "by_version": by_version,
        },  # fmt: skip
        "important": important,
        "important_unknown": important_unknown,
        "review_sources": sources,
        "review_unknown": review_unknown,
        "landing_catches": catches,
    }


def _version_rates(
    history: dict[str, dict], attributed: list[tuple[str, str]], introducer, today: date
) -> dict:
    """The escape rate by plugin version at close (`_plugin_version()`, `mixed` and `unrecorded`
    left out) over an equal horizon (429 R5, R6): each version's closed changes, and the
    attributed bugs reported within `ESCAPE_HORIZON_DAYS` of their introducing change's close,
    by `_version_split()`'s rule. Over all history, since a version spans windows."""
    hits = [(introducer(by), reported) for reported, by in attributed]
    return _version_split(history, hits, today, "escapes", "rate")


def _version_split(
    history: dict[str, dict], hits: list[tuple[str | None, str]], today: date, count: str,
    ratio: str,
) -> dict:  # fmt: skip
    """`hits` (a change's name, or None, and the day it was hit) counted under the plugin version
    the change closed with, over each version's closed changes in `history`, as `count` and its
    share as `ratio`: the escape rate's (`_version_rates()`) and the rework links' (493). A hit
    counts only within `ESCAPE_HORIZON_DAYS` of its change's close. A version is `shown` once its
    newest change closed that long before `today`, so every shown row has had the whole horizon
    on every change; a younger one is `not_yet`, with the day it gets there, and never a figure."""
    horizon = ESCAPE_HORIZON_DAYS
    of: dict[str, str] = {}
    rows: dict[str, dict] = {}
    for name, rec in history.items():
        version = _plugin_version(rec)
        if version in ("mixed", "unrecorded") or not rec.get("close_date"):
            continue
        of[name] = version
        row = rows.setdefault(version, {"changes": 0, "hits": 0, "newest": rec["close_date"]})
        row["changes"] += 1
        row["newest"] = max(row["newest"], rec["close_date"])
    for name, day in hits:
        if name not in of:
            continue
        days = sdlc._days_between(history[name]["close_date"], day)
        if days is not None and days <= horizon:
            rows[of[name]]["hits"] += 1
    shown, not_yet = [], []
    for version in sorted(rows, key=_version_order):
        row = rows[version]
        age = sdlc._days_between(row["newest"], today.isoformat())
        if age is not None and age >= horizon:
            shown.append(
                {"version": version, "changes": row["changes"], count: row["hits"],
                 ratio: _share(row["hits"], row["changes"])}
            )  # fmt: skip
        else:
            reached = date.fromisoformat(row["newest"]) + timedelta(days=horizon)
            not_yet.append(
                {"version": version, "changes": row["changes"], "from": reached.isoformat()}
            )
    return {"horizon_days": horizon, "shown": shown, "not_yet": not_yet}


# Who a finding's `By:` says raised it, as retro counts them: ship's own passes (no `By:`), its
# fresh-context reviewer, then each factory role, so the two ways of building compare from one
# record and an agent's finding is never counted as ship's.
REVIEW_KINDS = ("important", "nit", "preexisting", "wrong")


def _review_sources(changes: list[dict], review) -> tuple[dict[str, dict], int]:
    """Per source (`ship`, `fresh`, ship's own passes, then each factory role, in that order, only
    those that counted any), the window's findings by rank, the ones answered `wrong`, and the
    changes the source reviewed: one whose findings.md holds a finding of its, and for ship any
    change whose commit carries `Sdlc-Findings` too. A change whose findings.md wasn't read is
    counted in `unknown`, never as a review that found nothing."""
    order = ("ship", "fresh", *sdlc.SHIP_PASSES, *sdlc.AGENT_ROLES)
    rows: dict[str, dict] = {}
    unknown = 0
    for rec in changes:
        seen = review(rec["name"])
        if seen["state"] != "file":
            unknown += 1
            continue
        found = {f.get("by") or "ship" for f in seen["findings"]}
        if rec.get("findings") is not None:
            found.add("ship")
        for source in found:
            row = rows.setdefault(source, {"changes": 0, **dict.fromkeys(REVIEW_KINDS, 0)})
            row["changes"] += 1
        for f in seen["findings"]:
            row = rows[f.get("by") or "ship"]
            row[f["rank"]] += 1
            row["wrong"] += f["disposition"] == "wrong"
    ranked = [s for s in order if s in rows] + sorted(set(rows) - set(order))
    return {s: rows[s] for s in ranked}, unknown


# A finding's `Class:` when a landing round raised it (`factory.py`'s `finding_section()`).
LANDING_CLASS_RE = re.compile(r"\blanding round \d+$")


def _landing_catches(changes: list[dict], review) -> dict[str, int]:
    """How often a landing caught what a factory run's build rounds passed: `reviewed`, the
    window's changes whose findings.md holds any finding `By:` a factory role; `caught`, those of
    them holding an `important` one whose `Class:` names a landing round, `fixed` or `recorded`,
    each change once. A factory run that left no findings isn't counted, so the rate can only
    read high, never hide a catch."""
    reviewed = caught = 0
    for rec in changes:
        found = review(rec["name"])["findings"]
        if not any(f.get("by") in sdlc.AGENT_ROLES for f in found):
            continue
        reviewed += 1
        caught += any(
            f["rank"] == "important"
            and LANDING_CLASS_RE.search(f.get("class") or "")
            and f["disposition"] in ("fixed", "recorded")
            for f in found
        )
    return {"caught": caught, "reviewed": reviewed}


def _bug_paths(raw: object) -> list[str] | None:
    """A bug's paths, from the register (a list) or an `Sdlc-Fixes` line's `paths=` (text, or
    `unknown`); None when nobody recorded them, as on a line written before the key."""
    if isinstance(raw, list):
        return raw or None
    if not isinstance(raw, str) or raw in ("", "unknown"):
        return None
    return [p for p in raw.split(",") if p]


def _on_paths(evidence: str, paths: list[str] | None) -> bool | None:
    """Whether a finding's `Evidence:` path is one of an escaped bug's paths, under one, or holds
    one; None when the bug's paths are unknown."""
    if paths is None:
        return None
    where = (evidence.split() or [""])[0].split(":", 1)[0].strip("`").rstrip("/")
    for p in paths:
        p = p.strip("`").rstrip("/")
        if where and p and (where == p or where.startswith(p + "/") or p.startswith(where + "/")):
            return True
    return False


def _fold(text: str) -> str:
    """`text` lower-cased with its whitespace runs made one space, as `_names()` compares."""
    return " ".join(text.lower().split())


def _names(finding: dict, bug_text: str | None, bug_id: str | None, change: str) -> bool | None:
    """Whether a review finding names an escaped bug (429 R7): the bug's text cites it, by its id
    (`F<n>`) beside the introducing `change`'s number or slug, or by its `Class:` whole, case and
    whitespace folded; or the finding's title, class, evidence or reason holds the bug's id. False
    when the bug's text was read and neither holds, and None when it couldn't be read: a file
    shared is `_on_paths()`'s question, never this one's."""
    held = " ".join(str(finding.get(k) or "") for k in ("title", "class", "evidence", "reason"))
    if bug_id and re.search(rf"(?<![\w-]){re.escape(bug_id)}(?![\w-])", held):
        return True
    if bug_text is None:
        return None
    text = _fold(bug_text)
    number, _, slug = change.partition("-")
    cites_change = bool(
        re.search(rf"(?<![\w.-]){re.escape(number)}(?!\d)", text)
        or (slug and re.search(rf"(?<![\w-]){re.escape(slug.lower())}(?![\w-])", text))
    )
    own = str(finding.get("id") or "")
    if own and cites_change and re.search(rf"(?<!\w){re.escape(own.lower())}(?!\d)", text):
        return True
    kind = _fold(str(finding.get("class") or ""))
    return bool(kind) and kind in text


def _bug_texts_at(home: Path, sha: str) -> dict[str, str]:
    """Each register entry's title and prose, by id, as the commit `sha` held the register: a
    fixed bug's text at its fixing change's own commit, before close retired it (429 R8)."""
    raw = sdlc._git(home, "show", f"{sha}:{sdlc.work_rel(home)}/{sdlc.INBOX}")
    return {
        e["id"]: "\n".join([e["title"], *e["text"]]) for e in sdlc.parse_entries(raw or "")
    }  # fmt: skip


def _introducer(names: list[str]):
    """`introducer(by)`: the first of `names`, closed changes, an `Introduced by:` value names by
    `names_change()`, or None; each value worked out once however many bugs name it. Read by
    `bugs_retro()` and the change records' `fixed_bug` (812 R4)."""
    found: dict[str, str | None] = {}

    def introducer(by: str) -> str | None:
        if by not in found:
            found[by] = next((n for n in names if sdlc.names_change(n, by)), None)
        return found[by]

    return introducer


# The words `_review_at()` gives a review's `state`.
REVIEW_STATES = ("file", "trailer", "unknown")


def _review_at(show, counts: dict | None) -> dict:
    """What a closed change's ship review left, from its own commit, read through `show`
    (`_records_at()`'s): its findings.md (`file`), only the `Sdlc-Findings` counts (`trailer`),
    or neither (`unknown`, never a clean review)."""
    text = show(sdlc.FINDINGS)
    entries, problems = sdlc._findings_from_text(text) if text else ([], [])
    keys = ("id", "rank", "pass", "title", "class", "disposition", "by", "evidence", "reason")
    return {
        "state": REVIEW_STATES[0] if text else REVIEW_STATES[1] if counts else REVIEW_STATES[2],
        "counts": counts,
        "findings": [{k: e[k] for k in keys} for e in entries],
        # A section that no longer parses is said, never quietly one finding fewer.
        "problems": problems,
    }


# ---------------------------------------------------------------- the hosts (208)

# The person's list of host repos to read, in the main checkout, gitignored like `terms.local`.
HOSTS_FILE = ".sdlc/hosts.local"
OWN_ONLY_WHY = "read only in the plugin's own repo"
NO_LIST_WHY = "no host list"
# The one line a report outside the plugin's own repo gets for `{{hosts}}`.
HOSTS_ELSEWHERE = "Other repos are read only in the plugin's own repo."
HOST_NOTE = (
    "The host repos on one machine: a sample of one person's, never pooled with this repo's "
    "figures."
)
# What `versions` counts (288): a host reading this plugin in place, or updated since, runs a
# newer one than its record says, so no host is ever called behind on it.
SETUP_RECORDED_NOTE = (
    "The version each host's setup last recorded, in its .sdlc/setup.json: not the version it runs."
)
# Why a listed host couldn't be read, each a fixed word (R5).
UNREADABLE = ("missing", "not-a-repo", "no-base", "failed")
# Where a read host was read (439 R6, R8): at its remote-tracking base, or at its local one with
# why, each a fixed word.
READ_AT = ("remote", "local")
LOCAL_WHY = ("ahead", "no-tracking")
# Why `hosts --fetch` couldn't fetch a host (439 R4), each a fixed word printed to the terminal.
UNFETCHED = ("no-remote", "unreachable", "failed")
HOST_FETCH_TIMEOUT = 60  # seconds, for each host's one `git fetch`
# What a host holds that no figure here reads, and what would measure it.
HOSTS_UNMEASURED = [
    {
        "signal": "friction in a host's sessions outside a change (refusals, prompts, errors)",
        "needs": "a count read from those sessions' transcripts, which this retro never reads",
    },
    {
        # 590 R17: such a drop makes no commit, and its issue would need a `gh` sign-in per host.
        "signal": "the changes a host dropped through a pull request",
        "needs": "the host's GitHub issues, which a reading by git alone never asks",
    },
]
TIERS = ("0", "1", "2")
# The `Sdlc-Totals` and `Sdlc-Stage` fields a host's records keep: numbers alone.
HOST_NUMBERS = (*COMPARED, "target", "allowance", "gate", "extra", "harness", "command")


def host_list(text: str) -> tuple[list[Path], list[Path]]:
    """The listed host paths and the `!`-excluded ones in a host list's `text` (R3), each `~`
    expanded and resolved, in order: one path a line, blank and `#` lines ignored. Pure but for
    resolving."""
    paths: list[Path] = []
    excluded: list[Path] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        into = excluded if line.startswith("!") else paths
        into.append(Path(line.removeprefix("!").strip()).expanduser().resolve())
    return paths, excluded


def _git_dir(path: Path) -> bool:
    return sdlc._git(path, "rev-parse", "--git-dir") is not None


def _upstream(checkout: Path, trunk: str) -> str | None:
    """The remote-tracking ref the base branch `trunk` names as its upstream, whether or not it
    exists yet; None with no upstream, or one that is a local branch (`.`). A git read."""
    up = sdlc._git(checkout, "for-each-ref", "--format=%(upstream)", f"refs/heads/{trunk}")
    return up if up and up.startswith("refs/remotes/") else None


def _tracking(checkout: Path, trunk: str) -> str | None:
    """The base branch's remote-tracking ref that exists (439): its upstream's, else
    `refs/remotes/origin/<trunk>`, else None. Git reads alone."""
    for ref in (_upstream(checkout, trunk), f"refs/remotes/origin/{trunk}"):
        if ref and sdlc._git(checkout, "rev-parse", "--verify", "-q", ref) is not None:
            return ref
    return None


def _read_at(checkout: Path, trunk: str) -> tuple[str, str, str | None]:
    """Where a host is read (439 R6): `(ref, at, why)`, its tracking ref and `remote` when that
    holds every commit of the local base, else the local base, `local`, with `ahead` (the local
    base has commits the tracking ref lacks) or `no-tracking`. Git reads alone."""
    tracking = _tracking(checkout, trunk)
    if tracking is None:
        return trunk, "local", "no-tracking"
    if sdlc._git(checkout, "rev-list", "--count", f"{tracking}..{trunk}") == "0":
        return tracking, "remote", None
    return trunk, "local", "ahead"


def _fetch_source(checkout: Path, trunk: str) -> tuple[str, str, str] | None:
    """What `fetch_host()` fetches (439 R4): `(remote, branch on the remote, tracking ref)`, from
    the base branch's upstream when it names a remote, else `origin`'s `<trunk>`; None with
    neither. Git reads alone."""
    upstream = _upstream(checkout, trunk)
    remote = sdlc._git(checkout, "config", "--get", f"branch.{trunk}.remote")
    merge = sdlc._git(checkout, "config", "--get", f"branch.{trunk}.merge")
    if upstream and remote and remote != "." and merge:
        return remote, merge, upstream
    if "origin" in (sdlc._git(checkout, "remote") or "").splitlines():
        return "origin", f"refs/heads/{trunk}", f"refs/remotes/origin/{trunk}"
    return None


def fetch_host(checkout: Path, trunk: str) -> str:
    """Fetch one host's base branch into its remote-tracking ref alone (439 R1-R4, R11): `fetched`,
    or why not, an `UNFETCHED` word. One `git fetch` through one explicit refspec whose
    destination is under `refs/remotes/`, `--refmap=` so no configured refspec writes beside it,
    with no hook (an empty `core.hooksPath`), no gc or maintenance, no tags, no submodules and no
    prompt: the host's working tree, index, stash and local branches are never touched. A
    refusal or a timeout is `unreachable`; anything raised is `failed`, never raised."""
    try:
        source = _fetch_source(checkout, trunk)
        if source is None:
            return "no-remote"
        remote, merge, dest = source
        if not dest.startswith("refs/remotes/"):
            return "no-remote"
        with tempfile.TemporaryDirectory() as hooks:
            done = subprocess.run(
                ["git", "-C", str(checkout), "-c", f"core.hooksPath={hooks}", "-c", "gc.auto=0",
                 "-c", "maintenance.auto=false", "fetch", "--quiet", "--no-tags",
                 "--no-recurse-submodules", "--refmap=", remote, f"+{merge}:{dest}"],
                capture_output=True, encoding="utf-8", errors="replace",
                env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}), stdin=subprocess.DEVNULL,
                timeout=HOST_FETCH_TIMEOUT,
            )  # fmt: skip
        return "fetched" if done.returncode == 0 else "unreachable"
    except subprocess.TimeoutExpired:
        return "unreachable"
    except Exception:
        return "failed"


def _host_at(path: Path) -> dict | str:
    """Where one host is read, or the word for why it can't be (R4, R5): its main `checkout`, its
    base branch `trunk`, the `ref` it is read at (`_read_at()`, 439) with `at` and `why`, and
    `head`, the commit `ref` names. `read_host()`'s first half, and all the change records' key
    reads of a host (812 R7). Git reads alone; any failure is `failed`, never raised."""
    if not path.is_dir():
        return "missing"
    try:
        if not _git_dir(path):
            return "not-a-repo"
        checkout = sdlc.main_root(path)
        trunk = sdlc.load_config(checkout)[0]["git"]["base"]
        if not trunk or sdlc._git(checkout, "rev-parse", "--verify", "-q", trunk) is None:
            return "no-base"
        ref, at, why = _read_at(checkout, trunk)
        head = sdlc._git(checkout, "rev-parse", "--verify", "-q", f"{ref}^{{commit}}")
        if head is None:
            return "failed"
        return {"checkout": checkout, "trunk": trunk, "ref": ref, "at": at, "why": why,
                "head": head}  # fmt: skip
    except Exception:
        return "failed"


def read_host(path: Path) -> dict | str:
    """One host's records, or the word for why it can't be read (R4, R5): its closed and dropped
    changes on its base branch, its `setup.json` version, the config keys it sets and the files
    under `.sdlc/templates/`, all at the newer of the local base and its remote-tracking ref
    (`_host_at()`), with `at` and `why` saying which. Git reads alone (`log`, `show`,
    `rev-parse`, `rev-list`, `symbolic-ref`, `for-each-ref`): no host command, hook, fetch or
    write. Any failure while reading is `failed`, never raised."""
    found = _host_at(path)
    if isinstance(found, str):
        return found
    checkout, trunk, ref, at, why = (found[k] for k in ("checkout", "trunk", "ref", "at", "why"))
    try:
        try:
            setup = json.loads(
                sdlc._git(checkout, "show", f"{ref}:{sdlc.HOST_DIR}/setup.json") or ""
            )
        except ValueError:
            setup = {}
        listing = sdlc._git(checkout, "show", f"{ref}:{sdlc.HOST_DIR}/templates/") or ""
        return {
            "checkout": checkout,
            "trunk": trunk,
            "at": at,
            "why": why,
            "closed": sdlc.closed_changes(checkout, None, ref),
            "dropped": sdlc.dropped_changes(checkout, None, ref),
            "version": setup.get("version") if isinstance(setup, dict) else None,
            "keys": _keys_set(checkout, ref) or set(),
            # `git show <tree>` prints `tree <ref>`, a blank line, then one name a line.
            "templates": {n for n in listing.splitlines()[2:] if n and not n.endswith("/")},
        }
    except Exception:
        return "failed"


def _vocabulary(home: Path) -> dict[str, set[str]]:
    """The fixed words a host figure may hold (R7), by kind: the plugin's own names, from the code
    as it is now, the words this section uses, and a gate record's (`GATE_WORDS`, 811 R8)."""
    items = _inventory(home)
    names = {
        kind: {i["name"] for i in items if i["kind"] == kind}
        for kind in ("skill", "command", "key")
    }
    names["template"] = {p.name for p in sdlc.TEMPLATE_DIR.glob("*.md")}
    names["stage"] = set(sdlc.metrics.STAGES)
    names["reached"] = set(sdlc.REACHED)
    names["gate"] = set(GATE_WORDS)
    names["words"] = {
        *TIERS, "unknown", *WAYS, *UNREADABLE, *READ_AT, *LOCAL_WHY, "read", "unmeasured",
        OWN_ONLY_WHY, NO_LIST_WHY,
        HOST_NOTE, *(u[k] for u in HOSTS_UNMEASURED for k in ("signal", "needs")),
    }  # fmt: skip
    return names


def _numbers(fields: object) -> dict:
    """A trailer's fields kept to the numbers `HOST_NUMBERS` names."""
    if not isinstance(fields, dict):
        return {}
    return {
        k: v for k, v in fields.items()
        if k in HOST_NUMBERS and isinstance(v, int | float) and not isinstance(v, bool)
    }  # fmt: skip


def _host_safe(rec: dict, vocab: dict[str, set[str]]) -> dict:
    """One host change reduced to the vocabulary before anything sums it (R7): its tier, way,
    when it closed or stopped, its escape counts, and its numbers. Names, titles, prompts' and
    roles' names, `Sdlc-Origin`, `Sdlc-Base`, reasons and problems never pass."""
    tier = str(rec.get("tier"))
    m = rec.get("metrics") or None
    safe: dict = {
        "tier": tier if tier in TIERS else "unknown",
        "close_at": rec.get("close_at"),
        "drop_at": rec.get("drop_at"),
        "dropped_at": (rec.get("dropped_at") if rec.get("dropped_at") in vocab["reached"]
                       else "unknown"),
        "reworks": len(rec.get("reworks") or []),
        "metrics": None,
    }  # fmt: skip
    if m:
        coverage = str(m.get("coverage") or "")
        safe["metrics"] = {
            "mode": m.get("mode") if m.get("mode") in ("factory", "manual") else None,
            "totals": _numbers(m.get("totals")),
            "stages": {
                s: _numbers(f) for s, f in (m.get("stages") or {}).items() if s in vocab["stage"]
            },
            "roles": {},
            "coverage": "none: unmeasured" if coverage.startswith("none:") else None,
            "fixes": len(m.get("fixes") or {}),
            "skills": {
                n: {"runs": f.get("runs")} for n, f in (m.get("skills") or {}).items()
                if n in vocab["skill"] and isinstance(f, dict)
            },
            "tools": {
                n: {"calls": f.get("calls")} for n, f in (m.get("tools") or {}).items()
                if (hit := TOOL_CALL_RE.match(n)) and f"{hit[1]}:{hit[2]}" in vocab["command"]
                and isinstance(f, dict)
            },
        }  # fmt: skip
        if not safe["metrics"]["totals"]:
            safe["metrics"]["totals"] = None
    return safe


def _scrub(value: object, words: set[str]) -> tuple[object, int]:
    """`value` with every string leaf outside `words` dropped, and how many were: the last guard
    under R7, after the filter that should leave none (`_host_safe()`). Pure."""
    if isinstance(value, dict):
        out, n = {}, 0
        for k, v in value.items():
            if isinstance(v, str) and v not in words:
                n += 1
                continue
            out[k], m = _scrub(v, words)
            n += m
        return out, n
    if isinstance(value, list):
        kept, n = [], 0
        for v in value:
            if isinstance(v, str) and v not in words:
                n += 1
                continue
            got, m = _scrub(v, words)
            kept.append(got)
            n += m
        return kept, n
    return value, 0


def _pool(closed: list[dict], dropped: list[dict], read: int) -> dict:
    """The counts over safe records (`_host_safe()`'s): every figure None when no host was read,
    since `n` is 0; honest zeros when hosts were read and hold none."""
    keys = ("closed", "dropped", "by_way", "tiers", "dropped_at", "escapes", "prompts", "metrics",
            "drop_share")  # fmt: skip
    if not read:
        return dict.fromkeys(keys)
    summary = metrics_summary(closed)
    groups = {
        k: {g: v[g] for g in ("changes", "median", "target", "stages")}
        for k, v in summary["groups"].items()
    }
    prompts = [((c["metrics"] or {}).get("totals") or {}).get("prompts") for c in closed]
    n = len(closed) + len(dropped)
    return {
        "closed": len(closed),
        "dropped": len(dropped),
        "by_way": {w: sum(1 for c in closed if _way(c) == w) for w in WAYS},
        "tiers": dict(sorted(Counter(c["tier"] for c in closed).items())),
        "dropped_at": dict(sorted(Counter(d["dropped_at"] for d in dropped).items())),
        "escapes": {
            "fixes": sum((c["metrics"] or {}).get("fixes") or 0 for c in closed),
            "reworks": sum(c["reworks"] for c in closed),
        },
        "prompts": sum(p for p in prompts if isinstance(p, int)),
        "metrics": {
            "captured": summary["captured"],
            "uncaptured": summary["uncaptured"],
            "coverage": summary["coverage"],
            "groups": groups,
        },  # fmt: skip
        "drop_share": _share(len(dropped), n),
    }


def _by_way_medians(closed: list[dict]) -> dict:
    """Per way, how many changes carry their totals, and their median stops and elapsed."""
    out = {}
    for w in WAYS:
        totals = [c["metrics"]["totals"] for c in closed if _way(c) == w and c["metrics"]
                  and c["metrics"]["totals"]]  # fmt: skip
        out[w] = {
            "n": len(totals),
            **{k: _median([t.get(k) for t in totals if isinstance(t.get(k), int | float)])
               for k in ("stops", "elapsed")},
        }  # fmt: skip
    return out


def _host_surface(hosts: list[dict]) -> dict:
    """The plugin's skills by the hosts running them and their runs, its commands by calls, its
    config keys and templates by the hosts that set or override them, from safe records alone."""
    skills: dict[str, dict] = {}
    commands: Counter = Counter()
    keys: Counter = Counter()
    templates: Counter = Counter()
    for h in hosts:
        ran: set[str] = set()
        for c in h["closed"]:
            m = c["metrics"] or {}
            for name, f in m.get("skills", {}).items():
                row = skills.setdefault(name, {"hosts": 0, "runs": 0})
                row["runs"] += f["runs"] if isinstance(f["runs"], int) else 0
                ran.add(name)
            for name, f in m.get("tools", {}).items():
                hit = TOOL_CALL_RE.match(name)
                commands[f"{hit[1]}:{hit[2]}"] += f["calls"] if isinstance(f["calls"], int) else 0
        for name in ran:
            skills[name]["hosts"] += 1
        keys.update(h["keys"])
        templates.update(h["templates"])
    return {
        "skills": dict(sorted(skills.items())),
        "commands": dict(sorted(commands.items())),
        "keys": dict(sorted(keys.items())),
        "templates": dict(sorted(templates.items())),
    }


def _when(text: str | None) -> datetime | None:
    try:
        return datetime.fromisoformat(text) if text else None
    except ValueError:
        return None


def _own_path(path: Path, main: Path) -> bool:
    """Whether `path` is this repo's main checkout or under its worktrees."""
    p, m = path.resolve().as_posix(), main.resolve().as_posix()
    return p == m or p.startswith(f"{m}/.claude/worktrees/")


def _discover(home: Path, known: set[str]) -> tuple[list[str] | None, str]:
    """The `sdlc` installs at project or local scope `claude plugin list` shows that are neither
    this repo, nor one of its worktrees, nor in `known` (the listed and excluded paths, and the
    listed hosts' main checkouts, as posix): each path once, and `read`; or (None, `unmeasured`)
    when the list couldn't be read, its reason never kept (it can hold a path) (R9)."""
    installs, why = sdlc.plugin_installs(home)
    if why:
        return None, "unmeasured"
    found = {
        i["project"] for i in installs
        if i["plugin"] == "sdlc" and i["scope"] in ("project", "local") and i["project"]
    }  # fmt: skip
    return sorted(p for p in found if p not in known and not _own_path(Path(p), home)), "read"


def _read_hosts(home: Path, reader=None, discover: bool = True) -> dict | None:
    """The host list read and each host's state, for `hosts_figures()` and `cmd_hosts()`; None
    when there is no list. Each row is `(path, state, records)`, `state` one of `read`, `own`,
    `repeated` or an `UNREADABLE` word. A listed path a `!` line also excludes has no row and is
    never read (208 R3). Each host is read by `reader`, `read_host()` unless given (the change
    records' key gives `_host_at()`, 812 R7), and the unlisted installs found only with
    `discover`."""
    reader = reader or read_host
    path = home / HOSTS_FILE
    if not path.is_file():
        return None
    paths, excluded = host_list(path.read_text(encoding="utf-8"))
    rows: list[tuple[Path, str, dict | None]] = []
    mains: set[str] = set()
    for p in paths:
        if p in excluded:
            continue
        if _own_path(p, home):
            rows.append((p, "own", None))
            continue
        got = reader(p)
        if isinstance(got, str):
            rows.append((p, got, None))
            continue
        checkout = got["checkout"].resolve().as_posix()
        if _own_path(got["checkout"], home):
            rows.append((p, "own", None))
        elif checkout in mains:
            rows.append((p, "repeated", None))
        else:
            mains.add(checkout)
            rows.append((p, "read", got))
    known = {p.as_posix() for p in (*paths, *excluded)} | mains
    unlisted, discovery = _discover(home, known) if discover else (None, "unmeasured")
    return {"rows": rows, "excluded": excluded, "unlisted": unlisted, "discovery": discovery}


def hosts_figures(home: Path, since: dict | None) -> dict:
    """The `hosts` block (R6): what the listed host repos' records add up to, as counts and fixed
    words alone, apart from this repo's figures. `unmeasured` outside the plugin's own repo and
    with no list, having run nothing. `window` is what closed or stopped after this repo's last
    retrospective (`since`), by its commit time. Read-only: git reads in each host."""
    if not sdlc._own_repo(home):
        return {"state": "unmeasured", "why": OWN_ONLY_WHY}
    listed = _read_hosts(home)
    if listed is None:
        return {"state": "unmeasured", "why": NO_LIST_WHY}
    vocab = _vocabulary(home)
    states = Counter(state for _, state, _ in listed["rows"])
    ats = Counter(got["at"] for _, state, got in listed["rows"] if state == "read")
    whys = Counter(got["why"] for _, state, got in listed["rows"] if state == "read")
    hosts = []
    for _, state, got in listed["rows"]:
        if state == "read":
            hosts.append({
                "closed": [_host_safe(c, vocab) for c in got["closed"]],
                "dropped": [_host_safe(d, vocab) for d in got["dropped"]],
                "version": (got["version"] if sdlc.SEMVER_RE.match(str(got["version"] or ""))
                            else "unknown"),
                "keys": got["keys"] & vocab["key"],
                "templates": got["templates"] & vocab["template"],
            })  # fmt: skip
    edge = None
    if since:
        # GitHub's merge is later than the count, so a counted one's own time is when it was made.
        at = since.get("counted_at") or sdlc._git(home, "show", "-s", "--format=%cI", since["sha"])
        edge = _when(at)

    def after(at: str | None) -> bool:
        when = _when(at)
        return edge is None or (when is not None and when > edge)

    closed = [c for h in hosts for c in h["closed"]]
    dropped = [d for h in hosts for d in h["dropped"]]
    window = _pool([c for c in closed if after(c["close_at"])],
                   [d for d in dropped if after(d["drop_at"])], len(hosts))  # fmt: skip
    busiest = max(hosts, key=lambda h: len(h["closed"]), default=None)
    figures = {
        "state": "read",
        "read": {
            "listed": len(listed["rows"]),
            "read": len(hosts),
            "own": states["own"],
            "repeated": states["repeated"],
            "excluded": len(listed["excluded"]),
            "unreadable": {w: states[w] for w in UNREADABLE if states[w]},
            "at": {w: ats[w] for w in READ_AT},
            "local_why": {w: whys[w] for w in LOCAL_WHY if whys[w]},
            "unlisted": None if listed["unlisted"] is None else len(listed["unlisted"]),
            "discovery": listed["discovery"],
            "note": HOST_NOTE,
            "unmeasured": HOSTS_UNMEASURED,
            "dropped_names": 0,
        },
        "window": window,
        "all": _pool(closed, dropped, len(hosts)),
        "busiest": None
        if busiest is None
        else {
            "closed": len(busiest["closed"]),
            "by_way": _by_way_medians(busiest["closed"]),
        },  # fmt: skip
        # What setup last recorded (`SETUP_RECORDED_NOTE`), never compared with this plugin's.
        "versions": {
            "setup_recorded": dict(sorted(Counter(h["version"] for h in hosts).items())),
        },
        "surface": _host_surface(hosts),
    }
    words = set().union(*vocab.values())
    figures, dropped_names = _scrub(figures, words)
    figures["read"]["dropped_names"] = dropped_names
    return figures


def _hosts_text(hosts: dict | None) -> str:
    """`{{hosts}}` (R11): in the plugin's own repo, how many hosts were read of how many listed,
    the unreadable and the unlisted, the note, and the tables; outside it, one line."""
    if not hosts or hosts.get("why") == OWN_ONLY_WHY:
        return HOSTS_ELSEWHERE
    if hosts["state"] != "read":
        return f"Not measured: {hosts['why']} ({HOSTS_FILE})."
    r = hosts["read"]
    unread = sum(r["unreadable"].values())
    unlisted = "not known" if r["unlisted"] is None else str(r["unlisted"])
    where = (f" {r['at']['remote']} read at their remote-tracking base, {r['at']['local']} at "
             "their local base." if r["read"] else "")  # fmt: skip
    parts = [
        f"{r['read']} host repos read of {r['listed']} listed; {unread} couldn't be read; "
        f"{unlisted} installed repos not in the host list.{where} {HOST_NOTE}"
    ]
    if not r["read"]:
        return parts[0]
    w, a = hosts["window"], hosts["all"]
    parts.append(_table(
        ["Way", "Closed in the window", "Closed, all time"],
        [[WAY_NAMES[k], w["by_way"][k], a["by_way"][k]] for k in WAYS],
    ) + f"\n\nDropped: {w['dropped']} in the window, {a['dropped']} all time.")  # fmt: skip
    rows = [
        [k, g["changes"], g["median"]["stops"], _hm(g["median"]["elapsed"])]
        for k, g in a["metrics"]["groups"].items()
    ]
    if rows:
        parts.append("All time, by tier and way:\n\n" + _table(
            ["Tier and way", "Changes", "Median stops", "Median elapsed"], rows))  # fmt: skip
    parts.append(f"Factory-built changes, all time: {a['by_way']['factory']}.")
    v = hosts["versions"]
    parts.append(_table(["Setup last recorded at", "Hosts"],
                        [[k, n] for k, n in v["setup_recorded"].items()])
                 + f"\n\n{SETUP_RECORDED_NOTE}")  # fmt: skip
    return "\n\n".join(parts)


def cmd_hosts(root: Path, fetch: bool = False) -> int:
    """`sdlc.py hosts` (R10): each listed host's path and state, a read host's with where it was
    read (439), and each installed repo the list doesn't name, with the two lines to append,
    `<path>` to read it or `!<path>` to exclude it for good. Paths go to the terminal alone, never
    into a figure or a report. Writes nothing but, with `fetch` (`--fetch`, 439), each read
    host's remote-tracking base (`fetch_host()`), each host's outcome printed before the list is
    read again; a host that can't be fetched stops nothing."""
    home = sdlc.main_root(root)
    if not sdlc._own_repo(home):
        print(f"Hosts are {OWN_ONLY_WHY}; nothing is read here.")
        return 0
    listed = _read_hosts(home)
    if listed is None:
        print(f"No host list: write one path a line to {(home / HOSTS_FILE).as_posix()} (it may "
              "start empty) and rerun to see the installed repos it doesn't name.")  # fmt: skip
        return 0
    if fetch:
        for path, state, got in listed["rows"]:
            if state == "read":
                word = fetch_host(got["checkout"], got["trunk"])
                said = "fetched" if word == "fetched" else f"unfetched ({word})"
                print(f"{said}: {path.as_posix()}")
        listed = _read_hosts(home)
    print(f"Host list: {(home / HOSTS_FILE).as_posix()}")
    for path, state, got in listed["rows"]:
        where = "" if state != "read" else (
            " (at remote)" if got["at"] == "remote" else f" (at local: {got['why']})")  # fmt: skip
        print(f"{state}: {path.as_posix()}{where}")
    for path in listed["excluded"]:
        print(f"excluded: {path.as_posix()}")
    if listed["unlisted"] is None:
        print("unlisted: not known (claude plugin list couldn't be read)")
    for path in listed["unlisted"] or []:
        print(f"unlisted: {path}\n  to read it, append:\n    {path}\n"
              f"  to exclude it for good, append:\n    !{path}")  # fmt: skip
    return 0


# ---------------------------------------------------------------- what Claude Code offers (431)

HARNESS_SCHEMA = 1
HARNESS_NAME_RE = re.compile(r"^harness-(\d{4}-\d{2}-\d{2})\.json$")
HARNESS_TIMEOUT = 30  # seconds, for `--version`, `--help` and `plugin list`, each
HARNESS_PROBE_TIMEOUT = 120  # seconds, for the one paid `claude -p`
HARNESS_PROMPT = "Reply with the single word ok."
HARNESS_PROBE_ARGS = (
    "--output-format", "stream-json", "--verbose", "--max-turns", "1", "--strict-mcp-config",
)  # fmt: skip
# The snapshot's parts that hold names: the two `--help` gives, then the three a session's init
# event gives, under `session`.
HARNESS_CLI_KINDS = ("cli", "flags")
HARNESS_SESSION_KINDS = ("tools", "commands", "agents")
HARNESS_KINDS = (*HARNESS_CLI_KINDS, *HARNESS_SESSION_KINDS)
# A `docs/FEATURES.md` marker's kind, as written there, and the snapshot part it is looked up in.
MARKER_KINDS = {"cli": "cli", "flag": "flags", "tool": "tools", "command": "commands",
                "agent": "agents"}  # fmt: skip
MARKER_STATES = ("unevaluated", "keep", "wrap")
NO_SNAPSHOT_WHY = "no snapshot: run sdlc.py harness"
UNREADABLE_SNAPSHOTS_WHY = "no readable snapshot"
FEATURE_ENTRY_RE = re.compile(r"^- \*\*`([^`]+)`\*\*: (.+)$")
OVERLAPS_RE = re.compile(r"Overlaps: (.+?)\. Specified: ")
MARKER_RE = re.compile(rf"^`({'|'.join(MARKER_KINDS)}):([^`\s]+)` \(([a-z]+)\)$")


def help_parts(text: str) -> tuple[list | None, list | None, dict]:
    """(`cli`, `flags`, why) from `claude --help`, in Commander's layout: a block's rows are the
    lines indented exactly two spaces under its `Commands:` or `Options:` heading, a wrapped
    description deeper. A command is its row's first name (`plugin|plugins` is `plugin`); a flag
    each `--long` name in its row's spec, before the description. A block not found, or holding
    none, is None with its reason, never `[]`."""
    blocks: dict[str, list[str]] = {}
    current = None
    for line in text.splitlines():
        if line and not line[0].isspace():
            current = line.strip()[:-1] if line.rstrip().endswith(":") else None
            if current is not None:
                blocks.setdefault(current, [])
        elif current is not None and line.startswith("  ") and line[2:3].strip():
            blocks[current].append(re.split(r"\s{2,}", line.strip())[0])
    commands = sorted({row.split()[0].split("|")[0] for row in blocks.get("Commands", [])})
    flags = sorted({
        name for row in blocks.get("Options", []) if row.startswith("-")
        for name in re.findall(r"--[A-Za-z][\w-]*", row)
    })  # fmt: skip
    why: dict[str, str] = {}
    out: list = []
    for part, block, names in (("cli", "Commands", commands), ("flags", "Options", flags)):
        if block not in blocks:
            why[part] = f"help's {block} block not found"
        elif not names:
            why[part] = f"help's {block} block holds no rows"
        out.append(names or None)
    return out[0], out[1], why


def _claude_text(claude: str, args: list[str], cwd: Path, timeout: int) -> tuple[str | None, str]:
    """(stdout, why) of one `claude` call, with `host_env()`. A reason names the call's first
    words and the failure's kind alone, never a path."""
    said = " ".join(args[:3]) if args[0] != "-p" else "-p"
    try:
        out = subprocess.run(
            [claude, *args], capture_output=True, encoding="utf-8", errors="replace", cwd=cwd,
            env=sdlc.host_env(), timeout=timeout,
        )  # fmt: skip
    except subprocess.TimeoutExpired:
        return None, f"claude {said} timed out after {timeout}s"
    except OSError as e:
        return None, f"claude {said} failed: {type(e).__name__}"
    if out.returncode and args[0] != "-p":
        return None, f"claude {said} exited {out.returncode}"
    return out.stdout, ""


def _user_names() -> set[str]:
    """The user-level commands, skills and agents in the Claude config directory
    (`CLAUDE_CONFIG_DIR`, else `~/.claude`), by file and folder name and frontmatter `name:`: a
    probe drops each, so a snapshot names built-ins alone."""
    config = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    found: set[str] = set()
    for pattern in ("commands/**/*.md", "agents/**/*.md", "skills/*/SKILL.md"):
        for path in config.glob(pattern):
            found.add(path.parent.name if path.name == "SKILL.md" else path.stem)
            try:
                head = path.read_text(encoding="utf-8", errors="replace")[:2000]
            except OSError:
                continue
            m = re.search(r"^name:\s*['\"]?([^'\"\n]+?)['\"]?\s*$", head, re.M)
            if m:
                found.add(m.group(1))
    return found


def session_parts(event: dict, today: str, own: set[str]) -> tuple[dict, dict]:
    """(`session`, why) from a session's init event: `tools`, `commands` (its `slash_commands`
    and `skills` together, a leading `/` dropped) and `agents`, built-ins only: a name holding
    `:` (a plugin's), starting `mcp__` (a connector's) or in `own` (the user's) is dropped. A key
    the event lacks is None with its reason. No other key of the event is read."""

    def builtins(names: list) -> list[str]:
        kept = {str(n).lstrip("/") for n in names if isinstance(n, str)}
        return sorted(n for n in kept if n and ":" not in n and not n.startswith("mcp__")
                      and n not in own)  # fmt: skip

    session: dict = {"probed": today}
    why: dict[str, str] = {}
    lists = {k: event.get(k) for k in ("tools", "slash_commands", "skills", "agents")}
    lists = {k: v if isinstance(v, list) else None for k, v in lists.items()}
    commands = [*(lists["slash_commands"] or []), *(lists["skills"] or [])]
    for part, value, key in (
        ("tools", lists["tools"], "tools"),
        ("commands", None if lists["slash_commands"] is None and lists["skills"] is None
         else commands, "slash_commands or skills"),
        ("agents", lists["agents"], "agents"),
    ):  # fmt: skip
        session[part] = None if value is None else builtins(value)
        if value is None:
            why[part] = f"the init event has no {key}"
    return session, why


def _probe_session(claude: str, today: str) -> tuple[dict | None, dict]:
    """(`session`, why) from the one paid call: `claude -p` with `HARNESS_PROBE_ARGS`, from a
    fresh empty directory, read up to its first `system`/`init` event."""
    with tempfile.TemporaryDirectory(prefix="sdlc-harness-") as scratch:
        text, why = _claude_text(
            claude, ["-p", HARNESS_PROMPT, *HARNESS_PROBE_ARGS], Path(scratch),
            HARNESS_PROBE_TIMEOUT,
        )  # fmt: skip
    if text is None:
        return None, {"session": why}
    for line in text.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and (event.get("type"), event.get("subtype")) == (
            "system", "init",
        ):  # fmt: skip
            return session_parts(event, today, _user_names())
    return None, {"session": "claude -p printed no init event"}


def _plugin_parts(home: Path) -> tuple[list | None, str]:
    """Each `claude plugin list --json` row as `name`, `marketplace`, `version` and `enabled`
    alone, never its paths or scope; None with the reason's first words when it can't be read."""
    rows, why = sdlc._plugin_rows(home)
    if rows is None:
        return None, str(why).split(":")[0]
    out = []
    for row in rows:
        if isinstance(row, dict):
            name, _, market = str(row.get("id", "")).partition("@")
            out.append({"name": name, "marketplace": market or None,
                        "version": row.get("version"), "enabled": row.get("enabled")})  # fmt: skip
    return sorted(out, key=lambda r: (r["name"], r["marketplace"] or "")), ""


def cmd_harness(root: Path, probe: bool = False) -> int:
    """`sdlc.py harness` (431): what this Claude Code install offers, written to
    `.sdlc/reports/harness-<date>.json` in the main checkout, which ignores itself: the version,
    `--help`'s commands and flags, the plugin rows cut to four keys, and, with `probe` alone, the
    built-ins one paid `claude -p` session gets. A part that can't be read is null, its reason
    under `why`. One file a day: a rerun without `probe` keeps the day's `session`. Run by the
    person alone, never by a skill, the retrospective or the gate."""
    home = sdlc.main_root(root)
    claude = sdlc.shutil.which("claude")
    if not claude:
        print("Not recorded: no claude on PATH.")
        return 1
    today = date.today().isoformat()
    why: dict[str, str] = {}
    version_text, said = _claude_text(claude, ["--version"], home, HARNESS_TIMEOUT)
    version = next((t for t in (version_text or "").split() if sdlc.SEMVER_RE.match(t)), None)
    if version is None:
        why["claude"] = said or "claude --version printed no version"
    help_text, said = _claude_text(claude, ["--help"], home, HARNESS_TIMEOUT)
    if help_text is None:
        cli, flags = None, None
        why.update(cli=said, flags=said)
    else:
        cli, flags, read = help_parts(help_text)
        why.update(read)
    plugins, said = _plugin_parts(home)
    if plugins is None:
        why["plugins"] = said
    session, probed = _probe_session(claude, today) if probe else (None, {})
    why.update(probed)
    path = sdlc._reports_dir(home) / f"harness-{today}.json"
    if session is None and path.is_file():
        try:
            old = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            old = None
        if isinstance(old, dict) and isinstance(old.get("session"), dict):
            session = old["session"]
            old_why = old.get("why") if isinstance(old.get("why"), dict) else {}
            why.update({k: v for k, v in old_why.items() if k in HARNESS_SESSION_KINDS})
    record = {
        "schema": HARNESS_SCHEMA, "taken": today, "claude": version, "cli": cli, "flags": flags,
        "plugins": plugins, "session": session, "why": why,
    }  # fmt: skip
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Recorded {sdlc.REPORTS}/{path.name}: Claude Code {version or 'unknown'}.")
    for part, reason in why.items():
        print(f"{part}: {reason}")
    if probe and "session" in probed:
        return 1
    return 0


def _snapshots(home: Path) -> tuple[list[tuple[str, dict]], list[str]]:
    """Every readable snapshot under `.sdlc/reports/`, oldest first by the date in its name, and a
    problem for each that won't load or isn't `schema` 1. Reads files alone."""
    reports = home / sdlc.REPORTS
    found, problems = [], []
    paths = sorted(reports.glob("harness-*.json")) if reports.is_dir() else []
    for path in paths:
        m = HARNESS_NAME_RE.match(path.name)
        if not m:
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError, UnicodeDecodeError):
            data = None
        if not isinstance(data, dict) or data.get("schema") != HARNESS_SCHEMA:
            problems.append(f"{sdlc.REPORTS}/{path.name}: not a readable harness snapshot, skipped")
            continue
        found.append((m.group(1), data))
    return found, problems


def _kind_names(snapshot: dict | None, kind: str) -> set[str] | None:
    """A snapshot's names of one kind, None when it has none to give (null, or no session)."""
    if snapshot is None:
        return None
    side = snapshot if kind in HARNESS_CLI_KINDS else snapshot.get("session")
    value = side.get(kind) if isinstance(side, dict) else None
    return {str(n) for n in value} if isinstance(value, list) else None


def overlap_markers(text: str) -> tuple[list[tuple[str, str, str, str]], list[str]]:
    """Each overlap marker in `docs/FEATURES.md`'s text as (feature, kind, name, state), and a
    problem for each the grammar refuses: an entry's ``Overlaps: `<kind>:<name>` (<state>)``,
    comma-separated, ending `.` right before `Specified:`, its kind one of `MARKER_KINDS` and its
    state one of `MARKER_STATES`, no built-in twice on one entry. The one reader of it."""
    rows: list[tuple[str, str, str, str]] = []
    problems: list[str] = []
    for line in text.splitlines():
        entry = FEATURE_ENTRY_RE.match(line)
        if not entry or "Overlaps:" not in entry.group(2):
            continue
        feature = entry.group(1)
        clause = OVERLAPS_RE.search(entry.group(2))
        if not clause:
            problems.append(f"{feature}: its Overlaps: clause doesn't end right before Specified:")
            continue
        seen: set[tuple[str, str]] = set()
        for part in clause.group(1).split(","):
            m = MARKER_RE.match(part.strip())
            if not m or m.group(3) not in MARKER_STATES:
                problems.append(f"{feature}: {part.strip()!r} isn't `<kind>:<name>` (<state>)")
                continue
            if (m.group(1), m.group(2)) in seen:
                problems.append(f"{feature}: {m.group(1)}:{m.group(2)} is named twice")
                continue
            seen.add((m.group(1), m.group(2)))
            rows.append((feature, m.group(1), m.group(2), m.group(3)))
    return rows, problems


def _seeded(home: Path) -> set[str]:
    """Every register entry's `Evaluates:` line, backticks stripped and spaces collapsed: a key
    line, never a title."""
    out = set()
    for entry in sdlc.inbox_entries(home):
        said = entry["fields"].get("Evaluates")
        if said:
            out.add(" ".join(said.replace("`", "").split()))
    return out


def _overlaps(home: Path, newest: dict, probed: dict | None) -> tuple[list, list, list[str]]:
    """(overlaps, wraps, problems) in the plugin's own repo: each marker with its presence in the
    newest snapshot that has its kind (`probed` for a session kind), an evaluate proposal for an
    `unevaluated` one present and not already seeded, and each `wrap` with `elsewhere`
    `unmeasured`: one install can't show every host's."""
    try:
        text = (home / "docs" / "FEATURES.md").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return [], [], ["docs/FEATURES.md couldn't be read for its overlap markers"]
    markers, problems = overlap_markers(text)
    seeded = _seeded(home)
    overlaps, wraps = [], []
    for feature, kind, name, state in markers:
        part = MARKER_KINDS[kind]
        names = _kind_names(newest if part in HARNESS_CLI_KINDS else probed, part)
        present = None if names is None else name in names
        built_in = f"{kind}:{name}"
        row = {"feature": feature, "built_in": built_in, "state": state, "present": present}
        if state == "unevaluated" and present and f"{built_in} against {feature}" not in seeded:
            row["propose"] = f"Evaluate {built_in} against {feature}"
        overlaps.append(row)
        if state == "wrap":
            wraps.append({"feature": feature, "built_in": built_in, "present": present,
                          "elsewhere": "unmeasured"})  # fmt: skip
    return overlaps, wraps, problems


def harness_figures(home: Path) -> tuple[dict, list[str]]:
    """(`retro()`'s `harness`, problems) (431): the newest snapshot against the one before it, the
    names that appeared and disappeared per kind, the session kinds compared between the two
    newest snapshots that have a `session`, a kind null on either side `unmeasured`; in the
    plugin's own repo, the overlap markers and wraps. Reads files alone, never runs `claude`."""
    snaps, problems = _snapshots(home)
    if not snaps:
        why = UNREADABLE_SNAPSHOTS_WHY if problems else NO_SNAPSHOT_WHY
        return {"state": "unmeasured", "why": why}, problems
    (newest_day, newest), before = snaps[-1], (snaps[-2] if len(snaps) > 1 else None)
    with_session = [s for s in snaps if isinstance(s[1].get("session"), dict)]
    probed = with_session[-1] if with_session else None
    probed_before = with_session[-2] if len(with_session) > 1 else None
    appeared: dict[str, list[str]] = {}
    disappeared: dict[str, list[str]] = {}
    unmeasured: list[str] = []
    for kind in HARNESS_KINDS:
        now_side, old_side = (
            (newest, before[1] if before else None)
            if kind in HARNESS_CLI_KINDS
            else (probed[1] if probed else None, probed_before[1] if probed_before else None)
        )
        now = _kind_names(now_side, kind)
        old = _kind_names(old_side, kind) if old_side is not None else now
        if now is None or old is None:
            unmeasured.append(kind)
            continue
        appeared[kind], disappeared[kind] = sorted(now - old), sorted(old - now)
    figures = {
        "state": "read",
        "newest": newest_day,
        "before": before[0] if before else None,
        "probed": {"newest": probed[0] if probed else None,
                   "before": probed_before[0] if probed_before else None},
        "claude": {"from": before[1].get("claude") if before else None,
                   "to": newest.get("claude")},
        "appeared": appeared,
        "disappeared": disappeared,
        "unmeasured": unmeasured,
    }  # fmt: skip
    if sdlc._own_repo(home):
        overlaps, wraps, bad = _overlaps(home, newest, probed[1] if probed else None)
        figures.update(overlaps=overlaps, wraps=wraps)
        problems += bad
    else:
        figures.update(overlaps={"state": "unmeasured", "why": OWN_ONLY_WHY},
                       wraps={"state": "unmeasured", "why": OWN_ONLY_WHY})  # fmt: skip
    return figures, problems


def _harness_text(harness: dict | None) -> str:
    """The *What Claude Code offers* line: the version move between the two newest snapshots, the
    built-ins that appeared or disappeared by kind, and the kinds unmeasured. Never a plugin."""
    if not harness:
        return ""
    if harness["state"] != "read":
        return f"- What Claude Code offers: not measured ({harness['why']})."
    c = harness["claude"]
    if harness["before"] is None:
        head = (f"- What Claude Code offers: one snapshot ({harness['newest']}), nothing to "
                f"compare; Claude Code {c['to'] or 'unknown'}")  # fmt: skip
    else:
        moved = (
            "unchanged"
            if c["from"] == c["to"]
            else f"{c['from'] or 'unknown'} to {c['to'] or 'unknown'}"
        )
        head = (f"- What Claude Code offers, {harness['newest']} against {harness['before']}: "
                f"Claude Code {moved}")  # fmt: skip
    said = []
    for kind in HARNESS_KINDS:
        if kind in harness["unmeasured"]:
            continue
        new, gone = harness["appeared"][kind], harness["disappeared"][kind]
        if new or gone:
            bits = ([f"appeared {', '.join(new)}"] if new else []) + (
                [f"gone {', '.join(gone)}"] if gone else []
            )
            said.append(f"{kind}: {'; '.join(bits)}")
    if harness["before"] is not None or said:
        head += "; " + ("; ".join(said) if said else "no built-in appeared or went")
    if harness["unmeasured"]:
        head += f"; unmeasured: {', '.join(harness['unmeasured'])}"
    return head + "."


# ---------------------------------------------------------------- the insights (189)

# The pillars the synthesis questions are asked on, in the guide's order (`guide/insights.md`).
INSIGHT_PILLARS = ("Value", "Speed", "Quality", "Autonomy", "Cost", "Simplicity", "Tradeoffs")
# The one answer shape, fixed here, never by a guide a host could reword: `agents/insight.md`
# returns it, the skill writes it to the draft, `insight_answers()` reads it back.
INSIGHT_FIELDS = ("Headline", "Evidence", "Recommendation", "Disposition")
# A Disposition's kinds: `seed <entry id>`, `intent: <title>`, `dropped: <reason>`, `none: <why>`.
INSIGHT_KINDS = ("seed", "intent", "dropped", "none")
# The paths in `retro()`'s output each pillar's question is given, and nothing else (189 R3): every
# bundle also gets its pillar's scorecard rows (Tradeoffs all of them), `process.window` and
# `process.underneath`. None names `product.evidence`, `architecture.host` or `tests`: a host
# command's output never reaches an agent (R4). `surface` is the plugin's own repo's alone. Every
# bundle also gets `hosts.state`, `hosts.why` and `hosts.read` (`INSIGHT_EVERY`), and its pillar's
# slice of the other repos' counts (208 R13).
INSIGHT_DATA: dict[str, tuple[str, ...]] = {
    "Value": (
        "work_mix", "time_to_users", "follow_through", "direction.milestones", "hosts.all",
        "hosts.versions",
    ),
    "Speed": (
        "process.cycle", "process.lead", "process.throughput", "process.time", "process.wip",
        "process.capacity", "by_way", "pipeline.gates", "pipeline.landing",
        "hosts.window.by_way", "hosts.window.metrics", "hosts.busiest",
    ),
    "Quality": (
        "process.escapes", "process.rework", "process.review_sources", "rework_questions", "bugs",
        "pipeline.red_gate", "pipeline.depth", "pipeline.unreviewed", "architecture", "nits",
        "hosts.window.escapes", "hosts.window.dropped_at", "spec",
    ),
    "Autonomy": (
        "autonomy", "process.response", "metrics.extra", "metrics.prompts", "hosts.window.prompts",
    ),
    "Cost": (
        "cost", "spend", "metrics.groups", "metrics.captured", "metrics.uncaptured",
        "metrics.coverage", "metrics.missing_because", "hosts.window.metrics",
    ),
    "Simplicity": (
        "simplicity.workarounds", "simplicity.subtraction", "surface", "prose", "hosts.surface",
    ),
    "Tradeoffs": ("work_mix", "time_to_users", "follow_through", "hosts.all"),
}  # fmt: skip
# Another pillar's scorecard rows a pillar's bundle also gets, by `(pillar, figure)`: Autonomy's
# escape rates by way, counted by report date, are never read without the rate by closing window
# (815).
INSIGHT_ROWS = {("Autonomy", CLOSING_FIGURE)}
# The paths every bundle carries, whatever its pillar.
INSIGHT_EVERY = ("process.window", "process.underneath", "hosts.state", "hosts.why", "hosts.read")
# Under a path a bundle names, what it never carries: the host's indicator rows.
INSIGHT_LEFT_OUT = ("architecture.host",)
# The host commands `retro --insights` empties before it counts, so none of them runs (R4).
HOST_COMMANDS = ("evidence", "indicators", "test_times")


def _question_blocks(text: str) -> list[tuple[str | None, int, str, str]]:
    """A question doc's heading blocks, in order, from `doc_units()`: each as `(the ## title above
    it, None for a ## itself; its level; its title; its text)`, a `- **lead**` bullet's block
    folded into the heading block above it."""
    out: list[list] = []
    top: str | None = None
    for key, block in sdlc.doc_units(text):
        if key == "#":
            continue
        first, _, rest = block.partition("\n")
        m = sdlc.HEADING_RE.match(first)
        if not m:  # a bullet's block, which belongs to the heading above it
            if out:
                out[-1][3] += "\n" + block
            continue
        level, title = len(m.group(1)), first[m.end() :].strip()
        if level == 2:
            top = title
        out.append([None if level == 2 else top, level, title, rest])
    return [(a, b, c, d.strip()) for a, b, c, d in out]


def insight_questions(home: Path, cfg: dict) -> tuple[list[dict], list[str]]:
    """The synthesis questions this retrospective asks (189 R2), each with its `title`, `pillar`
    and `question`, in the guide's pillar order, and what is wrong with the repo's doc. The guide's
    `##` per pillar comes first; then the repo's `[docs] insights`, block by block: a pillar's
    `##` holding text replaces its question, one without only places what follows, a `###` under a
    pillar's `##` adds a question on that pillar's figures, and any other `##` (or a `###` under
    one) adds one on the tradeoffs'. A second question with a title already asked is a problem,
    and dropped."""
    guide = (sdlc.GUIDE_DIR / sdlc.GUIDES["insights"]).read_text(encoding="utf-8")
    asked = {p: [{"title": p, "pillar": p, "question": ""}] for p in INSIGHT_PILLARS}
    for _, level, title, text in _question_blocks(guide):
        if level == 2 and title in asked:
            asked[title][0]["question"] = text
    rel = cfg["docs"].get("insights")
    path = home / rel if rel else None
    problems: list[str] = []
    seen = set(INSIGHT_PILLARS)
    if path and path.is_file():
        for top, level, title, text in _question_blocks(path.read_text(encoding="utf-8")):
            if level == 2 and title in INSIGHT_PILLARS:
                if text:
                    asked[title][0]["question"] = text
                continue
            if not text:
                continue  # a heading alone only places what follows
            if title in seen:
                problems.append(f"{rel}: the question {title!r} is asked twice; the second is "
                                "dropped")  # fmt: skip
                continue
            seen.add(title)
            pillar = top if level > 2 and top in INSIGHT_PILLARS else "Tradeoffs"
            asked[pillar].append({"title": title, "pillar": pillar, "question": text})
    return [q for p in INSIGHT_PILLARS for q in asked[p]], problems


def _pick(out: dict, path: str) -> tuple[bool, object]:
    """`out`'s value at a dotted `path`, and whether it is there."""
    node: object = out
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            return False, None
        node = node[part]
    return True, node


def _put(into: dict, path: str, value: object) -> None:
    """Set `into`'s value at a dotted `path`, making the dicts above it."""
    *parents, last = path.split(".")
    for part in parents:
        into = into.setdefault(part, {})
    into[last] = value


def insight_bundles(out: dict, questions: list[dict], own: bool) -> list[dict]:
    """Each question with its `data`: the paths of `retro()`'s (lean) output `INSIGHT_DATA` names
    for its pillar, less `INSIGHT_LEFT_OUT`, its pillar's scorecard rows (every row for
    Tradeoffs) and those `INSIGHT_ROWS` gives it, and `INSIGHT_EVERY`'s paths. `surface` only
    when `own`, the plugin's own repo. Pure."""
    rows = (out.get("scorecard") or {}).get("rows") or []
    bundles = []
    for q in questions:
        data: dict = {}
        for path in (*INSIGHT_EVERY, *INSIGHT_DATA[q["pillar"]]):
            found, value = _pick(out, path)
            if not found or (path == "surface" and not own):
                continue
            # A copy without what is left out beneath it: `architecture` without its `host`.
            drop = {
                x.removeprefix(path + ".") for x in INSIGHT_LEFT_OUT if x.startswith(path + ".")
            }
            if drop and isinstance(value, dict):
                value = {k: v for k, v in value.items() if k not in drop}
            _put(data, path, value)
        mine = [r for r in rows if q["pillar"] == "Tradeoffs" or r["pillar"] == q["pillar"]
                or (q["pillar"], r["figure"]) in INSIGHT_ROWS]  # fmt: skip
        data["scorecard"] = {"rows": mine}
        bundles.append({**q, "data": data})
    return bundles


FIELD_RE = re.compile(rf"^({'|'.join(INSIGHT_FIELDS)}):[ \t]*(.*)$")
DISPOSITION_RE = re.compile(r"^(?:seed\s+(\S+)|(?:intent|dropped|none):\s*\S.*)$")


def insight_answers(
    text: str, questions: list[dict], register: set[str]
) -> tuple[list[dict], list[str]]:
    """The answers an insights draft holds (189 R6), in `questions`' order, and every problem with
    it: a title no question has, one answered twice, a question not answered, a field missing or
    empty, a Disposition of no known kind, or a `seed` naming no id in `register`. The draft is a
    `## <title>` block per question, each field a `<Field>: ` line running to the next field's.
    Pure."""
    blocks: list[tuple[str, dict[str, list[str]]]] = []
    field: list[str] | None = None
    for line in text.splitlines():
        if line.startswith("## "):
            blocks.append((line[3:].strip(), {}))
            field = None
        elif blocks and (m := FIELD_RE.match(line)):
            field = blocks[-1][1].setdefault(m.group(1), [])
            field.append(m.group(2))
        elif field is not None:
            field.append(line)
    known = {q["title"]: q for q in questions}
    got: dict[str, dict] = {}
    problems: list[str] = []
    for title, fields in blocks:
        if title not in known:
            problems.append(f"insights: {title!r} is not a question this retrospective asks")
            continue
        if title in got:
            problems.append(f"insights: {title!r} is answered twice")
            continue
        said = {f: " ".join(" ".join(fields.get(f, [])).split()) for f in INSIGHT_FIELDS}
        problems += [f"insights: {title!r} has no {f}" for f in INSIGHT_FIELDS if not said[f]]
        d = said["Disposition"]
        if d and not (m := DISPOSITION_RE.match(d)):
            problems.append(f"insights: {title!r}: Disposition {d!r} is none of seed <id>, "
                            "intent: <title>, dropped: <reason>, none: <why>")  # fmt: skip
        elif d and m.group(1) and m.group(1) not in register:
            problems.append(f"insights: {title!r}: Disposition names seed {m.group(1)}, which the "
                            "register doesn't hold")  # fmt: skip
        got[title] = {**known[title], **{f.lower(): v for f, v in said.items()}}
    problems += [f"insights: {t!r} is not answered" for t in known if t not in got]
    return [got[t] for t in known if t in got], problems


def _draft_answers(
    home: Path, cfg: dict, day: date, entries: list[dict]
) -> tuple[list[dict] | None, list[str]]:
    """The answers in `day`'s insights draft, against this retrospective's questions and the
    register's `entries`; None, with no problem, when there is no draft."""
    path = home / insights_rel(day)
    if not path.is_file():
        return None, []
    questions, _ = insight_questions(home, cfg)
    ids = {e["id"] for e in entries if e["id"]}
    return insight_answers(path.read_text(encoding="utf-8"), questions, ids)


def _lean_out(out: dict, metrics: bool) -> dict:
    """`retro()`'s output as `retro` prints it: each change's own numbers only with `metrics`."""
    out["changes"], out["dropped"] = (
        sdlc._lean(out["changes"], metrics),
        sdlc._lean(out["dropped"], metrics),
    )
    if not metrics:  # each change's own spend, as its `metrics` are: the summary stays
        out["spend"] = {k: v for k, v in out["spend"].items() if k != "changes"}
        agents = out["spend"].get("agents")
        if isinstance(agents, dict):
            out["spend"]["agents"] = {k: v for k, v in agents.items() if k != "changes"}
        out["cost"] = {k: v for k, v in out["cost"].items() if k != "changes"}
        out["pipeline"] = {k: v for k, v in out["pipeline"].items() if k != "changes"}
        out["spec"] = {k: v for k, v in out["spec"].items() if k != "changes"}
    return out


@_memoised
def retro_insights(home: Path, cfg: dict, today: date | None = None) -> dict:
    """`retro --insights` (189 R3, R4): each question `insight_questions()` gives, with its
    figures (`insight_bundles()`), and `problems`, the question doc's. The figures are `retro()`'s
    with every host command list emptied, so none runs and no output of one is in a bundle.
    Read-only."""
    quiet = {**cfg, "retro": {**cfg["retro"], **{k: [] for k in HOST_COMMANDS}}}
    out = _lean_out(retro(home, quiet, today), metrics=False)
    out = json.loads(json.dumps(out, default=str))  # what an agent is shown, as `retro` prints it
    questions, problems = insight_questions(home, cfg)
    return {
        "questions": insight_bundles(out, questions, sdlc._own_repo(home)),
        "problems": problems,
    }


def cmd_retro(
    root: Path, metrics: bool = False, report: bool = False, insights: bool = False
) -> int:
    """The retrospective's counts as JSON, each change's measured numbers only with `metrics`
    (their medians are always there), or with `report` the report `retro-commit` would write, as
    Markdown, or with `insights` each synthesis question and its figures (`retro_insights()`).
    Writes nothing but, in the JSON run, the test times' reading the report renders
    (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7), and, where
    its failure figures or its saved questions find the change records' file stale, that file
    (`_records_for()`, 812 R11, 813 R9).
    It reads nothing outside the repo but, in the plugin's own repo with a host list, the listed
    host repos' history, by git reads alone (`hosts_figures()`, `_records_hosts()`)."""
    home = sdlc.main_root(root)
    cfg, _, parsed = sdlc.load_config(home)
    if report:
        # A draft there is previewed as `retro-commit` would render it; nothing is written.
        answers, _ = _draft_answers(home, cfg, date.today(), sdlc.inbox_entries(home))
        experience, _ = _draft_experience(home, date.today())
        print(retro_report(home, cfg, date.today(), answers, experience), end="")
        return 0 if parsed else 1
    if insights:
        print(json.dumps(retro_insights(home, cfg), indent=2, ensure_ascii=False))
        return 0 if parsed else 1
    cases: list[dict] = []
    counted = retro(home, cfg, cases=cases)
    _keep_tests(home, counted["tests"]["times"], date.today())
    _keep_cases(home, cases, date.today())
    out = _lean_out(counted, metrics)
    print(json.dumps(out, indent=2, ensure_ascii=False, default=str))
    return 0 if parsed else 1


# ---------------------------------------------------------------- tune: each key and its figures

# The keys that decide what a review or a gate checks (561): changing one can change it, which the
# model judges and the person sees; never a claim that a given edit does.
GUARDS_REVIEW = frozenset({
    "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
    "commands.build_when", "docs.review", "docs.policy", "docs.context", "docs.reviewed",
    "review.sensitive", "review.irreversible", "cases.scope", "cases.run",
})  # fmt: skip
LAND_REST_NOTE = (
    "round_check is set and this isn't: a round check's gate is never reused, so a landing's gate "
    "runs check whole"
)
SENSITIVE_NOTE = (
    "no path is listed, so every factory run reviews at full depth: a first entry deepens the "
    "changes touching it and gives every other run the light depth"
)


def _tune_notes(home: Path, cfg: dict) -> dict[str, str]:
    """The facts two keys' values don't show, by key (561 R10), each only while it holds."""
    notes = {}
    if cfg["commands"]["round_check"] and not cfg["commands"]["land_rest"]:
        notes["commands.land_rest"] = LAND_REST_NOTE
    if not cfg["review"]["sensitive"] and sdlc.factory_enabled(home)[0]:
        notes["review.sensitive"] = SENSITIVE_NOTE
    return notes


# The figures no record holds (561 R5), by the key each would sit under, None for `overall`: each
# its name and why, said whether or not the repo has a history.
NEVER_RECORDED = (
    ("commands.check", "a builder's own check runs, seconds",
     "no record times a check the builder runs in its own session"),
    ("commands.check", "ship's own run of check, seconds",
     "ship runs it in its session, and only its pass is recorded"),
    ("commands.build", "ship's own run of build, seconds",
     "ship runs the slow gate in its session, and nothing times it"),
    (None, "slot waits per command, seconds",
     "a wait names its step, `command` for any an agent ran, never which command waited"),
)  # fmt: skip


def _tune_row(figure: str, value: object, n: int | None, of: str, why: str) -> dict:
    """One figure of `tune` (561 R2): its value, the `n` it was taken over and what `n` counts;
    or, with nothing to take it over, null and `why`, never a 0."""
    if n and value is not None:
        return {"figure": figure, "value": value, "n": n, "of": of}
    return {"figure": figure, "value": None, "n": 0, "unmeasured": why}


def _tune_window(home: Path, trunk: str | None) -> list[dict]:
    """The last `ARCH_LOOKBACK` closed changes, across retrospectives (561 R7): listed first, then
    read from the `Close` before them, so a long history isn't read whole."""
    listed = sdlc.closed_changes(home, None, trunk, read=False)
    before = listed[-ARCH_LOOKBACK - 1]["close_sha"] if len(listed) > ARCH_LOOKBACK else None
    return sdlc.closed_changes(home, before, trunk)


def _host_rows(home: Path, cfg: dict) -> dict[str, list[dict]]:
    """The three host commands only `retro` runs (561 R6): the indicator rows the last
    retrospective's report holds, each `[name, unit, value]`, one that doesn't read left out; the
    other two have none."""
    since = sdlc.last_retrospective(home, cfg["git"]["base"])
    found = _last_rows(home, since)["indicators"]
    rows = [[name, unit, v] for (name, unit), v in found.items() if v is not None]
    why = {
        key: f"retro.{key} is unset" if not cfg["retro"][key]
        else "a retrospective runs it, and no report keeps what it printed"
        for key in HOST_COMMANDS
    }  # fmt: skip
    if cfg["retro"]["indicators"]:
        why["indicators"] = (
            "the last retrospective's report holds no indicator row" if since
            else "no retrospective has run it yet"
        )  # fmt: skip
    return {
        "retro.indicators": [_tune_row("the last retrospective's indicators", rows, len(rows),
                                       "rows", why["indicators"])],
        "retro.evidence": [_tune_row("what it printed", None, 0, "", why["evidence"])],
        "retro.test_times": [_tune_row("test times", None, 0, "", why["test_times"])],
    }  # fmt: skip


def _tune_figures(
    home: Path, cfg: dict, changes: list[dict], pipe: dict
) -> tuple[dict[str, list[dict]], list[dict]]:
    """Every row of `tune`, by key, and the `overall` ones (561 R3 to R6): picked from `pipe`
    (`_pipeline()`'s, with no window before), `metrics_summary()` and `lead_view()`, never worked
    out again, but the hand gate's, read from each change's own record. A figure of the history's
    is unmeasured with the one reason when there is no base branch or no closed change."""
    trunk = cfg["git"]["base"]
    gone = None
    if not changes:
        based = sdlc.trunk_refusal(home, trunk, cfg["git"]["base_source"])
        gone = based or "no change has closed here yet"

    def row(figure: str, value: object, n: int | None, of: str, why: str) -> dict:
        return _tune_row(figure, value, n, of, gone or why)

    def spread(figure: str, got: dict, of: str, why: str) -> dict:
        return row(figure, {k: got[k] for k in ("median", "p85")}, got["n"], of, why)

    def cores(figure: str, step: str) -> dict:
        got = pipe["use"]["steps"].get(step) or {"cores": None, "share": None, "changes": 0}
        known = got["cores"] is not None and got["share"] is not None
        value = {k: got[k] for k in ("cores", "share", "ratio")} if known else None
        return row(figure, value, got["changes"], "changes",
                   f"no factory change recorded what its {step} step used")  # fmt: skip

    def touching(key: str) -> dict:
        listed = cfg["review"][key]
        paths = [sdlc.change_paths(home, c) for c in changes] if listed else []
        touched = sum(bool(sdlc.risk_paths(p, listed)) for p in paths)
        value = {"changes": touched, "share": _share(touched, len(changes))} if listed else None
        return row("changes touching the list as set now", value, len(changes), "changes",
                   f"review.{key} is empty, so no change can touch it")  # fmt: skip

    gates, gated = pipe["gates"]["window"], pipe["landing"]["gated"]
    hand = [a for c in changes for a in sdlc.run_records.read_gate_attempts(
        _records_at(home, c)[0](sdlc.run_records.HAND_GATE.as_posix()) or "")]  # fmt: skip
    timed = {
        "round gate": gates["round"], "landing gate": gates["land"],
        "hand gate": _gate_figure([(a, None) for a in hand]),
        "round check": gates["round_check"],
    }  # fmt: skip

    def gate(name: str) -> list[dict]:
        return [
            spread(f"{name}, seconds", timed[name]["seconds"], "attempts",
                   f"no {name} attempt recorded its seconds"),
            spread(f"{name}, slot wait in seconds", timed[name]["wait"], "attempts",
                   f"no {name} attempt recorded a wait"),
        ]  # fmt: skip

    checked, depth, saved = pipe["round_check"], pipe["depth"], gated["saved_s"]
    kinds = {k: v for k, v in gated["kinds"].items() if k != "n"}
    slow = cores("slow gate at a landing, cores used against its share", "build")
    keys = {
        "commands.check": [
            *gate("round gate"), *gate("landing gate"), *gate("hand gate"),
            cores("gate, cores used against its share", "gate"),
        ],
        "commands.round_check": [
            *gate("round check"),
            row("changes a landing's gate put back after a round check",
                {"changes": checked["missed"], "rate": checked["rate"]}, checked["n"], "changes",
                "no landed change's round gate ran a round check"),
        ],
        "commands.land_rest": [
            row("landings by how they were gated", kinds, gated["kinds"]["n"], "landings",
                "the factory landed no change"),
            *(row(f"{name} at a landing, median seconds", gated["seconds"][name]["median"],
                  gated["seconds"][name]["n"], "attempts", f"no landing's gate ran {name}")
              for name in ("check", "land_rest")),
            row("seconds saved by reusing round gates, an estimate", saved["estimate"], saved["n"],
                "landings", "no landing reused a round's gate" if not saved["n"]
                else "no landing's gate ran whole, so there is nothing to compare with"),
        ],
        "commands.build": [slow],
        "commands.build_when": [slow],
        "review.sensitive": [
            row("factory runs by the depth they reviewed at",
                {"full": depth["full"], "light": depth["light"], "full_share": depth["share"]},
                depth["n"], "changes", "no factory change recorded its depth"),
            touching("sensitive"),
        ],
        "review.irreversible": [touching("irreversible")],
        **_host_rows(home, cfg),
    }  # fmt: skip
    summary = metrics_summary(changes, cfg["metrics"]["stop_allowance"])
    keys["metrics.stop_allowance"], within = _group_rows(changes, summary, row)
    overall = [*_lead_rows(lead_view(changes), row), *_wait_rows(pipe, spread, row), *within]
    for key, figure, why in NEVER_RECORDED:
        (keys[key] if key else overall).append(_tune_row(figure, None, 0, "", why))
    return keys, overall


def _group_rows(changes: list[dict], summary: dict, row) -> tuple[list[dict], list[dict]]:
    """`metrics_summary()`'s rows for `tune`, by tier and way: the stops against their target,
    and, for `overall`, the prompts, the stops beyond the approvals and the rework within a
    change. Each `n` counts the changes holding the figure, never the group's size."""
    held: dict[str, list[dict]] = {}
    for c in changes:
        if (c.get("metrics") or {}).get("totals"):
            held.setdefault(_summary_group(c), []).append(c["metrics"])
    none = "no closed change's numbers hold it"
    stops, first, rework = [], [], []
    for name, g in summary["groups"].items():
        ms, median = held[name], g["median"]
        stops.append(row(
            f"stops against their target, {name}",
            None if median["stops"] is None
            else {"stops": median["stops"], "target": g["target"], "over": median["over"]},
            sum(isinstance(m["totals"].get("stops"), int) for m in ms), "changes", none,
        ))  # fmt: skip
        first.append(row(
            f"every stage first time, {name}", g["in_change"]["all_first"],
            sum(bool((m.get("happy") or {}).get("of")) for m in ms), "changes", none,
        ))  # fmt: skip
        rework.append(row(
            f"rework within a change, {name}, medians", g["in_change"]["rework"],
            sum(bool(m.get("rework")) for m in ms), "changes", none,
        ))  # fmt: skip
    prompts, extra = summary["prompts"], summary["extra"]
    asked = {k: sum(p[k] for p in prompts["names"].values()) for k in ("asked", "rejected")}
    return stops or [row("stops against their target", None, 0, "", none)], [
        row("tool prompts", asked, prompts["recorded"], "changes", none),
        row("stops beyond a change's approvals, by kind",
            {k: v["count"] for k, v in extra["kinds"].items()}, extra["recorded"], "changes", none),
        *(first or [row("every stage first time", None, 0, "", none)]),
        *(rework or [row("rework within a change, medians", None, 0, "", none)]),
    ]  # fmt: skip


def _lead_rows(lead: dict, row) -> list[dict]:
    """`lead_view()`'s rows for `tune`: the lead time by way, `unknown` only when a change has it,
    and each part's share of it, then each cause's of the idle time and of a ready change's wait."""
    none = "no closed change's Sdlc-Lead line holds it"
    rows = [
        row(f"lead time, {way}, minutes", {k: got[k] for k in ("median", "p85")}, got["n"],
            "changes", none)
        for way, got in lead["ways"].items() if got["n"] or way != "unknown"
    ]  # fmt: skip
    for said, names, shares in (
        ("share of lead time", LEAD_NAMES, lead["shares"]),
        ("share of idle time", IDLE_NAMES, lead["idle_causes"]),
        ("share of a ready change's wait", READY_NAMES, lead["ready_causes"]),
    ):
        for key, name in names.items():
            got = shares.get(key) or {"share": None, "changes": 0}
            rows.append(row(f"{said}, {name}", got["share"], got["changes"], "changes", none))
    return rows


def _wait_rows(pipe: dict, spread, row) -> list[dict]:
    """The factory changes' waits for the machine, by step and by cause, and their red round
    gates, for `tune`. A change that recorded no wait is no wait of 0."""
    machine, red = pipe["machine"], pipe["red_gate"]
    why = "no factory change recorded a wait for the machine"
    built = sum(1 for c in pipe["changes"] if c["gates"]["round"])
    return [
        *(spread(f"waits for the machine, {step}, seconds", got["seconds"], "rows", why)
          for step, got in machine["steps"].items()),
        row("waits for the machine by cause, seconds",
            {**machine["seconds"], "dominant": machine["dominant"]}, machine["changes"], "changes",
            why),
        row("red round gates", {k: red[k] for k in ("red", "builds", "rate")}, built, "changes",
            "no factory change recorded a round gate"),
    ]  # fmt: skip


@_memoised
def tune(home: Path, cfg: dict) -> dict:
    """Each config key with its value, its default, whether the host's file sets it, and the
    figures the repo's history holds for it (561), for `/sdlc:setup tune`. It proposes, ranks and
    scores nothing. Read-only: git reads and files alone, no host command, no network."""
    data = sdlc._config_data(home)[0] or {}
    notes = _tune_notes(home, cfg)
    changes = _tune_window(home, cfg["git"]["base"])
    pipe = _pipeline(home, changes, None)
    figures, overall = _tune_figures(home, cfg, changes, pipe)
    keys = []
    for section, defaults in sdlc.CONFIG_KEYS.items():
        for key, default in defaults.items():
            name = f"{section}.{key}"
            if name in sdlc.RETIRED_KEYS:
                continue
            table = data.get(section)
            entry = {
                "key": name, "value": cfg[section][key], "default": default,
                "set": isinstance(table, dict) and key in table,
                "guards_review": name in GUARDS_REVIEW,
                "figures": figures.get(name, []),
            }  # fmt: skip
            keys.append(entry | ({"note": notes[name]} if name in notes else {}))
    return {
        "window": {
            "changes": len(changes), "of": ARCH_LOOKBACK,
            "factory": pipe["factory"], "by_hand": pipe["by_hand"],
            "first": changes[0]["name"] if changes else None,
            "last": changes[-1]["name"] if changes else None,
        },
        "keys": keys,
        "overall": overall,
    }  # fmt: skip


def cmd_tune(root: Path) -> int:
    """`tune()` of the main checkout as JSON, a key or an `overall` row a line, which keeps it
    short enough in most repos to show whole in a session. Writes nothing. Exit 1, saying why, when
    the config won't parse: no value it gave could be trusted."""
    home = sdlc.main_root(root)
    cfg, warnings, parsed = sdlc.load_config(home)
    if not parsed:
        return sdlc._refused(warnings[0])
    parts = []
    for name, part in tune(home, cfg).items():
        rows = [json.dumps(r, ensure_ascii=False) for r in (part if isinstance(part, list) else [])]
        said = "[\n" + ",\n".join(rows) + "\n]" if rows else json.dumps(part, ensure_ascii=False)
        parts.append(f'"{name}": {said}')
    print("{" + ",\n".join(parts) + "}")
    return 0


# ---------------------------------------------------------------- the survey's reading list (676)

# The test files and code units `survey` lists unless told, and how many of each its preview shows
# with their figures before it names the rest on one line, so it stays under a WAIT's 40 lines.
SURVEY_TESTS = 3
SURVEY_CODE = 3
SURVEY_SHOWN = 3
SURVEY_ANSWERS = "(yes / change the scope / no)"
SURVEY_REPORT = "survey"
SURVEY_ROWS = "rows"
SURVEY_FAILURES_LINE = (
    "Failures are from gate records alone, a minimum: one fixed before a gate left no record"
)
SURVEY_TESTS_NONE = (
    "unmeasured: {where}, so the test files are the drifted ones; set retro.test_times to time them"
)
SURVEY_CODE_NONE = (
    "unmeasured: the last report holds no <path>::<symbol> row; set retro.indicators to print them"
)
SURVEY_CODE_UNNAMED = (
    "unmeasured: no unit named; rank by one of `units` with --unit, as retro.indicators gives them"
)
SURVEY_CODE_EMPTY = (
    "unmeasured: no <path>::<symbol> row in the unit {unit!r}; rank by one of `units` with --unit, "
    "as retro.indicators gives them"
)


def _test_files(last: dict) -> list[dict]:
    """The Tests table's files as `_tests_text()` wrote them, `Seconds: <file>` and `Share:
    <file>` read back into `{file, seconds, share}`, the most seconds first."""
    rows = []
    for (figure,), seconds in last.items():
        name = figure.removeprefix("Seconds: ")
        if name != figure and seconds is not None:
            rows.append({"file": name, "seconds": seconds, "share": last.get((f"Share: {name}",))})
    return sorted(rows, key=lambda r: (-r["seconds"], r["file"]))


def _survey_report(home: Path, trunk: str, today: date) -> tuple[dict | None, dict | None]:
    """The last retrospective, when its commit holds its report, and that report's date, age in
    days and path; both None when none does."""
    since = sdlc.last_retrospective(home, trunk)
    rel = since and report_rel(date.fromisoformat(since["date"]))
    if not since or sdlc._git(home, "cat-file", "-e", f"{since['sha']}:{rel}") is None:
        return None, None
    age = (today - date.fromisoformat(since["date"])).days
    return since, {"date": since["date"], "age": age, "path": rel}


def _code_rows(rows: dict, kind, present: set[str], unit: str | None, within) -> dict:
    """The indicator `rows` as code units (676 R3): `other`, each naming no `<path>::<symbol>`
    whose path is code; `unread`, each whose path the base branch lacks; the `units` with their
    rows; and `ranked`, those under `unit` and `within` the paths, the highest value first."""
    out: dict = {"other": [], "unread": [], "ranked": []}
    counts: Counter = Counter()
    for (name, row_unit), value in rows.items():
        row = {"name": name, "unit": row_unit, "value": value}
        split = indicators.code_unit(name)
        if split is None or kind(split[0]) != "code":
            out["other"].append(row)
        elif split[0] not in present:
            out["unread"].append(row | {"why": f"{split[0]} is not on the base branch"})
        else:
            counts[row_unit] += 1
            if row_unit == unit and value is not None and within(split[0]):
                out["ranked"].append(row | {"path": split[0], "symbol": split[1]})
    out["ranked"].sort(key=lambda r: (-r["value"], r["name"]))
    out["units"] = [{"unit": u, "rows": n} for u, n in sorted(counts.items())]
    return out


def _joined(units: list[dict], lists: list, now: dict, kind, skip, clusters: list[dict]) -> None:
    """Each unit joined by path (676 R3): the lookback changes that touched it and the lines they
    changed there, its file's lines, the files `co_change()` pairs it with, and the clusters that
    load it."""
    every = len(now) + sum(len(rows) for rows in lists)
    hot = indicators.hotspots(lists, now, kind, skip, top=every)
    touched = {r["file"]: r for rows in hot.values() for r in rows}
    pairs = [r["files"] for rows in indicators.co_change(lists, kind, skip, top=every).values()
             for r in rows]  # fmt: skip
    for u in units:
        p = u["path"]
        u["changes"] = touched[p]["changes"] if p in touched else 0
        u["lines_changed"] = touched[p]["lines_changed"] if p in touched else 0
        u["lines"] = now.get(p)
        u["co_change"] = sorted({f for pair in pairs if p in pair for f in pair if f != p})
        u["paid_by"] = [c["file"] for c in clusters if p in c["loads"]]


def _names_line(items: list[str], what: str) -> list[str]:
    rest = items[SURVEY_SHOWN:]
    return [f"- … {len(rest)} more {what}: {', '.join(rest)}"] if rest else []


def _survey_preview(out: dict) -> str:
    """What the survey's question approves, under 40 lines (676 R5): the report and its age,
    every cluster and unit (the first `SURVEY_SHOWN` of each with their figures, the rest named),
    the unread rows, the cost and the runs."""
    report = out["report"]
    lines = [
        f"Report: {report['path']}, {report['date']}, {report['age']} days old"
        if report else "Report: none committed, so neither cost is measured"
    ]  # fmt: skip
    if out["tests"]:
        timed = out["cost"]["tests"] == SURVEY_ROWS
        lines.append("Test files, by seconds:" if timed else "Test files, drifted:")
        for c in out["tests"][:SURVEY_SHOWN]:
            if timed:
                share = "" if c["share"] is None else f", {c['share']:.1%} of the suite"
                said = f"{indicators.number(c['seconds'])} s{share}"
            else:
                said = f"drifted since {c['last_change']}, in {c['later']} later changes"
            loads = f"; loads {', '.join(c['loads'])}" if c["loads"] else ""
            named = "" if c["path"] else " (no such path: a name the runner gave)"
            lines.append(f"- {c['file']}{named}: {said}{loads}; {_failed_said(c.get('failures'))}")
        lines += _names_line([c["file"] for c in out["tests"]], "test files")
        lines.append(SURVEY_FAILURES_LINE)
        lines.append("The test harness: the shared setup these files use, one reader")
    if out["code"]:
        lines.append(f"Code units, by {out['ranked_by']}:")
        for u in out["code"][:SURVEY_SHOWN]:
            lines.append(
                f"- {u['name']}: {indicators.number(u['value'])} {u['unit']}; "
                f"{u['changes']} changes, {u['lines_changed']} lines changed; "
                f"{u['lines'] if u['lines'] is not None else 'no'} lines in its file; "
                f"changes with: {', '.join(u['co_change']) or 'none'}; "
                f"paid by: {', '.join(u['paid_by']) or 'none'}"
            )
        lines += _names_line([u["name"] for u in out["code"]], "code units")
    if out["unread"]:
        lines.append("Unread:")
        lines += [f"- {r['name']} ({r['unit']}): {r['why']}" for r in out["unread"][:SURVEY_SHOWN]]
        lines += _names_line([r["name"] for r in out["unread"]], "unread rows")
    for part in ("tests", "code"):
        said = "the report's rows" if out["cost"][part] == SURVEY_ROWS else out["cost"][part]
        lines.append(f"Cost of the {part}: {said}")
    lines.append(
        f"At most {out['runs']} agent runs: a reader and a checker for each test file, the "
        "harness and each code unit"
    )
    return "\n".join(lines)


def _failed_said(failures: dict | None) -> str:
    """A test file's failures in the survey's preview (811 R13)."""
    if not failures or not failures["failed"]:
        return "nothing recorded"
    return f"failed in {failures['failed']} recorded gates, last {failures['last']['closed']}"


def _survey_failures(home: Path, cfg: dict, files: list[dict]) -> None:
    """Each listed test file's `failures` (811 R13): over the kept cases of any day whose `file`,
    or classname where a case names none, is the file, the recorded gate attempts naming any of
    them, each counted once, and the last; None with no cases kept, no gate attempt recorded or
    no kept case of the file. Read from the file only while it is current, else built in memory
    (`_records_current()`, 812 R11); it writes nothing and runs no host command."""
    _, cases = _kept_cases(home)
    for c in files:
        c["failures"] = None
    if not cases or not files:
        return
    groups = [[k["test"] for k in cases if _case_file(k) == c["file"]] for c in files]
    conn = _records_current(home, cfg, cases, write=False)[0]
    try:
        found = change_records.failures(conn, groups)
    finally:
        conn.close()
    if not found["coverage"]["attempts"]:
        return
    for c, ids, row in zip(files, groups, found["rows"], strict=True):
        c["failures"] = row if ids else None


def _case_file(case: dict) -> str:
    """A kept case's file as `indicators.junit_files()` keys it: its `file`, else its classname."""
    return case.get("file") or case["test"].rpartition("::")[0]


def _survey_question(out: dict) -> str:
    """The survey's one question (676 R5), worded here so the skill asks it as printed."""
    parts = []
    if out["tests"]:
        files = out["tests"]
        parts.append(f"{len(files)} test file{'s' if len(files) != 1 else ''} "
                     f"({', '.join(c['file'] for c in files)}) and the test harness")  # fmt: skip
    if out["code"]:
        units = out["code"]
        parts.append(f"{len(units)} code unit{'s' if len(units) != 1 else ''} by "
                     f"{out['ranked_by']} ({', '.join(u['name'] for u in units)})")  # fmt: skip
    return f"Survey {', '.join(parts)}, at most {out['runs']} agent runs? {SURVEY_ANSWERS}"


def survey(
    home: Path,
    cfg: dict,
    *,
    tests: int = SURVEY_TESTS,
    code: int = SURVEY_CODE,
    unit: str | None = None,
    paths: list[str] | None = None,
    today: date | None = None,
) -> dict:
    """The survey's reading list (676 R1 to R5): the costliest test files and the code units the
    last committed retrospective report ranks under `unit`, each joined by path with what git
    holds, read at the base branch, each test file with the recorded gates its kept cases failed
    in (`_survey_failures()`, 811 R13). It reads that report as committed, git and the kept cases
    alone, never calls `_evidence()`, `_times()`, `_tests()` or `_architecture()`, and writes
    nothing (R6)."""
    today = today or date.today()
    trunk = cfg["git"]["base"]
    out: dict = {
        "report": None, "tests": [], "harness": False, "code": [], "units": [], "ranked_by": None,
        "other": [], "drifted": None, "unread": [], "cost": {"tests": None, "code": None},
        "runs": 0, "question": None, "preview": None, "why": None,
    }  # fmt: skip
    if why := sdlc.trunk_refusal(home, trunk, cfg["git"]["base_source"]):
        return out | {"why": why}
    since, out["report"] = _survey_report(home, trunk, today)
    last = _last_rows(home, since)
    kind, skip = _kind(cfg), _skip(home)
    _, named, present = _lookback(home, trunk)
    present = present or set()
    within = (lambda p: bool(sdlc.risk_paths([p], paths))) if paths else (lambda p: True)
    texts: dict[str, str | None] = {}
    show = _reader(home, trunk)

    def read(path: str) -> str | None:
        if path not in texts:
            texts[path] = show(path)
        return texts[path]

    drifted = indicators.drifted_tests(named, kind, skip, present, read, top=len(present))
    out["drifted"] = drifted[: indicators.TOP]
    timed = _test_files(last["tests"])
    if timed:
        found = [r | {"path": r["file"] in present} for r in timed]
        out["cost"]["tests"] = SURVEY_ROWS
    else:
        found = [r | {"path": True} for r in drifted]
        where = "the last report holds no Tests table" if since else "no retrospective report yet"
        out["cost"]["tests"] = SURVEY_TESTS_NONE.format(where=where)
    candidates = {p for p in present if not skip(p) and kind(p) in ("code", "tests")}
    out["tests"] = [c for c in found if within(c["file"])][:tests]
    for c in out["tests"]:
        loaded = indicators.loads(c["file"], read, candidates, kind) if c["path"] else set()
        c["loads"] = sorted(loaded)
    _survey_failures(home, cfg, out["tests"])
    rows = _code_rows(last["indicators"], kind, present, unit, within)
    out.update(other=rows["other"], unread=rows["unread"], units=rows["units"])
    counted = {u["unit"] for u in rows["units"]}
    if not counted:
        out["cost"]["code"] = SURVEY_CODE_NONE
    elif unit is None:
        out["cost"]["code"] = SURVEY_CODE_UNNAMED
    elif unit not in counted:
        out["cost"]["code"] = SURVEY_CODE_EMPTY.format(unit=unit)
    else:
        out["cost"]["code"], out["ranked_by"] = SURVEY_ROWS, unit
        out["code"] = rows["ranked"][:code]
        lists = [r for _, r in named]
        _joined(out["code"], lists, _line_counts(home, trunk), kind, skip, out["tests"])
    out["harness"] = bool(out["tests"])
    out["runs"] = 2 * (len(out["tests"]) + len(out["code"]) + out["harness"])
    if not out["tests"] and not out["code"]:
        out["why"] = (
            "nothing to read: no test file is timed or drifted, and no code unit is ranked; "
            f"code: {out['cost']['code']}"
        )
        return out
    out["question"], out["preview"] = _survey_question(out), _survey_preview(out)
    return out


def cmd_survey(
    root: Path,
    tests: int = SURVEY_TESTS,
    code: int = SURVEY_CODE,
    unit: str | None = None,
    paths: list[str] | None = None,
) -> int:
    """`survey()` of the main checkout as JSON. Writes nothing and runs no host command. Exit 1,
    saying why, when the config won't parse, as `cmd_tune()` does (676 R7)."""
    home = sdlc.main_root(root)
    cfg, warnings, parsed = sdlc.load_config(home)
    if not parsed:
        return sdlc._refused(warnings[0])
    out = survey(home, cfg, tests=tests, code=code, unit=unit, paths=paths)
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


def cmd_survey_report(root: Path) -> int:
    """A fresh path for a survey's report under `.sdlc/reports/`, which `_reports_dir()` makes
    ignoring itself, numbered past every report there today (676 R8). It writes no report: the
    skill writes it after the yes."""
    home = sdlc.main_root(root)
    reports = sdlc._reports_dir(home)
    stamp = f"{SURVEY_REPORT}-{date.today().isoformat()}"
    n = 1
    while (reports / f"{stamp}-{n}.md").exists():
        n += 1
    print(json.dumps({"report": f"{sdlc.REPORTS}/{stamp}-{n}.md"}))
    return 0


# What a retrospective may change on an entry already in the register: its rank and its theme.
RERANK_KEYS = ("Priority", "Theme")


def register_drift(old: list[dict], new: list[dict]) -> list[str]:
    """What a retrospective did to the register beyond re-ranking: each entry the committed one
    held that is gone, or changed in more than its `RERANK_KEYS` lines (its heading, tag, prose,
    or any other key line). Entries added are a retrospective's seeds, and fine."""
    after = {e["id"]: e for e in new if e["id"]}

    def kept(e: dict) -> tuple:
        rest = {k: v for k, v in e["fields"].items() if k not in RERANK_KEYS}
        return e["status"], e["title"], e["text"], rest

    problems = []
    for e in old:
        if not e["id"]:
            continue
        if e["id"] not in after:
            problems.append(f"{e['id']} was removed: retire it with /sdlc:idea, not a retro")
        elif kept(after[e["id"]]) != kept(e):
            keys = " and ".join(f"{k}:" for k in RERANK_KEYS)
            problems.append(f"{e['id']} changed beyond its {keys} lines")
    return problems


def _register_plan(home: Path, cfg: dict, source: Path | None) -> tuple[dict, list[str]]:
    """The register as a retrospective leaves it: its backend's plan, of the edit file `source`
    (`sdlc.edit_file()`) when given, else of nothing, for an edit made by hand; and why it can't be
    committed. Entries it had are only re-ranked (`register_drift()`), and one a file adds holds
    what its kind's skill writes (`sdlc.entry_problems()`)."""
    register, edits, refusals = sdlc.register_of(home), sdlc.register_edits(), []
    if source is not None:
        read, refusals = sdlc.read_edits(home, source)
        edits = read["edits"] if read else edits
        named = [f"Update {i}" for i in edits["update"]] + [f"Retire {i}" for i in edits["retire"]]
        refusals += [f"{line}: a retrospective files seeds and sets their rank; /sdlc:idea or "
                     "/sdlc:bug does the rest" for line in named]  # fmt: skip
    plan = register.plan(home, edits)
    refusals += plan["refusals"]
    if not refusals:
        before = sdlc.parse_entries(register.read(home, "HEAD") or "")
        refusals += register_drift(before, plan["after"])
    if source is not None:
        ranked = {i for i, _, _ in edits["set"]}
        refusals += sdlc.priority_problems([e for e in plan["after"] if e["id"] in ranked])
        seeds = [e for e in plan["after"] if e["id"] in plan["file"]]
        words = sdlc.severities(home, cfg)
        for found in sdlc.entry_problems(seeds, words, plan["after"]).values():
            refusals += found
    return plan, refusals


# What a `Retrospective` commit on a register on issues names (590 R10): the seeds it filed there,
# after any rename, or `none`; since no commit holds that register, the next retrospective's
# follow-through reads its seeds from it (`_seed_follow()`).
SEEDS_TRAILER = "Sdlc-Seeds"


def _seeds_line(register, plan: dict, source: Path | None) -> str | None:
    """The `Sdlc-Seeds:` line a retrospective's commit carries on issues; None on a file."""
    if register is not sdlc.register_github:
        return None
    renamed = plan.get("renamed") or {}
    ids = [renamed.get(i, i) for i in plan["file"]] if source is not None else []
    return f"{SEEDS_TRAILER}: {', '.join(ids) or 'none'}"


def cmd_retro_commit(
    root: Path,
    today: date | None = None,
    source: Path | None = None,
    check_only: bool = False,
    approved: str | None = None,
) -> int:
    """Record a retrospective: one commit, `Retrospective YYYY-MM-DD`, holding the direction doc,
    the register, the product doc's outcomes, and the report it writes itself, and nothing else,
    so main is never left dirty. `source` is an edit file with its seeds and re-rank, which this
    makes itself through the register's backend (553); without one, the register is committed as
    it was edited by hand. The day's insights draft (`insights_rel()`), when there is one, is
    rendered into the report's `{{insights}}`, never committed, and removed once the commit is
    made (189 R6); the day's experience draft (`experience_rel()`) the same way, into
    `{{experience}}` (190 R5).
    Every refusal is found before anything is written, the draft's problems included. It holds
    `closing._main_lock()` from its reading to its commit, so no other session's filing comes
    between them.

    With `[git] land = "pr"` on the base branch, or one already proposed, the commit goes through a
    pull request of its own instead (`land_record._record_pr`, 554): `approved` is the key of what
    its question named, and a later run takes it on. `--check` writes nothing: it says how it
    lands, with that way's `commits` clause, its question or where the one in flight stands."""
    home = sdlc.main_root(root)
    with sdlc.closing._main_lock(home):
        return _retro_commit(root, home, today or date.today(), source, check_only, approved)


def _retro_commit(
    root: Path, home: Path, day: date, source: Path | None, check_only: bool, approved: str | None
) -> int:
    """`cmd_retro_commit()`'s work, under its lock."""
    cfg, _, _ = sdlc.load_config(home)
    stamp = day.isoformat()
    report: dict = {
        "commit": f"{sdlc.RETRO_PREFIX}{stamp}",
        "paths": [],
        "refusals": [],
        "done": [],
    }
    refusals = report["refusals"]

    def emit(code: int) -> int:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

    # First: it makes sure git ignores an edit file, before what git shows is read.
    register = sdlc.register_of(home)
    try:
        plan, problems = _register_plan(home, cfg, source)
    except (OSError, UnicodeDecodeError) as e:
        refusals.append(f"the register can't be read: {e}")
        return emit(1)
    held = list(register.files(plan))
    allowed = {cfg["docs"]["direction"], *held}
    if cfg["docs"]["product"]:
        allowed.add(cfg["docs"]["product"])
    if root.resolve() != home.resolve():
        refusals.append(f"run it from the main checkout ({home}), not a change's worktree")
    trunk = cfg["git"]["base"]
    if why := sdlc.trunk_refusal(home, trunk, cfg["git"]["base_source"]):
        refusals.append(why)
    elif sdlc._git(home, "branch", "--show-current") != trunk:
        refusals.append(f"the main checkout ({home}) isn't on {trunk}")
    here = list(refusals)
    changed = sdlc.uncommitted(home)
    # The report is the script's to write, below, once nothing refuses; one already there was
    # written by hand, or by a retrospective today.
    report_at = report_rel(day)
    if (home / report_at).exists():
        refusals.append(f"{report_at} already exists: retro-commit writes the report itself")
    # The insights draft is read, never committed: it leaves the list of what the commit takes.
    draft_at, felt_at = insights_rel(day), experience_rel(day)
    changed = [p for p in changed if p not in (draft_at, felt_at)]
    stray = [p for p in changed if p not in allowed and p != report_at]
    if stray:
        refusals.append(
            f"only {' and '.join(sorted(allowed))} may be uncommitted; also changed: "
            + ", ".join(stray)
        )
    elif source is not None and (theirs := [p for p in held if p in changed]):
        refusals.append(
            f"{' and '.join(theirs)} has uncommitted edits: commit them with `inbox-commit` or "
            "undo them first, since --from makes its own"
        )
    elif not changed and source is None:
        refusals.append(f"nothing to record: {' and '.join(sorted(allowed))} are unchanged")
    last = sdlc.last_retrospective(home, trunk)
    if last and last["date"] == stamp:
        refusals.append(f"{report['commit']} is already on {trunk} ({last['sha']}): one a day")
    # Follow-through: every goal, milestone, proposed intent or outcome the committed docs left
    # open is still there, carried or struck with its status. One already struck may go: it
    # stayed one retrospective. A product doc the retrospective didn't touch is checked all the
    # same.
    docs = [("direction", "GMI")] + ([("product", "O")] if cfg["docs"]["product"] else [])
    for key, kinds in docs:
        rel = cfg["docs"][key]
        committed = sdlc.doc_items(sdlc._git(home, "show", f"HEAD:{rel}") or "", kinds)
        path = home / rel
        new = sdlc.doc_items(path.read_text(encoding="utf-8") if path.is_file() else "", kinds)
        kept = {i["id"] for i in new["items"]}
        for item in committed["items"]:
            if item["status"] == "open" and item["id"] not in kept:
                refusals.append(
                    f"{item['id']} was open and the new {key} doc drops it: carry it, or strike "
                    "it with Done, Dropped or Revised"
                )
        refusals += [f"{key} doc: {p}" for p in new["problems"]]
    # The register: a retrospective appends seeds and re-ranks, and nothing else; an entry leaves
    # through ship, /sdlc:idea or /sdlc:bug, never through a retro.
    refusals += problems
    answers, problems = _draft_answers(home, cfg, day, plan["after"])
    refusals += problems
    experience, problems = _draft_experience(home, day)
    refusals += problems
    land, in_flight = sdlc._base_land(home, cfg), "retro" in sdlc.record_proposals(home)
    if check_only:
        report["land"] = land
        if not changed and source is None:  # before its files are written, nothing is wrong yet
            refusals = report["refusals"] = list(here)
    if not in_flight and (why := sdlc._base_land_refusal(home, cfg)):
        refusals.append(why)
    if land != sdlc.LAND_MODES[0] or in_flight:
        r = sdlc.land_record._RecordPr(home, cfg, "retro", land, check_only, approved, report)
        r.subject, r.paths = report["commit"], [p for p in changed if p in allowed]
        r.build = lambda: {report_at: retro_report(home, cfg, day, answers, experience)}
        read = ((draft_at, answers), (felt_at, experience))
        r.drafts = [p for p, said in read if said is not None]
        # --from's register is written as a hand edit would be, so the report counts its entries
        # and the commit takes it; the record puts it back once its commit is kept, as it does
        # the direction doc, and removes the edit file with the drafts.
        put_back = None
        if source is not None and not check_only and not refusals:
            put_back, why = register.write(home, plan)
            if why:
                refusals.append(f"the register wasn't written: {why}")
                return emit(1)
            r.seeds = _seeds_line(register, plan, source)
            r.paths = sorted({*r.paths, *held})
            edits = (home / sdlc.REGISTER_EDITS).resolve()
            if source.resolve().is_relative_to(edits):
                r.drafts.append(source.resolve().relative_to(home.resolve()).as_posix())
        unfit = refusals[len(here) :]
        report.update(refusals=[], paths=[*r.paths, report_at] if r.paths else [])
        try:
            code = sdlc.land_record._record_pr(r, here, unfit)
        finally:  # a register written for a commit that wasn't kept goes back, an interrupt too
            if put_back is not None and "commit" not in report["done"]:
                put_back()
        if code is not None:
            return code
        for key in ("state", "pr"):
            report.pop(key, None)
        report["land"] = land
        refusals = report["refusals"] = [*here, *unfit]
    if check_only:
        report["paths"] = [*changed, report_at] if changed else []
        return emit(1 if refusals else 0)
    if refusals:
        return emit(1)
    # The register is written before the report, which counts the entries it holds.
    undo, why = register.write(home, plan) if source is not None else (lambda: None, None)
    if why:
        refusals.append(f"the register wasn't written: {why}")
        return emit(1)
    own = held if source is not None else []
    seeds = _seeds_line(register, plan, source)
    path = home / report_at
    try:
        text = retro_report(home, cfg, day, answers, experience)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    except BaseException:
        undo()
        raise
    changed = sorted({*changed, *own, report_at})
    report["paths"] = changed
    said = ["-m", report["commit"], *(["-m", seeds] if seeds else [])]
    for args in (["add", "--", *changed], ["commit", "-q", *said, "--", *changed]):
        made = subprocess.run(
            ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8",
            env=sdlc.git_env(),
        )  # fmt: skip
        if made.returncode != 0:
            refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
            path.unlink(missing_ok=True)
            undo()
            sdlc._git(home, "reset", "-q", "--", *own, report_at)
            return emit(1)
    report["done"].append("commit")
    report["sha"] = sdlc._git(home, "rev-parse", "--short", "HEAD")
    # Only once the commit holds the report: a failed git step above leaves it for a rerun.
    if answers is not None:
        (home / draft_at).unlink(missing_ok=True)
        report["done"].append("draft removed")
    if experience is not None:
        (home / felt_at).unlink(missing_ok=True)
        report["done"].append("experience draft removed")
    if source is not None:
        sdlc.drop_edit_file(home, source)
    if in_flight:
        sdlc.land_record._leave_record(r, report)
    return emit(0)
