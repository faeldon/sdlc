"""tuning — the factory's settings beside what its runs show, apart from `factory.py` (616).

`factory.py tune` prints every key `.sdlc/factory.toml` takes, once, in a fixed order: the
top-level keys of `DEFAULTS` and its tables' keys, dotted; `models.<role>` for each role and
`effort.<key>` for each effort key; and autopilot's keys with its debt weights and every risk
weight `autopilot.risk_defaults()` gives, each landing signal kind and factor (628). Never a
removed key. Each has its `value` as the factory resolves it now, its `default`, `set` (whether the
main checkout's file sets it, the file `/sdlc-factory:tune` edits), `guards_review` (whether a
change to it can lighten a review or a landing check: the keys `LIGHTENS_REVIEW` matches, never a
claim that a given edit does) and its `figures`, with a `note` while a fact its value doesn't show
holds: `[light]` is never used while the base branch's `[review] sensitive` is empty, and an unset
`[light] reviewers` adds the behaviour reviewer, and the test reviewer at Tier 2.

**The window.** The newest `TUNE_WINDOW` changes with a `Close` commit on the base branch's
first-parent line (`factory.closes()`), each read at its own commit, through `show` and `listing`
callables, by `run_records.py`'s readers alone: this module parses no record itself. A change with
no `decision.md` was built by hand: it counts in the window and in no figure.

**The figures, by key.** `reviewers` and `light.reviewers`: per reviewer, at that depth, the
`- CHANGE:` lines it asked for, those the arbiter dropped and the kept share, taken only over the
runs that recorded the arbiter (a run from before it never reads as nothing dropped), and its
spend per change; `light.reviewers` also the builder's panel's skips; `reviewers` one fixed
unmeasured row, the escapes each reviewer let through, which `/sdlc-factory:eval` measures.
`rounds` and `light.rounds`: that depth's rounds per change, how many reached the value set now,
and the approver's decisions; a change with no recorded depth counts at neither. `models.<role>`:
the role's dollars and agent minutes per change, by model; `effort.<role>`, for each role, the
same by effort, a row with none under `unknown`, never the default. `machine.slots`: the waits for
the machine per change by cause, over the changes that waited, and the cores used against the
share given, by step. `land.batch`: train sizes and ejections by cause; `land.moves`: base moves;
each over the changes the factory landed. `autopilot.debt`: autopilot's calls, by whether the
person overturned them. `overall`: red round gates per build, mends by cause and by role (a mend
under two causes is one mend), and spend per factory change. Every other key has none.

**A figure** is `{"figure", "value", "n", "of"}`, `n` what it was taken over, or, with nothing to
take it over, `{"figure", "value": null, "n": 0, "unmeasured": <why>}`: never 0 for nothing. A
measured row whose `n` is below `TUNE_FEW` carries `"few": true`, a fact about `n` and the one
judgement fixed here: the skill proposes nothing from one. With no base branch, or no `Close` yet,
every figure taken from history is unmeasured with that one reason.

**The core keys (631).** `core` holds, for each of `CORE_TUNE_KEYS` (the `.sdlc/config.toml`
keys that most decide how a factory run goes, which `/sdlc:setup tune` edits), the figures `sdlc.py
tune` gives it, copied as they are, and `measured` while one of them is neither unmeasured nor
taken over fewer than `TUNE_FEW` changes (`sdlc.py tune` marks no row `few`): read by running
this version's `sdlc.py tune` once (`factory._sdlc()`), never by importing `sdlc.py` or reading
`.sdlc/config.toml`. When it can't be run or read, `core` is null and
`core_why` says why; the factory's own keys print as they would.

It proposes, ranks and scores nothing: judgement is the skill's. Read-only: git reads and files
alone, and the one run of `sdlc.py tune`, itself read-only; no agent, no host command, no
network.

The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is one of tuning's named entries or only code here calls it. `factory.py` loads this
file by path and binds `factory` here to a live view of its own names right after, as it does
`holding.py` (the factory never imports `sdlc.py`, and neither does this file). Every name this
code shares with the rest of the script is read as `factory.<name>` when it runs; `factory.py`
calls `tuning.<name>`, and the tests `factory.tuning.<name>`. `factory` is unbound while this file
loads, so nothing evaluated at load may read it.
"""

from __future__ import annotations

import math
import statistics
import tomllib
from collections import Counter
from fnmatch import fnmatchcase
from pathlib import Path

factory = None

# The closed changes the figures are taken over, the window `sdlc.py tune` shows too.
TUNE_WINDOW = 30
# Fewer changes than this, and a figure is `few`: the count measured fit needs before it trusts a
# step's history.
TUNE_FEW = 5
# The keys whose change can make a review or a landing check less, by pattern.
LIGHTENS_REVIEW = (
    "reviewers", "rounds", "light.reviewers", "light.rounds", "models.*", "effort.*",
    "patch.review_lines", "land.auto", "land.behind", "land.probe", "ui.serve", "ui.paths",
    "ui.shoot", "ui.pages", "ui.widths", "autopilot.enabled", "autopilot.guards",
    "autopilot.debt", "autopilot.risk", "autopilot.debt_weights.*", "autopilot.risk_weights.*",
)  # fmt: skip
FULL_DEPTH_NOTE = (
    "the base branch's [review] sensitive is empty, so every run reviews at the full depth and "
    "[light] is never used"
)
LIGHT_UNSET_NOTE = (
    "unset, so the light depth adds the behaviour reviewer, and the test reviewer at Tier 2, "
    "each where the full depth runs it"
)
ESCAPES_FIGURE = "escapes each reviewer let through"
ESCAPES_WHY = "no run record holds them: run /sdlc-factory:eval to replay the reviewers on them"
NO_CLOSE = "no change has closed here yet"
NO_BASE = "no base branch: set [git] base in .sdlc/config.toml"
# The core keys whose `sdlc.py tune` figures the factory's tune reports beside its own.
CORE_TUNE_KEYS = (
    "commands.check",
    "commands.round_check",
    "commands.land_rest",
    "review.sensitive",
)


def tune(main: Path) -> tuple[dict | None, str | None]:
    """`tune`'s output for the main checkout `main`, or None and why when its `factory.toml`
    won't parse: no value read from it could be trusted."""
    path = main / factory.CONFIG_FILE
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except tomllib.TOMLDecodeError as e:
        return None, f"{factory.CONFIG_FILE.as_posix()} won't parse: {e}"
    cfg, warnings = factory.load_config(main)
    auto, more = factory.autopilot.autopilot_config(main)
    base = factory._base(main)
    names = list(factory.closes(main, base)[0].items())[:TUNE_WINDOW] if base else []
    gone = NO_BASE if base is None else None if names else NO_CLOSE
    changes = [_read_change(main, name, rec["commit"]) for name, rec in names]
    ran = [c for c in changes if c["counts"] is not None]
    figures, overall = _key_figures(ran, cfg, gone)
    notes = _light_notes(main, base, cfg)
    keys = []
    for key, value, default in _settings(cfg, auto):
        entry = {
            "key": key, "value": value, "default": default, "set": _sets(data, key),
            "guards_review": any(fnmatchcase(key, p) for p in LIGHTENS_REVIEW),
            "figures": figures.get(key, []),
        }  # fmt: skip
        keys.append(entry | ({"note": notes[key]} if key in notes else {}))
    core, core_why = _core(main)
    return {
        "window": {
            "changes": len(changes), "of": TUNE_WINDOW, "factory": len(ran),
            "by_hand": len(changes) - len(ran),
            "first": changes[-1]["name"] if changes else None,
            "last": changes[0]["name"] if changes else None,
        },
        "keys": keys,
        "core": core,
        "core_why": core_why,
        "overall": overall,
        "max_runs": factory.max_runs(cfg),
        "warnings": [*warnings, *more],
    }, None  # fmt: skip


def _core(main: Path) -> tuple[list[dict] | None, str | None]:
    """`CORE_TUNE_KEYS`' figures from one run of `sdlc.py tune` in `main`, or None and why."""
    code, data, said = factory._sdlc(["tune"], main, pinned=True)
    if data is None:
        first = said.strip().splitlines()[0] if said.strip() else "nothing"
        return None, f"sdlc.py tune printed no JSON: {first}" if code == 0 else first
    if code != 0:
        return None, f"sdlc.py tune exited {code}"
    rows = data.get("keys")
    if not isinstance(rows, list):
        return None, "sdlc.py tune's output has no keys"
    by = {r.get("key"): r for r in rows if isinstance(r, dict)}
    core = []
    for key in CORE_TUNE_KEYS:
        figures = by.get(key, {}).get("figures")
        if not isinstance(figures, list):
            return None, f"sdlc.py tune names no {key} with its figures"
        measured = any(
            isinstance(f, dict) and f.get("value") is not None and not f.get("few")
            and "unmeasured" not in f and isinstance(f.get("n"), int) and f["n"] >= TUNE_FEW
            for f in figures
        )  # fmt: skip
        core.append({"key": key, "figures": figures, "measured": measured})
    return core, None


def _settings(cfg: dict, auto: dict) -> list[tuple[str, object, object]]:
    """Every key `factory.toml` takes, in order, with its value now and its default."""
    ap = factory.autopilot
    out: list[tuple[str, object, object]] = []
    for top, default in factory.DEFAULTS.items():
        if top == "models":
            out += [
                (
                    f"models.{r}",
                    factory.model_for(r, cfg, None, "full"),
                    factory.model_for(r, {"models": {}}, None, "full"),
                )
                for r in factory.ROLES
            ]
        elif top == "effort":
            out += [
                (f"effort.{k}", cfg["effort"][k], factory.EFFORT_DEFAULTS[k])
                for k in factory.EFFORT_KEYS
            ]
        elif top == "autopilot":
            out += [(f"autopilot.{k}", auto[k], v) for k, v in ap.CONFIG.items()]
            for table, weights in (
                ("debt_weights", ap.DEBT_WEIGHTS),
                ("risk_weights", ap.risk_defaults()),
            ):
                out += [(f"autopilot.{table}.{k}", auto[table][k], v) for k, v in weights.items()]
        elif isinstance(default, dict):
            out += [(f"{top}.{k}", cfg[top][k], v) for k, v in default.items()]
        else:
            out.append((top, cfg[top], default))
    return out  # fmt: skip


def _sets(data: dict, key: str) -> bool:
    """Whether the parsed file `data` sets the dotted `key`."""
    node: object = data
    for part in key.split("."):
        if not isinstance(node, dict) or part not in node:
            return False
        node = node[part]
    return True


def _light_notes(main: Path, base: str | None, cfg: dict) -> dict[str, str]:
    """The facts `[light]`'s values don't show, by key, each only while it holds."""
    notes: dict[str, list[str]] = {}
    if not (factory._sensitive(main, base) if base else []):
        for key in ("light.reviewers", "light.rounds"):
            notes.setdefault(key, []).append(FULL_DEPTH_NOTE)
    if not cfg["light"].get("chosen"):
        notes.setdefault("light.reviewers", []).append(LIGHT_UNSET_NOTE)
    return {key: "; ".join(said) for key, said in notes.items()}


def _read_change(main: Path, name: str, commit: str) -> dict:
    """A closed change's records at its own commit, by `run_records`' readers: `counts` None for
    one built by hand, and nothing else read."""
    folder = f"{factory.work_rel(main)}/{name}"

    def show(rel: str) -> str | None:
        return factory._git(main, "show", f"{commit}:{folder}/{rel}")

    def listing(rel: str) -> str:
        listed = factory._git(main, "ls-tree", "-r", "--name-only", commit, f"{folder}/{rel}")
        return "\n".join(p[len(folder) + 1 :] for p in (listed or "").splitlines())

    rr = factory.run_records
    counts = rr.run_counts(show, listing)
    if counts is None:
        return {"name": name, "counts": None}
    return {
        "name": name, "counts": counts, "pipe": rr.pipeline_counts(show, listing),
        "spend": rr.spend_rows(show)["rows"], "autonomy": rr.autonomy_counts(show, listing),
    }  # fmt: skip


def _row(figure: str, value: object, n: int, of: str, why: str) -> dict:
    """One figure: its value and the `n` it was taken over, `few` below `TUNE_FEW`; or, with
    nothing to take it over, null and why, never a 0."""
    if n and value is not None:
        return {"figure": figure, "value": value, "n": n, "of": of} | (
            {"few": True} if n < TUNE_FEW else {}
        )
    return {"figure": figure, "value": None, "n": 0, "unmeasured": why}


def _median_p85(values: list) -> dict | None:
    """`values`' median and nearest-rank 85th percentile, None with none."""
    ordered = sorted(values)
    if not ordered:
        return None
    median = statistics.median(ordered)
    return {"median": round(median, 2) if isinstance(median, float) else median,
            "p85": ordered[math.ceil(0.85 * len(ordered)) - 1]}  # fmt: skip


def _spent(changes: list[dict], keep) -> list[tuple[float | None, float]]:
    """Each change's dollars and minutes over its spend rows `keep` takes, for the changes with
    any: dollars None where no row reported one."""
    out = []
    for c in changes:
        rows = [r for r in c["spend"] if keep(r)]
        if rows:
            usd = [r["usd"] for r in rows if r["usd"] is not None]
            out.append((round(sum(usd), 6) if usd else None, sum(r["minutes"] for r in rows)))
    return out


def _spend_value(spent: list[tuple[float | None, float]]) -> dict | None:
    if not spent:
        return None
    usd = [u for u, _ in spent if u is not None]
    return {"usd": _median_p85([round(u, 2) for u in usd]),
            "minutes": _median_p85([round(m, 2) for _, m in spent])}  # fmt: skip


def _key_figures(ran: list[dict], cfg: dict, gone: str | None) -> tuple[dict, list[dict]]:
    """Every key's figures and the `overall` rows, over the factory changes `ran`; each taken from
    history unmeasured with `gone` when there is no history to take it over."""

    def row(figure: str, value: object, n: int, of: str, why: str) -> dict:
        return _row(figure, value, n, of, gone or why)

    keys: dict[str, list[dict]] = {}
    for depth, key in (("full", "reviewers"), ("light", "light.reviewers")):
        at = [c for c in ran if c["pipe"]["depth"] == depth]
        keys[key] = _panel_rows(at, depth, row)
        rounds_key = "rounds" if depth == "full" else "light.rounds"
        now = cfg["rounds"] if depth == "full" else cfg["light"]["rounds"]
        keys[rounds_key] = _round_rows(at, depth, now, row)
    keys["reviewers"].append(_row(ESCAPES_FIGURE, None, 0, "", ESCAPES_WHY))
    for role in factory.ROLES:
        mine = [c for c in ran if any(r["role"] == role for r in c["spend"])]
        keys[f"models.{role}"] = _split_rows(mine, role, "model", "on", row)
        keys[f"effort.{role}"] = _split_rows(mine, role, "effort", "at", row)
    keys["machine.slots"] = _machine_rows(ran, row)
    landed = [c for c in ran if c["pipe"]["landed"]]
    sizes = [c["pipe"]["train_size"] for c in landed if c["pipe"]["train_size"] is not None]
    ejected: Counter = Counter()
    for c in landed:
        ejected.update(c["pipe"]["ejections"])
    none_landed = "the factory landed no change in the window"
    keys["land.batch"] = [
        row("train sizes", _median_p85(sizes), len(sizes), "changes",
            "no landed change recorded its train"),
        row("ejections by cause", dict(ejected), len(landed), "changes", none_landed),
    ]  # fmt: skip
    moves = [c["pipe"]["moves"] for c in landed if c["pipe"]["moves"] is not None]
    keys["land.moves"] = [
        row("base moves per landed change", _median_p85(moves), len(moves), "changes",
            none_landed),
    ]  # fmt: skip
    calls: Counter = Counter()
    called = 0
    for c in ran:
        got = c["autonomy"]["autopilot_calls"]
        called += bool(sum(got.values()))
        calls.update(got)
    keys["autopilot.debt"] = [
        row("autopilot's calls, by whether the person overturned",
            {k: calls[k] for k in ("stood", "overturned", "unread")}, called, "changes",
            "autopilot made no call in the window"),
    ]  # fmt: skip
    return keys, _overall_rows(ran, row)


def _panel_rows(at: list[dict], depth: str, row) -> list[dict]:
    """Each reviewer's lines at `depth`, kept and dropped, its spend there, and at the light
    depth the builder's panel's skips."""
    roles: dict[str, dict] = {}
    for c in at:
        for role, r in c["counts"]["reviews"].items():
            if role not in factory.run_records.REVIEWERS:
                continue
            got = roles.setdefault(role, {"n": 0, "asked": 0, "seen": 0, "of": 0, "dropped": 0})
            got["n"] += 1
            got["asked"] += r["requests"]
            if "dropped" in r:
                got["seen"] += 1
                got["of"] += r["requests"]
                got["dropped"] += r["dropped"]
    none = f"no {depth} run in the window"
    rows = []
    for role in factory.run_records.REVIEWERS:
        if role not in roles:
            continue
        got = roles[role]
        kept = round((got["of"] - got["dropped"]) / got["of"], 2) if got["of"] else None
        value = {"asked": got["asked"], "dropped": got["dropped"] if got["seen"] else None,
                 "kept_share": kept}  # fmt: skip
        rows.append(row(f"{role}: CHANGE lines asked for, dropped and kept", value, got["n"],
                        "changes", none))  # fmt: skip
        spent = _spent(at, lambda r, role=role: r["role"] == role)
        rows.append(row(f"{role}: spend per change", _spend_value(spent), len(spent), "changes",
                        f"no {depth} run recorded the {role} reviewer's spend"))  # fmt: skip
    if not roles:
        rows.append(row("CHANGE lines asked for, dropped and kept, by reviewer", None, 0, "",
                        none))  # fmt: skip
    if depth == "light":
        panelled = [c for c in at if c["pipe"]["skipped"] is not None]
        skips = Counter(role for c in panelled for role in c["pipe"]["skipped"])
        rows.append(row("reviewers the builder's panel skipped", dict(skips), len(panelled),
                        "changes", "no light run in the window recorded its panel"))  # fmt: skip
    return rows


def _round_rows(at: list[dict], depth: str, now: int, row) -> list[dict]:
    """`depth`'s rounds per change, how many reached `now`, and the approver's decisions."""
    rounds = [c["counts"]["rounds"] for c in at]
    decided = Counter(c["counts"]["decision"] for c in at)
    none = f"no {depth} run in the window"
    return [
        row("review rounds per change", _median_p85(rounds), len(at), "changes", none),
        row("changes that reached the rounds set now",
            {"reached": sum(r >= now for r in rounds), "rounds": now}, len(at), "changes", none),
        row("the approver's decisions", {k: decided[k] for k in ("READY", "ESCALATE")}, len(at),
            "changes", none),
    ]  # fmt: skip


def _split_rows(mine: list[dict], role: str, field: str, word: str, row) -> list[dict]:
    """`role`'s spend per change split by its rows' `field`, `model` or `effort` (`unknown`
    without one), one row each."""
    seen = sorted({r[field] or "unknown" for c in mine for r in c["spend"] if r["role"] == role})
    rows = []
    for value in seen:
        spent = _spent(mine, lambda r, v=value: r["role"] == role and (r[field] or "unknown") == v)
        rows.append(row(f"spend per change {word} {value}", _spend_value(spent), len(spent),
                        "changes", f"no run of the {role} recorded its spend"))  # fmt: skip
    return rows or [row(f"spend per change, by {field}", None, 0, "",
                        f"no factory run in the window ran the {role}")]  # fmt: skip


def _machine_rows(ran: list[dict], row) -> list[dict]:
    """The waits for the machine per change by cause, and the cores used against the share given,
    by step, never one step summed into another."""
    rr = factory.run_records
    waited = [c["pipe"]["machine_waits"] for c in ran if c["pipe"]["machine_waits"]]
    causes = {
        cause: _median_p85([sum(w[cause] for w in rows) for rows in waited])
        for cause in rr.WAIT_CAUSES
    }
    rows = [row("waits for the machine per change by cause, seconds",
                causes if waited else None, len(waited), "changes",
                "no factory change recorded a wait for the machine")]  # fmt: skip
    steps: dict[str, dict] = {}
    for c in ran:
        for step, s in rr.use_by_step(c["pipe"]["machine_use"]).items():
            got = steps.setdefault(step, {"changes": 0, "wall": 0.0, "cpu": 0.0, "share_s": 0.0})
            got["changes"] += 1
            for k in ("wall", "cpu", "share_s"):
                got[k] += s[k]
    for step, got in steps.items():
        value = None
        if got["wall"]:
            cores, share = got["cpu"] / got["wall"], got["share_s"] / got["wall"]
            value = {"cores": round(cores, 2), "share": round(share, 2),
                     "ratio": round(cores / share, 2) if share else None}  # fmt: skip
        rows.append(row(f"{step}: cores used against the share given", value, got["changes"],
                        "changes", f"no time recorded for the {step} step"))  # fmt: skip
    if not steps:
        rows.append(row("cores used against the share given, by step", None, 0, "",
                        "no factory change recorded what its steps used"))  # fmt: skip
    return rows


def _overall_rows(ran: list[dict], row) -> list[dict]:
    """Red round gates per build, mends by cause and by role, and spend per factory change."""
    built = [c["pipe"]["builds"] for c in ran if c["pipe"]["builds"]]
    builds = [b for found in built for b in found]
    red = sum(builds)
    causes: Counter = Counter()
    roles: Counter = Counter()
    mends = 0
    for c in ran:
        got = c["autonomy"]
        mends += got["mends"]["build"] + got["mends"]["landing"]
        causes.update(got["causes"])
        roles.update(got["roles"])
    spent = _spent(ran, lambda r: True)
    none = "no factory change in the window"
    return [
        row("red round gates per build",
            {"red": red, "builds": len(builds), "rate": round(red / len(builds), 2)}
            if builds else None, len(built), "changes",
            "no factory change recorded a round gate"),
        row("mends by cause and by role",
            {"mends": mends, "causes": dict(causes), "roles": dict(roles)}, len(ran), "changes",
            none),
        row("spend per factory change", _spend_value(spent), len(spent), "changes",
            "no factory change recorded its agents' spend"),
    ]  # fmt: skip
