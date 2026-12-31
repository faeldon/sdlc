"""trial — Claude Code's `/code-review` beside the factory's code reviewer, measured (769).

A temporary trial, kept apart so it can be taken out whole once the person has decided which
reviewer stays: deleting this file, its hooks in `factory.py` (each one call into here), its two
readers in `run_records.py` (`read_trial()`, `trial_marks()`), the arbiter's `## trial` prompt part
and agent section, and the key, takes it out.

**The key.** `[trial] code-review = true|false` in `.sdlc/factory.toml`, read from the base
branch's file alone (`factory._base_factory()`), so a change's own file can't take its round in;
a value that isn't a boolean is a warning that leaves it off, and a checkout that sets it otherwise
than the base is told it applies once it lands (`config_warnings()`). With it off and no record
written, nothing the factory prints or writes changes.

**Take-in.** A change is taken in or left out once, in the vouched `runs/trial.md`
(`run_records.TRIAL_RECORD`): `TAKEN: <identity>`, or `LEFT: <why>` with the identity it was left
under. Whichever comes first writes it, under the records ledger's lock, before any session starts:
`verdicts --record` naming round 1's `review`, or `agent --task review` for round 1
(`take_in()`). Taken only when the trial is on, round 1 is reviewed at the full depth with the
code reviewer in its panel, autopilot isn't running, the counted changes and the taken ones still
unsettled are fewer than `TRIAL_CHANGES` and the trial's spend is under `TRIAL_SPEND`; else left,
`light`, `no code reviewer`, `autopilot`, `ended: 30 counted` or `ended: $150 spent`. A round above
1 is never taken. Every later reading follows the record and decides nothing again; an unvouched
record is no record, and is never written over.

**The round.** In a taken round 1 our code reviewer and the arbiter start on `TRIAL_MODELS` at
`TRIAL_EFFORT` (`session_model()`), their mends and reasks included; every other reviewer and
round, every landing and patch round, as `factory.run_model()` and `factory.effort_for()` give
them. `/code-review` is due (`missing()`) once `reviews/round-1/code.md` is filed, and the round
isn't complete until the record is settled (`unsettled()`), so neither reviewer sees the other's
findings and the arbiter reads both. `agent --task review --role code-review` runs it once, and
once more after a failed attempt (`run_code_review()`): `claude -p "/code-review medium"`
(`CODE_REVIEW_PROMPT`) on `opus` at `medium`, in the base branch's `mode`, with no permission
prompts, project settings alone, no MCP server and the edit tools, `git commit`, `git push` and
`gh` denied (`DENIED`), in a scratch: a `git clone --local --no-checkout` under the system temp dir,
`origin` removed, detached at the change's `HEAD`, the base branch a local branch at its tip, the
change's uncommitted work laid on but for the folder's `reviews/` and the trial's files
(`scratch()`). The session holds its weight whole, its config and machine share read from the
change's worktree; the scratch is removed when the call ends. A non-zero exit, a timeout, a reply
`read_code_review()` can't read, or a scratch whose `HEAD` or tree moved fails the attempt; after a
second, `FAILED:` lines and `UNCOUNTED`, and a person's stop `UNCOUNTED: stopped by the person`:
the round goes on without it, and `agent` exits 0, never a stop. A move in the change's own
worktree is 747's stop (`factory.session_moves()`). A read reply is filed in `runs/trial-reply.md`
through the reply passes, and the record gets `FILED`, `VERSION:`, `HEAD:` and a `FINDING:` line
each; `runs/trial.diff` is round 1's code from that `HEAD`, outside the change folders, so each
finding's code can be rebuilt from history. Every cost row of the taken round's code reviewer,
`/code-review` and arbiter carries `"trial": <identity>` (`cost_tag()`).

**Blind.** `pool()` adds the record's findings to `code`'s changes in round 1, a text identical to
one of ours listed once, the round's `code` changes sorted by their `path:line` lead, then their
text, so a `C<n>` id says nothing of who raised it, and the arbiter's file tools are denied the
three files that name the source (`arbiter_denies()`). Neither the prompt nor the ids name the
source; `/code-review`'s writing style still can, and a shell can still read the files: the
blindness is what the arbiter is given, not a wall.

**Marks.** In a taken round whose record is `FILED`, every `code` answer carries a mark after its
id, read by `run_records.trial_marks()`: `KEPT: code: C<n>: important: …`, or `DROPPED: code: C<n>:
minor|false|spec: … — why`, or `DROPPED: code: C<n>: same C<k>: … — why` for a `C<k>` that is
itself joined to none. A missing or wrong mark is the arbiter's mend (`mark_problems()`).
`important` goes to rework; `carried()` writes each `minor` and `spec` drop to `notes.md` once;
`false` and `same` are only dropped.

**The count and the report.** Read from records alone (`records()`): landed changes at their own
commit, the `Close` commit's parent, as committed; open ones in their worktrees, each record only
while the ledger vouches for it; a change at `stage: dropped` never counts, but its spend does
while a `Drop` record still holds its folder. A change counts once its taken round's arbiter answer
reads with every mark, or once its record is filed with nothing pooled, which owes no answer (D8:
neither reviewer found anything). The trial's identity (`IDENTITY`) hashes the rule's numbers, the
models, the effort and `/code-review`'s invocation, so a change to any starts the count again; a
record or cost row of another identity is an earlier trial's, never counted or summed.
`factory.py trial` prints the report (`report()`), its result only once `TRIAL_CHANGES` count
(`result()`, called only from `cmd_trial()`), and `--sample` a blind, stable sample (`sample()`).
Nothing reads the result to change a reviewer, a model or a panel: the person decides what stays.

The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is one of the trial's named entries or only code here calls it. `factory.py` loads
this file by path and binds `factory` here to a live view of its own names right after, as it does
`holding.py`. Every name this code shares with the rest of the script is read as `factory.<name>`
when it runs; `factory.py` calls `trial.<name>`, and the tests `factory.trial.<name>`. `factory` is
unbound while this file loads, so nothing evaluated at load may read it.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
import shutil
import stat
import subprocess
import tempfile
import uuid
from contextlib import ExitStack, contextmanager, suppress
from pathlib import Path

factory = None  # bound by factory.py

# The rule, fixed before the first counted change and hashed into the identity (R15): the count
# that ends the trial, the trial's own spend that ends it, how many important problems a reviewer
# alone must find to be kept, the blind sample's size and the disagreements past which the result
# can't be used yet.
TRIAL_CHANGES = 30
TRIAL_SPEND = 150.0
TRIAL_KEEP_AT = 5
TRIAL_SAMPLE = 40
TRIAL_DISAGREE = (8, 40)
# The trial round's models and effort, whatever `[models]` and `[effort]` say (R4).
TRIAL_MODELS = {"code": "opus", "arbiter": "opus", "code-review": "opus"}
TRIAL_EFFORT = "medium"
# `/code-review` as the backtest ran it (R6): its level given, since with none it reuses the level
# last typed on the machine.
TRIAL_ROLE = "code-review"
CODE_REVIEW_PROMPT = "/code-review medium"
DENIED = ("Edit", "Write", "NotebookEdit", "Bash(git commit:*)", "Bash(git push:*)", "Bash(gh:*)")
CODE_REVIEW_FLAGS = (
    "--permission-prompts", "none", "--setting-sources", "project", "--strict-mcp-config",
)  # fmt: skip
# The runs `start`'s bound adds while the trial would take a change: one `/code-review` and its
# one retry.
TRIAL_RUNS = 2
# Why a change is left out (R3).
LEFT_LIGHT = "light"
LEFT_NO_CODE = "no code reviewer"
LEFT_AUTOPILOT = "autopilot"
LEFT_COUNTED = f"ended: {TRIAL_CHANGES} counted"
LEFT_SPENT = f"ended: ${TRIAL_SPEND:g} spent"


def _identity() -> str:
    rule = {
        "changes": TRIAL_CHANGES, "spend": TRIAL_SPEND, "keep_at": TRIAL_KEEP_AT,
        "sample": TRIAL_SAMPLE, "disagree": list(TRIAL_DISAGREE), "models": TRIAL_MODELS,
        "effort": TRIAL_EFFORT,
        "invocation": [CODE_REVIEW_PROMPT, *CODE_REVIEW_FLAGS, *DENIED],
    }  # fmt: skip
    canon = json.dumps(rule, sort_keys=True)
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()[:16]


IDENTITY = _identity()


# ---------------------------------------------------------------- R8: the reply's shape

NOTHING_FOUND = "No important findings."
COUNT_RE = re.compile(r"^(\d+) findings?(?: \(([^)]*)\))?:\s*$")
ITEM_RE = re.compile(r"^(\d+)\.\s+(?:(Security|Ungraded)\s+)?(.*)$")
ITEM_LEAD_RE = re.compile(r"^`([^`\s]+?):(\d+)`:\s*(.*)$")
FINDING_LEAD_RE = re.compile(r"^(\S+?):(\d+): \S")
UNFINISHED = "Second look didn't finish"


def read_code_review(text: str) -> tuple[list[dict] | None, str | None]:
    """A `/code-review` reply's findings, each `{"text": "path:line: text", "security"}`, or None
    and why it can't be read (R8): only the whole reply `NOTHING_FOUND` is none found. The count
    line may come anywhere before the first item; each item's lines are joined, its `Fix:` and
    `Failure scenario:` included, its `Security` or `Ungraded` tag stripped and a security tag kept
    apart. An unfinished second look, an ungraded count, a count that isn't the items read, an
    item with no `path:line`, no count line, or any other shape is unread, never none found."""
    body = text.strip()
    if body == NOTHING_FOUND:
        return [], None
    if not body:
        return None, "the reply is empty"
    if body.startswith(UNFINISHED):
        return None, "its second look didn't finish"
    lines = body.splitlines()
    at = next((i for i, line in enumerate(lines) if COUNT_RE.match(line.strip())), None)
    if at is None:
        return None, "no count line reads"
    count = COUNT_RE.match(lines[at].strip())
    if "ungraded" in (count.group(2) or ""):
        return None, "its findings are ungraded"
    items: list[dict] = []
    for line in lines[at + 1 :]:
        m = ITEM_RE.match(line)
        if m:
            items.append({"tag": m.group(2), "parts": [m.group(3).strip()]})
        elif not line.strip():
            continue
        elif items and line[:1].isspace():
            items[-1]["parts"].append(line.strip())
        else:
            return None, f"a line outside any item: {line.strip()[:80]}"
    if len(items) != int(count.group(1)):
        return None, f"its count says {count.group(1)}, but {len(items)} items read"
    found = []
    for item in items:
        lead = ITEM_LEAD_RE.match(item["parts"][0])
        if not lead:
            return None, f"an item names no path:line: {item['parts'][0][:80]}"
        said = " ".join(p for p in [lead.group(3), *item["parts"][1:]] if p)
        found.append({"text": f"{lead.group(1)}:{lead.group(2)}: {said}",
                      "security": item["tag"] == "Security"})  # fmt: skip
    return found, None


# ---------------------------------------------------------------- R1: the key


def setting(root: Path) -> tuple[bool, list[str]]:
    """Whether the base branch's `[trial] code-review` is true (R1), and what was wrong with it:
    a table that isn't one, an unknown key or a value that isn't a boolean leaves it off."""
    table = factory._base_factory(root).get("trial")
    if table is None:
        return False, []
    if not isinstance(table, dict):
        return False, ["trial must be a table: code-review = true or false"]
    warnings = [f"unknown key trial.{k}" for k in table if k != TRIAL_ROLE]
    value = table.get(TRIAL_ROLE, False)
    if not isinstance(value, bool):
        return False, [*warnings, "trial.code-review must be true or false, so the trial is off"]
    return value, warnings


def config_warnings(root: Path, data: dict) -> list[str]:
    """`load_config()`'s warnings for `[trial]` (R1): the base branch's, and one when this
    checkout's file sets it otherwise than the base."""
    _, warnings = setting(root)
    if "trial" in data and data.get("trial") != factory._base_factory(root).get("trial"):
        warnings.append(
            f"trial is read from the base branch's {factory.CONFIG_FILE.as_posix()}: this "
            "checkout's [trial] applies once it lands"
        )
    return warnings


def config_field(root: Path) -> dict | None:
    """What `config` prints as `trial` while the trial is on: None when off (R2)."""
    on, _ = setting(root)
    return {TRIAL_ROLE: True, "identity": IDENTITY} if on else None


# ---------------------------------------------------------------- R3: take-in


def record_path(folder: Path) -> Path:
    return folder / factory.run_records.TRIAL_RECORD


def vouched_record(root: Path, folder: Path) -> dict | None:
    """The change's trial record as the ledger vouches for it, else None: no record, or one the
    script didn't write, which counts as none and is never written over."""
    path = record_path(folder)
    if not path.is_file() or not factory.vouched(root, folder, path):
        return None
    return factory.run_records.read_trial(path.read_text(encoding="utf-8"))


def taken(root: Path, folder: Path, rnd: int | None) -> dict | None:
    """The record when round `rnd` is a taken round, round 1 of a change taken under this
    identity, else None."""
    if rnd != 1:
        return None
    found = vouched_record(root, folder)
    return found if found and found["taken"] == IDENTITY else None


def left_why(root: Path, state: dict) -> str | None:
    """Why the change `state` reads would be left out now (R3), or None to take it."""
    if state.get("depth") != "full":
        return LEFT_LIGHT
    if "code" not in (state.get("reviewers") or []):
        return LEFT_NO_CODE
    if factory.autopilot_running(root):
        return LEFT_AUTOPILOT
    return standing(root)["ended"]


def take_in(root: Path, folder: Path, state: dict) -> dict | None:
    """Write the change's record once (R3), for round 1's review, before any session starts:
    `TAKEN: <identity>` or `LEFT: <why>` with the identity, vouched under the records ledger's
    lock, so of two writers racing one writes. Nothing with the trial off, at any other round or
    step, or once any record is there, vouched or not. The record as it now stands."""
    if state.get("next") != "review" or state.get("round") != 1 or not setting(root)[0]:
        return vouched_record(root, folder)
    path = record_path(folder)
    if path.exists():
        return vouched_record(root, folder)
    why = left_why(root, state)
    text = f"LEFT: {why}\nIDENTITY: {IDENTITY}\n" if why else f"TAKEN: {IDENTITY}\n"
    rel = path.relative_to(folder).as_posix()
    with suppress(OSError), factory._records_locked(root) as where:
        if not path.exists():
            factory._ledger_append_held(where, factory._ledger_line(folder.name, rel, text))
            path.parent.mkdir(parents=True, exist_ok=True)
            factory._write_atomic(path, text)
    return vouched_record(root, folder)


def _add(root: Path, folder: Path, lines: list[str]) -> None:
    """Add `lines` to the change's vouched record, the new version vouched first. Raises OSError
    when the ledger refuses, writing nothing."""
    path = record_path(folder)
    text = path.read_text(encoding="utf-8")
    text = text + ("" if text.endswith("\n") else "\n") + "".join(f"{x}\n" for x in lines)
    factory._vouch(root, folder, path, text)
    factory._write_atomic(path, text)


# ---------------------------------------------------------------- R11, R12: pooling and marks

POOL_LEAD_RE = re.compile(r"^(\S+?):(\d+):")


def _lead_key(text: str) -> tuple:
    m = POOL_LEAD_RE.match(text)
    return (0, m.group(1), int(m.group(2))) if m else (1, "", 0)


def pool(code: list[str], findings: list[dict]) -> list[tuple[str, set[str]]]:
    """Our code reviewer's changes and `/code-review`'s findings as one list (R11): each text
    once, with the reviewers that raised it, sorted by its `path:line` lead, then its text, so its
    place says nothing of who raised it."""
    pooled: dict[str, set[str]] = {}
    for text in code:
        pooled.setdefault(text, set()).add("code")
    for f in findings:
        pooled.setdefault(f["text"], set()).add(TRIAL_ROLE)
    return sorted(pooled.items(), key=lambda kv: (_lead_key(kv[0]), kv[0]))


def pool_round(reviews: dict, record: dict | None) -> None:
    """Round 1's `code` review with a filed record's findings pooled in, in place (R11): its
    changes `pool()`'s texts, its verdict `CHANGES` when any is there. Nothing without a filed
    record or a `code` review read."""
    if not record or not record["filed"] or "code" not in reviews:
        return
    review = reviews["code"]
    ours = review["changes"] if review["verdict"] == "CHANGES" else []
    pooled = [text for text, _ in pool(ours, record["findings"])]
    review["changes"] = pooled
    review["verdict"] = "CHANGES" if pooled else review["verdict"]


MARK_SHAPE = (
    "in this round each code answer carries its mark after its id: KEPT: code: C<n>: important: "
    "…, or DROPPED: code: C<n>: minor|false|spec: … — why, or DROPPED: code: C<n>: same C<k>: … "
    "— why, C<k> another code id joined to none"
)


def mark_problems(ids: list[str], marks: dict[str, dict]) -> list[tuple[str, str]]:
    """Each `code` id of `ids` whose mark is missing or wrong (R12), as `(id, why)`: no mark, a
    `KEPT` marked other than `important`, a `DROPPED` marked `important`, or a `same` naming
    itself, no `code` id, or one joined in turn."""
    wrong = []
    for ident in ids:
        m = marks.get(ident)
        if m is None:
            continue
        if m["mark"] is None:
            wrong.append((ident, "carries no mark"))
        elif m["kept"] and m["mark"] != "important":
            wrong.append((ident, f"is kept but marked {m['mark']}, not important"))
        elif not m["kept"] and m["mark"] == "important":
            wrong.append((ident, "is dropped but marked important"))
        elif m["mark"] == "same":
            other = marks.get(m["same"]) if m["same"] in ids else None
            if m["same"] == ident or other is None:
                wrong.append((ident, f"joins {m['same']}, which is no other code change"))
            elif other["mark"] == "same":
                wrong.append((ident, f"joins {m['same']}, which is joined in turn"))
    return wrong


def round_marks(record: dict | None, reviews: dict, text: str) -> tuple[dict, list[str]]:
    """The marks of round 1's arbiter answer `text` (R12), each `C<n>` of `code`'s pooled changes
    to `{"kept", "mark", "same"}`, and the problems a mend takes, each naming the mark's shape:
    none without a filed record, which marks nothing."""
    if not record or not record["filed"] or "code" not in reviews:
        return {}, []
    ids = [i for i, role, _ in factory.asked_changes(reviews) if role == "code"]
    marks = factory.run_records.trial_marks(text)
    where = f"reviews/round-1/{factory.run_records.VERIFIED}"
    problems = [f"{where} answers code: {i} {why}: {MARK_SHAPE}" for i, why in
                mark_problems(ids, marks)]  # fmt: skip
    return {i: marks[i] for i in ids if i in marks}, problems


# ---------------------------------------------------------------- R14: the count, from records


def _code_changes(text: str | None) -> list[str] | None:
    """Our code reviewer's asked changes in its reply `text`, as `read_rounds()` reads them: its
    `CHANGE:` lines under a `CHANGES` verdict, none under `PASS`; None for no verdict read."""
    lines = (text or "").splitlines()
    answer = factory.run_records.opening(lines, factory.run_records.VERDICT_RE)
    if not answer:
        return None
    at, m = answer
    if m.group(1) != "CHANGES":
        return []
    found = [c.group(1) for c in map(factory.run_records.CHANGE_RE.match, lines[at + 1 :]) if c]
    return list(dict.fromkeys(found))


def tagged_cost(data: bytes, identity: str = IDENTITY) -> dict:
    """The cost rows of `costs.jsonl`'s `data` tagged with `identity` (R10, R14), as
    `run_records.parse_costs()` parses them: `usd`, `by_role` and the rows."""
    lines = []
    for line in data.splitlines():
        with suppress(ValueError):
            row = json.loads(line)
            if isinstance(row, dict) and row.get("trial") == identity:
                lines.append(line)
    return factory.run_records.parse_costs(b"\n".join(lines))


def change_figures(record: dict, code: str | None, verified: str | None) -> dict:
    """One change's reading for the count and the report (R14, R16): `status`, `counted` once its
    taken round's arbiter answer reads with every mark, or once filed with nothing pooled, which
    owes no answer (D8); `failed` once left uncounted after its attempts, `left`, or `unsettled`;
    and once counted, `findings`, each pooled change with its `id`, `text`, `sources` and `mark`."""
    out = {"status": "unsettled", "findings": []}
    if record["left"]:
        return {**out, "status": "left"}
    if record["uncounted"] is not None:
        return {**out, "status": "failed"}
    ours = _code_changes(code)
    if not record["filed"] or ours is None:
        return out
    pooled = pool(ours, record["findings"])
    if not pooled:
        return {"status": "counted", "findings": [], "kept": 0}
    if verified is None:
        return out
    ids = [f"C{i}" for i in range(1, len(pooled) + 1)]
    marks = factory.run_records.trial_marks(verified)
    if any(i not in marks for i in ids) or mark_problems(ids, marks):
        return out
    findings = [
        {"id": i, "text": text, "sources": sorted(sources), "mark": marks[i]["mark"],
         "same": marks[i]["same"]}
        for i, (text, sources) in zip(ids, pooled, strict=True)
    ]  # fmt: skip
    kept = sum(1 for line in verified.splitlines() if factory.run_records.KEPT_RE.match(line))
    return {"status": "counted", "findings": findings, "kept": kept}


def _change_record(
    name: str, where: str, commit: str | None, show, stage: str | None
) -> dict | None:
    """One change's row of the report (R14, R16) from its files as `show` reads them, None with
    no trial record: a dropped change's figures are kept, its status `dropped`."""
    record = factory.run_records.read_trial(show(factory.run_records.TRIAL_RECORD.as_posix()) or "")
    if record is None:
        return None
    costs = show(factory.run_records.COSTS.as_posix()) or ""
    found = {"change": name, "where": where, "commit": commit, "record": record,
             "identity": record["identity"], "dropped": stage == "dropped",
             "cost": tagged_cost(costs.encode("utf-8"), record["identity"] or ""),
             "rework": _rework_cost(costs), "version": record["version"]}  # fmt: skip
    if record["identity"] == IDENTITY:
        verified = show(f"reviews/round-1/{factory.run_records.VERIFIED}")
        found.update(change_figures(record, show("reviews/round-1/code.md"), verified))
    else:
        found.update(status="earlier", findings=[])
    if found["dropped"]:
        found["status"] = "dropped"
    return found


def _rework_cost(costs: str) -> float:
    """Round 1's rework sessions' cost (R16), from a change's `costs.jsonl`: the rows of the
    `rework` task for round 1, as `run_records.parse_costs()` totals them."""
    lines = []
    for line in costs.splitlines():
        with suppress(ValueError):
            row = json.loads(line)
            if isinstance(row, dict) and row.get("task") == "rework" and row.get("round") == 1:
                lines.append(line.encode("utf-8"))
    return factory.run_records.parse_costs(b"\n".join(lines))["usd"]


def _stage_of(text: str | None) -> str | None:
    return factory.run_records.frontmatter(text or "").get("stage") or None


def records(root: Path) -> dict:
    """Every change's trial record (R14): `changes`, landed ones at their own commit, the `Close`
    commit's parent (`factory.closes()`), as committed, a dropped one at its `Drop` record's
    branch commit, and open ones in their worktrees, each record only while the ledger vouches
    for it; and `fixed`, the bugs `Sdlc-Fixes` names, for the escapes line."""
    main = factory.main_checkout(root)
    base = factory._base(main)
    work = factory.work_rel(main)
    found: dict[str, dict] = {}
    fixed: list[dict] = []
    if base:
        held = _ever_recorded(main, base, work)
        landed, fixed = factory.closes(main, base)
        for name, rec in landed.items():
            if name not in held:
                continue
            commit = rec["commit"]

            def show(rel: str, commit: str = commit, name: str = name) -> str | None:
                return factory._git(main, "show", f"{commit}:{work}/{name}/{rel}")

            if (change := _change_record(name, "landed", commit, show, None)) is not None:
                found[name] = change
        for name, commit in _drops(main, base).items():
            if name in found or name not in held:
                continue

            def show(rel: str, commit: str = commit, name: str = name) -> str | None:
                return factory._git(main, "show", f"{commit}:{work}/{name}/{rel}")

            if (change := _change_record(name, "dropped", commit, show, "dropped")) is not None:
                found[name] = change
    for name, path in factory.train._change_checkouts(main).items():
        folder = path / work / name
        if name in found or not factory.vouched(path, folder, record_path(folder)):
            continue

        def show(rel: str, folder: Path = folder) -> str | None:
            with suppress(OSError, UnicodeDecodeError):
                return (folder / rel).read_text(encoding="utf-8")
            return None

        stage = _stage_of(show("intent.md"))
        if (change := _change_record(name, "open", None, show, stage)) is not None:
            found[name] = change
    return {"changes": list(found.values()), "fixed": fixed}


def _ever_recorded(main: Path, base: str, work: str) -> set[str]:
    """The changes whose folder ever held a trial record in the base branch's history, a dropped
    change's branch included through its `Drop` merge: one `git log` of the commits that added
    one, so `records()` shows only those."""
    rel = factory.run_records.TRIAL_RECORD.as_posix()
    log = factory._git(
        main, "log", "--full-history", "--diff-filter=A", "--name-only", "--format=", base, "--",
        f"{work}/*/{rel}",
    ) or ""  # fmt: skip
    names = set()
    for line in log.splitlines():
        name, _, rest = line.strip().removeprefix(f"{work}/").partition("/")
        if rest == rel:
            names.add(name)
    return names


def _drops(main: Path, base: str) -> dict[str, str]:
    """Each `Drop <name>` record on the base branch's first-parent line, by name: the branch
    commit it merged, which holds the dropped change's folder."""
    log = factory._git(main, "log", "--first-parent", "--format=%P%x00%s", base) or ""
    out = {}
    for line in log.splitlines():
        parents, _, subject = line.partition("\x00")
        parts = parents.split()
        if subject.startswith("Drop ") and len(parts) > 1:
            out.setdefault(subject[len("Drop ") :].strip(), parts[1])
    return out


def standing(root: Path, found: dict | None = None) -> dict:
    """The trial's count and spend now (R14): `counted`, the changes counted; `unsettled`, the open
    changes taken and not yet counted, failed or dropped, each holding a place; `spend`, every
    cost row tagged with the identity, across every change read; and `ended`, why every later
    take-in leaves a change out, or None."""
    found = found if found is not None else records(root)
    mine = [c for c in found["changes"] if c["identity"] == IDENTITY]
    counted = sum(c["status"] == "counted" for c in mine)
    unsettled = sum(c["status"] == "unsettled" and c["where"] == "open" for c in mine)
    spend = round(sum(c["cost"]["usd"] for c in mine), 4)
    ended = (
        LEFT_COUNTED if counted + unsettled >= TRIAL_CHANGES
        else LEFT_SPENT if spend >= TRIAL_SPEND
        else None
    )  # fmt: skip
    return {"counted": counted, "unsettled": unsettled, "spend": spend, "ended": ended}


# ---------------------------------------------------------------- R4: the round's models


def session_model(root: Path, folder: Path | None, role: str, rnd: int | None) -> str | None:
    """The model a new session of `role` starts on in a taken round (R4): `TRIAL_MODELS`' for our
    code reviewer and the arbiter of round 1, its mends and reasks included, at `TRIAL_EFFORT`;
    None for every other role, round, landing and patch round."""
    if role not in ("code", "arbiter") or folder is None or not taken(root, folder, rnd):
        return None
    return TRIAL_MODELS[role]


# ---------------------------------------------------------------- R4: what `start` shows


def in_run(root: Path, folder: Path | None, cfg: dict) -> None:
    """Set `cfg["trial"]` to the run's trial field, in place, while the trial would take this
    change (R4): on and not ended, and the change not yet past round 1's review, its record
    unwritten. Nothing otherwise, so `start` and the digest are as before (R2)."""
    if not setting(root)[0]:
        return
    if folder is not None and (
        (folder / "reviews" / "round-1").exists() or record_path(folder).exists()
    ):
        return
    if standing(root)["ended"]:
        return
    cfg["trial"] = {"identity": IDENTITY, "runs": TRIAL_RUNS}


def run_field(run: dict) -> dict:
    """The `trial` field a run's fields and its digest hold (R4), `{}` without one."""
    return {"trial": run["trial"]} if run.get("trial") else {}


def extra_runs(cfg: dict) -> int:
    """The runs `max_runs()` adds while the trial would take the change: `TRIAL_RUNS`."""
    return TRIAL_RUNS if cfg.get("trial") else 0


def question_clause(start: dict) -> str:
    """The build question's clause for the trial (R4), empty without it."""
    if not start.get("trial"):
        return ""
    return (
        ", and round 1, if the trial takes it, also runs /code-review, our code reviewer and the "
        "arbiter on Opus there"
    )


def eye_lines(start: dict) -> list[str]:
    """The short question's line for the trial (R4), none without it."""
    if not start.get("trial"):
        return []
    return [
        "The code-review trial: round 1 may also run /code-review, with our code reviewer and the "
        f"arbiter on Opus there, up to {TRIAL_RUNS} more agent runs."
    ]


# ---------------------------------------------------------------- R5, R6: the scratch


def _hidden(root: Path, folder: Path) -> list[str]:
    """The pathspecs the scratch leaves out (R5): the change folder's `reviews/` and the trial's
    files, which name who raised what."""
    files = (Path("reviews"), factory.run_records.TRIAL_RECORD, factory.run_records.TRIAL_REPLY,
             factory.run_records.TRIAL_DIFF)  # fmt: skip
    return [(folder / f).relative_to(root).as_posix() for f in files]


def _diff(root: Path, tree: str, excluded: list[str]) -> bytes | None:
    """`git diff --binary` from `HEAD` to `tree`, the worktree as `worktree_tree()` wrote it, with
    `excluded` left out, as bytes; None when git won't give it."""
    specs = [".", *(f":(exclude){p}" for p in excluded)]
    try:
        done = subprocess.run(
            ["git", "-C", str(root), "diff", "--binary", "HEAD", tree, "--", *specs],
            capture_output=True, stdin=subprocess.DEVNULL, env=factory.git_env(),
        )  # fmt: skip
    except OSError:
        return None
    factory._git_forget()
    return None if done.returncode else done.stdout


def _state(where: Path) -> tuple[str | None, str | None]:
    """The scratch's `HEAD` and its tree as `worktree_tree()` writes it (R7), past the git memo."""
    factory._git_forget()
    return factory._git(where, "rev-parse", "HEAD"), factory.worktree_tree(where)


def _writable(func, path, _exc) -> None:
    """`rmtree`'s retry for a read-only file, as git leaves its packs."""
    with suppress(OSError):
        Path(path).chmod(stat.S_IWRITE | stat.S_IREAD)
        func(path)


def _remove(path: Path) -> None:
    shutil.rmtree(path, onerror=_writable)


@contextmanager
def scratch(root: Path, folder: Path):
    """The scratch `/code-review` runs in (R6), as `(path, why)`, `path` None and why when it
    can't be made: a `git clone --local --no-checkout` under the system temp dir, `origin` removed,
    detached at the change's `HEAD`, the base branch a local branch at its tip, and the change's
    uncommitted work, as `worktree_tree()` holds it, laid on as uncommitted changes, but for the
    folder's `reviews/` and the trial's files (R5). Nothing in the host's checkouts or index
    moves, and nothing shows in `git worktree list`. Removed when the block ends, read-only pack
    files first made writable."""
    made = Path(tempfile.mkdtemp(prefix="sdlc-code-review-"))
    where = made / "repo"
    try:
        head = factory._git(root, "rev-parse", "HEAD")
        tree = factory.worktree_tree(root)
        hidden = _hidden(root, folder)
        work = _diff(root, tree, hidden) if head and tree else None
        base, tip = factory._base_tip(root)
        steps = [
            factory._git(root, "clone", "-q", "--local", "--no-checkout", str(root), str(where)),
            factory._git(where, "remote", "remove", "origin"),
            factory._git(where, "checkout", "-q", "--detach", head or "HEAD"),
        ]
        if work is None or any(step is None for step in steps):
            yield None, "the scratch couldn't be made"
            return
        if base and tip and factory._git(where, "branch", "-f", base, tip) is None:
            yield None, f"the scratch couldn't hold {base} at its tip"
            return
        for rel in hidden:
            gone = where / rel
            if gone.is_dir():
                _remove(gone)
            elif gone.exists():
                gone.unlink()
        if work:
            done = subprocess.run(
                ["git", "-C", str(where), "apply", "--binary", "--whitespace=nowarn"],
                input=work, capture_output=True, env=factory.git_env(),
            )  # fmt: skip
            factory._git_forget()
            if done.returncode:
                yield None, "the change's uncommitted work wouldn't lay on the scratch"
                return
        yield where, None
    finally:
        _remove(made)


# ---------------------------------------------------------------- R6, R7, R9, R10: the session


def argv(mode: str, session: str) -> list[str]:
    """`/code-review`'s session as the backtest ran it (R6)."""
    return [
        "claude", "-p", CODE_REVIEW_PROMPT, "--model", TRIAL_MODELS[TRIAL_ROLE],
        "--effort", TRIAL_EFFORT, "--permission-mode", mode, *CODE_REVIEW_FLAGS,
        "--disallowedTools", *DENIED,
        "--output-format", "stream-json", "--verbose", "--session-id", session,
    ]  # fmt: skip


REFUSED = (
    "code-review runs only for --task review, in a round 1 the trial took whose record isn't "
    "settled, once reviews/round-1/code.md is filed: verdicts names it in missing then"
)


def run_code_review(root: Path, folder: Path, task: str, state: dict, cfg: dict) -> int:
    """`agent --task review --role code-review` (R6, R9): `/code-review` in a scratch, retried once
    after a failed attempt, its reply filed (`_file()`), or `UNCOUNTED` once both fail or the
    person stops it. Exit 0 whatever `/code-review` did, `trial` naming the outcome; 1 only on a
    refusal, the machine's wait, or 747's stop when the change's own worktree moved."""
    out = {"change": folder.name, "task": task, "role": TRIAL_ROLE}
    record = taken(root, folder, state.get("round"))
    if task != "review" or not record or record["settled"] or TRIAL_ROLE not in state["missing"]:
        return factory.emit({"refusals": [REFUSED]}, 1)
    hold = ExitStack()
    try:
        hold.enter_context(factory.agent_hold(
            root, cfg["machine"], folder.name, "agent", "normal", record=folder, whole=True,
            task=task,
        ))  # fmt: skip
    except factory.SlotWaitExpired as e:
        return factory.emit({**out, "problem": factory._agent_wait_problem(e)}, 1)
    failed: list[str] = []
    with hold:
        for _ in range(2):
            got = _attempt(root, folder, state, cfg)
            out["session"] = got["session"]
            if got.get("unwatched"):
                out["unwatched"] = got["unwatched"]
            if got.get("moved"):
                return factory.emit({**out, "problem": got["moved"]}, 1)
            if got.get("stopped"):
                return _settle(root, folder, out, ["UNCOUNTED: stopped by the person"])
            if got.get("findings") is not None:
                return _file(root, folder, out, got)
            failed.append(got["why"])
    return _settle(root, folder, out, [*(f"FAILED: {w}" for w in failed), "UNCOUNTED"])


def _settle(root: Path, folder: Path, out: dict, lines: list[str]) -> int:
    try:
        _add(root, folder, lines)
    except OSError as e:
        return factory.emit({**out, "problem": f"couldn't write the trial's record: {e}"}, 1)
    said = lines[-1].partition(": ")[2] or "; ".join(x.partition(": ")[2] for x in lines[:-1])
    return factory.emit({**out, "trial": f"uncounted: {said}"})


def _attempt(root: Path, folder: Path, state: dict, cfg: dict) -> dict:
    """One `/code-review` session in a fresh scratch (R6, R7): `findings` read, or why the attempt
    failed, or `stopped`, or `moved`, 747's stop for the change's own worktree; its cost row
    always recorded, tagged with the identity."""
    session = str(uuid.uuid4())
    got: dict = {"session": session}
    with scratch(root, folder) as (where, why):
        if where is None:
            return {**got, "why": why}
        before = _state(where)
        found = factory.worktree_reading(root)
        started = factory._utc_now()
        first = state.get("first") or 1
        purpose = factory.purpose_of(
            "review", TRIAL_ROLE, 1, first, None, factory.cost_rows(folder)
        )
        row = {"role": TRIAL_ROLE, "task": "review", "round": 1, "session": session,
               "started": started, "decided": None}  # fmt: skip
        record, request = factory._session_files(root, folder, row)
        factory.SESSION_STOP["request"] = request
        try:
            code, replies, problem, figures, *streamed = factory._claude(
                argv(cfg["mode"], session), root, where
            )
        finally:
            factory.SESSION_STOP["request"] = None
            for made in (record, request):
                with suppress(OSError):
                    if made is not None:
                        made.unlink(missing_ok=True)
        ended = factory._utc_now()
        calls = streamed[0] if streamed else None
        moved, unwatched = factory.session_moves(
            root, folder, TRIAL_ROLE, "review", session, found, started, calls
        )
        stopped = code == factory.STOPPED_EXIT and problem == factory.PERSON_STOPPED
        tagged = {"purpose": purpose, "task": "review", "round": 1, "trial": IDENTITY}
        if figures or stopped:
            factory.record_cost(
                folder, session, TRIAL_ROLE, TRIAL_MODELS[TRIAL_ROLE],
                figures or {"cost_usd": None}, started, ended,
                {**tagged, "stopped": True} if stopped else tagged, effort=TRIAL_EFFORT,
            )  # fmt: skip
        got["unwatched"] = unwatched
        if moved:
            return {**got, "moved": moved}
        if stopped:
            return {**got, "stopped": True}
        if code:
            return {**got, "why": problem or f"exit {code}"}
        if _state(where) != before:
            return {**got, "why": "it changed the scratch it ran in"}
        reply = factory.run_records._marked(replies[-1], where, factory.run_records.CLONE_MARK)
        reply = factory._host_redacted(
            factory._placeholders(factory._own_folder(reply, folder.name), root), root
        )
        findings, why = read_code_review(reply)
        if findings is None:
            return {**got, "why": f"its reply doesn't read: {why}"}
        return {**got, "findings": findings, "reply": reply}


def _file(root: Path, folder: Path, out: dict, got: dict) -> int:
    """File a read reply (R10): `runs/trial-reply.md`, `runs/trial.diff` (round 1's code from its
    `HEAD`, outside the change folders), and the record's `FILED`, `VERSION:`, `HEAD:` and a
    `FINDING:` line each, the security flag kept."""
    head = factory._git(root, "rev-parse", "HEAD")
    tree = factory.worktree_tree(root)
    work = _diff(root, tree, [factory.work_rel(root)]) if head and tree else None
    if work is None:
        return _settle(root, folder, out, ["FAILED: round 1's code couldn't be read", "UNCOUNTED"])
    text = got["reply"] if got["reply"].endswith("\n") else got["reply"] + "\n"
    (folder / factory.run_records.TRIAL_REPLY).write_text(text, encoding="utf-8", newline="\n")
    (folder / factory.run_records.TRIAL_DIFF).write_bytes(work)
    version = factory._claude_version()
    lines = ["FILED", f"VERSION: {'.'.join(map(str, version)) if version else 'unknown'}",
             f"HEAD: {head}"]  # fmt: skip
    lines += [
        f"FINDING: {factory.run_records.TRIAL_SECURITY if f['security'] else ''}{f['text']}"
        for f in got["findings"]
    ]
    try:
        _add(root, folder, lines)
    except OSError as e:
        return factory.emit({**out, "problem": f"couldn't write the trial's record: {e}"}, 1)
    return factory.emit({**out, "trial": "filed", "findings": len(got["findings"])})


# ---------------------------------------------------------------- R5, R11-R13: the round's hooks


def marked(record: dict, reviews: dict, path: Path, answers: list[dict]) -> list[str]:
    """`read_verified()`'s hook (R12): each `code` answer of `answers` given its `mark`, and the
    problems of the marks, for the arbiter's mend. Nothing until the record is filed."""
    if not record["filed"]:
        return []
    marks, problems = round_marks(record, reviews, path.read_text(encoding="utf-8"))
    ids = {(role, c): i for i, role, c in factory.asked_changes(reviews)}
    for a in answers:
        if a["role"] == "code" and (m := marks.get(ids.get(("code", a["change"])))):
            a["mark"], a["same"] = m["mark"], m["same"]
    return problems


def hold_round(rounds: list[dict]) -> None:
    """Round 1 of a taken change is never complete while its record is unsettled (R5), so no
    arbiter reads it before `/code-review` has replied or been left."""
    for r in rounds:
        if r.get("trial") and not r["trial"]["settled"]:
            r["complete"] = False


def missing(r: dict) -> list[str]:
    """`code-review` while round `r` is a taken round 1 whose record isn't settled, once our code
    reviewer's reply is filed (R5): never before, so neither sees the other's findings."""
    record = r.get("trial")
    if not record or record["settled"] or "code" not in r["reviews"]:
        return []
    return [TRIAL_ROLE]


def carried(rounds: list[dict]) -> list[str]:
    """`carry`'s lines for a taken round's `minor` and `spec` drops (R13): each once, a `spec` one
    worded as true but against the spec, with the arbiter's why."""
    out = []
    for r in rounds:
        if not r.get("trial") or not r["verified"]:
            continue
        for d in r["verified"]["dropped"]:
            if d.get("mark") == "minor":
                out.append(f"code: {d['change']} (minor: {d['why']})")
            elif d.get("mark") == "spec":
                out.append(
                    f"code: {d['change']} (true, but against the spec or a recorded answer: "
                    f"{d['why']})"
                )
    return out


def arbiter_part(current: dict) -> str:
    """The arbitrate prompt's mark part (R12), sent only in a taken round whose record is filed:
    it names no source (R11)."""
    record = current.get("trial")
    if not record or not record["filed"]:
        return ""
    return "\n" + factory.prompt_part("arbitrate", "trial")


def arbiter_denies(root: Path, folder: Path, role: str, rnd: int | None) -> list[str]:
    """The arbiter's deny rules in a taken round (R11): `Read`, `Grep` and `Glob` on the three
    files that name who raised what."""
    if role != "arbiter" or not taken(root, folder, rnd):
        return []
    files = [
        (folder / f).relative_to(root).as_posix()
        for f in (Path("reviews", "round-1", "code.md"), factory.run_records.TRIAL_RECORD,
                  factory.run_records.TRIAL_REPLY)
    ]  # fmt: skip
    return [
        "--disallowedTools",
        *(f"{tool}(./{f})" for f in files for tool in ("Read", "Grep", "Glob")),
    ]


def cost_tag(root: Path, folder: Path, role: str, rnd: int | None) -> dict:
    """`{"trial": <identity>}` for a cost row of a taken round's code reviewer or arbiter, their
    mends and reasks included (R10); `{}` for every other."""
    if role not in ("code", "arbiter") or not taken(root, folder, rnd):
        return {}
    return {"trial": IDENTITY}


# ---------------------------------------------------------------- R16-R18: the report

REVIEWED_BY = ("code", TRIAL_ROLE)
REMINDERS = (
    "The result needs the blind sample (factory.py trial --sample) judged first, in one session "
    "the person approves.",
    f"More than {TRIAL_DISAGREE[0]} of {TRIAL_DISAGREE[1]} disagreements with the arbiter's marks "
    "mean it can't be used yet.",
)
BLIND = (
    "The arbiter is blind by what it is given and what its file tools may open, not by a wall: a "
    "shell can read the trial's files, and /code-review's writing style can be recognised."
)


def _groups(findings: list[dict]) -> dict[str, dict]:
    """Each pooled finding not joined to another, by id, with the sources of every finding joined
    to it (R16): a `same` join makes a finding both reviewers' when they differ."""
    groups = {f["id"]: {**f, "sources": set(f["sources"])} for f in findings if f["mark"] != "same"}
    for f in findings:
        if f["mark"] == "same" and f["same"] in groups:
            groups[f["same"]]["sources"] |= set(f["sources"])
    return groups


def _seconds(rows: list[dict], role: str) -> float:
    return round(sum(r["duration_ms"] for r in rows if r.get("role") == role
                     and isinstance(r.get("duration_ms"), int)) / 1000, 1)  # fmt: skip


def report(root: Path) -> dict:
    """The trial's figures from its records (R16), reading and writing nothing else: for each of
    `code` and `code-review`, the important problems it alone found and those both found, its
    `false`, `minor` and `spec` marks, its sessions' cost and wall time, the findings it sent the
    builder and its share of round 1's rework cost; the arbiter's cost and time; the count and the
    spend; the left and failed changes by why; each `claude` version with the first change it ran
    on; the earlier identities' counts; the dropped changes read; and the bugs filed against
    counted changes, never part of the result."""
    found = records(root)
    mine = sorted((c for c in found["changes"] if c["identity"] == IDENTITY),
                  key=lambda c: c["change"])  # fmt: skip
    counted = [c for c in mine if c["status"] == "counted"]
    each = {r: {"alone": 0, "both": 0, "false": 0, "minor": 0, "spec": 0, "usd": 0.0,
                "seconds": 0.0, "sent": 0, "rework_usd": 0.0} for r in REVIEWED_BY}  # fmt: skip
    arbiter = {"usd": 0.0, "seconds": 0.0}
    for c in counted:
        for g in _groups(c["findings"]).values():
            if g["mark"] == "important":
                said = sorted(g["sources"])
                key = "both" if len(said) == 2 else "alone"
                share = c["rework"] / c["kept"] if c["kept"] else 0.0
                for r in said:
                    each[r][key] += 1
                    each[r]["sent"] += 1
                    each[r]["rework_usd"] += share / len(said)
        for f in c["findings"]:
            if f["mark"] in ("false", "minor", "spec"):
                for r in f["sources"]:
                    each[r][f["mark"]] += 1
        rows, by_role = c["cost"]["rows"], c["cost"]["by_role"]
        for r in REVIEWED_BY:
            each[r]["usd"] += by_role.get(r, 0.0)
            each[r]["seconds"] += _seconds(rows, r)
        arbiter["usd"] += by_role.get("arbiter", 0.0)
        arbiter["seconds"] += _seconds(rows, "arbiter")
    for r in REVIEWED_BY:
        each[r]["usd"] = round(each[r]["usd"], 4)
        each[r]["rework_usd"] = round(each[r]["rework_usd"], 4)
        each[r]["seconds"] = round(each[r]["seconds"], 1)
    arbiter = {k: round(v, 4) for k, v in arbiter.items()}
    left: dict[str, int] = {}
    failed: dict[str, int] = {}
    for c in mine:
        if c["status"] == "left":
            left[c["record"]["left"]] = left.get(c["record"]["left"], 0) + 1
        elif c["status"] == "failed":
            why = c["record"]["uncounted"] or "; ".join(c["record"]["failed"]) or "unknown"
            failed[why] = failed.get(why, 0) + 1
    versions: dict[str, str] = {}
    for c in mine:
        if c["version"]:
            versions.setdefault(c["version"], c["change"])
    earlier: dict[str, int] = {}
    for c in found["changes"]:
        if c["identity"] != IDENTITY:
            earlier[c["identity"] or "unknown"] = earlier.get(c["identity"] or "unknown", 0) + 1
    names = [c["change"] for c in counted]
    filed = [*found["fixed"], *factory.open_bugs(factory.main_checkout(root))]
    bugs = [
        b for b in filed
        if any(factory.names_change(n, str(b.get("introduced_by") or "")) for n in names)
    ]  # fmt: skip
    standing_ = standing(root, found)
    out = {
        "identity": IDENTITY, "counted": standing_["counted"], "changes": TRIAL_CHANGES,
        "spend": standing_["spend"], "limit": TRIAL_SPEND, "unsettled": standing_["unsettled"],
        "ended": standing_["ended"] if standing_["counted"] >= TRIAL_CHANGES
        or standing_["spend"] >= TRIAL_SPEND else None,
        "reviewers": each, "arbiter": arbiter, "left": left, "failed": failed,
        "versions": [{"version": v, "first": n} for v, n in versions.items()],
        "earlier": earlier, "dropped": sum(c["status"] == "dropped" for c in mine),
        "escapes": len(bugs), "blind": BLIND,
    }  # fmt: skip
    return out


def result(out: dict) -> dict:
    """The rule's result (R17), printed only: `keep both`, `keep code` or `keep code-review` once
    `TRIAL_CHANGES` count, each reviewer kept that alone found at least `TRIAL_KEEP_AT` important
    problems, else the cheaper by mean cost per counted change; `stopped short: no result` for a
    trial that ended on its spend; None while it runs. With a result, its two reminders."""
    if out["counted"] < TRIAL_CHANGES:
        if out["spend"] >= TRIAL_SPEND:
            return {"result": "stopped short: no result", "reminders": []}
        return {"result": None, "reminders": []}
    each = out["reviewers"]
    keep = [r for r in REVIEWED_BY if each[r]["alone"] >= TRIAL_KEEP_AT]
    if len(keep) == 2:
        said = "keep both"
    elif keep:
        said = f"keep {keep[0]}"
    else:
        mean = {r: each[r]["usd"] / out["counted"] for r in REVIEWED_BY}
        said = f"keep {min(REVIEWED_BY, key=lambda r: (mean[r], r))}"
    return {"result": said, "reminders": list(REMINDERS)}


def sample(root: Path) -> list[dict]:
    """Up to `TRIAL_SAMPLE` `code` findings of counted rounds, half kept and half dropped where
    there are enough (R18), drawn with a seed taken from the identity, so it is the same each
    time: each with an id (`S1`…), its change, the change's commit, the `HEAD` and the diff that
    rebuild round 1's code, its text and the round's other `code` findings; never who raised it
    or how it was marked."""
    found = records(root)
    counted = sorted((c for c in found["changes"] if c["identity"] == IDENTITY
                      and c["status"] == "counted"), key=lambda c: c["change"])  # fmt: skip
    work = factory.work_rel(root)
    kept, dropped = [], []
    for c in counted:
        for f in c["findings"]:
            others = [g["text"] for g in c["findings"] if g["id"] != f["id"]]
            entry = {"change": c["change"], "commit": c["commit"], "head": c["record"]["head"],
                     "diff": f"{work}/{c['change']}/{factory.run_records.TRIAL_DIFF.as_posix()}",
                     "text": f["text"], "others": others}  # fmt: skip
            (kept if f["mark"] == "important" else dropped).append(entry)
    rng = random.Random(int(IDENTITY, 16))
    half = TRIAL_SAMPLE // 2
    take_dropped = min(len(dropped), max(half, TRIAL_SAMPLE - len(kept)))
    take_kept = min(len(kept), TRIAL_SAMPLE - take_dropped)
    drawn = rng.sample(kept, take_kept) + rng.sample(dropped, take_dropped)
    rng.shuffle(drawn)
    return [{"id": f"S{i}", **e} for i, e in enumerate(drawn, 1)]


def report_text(out: dict, said: dict) -> str:
    """The report as text (R16), the result and its reminders after it (R17)."""
    lines = [
        f"The /code-review trial ({out['identity']}): {out['counted']} of {out['changes']} "
        f"counted, ${out['spend']:.2f} of ${out['limit']:g} spent, {out['unsettled']} in flight."
    ]
    for r, f in out["reviewers"].items():
        lines.append(
            f"{r}: {f['alone']} important alone, {f['both']} both found; {f['false']} false, "
            f"{f['minor']} minor, {f['spec']} against the spec; ${f['usd']:.2f} in "
            f"{f['seconds'] / 60:.1f} min; {f['sent']} sent to the builder, "
            f"${f['rework_usd']:.2f} of rework."
        )
    a = out["arbiter"]
    lines.append(f"arbiter: ${a['usd']:.2f} in {a['seconds'] / 60:.1f} min.")
    listed = lambda d: "; ".join(f"{k} ({n})" for k, n in d.items()) or "none"  # noqa: E731
    lines.append(f"Left out: {listed(out['left'])}. Failed: {listed(out['failed'])}.")
    seen = "; ".join(f"{v} from {v_['first']}" for v_ in out["versions"] for v in [v_["version"]])
    lines.append(f"claude versions: {seen or 'none'}.")
    lines.append(
        f"Earlier trials: {listed(out['earlier'])}. Dropped changes read: {out['dropped']}."
    )
    lines.append(f"Bugs filed against counted changes: {out['escapes']}, never part of the result.")
    lines.append(out["blind"])
    lines.append(f"Result: {said['result'] or 'none while the trial runs'}.")
    lines += said["reminders"]
    return "\n".join(lines)
