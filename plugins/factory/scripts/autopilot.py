"""autopilot — the factory running from seed to landing while the person is away (216).

What lives here is `factory.py autopilot` (`cmd_autopilot()`): `--preview`, which words the one WAIT
and writes nothing but the ignored `.sdlc/reports/` a ranking goes in (520); `--begin`, which fixes
the run's bounds, the ranking the preview showed (`RANKING_FILE`, the supervisor's draft, taken by
its hash and removed, 513) and the base branch's `[autopilot]` in `AUTOPILOT_STATE`, in the git
common dir, never in a tree; `--run`, the loop, under `run_records.AUTOPILOT_RUN_LOCK`; `--cancel`,
which writes `AUTOPILOT_CANCEL`, read between steps and as a loop starts, or ends a run no loop
holds (`end_stopped()`, 729), the lock tried again after the file is written
(`cancel_after_probe()`, 786); `--summary`, read-only; and `--resume` (`resume()`, 755), which a
timer may call at any time: it starts `--run` detached for a run whose loop's process ended, and
otherwise says why not and exits 0, never while a step the stopped loop started still works
(`still_working()`, which `--run` checks too). Both read the state again under the lock and end a
run whose cancel file waits before anything else (786). This repo lists the file in
`[review] sensitive` beside `landing.py`.

The loop is this script, never an agent. Each judgment goes to a fresh agent session with no
Write, through `factory.py agent` (the planner's `wave`, the intent-writer's `intent`, the build's
own agents), and the script files the reply. Every step is a subprocess of `factory.py`, run with
`factory.AUTOPILOT_RUN_ENV` naming the lock, the one way `--by autopilot` is accepted (R2), and
only the commands `AUTOPILOT_STEPS` names, through `run_step()`, which the tests stand in for. It
answers an escalated default as its default and a blocking line with its raiser's first option,
always as `→ decided by autopilot:`, never the person's (R5, R17), and never a look or the
reconsider line, the person's choices (465 R12); it never spends the person's stop of a session
(`factory.py rerun` refuses its children, 629), so a change it finds stopped stays theirs; it holds
what it
must not land (`hold_causes()`, R19); and it counts two budgets the script computes from signals it
already detects, never a model (`review_debt()`, `change_risk()`, R24–R26). Where the base
branch lands through pull requests (555 R20), a train stopped at `wait` is no stop: its changes are
placed `proposed`, the run builds on and reads the train again at most once in `MERGE_EVERY`
(`train_wait()`), beginning no other, and leaves it under way at its end.

The line between here and `factory.py` is the rule `tests/test_modules.py` holds for `landing.py`:
a function lives here when it is the command or its run's named state, or only code here calls
it; `factory.py` keeps what other modules read (the lock, `autopilot_running()`, `answer`, the
agent's change-less tasks). `factory.py` loads this file by path and binds `factory` here to a live
view of its own names, as it does `landing.py`; `factory` is unbound while this file loads, so
nothing evaluated at load may read it, and this file has no path of its own.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time
from collections.abc import Iterator
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path

factory = None  # factory.py's own names, bound by factory.py right after it loads this file


AUTOPILOT_CANCEL = "sdlc-factory-autopilot.cancel"


# How long `--cancel` tries the run lock again after writing the file (786), in slices: a holder
# gone within it was a probe, so the cancel ends the run itself; one still there is the loop.
CANCEL_WAIT = 2.0
CANCEL_SLICE = 0.1
# A run's end reason once a cancel ended it, by the loop or by `end_stopped()`.
CANCELLED_REASON = "cancelled by autopilot --cancel"
# `--cancel`'s line for a run a loop ended while it tried the lock again (786): `CANCEL_DONE` when
# the loop read the cancel and ended it so, `CANCEL_ENDED` when it ended for another reason.
CANCEL_DONE = "run {id} is cancelled: its loop read the cancel and ended it"
CANCEL_ENDED = "nothing cancelled: run {id} had ended ({reason})"


UNDER_WAY = "an autopilot --run is under way"


# Why `--run` refuses a run that has ended (729 D5).
ENDED_RUN = "the autopilot run has ended: --begin a new one, behind its own question"


# Why no loop starts beside a step the stopped one started (755 R4), followed by the changes.
STILL_WORKING = "a step the stopped loop started still works on"
# `--resume`'s one line for each answer that starts nothing, and for the one that does (755).
RESUME_NONE = "no autopilot run to resume: a run is begun only behind the skill's question"
RESUME_ENDED = "nothing resumed: run {id} has ended ({reason}); a new run is a new --begin"
RESUME_RUNNING = "nothing resumed: the run's loop is running"
RESUME_WORKING = "nothing resumed: {still} {names}; a later --resume carries the run on"
RESUMED = "resumed run {id}: its loop writes to {log}"
RESUME_FAILED = "the loop couldn't be started"
RESUME_LINE = "- {stamp} resumed by autopilot --resume\n"
# `loop.log`'s line for a loop that never started, after `RESUME_LINE` (786).
START_FAILED = "- {stamp} the loop wasn't started: {error}\n"
# Added to `RESUMED` where Windows refused the loop its breakaway from the job it was started in
# (786): whatever ends that job may end the loop with it.
MAY_END_WITH_TASK = "; it couldn't leave the job of the task that started it, so may end with it"
# What a scheduled task is told, with `--begin`'s `resume.command` in it (755 R9).
RESUME_PROMPT = (
    "Run this one command, in the Bash tool, and nothing else: {command}\n"
    "Then report the `said` line of its output, word for word, and stop."
)


# The base branch's `[autopilot]` (R28), fixed in the state at `--begin`: off until a host turns
# it on; at most `parallel` changes take a step at once; a batch waits up to `wait` minutes for a
# change nearly ready; `debt` and `risk` are the budgets' limits. `guards` unset is the policy and
# review docs, `[review] irreversible` and `[review] sensitive`.
CONFIG = {"enabled": False, "parallel": 3, "wait": 30, "debt": 40, "risk": 30, "guards": None}


# Review debt's weight for each kind of call autopilot makes (R24): `[autopilot.debt_weights]`.
# Not `[autopilot.debt]`, which TOML can't hold beside the limit `[autopilot] debt`. `look` stays
# readable, but no call of autopilot's carries it since 465 R12: it never answers a look.
DEBT_WEIGHTS = {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}


# Change risk's weight for each signal kind (R26), every other kind 1, and the factors a landing
# is multiplied by when its close pushed and when its train held more than one change:
# `[autopilot.risk_weights]`. `impact` weighs 3 only for a breaking impact.
RISK_WEIGHTS = {"sensitive": 3, "impact": 3, "escalated": 3, "resolved": 2, "unbuilt": 3,
                "unreviewed": 2, "issue": 2}  # fmt: skip
# The kinds the landing no longer gives, since it never edits code (456 R7): a host's weight for
# one is a warning naming it retired, never a refusal.
RETIRED_RISK = ("fixed", "kept")
RISK_FACTORS = {"pushed": 2.0, "stacked": 1.5}


# The highest tier autopilot opens, a bound the person sets: 1 opens only Tier 1 changes.
LEVELS = (1, 2)


# Where a change autopilot opened stands: `waiting` on what it depends on, `spec` (a Tier 2 whose
# spec is drafted next) or `start` (a Tier 1 moved to `stage: build` next), `building`, `ready` at
# `stage: test`, `proposed` (in a train whose pull request waits on GitHub, 555 R20), `landed`, or
# `held` with why.
PLACES = ("waiting", "spec", "start", "building", "ready", "proposed", "landed", "held")


# The commands the loop runs for each step `verdicts` names, and no others (R14), as `RUN_STEPS`
# is the train's: `{role}` each role the reading names, started together; `{round}` the round the
# builder's report went to. `decide`, `done`, `stop` and `parked` (222: a host resource held,
# waited out by the loop itself, running nothing) are the loop's own reading, and the landing's
# commands are `TRAIN_COMMANDS`.
AUTOPILOT_STEPS = {
    "read": (("decisions", "{num}"), ("verdicts", "{num}", "--head", "{head}", "--record")),
    "spec": (
        ("agent", "{num}", "--task", "spec"), ("write-spec", "{num}", "--by", "autopilot"),
        ("stage", "{num}", "design"), ("stage", "{num}", "build"),
    ),
    "start": (("stage", "{num}", "build"),),
    "build": (("agent", "{num}", "--task", "build"), ("snapshot", "{num}", "--round", "{round}")),
    "fix": (("agent", "{num}", "--task", "fix"), ("snapshot", "{num}", "--round", "{round}")),
    "gate": (("gate", "{num}"),),
    "review": (("agent", "{num}", "--task", "review", "--role", "{role}"),),
    "arbitrate": (("agent", "{num}", "--task", "arbitrate"),),
    "rework": (("agent", "{num}", "--task", "rework"), ("snapshot", "{num}", "--round", "{round}")),
    "approve": (("carry", "{num}"), ("agent", "{num}", "--task", "approve")),
    "mend": (("agent", "{num}", "--task", "mend", "--role", "{role}"),),
    "answer": (("answer", "{num}", "{decision}", "--by", "autopilot"),),
    "decided": (("agent", "{num}", "--task", "decided", "--decision", "{decision}"),),
    "finish": (("stage", "{num}", "test"),),
    "precheck": (("precheck", "{num}"),),
    "accept": (("accept", "{num}"),),
    "wave": (("agent", "--task", "wave"),),
    "intent": (("agent", "--task", "intent", "--seed", "{seed}"),),
}  # fmt: skip


TRAIN_COMMANDS = {
    "check": ("land-check", "{ids}"),
    "begin": ("train", "--begin", "{ids}", "--by", "autopilot", "{signals}"),
    "run": ("train", "--run"),
    "stop": ("train", "--stop"),
    "cancel": ("train", "--cancel"),
    "eject": ("train", "--eject", "{num}"),
}


# What a reply says when a change could only be built by breaking a contract, a hard rule or a
# guard (`CONTRACT`), or would be far simpler with one relaxed (`RELAX`): either holds it (R19).
CONTRACT_RE = re.compile(r"^\s*- (CONTRACT|RELAX):\s*(.+?)\s*$", re.M)
# The planner's plan (231 R8): `## <risk>` groups of `- WAVE:` and `- WAITS:` lines, and
# `- LEAVE:` lines anywhere, each line's parts split on an em dash (or ` -- `).
PLAN_LINE_RE = re.compile(r"^\s*- (WAVE|WAITS|LEAVE):\s*(.*?)\s*$")
PLAN_GROUP_RE = re.compile(r"^##\s+(.+?)\s*$")
PLAN_SEP_RE = re.compile(r"\s*—\s*|\s+--\s+")
TIER_RE = re.compile(r"^tier\s+(\d+)$")
LEAVE_KINDS = ("fixed", "wrong", "off-goal")
# A word of a LEAVE's reason that may be a repo path: a backticked span, or a word with a `/` or a
# `.` in it, a `:<line>` after it dropped.
PATH_WORD_RE = re.compile(r"`([^`]+)`|(\S*[/.]\S*)")
LINE_SUFFIX_RE = re.compile(r":\d+(?:-\d+)?$")
CREATED_RE = re.compile(r"^■ (\d{3,}-[a-z0-9][a-z0-9-]*) — tier")
SEED_ID_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}-\d+\b")
CHANGE_ID_RE = re.compile(r"(?<![\d-])\d{3,}(?![\d-])")
TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
ID_FORMAT = "%Y%m%dT%H%M%SZ"
FIXED_FORWARD = (
    "A call you disagree with is fixed forward: a revert of the landed change, or a new seed "
    "through /sdlc:idea. Autopilot never edits a landed change."
)


# ---------------------------------------------------------------- config, bounds and state


@contextmanager
def autopilot_lock(root: Path) -> Iterator[bool]:
    """Try autopilot's run lock for the `with` block without waiting: True when this process holds
    it, False when another does. Outside a git repo there is none to take: True."""
    where = factory._slot_dir(root)
    if where is None:
        yield True
        return
    fd = os.open(where / factory.run_records.AUTOPILOT_RUN_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        held = factory._try_lock(fd)
        try:
            yield held
        finally:
            if held:
                factory._unlock(fd)
    finally:
        os.close(fd)


def autopilot_config(root: Path) -> tuple[dict, list[str]]:
    """`[autopilot]` as the base branch's `factory.toml` holds it, over `CONFIG`, its debt and
    risk weights over `DEBT_WEIGHTS` and `risk_defaults()`, and what was wrong with it: a change in
    flight can't loosen the run it's in (R28). `guards` unset is the base branch's policy and
    review docs, its `[review] irreversible` and its `[review] sensitive`."""
    table = factory._base_factory(root).get("autopilot", {})
    warnings: list[str] = []
    if not isinstance(table, dict):
        table, warnings = {}, ["autopilot must be a table"]
    cfg = dict(CONFIG)
    for key, value in table.items():
        if key in ("debt_weights", "risk_weights") and isinstance(value, dict):
            continue
        flag = key == "enabled" and isinstance(value, bool)
        if flag or key in ("parallel", "wait", "debt", "risk") and _whole(value):
            cfg[key] = value
        elif key == "guards" and isinstance(value, list) and all(isinstance(v, str) for v in value):
            cfg[key] = list(value)
        else:
            warnings.append(f"autopilot.{key} isn't a setting autopilot reads, or has a bad value")
    debt = table.get("debt_weights") if isinstance(table.get("debt_weights"), dict) else {}
    risk = table.get("risk_weights") if isinstance(table.get("risk_weights"), dict) else {}
    cfg["debt_weights"], more = _weights(
        dict(DEBT_WEIGHTS), debt, "debt_weights", set(DEBT_WEIGHTS)
    )
    warnings += more
    defaults = risk_defaults()
    retired = {k: v for k, v in risk.items() if k in RETIRED_RISK}
    warnings += [
        f"autopilot.risk_weights.{k} is retired: the landing no longer makes a fix, and what it "
        "weighed is an `unbuilt` signal now (456)"
        for k in retired
    ]
    risk = {k: v for k, v in risk.items() if k not in RETIRED_RISK}
    cfg["risk_weights"], more = _weights(dict(defaults), risk, "risk_weights", set(defaults))
    warnings += more
    if cfg["guards"] is None:
        cfg["guards"] = _default_guards(root)
    return cfg, warnings


def risk_defaults() -> dict:
    """Every `[autopilot.risk_weights]` key autopilot accepts, with its default, in a fixed
    order: each landing signal kind (`landing.SIGNAL_KINDS`) at `run_records.RISK_OTHER`,
    `RISK_WEIGHTS` over them, then `RISK_FACTORS`. `tune` lists these keys (628)."""
    return {
        **{k: factory.run_records.RISK_OTHER for k in factory.landing.SIGNAL_KINDS},
        **RISK_WEIGHTS,
        **RISK_FACTORS,
    }


def _whole(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def _weights(into: dict, table: dict, name: str, known: set[str]) -> tuple[dict, list[str]]:
    warnings = []
    for key, value in table.items():
        if key in known and isinstance(value, int | float) and not isinstance(value, bool):
            into[key] = value
        else:
            warnings.append(f"autopilot.{name}.{key} isn't a weight autopilot reads")
    return into, warnings


def _default_guards(root: Path) -> list[str]:
    """The base branch's policy and review docs, as `sdlc.py config` resolves them, and its
    `[review] irreversible` and `[review] sensitive` paths: what autopilot never lands a change
    touching. Sensitive paths are where a weakening is exploitable (D8). The code that runs the
    rest of the run is held whatever `guards` says (`own_paths()`, 248), never by this list."""
    guards = []
    _, cfg, _ = factory._sdlc(["config"], root)
    for key in ("policy", "review"):
        doc = ((cfg or {}).get("docs") or {}).get(key)
        if isinstance(doc, dict) and doc.get("path"):
            guards.append(str(doc["path"]))
    base = factory._base(root)
    return guards + (
        factory._irreversible(root, base) + factory._sensitive(root, base) if base else []
    )


def bounds_of(
    seeds: list[str] | None, themes: list[str] | None, usd: float | None, hours: float | None,
    level: int | None,
) -> dict:  # fmt: skip
    return {"seeds": list(seeds or []), "themes": list(themes or []), "usd": usd, "hours": hours,
            "level": level or max(LEVELS)}  # fmt: skip


def state_path(main: Path) -> Path | None:
    where = factory._slot_dir(main)
    return where / factory.run_records.AUTOPILOT_STATE if where else None


def read_state(main: Path) -> dict | None:
    path = state_path(main)
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path and path.is_file() else None
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def write_state(main: Path, state: dict) -> None:
    """The state, written whole through a temporary file, so a killed loop leaves the last one."""
    path = state_path(main)
    if path is None:
        return
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(state, indent=1), encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def run_path(main: Path, state: dict) -> Path:
    """`.sdlc/reports/autopilot/<started>/` in the main checkout, a folder that ignores itself:
    the run's briefs, the planner's and intent-writer's replies, `escalations.md`, `summary.md`."""
    return main / factory.run_records.REPORTS / "autopilot" / state["id"]


def run_dir(main: Path, state: dict) -> Path:
    """`run_path()`, made, with the reports folder's `.gitignore`."""
    factory._reports(main)
    path = run_path(main, state)
    path.mkdir(parents=True, exist_ok=True)
    return path


def _main(root: Path) -> Path:
    trees = factory.worktrees(root)
    return trees[0][0] if trees else root


def _now() -> datetime:
    return datetime.now(UTC)


# The longest the loop sleeps at once while only parked changes are left (222 R15), so a cancel or
# a spent budget is read within it.
PARK_SLICE = 30


def _pause(seconds: float) -> None:
    """The loop's one sleep, while it waits out a park: the tests stand in for it. Another
    process may move a ref meanwhile, so the memo is emptied after it (385 R3)."""
    time.sleep(max(0.0, seconds))
    factory._git_forget()


def _retry_in(mine: dict) -> float | None:
    """Seconds until a parked change's next retry, None for a change not parked or past it."""
    if not mine.get("retry") or mine["place"] != "building":
        return None
    left = datetime.strptime(mine["retry"], TIME_FORMAT).replace(tzinfo=UTC) - _now()
    return left.total_seconds() if left.total_seconds() > 0 else None


def _stamp(when: datetime | None = None) -> str:
    return (when or _now()).strftime(TIME_FORMAT)


def _since(stamp: str) -> float:
    """Seconds since `stamp`."""
    then = datetime.strptime(stamp, TIME_FORMAT).replace(tzinfo=UTC)
    return (_now() - then).total_seconds()


# ---------------------------------------------------------------- the register's candidates


def status_items(main: Path) -> tuple[list[dict], str | None]:
    """`sdlc.py status --json`'s `next_up` items, through the `sdlc.py` of the factory's own
    version, or why they can't be read (`status_read()`, without the direction)."""
    items, _, why = status_read(main)
    return items, why


def candidates(
    items: list[dict],
    bounds: dict,
    state: dict | None = None,
    goal: dict | None = None,
    ranking: list[dict] | None = None,
) -> list[dict]:
    """The `ready` group of `next_up`, in its order (R10), each a seed with an id, within the
    bounds' seeds or themes: never a seed an open change already takes (which `next_up` leaves
    out of its items), nor a seed this run opened, held or left. A `decide` seed, one nobody
    ranked, only when the bounds' seeds name it, and inside a run (`state`) only when the run's
    approved ranking names it too (513 R1, R2). A seed whose `Issue:` line names an issue, or
    can't be read (`issues` None), only when the bounds' seeds name it: text an outsider wrote is
    built unseen only by the person's choice (D9). A goal's `scope`, when it has one, keeps only
    the seeds it names: a goal narrows, never widens (231 R3). Under `ranking` the ranked seeds
    come first, in its order, then the rest in `next_up`'s (513 R3)."""
    taken = set((state or {}).get("seeds") or {})
    scope = (goal or {}).get("scope")
    ranked_in_run = {r["seed"] for r in (state or {}).get("ranking") or []}
    found = []
    for item in items:
        if not item.get("id") or item["id"] in taken:
            continue
        if item.get("group") != "ready":
            if item["id"] not in bounds["seeds"]:
                continue
            if state is not None and item["id"] not in ranked_in_run:
                continue
        if scope is not None and item["id"] not in scope:
            continue
        if bounds["seeds"] and item["id"] not in bounds["seeds"]:
            continue
        if item.get("issues", []) != [] and item["id"] not in bounds["seeds"]:
            continue
        if bounds["themes"] and item.get("theme") not in bounds["themes"]:
            continue
        found.append(item)
    if ranking:
        place = {r["seed"]: r["place"] for r in ranking}
        found.sort(key=lambda i: (0, place[i["id"]]) if i["id"] in place else (1, 0))
    return found


# ---------------------------------------------------------------- the ranking (513)


# The supervisor's draft of the run's order, in the main checkout's `.sdlc/reports/`, which
# ignores itself (`preview()` makes it so before the file is written, 520): written by the skill's
# session before the WAIT, shown in `shown`, fixed into the state by `--begin` by the hash the
# person was shown, then removed: a write before its WAIT, by a named exception. A literal, since
# `factory` is unbound while this file loads; `test_the_ranking_reads_in_several_shapes` pins it
# to `run_records.REPORTS`.
RANKING_FILE = Path(".sdlc") / "reports" / "autopilot-ranking.md"
RANK_NUMBER_RE = re.compile(r"^\s*(\d+)\s*[.)]\s+(.*)$")
RANK_BULLET_RE = re.compile(r"^\s*(?:[-*+]\s+)?(.*)$")
PRIORITIES = ("high", "normal", "low")
RANKED_BY = {"named": "named by you", "judged": "judged in scope by the supervisor"}
# `shown`'s first line of the ranking's block, and the question's clause, with one (R7, R9).
RANK_HEAD = (
    "Ranking (proposed by the supervisor, yours to change before the yes; the run's own, never "
    "written to the register):"
)
RANK_CLAUSE = ", in the order of the ranking shown (the run's own, never written to the register)"
# The seeds the block shows, the rest a line naming the file: `shown` then fits the dialog's 40
# lines, whatever the ranking's length (520).
RANKING_SHOWN = 20


def read_ranking(main: Path, found: list[dict]) -> tuple[list[dict], list[str], str | None]:
    """`RANKING_FILE`'s lines (513 R5), each `{"seed", "place", "priority", "by", "why"}` in its
    place's order, its problems against the candidates `found` (R6), each saying how to fix it,
    and the sha256 of its bytes. A ranking line is `<n>. <seed> — <high|normal|low> —
    <named|judged> — <why>`: ` -- ` for a dash, `<n>)`, a seed in backticks, any case and extra
    spaces all read; a heading, prose and a fenced block never. A file that is missing, or holds
    no line led by a seed, is no ranking: `([], [], None)`. The why is free text, split off last
    (`maxsplit=3`) so it may hold a dash, and nothing parses it again."""
    path = main / RANKING_FILE
    raw = path.read_bytes() if path.is_file() else b""
    lines, problems, places, placed, fenced = [], [], [], [], False
    for line in raw.decode("utf-8", errors="replace").splitlines():
        if factory.FENCE_RE.match(line):
            fenced = not fenced
            continue
        if fenced or line.lstrip().startswith("#"):
            continue
        numbered = RANK_NUMBER_RE.match(line)
        body = numbered.group(2) if numbered else RANK_BULLET_RE.match(line).group(1)
        parts = [p.strip() for p in PLAN_SEP_RE.split(body.strip(), maxsplit=3)]
        seed = parts[0].strip("`").strip()
        if not SEED_ID_RE.fullmatch(seed) or (not numbered and len(parts) < 2):
            continue  # prose, or a numbered line led by no seed
        placed.append(seed)
        if not numbered:
            problems.append(f'{seed} has no number: start its line with its place, as "1. '
                            f'{seed} — <priority> — <named|judged> — <why>"')  # fmt: skip
            continue
        places.append(int(numbered.group(1)))
        priority, by, why = (parts[1:] + ["", "", ""])[:3]
        if priority.lower() not in PRIORITIES:
            problems.append(f'{seed}\'s priority "{priority}" is none of high, normal or low: '
                            "write one of them")  # fmt: skip
        elif by.lower() not in RANKED_BY:
            problems.append(
                f'{seed}\'s source "{by}" is neither named nor judged: write named '
                "when the person named it, judged when you judged it in scope"
            )
        elif not why:
            problems.append(f"{seed} gives no why: end its line with one on why it sits there")
        else:
            lines.append({"seed": seed, "place": places[-1], "priority": priority.lower(),
                          "by": by.lower(), "why": why})  # fmt: skip
    if not placed:
        return [], [], None
    if sorted(places) != list(range(1, len(places) + 1)):
        problems.append(f"the places run {', '.join(map(str, places))}: number the lines 1 to "
                        f"{len(places)}, each once")  # fmt: skip
    ids = [i["id"] for i in found]
    problems += [f"{s} is placed twice: keep one line for it"
                 for s in dict.fromkeys(placed) if placed.count(s) > 1]  # fmt: skip
    problems += [f"{s} isn't a candidate within the bounds and the goal: take its line out, or "
                 "name it in --seeds" for s in dict.fromkeys(placed) if s not in ids]  # fmt: skip
    problems += [f"the ranking leaves out {i}: give it a line" for i in ids if i not in placed]
    return sorted(lines, key=lambda r: r["place"]), problems, hashlib.sha256(raw).hexdigest()


def unranked(found: list[dict]) -> list[str]:
    """The candidates from `next_up`'s `decide` group, the ones only a ranking lets in."""
    return [i["id"] for i in found if i.get("group") != "ready"]


def preview_ranking(main: Path, found: list[dict]) -> dict:
    """`--preview`'s `ranking` (R7): the file's repo-relative `path`, whether a candidate
    `needed` one, its `hash` (None with no ranking), its `lines` and its `problems`."""
    lines, problems, sha = read_ranking(main, found)
    return {"path": RANKING_FILE.as_posix(), "needed": bool(unranked(found)), "hash": sha,
            "lines": lines, "problems": problems}  # fmt: skip


def ranking_warnings(ranking: dict, found: list[dict]) -> list[str]:
    """Why `--preview` asks nothing for its ranking (R8): the file to write, or each problem."""
    path = ranking["path"]
    if ranking["problems"]:
        return [f"the ranking in {path}: {p}" for p in ranking["problems"]]
    if ranking["needed"] and not ranking["lines"]:
        return [f"a ranking is needed: {', '.join(unranked(found))} nobody ranked in the "
                f"register; write the ranking of every candidate to {path} in the main checkout "
                "and run --preview again"]  # fmt: skip
    return []


SHA_RE = re.compile(r"^[0-9a-f]{64}$")
RANKING_CHANGED = (
    "the ranking changed since the preview showed it: run --preview again and ask again"
)


def begin_ranking(
    main: Path, bounds: dict, goal: dict | None, sha: str | None
) -> tuple[list[dict] | None, list[str]]:
    """The ranking `--begin` fixes (513 R10): the file's lines, read again against the candidates
    as `status --json` gives them now, when its hash is `sha`, the one the preview showed; or
    the refusals. A candidate nobody ranked and no `sha`, a `sha` and no ranking in the file, a
    file that changed, or one with problems now, each refuses; so does a ranking the preview
    showed (the file holds one) passed no `sha`, since the yes approved its order."""
    items, _, _ = status_read(main)
    found = candidates(items, bounds, None, goal)
    lines, problems, now = read_ranking(main, found)
    path = RANKING_FILE.as_posix()
    if sha is None:
        if need := unranked(found):
            return None, [
                f"{', '.join(need)} nobody ranked in the register, and no --ranking: "
                f"write the ranking to {path}, run --preview again and ask again"
            ]
        if now:
            return None, [
                f"{path} holds a ranking, and no --ranking: pass the hash --preview "
                "printed, or write the file empty, run --preview again and ask again"
            ]
        return None, []
    if not SHA_RE.match(sha):
        return None, ["--ranking is the sha256 --preview printed as ranking.hash"]
    if now is None:
        return None, [f"--ranking names a ranking, and {path} holds no ranking: run --preview "
                      "again and ask again"]  # fmt: skip
    if now != sha:
        return None, [RANKING_CHANGED]
    if problems:
        return None, [f"the ranking in {path}, against the candidates now: {p}" for p in problems]
    return lines, []


def ranking_lines(lines: list[dict]) -> list[str]:
    """Each ranked seed as `shown` and the summary say it (R7, R15): `<n>. <seed> <priority>,
    <named by you|judged in scope by the supervisor>: <why>`."""
    return [f"{r['place']}. {r['seed']} {r['priority']}, {RANKED_BY.get(r['by'], r['by'])}: "
            f"{r['why']}" for r in lines]  # fmt: skip


def ranking_block(ranking: dict) -> list[str]:
    """`shown`'s block of the ranking, its first `RANKING_SHOWN` seeds and how many more its file
    holds (520), with how many of those the supervisor judged in scope, when any (526); empty with
    no ranking. A view alone: the hash and `lines` stay the whole's."""
    lines = ranking_lines(ranking["lines"])
    if not lines:
        return []
    more = len(lines) - RANKING_SHOWN
    judged = sum(r["by"] == "judged" for r in ranking["lines"][RANKING_SHOWN:])
    said = f" ({judged} {RANKED_BY['judged']})" if judged else ""
    return [RANK_HEAD, *lines[:RANKING_SHOWN],
            *([f"- … {more} more{said} in {ranking['path']}"] if more > 0 else [])]  # fmt: skip


# ---------------------------------------------------------------- the goal (231)


# A goal named by its id in the direction doc, and a register theme's form.
GOAL_ID_RE = re.compile(r"^[GM]\d+$")
THEME_GOAL = "theme:"
# The outcomes a goal's text ends with, `(O1, O3)`, which its title leaves out: `serves` holds them.
GOAL_CITES_RE = re.compile(r"\s*\(O\d+(?:\s*,\s*O\d+)*\)\s*$")
NO_GOAL = "no goal: state one with --goal"
NOT_OPEN = "isn't an open goal or milestone in the direction doc"
# Where a goal came from, as the WAIT's `shown`, the brief and the summary say it.
SOURCES = {"direction": "from the direction doc", "register": "suggested from the register",
           "stated": "stated in the bounds"}  # fmt: skip


def status_read(main: Path) -> tuple[list[dict], dict, str | None]:
    """`sdlc.py status --json`'s `next_up` items and its `direction` (231 R1), through the
    `sdlc.py` of the factory's own version, or why they can't be read. The direction carries the
    product doc's open `outcomes` too (253): None with no product doc, or none read."""
    code, data, said = factory._sdlc(["status", "--json"], main)
    empty = {"goals": [], "milestones": [], "problems": []}
    if code or data is None:
        return (
            [],
            {**empty, "outcomes": None},
            f"sdlc.py status couldn't be read: {said.strip()[-300:]}",
        )
    direction = data.get("direction") if isinstance(data.get("direction"), dict) else {}
    outcomes = data.get("outcomes")
    return (list((data.get("next_up") or {}).get("items") or []),
            {**{k: list(direction.get(k) or []) for k in empty},
             "outcomes": list(outcomes) if isinstance(outcomes, list) else None}, None)  # fmt: skip


def _item_title(item: dict) -> str:
    return item.get("name") or GOAL_CITES_RE.sub("", item.get("title") or "")


def goal_scope(arg: str, direction: dict, items: list[dict]) -> list[str] | None:
    """The seeds goal `arg` may take (R3): a milestone's `seeds`; a goal's, every seed of the
    milestones whose `Serves:` names it, None when none does; a theme's, its seeds of either
    group, so a named unranked seed of it isn't narrowed out (`candidates()` lets in only the
    named ones, 513 R4); a stated goal's, None. None narrows nothing: the planner judges what
    serves it."""
    if arg.startswith(THEME_GOAL):
        theme = arg[len(THEME_GOAL) :]
        return [i["id"] for i in items if i.get("id") and i.get("theme") == theme]
    if not GOAL_ID_RE.match(arg):
        return None
    if arg.startswith("M"):
        m = next((m for m in direction["milestones"] if m["id"] == arg), None)
        return list((m or {}).get("seeds") or [])
    serving = [m for m in direction["milestones"] if arg in (m.get("serves") or [])]
    if not serving:
        return None
    return list(dict.fromkeys(s for m in serving for s in m.get("seeds") or []))


def resolve_goal(
    arg: str | None, direction: dict, items: list[dict]
) -> tuple[dict | None, str | None]:
    """Goal `arg` read by its form (R2): `G<n>` or `M<n>` an open item of the direction doc
    (`direction`), `theme:<name>` a register theme, any other text the person's own; with its
    `source`, `arg`, `title`, `serves` and `scope`. (None, None) for no goal, (None, why) for an
    id the doc doesn't hold open."""
    arg = (arg or "").strip()
    if not arg:
        return None, None
    if GOAL_ID_RE.match(arg):
        found = next((i for i in [*direction["goals"], *direction["milestones"]]
                      if i["id"] == arg), None)  # fmt: skip
        if found is None:
            return None, f"{arg} {NOT_OPEN}"
        goal = {"source": "direction", "arg": arg, "title": _item_title(found),
                "serves": list(found.get("serves") or [])}  # fmt: skip
    elif arg.startswith(THEME_GOAL):
        theme = arg[len(THEME_GOAL) :].strip()
        if not theme:
            return None, "a theme goal names its theme: theme:<name>"
        arg = THEME_GOAL + theme
        goal = {"source": "register", "arg": arg, "title": f"the {theme} theme", "serves": []}
    else:
        goal = {"source": "stated", "arg": arg, "title": arg, "serves": []}
    return {**goal, "scope": goal_scope(arg, direction, items)}, None


def propose_goal(
    direction: dict, items: list[dict], bounds: dict
) -> tuple[dict | None, list[dict]]:
    """The goal `--preview` proposes when none is stated (R4), and up to three alternatives, each
    with its `count` of candidates within the bounds: the first open milestone, in the doc's
    order, with a candidate in its scope; else the theme with the most candidates (a tie to the
    theme whose best candidate ranks highest); else none. The alternatives are the other open
    milestones and goals with a candidate in scope, then the next themes."""
    found = candidates(items, bounds)
    ranked: list[dict] = []
    for item in [*direction["milestones"], *direction["goals"]]:
        goal, _ = resolve_goal(item["id"], direction, items)
        if goal and (n := len(candidates(items, bounds, None, goal))):
            ranked.append({**goal, "count": n})
    themes: dict[str, list[int]] = {}
    for at, item in enumerate(found):
        if item.get("theme"):
            themes.setdefault(item["theme"], []).append(at)
    for theme in sorted(themes, key=lambda t: (-len(themes[t]), themes[t][0])):
        goal, _ = resolve_goal(THEME_GOAL + theme, direction, items)
        ranked.append({**goal, "count": len(themes[theme])})
    pick = next((g for g in ranked if g["arg"].startswith("M")), None)
    pick = pick or next((g for g in ranked if g["source"] == "register"), None)
    if pick is None:
        return None, []
    return {k: v for k, v in pick.items() if k != "count"}, alternatives(ranked, pick["arg"])


GOAL_NEEDED = "the bounds need a goal (--goal), the one --preview named"


def begin_goal(main: Path, arg: str | None) -> tuple[dict | None, str | None]:
    """The goal `--begin` fixes (R6): `arg`, the one the preview named, resolved again against
    `status --json` as it is now, so the register moving since the yes can't swap the goal; or
    why not. Never a goal proposed here: no goal is a refusal."""
    if not (arg or "").strip():
        return None, GOAL_NEEDED
    items, direction, why = status_read(main)
    goal, refused = resolve_goal(arg, direction, items)
    if refused:
        return None, refused
    if why and goal["source"] != "stated":
        return None, why
    return goal, None


def register_ids(main: Path) -> list[str]:
    """The register's entry ids in the main checkout, in its order (R11): each `## [<id>] [tag]`
    heading `ENTRY_RE` reads, a fenced example never one."""
    lines = factory.register_text(main).splitlines()
    ids, fenced = [], False
    for line in lines:
        if factory.FENCE_RE.match(line):
            fenced = not fenced
        elif not fenced and (m := factory.run_records.ENTRY_RE.match(line)):
            ids.append(m.group(1))
    return list(dict.fromkeys(ids))


def alternatives(ranked: list[dict], chosen: str) -> list[dict]:
    """Up to three of `ranked`'s goals, other than `chosen`, each its `arg`, `source`, `title`
    and `count`."""
    keys = ("arg", "source", "title", "count")
    return [{k: g[k] for k in keys} for g in ranked if g["arg"] != chosen][:3]


# ---------------------------------------------------------------- the budgets (R24–R27)


def run_usd(main: Path, state: dict) -> float:
    """What the run cost: its own sessions', and each change it opened's (`change_usd()`)."""
    total = factory.run_cost(run_path(main, state))["usd"]
    for name, mine in (state.get("changes") or {}).items():
        total += change_usd(mine, name)
    return round(total, 4)


def change_usd(mine: dict, name: str | None = None) -> float:
    """A change's cost: its `runs/costs.jsonl` while its folder stands, never below the figure
    kept in its entry (`usd`, 729), which is all a landed change's removed folder leaves. A
    state written before 729 keeps none: a folder gone counts nothing."""
    tree = Path(mine["worktree"])
    folder = tree / factory.work_rel(tree) / (name or mine["name"])
    read = factory.run_cost(folder)["usd"] if folder.is_dir() else 0.0
    return max(read, mine.get("usd") or 0.0)


def keep_costs(state: dict) -> None:
    """Each change's cost as last read, kept in its entry, each pass of the loop (729)."""
    for name, mine in (state.get("changes") or {}).items():
        mine["usd"] = round(change_usd(mine, name), 4)


def landed_usd(main: Path, name: str) -> float:
    """What landed change `name` cost, read from `runs/costs.jsonl` at its own commit, the
    `Close` commit's parent, which holds its landing agents' runs too (729); 0 when none."""
    base = factory._base(main)
    rec = factory.closes(main, base)[0].get(name) if base else None
    if not rec:
        return 0.0
    rel = f"{factory.work_rel(main)}/{name}/{factory.run_records.COSTS.as_posix()}"
    text = factory._git(main, "show", f"{rec['commit']}:{rel}")
    return factory.costs_of(text.encode("utf-8"))["usd"] if text else 0.0


def spent(main: Path, state: dict) -> list[str]:
    """Why nothing new may start (R27): a budget reached, the dollar cap or the hours spent."""
    why = []
    debt, risk = factory.run_records.review_debt(state), factory.run_records.change_risk(state)
    if debt["spent"] >= debt["limit"]:
        why.append(f"review debt {debt['spent']} reached its limit {debt['limit']}")
    if risk["spent"] >= risk["limit"]:
        why.append(f"change risk {risk['spent']} reached its limit {risk['limit']}")
    return why + hard_stops(main, state)


def hard_stops(main: Path, state: dict) -> list[str]:
    """The dollar cap and the hours: once either is spent, no agent session starts at all."""
    why = []
    usd = run_usd(main, state)
    if usd >= state["bounds"]["usd"]:
        why.append(f"the run cost ${usd}, its cap ${state['bounds']['usd']}")
    if _since(state["started"]) >= state["bounds"]["hours"] * 3600:
        why.append(f"the run's {state['bounds']['hours']} hours are spent")
    return why


# ---------------------------------------------------------------- the code the run runs (248)


# The directories of each plugin's root that a step executes or reads as code: `sdlc`'s scripts,
# the templates `new` scaffolds from, the guides an unset doc resolves to, its hook and manifests;
# the factory's scripts, agent definitions, prompts and manifests. Never skills, docs or tests,
# which no step of a run executes.
SDLC_OWN = ("scripts/", "templates/", "guide/", "hooks/", ".claude-plugin/")
FACTORY_OWN = ("scripts/", "agents/", "prompts/", ".claude-plugin/")
CODE_CHANGED = "the plugin's own code changed under the run"


def _code_roots(in_place: bool) -> list[tuple[str, Path, tuple[str, ...]]]:
    """Each running plugin's root with its own directories, `sdlc`'s first: with `in_place`, its
    root only where the factory is read from `plugins/factory/` inside it, else wherever
    `sdlc_path()` finds the `sdlc` this factory runs."""
    own = Path(factory.FACTORY_ROOT)
    if in_place:
        home = own.parents[1] if (own.parents[1] / "scripts" / "sdlc.py").is_file() else None
    else:
        path, _ = factory.sdlc_path(own)
        home = path.parents[1] if path else None
    return [*([("sdlc", home, SDLC_OWN)] if home else []), ("factory", own, FACTORY_OWN)]


def own_paths(main: Path) -> list[str]:
    """The running plugins' own directories as repo paths, each ending in `/` so `risk_paths()`
    reads it as everything under it: only for a root that lies inside the main checkout, so `[]`
    for a plugin read from the marketplace cache, which no landing touches (R1)."""
    home = main.resolve()
    found = []
    for _, root, dirs in _code_roots(True):
        try:
            rel = root.resolve().relative_to(home).as_posix()
        except ValueError:
            continue
        found += [d if rel == "." else f"{rel}/{d}" for d in dirs]
    return found


def code_digests() -> dict[str, str]:
    """A sha256 of every file under the running plugins' own directories, wherever they are read
    from, keyed `sdlc/<path>` and `factory/<path>` in POSIX (R4). Bytecode Python writes beside a
    script it loads is no source and is skipped; a file that can't be read is left out, so it
    reads as changed."""
    found = {}
    for key, root, dirs in _code_roots(False):
        for d in dirs:
            for path in sorted((root / d).rglob("*")):
                rel = path.relative_to(root)
                if "__pycache__" in rel.parts or path.suffix == ".pyc" or not path.is_file():
                    continue
                try:
                    found[f"{key}/{rel.as_posix()}"] = hashlib.sha256(path.read_bytes()).hexdigest()
                except OSError:
                    continue
    return found


def code_changed(state: dict) -> list[str]:
    """The files of the running code whose digest differs from `--begin`'s, appeared or went;
    `[]` for a run begun with none, which is never checked (R6)."""
    was = state.get("code")
    if not isinstance(was, dict):
        return []
    now = code_digests()
    return sorted(k for k in {*was, *now} if was.get(k) != now.get(k))


# ---------------------------------------------------------------- the steps


def _env(main: Path) -> dict[str, str]:
    where = factory._slot_dir(main)
    lock = str(where / factory.run_records.AUTOPILOT_RUN_LOCK) if where else "held"
    return {**factory.loop_env(), factory.AUTOPILOT_RUN_ENV: lock}


def run_step(main: Path, argv: list[str], cwd: Path) -> dict:
    """One command of `factory.py`, as a subprocess under the run's env: its `argv`, exit
    (`code`), JSON (`out`) and stderr (`said`). The one place the loop starts a process; the memo
    is emptied before it starts (385 R2), though the loop runs with none (`git_memo_off()`)."""
    factory._git_forget()
    done = subprocess.run(
        [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd, env=_env(main),
        capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
    )  # fmt: skip
    try:
        data = json.loads(done.stdout)
    except ValueError:
        data = None
    out = data if isinstance(data, dict) else None
    return {"argv": list(argv), "code": done.returncode, "out": out,
            "said": (done.stderr or done.stdout or "")[-500:]}  # fmt: skip


def commands(step: str, **fill: object) -> list[list[str]]:
    """`AUTOPILOT_STEPS[step]` filled, one argv a template; a `{role}` template once a role."""
    out = []
    for template in AUTOPILOT_STEPS[step]:
        roles = fill.get("roles") or [] if "{role}" in template else [None]
        for role in roles:
            out.append([str(part).format(**fill, role=role) for part in template])
    return out


def _failed(result: dict) -> str | None:
    """Why a step's command failed, or None: a gate or a check that ran red is the next reading's
    to read, as the train's loop reads them."""
    out = result["out"] or {}
    if result["argv"][0] in ("gate", "accept") and not out.get("refusals"):
        return None
    if result["code"] or out.get("problem") or out.get("refusals"):
        why = out.get("problem") or "; ".join(out.get("refusals") or [])
        return why or result["said"].strip()[-300:] or f"exit {result['code']}"
    return None


def run_all(main: Path, argvs: list[list[str]], cwd: Path, together: bool = False) -> list[dict]:
    """Each argv in turn, stopping at the first that fails; with `together`, all at once."""
    if together and len(argvs) > 1:
        with ThreadPoolExecutor(len(argvs)) as pool:
            return list(pool.map(lambda a: run_step(main, a, cwd), argvs))
    results = []
    for argv in argvs:
        results.append(run_step(main, argv, cwd))
        if _failed(results[-1]):
            break
    return results


def _round_of(result: dict) -> int | None:
    m = re.search(r"build/round-(\d+)\.md$", ((result.get("out") or {}).get("to")) or "")
    return int(m.group(1)) if m else None


def change_step(main: Path, name: str, mine: dict) -> dict:
    """One step of change `name`, in its worktree, from where it stands (`mine["place"]`): its
    spec (Tier 2) or its move to `stage: build` (Tier 1), or a building change's next step as
    `verdicts` names it (`build_step()`). Runs in a worker; returns what happened, which the loop
    applies to the state."""
    tree, num = Path(mine["worktree"]), name.split("-")[0]
    if mine["place"] in ("spec", "start"):
        results = run_all(main, commands(mine["place"], num=num), tree)
        failed = next((w for r in results if (w := _failed(r))), None)
        if failed:
            return {"results": results, "hold": f"{mine['place']}: {failed}"}
        copied = {"kind": "spec", "change": name, "id": "spec", "text": "spec.md copied unseen",
                  "answer": "write-spec --by autopilot"}  # fmt: skip
        calls = [copied] if mine["place"] == "spec" else []
        return {"results": results, "place": "building", "calls": calls}
    return build_step(main, name, mine, tree, num)


def build_step(main: Path, name: str, mine: dict, tree: Path, num: str) -> dict:
    """A building change's step (R14): `decisions` and `verdicts`, then the commands its `next`
    names in `AUTOPILOT_STEPS`; a `decide` answered as autopilot (R17), a `handback` or `done`
    finished at `stage: test` (or held, R19), and `stop`, `upgrade`, `spec`, `move`, `amend` or
    `rewrite` held (R18; 241 R15; 517 R15)."""
    read = run_all(main, commands("read", num=num, head=mine["head"]), tree)
    reading = (read[-1]["out"] or {}) if len(read) == 2 else {}
    if not reading.get("next"):
        return {"results": read, "hold": f"verdicts couldn't be read: {read[-1]['said'][-200:]}"}
    nxt, rnd = reading["next"], reading.get("round")
    out: dict = {"results": list(read), "reading": {k: reading.get(k) for k in (
        "next", "round", "limit", "built", "decision", "way", "problems", "parked")}}  # fmt: skip
    if nxt == "parked":
        # A host resource is held (222 R15): no command runs; the loop waits out the retry.
        return {**out, "parked": reading.get("parked") or {}}
    if nxt == "stop" and reading.get("way") == "mend":
        out["results"] += run_all(
            main, commands("mend", num=num, roles=reading.get("mend")), tree, together=True
        )
        return out
    if nxt in ("stop", "upgrade", "spec", "move", "amend", "rewrite"):
        why = {"upgrade": factory.AUTOPILOT_UPGRADES, "move": factory.AUTOPILOT_MOVES,
               "amend": factory.AUTOPILOT_AMENDS, "rewrite": factory.AUTOPILOT_REWRITES,
               "spec": "an upgraded change's spec is the person's"}.get(nxt)  # fmt: skip
        return {
            **out,
            "hold": why or "verdicts stopped: " + "; ".join(reading.get("problems") or []),
        }
    if nxt == "decide":
        return {**out, **answer_calls(main, name, tree, num, reading.get("pending") or [], True)}
    if nxt in ("handback", "done"):
        return {**out, **finish(main, name, mine, tree, num)}
    if nxt == "review":
        argvs = commands("review", num=num, roles=reading.get("missing"))
        out["results"] += run_all(main, argvs, tree, together=True)
        return out
    if nxt not in AUTOPILOT_STEPS:
        return {**out, "hold": f"the loop can't take the step {nxt!r}"}
    results = []
    for argv in commands(nxt, num=num, round="{round}"):
        if argv[0] == "snapshot":
            n = _round_of(results[-1]) if results else None
            argv = argv[:3] + [str(n or rnd or 1)]
        results.append(run_step(main, argv, tree))
        if _failed(results[-1]):
            break
        # An agent that parked started no session (468), so its round has nothing to snapshot.
        if argv[0] == "agent" and (results[-1]["out"] or {}).get("parked"):
            break
    out["results"] += results
    return out


def answer_calls(
    main: Path, name: str, tree: Path, num: str, ids: list[str], carry_on: bool
) -> dict:
    """Each open ledger line in `ids` answered as autopilot (`answer --by autopilot`), each a call
    with its text, options and why, then, for a blocking line (`carry_on`), the builder told the
    answer (`agent --task decided`). A line the script won't answer holds the change."""
    folder = tree / factory.work_rel(tree) / name
    by_id = {d["id"]: d for d in factory.read_ledger(folder)}
    results, calls = [], []
    for ident in ids:
        result = run_step(main, commands("answer", num=num, decision=ident)[0], tree)
        results.append(result)
        if why := _failed(result):
            return {"results": results, "calls": calls, "hold": f"{ident}: {why}"}
        d = by_id.get(ident) or {}
        calls.append({"kind": d.get("kind"), "change": name, "id": ident, "text": d.get("text"),
                      "options": d.get("options") or [], "why": d.get("why"),
                      "answer": (result["out"] or {}).get("answer")})  # fmt: skip
        if carry_on:
            results += run_all(main, commands("decided", num=num, decision=ident), tree)
            if why := _failed(results[-1]):
                return {"results": results, "calls": calls, "hold": f"decided {ident}: {why}"}
    return {"results": results, "calls": calls}


def finish(main: Path, name: str, mine: dict, tree: Path, num: str) -> dict:
    """A change whose decision is in: held for any cause `hold_causes()` finds, and handed back at
    `stage: test` for the person's landing as the supervisor's own step 3 does (265), whatever
    its decision; else its open defaults and blocking lines answered as autopilot (an open look
    is a hold first, 465 R12), and set at `stage:
    test`, ready to land."""
    folder = tree / factory.work_rel(tree) / name
    causes = hold_causes(main, tree, folder, mine)
    if causes:
        # The move's result is left out: a refused one is no cause, and `hand_back()` retries it.
        run_all(main, commands("finish", num=num), tree)
        return {"hold": "; ".join(causes)}
    open_ids = [d["id"] for d in factory.read_ledger(folder) if d["open"]]
    out = answer_calls(main, name, tree, num, open_ids, False)
    if out.get("hold"):
        return out
    results = out["results"] + run_all(main, commands("finish", num=num), tree)
    if why := _failed(results[-1]):
        return {**out, "results": results, "hold": f"stage test: {why}"}
    return {**out, "results": results, "place": "ready"}


def unbuilt_defaults(folder: Path, lines: list[dict]) -> list[dict]:
    """The defaults among the ledger's `lines` the build never made (218): a line a builder raised
    is its own build, but one a reviewer or the approver raised counts as built only when a
    builder report of a later round (`build/round-<R>.md`, R past the round its `source` names)
    holds a `- BUILT: D<n>` line for it, outside a code fence (`run_records.unfenced_lines()`,
    228 R8).
    `hold_causes()` passes the open ones autopilot would answer, kept here, its one caller, since
    `cmd_ask()` reads `factory.unbuilt_answers()` (456). Each as its id, source and question."""
    built: dict[str, int] = {}
    for path in sorted((folder / "build").glob("round-*.md")):
        m = re.fullmatch(r"round-(\d+)\.md", path.name)
        if not m:
            continue
        for line in factory.run_records.unfenced_lines(path.read_text(encoding="utf-8")):
            if b := factory.run_records.BUILT_RE.match(line):
                built[b.group(1)] = max(built.get(b.group(1), 0), int(m.group(1)))
    found = []
    for d in lines:
        if d["kind"] != "default" or d["source"].startswith("builder"):
            continue
        # A source naming no round (a supervisor's) reads as round 0: any `- BUILT:` line counts.
        raised = re.search(r"round (\d+)$", d["source"])
        if built.get(d["id"], 0) > (int(raised.group(1)) if raised else 0):
            continue
        found.append({"id": d["id"], "source": d["source"], "question": d["text"]})
    return found


def hold_causes(main: Path, tree: Path, folder: Path, mine: dict) -> list[str]:
    """Why a change with its decision in is held (R19, R21): a path in the base branch's
    `[autopilot] guards`, a path of the code the run runs (`own_paths()`, 248), whatever `guards`
    says, a `- CONTRACT:` or `- RELAX:` line in any reply of its run, an
    ESCALATE whose approver asks to reconsider the approach or gives a `gate` reason, an open
    default a reviewer or the approver raised that no later build made (`unbuilt_defaults()`,
    218), which `finish()` would otherwise answer and land unbuilt, or an acceptance check
    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, an open
    current look (465 R12), the person's choice, or a blocking line autopilot answered `add a
    requirement:`. Skills' cases, and what `land-check`
    excludes, are read at landing (`land_batch()`)."""
    causes = contract_lines(folder)
    base = factory._base(tree)
    changed = factory._changed_paths(tree, base) if base else []
    touched = factory.risk_paths(changed, mine["guards"])
    if touched:
        causes.append(f"touches guarded paths: {', '.join(touched[:5])}")
    if runs := factory.risk_paths(changed, own_paths(main)):
        causes.append(f"touches the code this run runs: {', '.join(runs[:5])} (held whatever "
                      "guards says: a run never lands the code it runs)")  # fmt: skip
    decision = folder / "decision.md"
    if factory.read_decision(folder)[0] == "ESCALATE":
        if factory.run_records.reconsider_section(decision.read_text(encoding="utf-8")):
            causes.append("the approver asks to reconsider the approach")
        if any(r["kind"] == "gate" for r in factory.escalation_reasons(folder)):
            causes.append("the approver escalated on the gate")
    ledger = factory.read_ledger(folder)
    open_lines = [d for d in ledger if d["open"]]
    if unbuilt := unbuilt_defaults(folder, open_lines):
        ids = ", ".join(d["id"] for d in unbuilt)
        causes.append(f"a reviewer's or the approver's default no build made: {ids}")
    # Autopilot never ticks a finding, so an open one is one no person has seen; and a requirement
    # added to the spec is the person's alone, never autopilot's answer (378 R14).
    for d in open_lines:
        if d["kind"] == "finding":
            causes.append(f"a finding no person has seen: {d['id']}")
        elif d["kind"] == "look":
            # An actionable look is the person's choice (465 R12): autopilot never answers one.
            causes.append(f"a look only the person answers: {d['id']}")
    for d in factory.amend_answers(ledger, "autopilot"):
        causes.append(f"a requirement only the person adds: {d['id']}")
    checks, why = factory.landing._checks_now(folder, tree)
    if why:
        causes.append(f"its acceptance checks can't be read: {why}")
    for check in checks:
        if refused := factory.landing.read_only_command(check["command"], tree):
            causes.append(f"acceptance check {check['name']!r} isn't read-only: {refused}")
    return causes


def contract_lines(folder: Path) -> list[str]:
    """Each `- CONTRACT:` or `- RELAX:` line an agent's reply in the change's folder holds."""
    found = []
    for path in sorted(folder.rglob("*.md")):
        rel = path.relative_to(folder).as_posix()
        if not rel.startswith(("build/", "reviews/", "decision", "runs/spec-draft")):
            continue
        for m in CONTRACT_RE.finditer(path.read_text(encoding="utf-8", errors="replace")):
            found.append(f"{rel}: {m.group(1)}: {m.group(2)}")
    return found


# ---------------------------------------------------------------- opening seeds (R11, R12)


def plan_wave(main: Path, state: dict, items: list[dict], room: int) -> dict:
    """The planner's next plan (231 R8) toward the run's goal: every candidate placed, at most
    `room` of them in its WAVE lines, which are the wave, in order. The script refuses a reply
    `read_plan()` won't read and asks once more with the refusal (the planner's mend); a second
    refusal ends the planning."""
    ranking = state.get("ranking")
    found = candidates(items, state["bounds"], state, state.get("goal"), ranking)
    if not found:
        return {"wave": [], "why": "no candidate is left within the bounds"}
    problem, results = None, []
    level = state["bounds"]["level"]
    for _ in range(2):
        write_brief(main, state, "wave", wave_brief(state, found, room, problem))
        result = run_step(main, commands("wave")[0], main)
        results.append(result)
        if why := _failed(result):
            return {"wave": [], "why": f"the planner failed: {why}", "results": results}
        plan, problem = read_plan(main, result, found, room, level, ordered=bool(ranking))
        if problem is None:
            wave = [w["seed"] for w in plan["wave"]]
            why = None if wave else "the planner opened no seed: each candidate waits or was left"
            return {"wave": wave, "plan": plan, "why": why, "results": results}
    return {"wave": [], "why": f"the planner's plan was refused twice: {problem}",
            "results": results}  # fmt: skip


def read_plan(
    main: Path, result: dict, found: list[dict], room: int, level: int, ordered: bool = False
) -> tuple[dict | None, str | None]:
    """The plan a planner's reply holds (R8): its `groups`, each a `## ` heading's risk with its
    `- WAVE: <seed> — tier <n> — <why>` and `- WAITS: <seed> — <why>` lines; its `wave` and
    `waits`, each line with its group; and its `leave`, `- LEAVE: <seed> — fixed|wrong|off-goal
    — <what shows it>` lines, anywhere. Or why the script refuses it: a candidate placed in no
    line or two, a line outside a group, a WAVE with no tier or one past `level`, an empty
    reason, a fixed or wrong LEAVE citing no path in `main`, a seed that isn't a candidate, or
    more WAVE lines than `room`; and, `ordered` (the run has an approved ranking, 513 R13), WAVE
    lines out of `found`'s order, so a seed is held back only by a line saying why."""
    to = (result["out"] or {}).get("to")
    text = (main / to).read_text(encoding="utf-8") if to and (main / to).is_file() else ""
    ids = [i["id"] for i in found]
    plan: dict = {"groups": [], "wave": [], "waits": [], "leave": []}
    problems, placed, group, fenced = [], [], None, False
    for line in text.splitlines():
        if factory.FENCE_RE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        if g := PLAN_GROUP_RE.match(line):
            group = {"risk": g.group(1), "wave": [], "waits": []}
            plan["groups"].append(group)
            continue
        m = PLAN_LINE_RE.match(line)
        if not m:
            continue
        tag, parts = m.group(1), PLAN_SEP_RE.split(m.group(2), maxsplit=2)
        seed = parts[0].strip()
        placed.append(seed)
        if tag != "LEAVE" and group is None:
            problems.append(f"{tag} {seed} sits outside a `## <risk>` group")
            continue
        if tag == "WAVE":
            tier = TIER_RE.match(parts[1].strip()) if len(parts) > 1 else None
            if not tier:
                problems.append(f"WAVE {seed} has no `tier <1|2>`")
                continue
            if int(tier.group(1)) not in LEVELS or int(tier.group(1)) > level:
                problems.append(f"WAVE {seed} is tier {tier.group(1)}, past the level {level}")
                continue
            why = parts[2].strip() if len(parts) > 2 else ""
            row = {"seed": seed, "tier": int(tier.group(1)), "why": why, "group": group["risk"]}
        elif tag == "WAITS":
            why = PLAN_SEP_RE.split(m.group(2), maxsplit=1)[1:]
            why = why[0].strip() if why else ""
            row = {"seed": seed, "why": why, "group": group["risk"]}
        else:
            kind = parts[1].strip() if len(parts) > 1 else ""
            why = parts[2].strip() if len(parts) > 2 else ""
            if kind not in LEAVE_KINDS:
                problems.append(f"LEAVE {seed} needs a kind: {', '.join(LEAVE_KINDS)}")
                continue
            if why and kind != "off-goal" and not cited_paths(main, why):
                problems.append(f"LEAVE {seed} is {kind} but names no repo path that exists")
                continue
            row = {"seed": seed, "kind": kind, "why": why}
        if not why:
            problems.append(f"{tag} {seed} gives no reason")
            continue
        key = {"WAVE": "wave", "WAITS": "waits", "LEAVE": "leave"}[tag]
        plan[key].append(row)
        if key != "leave":
            group[key].append(row)
    if unknown := [p for p in dict.fromkeys(placed) if p not in ids]:
        problems.append(f"not candidates: {', '.join(unknown)}")
    if twice := [i for i in ids if placed.count(i) > 1]:
        problems.append(f"placed twice: {', '.join(twice)}")
    if nowhere := [i for i in ids if i not in placed]:
        problems.append(f"placed in no line: {', '.join(nowhere)}")
    if len(plan["wave"]) > room:
        problems.append(f"{len(plan['wave'])} WAVE lines, past the room for {room}")
    if ordered and (pair := out_of_order([w["seed"] for w in plan["wave"]], ids)):
        late, early = pair
        problems.append(f"WAVE {late} comes before {early}, out of the approved order: keep the "
                        f"order, or hold {early} back with a WAITS line saying why")  # fmt: skip
    return (None, "; ".join(problems)) if problems else (plan, None)


def out_of_order(wave: list[str], ids: list[str]) -> tuple[str, str] | None:
    """The first pair of `wave`'s seeds out of `ids`' order: the one placed first that the order
    puts later, and the one after it that the order puts earlier. A seed not in `ids` is never
    one (`read_plan()` refuses it on its own)."""
    latest = None
    for seed in (s for s in wave if s in ids):
        if latest is not None and ids.index(seed) < ids.index(latest):
            return latest, seed
        if latest is None or ids.index(seed) > ids.index(latest):
            latest = seed
    return None


def cited_paths(main: Path, text: str) -> list[str]:
    """The repo-relative paths `text` names that exist in the main checkout: never an absolute
    one, nor one climbing out with `..`, compared as POSIX text."""
    found = []
    for m in PATH_WORD_RE.finditer(text):
        # Quotes and brackets off either end, a sentence's stop off the end: `.gitignore` kept.
        word = (m.group(1) or m.group(2)).strip("\"'()[]").rstrip(",;:.!?")
        word = LINE_SUFFIX_RE.sub("", word)
        rel = word.replace("\\", "/")
        if not rel or rel.startswith("/") or re.match(r"^[A-Za-z]:", rel):
            continue
        if ".." in rel.split("/") or rel in (".", ""):
            continue
        if (main / rel).exists():
            found.append(rel)
    return found


def goal_lines(goal: dict | None) -> list[str]:
    """The goal as the brief and the summary say it, or that a run begun before goals has none."""
    if goal is None:
        return ["Goal: none (begun before goals)"]
    lines = [
        f'- Goal: {goal["arg"]} "{goal["title"]}"',
        f"- Source: {goal['source']} ({SOURCES.get(goal['source'], goal['source'])})",
    ]
    if goal.get("serves"):
        lines.append(f"- Serves: {', '.join(goal['serves'])}")
    return lines


PLANNER_BY = {"named": "named by the person", "judged": "judged in scope by the supervisor"}


def wave_brief(state: dict, found: list[dict], room: int, problem: str | None) -> str:
    """The planner's brief (R7): the goal and the level, then the room, the candidates (already
    narrowed to the goal's scope), what is in flight, and a refused reply's refusal. Under the
    run's ranking the candidates are the order the person approved, each with its priority, its
    source and its why, and the one way to depart from it (513 R12)."""
    ranked = {r["seed"]: r for r in state.get("ranking") or []}
    title = "in the order the person approved" if ranked else "in rank order"
    lines = ["# Brief", "", "## Goal", "", *goal_lines(state.get("goal")), "",
             f"Level: {state['bounds']['level']}", "", f"Room: {room}", "",
             f"## Candidates, {title}", ""]  # fmt: skip
    if ranked:
        lines += ["Open them in this order: hold one back only with a WAITS or LEAVE line saying "
                  "why. A WAVE line out of this order is refused.", ""]  # fmt: skip
    for i in found:
        r = ranked.get(i["id"])
        said = f" — {r['priority']}, {PLANNER_BY.get(r['by'], r['by'])}: {r['why']}" if r else ""
        lines.append(f"- {i['id']} [{i.get('kind')}] {i.get('title')} ({i.get('label')}, theme "
                     f"{i.get('theme') or 'none'}){said}")  # fmt: skip
    lines += ["", "## In flight", ""]
    lines += [f"- {n}: {m['place']}" for n, m in state["changes"].items()] or ["- nothing"]
    if problem:
        lines += ["", "## Your last reply was refused", "", problem]
    return "\n".join(lines) + "\n"


def write_brief(main: Path, state: dict, name: str, text: str) -> Path:
    path = run_dir(main, state) / "briefs" / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def seed_text(main: Path, seed: str) -> str:
    """The register entry for `seed`, its heading and its lines, from the main checkout."""
    lines = factory.register_text(main).splitlines()
    out, inside = [], False
    for line in lines:
        m = factory.run_records.ENTRY_RE.match(line)
        if m:
            inside = m.group(1) == seed
        elif inside and factory.ENTRY_END_RE.match(line):
            inside = False
        if inside:
            out.append(line)
    return "\n".join(out).strip() + "\n"


def open_seed(
    main: Path, state: dict, seed: str, opened: dict[str, str], issues: list[int] | None = (),
    planned: dict | None = None, direction: dict | None = None,
) -> dict:  # fmt: skip
    """Open `seed` as a change (R12): the intent-writer drafts its intent, `sdlc.py new` makes its
    worktree at the tier the draft says (never above the bounds' level), and the draft is written
    as its `intent.md` with `idea:`, `serves:`, `origin:` and `opened_by: autopilot` stamped in
    by line. `opened` maps the seeds opened before it in the run to their change, so a
    `depends_on:` naming one reads as that change. `issues`, the seed's `Issue:` numbers, become
    its `closes:` line, as `/sdlc:intent` writes it, so the landing's `issue` signal and the
    issue's close still hold; None (a line that can't be read) holds the seed before any agent
    runs (D9). `planned`, the planner's WAVE line for it, goes into the brief as `Planned:` after
    the entry (231 R10): the draft's own `tier:` still decides. `direction`, `status_read()`'s,
    gives the open outcomes and goals its `serves:` is kept to (`intent_serves()`); its `origin:`
    is the seed's (`seed_origin()`) and its heading gets its number (253)."""
    if issues is None:
        return {"seed": seed, "hold": "its Issue: line isn't #N, so its closes: can't be written",
                "results": []}  # fmt: skip
    brief = seed_text(main, seed)
    if planned:
        brief += f"\nPlanned: tier {planned['tier']}, {planned['group']}: {planned['why']}\n"
    write_brief(main, state, f"intent-{seed}", brief)
    result = run_step(main, commands("intent", seed=seed)[0], main)
    if why := _failed(result):
        return {"seed": seed, "hold": f"the intent-writer failed: {why}", "results": [result]}
    to = (result["out"] or {}).get("to")
    reply = (main / to).read_text(encoding="utf-8") if to and (main / to).is_file() else ""
    _, draft, _ = factory.split_draft(reply)
    meta = factory.run_records.frontmatter(draft)
    slug, tier = _slug(meta.get("slug") or ""), meta.get("tier")
    if not slug or tier not in ("1", "2"):
        return {"seed": seed, "hold": "the intent-writer's draft has no slug or tier 1|2",
                "results": [result]}  # fmt: skip
    if int(tier) > state["bounds"]["level"]:
        return {"seed": seed, "hold": f"tier {tier} is past the run's level "
                f"{state['bounds']['level']}", "results": [result]}  # fmt: skip
    raw = meta.get("depends_on") or ""
    after = [s for s in SEED_ID_RE.findall(raw) if s not in opened]
    depends = sorted(
        {
            *CHANGE_ID_RE.findall(SEED_ID_RE.sub("", raw)),
            *(opened[s].split("-")[0] for s in SEED_ID_RE.findall(raw) if s in opened),
        }
    )
    code, _, said = factory._sdlc(["new", slug, "--tier", tier, "--worktree", "--seed", seed], main)
    created = next(
        (m.group(1) for line in said.splitlines() if (m := CREATED_RE.match(line))), None
    )
    if code or not created:
        return {"seed": seed, "hold": f"sdlc.py new refused: {said.strip()[-300:]}",
                "results": [result]}  # fmt: skip
    tree = next((p for p, b in factory.worktrees(main) if b == created), None)
    if tree is None:
        return {"seed": seed, "hold": f"{created} has no worktree", "results": [result]}
    folder = tree / factory.work_rel(tree) / created
    intent = folder / "intent.md"
    direction = direction or {}
    serves = intent_serves(state.get("goal"), meta.get("serves") or "",
                           direction.get("outcomes"), direction.get("goals") or [])  # fmt: skip
    intent.write_text(
        opened_intent(intent.read_text(encoding="utf-8"), draft, seed, depends, list(issues),
                      number=created.split("-")[0], serves=serves,
                      origin=seed_origin(main, seed)),
        encoding="utf-8", newline="\n",
    )  # fmt: skip
    own = int(created.split("-")[0])
    if own in [int(n) for n in issues]:
        # Off its `closes:`, so the ledger keeps it for the landing's `issue` signal (585).
        try:
            factory.record_own_issue(main, folder, own)
        except OSError as e:
            return {"seed": seed, "hold": f"couldn't record #{own} in the ledger: {e}",
                    "results": [result]}  # fmt: skip
    head = factory._git(tree, "rev-parse", "--short", "HEAD") or ""
    return {"seed": seed, "change": created, "worktree": str(tree), "tier": int(tier),
            "depends": depends, "after": after, "head": head, "results": [result],
            "call": {"kind": "intent", "change": created, "id": seed,
                     "text": f"intent opened from seed {seed}",
                     "answer": f"tier {tier}"}}  # fmt: skip


def _slug(text: str) -> str:
    """A kebab-case slug, as `sdlc.py new` makes one; `new` checks it again."""
    return re.sub(r"-{2,}", "-", re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-"))


# An outcome id on a goal's or the intent-writer's `serves:` line, and a goal id to read through.
OUTCOME_ID_RE = re.compile(r"\bO\d+\b")
GOAL_REF_RE = re.compile(r"\bG\d+\b")
# The template's heading, `# NNN — TITLE`, as a draft keeps it: given the change's number.
NNN_HEADING_RE = re.compile(r"^# NNN\b", re.M)
ORIGIN_LINE_RE = re.compile(r"^Origin:\s*(\S+)", re.M)


def seed_origin(main: Path, seed: str) -> str:
    """The intent's `origin:` (253): `host` when the seed's register entry says `Origin: host`,
    else `self`. Read from the register, never chosen by the intent-writer."""
    m = ORIGIN_LINE_RE.search(seed_text(main, seed))
    return "host" if m and m.group(1).lower() == "host" else "self"


def intent_serves(
    goal: dict | None, written: str, outcomes: list[str] | None, goals: list[dict]
) -> str | None:
    """The `serves:` value an intent autopilot opens carries (253): the run's goal's outcomes (a
    goal id read through the direction's open `goals`), else the intent-writer's own `written`
    ids, each kept only while the product doc holds it open (`outcomes`), else `none`, so a bad
    pick never fails `vet`. None, no line at all, when there is no product doc (`outcomes`
    None), where `vet` refuses one. Autopilot's call, as `opened_by: autopilot` marks it."""
    if outcomes is None:
        return None
    by_goal = {g.get("id"): g.get("serves") or [] for g in goals}
    from_goal = [
        o
        for ref in (goal or {}).get("serves") or []
        for o in (by_goal.get(ref, []) if GOAL_REF_RE.fullmatch(ref) else [ref])
    ]
    for found in (from_goal, OUTCOME_ID_RE.findall(written or "")):
        kept = [o for o in dict.fromkeys(found) if o in outcomes]
        if kept:
            return f"[{', '.join(kept)}]"
    return "none"


def opened_intent(
    scaffold: str, draft: str, seed: str, depends: list[str], closes: list[int] = (), *,
    number: str | None = None, serves: str | None = None, origin: str | None = None,
) -> str:  # fmt: skip
    """The scaffold `new` wrote, its frontmatter kept line for line (`id:` as it is, never through
    YAML), `idea:`, `depends_on:`, `closes:` (when the seed names issues besides the change's own
    `number`, 585 R10), `serves:` (when there is a product doc), `origin:` and `opened_by:
    autopilot` set by line, then the draft's body, its first `# NNN` heading given the change's
    `number` (253)."""
    lines = scaffold.splitlines(keepends=True)
    close = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
    if not lines or lines[0].strip() != "---" or close is None:
        return draft
    head = lines[1:close]
    values = {"idea": seed, "depends_on": f"[{', '.join(depends)}]" if depends else "",
              "opened_by": "autopilot"}  # fmt: skip
    # Never the change's own number, which `new` took from the seed's issue (585 R10).
    closes = [n for n in closes if not number or int(n) != int(number)]
    if closes:
        values["closes"] = f"[{', '.join(str(n) for n in closes)}]"
    if serves is not None:
        values["serves"] = serves
    if origin is not None:
        values["origin"] = origin
    for key, value in values.items():
        line = f"{key}: {value}".rstrip() + "\n"
        at = next((i for i, ln in enumerate(head) if ln.startswith(f"{key}:")), None)
        if at is None:
            head.append(line)
        else:
            head[at] = line
    body_lines = draft.splitlines(keepends=True)
    end = next((i for i, ln in enumerate(body_lines) if i and ln.strip() == "---"), None)
    body = "".join(body_lines[end + 1 :] if end is not None else body_lines)
    if number:
        body = NNN_HEADING_RE.sub(f"# {number}", body, count=1)
    return "".join(["---\n", *head, "---\n", "\n" if not body.startswith("\n") else "", body])


def open_wave(main: Path, state: dict, items: list[dict], room: int) -> dict:
    """The planner's wave, each seed in it opened in its order, the budgets read before each
    (R27): an intent opened is a call, so a spent debt opens no more."""
    planned = plan_wave(main, state, items, room)
    # The product doc's open outcomes and the direction's goals, read once for the wave (253).
    _, direction, _ = status_read(main) if planned["wave"] else ([], {}, None)
    opened, done = {s: m["change"] for s, m in state["seeds"].items() if m.get("change")}, []
    issues = {i.get("id"): i.get("issues", []) for i in items}
    lines = {w["seed"]: w for w in (planned.get("plan") or {}).get("wave") or []}
    for seed in planned["wave"]:
        if spent(main, state):
            break
        got = open_seed(main, state, seed, opened, issues.get(seed, []), lines.get(seed), direction)
        if got.get("change"):
            opened[seed] = got["change"]
            state["calls"].append(got["call"])
        done.append(got)
    return {**planned, "opened": done}


# ---------------------------------------------------------------- landing (R15, R21)


def landing_due(state: dict, batch: int) -> list[str]:
    """The ready changes to land now, or []: none while a change still building is nearly ready
    and has been for less than `wait` minutes, unless the ready ones already fill a batch."""
    ready = [n for n, m in state["changes"].items() if m["place"] == "ready"]
    if not ready:
        return []
    if len(ready) >= batch:
        return ready[:batch]
    wait_s = state["config"]["wait"] * 60
    for mine in state["changes"].values():
        if mine["place"] == "building" and factory.nearly_ready(mine.get("reading") or {}):
            since = mine.get("near_since")
            if since is None or _since(since) < wait_s:
                return []
    return ready


# Why a change whose own acceptance checks ran out of time is held.
CHECKS_TIMED_OUT = "its acceptance checks timed out"
# Why a change whose own acceptance checks failed, or were refused a run, is held.
CHECKS_FAILED = "its acceptance checks didn't pass"


def land_checked(main: Path, left: list[str], held: dict, results: list, kinds: dict) -> list[str]:
    """`land-check` on `left`, read: each change it excludes, or whose signals only the person
    may land past (skills' cases, a person's step, the probe, `commands`, `unbuilt`), into `held`
    in its words; each one's signal kinds into `kinds`; the result into `results`. The rest of
    `left`, which may land, in `land-check`'s order. `land_batch()` reads it before a train
    begins, and `resume_train()` before a train it left runs again (729 D3)."""
    ids = [n.split("-")[0] for n in left]
    check = run_step(main, ["land-check", *ids], main)
    results.append(check)
    out = check["out"] or {}
    for entry in out.get("excluded") or []:
        held[entry["change"]] = "land-check excludes it: " + "; ".join(entry.get("excluded") or [])
    batch: list[str] = []
    for entry in out.get("batch") or []:
        pairs = list(zip(entry.get("signal_kinds") or [], entry.get("signals") or [], strict=False))
        kinds[entry["change"]] = pairs
        if any(k == "cases" for k, _ in pairs):
            held[entry["change"]] = "skills' cases are in its scope: they never run unattended"
        elif any(k == "person" for k, _ in pairs):
            held[entry["change"]] = "a person's step is in it: only the person runs or confirms it"
        elif probed := [s for k, s in pairs if k == "probe"]:
            # The host flagged it before the gate (365 R10): only the person weighs that.
            held[entry["change"]] = "the host's probe flagged it: " + probed[0]
        elif named := [s for k, s in pairs if k == "commands"]:
            # Its own config sets what a later close runs (452 R10): only the person weighs that.
            held[entry["change"]] = ("it sets what a close runs: only the person's yes lands "
                                     "it: " + named[0])  # fmt: skip
        elif unbuilt := [s for k, s in pairs if k == "unbuilt"]:
            # What the build doesn't follow yet (456 R27): only the person's patch round builds it.
            held[entry["change"]] = (
                f"an answer, kept change or patch round the build doesn't follow yet: "
                f"{unbuilt[0]}; only the person's patch round builds it"
            )
        elif entry["change"] in left:
            batch.append(entry["change"])
    return batch


def begin_signals(batch: list[str], kinds: dict) -> list[str]:
    """`train --begin`'s `--signals` items for `batch` (817 R4): each change's distinct signal
    kinds, in the order `land_checked()` read them into `kinds` (its `(kind, text)` pairs), or
    `none`; the loop's own reading, recorded as the landing's."""
    out = []
    for name in batch:
        said = list(dict.fromkeys(k for k, _ in kinds.get(name) or []))
        out += ["--signals", f"{name.split('-')[0]}={','.join(said) or 'none'}"]
    return out


def land_batch(main: Path, state: dict, names: list[str]) -> dict:
    """Land `names` as a train by autopilot: a change whose acceptance checks' newest attempt on
    the build as it stands ran out of time is held first, never run again (529 R13): only the
    person weighs another run. Then
    `land-check` (a change it excludes, or one with skills' cases in scope, a person's step,
    a signal from the host's probe, 365 R10, a config of its own that sets what a close runs,
    a `commands` signal, 452 R10, or what the build doesn't follow yet, an `unbuilt` signal,
    456 R27, held), then `train --begin --by autopilot`, given the kinds `land-check` read for
    each change (`begin_signals()`, 817 R4), and after it, never before, the checks
    `--begin`'s `accept` names as still to run on the trees as brought up (`accept_checks()`,
    635), then `train --run`; a train stop the loop can't take is ended with `train --stop`, which
    puts every change not landed back, and those are held."""
    held, results, kinds = {}, [], {}
    for name in names:
        tree = Path(state["changes"][name]["worktree"])
        folder = tree / factory.work_rel(tree) / name
        last = factory.landing._accept_last(tree, folder) or {}
        if last.get("timed_out") and factory.landing._checks_now(folder, tree)[0]:
            held[name] = CHECKS_TIMED_OUT
    left = [n for n in names if n not in held]
    if not left:
        return {"held": held, "landed": [], "results": results, "kinds": kinds}
    batch = land_checked(main, left, held, results, kinds)
    if not batch:
        return {"held": held, "landed": [], "results": results, "kinds": kinds}
    begin = run_step(main, ["train", "--begin", *[n.split("-")[0] for n in batch], "--by",
                            "autopilot", *begin_signals(batch, kinds)], main)  # fmt: skip
    results.append(begin)
    if why := _failed(begin):
        return {"held": {**held, **dict.fromkeys(batch, f"train --begin: {why}")},
                "landed": [], "results": results, "kinds": kinds}  # fmt: skip
    due = (begin["out"] or {}).get("accept") or []
    return _land_train(main, state, batch, due, held, results, kinds)


def _land_train(
    main: Path, state: dict, batch: list[str], due: list[str], held: dict, results: list,
    kinds: dict,
) -> dict:  # fmt: skip
    """The train under way over `batch`, from its acceptance checks still `due` on: those run
    (`accept_checks()`), then `train --run` (`train_ran()`); an eject refused stops the train."""
    if stopped := accept_checks(main, state, batch, due, held, results):
        results.append(run_step(main, list(TRAIN_COMMANDS["stop"]), main))
        for name in batch:
            held.setdefault(name, f"the train stopped at {stopped}")
        return {"held": held, "landed": [], "results": results, "kinds": kinds}
    return train_ran(main, batch, held, results, kinds)


def train_there(main: Path, state: dict) -> dict | None:
    """The train under way before the loop lands a batch (729), or None: its `order`, who began
    it, whether it is the run's `own` (begun by autopilot, every change in it one this run
    opened) and whether a `train --run` is `moving` it now."""
    train = factory.read_train(main)
    if train is None:
        return None
    order = [str(n) for n in train["order"]]
    own = train.get("by") == "autopilot" and all(n in state["changes"] for n in order)
    return {"order": order, "by": train.get("by"), "own": own,
            "moving": factory.train.train_running(main)}  # fmt: skip


def train_there_said(there: dict) -> str:
    """The run's end on a train under way that isn't its own and stands still (729)."""
    return (f"a train of {', '.join(there['order'])}, begun by {there['by']}, is under way and "
            "standing still: autopilot begins no train past it; /sdlc-factory:land finishes it, "
            "or train --stop puts it back")  # fmt: skip


def resume_train(main: Path, state: dict) -> dict:
    """The run's own train, still there with no loop running, as a run that stopped mid-landing
    leaves it (729): `land-check` again on its live changes first (`land_checked()`, D3), since
    hours may have passed since `--begin`'s. One it would now hold, or no longer lists, stops
    the train (`train --stop`, which puts every change not landed back) and is held in its
    words, the rest left to a later batch; otherwise its signal kinds count towards change
    risk, the acceptance checks still due on it run, as after `--begin`, then `train --run`. A
    train gone meanwhile lands nothing here: the next pass reads what its closes left."""
    held, results = {}, []
    train = factory.read_train(main)
    if train is None:
        return {"held": held, "landed": [], "results": results, "kinds": {}}
    batch = [n for n in train["order"] if n in state["changes"]]
    kinds = {n: state["changes"][n].get("signals") or [] for n in batch}
    live = [n for n in factory.train.train_live(train) if n in batch]
    if live:
        may = land_checked(main, live, held, results, kinds)
        for name in live:
            if name not in may:
                held.setdefault(name, "land-check no longer lists it as ready to land")
    if held:
        results.append(run_step(main, list(TRAIN_COMMANDS["stop"]), main))
        return {"held": held, "landed": [], "results": results, "kinds": kinds}
    due = []
    for name in live:
        tree = Path(state["changes"][name]["worktree"])
        folder = tree / factory.work_rel(tree) / name
        checks = (train["changes"].get(name) or {}).get("checks") or []
        if factory.landing.accept_due(tree, folder, checks):
            due.append(name)
    return _land_train(main, state, batch, due, held, results, kinds)


def accept_checks(
    main: Path, state: dict, batch: list[str], due: list[str], held: dict, results: list
) -> str | None:
    """The acceptance checks `train --begin` named (`due`, its `accept`: `landing.accept_due()`,
    the land skill's rule too, 632 R5), each run once by `accept` in its change's worktree, in
    that order, on the tree that will be committed (635 R1). A change whose checks don't pass is
    held in 529's words, then ejected (`train --eject`, its fault the checks still due), so the
    rest lands. The first eject refused, as `train --eject <NNN>: <why>`, its change held so,
    for the caller to stop the train on: a change left in it would stop `train --run` at its
    commit, a step autopilot can't take. Else None."""
    failing = []
    for name in [n for n in due if n in batch]:
        tree = Path(state["changes"][name]["worktree"])
        result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)
        results.append(result)
        out = result["out"] or {}
        if _failed(result) or out.get("verdict") not in (None, "PASS"):
            held[name] = CHECKS_TIMED_OUT if out.get("timed_out") else CHECKS_FAILED
            failing.append(name)
    for name in failing:
        num = name.split("-")[0]
        eject = [part.format(num=num) for part in TRAIN_COMMANDS["eject"]]
        results.append(result := run_step(main, eject, main))
        if why := _failed(result):
            held[name] = f"train --eject {num}: {why}"
            return held[name]
    return None


def train_ran(
    main: Path, batch: list[str], held: dict | None = None, results: list | None = None,
    kinds: dict | None = None,
) -> dict:  # fmt: skip
    """`train --run` over `batch`, read: each change landed, ejected (held) or, where the base
    lands through pull requests, `proposed`, the loop stopped at `wait` on one, which is no stop
    (555 R20): the train is left under way, every change still in it `proposed`, and the run
    reads it again (`train_wait()`). Any other stop is ended with `train --stop`, which puts every
    change not landed back, and those are held, as is a proposed one it leaves as it is."""
    held, results, kinds = dict(held or {}), list(results or []), dict(kinds or {})
    ran = run_step(main, list(TRAIN_COMMANDS["run"]), main)
    results.append(ran)
    run_out = ran["out"] or {}
    landed = list(run_out.get("landed") or [])
    for e in run_out.get("ejected") or []:
        # A hold `land_batch()` gave before the run keeps its words (635 R3).
        held.setdefault(e["change"], f"ejected by the train: {e.get('reason')}")
    stopped = run_out.get("stopped")
    prs = {p["change"]: p for p in run_out.get("proposed") or []}
    proposed: dict[str, dict] = {}
    put_back: list[str] = []
    # A cancel the loop sent, with a change already proposed, leaves the train under way, as at
    # a run's end (729): never `train --stop`, which would withdraw what GitHub holds.
    waits = stopped and not ran["code"] and stopped.get("waiting")
    if waits or stopped and stopped.get("next") == "cancel" and prs:
        for name in batch:
            if name not in landed and name not in held:
                pr = prs.get(name)
                proposed[name] = {k: pr.get(k) for k in ("number", "url")} if pr else {}
        stopped = None
    elif stopped:
        results.append(stop := run_step(main, list(TRAIN_COMMANDS["stop"]), main))
        for left in (stop["out"] or {}).get("left_proposed") or []:
            held[left["change"]] = (f"left proposed as #{left.get('number')} when the train "
                                    f"stopped: {left['way_on']} finishes it")  # fmt: skip
        for name in batch:
            if name not in landed and name not in held:
                held[name] = f"the train stopped at {stopped.get('next')}: {stopped.get('reason')}"
                put_back.append(name)
    got = {"held": held, "landed": landed, "results": results, "kinds": kinds,
           "stacked": len(batch) > 1, "proposed": proposed, "put_back": put_back,
           "cancelled": (stopped or {}).get("next") == "cancel"}  # fmt: skip
    # A landed change's deploy that stopped (448 R14, 488 R14) ends the run: `sdlc.py close`
    # refuses every later close until the person says `deployed`, so no train after it could land.
    if stopped and (why := deploy_stop(run_out.get("deploys") or [], landed)):
        got["deploy_stop"] = why
    return got


def train_wait(main: Path, state: dict) -> dict:
    """The train left waiting on a pull request (555 R20), run again: `train --run` over every
    change the run placed `proposed`, read as `train_ran()` reads the first."""
    batch = [n for n, m in state["changes"].items() if m["place"] == "proposed"]
    kinds = {n: state["changes"][n].get("signals") or [] for n in batch}
    return train_ran(main, batch, kinds=kinds)


def deploy_stop(deploys: list[dict], landed: list[str]) -> str | None:
    """The first landed change's deploy in any state but `done` (488 R14), as the run's end names
    it: `<change>'s deploy stopped (exit <n>): <line>`, in the train's words
    (`landing.deploy_said()`); None when there is none. A close that ran none has no state."""
    for d in deploys:
        if d.get("change") in landed and d.get("state") not in (None, "done"):
            return f"{d['change']}'s deploy {factory.train.deploy_said(d)}"
    return None


def pushed(main: Path, name: str) -> bool:
    """Whether change `name`'s `Close` commit is on its base branch's upstream: its close pushed."""
    base = factory._base(main)
    if not base:
        return False
    upstream = factory._git(main, "for-each-ref", "--format=%(upstream)", f"refs/heads/{base}")
    rec = factory.closes(main, base)[0].get(name)
    if not upstream or not rec:
        return False
    close = factory._git(main, "log", "--first-parent", "--format=%H %s", base) or ""
    sha = next((ln.split()[0] for ln in close.splitlines()
                if ln.split(" ", 1)[-1] == f"{factory.CLOSE_PREFIX}{name}"), None)  # fmt: skip
    if not sha:
        return False
    # Its exit alone answers, read through the factory's one git runner (385 R2).
    code, _ = factory._git_call(main, ["merge-base", "--is-ancestor", sha, upstream], "text")
    return code == 0


# ---------------------------------------------------------------- the loop (R13–R17, R27)


def deps_met(main: Path, state: dict, mine: dict) -> tuple[bool, str | None]:
    """Whether every change `mine` depends on has its `Close` commit on the base branch (R13),
    and what it still waits on."""
    waits = [f"seed {s}" for s in mine.get("after") or []
             if not (state["seeds"].get(s) or {}).get("change")]  # fmt: skip
    for s in mine.get("after") or []:
        change = (state["seeds"].get(s) or {}).get("change")
        if change and change.split("-")[0] not in mine["depends"]:
            mine["depends"].append(change.split("-")[0])
    base = factory._base(main)
    closed = list(factory.closes(main, base)[0]) if base else []
    for dep in mine["depends"]:
        if not any(factory.names_change(n, dep) for n in closed):
            waits.append(dep)
    return not waits, ", ".join(waits) or None


def hold(main: Path, state: dict, name: str, why: str) -> None:
    mine = state["changes"][name]
    mine.update(place="held", why=why)
    note(main, state, name, f"held: {why}")


def note(main: Path, state: dict, name: str, line: str) -> None:
    """A line in the change's `runs/autopilot.md`, committed with it: each call and hold."""
    mine = state["changes"][name]
    tree = Path(mine["worktree"])
    folder = tree / factory.work_rel(tree) / name
    if not folder.is_dir():
        return
    path = folder / "runs" / "autopilot.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.is_file():
        path.write_text(
            "# Autopilot\n\n> What autopilot did in this change, its calls never the person's. "
            f"Run {state['id']}.\n\n", encoding="utf-8", newline="\n",
        )  # fmt: skip
    with path.open("a", encoding="utf-8", newline="\n") as f:
        f.write(f"- {_stamp()} {factory._placeholders(line, main)}\n")


def record_calls(main: Path, state: dict, calls: list[dict]) -> None:
    """Each call in the state, the run's `escalations.md` and its change's `runs/autopilot.md`."""
    path = run_dir(main, state) / "escalations.md"
    if not path.is_file():
        path.write_text("# Escalations\n\n> Every call autopilot made, for the person to review. "
                        f"{FIXED_FORWARD}\n\n", encoding="utf-8", newline="\n")  # fmt: skip
    for call in calls:
        call = {**call, "at": _stamp()}
        state["calls"].append(call)
        lines = [f"## {call['change']} {call['id']} ({call['kind']})", "", f"{call.get('text')}"]
        lines += [
            f"- OPTION: {o['option']} — {o.get('notes', '')}" for o in call.get("options") or []
        ]
        if call.get("why"):
            lines.append(f"- WHY: {call['why']}")
        lines += [f"- ANSWER: {call.get('answer')}", ""]
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.write(factory._placeholders("\n".join(lines), main) + "\n")
        if call["change"] in state["changes"]:
            note(
                main,
                state,
                call["change"],
                f"decided by autopilot: {call['id']} ({call['kind']}): {call.get('answer')}",
            )


def apply_change(main: Path, state: dict, name: str, got: dict) -> None:
    """What a change's step did, onto the state: its calls, its new place, a hold, and a guard
    against the same step named twice with nothing changed."""
    mine = state["changes"][name]
    record_calls(main, state, got.get("calls") or [])
    reading = got.get("reading")
    if reading:
        key = [reading.get("next"), reading.get("round"), reading.get("built"),
               reading.get("decision")]  # fmt: skip
        if reading.get("next") not in ("decide", "handback", "done", "parked") and key == mine.get(
            "last"
        ):
            got = {**got, "hold": f"verdicts named {reading['next']} twice with nothing changed"}
        mine["last"] = key
        if factory.nearly_ready(reading):
            mine.setdefault("near_since", _stamp())
        mine["reading"] = reading
        # A park's retry and deadline, kept on the change while its reading names one (R15).
        park = got.get("parked") if reading.get("next") == "parked" else None
        if park:
            if park.get("retry") != mine.get("retry"):
                note(main, state, name, f"parked on {park.get('resource')}, held by "
                     f"{park.get('holder')}: retry {park.get('retry')}, deadline "
                     f"{park.get('deadline')}")  # fmt: skip
            mine.update(retry=park.get("retry"), deadline=park.get("deadline"))
        else:
            mine.pop("retry", None)
            mine.pop("deadline", None)
    failed = next((w for r in got.get("results") or [] if (w := _failed(r))), None)
    tree = Path(mine["worktree"])
    folder = tree / factory.work_rel(tree) / name
    lines = contract_lines(folder) if folder.is_dir() else []
    if got.get("hold"):
        hold(main, state, name, got["hold"])
    elif lines:
        hold(main, state, name, "; ".join(lines))
    elif failed:
        hold(main, state, name, failed)
    elif got.get("place"):
        mine["place"] = got["place"]


def apply_wave(main: Path, state: dict, got: dict) -> None:
    """A wave onto the state: its seeds, its plan (231 R8), and each seed the plan leaves kept in
    `seeds` with its kind and reason, so no later wave offers it (R9). A left seed is the
    person's: nothing here writes the register or the direction doc."""
    state["waves"].append(got["wave"])
    if got.get("plan"):
        state.setdefault("plans", []).append(got["plan"])
        for left in got["plan"]["leave"]:
            state["seeds"][left["seed"]] = {"change": None, "left": left["kind"],
                                            "why": f"{left['kind']}: {left['why']}"}  # fmt: skip
    if not got["wave"]:
        state["planned_out"] = got.get("why") or "the planner opened no seed"
    for opened in got.get("opened") or []:
        seed = opened["seed"]
        state["seeds"][seed] = {"change": opened.get("change"), "why": opened.get("hold")}
        if not opened.get("change"):
            continue
        name = opened["change"]
        state["changes"][name] = {
            "name": name, "seed": seed, "worktree": opened["worktree"], "tier": opened["tier"],
            "depends": opened["depends"], "after": opened["after"], "head": opened["head"],
            "place": "waiting", "why": None, "guards": state["config"]["guards"],
        }  # fmt: skip
        record_calls(main, state, [opened["call"]])
        note(main, state, name, f"opened from seed {seed} at tier {opened['tier']}")


def apply_landing(main: Path, state: dict, got: dict) -> None:
    """A landing onto the state. A train the loop stopped on a spent budget (`train_stopped`,
    729) is no cancel: each change it put back is held naming the budget."""
    held = dict(got["held"])
    budget = state.pop("train_stopped", None)
    if got.get("cancelled") and budget:
        held.update(dict.fromkeys(got.get("put_back") or [], f"the train was stopped: {budget}"))
    for name, why in held.items():
        if name in state["changes"]:
            hold(main, state, name, why)
    for name in got["landed"]:
        mine = state["changes"].get(name)
        if mine is None:
            continue
        stacked = mine.get("stacked") if mine.get("place") == "proposed" else got.get("stacked")
        landed(main, name, mine, got["kinds"].get(name) or [], bool(stacked))
    for name, pr in (got.get("proposed") or {}).items():
        if (mine := state["changes"].get(name)) is not None:
            stacked = mine.get("stacked") if mine.get("place") == "proposed" else got.get("stacked")
            mine.update(place="proposed", signals=got["kinds"].get(name) or [], pr=pr or None,
                        stacked=bool(stacked))  # fmt: skip
    state["train_read"] = _stamp() if got.get("proposed") else None
    if got.get("cancelled") and not budget:
        state["cancel"] = True
    if got.get("deploy_stop") and not state.get("deploy_stop"):
        state["deploy_stop"] = got["deploy_stop"]


def landed(main: Path, name: str, mine: dict, signals: list, stacked: bool) -> None:
    """Change `name` placed `landed`, its cost the higher of the figure kept and its own
    commit's (729)."""
    usd = round(max(change_usd(mine, name), landed_usd(main, name)), 4)
    mine.update(place="landed", signals=signals, pr=None, stacked=stacked,
                pushed=pushed(main, name), usd=usd)  # fmt: skip


def landed_meanwhile(main: Path, state: dict) -> None:
    """Each `ready` change whose `Close` commit is already on the base branch, placed `landed`:
    one a train landed while no loop read it, as after a crash (729)."""
    ready = [n for n, m in state["changes"].items() if m["place"] == "ready"]
    base = factory._base(main) if ready else None
    closed = factory.closes(main, base)[0] if base else {}
    for name in [n for n in ready if n in closed]:
        mine = state["changes"][name]
        landed(main, name, mine, mine.get("signals") or [], bool(mine.get("stacked")))
        note(main, state, name, "landed while no loop read it: its Close is on the base branch")


def starts(main: Path, state: dict, running: dict, items: list[dict]) -> list[tuple[str, object]]:
    """What may start now (R27): each change the run opened takes its next step, on to `stage:
    test`, until the dollars or hours are spent; the next wave while there is room and a landing
    when one is due, only while no budget is spent either. Each is a key and a function of no
    arguments for a worker."""
    stops, hard = spent(main, state), hard_stops(main, state)
    state["stops"] = stops
    found: list[tuple[str, object]] = []
    busy = sum(1 for k in running if k in state["changes"])
    for name, mine in state["changes"].items():
        if name in running or busy >= state["config"]["parallel"]:
            continue
        if mine["place"] == "waiting" and not hard:
            ok, waits = deps_met(main, state, mine)
            mine["why"] = None if ok else f"waits on {waits}"
            if ok:
                mine["place"] = "spec" if mine["tier"] == 2 else "start"
        if _retry_in(mine) is not None:
            continue  # parked until its retry: it keeps its place in flight (R15)
        if mine["place"] in ("spec", "start", "building") and not hard:
            found.append((name, lambda n=name, m=dict(mine): change_step(main, n, m)))
            busy += 1
    gone = ("landed", "held", "proposed")  # a proposal waits on GitHub, never on a build slot
    in_flight = sum(1 for m in state["changes"].values() if m["place"] not in gone)
    room = state["config"]["parallel"] - in_flight
    if not stops and room > 0 and "wave" not in running and not state.get("planned_out"):
        found.append(("wave", lambda: open_wave(main, state_copy(state), items, room)))
    state["train_there"] = None
    if "train" in running:
        return found
    landed_meanwhile(main, state)
    if any(m["place"] == "proposed" for m in state["changes"].values()):
        # The train waits on a pull request: read again at most once in `MERGE_EVERY`, and no
        # other train begins meanwhile (555 R20); never once a budget is spent (729).
        read = state.get("train_read")
        if not stops and (read is None or _since(read) >= factory.train.MERGE_EVERY):
            found.append(("train", lambda: train_wait(main, state_copy(state))))
    elif not stops and (due := landing_due(state, state["config"]["land_batch"])):
        # A train already under way begins none (729): the run's own, standing still, is run
        # again; any other, or one moving, is read again on a later pass.
        there = train_there(main, state)
        if there is None:
            found.append(("train", lambda d=due: land_batch(main, state_copy(state), d)))
        elif there["own"] and not there["moving"]:
            found.append(("train", lambda: resume_train(main, state_copy(state))))
        else:
            state["train_there"] = there
    return found


def state_copy(state: dict) -> dict:
    return json.loads(json.dumps(state))


def cancelled(main: Path) -> bool:
    where = factory._slot_dir(main)
    return bool(where) and (where / AUTOPILOT_CANCEL).is_file()


def run_loop(main: Path) -> int:
    """The loop (R13–R17, R27): read the cancel file and the budgets, start what may start, at
    most `parallel` changes at once, each step in a worker; apply each as it ends, writing the
    state after every one; end when nothing runs and nothing may start, writing the summary. A
    parked change (222 R15) is waited out, never an end: with nothing else running, the loop
    sleeps until its retry in slices of at most `PARK_SLICE` seconds, reading the cancel file
    and the budgets after each, and ends only once a cancel or a spent hour or dollar cap stops
    every change step. With no memo open (`factory.git_memo_off()`, 385 R4), entered here on the
    main thread before the pool starts: its steps run on threads, and each is a process that
    opens its own."""
    with factory.git_memo_off():
        return _run_loop(main)


def _run_loop(main: Path) -> int:
    # A cancel file found here is this run's (755 R8): `--begin` and `end_run()` remove any other.
    state = read_state(main)
    state.pop("ended", None)
    state.pop("code_changed", None)  # read again: the code as it is now, against `--begin`'s
    state["cancel"] = False
    state.pop("train_stopped", None)
    running: dict = {}
    told = False  # `train --cancel` sent to the train in flight
    workers = state["config"]["parallel"] + 2
    with ThreadPoolExecutor(workers) as pool:
        while True:
            for key, fut in list(running.items()):
                if not fut.done():
                    continue
                del running[key]
                got = fut.result()
                if key == "wave":
                    apply_wave(main, state, got)
                elif key == "train":
                    apply_landing(main, state, got)
                else:
                    apply_change(main, state, key, got)
            keep_costs(state)
            write_state(main, state)
            told = told and "train" in running
            if not state.get("code_changed") and (moved := code_changed(state)):
                state["code_changed"] = moved
            ends = cancelled(main) or state.get("code_changed") or state.get("deploy_stop")
            if ends and not state["cancel"]:
                state["cancel"] = True
                if "train" in running and not told:
                    run_step(main, list(TRAIN_COMMANDS["cancel"]), main)
                    told = True
            elif "train" in running and not told and (stops := spent(main, state)):
                # A budget spent mid-train stops it after its step in flight (729, 216 R27):
                # no cancel of the run's, so builds in flight still go on to `stage: test`.
                state["train_stopped"] = "; ".join(stops)
                run_step(main, list(TRAIN_COMMANDS["cancel"]), main)
                told = True
            if not state["cancel"]:
                items = []
                if "wave" not in running and not state.get("planned_out"):
                    items, why = status_items(main)
                    if why:
                        state["planned_out"] = why
                for key, fn in starts(main, state, running, items):
                    running[key] = pool.submit(fn)
                write_state(main, state)
            retries = [r for m in state["changes"].values() if (r := _retry_in(m)) is not None]
            # Another train moving is waited out as a park is (729).
            moving = bool((state.get("train_there") or {}).get("moving"))
            parked = (
                (bool(retries) or moving) and not state["cancel"] and not hard_stops(main, state)
            )
            if not running and not parked:
                return end_run(main, state)
            # While a train runs, the loop still wakes to read the cancel file and the budgets.
            timed = parked or "train" in running
            slice_s = min([PARK_SLICE, *retries]) if timed else None
            if not running:
                _pause(slice_s)
                continue
            wait(list(running.values()), timeout=slice_s, return_when=FIRST_COMPLETED)


def end_reason(state: dict) -> str:
    if moved := state.get("code_changed"):
        return f"{CODE_CHANGED}: {', '.join(moved[:5])}"
    if why := state.get("deploy_stop"):
        return f"{DEPLOY_STOPPED}: {why}"
    if state.get("cancel"):
        return CANCELLED_REASON
    if state.get("stops"):
        return "; ".join(state["stops"])
    if there := state.get("train_there"):
        return train_there_said(there)
    return state.get("planned_out") or "nothing left to take"


def hand_back(main: Path, state: dict) -> None:
    """Each held change whose `verdicts` last read `done` and which is still at `stage: build`,
    moved to `stage: test` for the person's landing (265): the hold's own move, retried. It is
    still held: the run never lands it."""
    for name, mine in state["changes"].items():
        if mine["place"] != "held" or (mine.get("reading") or {}).get("next") != "done":
            continue
        tree = Path(mine["worktree"])
        intent = tree / factory.work_rel(tree) / name / "intent.md"
        if not intent.is_file():
            continue
        if (
            factory.run_records.frontmatter(intent.read_text(encoding="utf-8")).get("stage")
            != "build"
        ):
            continue
        result = run_step(main, commands("finish", num=name.split("-")[0])[0], tree)
        if why := _failed(result):
            note(main, state, name, f"not handed back at stage: test: {why}")
        else:
            note(main, state, name, "handed back at stage: test, held for your landing")


def end_run(main: Path, state: dict, extra: dict | None = None) -> int:
    where = factory._slot_dir(main)
    if where:
        (where / AUTOPILOT_CANCEL).unlink(missing_ok=True)
    hand_back(main, state)
    state["ended"] = {"at": _stamp(), "reason": end_reason(state)}
    if isinstance(state.get("register"), dict):
        state["register"]["end"] = register_ids(main)
    path = write_summary(main, state)
    write_state(main, state)
    return factory.emit({"state": "ended", "reason": state["ended"]["reason"],
                         "summary": path.relative_to(main).as_posix(),
                         **summary(main, state), **(extra or {})})  # fmt: skip


# The ways on from a train a run left (729).
TRAIN_WAYS_ON = ["/sdlc-factory:land finishes it", "train --stop puts every change not landed back"]


def _cancel_pause(seconds: float) -> None:
    """`--cancel`'s one sleep between its tries of the lock: the tests stand in for it. Another
    process may move a ref meanwhile, so the memo is emptied after it (385 R3)."""
    time.sleep(max(0.0, seconds))
    factory._git_forget()


def cancel_after_probe(main: Path, where: Path) -> int:
    """`--cancel` once it found the lock taken and wrote the file (786): the lock tried again
    every `CANCEL_SLICE` seconds for at most `CANCEL_WAIT`. Taken, no loop holds the run: it is
    ended through `end_stopped()`, or, ended meanwhile, the file is removed and that said. Never
    taken, a loop holds it and reads the file between steps: `cancelling`."""
    waited = 0.0
    while waited < CANCEL_WAIT:
        pause = min(CANCEL_SLICE, CANCEL_WAIT - waited)
        _cancel_pause(pause)
        waited += pause
        with autopilot_lock(main) as held:
            if not held:
                continue
            state = read_state(main)
            if state is not None and not state.get("ended"):
                return end_stopped(main, state)
            (where / AUTOPILOT_CANCEL).unlink(missing_ok=True)
            if state is None:
                return factory.emit({"refusals": ["no autopilot --run is under way"]}, 1)
            reason = state["ended"].get("reason")
            if reason == CANCELLED_REASON:
                said = CANCEL_DONE.format(id=state["id"])
            else:
                said = CANCEL_ENDED.format(id=state["id"], reason=reason)
            return factory.emit({"state": "ended", "id": state["id"], "reason": reason,
                                 "said": said})  # fmt: skip
    return factory.emit({"state": "cancelling", "after": "the steps in flight"})


def end_stopped(main: Path, state: dict, said: str | None = None) -> int:
    """`--cancel` on a run no loop holds, as a crashed one leaves it (729): ended as cancelled,
    through `end_run()`, which writes the summary, its answer carrying `said` when given. A train
    the run left is named with the two ways on, never touched."""
    state["cancel"] = True
    train = factory.read_train(main)
    extra = {"said": said} if said else None
    if train is not None:
        extra = {**(extra or {}),
                 "train": {"order": list(train["order"]), "by": train.get("by"),
                           "ways_on": TRAIN_WAYS_ON}}  # fmt: skip
    return end_run(main, state, extra)


# ---------------------------------------------------------------- a run resumed (755)


def still_working(main: Path, state: dict) -> list[str]:
    """The run's changes, neither landed nor held, on which another process holds a live busy
    lock (`factory.busy_live()`, a read-only probe): a step the stopped loop started, still
    running (R4). A held or landed change is never stepped by the loop, so the person's own
    work on one blocks nothing."""
    return [
        name
        for name, mine in state.get("changes", {}).items()
        if mine.get("place") not in ("landed", "held") and factory.busy_live(main, name)
    ]


def _detached() -> dict:
    """`Popen`'s arguments that let the loop outlive whatever ran `--resume`: a new session on
    POSIX, off the parent's console in a group of its own and out of the parent's job on Windows
    (R5, 786; `_start_detached()` falls back where the job refuses that). Not `_own_group()`,
    which keeps a host command's group killable and its console its parent's."""
    if os.name == "nt":
        flags = getattr(subprocess, "DETACHED_PROCESS", 0x8)
        flags |= getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)
        return {"creationflags": flags | _breakaway()}
    return {"start_new_session": True}


def _breakaway() -> int:
    """Windows' `CREATE_BREAKAWAY_FROM_JOB`: the loop left out of the job its parent runs in,
    where the job allows it (786)."""
    return getattr(subprocess, "CREATE_BREAKAWAY_FROM_JOB", 0x01000000)


def start_loop(main: Path, state: dict) -> tuple[Path, bool]:
    """`factory.py autopilot --run`, started in the main checkout as a process of its own and
    never waited on (`_start_detached()`), its output appended to the run's `loop.log` after one
    stamped line (R5, R6), and its environment without either loop's marker: it takes the run
    lock itself, and so runs `still_working()` again under it. The log's path and whether the
    loop left its parent's job; `OSError` when it can't start, after a line in the log saying so
    (786)."""
    log = run_dir(main, state) / "loop.log"
    with log.open("a", encoding="utf-8", newline="\n") as f:
        f.write(RESUME_LINE.format(stamp=_stamp()))
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in (factory.AUTOPILOT_RUN_ENV, factory.train.TRAIN_RUN_ENV)
    }
    factory._git_forget()
    argv = [sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", "--run"]
    try:
        with log.open("ab") as out:
            _, alone = _start_detached(argv, main, out, env)
    except OSError as e:
        with log.open("a", encoding="utf-8", newline="\n") as f:
            f.write(START_FAILED.format(stamp=_stamp(), error=e))
        raise
    finally:
        factory._git_forget()
    return log, alone


def _start_detached(
    argv: list[str], cwd: Path, out: object, env: dict[str, str]
) -> tuple[subprocess.Popen, bool]:
    """`argv` started with `_detached()`'s arguments, never waited on, and whether it left its
    parent's job: on Windows a start the job refuses `CREATE_BREAKAWAY_FROM_JOB` is tried once
    more without it (786), and False says so. `OSError` when it can't start."""
    kwargs = _detached()
    start = {"cwd": cwd, "stdin": subprocess.DEVNULL, "stdout": out, "stderr": subprocess.STDOUT,
             "env": env}  # fmt: skip
    try:
        proc, alone = subprocess.Popen(argv, **start, **kwargs), True
    except OSError:
        away = _breakaway()
        if "creationflags" not in kwargs or not kwargs["creationflags"] & away:
            raise
        kwargs["creationflags"] &= ~away
        proc, alone = subprocess.Popen(argv, **start, **kwargs), False
    factory._git_forget()
    return proc, alone


def resume(main: Path) -> int:
    """`autopilot --resume` (755): carry on a run whose loop's process ended, or say in one line
    why not and exit 0: `none` to resume, read before the lock's probe so that answer writes
    nothing (R1), a loop already `running`, a run that `ended` (R2) or a step the stopped loop
    started still `working` (R4). It reads the state, the run lock and the busy locks without
    changing them (R7), but for a run whose cancel file waits, which it ends as cancelled (786);
    it decides from the state read again under the lock. The lock it probes can't be handed to a
    child, so the loop takes it itself, and of two resumes at once the second's loop is refused
    `UNDER_WAY`."""
    if read_state(main) is None:
        return factory.emit({"state": "none", "said": RESUME_NONE})
    with autopilot_lock(main) as held:
        if not held:
            return factory.emit({"state": "running", "said": RESUME_RUNNING})
        state = read_state(main)  # again, under the lock: a loop may have ended it since (786)
        if state is None:
            return factory.emit({"state": "none", "said": RESUME_NONE})
        if ended := state.get("ended"):
            said = RESUME_ENDED.format(id=state["id"], reason=ended.get("reason"))
            return factory.emit({"state": "ended", "id": state["id"], "said": said})
        if cancelled(main):
            said = RESUME_ENDED.format(id=state["id"], reason=CANCELLED_REASON)
            return end_stopped(main, state, said)
        if names := still_working(main, state):
            said = RESUME_WORKING.format(still=STILL_WORKING, names=", ".join(names))
            return factory.emit({"state": "working", "working": names, "said": said})
    try:
        path, alone = start_loop(main, state)
    except OSError as e:
        return factory.emit({"refusals": [f"{RESUME_FAILED}: {e}"]}, 1)
    log = path.relative_to(main).as_posix()
    said = RESUMED.format(id=state["id"], log=log) + ("" if alone else MAY_END_WITH_TASK)
    return factory.emit({"state": "resumed", "id": state["id"], "log": log, "said": said})


def resume_hint(main: Path) -> dict:
    """What a scheduled task runs to resume the run (R9): the command, built here since no skill
    sees what `${CLAUDE_PLUGIN_ROOT}` expands to, the folder it runs in, how often, and the
    prompt to paste."""
    script = shlex.quote(factory.FACTORY_SCRIPT.as_posix())
    command = f"uv run --quiet --script {script} autopilot --resume"
    return {"command": command, "folder": str(main), "every": "hour",
            "prompt": RESUME_PROMPT.format(command=command)}  # fmt: skip


# ---------------------------------------------------------------- the summary (R22)


def register_moved(main: Path, state: dict) -> dict | None:
    """The register over the run (231 R11): its count at the start and at the end (now, while it
    runs), the ids `filed` since the start and those `drained`, and whether it `grew`: more filed
    than drained. Whoever moved it counts: a close filing a landing's held entries, the person,
    a shipped seed leaving. None for a run begun before goals, which never counted it."""
    reg = state.get("register")
    if not isinstance(reg, dict):
        return None
    start = list(reg.get("start") or [])
    end = list(reg["end"]) if "end" in reg else register_ids(main)
    filed = [i for i in end if i not in start]
    drained = [i for i in start if i not in end]
    return {"start": len(start), "end": len(end), "filed": filed, "drained": drained,
            "grew": len(filed) > len(drained)}  # fmt: skip


def summary(main: Path, state: dict) -> dict:
    """What the run did, as data: its time and cost, its goal, the ranking it ran under (513
    R15) and its plans, each change by where it
    stands, the seeds left for the person, its calls, the budgets and what spent them, each
    landed change's signals, and how the register moved."""
    changes = state.get("changes") or {}
    by_place = {p: [n for n, m in changes.items() if m["place"] == p] for p in PLACES}
    end = state.get("ended") or {}
    hours = (_since(state["started"]) - (_since(end["at"]) if end.get("at") else 0)) / 3600
    return {
        "id": state["id"], "started": state["started"], "ended": end.get("at"),
        "reason": end.get("reason"), "hours": round(hours, 2), "usd": run_usd(main, state),
        "landed": by_place["landed"],
        "proposed": {n: changes[n].get("pr") or {} for n in by_place["proposed"]},
        "in_flight": {n: m["place"] for n, m in changes.items()
                      if m["place"] not in ("landed", "held", "proposed")},  # fmt: skip
        "held": {n: m.get("why") for n, m in changes.items() if m["place"] == "held"},
        "seeds_held": {s: m["why"] for s, m in (state.get("seeds") or {}).items()
                       if m.get("why") and not m.get("left")},
        "left": {s: {"kind": m["left"], "why": m["why"].split(": ", 1)[-1]}
                 for s, m in (state.get("seeds") or {}).items() if m.get("left")},
        "calls": len(state.get("calls") or []),
        "debt": factory.run_records.review_debt(state),
        "risk": factory.run_records.change_risk(state),
        "goal": state.get("goal"), "plans": state.get("plans") or [],
        "ranking": state.get("ranking") or [],
        "register": register_moved(main, state),
    }  # fmt: skip


def plan_lines(plans: list[dict]) -> list[str]:
    """Each wave's groups, the risk each lowers and what it opened, then the last plan's WAITS
    and every seed left off the goal, each with its why."""
    if not plans:
        return ["- no plan was made"]
    lines = []
    for n, plan in enumerate(plans, 1):
        for group in plan["groups"]:
            opened = "; ".join(f"{w['seed']} at tier {w['tier']} ({w['why']})"
                               for w in group["wave"]) or "opens nothing"  # fmt: skip
            lines.append(f"- Wave {n}, {group['risk']}: {opened}")
    lines += [f"- Waits: {w['seed']}: {w['why']}" for w in plans[-1]["waits"]]
    lines += [f"- Off the goal: {x['seed']}: {x['why']}"
              for plan in plans for x in plan["leave"] if x["kind"] == "off-goal"]  # fmt: skip
    return lines


# A landed change whose `Close` the summary can't find (843 R11): its notes unread, never none.
NOTES_UNREAD = "; its approver's notes unread"


def write_summary(main: Path, state: dict) -> Path:
    """`summary.md` beside `escalations.md` in the run's folder, every path repo-relative and the
    whole defused, so it names no machine and no host. Each landed change comes with the
    approver's notes its landing commit carries (`train.commit_notes()`, 843 R10), read alike
    whichever way it was placed `landed`."""
    data = summary(main, state)
    lines = ["# Autopilot run summary", "",
             f"> Run {state['id']}: what autopilot did while you were away, and what to review.",
             "", "## The run", "",
             f"- Started {data['started']}, ended {data['ended']}: {data['reason']}.",
             f"- Ran {data['hours']} hours and cost ${data['usd']} (API-equivalent).",
             f"- Bounds: {json.dumps(state['bounds'])}."]  # fmt: skip
    reg = data["register"]
    if reg is None:
        lines.append("- The register wasn't counted: this run began before goals.")
    else:
        lines.append(
            f"- The register held {reg['start']} entries at the start and {reg['end']} "
            f"at the end: {len(reg['filed'])} filed, {len(reg['drained'])} drained, by "
            "whoever moved it (a close filing a landing's entries, you, a shipped seed)."
        )
        if reg["grew"]:
            lines.append("- The register grew faster than this run drained it.")
    lines += ["", "## Goal", "", *goal_lines(data["goal"]), "", "## Ranking", ""]
    lines += ranking_lines(data["ranking"]) or ["- none: the candidates kept the register's order"]
    lines += ["", "## The plan", ""]
    lines += plan_lines(data["plans"])
    lines += ["", "## Landed", ""]
    changes = state.get("changes") or {}
    base = factory._base(main) if data["landed"] else None
    closed = factory.closes(main, base)[0] if base else {}
    for name in data["landed"]:
        rec = closed.get(name)
        unread = "" if rec else NOTES_UNREAD
        lines.append(f"- {name}: its commit {rec['commit'][:7] if rec else 'unknown'}"
                     f"{', pushed' if changes[name].get('pushed') else ''}{unread}")  # fmt: skip
        # The approver's notes its commit carries (843 R10), the unchecked first.
        notes = factory.train.commit_notes(main, rec["commit"]) if rec else {}
        for head, key in ((factory.landing.UNCHECKED_HEAD, "unchecked"),
                          (factory.landing.SHOWN_HEAD, "shown")):  # fmt: skip
            if notes.get(key):
                lines += [f"  - {head}", *(f"    - {n}" for n in notes[key])]
    lines += ["- nothing"] if not data["landed"] else []
    if data["proposed"]:
        # The train is left under way, each change waiting on GitHub (555 R20).
        lines += ["", "## Proposed", ""]
        for name, pr in data["proposed"].items():
            where = f"#{pr['number']} ({pr.get('url')})" if pr.get("number") else "the train"
            lines.append(f"- {name}: waits on {where}; once GitHub merges it, "
                         f"/sdlc-factory:land {name.split('-')[0]} finishes it")  # fmt: skip
    lines += ["", "## Mid-build", ""]
    for name, place in data["in_flight"].items():
        tree = Path(changes[name]["worktree"]).relative_to(main).as_posix()
        why = changes[name].get("why")
        lines.append(f"- {name}: {place} in {tree}" + (f" ({why})" if why else ""))
    lines += ["- nothing"] if not data["in_flight"] else []
    lines += ["", "## Held", ""]
    lines += [f"- {n}: {w}" for n, w in data["held"].items()]
    lines += [f"- seed {s}: {w}" for s, w in data["seeds_held"].items()]
    lines += ["- nothing"] if not (data["held"] or data["seeds_held"]) else []
    lines += ["", "## Left for you", ""]
    mine = {s: m for s, m in data["left"].items() if m["kind"] != "off-goal"}
    lines += [f"- seed {s}: {m['kind']}: {m['why']}" for s, m in mine.items()]
    lines += (
        [
            "",
            "The planner called these already fixed or wrong. The run retired none of "
            "them: each is yours to check against the code it cites.",
        ]
        if mine
        else ["- nothing"]
    )
    lines += ["", "## Calls autopilot made", ""]
    for call in state.get("calls") or []:
        lines.append(f"- {call['change']} {call['id']} ({call['kind']}): {call.get('text')} → "
                     f"{call.get('answer')}")  # fmt: skip
    lines += ["- none"] if not state.get("calls") else []
    debt, risk = data["debt"], data["risk"]
    lines += ["", "## Budgets", "",
              f"- Review debt: {debt['spent']} of {debt['limit']}, by kind "
              f"{json.dumps(debt['by_kind'])}",
              f"- Change risk: {risk['spent']} of {risk['limit']}, by change "
              f"{json.dumps(risk['by_change'])}", "", "## Risks to weigh", ""]  # fmt: skip
    for name in data["landed"]:
        texts = [t for _, t in changes[name].get("signals") or []]
        lines.append(f"- {name}: {'; '.join(texts) or 'no signal'}")
    lines += ["- nothing landed"] if not data["landed"] else []
    lines += ["", "## Fixing a call", "", FIXED_FORWARD, ""]
    path = run_dir(main, state) / "summary.md"
    text = factory._placeholders("\n".join(lines), main)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


# ---------------------------------------------------------------- the command


# The run's end when a landing's deploy stopped (448 R14, 488 R14).
DEPLOY_STOPPED = "a landing's deploy stopped the run"


def preview_question(
    goal: dict,
    bounds: dict,
    cfg: dict,
    deploy: str | None = None,
    cleanup: str | None = None,
    ranked: bool = False,
    pr: bool = False,
) -> str:
    """The WAIT's question, naming the goal its yes approves with the caps (231 R5), with
    `deploy` (the base branch's `land_deploy`, 448 R14) the deploy each landing runs, and with
    `cleanup` (its `close_cleanup` while close runs it, 452 R9) the cleanup after it. `ranked`, a
    ranking `shown` holds, adds its order and the answer that changes it (513 R9). With `pr`, the
    base branch landing through pull requests, it proposes the rest instead (555 R20). The skill
    quotes it with its values as `<…>` marks (`test_the_skill_quotes_the_preview_question`)."""
    deploying = (
        f", each landed change's deploy ({deploy}) run from the main checkout after its close, "
        "the run ending at the first deploy that stops"
        if deploy
        else ""
    )
    if cleanup:
        deploying += (
            f", each landed change's cleanup ({cleanup}) run from the main checkout as its "
            "close's last step"
        )
    order = RANK_CLAUSE if ranked else ""
    answers = "(yes / change the ranking / no)" if ranked else "(yes / no)"
    return (
        f'Run autopilot toward {goal["arg"]} "{goal["title"]}" ({goal["source"]}) until '
        f"${bounds['usd']} or {bounds['hours']} hours are spent, review debt "
        f"reaches {cfg['debt']} or change risk {cfg['risk']}, or you turn it off: it plans "
        f"seeds from the register toward that goal within these bounds{order}, opens their "
        "intents, drafts and copies their specs unseen, builds them, answers every escalated "
        "call on its default (recorded as autopilot's, never yours), holds what touches a guard "
        f"or a contract, and {PR_LANDS if pr else LOCAL_LANDS}{deploying}"
        f"{'' if pr else ', pushed as git.push says'}? {answers}"
    )


LOCAL_LANDS = "lands the rest in batches as by=autopilot"


# How the run lands where the base branch lands through pull requests (555 R20).
PR_LANDS = (
    "proposes the rest in batches as pull requests, by=autopilot, which GitHub merges, "
    "finishing each once merged"
)


def own_line(main: Path) -> str:
    """`shown`'s line on the code the run runs (248 R8)."""
    own = own_paths(main)
    if not own:
        return "- the plugin is read from outside this repo: no landing changes the code it runs"
    return (f"- the code this run runs ({', '.join(own)}) is held whatever guards says, and the "
            "run ends if it changes under it")  # fmt: skip


def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
    """`--preview`'s reading (R8): the goal, `goal_arg` resolved or one proposed (231 R4, R5), the
    bounds, the base branch's limits, the goal's first candidates in rank order, the WAIT's
    question and what its preview shows, the bounds before any ranking. Writes nothing but, when a
    ranking is needed or `--seeds` names any, `.sdlc/reports/` and its `.gitignore`, so the ranking
    the skill writes next is ignored (520). A `goal_arg` the doc doesn't hold open is under
    `refusals`; with no goal, the question is None and `warnings` says so."""
    cfg, warnings = autopilot_config(main)
    if refused := factory.landing.pr_refusals(main):
        return {"refusals": refused, "warnings": warnings}
    items, direction, why = status_read(main)
    proposed, alts = propose_goal(direction, items, bounds)
    if (goal_arg or "").strip():
        goal, refused = resolve_goal(goal_arg, direction, items)
        if refused:
            return {"refusals": [refused], "warnings": warnings + ([why] if why else [])}
        pool = [*([{**proposed, "count": len(candidates(items, bounds, None, proposed))}]
                  if proposed else []), *alts]  # fmt: skip
        alts = alternatives(pool, goal["arg"])
    else:
        goal = proposed
    found = candidates(items, bounds, None, goal)
    ranking = preview_ranking(main, found)
    if ranking["needed"] or bounds["seeds"]:
        factory._reports(main)
    ranked = bool(ranking["lines"]) and not ranking["problems"]
    if ranked:
        found = candidates(items, bounds, None, goal, ranking["lines"])
    land = factory.load_config(main)[0]["land"]
    warnings += [f"the direction doc: {p}" for p in direction["problems"]]
    if goal is None:
        warnings.append(NO_GOAL)
    elif not found:
        warnings.append(f"the goal {goal['arg']} has no candidate within the bounds")
    warnings += ranking_warnings(ranking, found)
    if (train := factory.read_train(main)) is not None:
        # While the person is still there to finish it (729).
        warnings.append(
            f"a train of {', '.join(map(str, train['order']))} is under way, begun by "
            f"{train.get('by')}: autopilot begins no train past it; /sdlc-factory:land "
            "finishes it, or train --stop puts it back"
        )
    deploy, cleanup = factory.landing.base_deploy(main), factory.landing.base_cleanup(main)
    asks = goal is not None and not ranking["problems"] and (ranked or not ranking["needed"])
    pr = factory.landing.through_pr(main)
    question = (
        preview_question(goal, bounds, cfg, deploy, cleanup, ranked=ranked, pr=pr) if asks else None
    )
    if goal is None:
        said = ["- none: no milestone or theme has a candidate within the bounds"]
    else:
        serves = f", serving {', '.join(goal['serves'])}" if goal["serves"] else ""
        said = [
            f'- {goal["arg"]} "{goal["title"]}", {SOURCES[goal["source"]]}{serves}: '
            f"{len(found)} candidate{'s' if len(found) != 1 else ''} within the bounds"
        ]
    shown = [
        "Goal:", *said,
        *[f'- or {a["arg"]} "{a["title"]}" ({a["source"]}, {a["count"]} candidates)'
          for a in alts],
        "- another goal is a new --preview with --goal <it>, and this question asked again",
        "Bounds:",
        f"- seeds: {', '.join(bounds['seeds']) or 'any'}; themes: "
        f"{', '.join(bounds['themes']) or 'any'}",
        f"- dollar cap: ${bounds['usd']}; hours: {bounds['hours']}; level: Tier "
        f"{bounds['level']} at most; parallel: {cfg['parallel']}",
        "Budgets (the base branch's [autopilot]):",
        f"- review debt limit {cfg['debt']}, weights {json.dumps(cfg['debt_weights'])}",
        f"- change risk limit {cfg['risk']}, weights {json.dumps(cfg['risk_weights'])}",
        f"- guards: {', '.join(cfg['guards']) or 'none'}; a batch waits {cfg['wait']} minutes "
        f"for a nearly ready change; land.batch {land['batch']}",
        own_line(main),
        *(ranking_block(ranking) or [
            "First candidates toward the goal, in rank order:",
            *[f"- {i['id']} {i.get('title')} ({i.get('label')})" for i in found[:10]],
            *(["- none within the bounds"] if not found else []),
        ]),
        "Every call autopilot makes is recorded as autopilot's (by=autopilot, → decided by "
        "autopilot:), never as yours, in each change's runs/autopilot.md and the run's "
        "escalations.md, with a summary at the end.",
    ]  # fmt: skip
    shown_goal = (
        None
        if goal is None
        else {**{k: goal[k] for k in ("source", "arg", "title", "serves")}, "count": len(found)}
    )
    return {"goal": shown_goal, "alternatives": alts, "bounds": bounds, "config": cfg,
            "candidates": found, "ranking": ranking, "question": question,
            "shown": "\n".join(shown),
            "warnings": warnings + ([why] if why else []), "land_auto": land["auto"]}  # fmt: skip


def begin_refusals(main: Path, bounds: dict, cfg: dict) -> list[str]:
    refusals = list(factory.landing.pr_refusals(main))
    if not cfg["enabled"]:
        refusals.append("the base branch's .sdlc/factory.toml has no [autopilot] enabled = true")
    if not factory.load_config(main)[0]["land"]["auto"]:
        refusals.append(
            "land.auto is off on the base branch: autopilot never lands by another door"
        )
    # 454 R13: autopilot never runs a session on Fable, which only the person's word starts.
    models = factory.load_config(main)[0]["models"]
    if fable := sorted(r for r, m in models.items() if factory.is_fable(m)):
        refusals.append(
            f"the base branch's [models] puts {', '.join(fable)} on Fable, which autopilot never "
            "runs: only the person's word starts a session on Fable"
        )
    if factory.train.train_running(main):
        refusals.append(factory.train.RUN_UNDER_WAY)
    with autopilot_lock(main) as held:
        if not held:
            refusals.append(UNDER_WAY)
    if not bounds["usd"] or bounds["usd"] <= 0:
        refusals.append("the bounds need a dollar cap (--usd)")
    if not bounds["hours"] or bounds["hours"] <= 0:
        refusals.append("the bounds need hours (--hours)")
    if bounds["level"] not in LEVELS:
        refusals.append(f"--level is one of {', '.join(map(str, LEVELS))}")
    state = read_state(main)
    if state is not None and not state.get("ended"):
        refusals.append("an autopilot run is under way: --run resumes it, or --cancel ends it")
    return refusals


def cmd_autopilot(
    root: Path, mode: str, seeds: list[str] | None = None, themes: list[str] | None = None,
    usd: float | None = None, hours: float | None = None, level: int | None = None,
    goal: str | None = None, ranking: str | None = None,
) -> int:  # fmt: skip
    """`autopilot --preview|--begin|--run|--cancel|--summary|--resume`: the one WAIT's words, the
    run's state fixed after the yes, the loop under its lock, its off switch, what it did, and its
    loop started again after a crash (`resume()`, 755).
    `ranking` is `--begin`'s `--ranking`, the hash of the ranking the preview showed (513)."""
    main = _main(root)
    if mode == "preview":
        out = preview(main, bounds_of(seeds, themes, usd, hours, level), goal)
        return factory.emit(out, 1 if out.get("refusals") else 0)
    if mode == "begin":
        bounds = bounds_of(seeds, themes, usd, hours, level)
        cfg, warnings = autopilot_config(main)
        fixed, refused = begin_goal(main, goal)
        refusals = begin_refusals(main, bounds, cfg) + ([refused] if refused else [])
        ranked, unfixed = begin_ranking(main, bounds, fixed, ranking)
        refusals += unfixed
        if refusals:
            return factory.emit({"refusals": refusals, "warnings": warnings}, 1)
        # `[land] batch` is the base branch's, fixed here with the rest (R28).
        cfg["land_batch"] = factory.load_config(main)[0]["land"]["batch"]
        now = _now()
        # The goal joins the bounds, fixed here once (231 R6), and the register's ids, which the
        # summary counts against its end (R11).
        # The running code's digests (248 R4): the loop ends the run once they differ (R5).
        state = {"id": now.strftime(ID_FORMAT), "started": _stamp(now), "bounds": bounds,
                 "config": cfg, "goal": fixed, "register": {"start": register_ids(main)},
                 "code": code_digests(), "waves": [], "plans": [], "seeds": {}, "changes": {},
                 "calls": []}  # fmt: skip
        # The ranking the yes approved, fixed here once: no step of the loop writes the key, and
        # its file goes, so no later preview reads a stale one (513 R11).
        if ranked:
            state["ranking"] = ranked
        # A cancel file no loop read is an ended run's, never this one's (755 R8).
        if where := factory._slot_dir(main):
            (where / AUTOPILOT_CANCEL).unlink(missing_ok=True)
        write_state(main, state)
        if ranked:
            (main / RANKING_FILE).unlink(missing_ok=True)
        return factory.emit({"state": "begun", "id": state["id"], "bounds": bounds,
                             "goal": fixed, **({"ranking": ranked} if ranked else {}),
                             "resume": resume_hint(main)})  # fmt: skip
    if mode == "resume":
        return resume(main)
    if mode == "cancel":
        where = factory._slot_dir(main)
        with autopilot_lock(main) as held:
            state = read_state(main) if held and where is not None else None
            if state is not None and not state.get("ended"):
                return end_stopped(main, state)
            if held or where is None:
                return factory.emit({"refusals": ["no autopilot --run is under way"]}, 1)
        # Written before the lock is tried again, so a holder that lets go meanwhile, a probe or
        # a loop ending, can't leave it unread by a run no loop holds (786).
        (where / AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
        return cancel_after_probe(main, where)
    state = read_state(main)
    if mode == "summary":
        if state is None:
            return factory.emit({"refusals": ["no autopilot run to summarise"]}, 1)
        with autopilot_lock(main) as held:
            return factory.emit({"running": not held, **summary(main, state)})
    with autopilot_lock(main) as held:
        if not held:
            return factory.emit({"refusals": [UNDER_WAY]}, 1)
        state = read_state(main)  # again, under the lock: a loop may have ended it since (786)
        if state is None:
            return factory.emit({"refusals": ["no autopilot run: --begin it first"]}, 1)
        if state.get("ended"):
            # An ended run, a cancelled one included, is never run again (729 D5): its bounds were
            # approved for it alone, and a train it left is the person's, never its own to land.
            return factory.emit({"refusals": [ENDED_RUN]}, 1)
        if cancelled(main):
            return end_stopped(main, state)
        if names := still_working(main, state):
            return factory.emit({"refusals": [f"{STILL_WORKING}: {', '.join(names)}"]}, 1)
        return run_loop(main)
