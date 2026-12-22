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
rounds no vouched `build/patch-<k>.amended` record says are in a change's landing commit yet, and
`patch_amended()` those it does, while `_amend_patch()`, which runs the amend, and the reading of
what it stages stay in `landing.py`, the factory's one place that commits. Every constant, regex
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


def patch_review_due(
    root: Path, cfg: dict, paths: list[str], lines: int | None
) -> tuple[bool, str]:
    """Whether a patch round's diff is reviewed (R13), and why: its `paths` match the base
    branch's `[review] sensitive`, or its `lines` (`patch_lines()`, None past any limit) exceed the
    base branch's `[patch] review_lines`, 0 meaning always. The change's own `factory.toml` is
    never read for it."""
    base = factory._base(root)
    hit = factory.risk_paths(paths, factory._sensitive(root, base)) if base else []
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


def patch_mended(folder: Path, k: int) -> set[str]:
    """The roles mended once in patch round `k`, from `runs/mended`'s `<role> patch-<k>` lines,
    which `mended()` and `reasked()` skip."""
    path = folder / factory.run_records.MENDED
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return {role for role, _, rnd in (ln.partition(" ") for ln in lines) if rnd == f"patch-{k}"}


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
    R4): a round that stopped, or still runs, may not have built them, so they are offered again."""
    done = factory.done_patches(root, folder)
    named = {kept["round"] for k, ask in asks.items() if k in done for kept in ask["kept"]}
    out = []
    seen = factory.landing.kept_at_landing(folder)
    if seen and f"land-{seen['round']}" not in named:
        out += [f"land-{seen['round']}: {line}" for line in seen["lines"]]
    for k in sorted(asks, reverse=True):
        stopped = factory.vouched(root, folder, factory.patch_path(folder, k, "stop"))
        if not stopped or f"patch-{k}" in named:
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
    `{round, answers, kept, carried, words_required, review, running}`. At `stage: test` for a READY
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
    out = {
        "round": rnd, "answers": answers, "kept": kept, "carried": carried,
        "words_required": not (answers or kept or carried), "running": running,
        "review": {"sensitive": sensitive, "lines": factory._patch_cfg(root)[0]["review_lines"]},
    }  # fmt: skip
    return out, None


def patch_question(name: str, patch: dict, check: str | None) -> str:
    """The build skill's question for a patch round (R9), worded by the script."""
    if patch["running"]:
        return (f"Go on with patch round {patch['round']} on {name}, where its steps stopped? "
                "(yes / no)")  # fmt: skip
    builds = factory.patch_builds(patch)
    gate = f"the base branch's round check ({check})" if check else "no gate"
    review = (
        "reviewed at full depth"
        if patch["review"]["sensitive"] or patch["review"]["lines"] == 0
        else f"reviewed only past {patch['review']['lines']} lines or on a sensitive path"
    )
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
        f"Review: full depth on a sensitive path or past {patch['review']['lines']} lines "
        "(0: always)",
        "Writes: code by the builder; build/patch-<k>.ask.md, .md, .gate.md, .fixes, "
        ".done.md or .stop.md, .snapshot; reviews/patch-<k>/ when reviewed",
        "Never: decision.md, spec.md, the stage, an approver",
    ]
    return "\n".join(lines)


def cmd_patch(root: Path, ident: str, words: str | None) -> int:
    """Open a patch round, once the person said yes (R10): `build/patch-<k>.ask.md`, vouched before
    it is written, naming each answer the build doesn't follow (`ANSWER:`), each kept line
    (`KEPT:`), the direction (`DIRECTION:`, the person's words `words` or a carried fix), the
    worktree's tree as the round opens (`BASE-TREE:`, `worktree_tree()`) and each untracked path
    outside the folder (`UNTRACKED:`). Writes nothing else. Refused, writing nothing, in an
    agent's session, under autopilot, while a round runs, and wherever `start` offers none."""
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
    directions = [d for d in (words, (patch["carried"] or {}).get("ask")) if d]
    lines = [f"ANSWER: {u['id']}" for u in patch["answers"]]
    lines += [f"KEPT: {k}" for k in patch["kept"]]
    lines += [f"DIRECTION: {d}" for d in dict.fromkeys(directions)]
    lines.append(f"BASE-TREE: {tree}")
    lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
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
    return factory.emit(out)


def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:
    """A patch round's next step (R14), one of `PATCH_STEPS`, from its records alone: `build` with
    no report; `mend` once (`patch_mended()`) for a report whose evidence fails, or a reviewer's
    reply with no verdict or failing evidence; `gate` while no attempt judges the build as it
    stands; `fix` after a red attempt, at most `PATCH_FIXES` times; `review` while a due review
    (`patch_review_due()`) lacks a reviewer at the run's full depth; `done` once the report reads,
    the gate's newest attempt is a vouched PASS on this build and every due reviewer passed; else
    `stop`, with `why`: an agent's edit of `decisions.md` or `spec.md` (`edit_problems()`), an
    unvouched record, a reply still unread after its mend, a third red gate, or a review that asked
    for changes, which the next round is offered as kept. A round already ended reads as its
    record. Writes nothing."""
    out: dict = {"change": folder.name, "round": None, "next": None, "why": None,
                 "problems": [], "missing": [], "mend": [], "review": None,
                 "recorded": False}  # fmt: skip
    state = factory.patch_state(root, folder)
    if state is None:
        num = folder.name.split("-")[0]
        return {**out, "next": "stop", "why": f"no patch round is open: /sdlc-factory:build {num}"}
    k = out["round"] = state["round"]
    if state["state"] != "running":
        nxt = "done" if state["state"] == "done" else "stop"
        return {**out, "next": nxt, "why": state["why"], "recorded": True}

    def stop(why: str, problems: list[str] = ()) -> dict:
        return {**out, "next": "stop", "why": why, "problems": list(problems) or [why]}

    ask = factory.patch_asks(root, folder)[k]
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
    gate = factory.patch_path(folder, k, "gate")
    if gate.is_file() and not factory.vouched(root, folder, gate):
        return stop(f"{gate.relative_to(folder).as_posix()} isn't a record the script wrote")
    attempts = (factory.read_gate_file(gate) or {"attempts": []})["attempts"]
    built = patch_build_id(root, ask["base"])
    last = attempts[-1] if attempts else None
    if last is None:
        return {**out, "next": "gate"}
    if last["verdict"] != "PASS":
        if patch_fixes(folder, k) >= len(attempts):
            return {**out, "next": "gate"}
        if len(attempts) > factory.PATCH_FIXES:
            return stop(f"the gate was red {len(attempts)} times")
        return {**out, "next": "fix"}
    if last["build"] != built:
        return {**out, "next": "gate"}
    now, paths = _patch_diff(root, ask["base"])
    if paths is None:
        return stop("git couldn't read the patch round's diff")
    due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
    out["review"] = {"due": due, "why": why}
    if due:
        roles = list(cfg["reviewers"])
        where = factory.patch_path(folder, k, "reviews")
        missing = [r for r in roles if not (where / f"{r}.md").is_file()]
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


def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
    """`patch-verdicts --record`'s writes (R14), each vouched before it is written: on `done`, the
    round's snapshot (`build/patch-<k>.snapshot`, `_landing_hashes()`, a build round's shape) and
    `build/patch-<k>.done.md` saying whether it was reviewed; on `stop`,
    `build/patch-<k>.stop.md` with its `WHY:`. Why not, or None."""
    k = out["round"]
    base = factory._base(root)
    if out["next"] == "done":
        if base is None:
            return "no base branch: set [git] base in .sdlc/config.toml"
        snap = "".join(f"{d}  {p}\n" for p, d in factory._landing_hashes(root, base).items())
        reviewed = "yes" if (out["review"] or {}).get("due") else "no"
        done = f"{factory.PATCH_DONE}\nREVIEWED: {reviewed}\n"
        writes = [
            (factory.patch_path(folder, k, "snapshot"), snap),
            (factory.patch_path(folder, k, "done"), done),
        ]
    else:
        why = " ".join((out["why"] or "stopped").split())
        writes = [(factory.patch_path(folder, k, "stop"), f"{factory.PATCH_STOP}\nWHY: {why}\n")]
    for path, text in writes:
        try:
            factory._vouch(root, folder, path, text)
        except OSError as e:
            return f"couldn't vouch for {path.relative_to(folder).as_posix()}: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    return None


def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    """Print the patch round's next step (`patch_verdicts()`); with `record`, write its end on
    `done` or `stop` (`_record_patch_end()`), never under autopilot (R23)."""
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
    return factory.emit(out)


def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    """A patch round's prompts (R11), each only at the step `patch-verdicts` names: the builder
    resumed on the round's answers, kept lines and direction (`patch`), on its red gate
    (`patch-fix`, added to its report), a reviewer of the run's full depth reading the round's diff
    against its `BASE-TREE` (`patch-review`), and one mend of a reply (`patch-mend`)."""
    cfg, _ = factory.load_config(root)
    v = patch_verdicts(root, folder, cfg)
    step = factory.PATCH_TASK_STEP[task]
    if v["next"] != step or v["recorded"]:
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
        told = [head + factory.prompt_part("patch", "main", round=k, rel=rel)]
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
        told = factory.prompt_part("patch-review", "main", round=k, base=ask["base"], paths=listed)
        return head + told, where / f"{role}.md", False
    reply = report if role == "builder" else where / f"{role}.md"
    told = (
        factory.reviewer_told(v["problems"], folder, reply)
        if role != "builder"
        else factory.evidence_mend(v["problems"], reply.relative_to(folder).as_posix())
    )
    return told, reply, False


def patch_unamended(root: Path, folder: Path) -> list[int]:
    """The done patch rounds (`done_patches()`) of change `folder` whose paths no vouched
    `build/patch-<k>.amended` says are in its landing commit yet (R18), oldest first: at `stage:
    test`, those its first landing commit takes in (480), and on a change a train put back, those
    `_amend_patch()` amends into the commit it kept."""
    return sorted(
        k
        for k in factory.done_patches(root, folder)
        if not factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    )


def patch_amended(root: Path, folder: Path) -> list[int]:
    """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
    are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
    return sorted(
        k
        for k in factory.done_patches(root, folder)
        if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    )
