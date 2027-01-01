"""patch_round — the factory's patch round, apart from `factory.py` (456, 500).

A patch round is another build round at `stage: test`, or on a change a train put back, opened only
by the person's yes to the build skill's question: `start` offers it (`patch_offer()`, its question
`patch_question()` and preview `patch_preview()`), and `patch` (`cmd_patch()`) opens it by writing
its ask record, `build/patch-<k>.ask.md`, vouched before it is written: the answers the build
doesn't follow, the landing's kept lines, the direction (the person's words or a carried fix), the
worktree's tree as the round opens and the untracked paths outside the folder. It writes nothing
else, and is refused in an agent's session, under autopilot (`NO_PATCH_AUTOPILOT`), while a round
runs, and wherever `start` offers none.

The round's next step is `patch-verdicts`' (`patch_verdicts()`), one of `PATCH_STEPS`, read from
its records alone: the builder resumed on the round's ask (`_patch_task()`), the base branch's
round check on the round's own paths, a red gate back to the builder up to `PATCH_FIXES` times, a
review only when due (`patch_review_due()`: full depth on a sensitive path, or past the round's
line limit), one mend of a reply, and a `.done.md` or `.stop.md` record, which `--record` writes
and autopilot never does. `decision.md`, `spec.md` and the stage are never touched, and no
approver runs.

A done round is landed by the landing commit, never here: `patch_unamended()` names the done
rounds whose vouched `build/patch-<k>.amended` record `HEAD` doesn't hold as it stands (733), and
`patch_amended()` those whose record says they are in it, while `_amend_patch()`, which runs the
amend, and the reading of what it stages stay in `landing.py`, the factory's one place that
commits. Every constant, regex
and record path the round reads (`PATCH_FIXES`, `PATCH_STEPS`, `NO_PATCH_AUTOPILOT` …) and the
record readers (`patch_state()`, `patch_asks()` …) stay in `factory.py`, where the gate reads
them, but for a record's names (`PATCH_RECORDS` …), read in `run_records.py`, the one reader both
scripts load.

The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is the round's named entry or only code here calls it. `factory.py` loads this file by
path and binds `factory` here to a live view of its own names right after, so a test's stand-in on
`factory.patch_round.<name>` reaches every caller; `factory` is unbound while this file loads, so
nothing evaluated at load may read it.
"""

from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path

factory = None  # factory.py's own names, bound by factory.py right after it loads this file


def read_patch_words(folder: Path, ident: str) -> str | None:
    """The words of `ident` (`R3`) for a patch round: the person's `(person, patch)` line, or a
    carried fix's `(person, fix)` line (`landing.read_fix_words()`); None for neither."""
    path = folder / "decisions.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        m = factory.PATCH_WORDS_RE.match(line)
        if m and m.group(1) == ident:
            return m.group(2)
    return factory.landing.read_fix_words(folder, ident)


def _patch_diff(root: Path, base_tree: str) -> tuple[str | None, list[str] | None]:
    """The worktree's tree now (`worktree_tree()`) and the paths that differ from `base_tree`
    outside the change folders, or `(None, None)` when git can't say."""
    now = factory.worktree_tree(root)
    if now is None:
        return None, None
    names = factory._git_z(
        root, "diff-tree", "-r", "--name-only", "-z", "--no-renames", base_tree, now
    )
    if names is None:
        return now, None
    work = factory.work_rel(root) + "/"
    return now, sorted(p for p in names if not p.startswith(work))


def patch_build_id(root: Path, base_tree: str) -> str | None:
    """A patch round's build as its gate judges it (R12): a hash of its diff from `base_tree`
    outside the change folders, so its own records never make it a new build."""
    now = factory.worktree_tree(root)
    if now is None:
        return None
    raw = factory._git(
        root, "diff-tree", "-r", "--no-renames", base_tree, now, "--", ".",
        f":(exclude){factory.work_rel(root)}",
    )  # fmt: skip
    if raw is None:
        return None
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def patch_lines(root: Path, base_tree: str, now: str) -> int | None:
    """The lines a patch round added and removed outside the change folders (`--numstat`), or None
    when a binary file is among them, which counts as past any limit (R13), or git can't say."""
    out = factory._git(
        root, "diff-tree", "-r", "--numstat", "--no-renames", base_tree, now, "--", ".",
        f":(exclude){factory.work_rel(root)}",
    )  # fmt: skip
    if out is None:
        return None
    total = 0
    for line in out.splitlines():
        added, _, rest = line.partition("\t")
        removed = rest.partition("\t")[0]
        if not (added.isdigit() and removed.isdigit()):
            return None
        total += int(added) + int(removed)
    return total


def sensitive_hit(root: Path, paths: list[str]) -> list[str]:
    """The base branch's `[review] sensitive` patterns a patch round's `paths` match (R13)."""
    base = factory._base(root)
    return factory.risk_paths(paths, factory._sensitive(root, base)) if base else []


def patch_review_due(
    root: Path, cfg: dict, paths: list[str], lines: int | None, hit: list[str] | None = None
) -> tuple[bool, str]:
    """Whether a patch round's diff is reviewed (R13), and why: its `paths` match the base
    branch's `[review] sensitive` (`hit`, read when not given), or its `lines` (`patch_lines()`,
    None past any limit) exceed the base branch's `[patch] review_lines`, 0 meaning always. The
    change's own `factory.toml` is never read for it."""
    if hit is None:
        hit = sensitive_hit(root, paths)
    if hit:
        return True, f"it touches a sensitive path: {', '.join(hit)}"
    limit = cfg["patch"]["review_lines"]
    if limit == 0:
        return True, "the base branch's [patch] review_lines is 0: every patch round is reviewed"
    if lines is None:
        return True, "it changes a binary file, which counts as past [patch] review_lines"
    if lines > limit:
        return (
            True,
            f"it changes {lines} lines, past the base branch's [patch] review_lines {limit}",
        )
    return False, f"it changes {lines} lines and no sensitive path"


def raised_roles(ask: dict, ledger: list[dict]) -> list[str]:
    """The reviewer roles that raised what a patch round builds (651 R5), in `REVIEWERS` order:
    the role of each `KEPT:` line, and the raising role of each `ANSWER:` line, read from its
    ledger line's `source` (`<role> round <N>`). A builder's, an approver's, the person's words
    and a carried fix name no reviewer. Pure."""
    sources = {d["id"]: d["source"] for d in ledger}
    roles = {c["role"] for c in ask["kept"]}
    for ident in ask["answers"]:
        if m := factory.RAISED_SOURCE_RE.match(sources.get(ident, "")):
            roles.add(m.group(1))
    return [r for r in factory.run_records.REVIEWERS if r in roles]


def with_security(roles: list[str], panel: list[str], sensitive: bool) -> list[str]:
    """A due patch round's `roles` with `security` added when it touches a `[review] sensitive`
    path and the run's `panel` holds it (651 D1), in `REVIEWERS` order: code written after the
    landing's yes is never judged by the gate alone there. Pure."""
    if not sensitive or "security" not in panel:
        return roles
    return [r for r in factory.run_records.REVIEWERS if r in {*roles, "security"}]


def red_only(ask: dict) -> bool:
    """Whether a train opened the round for a red gate and it builds no kept line (651 R7)."""
    return ask["cause"] == "gate" and not ask["kept"]


def no_review_why(ask: dict, paths: list[str], sensitive: bool = False) -> str | None:
    """Why a patch round runs no reviewer whatever is due (651 R7), or None: its diff outside the
    change folders is empty (`NO_CODE_WHY`), or it answers a red alone (`red_only()`) and touches
    no `[review] sensitive` path (`RED_ONLY_WHY`), which on one is read by security (D1)."""
    if not paths:
        return factory.NO_CODE_WHY
    if red_only(ask) and not sensitive:
        return factory.RED_ONLY_WHY
    return None


def patch_mended(folder: Path, k: int) -> set[str]:
    """The roles mended once in patch round `k`, from `runs/mended`'s `<role> patch-<k>` lines,
    which `mended()` and `reasked()` skip."""
    path = folder / factory.run_records.MENDED
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return {role for role, _, rnd in (ln.partition(" ") for ln in lines) if rnd == f"patch-{k}"}


def unbuilt_in_report(folder: Path, k: int, ask: dict) -> list[str]:
    """Each answer patch round `k`'s ask names (`ANSWER:`) that `build/patch-<k>.md` holds no
    unfenced `- BUILT: D<n>` line for (660 R5), in the ask's order."""
    path = factory.patch_path(folder, k, "report")
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        text = ""
    built = {
        m.group(1)
        for line in factory.run_records.unfenced_lines(text)
        if (m := factory.run_records.BUILT_RE.match(line))
    }
    return [d for d in ask["answers"] if d not in built]


def patch_fixes(folder: Path, k: int) -> int:
    """How many times patch round `k`'s builder was sent its red gate (`build/patch-<k>.fixes`)."""
    path = factory.patch_path(folder, k, "fixes")
    return len(path.read_text(encoding="utf-8").split()) if path.is_file() else 0


def patch_reviews(folder: Path, k: int, roles: list[str]) -> dict[str, dict]:
    """Patch round `k`'s replies by role, each `{verdict, changes}` as `opening()` reads it, its
    verdict None when it reads none."""
    found = {}
    for role in roles:
        path = factory.patch_path(folder, k, "reviews") / f"{role}.md"
        if not path.is_file():
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        hit = factory.run_records.opening(lines, factory.run_records.VERDICT_RE)
        changes = (
            [c.group(1) for c in map(factory.run_records.CHANGE_RE.match, lines[hit[0] + 1 :]) if c]
            if hit
            else []
        )
        found[role] = {"verdict": hit[1].group(1) if hit else None, "changes": changes}
    return found


def patch_kept(root: Path, folder: Path, asks: dict[int, dict]) -> list[str]:
    """The kept lines a patch round is offered (R9), `<round>: <role>: <change>`: the newest
    landing round's kept lines (`landing.kept_at_landing()`), then the changes each stopped patch
    round's review asked for, newest first, each until a done round's ask names that round (519
    R4): a round that stopped, or still runs, may not have built them, so they are offered again;
    and so, the same way, each done train round's own `KEPT:` lines (581 R8)."""
    done = factory.done_patches(root, folder)
    named = {kept["round"] for k, ask in asks.items() if k in done for kept in ask["kept"]}
    out = []
    seen = factory.landing.kept_at_landing(folder)
    if seen and f"land-{seen['round']}" not in named:
        out += [f"land-{seen['round']}: {line}" for line in seen["lines"]]
    for k in sorted(asks, reverse=True):
        if f"patch-{k}" in named:
            continue
        if (found := done_record(root, folder, k)) and found["kept"]:
            # A train round done with lines its arbiter kept (581 R8), put back before a later
            # round built them.
            out += [f"patch-{k}: {line}" for line in found["kept"]]
            continue
        if not factory.vouched(root, folder, factory.patch_path(folder, k, "stop")):
            continue
        reviews = patch_reviews(folder, k, list(factory.run_records.REVIEWERS))
        out += [f"patch-{k}: {role}: {c}" for role, r in reviews.items() for c in r["changes"]]
    return out


def _unlanded_shipped(root: Path, folder: Path) -> bool:
    """Whether a change at `stage: shipped` is one a train put back: no `Close` commit for it on
    the base branch, and its landing commit (`landing._landing_commit()`) in its worktree."""
    base = factory._base(root)
    if base is None:
        return False
    closed = factory._git(root, "log", f"refs/heads/{base}", "--first-parent", "--format=%s",
                  f"--grep=^Close {folder.name}$")  # fmt: skip
    return not closed and factory.train._landing_commit(root, folder.name) is not None


def patch_offer(root: Path, folder: Path, stage: str | None) -> tuple[dict | None, str | None]:
    """The patch round `start --for build` offers (R9), or None and why not, writing nothing:
    `{round, answers, kept, carried, words_required, review, running}`, `review`'s `roles` those
    that raised what it offers (`raised_roles()`, 651 R8) and its `security` whether a sensitive
    path adds that reviewer (`with_security()`, D1). At `stage: test` for a READY
    always; for an ESCALATE only with answers the build doesn't follow, nothing open (no pending
    or assumed line, no current look) and no `## Reconsider the approach` but one whose line the
    person answered `RECONSIDER_KEEP` (465 R9), else None (a restart);
    at `stage: shipped` for a change a train put back (`_unlanded_shipped()`). `words_required`
    when there is nothing to build: no answer, no kept line and no carried fix. A round already
    running is offered again to resume, `running` true."""
    if stage not in factory.run_records.STAGE_LIFECYCLE["patches"]:
        return None, None
    if stage == "shipped":
        if not _unlanded_shipped(root, folder):
            return None, f"{folder.name} is shipped and landed: there is nothing to patch"
    else:
        decision, problem = factory.read_decision(folder)
        if problem or decision not in ("READY", "ESCALATE"):
            return None, None  # `restart_state()` says why
        if decision == "ESCALATE":
            ledger = factory.read_ledger(folder)
            opened = [
                d for d in ledger if d["open"] and d["kind"] in ("blocking", "default", "look")
            ]
            text = (folder / "decision.md").read_text(encoding="utf-8")
            # The approach reconsidered stands in the way only until its line says to keep the
            # build (465 R9): any other answer is a restart.
            kept = any(
                factory.is_reconsider(d["source"], d["kind"], d["text"])
                and d["current"] and d["decided"]
                and d["answer"] == factory.run_records.RECONSIDER_KEEP
                for d in ledger
            )  # fmt: skip
            reconsider = factory.run_records.reconsider_section(text) is not None and not kept
            if opened or reconsider or not factory.unbuilt_answers(root, folder):
                return None, None
    asks = factory.patch_asks(root, folder)
    state = factory.patch_state(root, folder)
    running = bool(state and state["state"] == "running")
    ledger = {d["id"]: d for d in factory.read_ledger(folder)}
    answers = [
        {**u, "answer": ledger[u["id"]]["answer"]} for u in factory.unbuilt_answers(root, folder)
    ]
    carried = factory.landing.carried_fix(root, folder)
    if carried:
        done = factory.done_patches(root, folder)
        if any(carried["ask"] in asks[k]["directions"] for k in done if k in asks):
            carried = None
    kept = patch_kept(root, folder, asks)
    base = factory._base(root)
    sensitive = bool(
        base
        and factory.risk_paths(factory._changed_paths(root, base), factory._sensitive(root, base))
    )
    rnd = state["round"] if running else max(factory.patch_rounds(folder), default=0) + 1
    offered = {"answers": [u["id"] for u in answers],
               "kept": [{"role": line.split(": ")[1]} for line in kept]}  # fmt: skip
    roles = raised_roles(offered, list(ledger.values()))
    panel = factory.load_config(root)[0]["reviewers"]
    out = {
        "round": rnd, "answers": answers, "kept": kept, "carried": carried,
        "words_required": not (answers or kept or carried), "running": running,
        "review": {"sensitive": sensitive, "lines": factory._patch_cfg(root)[0]["review_lines"],
                   "roles": roles,
                   "security": bool(roles) and with_security(roles, panel, sensitive) != roles},
    }  # fmt: skip
    return out, None


def reviewed_by(patch: dict) -> str:
    """Who reviews a patch round `patch_offer()` offers (651 R8): the roles that raised what it
    builds, and security where it touches a sensitive path (D1), or the run's full panel when
    none did."""
    roles = patch["review"].get("roles") or []
    if roles:
        more = ", and security on its sensitive path" if patch["review"].get("security") else ""
        return f"by {factory._listed(roles)}, which raised what it builds{more}"
    return "by the run's full panel, since no reviewer raised what it builds"


def patch_question(name: str, patch: dict, check: str | None) -> str:
    """The build skill's question for a patch round (R9), worded by the script."""
    if patch["running"]:
        return (f"Go on with patch round {patch['round']} on {name}, where its steps stopped? "
                "(yes / no)")  # fmt: skip
    builds = factory.patch_builds(patch)
    gate = f"the base branch's round check ({check})" if check else "no gate"
    when = (
        ""
        if patch["review"]["sensitive"] or patch["review"]["lines"] == 0
        else f" only past {patch['review']['lines']} lines or on a sensitive path"
    )
    review = f"reviewed {reviewed_by(patch)}{when} (none if it changes no code)"
    answers = "(yes, <words> / no)" if patch["words_required"] else "(yes / yes, <words> / no)"
    return (
        f"Patch {name} in patch round {patch['round']}: the builder, resumed, builds {builds}, "
        f"{gate} gates it (up to {factory.PATCH_FIXES} fixes), {review}, the decision and the "
        f"stage stand, all left uncommitted? {answers}"
    )


def patch_preview(name: str, patch: dict, check: str | None) -> str:
    """What a patch round's yes approves, for the question's preview."""
    lines = [f"Patch round {patch['round']} on {name}", ""]
    if patch["running"]:
        lines += ["Resumes the round where its steps stopped.", ""]
    lines.append("Answers the build doesn't follow:")
    lines += [f"  {u['id']} ({u['source']}): {u['question']} → {u['answer']}"
              for u in patch["answers"]] or ["  none"]  # fmt: skip
    lines.append("Kept changes:")
    lines += [f"  {k}" for k in patch["kept"]] or ["  none"]
    carried = patch["carried"]
    lines.append(f"Carried fix: {carried['ask']}: {carried['words']}" if carried else
                 "Carried fix: none")  # fmt: skip
    if patch["words_required"]:
        lines.append("Nothing to build: the yes needs your words, `yes, <words>`.")
    lines += [
        "",
        f"Gate: {check or 'none'}, on the round's own paths, up to {factory.PATCH_FIXES} fixes",
        f"Review: {reviewed_by(patch)}, on a sensitive path or past "
        f"{patch['review']['lines']} lines (0: always); none when it changes no code",
        "Writes: code by the builder; build/patch-<k>.ask.md, .md, .gate.md, .fixes, "
        ".done.md or .stop.md, .snapshot; reviews/patch-<k>/ when reviewed",
        "Never: decision.md, spec.md, the stage, an approver",
    ]
    return "\n".join(lines)


def broken_name_refusal(paths: list[str]) -> str | None:
    """Why an ask record can't list `paths`, the untracked files it would name (764): the first
    whose name holds a character `str.splitlines()` breaks on, which is how the record is read
    back, shown with each such character escaped, and the way on; None when none does."""

    def breaks(c: str) -> bool:
        return len(f"{c}.".splitlines()) > 1

    for path in paths:
        if any(map(breaks, path)):
            shown = "".join(
                c.encode("unicode_escape").decode("ascii") if breaks(c) else c for c in path
            )
            return (f"the untracked file `{shown}` has a line break in its name, which the "
                    "round's record can't hold: rename it, remove it or ignore it, then run this "
                    "again; nothing was written")  # fmt: skip
    return None


def cmd_patch(root: Path, ident: str, words: str | None) -> int:
    """Open a patch round, once the person said yes (R10): `build/patch-<k>.ask.md`, vouched before
    it is written, naming each answer the build doesn't follow (`ANSWER:`), each kept line
    (`KEPT:`), the direction (`DIRECTION:`, the person's words `words` or a carried fix), the
    worktree's tree as the round opens (`BASE-TREE:`, `worktree_tree()`) and each untracked path
    outside the folder (`UNTRACKED:`). Writes nothing else. On a change a train put back, what it
    prints names under `unmade` each edit no done round owns, and under `unmade_said` the words
    the landing refuses them in (`_unmade_named()`, 780, 789 R4), and refuses nothing for it.
    Refused, writing nothing, in an agent's session, for an untracked name the record can't hold
    (`broken_name_refusal()`, 764), under autopilot, while a round runs, and wherever `start`
    offers none."""
    if os.environ.get(factory.AGENT_SESSION_ENV):
        why = f"a patch round is the person's, never an agent's: {factory.AGENT_SESSION_ENV} is set"
        return factory.emit({"refusals": [why]}, 1)
    if factory.autopilot_running(root):
        return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    if why := factory.train_refusal(root, folder):
        return factory.emit({"refusals": [why]}, 1)
    meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    patch, why = patch_offer(root, folder, meta.get("stage") or None)
    if patch is None:
        return factory.emit(
            {"refusals": [why or f"start offers no patch round on {folder.name}"]}, 1
        )
    if patch["running"]:
        why = f"patch round {patch['round']} is running: go on with patch-verdicts"
        return factory.emit({"refusals": [why]}, 1)
    if words and read_patch_words(folder, words) is None:
        why = f"{words} isn't a `- [x] {words} (person, patch): …` line in decisions.md"
        return factory.emit({"refusals": [why]}, 1)
    if patch["words_required"] and not words:
        why = "there is nothing to build: the round needs the person's words (--words R<n>)"
        return factory.emit({"refusals": [why]}, 1)
    tree = factory.worktree_tree(root)
    if tree is None:
        return factory.emit({"refusals": ["git couldn't write the worktree's tree"]}, 1)
    untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
    work = factory.work_rel(root) + "/"
    untracked = sorted(p for p in untracked if not p.startswith(work))
    if why := broken_name_refusal(untracked):
        return factory.emit({"refusals": [why]}, 1)
    directions = [d for d in (words, (patch["carried"] or {}).get("ask")) if d]
    lines = [f"ANSWER: {u['id']}" for u in patch["answers"]]
    lines += [f"KEPT: {k}" for k in patch["kept"]]
    lines += [f"DIRECTION: {d}" for d in dict.fromkeys(directions)]
    lines.append(f"BASE-TREE: {tree}")
    lines += [f"UNTRACKED: {p}" for p in untracked]
    text = "\n".join(lines) + "\n"
    path = factory.patch_path(folder, patch["round"], "ask")
    try:
        factory._vouch(root, folder, path, text)
    except OSError as e:
        return factory.emit(
            {"refusals": [f"couldn't vouch for the ask record, so wrote nothing: {e}"]}, 1
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    out = {"change": folder.name, "round": patch["round"], "to": path.relative_to(root).as_posix()}
    out.update(answers=[u["id"] for u in patch["answers"]], kept=patch["kept"],
               directions=list(dict.fromkeys(directions)))  # fmt: skip
    out.update(_unmade_named(root, folder))
    return factory.emit(out)


def _unmade_named(root: Path, folder: Path) -> dict:
    """What a round's opening names of the edits no done round owns, on a change a train put back
    (780, 789 R4): `unmade`, each path (`round_edits.unmade_edits()`), and `unmade_said`, the
    landing's words for them (`landing.unmade_said()`), a path a round changed that changed after
    it ended named with that round and its end tree, to be put back, never removed; both from one
    reading of the rounds' owners. Empty with none."""
    owners = factory.round_edits.put_back_owners(root, folder)
    if not (unmade := factory.round_edits.unmade_edits(root, folder, owners)):
        return {}
    said = factory.landing.unmade_said(root, folder, unmade, " before the landing", owners)
    return {"unmade": unmade, "unmade_said": said}


def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:
    """A patch round's next step (R14), one of `PATCH_STEPS`, from its records alone: `build` with
    no report; `mend` once (`patch_mended()`) for a report whose evidence fails, or that names no
    unfenced `- BUILT:` line for an answer the round was given (`unbuilt_in_report()`, 660 R5), or
    a reviewer's reply with no verdict or failing evidence; `gate` while no attempt judges the
    build as it stands; `fix` after a red attempt, at most `PATCH_FIXES` times; `review` while a
    due review (`patch_review_due()`) lacks a reviewer: the roles that raised what the round builds
    (`raised_roles()`), or the run's full panel when none did (651 R5), security added on a
    sensitive path (`with_security()`, D1), and none on a round with no code to read
    (`no_review_why()`, R7), each reply counted only for the build it read (`_reply_current()`,
    733); `done` once the report reads,
    the gate's newest attempt is a vouched PASS on this build and every due reviewer passed; else
    `stop`, with `why`: an ask record that won't read (`factory.unread_ask()`, 764), an agent's
    edit of `decisions.md` or `spec.md` (`edit_problems()`), an unvouched record, a reply still
    unread after its mend, a third red gate, or a review that asked for changes, which the next
    round is offered as kept. A round a landing train opened (`train`, 581) reads by
    `_train_verdicts()` once its report reads. A round already ended reads as its
    record. Writes nothing."""
    out: dict = {"change": folder.name, "round": None, "next": None, "why": None,
                 "problems": [], "missing": [], "mend": [], "review": None,
                 "recorded": False, "train": False, "kept": [], "gate": None}  # fmt: skip
    state = factory.patch_state(root, folder)
    if state is None:
        num = folder.name.split("-")[0]
        return {**out, "next": "stop", "why": f"no patch round is open: /sdlc-factory:build {num}"}
    k = out["round"] = state["round"]
    if state["state"] != "running":
        nxt = "done" if state["state"] == "done" else "stop"
        opened = (factory.patch_asks(root, folder).get(k) or {}).get("opened")
        return {**out, "next": nxt, "why": state["why"], "recorded": True,
                "train": opened is not None}  # fmt: skip

    def stop(why: str, problems: list[str] = ()) -> dict:
        return {**out, "next": "stop", "why": why, "problems": list(problems) or [why]}

    ask = factory.patch_asks(root, folder).get(k)
    if ask is None:
        return stop(factory.unread_ask(folder, k))
    if edits := factory.edit_problems(root, folder):
        return stop(edits[0], edits)
    report = factory.patch_path(folder, k, "report")
    if not report.is_file():
        return {**out, "next": "build"}
    mended_ = patch_mended(folder, k)
    if problems := factory.evidence.evidence_problems(root, folder, report, "builder"):
        if "builder" in mended_:
            return stop(f"the builder's report still fails its evidence after its mend: "
                        f"{problems[0]}", problems)  # fmt: skip
        return {**out, "next": "mend", "mend": ["builder"], "problems": problems}
    if unbuilt := unbuilt_in_report(folder, k, ask):
        ids = ", ".join(unbuilt)
        where = report.relative_to(folder).as_posix()
        problem = f"{where}: {factory.NO_BUILT} {ids}, answers patch round {k} was given"
        if "builder" in mended_:
            return stop(f"the builder's report still names no - BUILT: line for {ids} after its "
                        "mend", [problem])  # fmt: skip
        return {**out, "next": "mend", "mend": ["builder"], "problems": [problem]}
    gate = factory.patch_path(folder, k, "gate")
    if gate.is_file() and not factory.vouched(root, folder, gate):
        return stop(f"{gate.relative_to(folder).as_posix()} isn't a record the script wrote")
    attempts = (factory.read_gate_file(gate) or {"attempts": []})["attempts"]
    built = patch_build_id(root, ask["base"])
    if ask["opened"] is not None:
        out["train"] = True
        return _train_verdicts(root, folder, cfg, out, ask, attempts, built, mended_, stop)
    last = attempts[-1] if attempts else None
    if last is None:
        return {**out, "next": "gate"}
    if last["verdict"] != "PASS":
        # The gate's own record bounds the round before the fixes file, which nothing vouches for.
        if len(attempts) > factory.PATCH_FIXES:
            return stop(f"the gate was red {len(attempts)} times")
        if patch_fixes(folder, k) >= len(attempts):
            return {**out, "next": "gate"}
        return {**out, "next": "fix"}
    if last["build"] != built:
        return {**out, "next": "gate"}
    now, paths = _patch_diff(root, ask["base"])
    if paths is None:
        return stop("git couldn't read the patch round's diff")
    hit = sensitive_hit(root, paths)
    if none := no_review_why(ask, paths, bool(hit)):
        out["review"] = {"due": False, "why": none, "roles": []}
        return {**out, "next": "done"}
    due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now), hit)
    raised = raised_roles(ask, factory.read_ledger(folder)) or list(cfg["reviewers"])
    roles = with_security(raised, cfg["reviewers"], bool(hit)) if due else []
    out["review"] = {"due": due, "why": why, "roles": roles}
    if due:
        where = factory.patch_path(folder, k, "reviews")
        # A reply counts only for the build it read, as in a train's round (733).
        missing = [r for r in roles if not _reply_current(root, folder, where, r, built)]
        if missing:
            return {**out, "next": "review", "missing": missing}
        unread, problems = [], []
        for role in roles:
            reply = where / f"{role}.md"
            said = []
            if factory.verdict_unread(reply):
                said = [f"{reply.relative_to(folder).as_posix()}: no verdict reads"]
            elif role in factory.evidence.RUNS_THE_CHANGE:
                said = factory.evidence.evidence_problems(root, folder, reply, role)
            if said:
                unread.append(role)
                problems += said
        if again := [r for r in unread if r in mended_]:
            return stop(f"the {', '.join(again)} reply still won't read after its mend", problems)
        if unread:
            return {**out, "next": "mend", "mend": unread, "problems": problems}
        reviews = patch_reviews(folder, k, roles)
        asked = sum(len(r["changes"]) for r in reviews.values() if r["verdict"] == "CHANGES")
        if asked:
            num = folder.name.split("-")[0]
            return stop(f"the review asked for {asked} change(s): /sdlc-factory:build {num} "
                        "offers them in the next patch round")  # fmt: skip
    return {**out, "next": "done"}


def _train_verdicts(
    root: Path, folder: Path, cfg: dict, out: dict, ask: dict, attempts: list[dict],
    built: str | None, mended_: set[str], stop,
) -> dict:  # fmt: skip
    """`patch_verdicts()` for a round a landing train opened (581 R6–R8, R12, R13), once its
    builder's report reads: its reviewers (`train_round_reviewers()`), security added on a
    sensitive path (`with_security()`, 651 D1), security alone on a red alone there, none on a
    round with no code to read or on a red alone elsewhere (`no_review_why()`, R7), each reply
    counted
    only for the build it read (`reviews/patch-<k>/<role>.build`); `fix` after a red attempt, at
    most `PATCH_FIXES` times; `check` while the gate hasn't passed on the build as it stands or a
    reviewer's reply for it is missing, both started together; one mend of a reply that won't
    read; `arbitrate` when a review asks for changes, and one mend of its `verified.md` when that
    won't read (614 R12); then `done`, its arbiter's kept lines in `kept`, or `stop` on a reply
    still unread after its mend, a finding kept again or a patch undone (`loop_stop()`) or on
    terms the landing didn't show (`terms_stop()`). The upper round of a pair (its ask
    `PAIRED-BELOW`, 614 R6) never names a gate or a fix: it is gated at the tip."""
    k = out["round"]
    now, paths = _patch_diff(root, ask["base"])
    if paths is None or built is None:
        return stop("git couldn't read the patch round's diff")
    hit = sensitive_hit(root, paths)
    if none := no_review_why(ask, paths, bool(hit)):
        due, why, roles = False, none, []
    elif red_only(ask):
        due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now), hit)
        roles = with_security([], cfg["reviewers"], True)
    else:
        due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now), hit)
        base = factory._base(root)
        docs = factory.reviewed_docs(root, base) if base else []
        joins = factory.docs_review(docs, [], paths, root)
        raised = train_round_reviewers(raised_roles(ask, factory.read_ledger(folder)), joins)
        roles = with_security(raised, cfg["reviewers"], bool(hit))
    where = factory.patch_path(folder, k, "reviews")
    missing = [r for r in roles if not _reply_current(root, folder, where, r, built)]
    out.update(review={"due": due, "why": why, "roles": roles}, missing=missing)
    last = attempts[-1] if attempts else None
    # The upper round of a pair is gated at the tip, never by a round gate of its own (614 R6).
    tip = ask["paired_below"] is not None
    if not tip and last and last["verdict"] != "PASS":
        if len(attempts) > factory.PATCH_FIXES:
            return stop(f"the gate was red {len(attempts)} times")
        if patch_fixes(folder, k) < len(attempts):
            return {**out, "next": "fix"}
    gate_due = not tip and (last is None or last["verdict"] != "PASS" or last["build"] != built)
    if gate_due or missing:
        return {**out, "next": "check", "gate": gate_due}
    unread, problems = [], []
    for role in roles:
        reply = where / f"{role}.md"
        said = []
        if factory.verdict_unread(reply):
            said = [f"{reply.relative_to(folder).as_posix()}: no verdict reads"]
        elif role in factory.evidence.RUNS_THE_CHANGE:
            said = factory.evidence.evidence_problems(root, folder, reply, role)
        if said:
            unread.append(role)
            problems += said
    if again := [r for r in unread if r in mended_]:
        return stop(f"the {', '.join(again)} reply still won't read after its mend", problems)
    if unread:
        return {**out, "next": "mend", "mend": unread, "problems": problems}
    reviews = patch_reviews(folder, k, roles)
    kept: list[dict] = []
    if any(r["verdict"] == "CHANGES" and r["changes"] for r in reviews.values()):
        rel = f"reviews/patch-{k}/{factory.run_records.VERIFIED}"
        # Only the arbiter's reply as the script wrote it, for this build, is weighed (581 R8).
        if not _reply_current(root, folder, where, Path(factory.run_records.VERIFIED).stem, built):
            return {**out, "next": "arbitrate"}
        verified, wrong = factory.read_verified(
            where / factory.run_records.VERIFIED, k, reviews, rel
        )
        if verified is None:
            return {**out, "next": "arbitrate"}
        if wrong and "arbiter" not in mended_:
            # Asked for once more, as a landing round's `mend` asks it (614 R12).
            return {**out, "next": "mend", "mend": ["arbiter"], "problems": wrong}
        if wrong:
            return stop(f"{rel} doesn't read after its mend: {wrong[0]}", wrong)
        kept = verified["kept"]
    out["kept"] = [f"{c['role']}: {c['change']}" for c in kept]
    if why := loop_stop(root, folder, k, ask, out["kept"], now):
        return stop(why)
    if why := terms_stop(root, folder, k, ask):
        return stop(why)
    return {**out, "next": "done"}


def _reply_current(root: Path, folder: Path, where: Path, name: str, built: str) -> bool:
    """Whether a patch round's reply `<name>.md` (a reviewer's, or the arbiter's `verified`) is
    the one the script wrote for the build as it stands (581 R6): its vouched `<name>.build` names
    `built` and the reply's own hash as `cmd_agent` wrote it, so a reply the round's builder
    rewrote after it counts for nothing and is asked for again."""
    reply, mark = where / f"{name}.md", where / f"{name}.build"
    if not factory.vouched(root, folder, mark):
        return False
    try:
        said = reply.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    lines = mark.read_text(encoding="utf-8").splitlines()
    return lines == [built, factory._record_digest(said)]


def review_build(root: Path, folder: Path) -> tuple[int, str] | None:
    """The running patch round and the build its reviewer reads as its session starts (581 R6),
    `patch_build_id()`, a person's round as a train's (733); None with none running."""
    state = factory.patch_state(root, folder)
    if not state or state["state"] != "running":
        return None
    ask = factory.patch_asks(root, folder).get(state["round"])
    if not ask:
        return None
    built = patch_build_id(root, ask["base"])
    return (state["round"], built) if built else None


def record_review_build(root: Path, folder: Path, reply: Path, read: tuple[int, str]) -> str | None:
    """A patch round's `reply` (a reviewer's `<role>.md`, a mend of it, or a train round's arbiter's
    `verified.md`), just written by `cmd_agent`: the build its session read as it started
    (`review_build()`, 581 R6) and the reply's hash as written, in `<name>.build` beside it,
    vouched before it is written, so the reply counts only for that build and only as the script
    wrote it (`_reply_current()`). Why it couldn't, or None."""
    _, built = read
    path = reply.with_suffix(".build")
    try:
        said = reply.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        return f"couldn't read {reply.relative_to(folder).as_posix()}: {e}"
    text = f"{built}\n{factory._record_digest(said)}\n"
    try:
        factory._vouch(root, folder, path, text)
    except OSError as e:
        return f"couldn't vouch for {path.relative_to(folder).as_posix()}: {e}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return None


def train_round_reviewers(raised: list[str], docs_joins: bool) -> list[str]:
    """The reviewers of a round a landing train opened (581 R7, 651 R6), in `REVIEWERS` order:
    the roles that raised the kept lines it builds (`raised_roles()`), and `docs` where the docs
    reviewer joins on its paths (`docs_joins`, `docs_review()` with no rounds behind). Never the
    full panel because a review is due, nor a role for its paths or its red alone, but for
    security on a sensitive path, which its caller adds (`with_security()`, D1). Pure."""
    roles = {*raised, *(["docs"] if docs_joins else [])}
    return [r for r in factory.run_records.REVIEWERS if r in roles]


def train_rounds(root: Path, folder: Path, began: str | None) -> dict[int, dict]:
    """The patch rounds the landing train begun at `began` opened on change `folder` (581 R11),
    their ask records by round, oldest first: counted across the train's moves of the base."""
    if not began:
        return {}
    asks = factory.patch_asks(root, folder)
    return {k: asks[k] for k in sorted(asks) if asks[k]["opened"] == began}


def done_record(root: Path, folder: Path, k: int) -> dict | None:
    """A done round's record (581 R8, R12): `{kept, tree, tip}`, its `KEPT:` lines as `<role>:
    <change>` each, its `DONE-TREE:` and whether it was gated at the tip alone (`GATE: tip`, 614
    R6), or None when round `k` isn't done."""
    path = factory.patch_path(folder, k, "done")
    if not factory.vouched(root, folder, path):
        return None
    out: dict = {"kept": [], "tree": None, "tip": False}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip() == factory.run_records.PATCH_GATE_TIP:
            out["tip"] = True
        elif m := factory.run_records.PATCH_KEPT_RE.match(line):
            out["kept"].append(f"{m.group(2)}: {m.group(3)}")
        elif m := factory.PATCH_DONE_TREE_RE.match(line):
            out["tree"] = m.group(1)
    return out


def same_line(text: str) -> str:
    """A kept line as two are compared (581 R12 (b)): its whitespace collapsed, its case folded."""
    return " ".join(text.split()).casefold()


def kept_before(
    root: Path, folder: Path, rounds: dict[int, dict], skip: frozenset[int] = frozenset()
) -> set[str]:
    """Every line kept earlier in the train for change `folder` (581 R12 (b)), `same_line()`'d:
    each round's ask's `KEPT:` lines (the landing round's and a train round's that it builds) and
    each done round's own `KEPT:` lines but those of the rounds in `skip`, each `<role>:
    <change>`."""
    seen = {same_line(f"{c['role']}: {c['change']}") for a in rounds.values() for c in a["kept"]}
    for k in rounds:
        if k not in skip and (done := done_record(root, folder, k)):
            seen |= {same_line(line) for line in done["kept"]}
    return seen


def fixed_lines(text: str) -> list[str]:
    """The failures a builder's report names as fixed (581 R12 (a)), each `- FIXED:` line outside
    a fence, indented or not, its text, each `;`-joined part of it and each name in backticks in
    it (a name inside a sentence, as builders write their tagged lines), backticks and outer space
    stripped, each at least 4 characters."""
    out: list[str] = []
    for line in factory.run_records.unfenced_lines(text):
        if not (m := factory.FIXED_RE.match(line)):
            continue
        line_said = m.group(1)
        for part in (line_said, *line_said.split(";"), *re.findall(r"`([^`]+)`", line_said)):
            said = part.strip().strip("`").strip()
            if len(said) >= 4 and said not in out:
                out.append(said)
    return out


def round_lines(root: Path, base: str, now: str) -> dict[str, tuple[set, set]] | None:
    """The lines a patch round added and removed (581 R12 (c)), by file, from `base` to `now`
    outside the change folders, each stripped, only those holding a letter or a digit; None when
    git can't say."""
    out = factory._git(
        root, "diff-tree", "-r", "-p", "-U0", "--no-renames", "--no-color", base, now, "--", ".",
        f":(exclude){factory.work_rel(root)}",
    )  # fmt: skip
    if out is None:
        return None
    files: dict[str, tuple[set, set]] = {}
    old = path = None
    head = False
    for line in out.splitlines():
        if line.startswith("diff --git "):
            head, old, path = True, None, None
        elif head and line.startswith("--- "):
            old = line[6:] if line.startswith("--- a/") else None
        elif head and line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else old
        elif line.startswith("@@"):
            head = False
        elif not head and path and line[:1] in "+-" and re.search(r"[A-Za-z0-9]", line[1:]):
            added, removed = files.setdefault(path, (set(), set()))
            (added if line[0] == "+" else removed).add(line[1:].strip())
    return files


def loop_stop(
    root: Path, folder: Path, k: int, ask: dict, kept: list[str], now: str | None
) -> str | None:
    """Why a train round ends `stop` on a loop its records show (581 R12 (b), (c)), or None: its
    arbiter keeps a line kept earlier in this train; or it removes a line an earlier done round of
    this train added, or adds back one it removed, in the same file."""
    rounds = train_rounds(root, folder, ask["opened"])
    earlier = {j: a for j, a in rounds.items() if j != k}
    seen = kept_before(root, folder, earlier) | {
        same_line(f"{c['role']}: {c['change']}") for c in ask["kept"]
    }
    if again := [line for line in kept if same_line(line) in seen]:
        return f"loop: a finding kept again: {again[0]}"
    mine = round_lines(root, ask["base"], now) if now else None
    for j in earlier:
        done = done_record(root, folder, j)
        if not mine or not done or not done["tree"]:
            continue
        theirs = round_lines(root, earlier[j]["base"], done["tree"])
        if not theirs:
            continue
        for path, (added, removed) in mine.items():
            was_added, was_removed = theirs.get(path, (set(), set()))
            if hit := sorted(removed & was_added) or sorted(added & was_removed):
                return f"loop: patch round {k} undoes patch round {j} in {path}: {hit[0]}"
    return None


def terms_reading(root: Path, folder: Path) -> tuple[dict[str, set[str]] | None, str | None]:
    """The terms the landing showed (581 R13), by kind, from `sdlc.py preflight` on the change's
    worktree as it stands, its only host command the base branch's offline cases `scope`: its
    sensitive and irreversible paths, the close keys its own config sets (`close_keys_set()`),
    its skills' cases in scope, and its ledger's open or assumed lines. Or why it can't."""
    pre, said = factory.landing._preflight(folder, root)
    if pre is None:
        return None, f"preflight couldn't be read: {said.strip()[-300:]}"
    risk = pre.get("risk") or {}
    keys, unparsed = factory.landing.close_keys_set(root)
    cases = pre.get("cases") or {}
    ledger = factory.read_ledger(folder)
    return {
        "sensitive": set(risk.get("sensitive") or []),
        "irreversible": set(risk.get("irreversible") or []),
        "close": {k["key"] for k in keys} | ({f"unparsed at {unparsed}"} if unparsed else set()),
        "cases": set(cases.get("scope") or []) | ({"unread"} if cases.get("unread") else set()),
        "decision": {d["id"] for d in ledger if d["open"] and d["kind"] != "finding"},
    }, None


def terms_stop(root: Path, folder: Path, k: int, ask: dict) -> str | None:
    """Why train round `k` can't end `done` on the terms its landing showed (581 R13), `terms:`
    and what changed as `land_signals()` words it, or None: a path, key, case or open ledger line
    there now that its ask's `TERMS:` lines didn't hold, or a `- DECISION:` line in its report."""
    report = factory.patch_path(folder, k, "report").read_text(encoding="utf-8", errors="replace")
    raised = [m.group(3) for line in factory.run_records.unfenced_lines(report)
              if (m := factory.run_records.RAISED_RE.match(line))]  # fmt: skip
    now, why = terms_reading(root, folder)
    if now is None:
        return f"terms: {why}"
    said = [
        factory.TERMS_SAID[kind].format(", ".join(sorted(new)))
        for kind in factory.TERMS_SAID
        if (new := now[kind] - ask["terms"].get(kind, set()))
    ]
    said += [f"the builder raised a decision: {q}" for q in raised]
    return f"terms: {'; '.join(said)}" if said else None


def open_train_round(
    root: Path, folder: Path, began: str, need: dict, check_only: bool = False
) -> tuple[dict | None, str]:
    """Open the patch round the train's reading names on change `folder` (581 R4), in its
    worktree `root` as stacked: `build/patch-<k>.ask.md`, vouched before it is written, with
    `OPENED-BY: train <began>`, its `CAUSE:`, its direction (`KEPT:` lines, or the red's `GATE:`
    line), the terms the landing showed (`TERMS:`, `terms_reading()`), the worktree's tree
    (`BASE-TREE:`) and each untracked path outside the folder; one of a pair (614 R3) names the
    change it runs beside, `PAIRED-ABOVE:` or `PAIRED-BELOW:` (`need`'s `paired_above` or
    `paired_below`). Writes nothing else but the step the board shows, and with `check_only`
    nothing at all. Refused for an untracked name the record can't hold
    (`broken_name_refusal()`, 764), and while its newest round runs, stopped, or is done and not
    yet amended in: the train takes that round's step, or halts on it, first; a round set aside
    has ended. The round, with `unmade` and `unmade_said` as `cmd_patch()` gives them (780, 789),
    or None and why."""
    now = factory.patch_state(root, folder)
    if now and now["state"] == "stopped":
        return None, f"{folder.name}'s patch round {now['round']} stopped: the train halts on it"
    if now and (now["state"] == "running" or now["round"] in patch_unamended(root, folder)):
        k = now["round"]
        return None, f"{folder.name}'s patch round {k} is still open: run train for its next step"
    terms, why = terms_reading(root, folder)
    if terms is None:
        return None, why
    tree = factory.worktree_tree(root)
    if tree is None:
        return None, "git couldn't write the worktree's tree"
    untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
    work = factory.work_rel(root) + "/"
    untracked = sorted(p for p in untracked if not p.startswith(work))
    if why := broken_name_refusal(untracked):
        return None, why
    k = max(factory.patch_rounds(folder), default=0) + 1
    if check_only:
        return {"change": folder.name, "round": k, "cause": need["cause"]}, ""
    lines = [f"OPENED-BY: train {began}", f"CAUSE: {need['cause']}"]
    lines += [f"PAIRED-{side.upper()}: {need[f'paired_{side}']}" for side in ("above", "below")
              if need.get(f"paired_{side}")]  # fmt: skip
    lines += [f"KEPT: {line}" for line in need.get("kept") or []]
    if red := need.get("gate"):
        lines.append(f"GATE: {red['file']} attempt {red['attempt']}")
    lines += [
        f"TERMS: {kind}: {item}" for kind in factory.TERMS_SAID for item in sorted(terms[kind])
    ]
    lines.append(f"BASE-TREE: {tree}")
    lines += [f"UNTRACKED: {p}" for p in untracked]
    text = "\n".join(lines) + "\n"
    path = factory.patch_path(folder, k, "ask")
    try:
        factory._vouch(root, folder, path, text)
    except OSError as e:
        return None, f"couldn't vouch for the ask record, so wrote nothing: {e}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    factory._record_land(root, folder, "patch")
    rel = path.relative_to(root).as_posix()
    out = {"change": folder.name, "round": k, "cause": need["cause"], "to": rel}
    out.update(_unmade_named(root, folder))
    return out, ""


def stop_train_round(root: Path, folder: Path, why: str) -> str | None:
    """A train round still running on change `folder`, recorded `stop` with `why` before the train
    puts the change back (581 R15): its edits are left where they are, for the put-back to carry
    uncommitted (`train._put_back()`, 634). Why it couldn't, or None."""
    state = factory.patch_state(root, folder)
    if not state or state["state"] != "running":
        return None
    ask = factory.patch_asks(root, folder).get(state["round"])
    if not ask or ask["opened"] is None:
        return None
    return _record_patch_end(root, folder, {"round": state["round"], "next": "stop", "why": why})


def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
    """`patch-verdicts --record`'s writes (R14), and a train's stop's (`stop_train_round()`), each
    vouched before it is written: on `done`, the round's snapshot (`build/patch-<k>.snapshot`,
    `_landing_hashes()`, a build round's shape) and `build/patch-<k>.done.md` saying whether it was
    reviewed, its tree as it ended (`DONE-TREE:`, 789 R1), refused, writing nothing, when git
    can't write it, and for a paired upper round that its gate is the tip's (`GATE: tip`, 614
    R6); on `stop`, the same snapshot (752), and `build/patch-<k>.stop.md` with its `WHY:` and its
    tree as it stopped (`STOP-TREE:`, R2), for a later done round to take in what it left
    (`round_edits.round_owners()`, 814 R5), each left out when there is no base branch or git
    can't read the tree, since a stop is always recorded. Why not, or None."""
    k = out["round"]
    base = factory._base(root)
    if out["next"] == "done":
        if base is None:
            return "no base branch: set [git] base in .sdlc/config.toml"
        tree = factory.worktree_tree(root)
        if tree is None:
            return "git couldn't write the worktree's tree, so the round isn't recorded done"
        snap = "".join(f"{d}  {p}\n" for p, d in factory._landing_hashes(root, base).items())
        reviewed = "yes" if (out["review"] or {}).get("due") else "no"
        done = f"{factory.PATCH_DONE}\nREVIEWED: {reviewed}\n"
        if out.get("train"):
            # A train round's kept lines, the next round's direction (581 R8, R12).
            done += "".join(f"KEPT: patch-{k}: {line}\n" for line in out.get("kept") or [])
        done += f"DONE-TREE: {tree}\n"
        paired = (factory.patch_asks(root, folder).get(k) or {}).get("paired_below")
        if out.get("train") and paired:
            done += f"{factory.run_records.PATCH_GATE_TIP}\n"  # never round-gated (614 R6)
        writes = [
            (factory.patch_path(folder, k, "snapshot"), snap),
            (factory.patch_path(folder, k, "done"), done),
        ]
    else:
        why = " ".join((out["why"] or "stopped").split())
        stop = f"{factory.PATCH_STOP}\nWHY: {why}\n"
        if tree := factory.worktree_tree(root):
            stop += f"STOP-TREE: {tree}\n"
        writes = [(factory.patch_path(folder, k, "stop"), stop)]
        if base is not None and (hashes := _stop_hashes(root, base)) is not None:
            snap = "".join(f"{d}  {p}\n" for p, d in hashes.items())
            writes.insert(0, (factory.patch_path(folder, k, "snapshot"), snap))
    for path, text in writes:
        try:
            factory._vouch(root, folder, path, text)
        except OSError as e:
            return f"couldn't vouch for {path.relative_to(folder).as_posix()}: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    return None


def _stop_hashes(root: Path, base: str) -> dict[str, str] | None:
    """A stopped round's snapshot (`_landing_hashes()`), or None when a file can't be read, so the
    stop is recorded alone and the landing refuses rather than guesses (752). A git call that
    fails names fewer paths, which the landing refuses as unwritten too."""
    try:
        return factory._landing_hashes(root, base)
    except OSError:
        return None


def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    """Print the patch round's next step (`patch_verdicts()`); with `record`, write its end on
    `done` or `stop` (`_record_patch_end()`), never under autopilot (R23), and with a `done` it
    records on a round no train opened, what landing now weighs (`landing_facts()`, 614 R14)."""
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    if record and factory.autopilot_running(root):
        return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
    cfg, _ = factory.load_config(root)
    out = patch_verdicts(root, folder, cfg)
    if record and out["next"] in ("done", "stop") and not out["recorded"] and out["round"]:
        if why := _record_patch_end(root, folder, out):
            return factory.emit({**out, "refusals": [why]}, 1)
        out["recorded"] = True
        if out["next"] == "done" and not out["train"]:
            out["landing"] = factory.landing_facts(root, folder)  # the handback's facts (614 R14)
    return factory.emit(out)


def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    """A patch round's prompts (R11), each only at the step `patch-verdicts` names: the builder
    resumed on the round's answers, kept lines and direction (`patch`), on its red gate
    (`patch-fix`, added to its report), a reviewer of the run's full depth reading the round's diff
    against its `BASE-TREE` (`patch-review`), and one mend of a reply (`patch-mend`)."""
    cfg, _ = factory.load_config(root)
    v = patch_verdicts(root, folder, cfg)
    step = factory.PATCH_TASK_STEP[task]
    # A train round's reviewer runs beside its gate while its reply for the build is missing,
    # whatever the gate has said by the time it starts (581 R6).
    beside = task == "patch-review" and v["train"] and v["next"] in ("check", "fix")
    if (v["next"] != step and not beside) or v["recorded"]:
        return f"patch-verdicts says {v['next']!r}, not {step!r}"
    if task == "patch-review" and role not in v["missing"]:
        return f"patch-verdicts names no review by {role}: {', '.join(v['missing'])}"
    if task == "patch-mend" and role not in v["mend"]:
        return f"patch-verdicts names no mend for {role}: {', '.join(v['mend'])}"
    k = v["round"]
    ask = factory.patch_asks(root, folder)[k]
    rel = folder.relative_to(root).as_posix()
    head = factory.prompt_part("common", "head", rel=rel, root=root) + " "
    report = factory.patch_path(folder, k, "report")
    where = factory.patch_path(folder, k, "reviews")
    if task == "patch":
        ledger = {d["id"]: d for d in factory.read_ledger(folder)}
        opening = "main" if ask["opened"] is None else "train"
        told = [head + factory.prompt_part("patch", opening, round=k, rel=rel)]
        if ask["answers"]:
            answers = "".join(
                f"\n{i}: {ledger[i]['text']} → {ledger[i]['answer']}"
                for i in ask["answers"]
                if i in ledger
            )
            told.append(factory.prompt_part("patch", "answers", answers=answers + "\n"))
        if ask["kept"]:
            kept = "".join(f"\n{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"])
            told.append(factory.prompt_part("patch", "kept", kept=kept + "\n"))
        for d in ask["directions"]:
            if (words := read_patch_words(folder, d)) is not None:
                told.append(factory.prompt_part("patch", "direction", id=d, words=words))
        if ask["gate"]:
            red = folder.parent / ask["gate"]["file"]
            if not red.exists() and (state := factory.read_train(root)):
                # A red the marshal laid on this change from the tip's record, which is held in
                # the tip's own checkout (596 R24): named where it is.
                red = factory.train._red_record(state, {}, ask["gate"]) or red
            shown = red.relative_to(root) if red.is_relative_to(root) else red
            told.append(factory.prompt_part("patch", "gate", file=shown.as_posix()))
        if lower := ask["paired_below"]:
            # The lower change's round runs beside this one, on its own fault (614 R6).
            state = factory.read_train(root)
            lines = factory.train.paired_evidence(state, lower) if state else []
            evidence = "".join(f"\n{line}" for line in lines) + "\n"
            told.append(factory.prompt_part("patch", "paired", change=lower, evidence=evidence))
        if ask["opened"] is not None:
            told.append(factory.prompt_part("patch", "decide"))
        prompt = " ".join(told)
        if versions := factory.approved_versions(folder):
            prompt += "\n\n" + factory.prompt_part("common", "versions", versions=versions)
        return f"{prompt}\n\n{factory.check_line(folder)}", report, False
    if task == "patch-fix":
        told = factory.prompt_part("patch", "fix", round=k, rel=rel)
        return f"{told}\n\n{factory.check_line(folder)}", report, True
    if task == "patch-review":
        _, paths = _patch_diff(root, ask["base"])
        listed = ", ".join(paths or []) or "none"
        if ask["opened"] is None:
            told = factory.prompt_part(
                "patch-review", "main", round=k, base=ask["base"], paths=listed
            )
        else:
            red = ask["gate"] or {}
            kept = "; ".join(f"{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"])
            kept = kept or f"the red landing gate in {red.get('file')} attempt {red.get('attempt')}"
            told = factory.prompt_part(
                "patch-review", "train", round=k, base=ask["base"], paths=listed, kept=kept
            )
        return head + told, where / f"{role}.md", False
    if task == "patch-arbitrate":
        _, paths = _patch_diff(root, ask["base"])
        listed = ", ".join(paths or []) or "none"
        reviews = patch_reviews(folder, k, v["review"]["roles"])
        asked = [f"- {i}: {name}: {c}" for i, name, c in factory.asked_changes(reviews)]
        told = factory.prompt_part(
            "land-arbitrate", "patch", round=k, base=ask["base"], paths=listed
        )
        return head + told + "\n" + "\n".join(asked), where / factory.run_records.VERIFIED, False
    if role == "arbiter":
        # Its `verified.md` that won't read, as a landing round's `land-mend` tells it (614 R12).
        rel = f"reviews/patch-{k}/{factory.run_records.VERIFIED}"
        gone = [p for p in v["problems"] if p.startswith(rel)]
        told = factory.prompt_part("mend", "arbitrate", problems="; ".join(gone))
        return told, where / factory.run_records.VERIFIED, False
    reply = report if role == "builder" else where / f"{role}.md"
    if (
        role == "builder"
        and (unbuilt := unbuilt_in_report(folder, k, ask))
        and any(factory.NO_BUILT in p for p in v["problems"])
    ):
        return factory.prompt_part("mend", "built", ids=", ".join(unbuilt)), reply, False
    told = (
        factory.reviewer_told(v["problems"], folder, reply)
        if role != "builder"
        else factory.evidence_mend(v["problems"], reply.relative_to(folder).as_posix())
    )
    return told, reply, False


def patch_unamended(root: Path, folder: Path) -> list[int]:
    """The done patch rounds (`done_patches()`) of change `folder` not in its landing commit yet
    (R18), oldest first: at `stage: test`, those its first landing commit takes in (480), and on a
    change a train put back, those `_amend_patch()` amends into the commit it kept. A round is in
    it only when its vouched `build/patch-<k>.amended` is in `HEAD`'s tree too, at the same path
    with the same text (733), so an amend git refused, or a process killed after the record was
    written, reads as unfinished; a `HEAD` git can't read holds none. While a rebase is stopped on
    a conflict, the commit it replays (`REBASE_HEAD`) is the change's own, and is read instead."""
    return sorted(
        k
        for k in factory.done_patches(root, folder)
        if not _amended_in_head(root, folder, factory.patch_path(folder, k, "amended"))
    )


def _amended_in_head(root: Path, folder: Path, record: Path) -> bool:
    """Whether the `.amended` record at `record` is vouched and the change's commit holds it as
    it stands (`patch_unamended()`)."""
    if not factory.vouched(root, folder, record):
        return False
    commit = "REBASE_HEAD" if factory._rebasing(root) else "HEAD"
    code, held = factory._git_call(
        root, ("cat-file", "blob", f"{commit}:{record.relative_to(root).as_posix()}"), "text"
    )
    return code == 0 and held == record.read_text(encoding="utf-8")


def patch_amended(root: Path, folder: Path) -> list[int]:
    """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
    are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
    return sorted(
        k
        for k in factory.done_patches(root, folder)
        if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    )
