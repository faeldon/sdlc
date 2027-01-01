"""run_state — the build loop's one reading, apart from `factory.py`, where every change meets it.

What lives here is `loop_state()`, the one reading of a build run that `verdicts` prints and
`agent` builds its prompt from, and the helpers only it calls: the early stop (`early_stop()`),
what earlier rounds settled (`settled()`), the untouched changes (`_untouched()`), the cheap nits a
rework is handed (`cheap_nits()`), whether the approver's reply disagrees with itself
(`decision_preamble()`), the open defaults a READY may not carry to the landing (`uncarried()`),
an ESCALATE with no reason the script reads (`unreasoned()`), and the gate as it stands
(`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`), read with
`parking.py`'s reader, and an agent step's park under memory held outside the factory (`PARKED:
agent`, 468), read once the step is chosen, in front of it (`_agent_park()`,
`_read_agent_park()`). A reviewer reply unrun by memory held outside the factory gets one fresh
`review`, recorded as `<role> <round> outside` in `runs/mended`, before it spends its mend. What
a round changed (`reworked()`) and a round only answers wrote (`answer_round()`) are
`factory.py`'s, since it reads them too. It decides from the rounds alone, reading no state file
but `runs/mended`, the vouched `runs/parked.md`, the vouched `runs/edited.md` (an agent's edit of
`decisions.md` or `spec.md`, a stop), the vouched `runs/stopped-by-person.md` (a session the
person stopped, a stop until `rerun` spends it, 629), the vouched `runs/unrun` (a reviewer reply
whose session couldn't run its commands for the machine's room, never counted, 419), the vouched
`build/land-accept.md` and whether `checks.md` exists (whether
`precheck` has recorded an attempt on the build as it stands, `prechecked()`, 308), the vouched
answered records (`build/round-<N>.answered.md`) and the vouched
directed records (`build/round-<N>.directed.md`, each direction of the person's and each answer a
builder asked again, as sent), the vouched off-list record of the built round
(`build/round-<N>.off-list.md`) and the vouched told lines (`runs/checks-told`) that say which of
its checks the builder's session was already sent (`_off_list()`, 652), and the clock only for
a park, as `now`, which its caller may give (222 R7); and git alone for whether the checkout
changes the register (`register_problems()`, 412). It writes nothing, and runs no process but
the `git` calls `factory._git` makes for it: never `claude`, never a host's command.

The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is `loop_state` or only code here calls it; anything `factory.py` or `landing.py`
also calls stays there. So `factory.py` keeps every constant, regex and path this code reads
but a record's, which are `run_records.py`'s, read as `factory.run_records.<name>` (`read_step()`
among them), `cmd_verdicts` and the records it writes (`stop_text()`, `step_text()`),
and `cmd_agent`'s task building.

`factory.py` loads this file by path and binds `factory` here to a live view of its own names right
after, as it does `landing.py` (the factory never imports `sdlc.py`, and neither does this file).
Every name this code shares with the rest of the script is read as `factory.<name>` when it runs,
so a test's stand-in on the loaded `factory` module reaches it; `factory.py` calls
`run_state.loop_state`, and the tests `factory.run_state.<name>`. `factory` is unbound while this
file loads, so nothing evaluated at load may read it.
"""

from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

factory = None  # factory.py's own names, bound by factory.py right after it loads this file


def _untouched(root: Path, change: str, changed: list[str]) -> bool:
    """Whether a `CHANGE:` is about code the change didn't touch: its path exists here and isn't
    among `changed`. A path that doesn't exist yet is one the change is asked to create, never
    pre-existing; with no changed paths known (no base branch), nothing is called untouched."""
    path = factory._change_path(change)
    return bool(changed) and path not in changed and (root / path).is_file()


def settled(rounds: list[dict], before: int) -> list[str]:
    """What the rounds before round `before` answered, as `role: change`: every dropped change,
    and every kept one the round after it no longer asks for. A reviewer never raises one again."""
    out = []
    for i, r in enumerate(rounds):
        if r["round"] >= before:
            break
        v = r["verified"] or {"kept": [], "dropped": []}
        out += [f"{d['role']}: {d['change']}" for d in v["dropped"]]
        later = rounds[i + 1] if i + 1 < len(rounds) else None
        if later:
            asked = {c for rv in later["reviews"].values() for c in rv["changes"]}
            out += [f"{k['role']}: {k['change']}" for k in v["kept"] if k["change"] not in asked]
    return list(dict.fromkeys(out))


def decision_preamble(folder: Path) -> bool:
    """Whether `decision.md` holds `DECISION:` lines that disagree, none of them first:
    `preamble()`'s rule for the approver's reply, which the run may mend once by asking again."""
    return factory._disagrees(folder / "decision.md", factory.run_records.DECISION_RE)


def uncarried_text(ident: str, why: str) -> str:
    """The problem `loop_state()` gives for default `ident` a READY can't carry, and why."""
    return f"{factory.UNCARRIED}: {ident}: {why}"


def uncarried(
    folder: Path, ledger: list[dict], decision: str | None, unfollowed: set[str] | frozenset
) -> list[tuple[str, str]]:
    """The open defaults a READY decision may not carry to the landing, each (id, why): one the
    approver gave no `- CONFIRM:` line alone (none at all, a SETTLED one the ledger never ticked,
    an ESCALATED one, or both), and every CONFIRMed one of `unfollowed`, the defaults the build
    doesn't follow yet (`factory.unfollowed_defaults()`, 693 R6), whatever the change touches or
    closes (R2). [] for any other decision, which carries nothing."""
    if decision != "READY":
        return []
    settles, escalated, confirms = factory.approver_weighing(folder)
    named = {i for i, _ in settles}
    found = []
    for d in ledger:
        if d["kind"] != "default" or not d["open"]:
            continue
        if d["id"] in escalated:
            found.append((d["id"], "it is ESCALATED, which READY can't carry"))
        elif d["id"] not in confirms and d["id"] in named:
            # `decisions` was skipped or refused the settle, so the ledger never ticked it.
            why = (
                "it is `- SETTLED:` but still open, so READY carries it only on a `- CONFIRM:` line"
            )
            found.append((d["id"], why))
        elif d["id"] not in confirms:
            found.append((d["id"], "no `- CONFIRM:` line"))
        elif d["id"] in named:
            found.append((d["id"], "it is named twice in decision.md"))
        elif d["id"] in unfollowed:
            found.append((d["id"], factory.NOT_BUILT_WHY))
    return found


def no_risk_text(look: str) -> str:
    """The problem a look with no readable risk is (465 R5): `factory.NO_RISK`, the look, and the
    line to put straight under it."""
    return (
        f"{factory.NO_RISK}: `{look}`: put `  - RISK: <critical|high|medium|low>: <what breaks if "
        "it is wrong>` straight under its `- ESCALATED: look:` line, indented, as plain text"
    )


def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    """`[factory.NO_REASON]` when the decision is ESCALATE and gives no reason the script reads
    (246 R12): no open blocking or default line in the ledger, no escalated default
    (`approver_weighing()`), no `gate` or `look` reason (`escalation_reasons()`), and no
    `RECONSIDER` section, a `- SHOWN:` or `- UNCHECKED:` note being no reason (465 R4, 831 R5);
    else each look of the decision with no risk that reads (`look_risk()`, 465 R5),
    `no_risk_text()`'s, under the same `no-reason` mend; else []."""
    if decision != "ESCALATE":
        return []
    reasons = factory.escalation_reasons(folder)
    if risky := [no_risk_text(r["text"]) for r in reasons
                 if r["kind"] == "look" and r["risk"] is None]:  # fmt: skip
        return risky
    if any(d["open"] and d["kind"] in ("blocking", "default") for d in ledger):
        return []
    if factory.approver_weighing(folder)[1] or reasons:
        return []
    lines = (folder / "decision.md").read_text(encoding="utf-8").splitlines()
    return (
        []
        if factory.run_records.RECONSIDER in [line.strip() for line in lines]
        else [factory.NO_REASON]
    )


def prechecked(root: Path, folder: Path) -> bool:
    """Whether change `folder` needs no `precheck` (308 R8): it has no `checks.md`, or its
    vouched `build/land-accept.md` holds an attempt (a pass, a failure or a held one) on the build
    as it stands (`factory.accept_build()`). Read from files and git alone, running nothing."""
    if not (folder / "checks.md").is_file():
        return True
    path = factory.accept_path(folder)
    if not path.is_file() or not factory.vouched(root, folder, path):
        return False
    build = factory.accept_build(root, folder)
    return any(
        a["build"] == build for a in (factory.read_gate_file(path) or {"attempts": []})["attempts"]
    )


def register_problems(root: Path, folder: Path) -> list[str]:
    """The stop a round is when the checkout changes the register (`factory.INBOX`) against where
    the change left the base branch, committed on its branch, staged, unstaged or untracked (412,
    #394): a change's branch never edits it, and the landing's `commit` would refuse it after
    every review. Never mended, and the file never restored: the person (or the builder, resumed)
    puts it back. [] with no base branch or no fork."""
    base = factory._base(root)
    fork = factory._git(root, "merge-base", base, "HEAD") if base else None
    if not fork:
        return []
    register = factory.INBOX.as_posix()
    listing = ("--name-only", "-z", "--no-renames", fork, "--", register)
    tracked = factory._git_z(root, "diff", *listing)
    untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard", register)
    if register not in (tracked or []) + (untracked or []):
        return []
    return [
        f"the round changes {register}, which a change's branch never edits: an entry to file or "
        f"retire goes in {folder.name}'s entries.md, which close files; put {register} back as "
        f"it was where the change left {base} (git checkout {fork[:12]} -- {register}), then rerun"
    ]


def person_stop_problems(root: Path, folder: Path) -> list[str]:
    """The stop an unspent `runs/stopped-by-person.md` is (629 R5): one problem naming the role,
    task and round the person stopped, read as a `rerun`, so the step is the person's once
    recorded; a record the ledger doesn't vouch for is a stop too. A spent one (`RERUN:`) is
    nothing."""
    stop = factory.read_person_stop(root, folder)
    rel = factory.run_records.PERSON_STOP.as_posix()
    if stop is None:
        return []
    if not stop["vouched"]:
        return [f"{rel} isn't a record the script wrote: remove it, then rerun"]
    if "RERUN" in stop:
        return []
    rnd = f", round {stop['ROUND']}" if stop.get("ROUND") else ""
    return [
        f"the {stop.get('ROLE') or 'agent'}'s {stop.get('TASK') or 'step'} session{rnd} was "
        f"{factory.PERSON_STOPPED} at {stop.get('AT') or 'an unrecorded time'}: rerunning "
        f"/sdlc-factory:build {folder.name.split('-', 1)[0]} runs it again, behind its yes"
    ]


def loop_state(
    root: Path, ident: str, head: str | None, now: datetime | None = None
) -> tuple[dict, str | None]:
    """What `verdicts` prints, or why not: one reading of the loop, so the step `verdicts` names
    and the prompt `agent` sends for it are made from the same state. `now` is the clock a park
    is read against (`factory._clock()` when not given)."""
    now = now or factory._clock()
    cfg, warnings = factory.load_config(root)
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return {}, refusal
    rounds, problems, run = factory._rounds_at_depth(root, folder, cfg)
    last = rounds[-1] if rounds else None
    changes = last and any(v["verdict"] == "CHANGES" for v in last["reviews"].values())
    kept = bool(last and last["verified"] and last["verified"]["kept"])
    # A restarted or upgraded run's rounds count from its restart or its upgrade, the newer: round
    # R or P is its first.
    restart, upgrade = run["restart"], run["upgrade"]
    first = max(restart["round"] if restart else 1, upgrade["round"] if upgrade else 1)
    exhausted = bool(last and last["complete"] and changes and kept)
    exhausted = exhausted and last["round"] - first + 1 >= run["rounds"]
    # A light run's docs round (271): due once its last light round keeps doc changes alone,
    # which then don't exhaust it; counted in its limit from then on.
    docs = run["docs_round"]
    due = bool(docs and last and not docs["built"] and docs["round"] == last["round"] + 1)
    exhausted = exhausted and not due
    # The round limit's reading alone, before a stuck or untestable stop is folded in (454 R10).
    ran_out = exhausted
    stuck, untestable = early_stop(folder, rounds, first)
    exhausted = exhausted or bool(stuck or untestable)
    decision, problem = factory.read_decision(folder, exhausted)
    problems += [problem] if problem else []
    tip = factory._git(root, "rev-parse", "--short", "HEAD")
    moved = bool(head) and tip is not None and not tip.startswith(head) and not head.startswith(tip)
    out: dict = {"change": folder.name, "rounds": rounds, "decision": decision, "head": tip}
    out.update(head_moved=moved, problems=problems, warnings=warnings, round=None, missing=[])
    out["mend"] = []
    out.update(exhausted=False, stuck=stuck, untestable=untestable, ran_out=ran_out)
    out["person"] = factory.person_steps(folder)
    out.update({k: run[k] for k in ("depth", "sensitive", "why", "reviewers")})
    # The panel the builder laid out (569 R10): empty at the full depth.
    out["panel"] = {k: run["panel"][k] for k in ("skipped", "refused", "why")}
    out["limit"] = first - 1 + run["rounds"] + (1 if docs else 0)
    out["first"] = first
    out["restart"] = restart
    out.update(upgraded=upgrade, upgrading=None, written=None, moving=None, amending=None)
    out["rewriting"] = None
    meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    tier, stage = factory.change_tier(folder), meta.get("stage") or None
    ledger = factory.read_ledger(folder)
    if tier == 2 and not decision:
        moving, unplaced = _moves(folder, ledger)
        out["moving"] = moving
        problems += unplaced
        out["amending"], unplaced = _amends(folder, ledger)
        problems += unplaced
        out["rewriting"], unplaced = _rewrites(folder, ledger)
        problems += unplaced
    # The reconsider line (465 R9) is the person's at `stage: test`, in decide, never a question
    # the running build stops for.
    out["pending"] = [
        d["id"] for d in ledger
        if d["kind"] == "blocking" and d["open"]
        and not factory.is_reconsider(d["source"], d["kind"], d["text"])
    ]  # fmt: skip
    out["assumed"] = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
    # What an agent told the person, still unread (378 R8): beside any step, deciding none.
    out["findings"] = [
        {"id": d["id"], "source": d["source"], "text": d["text"]}
        for d in ledger
        if d["kind"] == "finding" and d["open"]
    ]
    built = factory.build_round(folder)
    out["built"] = built
    # A build no review round has read yet is gated first; a reviewed one never is again.
    unreviewed = bool(built) and (last is None or last["round"] < built)
    # A builder report after the approver's decision was never gated, reviewed or decided on, so
    # the run stops rather than hand it back (406 R5); only a ship by hand reviews it afresh.
    if unreviewed and (folder / "decision.md").is_file():
        number = folder.name.split("-", 1)[0]
        problems.append(
            f"build/round-{built}.md was written after decision.md, with no gate or reviewer "
            f"after it: ship it by hand with /sdlc:ship {number}, which reviews the change afresh"
        )
    gate, out["gate_why"] = _gate_state(root, folder, built) if built else (None, None)
    out["gate"] = gate
    # The person's directions the builder's session hasn't been sent (273 R2, R3): a restart
    # starts a fresh session, an upgrade resumes the same one.
    session = restart["round"] if restart else 1
    sent = set(factory.directed_ids(root, folder, session))
    out["directions"] = [d for d in factory.read_directions(folder) if d["id"] not in sent]
    out["again"] = _reanswered(root, folder, ledger, built) if unreviewed else []
    out["directing"] = [d["id"] for d in out["directions"]] + [a["id"] for a in out["again"]]
    # The checks the precheck would hold, untold to this session (652 R5).
    out["off_list"] = _off_list(root, folder, built, session) if unreviewed else []
    if gate and unreviewed and gate["current"] == "FAIL" and gate["fails"] > factory.GATE_FIXES:
        problems.append(
            f"the gate failed {gate['fails']} times in round {built}: exit {gate['exit']}"
        )
    # A park stands only in front of a gate still to run on this round's build (222 R6, R8).
    waiting = bool(unreviewed and gate and gate["current"] is None)
    park, park_why, out["park_stale"] = _park_state(root, folder, cfg, built, waiting, now)
    out["parked"] = park
    parks = {park_why} if park and park_why else set()
    problems += [park_why] if park_why else []
    out["reworked"] = factory.reworked(folder, built) if built else None
    out["settled"] = settled(rounds, last["round"] if last else 0)
    asked = [
        f"{role}: {c}"
        for role, r in (last["reviews"].items() if last else ())
        if r["verdict"] == "CHANGES"
        for c in r["changes"]
    ]
    out["repeats"] = [a for a in asked if a in out["settled"]]
    # With no base branch nothing is known to be touched, so nothing is called untouched.
    out["untouched"] = [a for a in asked if _untouched(root, a.split(": ", 1)[1], run["changed"])]
    # Kept apart as they're added, so a stop knows whether a mend alone can move it on: a missing
    # `## Evidence`, or verdict lines that disagree in the last round, each by the role that mends.
    mendable: dict[str, list[str]] = {}
    if built:
        report = folder / "build" / f"round-{built}.md"
        mendable["builder"] = factory.evidence.evidence_problems(root, folder, report, "builder")
    for r in rounds:
        for role in factory.evidence.RUNS_THE_CHANGE:
            reply = folder / "reviews" / f"round-{r['round']}" / f"{role}.md"
            if role in r["reviews"]:
                found = factory.evidence.evidence_problems(root, folder, reply, role)
                mendable.setdefault(role, []).extend(found)
    problems += [p for found in mendable.values() for p in found]
    # A last-round reply whose session couldn't run its commands for the machine's room (419 R8),
    # or with no verdict read, its lines disagreeing or none at all (301), or a CHANGES with no
    # change (419 R1).
    # A reply unrun by memory held outside the factory gets one fresh review instead of its mend
    # (468 R13): no problem, so the round reads `review` with the role missing.
    reruns = factory.outside_reruns(folder)
    for role in factory.run_records.REVIEWERS if last else ():
        rel = f"reviews/round-{last['round']}/{role}.md"
        reply = folder / rel
        if rel in run["unrun"] and reply.is_file():
            problem = factory.unrun_problem(rel, run["unrun"][rel])
            if factory.outside_unrun(run["unrun"][rel]) and (role, last["round"]) not in reruns:
                # `read_rounds()` gave it as a problem: the fresh review answers it instead.
                while problem in problems:
                    problems.remove(problem)
                continue
            mendable.setdefault(role, []).append(problem)
        elif factory.verdict_unread(reply):
            problem = factory.unread_problem(last["round"], role, "round", reply)
            mendable.setdefault(role, []).append(problem)
    # The arbiter's answers in the last round the script couldn't read, and the approver's
    # decision lines that disagree, or none at all (301): each its own agent's to give again.
    if last:
        path = folder / "reviews" / f"round-{last['round']}" / factory.run_records.VERIFIED
        _, wrong = factory.read_verified(
            path, last["round"], last["reviews"], None, last.get("trial")
        )
        if wrong:
            mendable["arbiter"] = wrong
    if decision_preamble(folder) or factory.unanswered(
        folder / "decision.md", factory.run_records.DECISION_RE
    ):
        mendable["approver"] = [factory.run_records.NO_DECISION]
    # A READY resting on an open default it may not carry to the landing: the approver's to give
    # again, a line it may give for each, or ESCALATE.
    unfollowed = (
        {u["id"] for u in factory.unfollowed_defaults(root, folder, ledger)}
        if decision == "READY"
        else set()
    )
    carried = [uncarried_text(i, why) for i, why in uncarried(folder, ledger, decision, unfollowed)]
    if carried:
        problems += carried
        mendable.setdefault("approver", []).extend(carried)
    # An ESCALATE with nothing the script reads for the person to decide: the approver's to give
    # again, each reason on its own line.
    if reasonless := unreasoned(folder, ledger, decision):
        problems += reasonless
        mendable.setdefault("approver", []).extend(reasonless)
    # Each role is mended once a round, then asked afresh once (264, `runs/mended`'s two kinds of
    # line): `owed` is every reply problem, `left` the roles with a mend left, `spent` those whose
    # mend is used and whose reask isn't. A role with both used is the person's to ship by hand.
    rnd = last["round"] if last else 0
    # An agent's edit of the person's ledger or the spec: the person's to restore, never mended.
    problems += factory.edit_problems(root, folder)
    # A session the person stopped (629): theirs to run again, behind the rerun's yes.
    problems += person_stop_problems(root, folder)
    # A register edited on the branch, which the landing would refuse: stopped before a gate or a
    # reviewer reads the round (412), the person's or the resumed builder's to put back.
    problems += register_problems(root, folder)
    owed = {role: found for role, found in mendable.items() if found}
    mends, reasks = factory.mended(folder), factory.reasked(folder)

    def key(role: str) -> tuple[str, int]:
        return role, built if role == "builder" else rnd

    left = [r for r in owed if key(r) not in mends]
    spent = [r for r in owed if key(r) in mends and key(r) not in reasks]
    replies = {p for found in owed.values() for p in found}
    out["reask"] = []
    if moved:
        problems.append(f"HEAD moved from {head} to {tip}: no agent may commit")
    if last and last["round"] > built:
        problems.append(f"reviews/round-{last['round']}/ has no build/round-{last['round']}.md")
    if problems:
        out["next"] = "stop"
        replied = set(problems) <= replies
        out["way"] = (
            "ship" if moved
            else "mend" if replied and left
            else "reask" if replied and spent
            else "hand" if replied
            else "parked" if set(problems) <= parks
            else "rerun"
        )  # fmt: skip
        if out["way"] == "mend":
            out["mend"] = left
        elif out["way"] == "reask":
            out["reask"] = spent
    elif out["pending"]:
        out["next"] = "decide"
    elif out["moving"]:
        out["next"] = "move"
    elif out["amending"]:
        out["next"] = "amend"
    elif out["rewriting"]:
        out["next"] = "rewrite"
    elif tier == 1 and not decision and (upgrade or factory.upgrade_answer(ledger)):
        # A record with the tier still 1 is an upgrade cut short: the same one, finished.
        out["next"] = "upgrade"
        out["upgrading"] = upgrade["decision"] if upgrade else factory.upgrade_answer(ledger)["id"]
    elif upgrade and upgrade["round"] > built and stage != "build" and not decision:
        out["next"], out["round"] = "spec", upgrade["round"]
        spec = folder / "spec.md"
        out["written"] = spec.is_file() and not factory._scaffold(spec.read_text(encoding="utf-8"))
    elif decision and stage == "build" and not prechecked(root, folder):
        # Its acceptance checks cleared before ready (308 R8): `precheck` runs them, or holds
        # them, and records an attempt on the build as it stands, after which this reads on.
        out["next"] = "precheck"
    elif decision and stage == "build":
        # The move to `stage: test` is a step the loop names (272), never one to remember; only
        # `stage` writes it, so a change still at `build` reads `handback` until it has run.
        out["next"] = "handback"
    elif decision:
        out["next"] = "done"
    elif restart and restart["round"] > built:
        out["next"], out["round"] = "build", restart["round"]
    elif upgrade and upgrade["round"] > built:
        out["next"], out["round"] = "build", upgrade["round"]
    elif built == 0:
        out["next"], out["round"] = "build", 1
    elif unreviewed and out["directing"] and not (gate and gate["current"] == "FAIL"):
        # A build no review has started on is sent the person's words first; a red gate's fix
        # carries them itself (273 R4, R6).
        out["next"], out["round"] = "direct", built
    elif unreviewed and out["off_list"]:
        # Rewritten before the gate and the review read them (652 R5); a red gate's fix with them.
        out["next"], out["round"] = "fix", built
    elif waiting and park and now < factory._stamp_time(park["retry"]):
        out["next"], out["round"] = "parked", built
    elif waiting:
        out["next"], out["round"] = "gate", built
    elif unreviewed and gate and gate["current"] == "FAIL":
        out["next"], out["round"] = "fix", built
    elif unreviewed:
        # A round only answers wrote is reviewed by the list its delta calls for (257).
        expected = (_docs_at(docs, built) or run["answered"].get(built) or run)["reviewers"]
        gone = {s["role"] for s in factory.left_out_of(root, folder, built)}
        out["next"], out["round"] = "review", built
        out["missing"] = [r for r in expected if r not in gone]
    elif not last["complete"]:
        out["next"], out["round"] = "review", last["round"]
        reading = _docs_at(docs, last["round"]) or run["answered"].get(last["round"])
        expected = (reading or run)["reviewers"]
        gone = {s["role"] for s in factory.left_out_of(root, folder, last["round"])}
        out["missing"] = [r for r in expected if r not in last["reviews"] and r not in gone]
        out["missing"] += factory.trial.missing(last)
    elif changes and last["verified"] is None:
        out["next"], out["round"] = "arbitrate", last["round"]
    elif (
        kept and not stuck and not untestable and (last["round"] - first + 1 < run["rounds"] or due)
    ):
        out["next"], out["round"] = "rework", last["round"]
    elif out["directing"]:
        # The approver reads a build that followed every direction (273 R4).
        out["next"], out["round"] = "direct", last["round"]
    else:
        out["next"], out["round"], out["exhausted"] = "approve", last["round"], exhausted
    # An agent's park stands in front of the step just chosen, never a gate (468 R8).
    if agent_park := _agent_park(root, folder, cfg):
        _read_agent_park(out, agent_park, problems, now)
    # The round's reading as an answer's round, at a review alone (257).
    out["answered"] = run["answered"].get(out["round"]) if out["next"] == "review" else None
    # The UI reviewers the round left out, their shots the base's (651 R14).
    out["panel"]["left_out"] = factory.left_out_of(root, folder, out["round"])
    # The cheap nits a rework is handed, the round's own (`cheap_nits()`), and the ones the round
    # after it reviews: none when it starts a restarted or upgraded run, which starts fresh.
    # The docs round's rework, and its review, hand no nits: its builder edits the kept docs alone.
    out["handed"] = []
    rnd = out["round"]
    prev = next((r for r in rounds if r["round"] == (rnd or 0) - 1), None)
    fresh = {(restart or {}).get("round"), (upgrade or {}).get("round")}
    out["docs_round"] = out["next"] == "rework" and due
    if docs:
        fresh.add(docs["round"])
    if out["next"] == "rework" and not out["docs_round"]:
        out["handed"] = [{"role": a, "text": b} for a, b in cheap_nits(last)]
    elif out["next"] == "review" and prev and prev["complete"] and rnd not in fresh:
        kept_before = (prev["verified"] or {}).get("kept")
        out["handed"] = [{"role": a, "text": b} for a, b in cheap_nits(prev)] if kept_before else []
    return out, None


def _docs_at(docs: dict | None, n: int | None) -> dict | None:
    """The docs round's reading (`factory.docs_round()`) when round `n` is it, else None."""
    return docs if docs and docs["built"] and docs["round"] == n else None


def _reanswered(root: Path, folder: Path, ledger: list[dict], built: int) -> list[dict]:
    """Each decided line the builder raised again in round `built`'s report (273 R6), as
    `{"id", "answer"}`, once each: none a vouched directed record of the round already names, so
    the builder is told an answer once a round and a third raise moves the run on."""
    record = factory.directed_path(folder, built)
    told = set(factory.read_directed(folder, built) or [])
    told = told if told and factory.vouched(root, folder, record) else set()
    source, found = f"builder round {built}", {}
    for where, kind, text, options, why, first, _ in factory.raised_decisions(folder):
        if where != source:
            continue
        named = factory.run_records.SUPERSEDES_RE.match(text) if kind == "default" else None
        alone = factory.run_records.SUPERSEDES_RE.match(first) if named else None
        text, first = (
            (named.group(2), alone.group(2) if alone else first) if named else (text, first)
        )
        d = factory.reraise_of(ledger, source, kind, text, first, options, why)
        if d is not None and d["id"] not in told:
            found.setdefault(d["id"], {"id": d["id"], "answer": d["answer"]})
    return list(found.values())


def _off_list(root: Path, folder: Path, built: int, session: int) -> list[dict]:
    """The checks round `built`'s vouched off-list record names (`factory.off_list_path()`, 652
    R5), each `{"name", "command", "why"}`, but those a vouched told line of the builder's session,
    from round `session` on, names by name and command: a restart's fresh session is told again.
    [] with no record, or one the ledger doesn't vouch for; a line that won't parse is skipped."""
    path = factory.off_list_path(folder, built)
    if not path.is_file() or not factory.vouched(root, folder, path):
        return []
    told_path = folder / factory.CHECKS_TOLD
    told = set()
    if factory.vouched(root, folder, told_path):
        for line in told_path.read_text(encoding="utf-8").splitlines():
            if (m := factory.TOLD_RE.match(line)) and int(m.group(1)) >= session:
                told.add(m.group(2))
    found = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            check = json.loads(line)
            name, command, why = str(check["name"]), str(check["command"]), str(check["why"])
        except (ValueError, TypeError, KeyError):
            continue
        if factory.check_digest(name, command) not in told:
            found.append({"name": name, "command": command, "why": why})
    return found


def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    """The first move the person answered whose requirement still stands unmoved in `spec.md`, as
    `{"decision", "requirement"}` (241 R9), and a problem for each move the spec can't place: a
    requirement its `## Requirements` doesn't hold, or holds twice (R10)."""
    spec = folder / "spec.md"
    items = factory.requirement_items(spec.read_text(encoding="utf-8") if spec.is_file() else "")
    moving, problems = None, []
    for d in factory.move_answers(ledger):
        req = factory.MOVE_ANSWER_RE.match(d["answer"]).group(1).upper()
        found = [x for x in items if x["id"] == req]
        if len(found) != 1:
            held = f"holds {req} {len(found)} times" if found else f"holds no {req}"
            problems.append(
                f"{d['id']} moves {req} to Verification, but spec.md's ## Requirements {held}: "
                "edit spec.md by hand, then rerun"
            )
        elif not found[0]["moved"] and moving is None:
            moving = {"decision": d["id"], "requirement": req}
    return moving, problems


def _amends(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    """The first requirement the person answered to add that `spec.md` doesn't hold yet (no item
    ends `(added by D<n>)`), as `{"decision", "words"}` (378 R11), and a problem for each one the
    spec can't take: a `## Requirements` with no item to add after."""
    spec = folder / "spec.md"
    items = factory.requirement_items(spec.read_text(encoding="utf-8") if spec.is_file() else "")
    amending, problems = None, []
    for d in factory.amend_answers(ledger):
        # Anywhere in the item, so one `rewrite` changed or dropped since is still added (517 R13).
        if any(factory.added_by(d["id"]) in x["text"] for x in items):
            continue
        if not items:
            problems.append(
                f"{d['id']} adds a requirement, but spec.md's ## Requirements holds no "
                "requirement item to add after: edit spec.md by hand, then rerun"
            )
        elif amending is None:
            amending = {"decision": d["id"], "words": d["words"]}
    return amending, problems


def _moved_text(text: str, requirement: str) -> tuple[str, str] | None:
    """The decision that moved `requirement` to Verification and the words `move_spec()` took
    there with it, its marks included, from its line in `## Verification`; None with no such
    line (517 R12, R13)."""
    pattern = re.compile(rf"^- {requirement} \(moved by (D\d+)\), the person's to check: (.*?)\s*$")
    for line in text.splitlines():
        if m := pattern.match(line):
            return m.group(1), m.group(2)
    return None


def _rewrites(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    """The first change or drop the person answered that `spec.md` doesn't show yet, as
    `{"decision", "requirement", "kind", "words"}` (517 R8), and a problem for each one the spec
    can't place (R12): a requirement its `## Requirements` doesn't hold, holds twice, or shows
    moved to Verification with the answer not made before the move. An answer is made once its
    requirement's last mark names it or a later decision, in `## Requirements` or, moved since,
    on its line in `## Verification`; a drop of a dropped requirement is made too (R11)."""
    spec = folder / "spec.md"
    text = spec.read_text(encoding="utf-8") if spec.is_file() else ""
    items = factory.requirement_items(text)
    rewriting, problems = None, []
    for d in factory.rewrite_answers(ledger):
        req, n = d["requirement"], int(d["id"][1:])
        verb = "changes" if d["kind"] == "change" else "drops"
        found = [x for x in items if x["id"] == req]
        if len(found) != 1:
            held = f"holds {req} {len(found)} times" if found else f"holds no {req}"
            problems.append(
                f"{d['id']} {verb} {req}, but spec.md's ## Requirements {held}: "
                "edit spec.md by hand, then rerun"
            )
            continue
        words = found[0]["text"]
        if found[0]["moved"]:
            moved = _moved_text(text, req)
            words = moved[1] if moved else ""
        marks = factory.rewrite_marks(words)
        if marks["decision"] and int(marks["decision"][1:]) >= n:
            continue
        if d["kind"] == "drop" and marks["kind"] == "drop":
            continue
        if found[0]["moved"]:
            problems.append(
                f"{d['id']} {verb} {req}, but spec.md shows {req} moved to Verification: "
                "edit spec.md by hand, then rerun"
            )
        elif rewriting is None:
            rewriting = {k: d[k] for k in ("requirement", "kind", "words")}
            rewriting = {"decision": d["id"], **rewriting}
    return rewriting, problems


def park_problem(park: dict) -> str:
    """The problem a park past its deadline is, naming what it waited on and who held it."""
    return (
        f"parked past its deadline {park['deadline']}: {park['resource']} is still held by "
        f"{park['holder']} after {park['attempts']} attempts"
    )


def _park_state(
    root: Path, folder: Path, cfg: dict, built: int, waiting: bool, now: datetime
) -> tuple[dict | None, str | None, bool]:
    """The park in front of round `built`'s gate (222 R6, R8), as `(park, problem, stale)`: no
    record is `(None, None, False)`; one that won't read, or that the records ledger doesn't vouch
    for, a problem and never a wait; one for another round, or with no gate still to run on this
    build (`waiting`), stale, passed over; else the park, its deadline cut to the base branch's
    (`run_records.capped_park()`) and `expired` once `now` reaches it, when it is a problem
    too."""
    path = folder / factory.run_records.PARKED
    if not path.is_file():
        return None, None, False
    rel = factory.run_records.PARKED.as_posix()
    try:
        park = factory.run_records.read_park(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        park = None
    if park is None or not factory.vouched(root, folder, path):
        return None, f"{rel} isn't a park record the script wrote: remove it, then rerun", False
    if park["step"] == "agent":
        # An agent's park (468) stands in front of the step `loop_state()` names, read once that
        # step is known (`_agent_park()`), never in front of a gate.
        return None, None, False
    if park["round"] != built or not waiting:
        return None, None, True
    park = factory.run_records.capped_park(park, cfg["park"]["deadline"])
    park["expired"] = now >= factory._stamp_time(park["deadline"])
    return park, park_problem(park) if park["expired"] else None, False


def _agent_park(root: Path, folder: Path, cfg: dict) -> dict | None:
    """The vouched `agent` park in the folder (468 R8), its deadline cut to the base branch's
    (`run_records.capped_park()`), or None: none, a gate's, or one `_park_state()` already
    gives as a problem."""
    path = folder / factory.run_records.PARKED
    try:
        park = factory.run_records.read_park(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        return None
    if park is None or park["step"] != "agent" or not factory.vouched(root, folder, path):
        return None
    return factory.run_records.capped_park(park, cfg["park"]["deadline"])


def _read_agent_park(out: dict, park: dict, problems: list[str], now: datetime) -> None:
    """Fold an agent park into the step `loop_state()` chose (468 R8): in front of a step that
    starts a session (`factory.TASK_STEP`'s) for its own round, `parked` until its retry and the
    step itself from then, and past its deadline a stop whose way is `parked`; in front of any
    other step but a stop, or for another round, stale. A stop already chosen leaves it be."""
    if out["next"] == "stop":
        return
    if out["next"] not in factory.TASK_STEP.values() or out["round"] != park["round"]:
        out["park_stale"] = True
        return
    park["expired"] = now >= factory._stamp_time(park["deadline"])
    if park["expired"]:
        problems.append(park_problem(park))
        out.update(next="stop", way="parked", parked=park)
    elif now < factory._stamp_time(park["retry"]):
        out.update(next="parked", parked=park)


def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
    """Why the last round ends the run's rework with rounds still left, from round files alone:
    `stuck`, each `role: change` its arbiter kept that it kept in the round before too, when that
    round is in this run (at or after `first`, so a restart or an upgrade starts fresh); and
    `untestable`, its builder report's `- UNTESTABLE:` lines. Each only once the round is complete
    and verified, or passed with nothing to verify; empty otherwise."""
    last = rounds[-1] if rounds else None
    changes = last and any(v["verdict"] == "CHANGES" for v in last["reviews"].values())
    if not last or not last["complete"] or (changes and last["verified"] is None):
        return [], []
    prev = next((r for r in rounds if r["round"] == last["round"] - 1), None)
    before = set()
    if prev and prev["round"] >= first and prev["verified"]:
        before = {(k["role"], k["change"]) for k in prev["verified"]["kept"]}
    kept = (last["verified"] or {"kept": []})["kept"]
    stuck = [f"{k['role']}: {k['change']}" for k in kept if (k["role"], k["change"]) in before]
    report = folder / "build" / f"round-{last['round']}.md"
    lines = report.read_text(encoding="utf-8").splitlines() if report.is_file() else []
    untestable = [m.group(1) for m in map(factory.run_records.UNTESTABLE_RE.match, lines) if m]
    # A requirement the person already moved to Verification (241 R16), or dropped (517 R13),
    # stops nothing.
    spec = folder / "spec.md"
    text = spec.read_text(encoding="utf-8") if spec.is_file() else ""
    items = factory.requirement_items(text)
    gone = {item["id"] for item in items if item["moved"] or item["dropped"]}
    untestable = [u for u in untestable if (u.split(":", 1)[0].split() or [""])[0] not in gone]
    return stuck, untestable


def cheap_nits(r: dict) -> list[tuple[str, str]]:
    """Round `r`'s nits weighed `S` and `med`, worth fixing before the commit that found them, as
    `(role, text)`, each once, in `REVIEWERS` order: what a rework of the round is handed."""
    return list(dict.fromkeys(
        (role, n["text"])
        for role in factory.run_records.REVIEWERS if role in r["reviews"]
        for n in r["reviews"][role].get("nits") or []
        if (n["cost"], n["value"]) == ("S", "med")
    ))  # fmt: skip


def read_gate(folder: Path, n: int) -> dict | None:
    """`build/round-<N>.gate.md` as its attempts, oldest first, each its verdict and the build it
    ran on, or None when the gate never ran on round `n`."""
    return factory.read_gate_file(factory.gate_path(folder, n))


def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:
    """The gate as it stands for round `built`'s build, or None and why there is no gate: the
    command, its fails so far this round, and the last attempt's verdict when it ran on this
    build exactly (`current`), else None, which calls for a fresh attempt: the code as it stands
    (`factory.build_hash()`, 644), and for a red one the round's report too, so a fix is always
    gated again."""
    base = factory._base(root)
    command = factory._base_check(root, base) if base else None
    if command is None:
        return None, "the base branch's .sdlc/config.toml has no [commands] check"
    record = read_gate(folder, built) or {"attempts": [], "fails": 0}
    last = record["attempts"][-1] if record["attempts"] else None
    current = None
    if last:
        red = last["verdict"] != "PASS"
        report = factory.round_report(folder, built) if red else None
        if last["build"] == factory.build_hash(root, report):
            current = last["verdict"]
    out = {"command": command, "round": built, "fails": record["fails"], "current": current}
    return out | {"exit": last["exit"] if last else None}, None
