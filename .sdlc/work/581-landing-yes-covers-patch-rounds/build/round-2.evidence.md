# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9ea45a85-bffb-4f69-9d47-584151546b56
Task: rework

### Call 1

Command:
    cat .sdlc/work/581-landing-yes-covers-patch-rounds/reviews/round-1/verified.md | head -80
Exit: 0
Output:
    - KEPT: security: C1: plugins/factory/scripts/patch_round.py:528: In a train round, `_reply_current()` checks only the vouched `<role>.build`, and `read_verified()` reads `verified.md` unvouched. `watched_texts()` guards only `WATCHED`, whi
    - KEPT: docs: C2: AGENTS.md:417-425: The diff deleted the hook's description. `factory.py` still prints `prompts/orienting.md` (around line 8362), and `HEAD` has the sentence, so the deletion is a stale revert. Restore it and keep the new 5
    - KEPT: docs: C3: plugins/factory/README.md:237: The train bullet's `patches in place a change the gate found at fault…` line and the put-back sentence (`--eject` refuses) are over-long, with a hard line break lost. This is wrap only, so re

    ## Notes
    I read `_train_verdicts()`, `_reply_current()`, `record_review_build()` and the `patch-fix` and `patch-arbitrate` prompt code in `patch_round.py`. I read `watched_texts()` in `factory.py`, and the `AGENTS.md` and `README.md` diffs. I ran no

    - **C1:** I did not trace the flake path end to end through the `gate` prompt part. The unguarded `reviews/` and the unvouched `verified.md` are confirmed in the code.
    - **C3:** Some long lines in the README diff are table rows, which are fine. Only the two prose lines need rewrapping.

### Call 2

Command:
    for h in "**The factory: " "**Autopilot: " "**Closing: "; do awk -v h="$h" 'index($0,h)==1{f=1} f&&/^$/{print h, n, c; exit} f{n++; c+=length($0)}' AGENTS.md; done; grep -n "MAP_BLOCK_LINES =" tests/test_feature_map.py
Exit: 0
Output:
    **The factory:  30 2915
    **Autopilot:  21 1948
    **Closing:  21 1944
    370:MAP_BLOCK_LINES = 30

### Call 3

Command:
    grep -n "NO_PATCH_AUTOPILOT" -B1 -A2 AGENTS.md
Exit: 0
Output:
    444-requirement, runs cases, reasks an agent, starts a session on Fable, opens or steps a patch
    445:round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses.
    446-It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
    447-irreversible` and `sensitive`) or the running plugin's own code whatever `guards` says

### Call 4

Command:
    python3 - <<'EOF'
    import subprocess, textwrap
    p='AGENTS.md'
    head=subprocess.run(["git","show","HEAD:"+p],capture_output=True,text=True).stdout.split("\n")
    cur=open(p).read().split("\n")
    def block(ls, h):
        s=next(i for i,l in enumerate(ls) if l.startswith(h))
        e=s
        while ls[e+1].strip(): e+=1
        return s,e
    hs,he=block(head,"**The factory: `plugins/factory/`.**"); cs,ce=block(cur,"**The factory: `plugins/factory/`.**")
    cur[cs:ce+1]=head[hs:he+1]
    s,e=block(cur,"**Autopilot: `scripts/autopilot.py`.**")
    k=next(i for i in range(s,e+1) if cur[i].startswith("round (`NO_PATCH_AUTOPILOT`)"))
    # rewrap from k to the end of the sentence-bearing lines until wrapped tail realigns: reflow k..k+1
    seg=" ".join(l.strip() for l in cur[k:k+2])
    a="round (`NO_PATCH_AUTOPILOT`),"
    b=("round (`NO_PATCH_AUTOPILOT`: a person's or an auto train patches in place, halting on a fourth "
       "round, a loop or changed terms, 581),")
    assert seg.count(a)==1
    seg=seg.replace(a,b)
    cur[k:k+2]=textwrap.wrap(seg,100,break_long_words=False,break_on_hyphens=False)
    open(p,'w',newline="\n").write("\n".join(cur))
    EOF
    git diff AGENTS.md; awk 'index($0,"**Autopilot: ")==1{f=1} f&&/^$/{print n; exit} f{n++}' AGENTS.md
Exit: 0
Output:
    diff --git a/AGENTS.md b/AGENTS.md
    index cb37a75a..a419e342 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -442,8 +442,9 @@ its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and `person` t
     into either, `→ decided by autopilot:` on the ledger (`DECIDED_AUTOPILOT`, never `DECIDED`), and
     `opened_by: autopilot` on an intent. It never upgrades a change, moves, changes or drops a
     requirement, runs cases, reasks an agent, starts a session on Fable, opens or steps a patch
    -round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses.
    -It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
    +round (`NO_PATCH_AUTOPILOT`: a person's or an auto train patches in place, halting on a fourth
    +round, a loop or changed terms, 581), marks a change urgent or runs a check the read-only list
    +refuses. It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
     irreversible` and `sensitive`) or the running plugin's own code whatever `guards` says
     (`own_paths()`), and ends a run whose own code changes under it (`code_changed()`). Its budgets,
     its limits and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`. Its docstring and
    22

### Call 5

Command:
    git diff -U0 plugins/factory/README.md | grep "^+" | grep -v "^+++" | awk 'length($0)>101 && $0 !~ /^\+\|/ {print length($0)": "substr($0,1,90)}'
Exit: 0
Output:
    145: +  or whose landing review kept changes, as your yes approved, runs each change's acceptan
    160: +  `--eject` refuses and `--stop` says so, the branch left where it was); a done patch rou

### Call 6

Command:
    grep -n "or whose landing review kept changes, as your yes approved\|\`--eject\` refuses and \`--stop\` says so" plugins/factory/README.md
Exit: 0
Output:
    238:  or whose landing review kept changes, as your yes approved, runs each change's acceptance checks again as stacked while its `checks.md` is the
    298:  `--eject` refuses and `--stop` says so, the branch left where it was); a done patch round on it is amended into that commit (`Patched (patch-<k>): …`) when

### Call 7

Command:
    sed -n 230,248p plugins/factory/README.md; echo ----; sed -n 290,305p plugins/factory/README.md
Exit: 0
Output:
      build, acceptance checks that ran out of time as stacked, checks changed since your yes that the
      script's read-only list and the approver haven't both cleared, a refused push, a deploy that
      stopped, a command or agent that fails), naming
    ----
      lines. A change ejected because its landing review kept changes is built again by
      a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
      never clear until a done patch round names them (an `unbuilt` signal). The same holds
      for an answer the build doesn't follow, a fix an earlier landing carried
      (`runs/land-fix-carried`), a running patch round, whose signal says to wait for it, and one that
      stopped. A train that ejects or stops a
      change puts it back at its commit as it was before the train, its landing records back in its
      folder and the code of each round the train patched carried onto it (where that won't apply,
      `--eject` refuses and `--stop` says so, the branch left where it was); a done patch round on it is amended into that commit (`Patched (patch-<k>): …`) when
      the next train names `commit` for it, before the train records its pre-train commit, so a later
      put-back keeps it. A train state written before this held a fix the landing no longer makes:
      its reading stops, naming it, and `train --stop` carries it for a patch round. A
      landing command's refusal (a stray file, a refused commit) stops the train at that change; a
      rerun after you fix the cause in its worktree goes on at the step that refused, with no
      ejection and no new question, and a rerun with nothing in its worktree changed reads it as an
      ejection, saying so, and leaves the change out. Answer

### Call 8

Command:
    python3 - <<'EOF'
    import textwrap
    p='plugins/factory/README.md'
    ls=open(p).read().split("\n")
    for start in ("  or whose landing review kept changes, as your yes approved,", "  `--eject` refuses and `--stop` says so, the branch left where it was);"):
        i=next(j for j,l in enumerate(ls) if l.startswith(start))
        w=textwrap.wrap(ls[i].strip(),98,break_long_words=False,break_on_hyphens=False)
        ls[i:i+1]=["  "+x for x in w]
    open(p,'w',newline="\n").write("\n".join(ls))
    EOF
    sed -n 237,241p plugins/factory/README.md; grep -n "^  \`--eject\` refuses and" -A2 plugins/factory/README.md
Exit: 0
Output:
      step itself and starts the landing's agents, patches in place a change the gate found at fault
      or whose landing review kept changes, as your yes approved, runs each change's acceptance checks
      again as stacked while its `checks.md` is the
      one your yes covered (told the commit below the change's own as `SDLC_BASE`), runs the base
      branch's `[commands] build` once at the tip when a change
    299:  `--eject` refuses and `--stop` says so, the branch left where it was); a done patch round on it is
    300-  amended into that commit (`Patched (patch-<k>): …`) when
    301-  the next train names `commit` for it, before the train records its pre-train commit, so a later

### Call 9

Command:
    git diff -U0 plugins/factory/README.md AGENTS.md | grep "^+" | grep -v "^+++" | awk 'length($0)>101 && $0 !~ /^\+\|/ {print length($0)": "substr($0,1,90)}'
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    grep -n "^def _vouch\|^def vouched\|^def vouch" -A25 plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    5523-    try:
    5524-        want = json.loads(_ledger_line(folder.name, record, text))
    5525-        lines = (where / run_records.RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
    5526-    except (OSError, UnicodeDecodeError, ValueError):
    5527-        return False
    5528-    for line in lines:
    5529-        try:
    5530-            if json.loads(line) == want:
    5531-                return True
    5532-        except ValueError:
    5533-            continue
    5534-    return False
    5535-
    5536-
    5537-def ever_vouched(root: Path, folder: Path, record: str) -> bool:
    5538-    """Whether the records ledger ever vouched for a version of `record` (its POSIX path from
    5539-    change `folder`): a script's line naming both, never a person's-write row (`from`), so a
    5540-    record the script never removes that is now gone was removed by someone else (421). False
    5541-    without a ledger; a line that won't parse is skipped."""
    5542-    where = _slot_dir(root)

### Call 11

Command:
    sed -n 520,575p plugins/factory/scripts/patch_round.py; grep -n "record_review_build\|review_build" plugins/factory/scripts/factory.py
Exit: 0
Output:
        k, built = read
        path = factory.patch_path(folder, k, "reviews") / f"{role}.build"
        text = built + "\n"
        try:
            factory._vouch(root, folder, path, text)
        except OSError as e:
            return f"couldn't vouch for {path.relative_to(folder).as_posix()}: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return None


    def train_round_reviewers(
        cause: str | None, kept: list[dict], paths: list[str], due: bool, docs: list[str],
        docs_joins: bool, full: list[str],
    ) -> list[str]:  # fmt: skip
        """The reviewers of a round a landing train opened (581 R7), in `REVIEWERS` order, from its
        `cause`, its `kept` lines (`{round, role, change}`), its `paths`, whether `patch_review_due()`
    11242:        reading = patch_round.review_build(root, folder) if task == "patch-review" else None
    11290:    if reading and (why := patch_round.record_review_build(root, folder, role, reading)):

### Call 12

Command:
    sed -n 11225,11310p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return emit({**out, "problem": why}, 1)
        # A round only answers wrote is recorded, so its review reads what they changed (257).
        if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
        # The directions and answers the prompt carried, recorded for the round the reply went to,
        # so the session is never sent them again (273 R3); words written mid-session wait.
        sent = state.get("directing") or []
        m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
        if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent
        # What the session ran, from its own stream, beside the reply that owes evidence for it: a
        # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
        if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
            out["evidence"] = evidence._record_evidence(
                root, folder, target, session, task, calls, replaced
            )
        # Whether a reviewer's session could run its commands, from its own stream: its line in
        # `runs/unrun` dropped, and added only when this run's session couldn't (419 R7).
        if role in run_records.REVIEWERS and task in (*reviewing, "mend", "land-mend"):
            why = unrun_reply(calls, reply)

### Call 13

Command:
    sed -n 464,520p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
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
            verified, wrong = factory.read_verified(
                where / factory.run_records.VERIFIED, k, reviews, rel
            )
            if verified is None:
                return {**out, "next": "arbitrate"}

### Call 14

Command:
    grep -n "^def .*hash\|^def _sha\|hashlib.sha256" plugins/factory/scripts/factory.py | head; grep -n "^import\|^from" plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    1684:    return hashlib.sha256(changed.encode("utf-8")).hexdigest()
    2156:    return hashlib.sha256(canon.encode("utf-8")).hexdigest()
    5298:def _tree_hashes(root: Path, base: str) -> dict[str, str]:
    5305:        found[p] = hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else "deleted"
    5309:def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    5360:def build_hash(folder: Path, n: int) -> str:
    5363:    digest = hashlib.sha256()
    5465:    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()
    5715:        digest = hashlib.sha256(was).hexdigest() if was is not None else "missing"
    5773:            held = hashlib.sha256((folder / copy).read_bytes()).hexdigest() if copy else None
    36:from __future__ import annotations
    38:import hashlib
    39:import os
    40:import re
    41:from pathlib import Path

### Call 15

Command:
    sed -n 5460,5466p plugins/factory/scripts/factory.py; grep -n "def test_a_fix_after_a_review_reviews_again" -A30 tests/test_train.py | head -40; grep -n "record_review_build\|\.build\"" tests/*.py tests/train_driver.py | head -20
Exit: 0
Output:
    6988-    assert checks[0]["roles"] and checks[1]["roles"] == checks[0]["roles"], checks
    6989-    assert checks[1]["gate"] is True, "the fixed build gated afresh"
    6990-    assert calls == ["patch-build", "patch-fix"]
    6991-
    6992-
    6993-@needs_uv
    6994-def test_a_done_round_is_amended_then_the_stack_moves(tmp_path, capsys) -> None:
    6995-    """581 R9: while change 2's train round runs, or is done and not yet amended, every reading
    6996-    names change 2's round; `patch-end` amends it into the landing commit, change 3 restacks on
    6997-    the new commit next, and the tip's old red reads for no stacked commit: the new tip is gated
    tests/test_evals.py:94:    assert out["unset"] == ["commands.build", "commands.scan"]
    tests/test_modules.py:299:    "review_build", "record_review_build", "done_record",
    tests/test_patch_round.py:762:        assert factory.patch_round.record_review_build(root, folder, role, read) is None
    tests/test_readiness.py:349:    assert out["unset"] == ["commands.build", "commands.scan"]
    tests/test_skills.py:140:        "commands.build",
    tests/test_skills.py:207:        "commands.build",
    tests/test_surface.py:408:    assert ("skill", "sdlc:ship") in readers["commands.build"]
    tests/test_surface.py:430:    for key in ("git.base", "git.push", "commands.build"):
    tests/train_driver.py:247:            assert factory.patch_round.record_review_build(tree, folder, role, read) is None
    tests/train_driver.py:247:            assert factory.patch_round.record_review_build(tree, folder, role, read) is None

### Call 16

Command:
    sed -n 200,300p tests/train_driver.py; sed -n 740,800p tests/test_patch_round.py
Exit: 0
Output:
        target.write_text("- DROPPED: code: src/a.py:1: say why\n", encoding="utf-8")
        assert _verdicts(root, capsys)["next"] == "done"
        target.write_text("- KEPT: code: src/a.py:1: say why\n", encoding="utf-8")
        v = _verdicts(root, capsys, record=True)
        assert (v["next"], v["kept"], v["recorded"]) == ("done", ["code: src/a.py:1: say why"], True)
        done = factory.patch_path(folder, 1, "done").read_text(encoding="utf-8").splitlines()
        assert "KEPT: patch-1: code: src/a.py:1: say why" in done, done
        assert any(line.startswith("DONE-TREE: ") for line in done), done
        # Put back with the line unbuilt, the next round is offered it until a done round names it.
        asks = factory.patch_asks(root, folder)
        kept = factory.patch_round.patch_kept(root, folder, asks)
        assert "patch-1: code: src/a.py:1: say why" in kept, kept


    @pytest.mark.parametrize("change", ["sensitive", "close", "cases", "ledger", "raised"])
    def test_a_patch_that_changes_the_terms_stops(
        tmp_path, capsys, terms, no_evidence_check, change
    ) -> None:
        """581 R13: a train round whose build shows a term the landing didn't (a sensitive path, a
        close key its config sets, a skill's case in scope, an open line in decisions.md, a decision

### Call 17

Command:
    sed -n 11310,11360p plugins/factory/scripts/factory.py; grep -n "def _record_evidence" -A30 plugins/factory/scripts/evidence.py | grep -n "write_text\|target" | head
Exit: 0
Output:
        "agent",
        "run one agent session for a step, and file its reply",
        arg("id", nargs="?", help="the change; none for autopilot's wave and intent"),
        arg("--task", choices=[*TASKS, *AUTOPILOT_TASKS], required=True),
        arg("--seed", help="the seed an intent is drafted for, for --task intent"),
        arg("--role", choices=[*run_records.REVIEWERS, "builder", "approver", "arbiter", "resolver"]),
        arg("--decision", help="the decided ledger id, for --task decided"),
        arg("--revise", help="the person's revision in decisions.md (R1), for spec"),
        arg("--recheck", action="store_true", help="send a spec draft back once"),
    )
    def cli_agent(root: Path, args) -> int:
        if args.task in AUTOPILOT_TASKS:
            if args.id:
                raise UsageError(f"--task {args.task} is autopilot's, about no change: drop the id")
    4:265-    target: Path,
    16:277-            path = write_evidence_record(root, folder, target, session, task, calls, replaced)
    20:281-            _note_unrecorded(root, folder, target, None)
    22:283-    _note_unrecorded(root, folder, target, problem)
    26:287-def _note_unrecorded(root: Path, folder: Path, target: Path, why: str | None) -> None:
    27:288-    """`UNRECORDED` with the reply at `target`'s line dropped, and, when `why` is given, its line

### Call 18

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    a='''def _reply_current(root: Path, folder: Path, where: Path, role: str, built: str) -> bool:
        """Whether a train round's `role` replied for the build as it stands (581 R6): its reply is
        there, and the build its session started on, `<role>.build`, vouched, is `built`."""
        mark = where / f"{role}.build"
        if not (where / f"{role}.md").is_file() or not factory.vouched(root, folder, mark):
            return False
        return mark.read_text(encoding="utf-8").strip() == built
    '''
    b='''def _reply_current(root: Path, folder: Path, where: Path, name: str, built: str) -> bool:
        """Whether a train round's reply `<name>.md` (a reviewer's, or the arbiter's `verified`) is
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
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''def record_review_build(root: Path, folder: Path, role: str, read: tuple[int, str]) -> str | None:
        """A train round's reviewer's reply, written: the build it read as its session started
        (`review_build()`, 581 R6) in `reviews/patch-<k>/<role>.build`, vouched before it is written,
        so the reply counts only for that build. Why it couldn't, or None."""
        k, built = read
        path = factory.patch_path(folder, k, "reviews") / f"{role}.build"
        text = built + "\\n"
    '''
    b='''def record_review_build(root: Path, folder: Path, reply: Path, read: tuple[int, str]) -> str | None:
        """A train round's `reply` (a reviewer's `<role>.md`, a mend of it, or the arbiter's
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
        text = f"{built}\\n{factory._record_digest(said)}\\n"
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    if any(r["verdict"] == "CHANGES" and r["changes"] for r in reviews.values()):
            rel = f"reviews/patch-{k}/{factory.run_records.VERIFIED}"
            verified, wrong = factory.read_verified(
                where / factory.run_records.VERIFIED, k, reviews, rel
            )
            if verified is None:
                return {**out, "next": "arbitrate"}
    '''
    b='''    if any(r["verdict"] == "CHANGES" and r["changes"] for r in reviews.values()):
            rel = f"reviews/patch-{k}/{factory.run_records.VERIFIED}"
            # Only the arbiter's reply as the script wrote it, for this build, is weighed (581 R8).
            if not _reply_current(root, folder, where, Path(factory.run_records.VERIFIED).stem, built):
                return {**out, "next": "arbitrate"}
            verified, wrong = factory.read_verified(
                where / factory.run_records.VERIFIED, k, reviews, rel
            )
            if verified is None:
                return {**out, "next": "arbitrate"}
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)

    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''        # A train round's reviewer reads the build as it stands now (581 R6).
            reading = patch_round.review_build(root, folder) if task == "patch-review" else None
    '''
    b='''        # A train round's reviewer, mend of one or arbiter reads the build as it stands now (581
            # R6, R8): its reply is recorded for that build, as written.
            judging = task in ("patch-review", "patch-arbitrate") or (
                task == "patch-mend" and role != "builder"
            )
            reading = patch_round.review_build(root, folder) if judging else None
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    # The reply counts only for the build its session read (581 R6).
        if reading and (why := patch_round.record_review_build(root, folder, role, reading)):
    '''
    b='''    # The reply counts only for the build its session read, as written here (581 R6).
        if reading and (why := patch_round.record_review_build(root, folder, target, reading)):
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts && uv run --group dev ruff format --check plugins/factory/scripts
Exit: 0
Output:
    All checks passed!
    10 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 19

Command:
    python3 - <<'EOF'
    p='tests/train_driver.py'
    s=open(p).read()
    a='''            assert factory.patch_round.record_review_build(tree, folder, role, read) is None
    '''
    b='''            assert factory.patch_round.record_review_build(tree, folder, reply, read) is None
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''            lines = [f"- DROPPED: {c}" for c in asked_]
                (factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED).write_text(
                    "\\n".join(lines) + "\\n", encoding="utf-8"
                )
    '''
    b='''            lines = [f"- DROPPED: {c}" for c in asked_]
                (factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED).write_text(
                    "\\n".join(lines) + "\\n", encoding="utf-8"
                )
            # As `cmd_agent` records the arbiter's reply, for the build it weighed (581 R8).
            verified = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
            read = factory.patch_round.review_build(tree, folder)
            assert factory.patch_round.record_review_build(tree, folder, verified, read) is None
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''            _recorded(reply)
                with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
    '''
    b='''            _recorded(reply)
                if role != "builder":
                    read = factory.patch_round.review_build(tree, folder)
                    assert factory.patch_round.record_review_build(tree, folder, reply, read) is None
                with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)

    p='tests/test_patch_round.py'
    s=open(p).read()
    a='''        (where / f"{role}.md").write_text(text, encoding="utf-8")
            assert factory.patch_round.record_review_build(root, folder, role, read) is None
    '''
    b='''        (where / f"{role}.md").write_text(text, encoding="utf-8")
            assert factory.patch_round.record_review_build(root, folder, where / f"{role}.md", read) is None


    def _arbitrated(root: Path, text: str) -> Path:
        """The arbiter's `verified.md` for round 1, as `cmd_agent` writes and records it (581 R8)."""
        folder = _folder(root)
        target = factory.patch_path(folder, 1, "reviews") / factory.run_records.VERIFIED
        target.write_text(text, encoding="utf-8")
        read = factory.patch_round.review_build(root, folder)
        assert factory.patch_round.record_review_build(root, folder, target, read) is None
        return target
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    target.write_text("- DROPPED: code: src/a.py:1: say why\\n", encoding="utf-8")
        assert _verdicts(root, capsys)["next"] == "done"
        target.write_text("- KEPT: code: src/a.py:1: say why\\n", encoding="utf-8")
        v = _verdicts(root, capsys, record=True)
    '''
    b='''    _arbitrated(root, "- DROPPED: code: src/a.py:1: say why\\n")
        assert _verdicts(root, capsys)["next"] == "done"
        _arbitrated(root, "- KEPT: code: src/a.py:1: say why\\n")
        v = _verdicts(root, capsys, record=True)
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format tests/train_driver.py tests/test_patch_round.py && uv run --group dev ruff check tests/train_driver.py tests/test_patch_round.py
Exit: 0
Output:
    1 file reformatted, 1 file left unchanged
    All checks passed!
    [This command modified 2 files you've previously read: tests/test_patch_round.py, tests/train_driver.py. Call Read before editing.]

### Call 20

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    a='''@pytest.mark.parametrize("change", ["sensitive", "close", "cases", "ledger", "raised"])
    def test_a_patch_that_changes_the_terms_stops('''
    b='''def test_a_reply_rewritten_after_its_record_counts_for_nothing(
        tmp_path, capsys, terms, no_evidence_check
    ) -> None:
        """581 R6, R8: a train round's reply counts only as the script wrote it. A reviewer's reply
        rewritten after its record (a builder turning `CHANGES` into `PASS`) reads as missing, so the
        reviewer is asked again; an arbiter's `verified.md` the script didn't record, or one rewritten
        after it did, is weighed by the arbiter again."""
        root = _ready(tmp_path)
        folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
        v = _verdicts(root, capsys)
        _reviewed(root, capsys, v["missing"], {"code": "src/a.py:1: say why"})
        assert _verdicts(root, capsys)["next"] == "arbitrate"
        where = factory.patch_path(folder, 1, "reviews")
        (where / "code.md").write_text("VERDICT: PASS\\n", encoding="utf-8")
        v = _verdicts(root, capsys)
        assert (v["next"], v["missing"]) == ("check", ["code"]), v
        _reviewed(root, capsys, ["code"], {"code": "src/a.py:1: say why"})
        verified = where / factory.run_records.VERIFIED
        verified.write_text("- DROPPED: code: src/a.py:1: say why\\n", encoding="utf-8")
        assert _verdicts(root, capsys)["next"] == "arbitrate", "a verdict the script never recorded"
        _arbitrated(root, "- KEPT: code: src/a.py:1: say why\\n")
        v = _verdicts(root, capsys)
        assert (v["next"], v["kept"]) == ("done", ["code: src/a.py:1: say why"]), v
        verified.write_text("- DROPPED: code: src/a.py:1: say why\\n", encoding="utf-8")
        assert _verdicts(root, capsys)["next"] == "arbitrate", "a verdict rewritten after its record"


    @pytest.mark.parametrize("change", ["sensitive", "close", "cases", "ledger", "raised"])
    def test_a_patch_that_changes_the_terms_stops('''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format tests/test_patch_round.py && uv run --group dev ruff check tests/test_patch_round.py && uv run --group dev pytest -q tests/test_patch_round.py
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
    .........................................                                [100%]
    41 passed in 11.97s
    [This command modified 1 file you've previously read: tests/test_patch_round.py. Call Read before editing.]

### Call 21

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_reply_rewritten_after_its_record_counts_for_nothing
Exit: 1
Output:
            after it did, is weighed by the arbiter again."""
            root = _ready(tmp_path)
            folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
            v = _verdicts(root, capsys)
            _reviewed(root, capsys, v["missing"], {"code": "src/a.py:1: say why"})
            assert _verdicts(root, capsys)["next"] == "arbitrate"
            where = factory.patch_path(folder, 1, "reviews")
            (where / "code.md").write_text("VERDICT: PASS\n", encoding="utf-8")
            v = _verdicts(root, capsys)
    >       assert (v["next"], v["missing"]) == ("check", ["code"]), v
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'done', 'why': None, ...}
    E       assert ('done', []) == ('check', ['code'])
    E
    E         At index 0 diff: 'done' != 'check'
    E         Use -v to get more diff

    tests/test_patch_round.py:823: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_a_reply_rewritten_after_its_record_counts_for_nothing
    1 failed in 0.51s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_reply_rewritten_after_its_record_counts_for_nothing
Exit: 1
Output:
            _reviewed(root, capsys, v["missing"], {"code": "src/a.py:1: say why"})
            assert _verdicts(root, capsys)["next"] == "arbitrate"
            where = factory.patch_path(folder, 1, "reviews")
            (where / "code.md").write_text("VERDICT: PASS\n", encoding="utf-8")
            v = _verdicts(root, capsys)
            assert (v["next"], v["missing"]) == ("check", ["code"]), v
            _reviewed(root, capsys, ["code"], {"code": "src/a.py:1: say why"})
            verified = where / factory.run_records.VERIFIED
            verified.write_text("- DROPPED: code: src/a.py:1: say why\n", encoding="utf-8")
    >       assert _verdicts(root, capsys)["next"] == "arbitrate", "a verdict the script never recorded"
    E       AssertionError: a verdict the script never recorded
    E       assert 'done' == 'arbitrate'
    E
    E         - arbitrate
    E         + done

    tests/test_patch_round.py:827: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_a_reply_rewritten_after_its_record_counts_for_nothing
    1 failed in 0.64s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_reply_rewritten_after_its_record_counts_for_nothing
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.96s

### Call 24

Command:
    grep -n "_claude\"\|cmd_agent" tests/test_patch_round.py | head; grep -n "def _train_round\|def _ready\|def _verdicts\|def _folder\|def _report" -A12 tests/test_patch_round.py | head -80
Exit: 0
Output:
    71-
    72-@pytest.fixture
    73-def no_evidence_check(monkeypatch):
    74-    """The evidence judge, which reads a session's own stream, stood in for: every reply holds."""
    75-    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
    76-
    --
    733:def _train_round(root: Path, capsys, cause: str = "review", kept: tuple[str, ...] = ()) -> Path:
    734-    """Change 008's first train round opened (`open_train_round()`), built (`src/a.py` written,
    735-    its report filed) and gated green: its reviewers next."""
    736-    folder = _folder(root)
    737-    need = {"cause": cause, "kept": list(kept)}
    738-    if cause == "gate":
    739-        need["gate"] = {"file": f"{NAME}/build/land-1.gate.md", "attempt": 1}
    740-    out, why = factory.patch_round.open_train_round(root, folder, BEGAN, need)
    741-    assert out is not None and out["round"] == 1, why
    742-    (root / "src").mkdir(exist_ok=True)
    743-    (root / "src" / "a.py").write_text("NAME = 'keep_drafts'\n", encoding="utf-8")
    744-    _report(root, 1)
    745-    v = _verdicts(root, capsys)

### Call 25

Command:
    sed -n 575,620p tests/test_patch_round.py; grep -n "def _claude" -A6 plugins/factory/scripts/factory.py | head -12; grep -n "def test.*agent.*\|_claude\", " tests/test_train.py | grep -i "patch\|claude" | head
Exit: 0
Output:
    # ---------------------------------------------------------------- R21: a carried fix


    def test_a_carried_fix_is_offered_as_a_patch(tmp_path, capsys, no_evidence_check) -> None:
    9162:def _claude(
    9163-    argv: list[str], cwd: Path
    9164-) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:
    9165-    """Run one headless agent session and return its exit, its replies in order (`_stream()`),
    9166-    what went wrong, its figures (`_figures()`), a failed session's included, and the Bash calls
    9167-    it ran (`session_calls()`, None with no stream). A session fails on a non-zero exit, no
    9168-    `result` event, an error on the last one, or no reply with any text, and then returns no
    --
    9375:def _claude_version() -> tuple[int, ...] | None:
    9376-    """The running `claude`'s version, the dotted number `claude --version` starts with, or None
    9377-    when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
    9378-    try:
    1997:    monkeypatch.setattr(factory, "_claude", fake)
    2064:        factory, "_claude", lambda argv, cwd: calls.append(argv) or (1, "", "x", None)
    3271:def test_train_run_stops_at_an_agents_problem(tmp_path, capsys, monkeypatch) -> None:

### Call 26

Command:
    sed -n 1985,2015p tests/test_train.py; grep -n "def cmd_agent" -A3 plugins/factory/scripts/factory.py
Exit: 0
Output:
        before = builder.read_bytes() if builder.is_file() else None
        costs = runs / "costs.jsonl"
        rows_before = costs.read_text(encoding="utf-8").splitlines() if costs.is_file() else []
        untouched = (trees[1] / "notes.txt").read_bytes()
        code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "train-resolve", None, None)
        assert code == 0 and out["role"] == "resolver" and out["model"] == "sonnet", out
        argv = calls[0]
        assert "--session-id" in argv and "--resume" not in argv, "never a resumed session"
        assert argv[argv.index("--agent") + 1] == "sdlc-factory:resolver", argv
        assert argv[argv.index("--model") + 1] == "sonnet", argv
        assert argv[argv.index("--effort") + 1] == "medium", "454 R4: the resolver's own effort"
        session = out["session"]
        assert (runs / "resolver.sessions").read_text(encoding="utf-8").split() == [session]
        assert (builder.read_bytes() if builder.is_file() else None) == before, "builder's untouched"
        rows = costs.read_text(encoding="utf-8").splitlines()
        assert rows[: len(rows_before)] == rows_before
    10953:def cmd_agent(
    10954-    root: Path,
    10955-    ident: str,
    10956-    task: str,

### Call 27

Command:
    sed -n 10953,10968p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def cmd_agent(
        root: Path,
        ident: str,
        task: str,
        role: str | None,
        decided: str | None,
        revise: str | None = None,
        recheck: bool = False,
    ) -> int:
        """Run one agent for one step of the change's loop, as a session of its own in the change's
        worktree, and file its reply: the builder resumed with its context for a rework, an answer or
        a mend, the spec-writer for a revision or a recheck of its draft, every other agent a fresh
        session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the
        one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`,
        the run's figures in `runs/costs.jsonl`, and, for a reply that owes evidence
        (`EVIDENCE_ROLES`), its evidence record (`write_evidence_record()`), with the records ledger's

### Call 28

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    a='''@pytest.mark.parametrize("change", ["sensitive", "close", "cases", "ledger", "raised"])
    def test_a_patch_that_changes_the_terms_stops('''
    b='''def test_agent_records_a_train_round_s_mend_and_verdict(
        tmp_path, capsys, monkeypatch, terms, no_evidence_check
    ) -> None:
        """581 R6, R8: `agent` records what it writes in a train round for the build it read: a
        reviewer's mended reply, so the round goes on to its arbiter rather than asking the reviewer
        again, and the arbiter's `verified.md`, so the round ends `done` on it."""
        root = _ready(tmp_path)
        folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
        v = _verdicts(root, capsys)
        _reviewed(root, capsys, v["missing"])
        where = factory.patch_path(folder, 1, "reviews")
        (where / "code.md").write_text("It looks fine to me.\\n", encoding="utf-8")
        read = factory.patch_round.review_build(root, folder)
        assert factory.patch_round.record_review_build(root, folder, where / "code.md", read) is None
        v = _verdicts(root, capsys)
        assert (v["next"], v["mend"]) == ("mend", ["code"]), v
        said = iter(["VERDICT: CHANGES\\n- CHANGE: src/a.py:1: say why\\n",
                     "- DROPPED: code: src/a.py:1: say why\\n"])  # fmt: skip
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, next(said), None, None, None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-mend", "code", None)
        assert code == 0, out
        assert _verdicts(root, capsys)["next"] == "arbitrate", "the mended reply counts"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-arbitrate", "arbiter", None)
        assert code == 0, out
        v = _verdicts(root, capsys)
        assert (v["next"], v["kept"]) == ("done", []), v


    @pytest.mark.parametrize("change", ["sensitive", "close", "cases", "ledger", "raised"])
    def test_a_patch_that_changes_the_terms_stops('''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format tests/test_patch_round.py && uv run --group dev ruff check tests/test_patch_round.py && uv run --group dev pytest -q tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
Exit: 1
Output:
            v = _verdicts(root, capsys)
            _reviewed(root, capsys, v["missing"])
            where = factory.patch_path(folder, 1, "reviews")
            (where / "code.md").write_text("It looks fine to me.\n", encoding="utf-8")
            read = factory.patch_round.review_build(root, folder)
            assert factory.patch_round.record_review_build(root, folder, where / "code.md", read) is None
            v = _verdicts(root, capsys)
            assert (v["next"], v["mend"]) == ("mend", ["code"]), v
            said = iter(["VERDICT: CHANGES\n- CHANGE: src/a.py:1: say why\n",
                         "- DROPPED: code: src/a.py:1: say why\n"])  # fmt: skip
            monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, next(said), None, None, None))
            code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-mend", "code", None)
    >       assert code == 0, out
    E       AssertionError: {'refusals': ['no code session to resume: run --task review first']}
    E       assert 1 == 0

    tests/test_patch_round.py:855: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
    1 failed in 0.61s

### Call 29

Command:
    grep -n "^import" tests/test_patch_round.py
Exit: 0
Output:
    7:import hashlib
    8:import json
    9:import re
    12:import pytest

### Call 30

Command:
    uv run --group dev ruff check tests/test_patch_round.py && uv run --group dev pytest -q tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
Exit: 1
Output:
            where = factory.patch_path(folder, 1, "reviews")
            (where / "code.md").write_text("It looks fine to me.\n", encoding="utf-8")
            read = factory.patch_round.review_build(root, folder)
            assert factory.patch_round.record_review_build(root, folder, where / "code.md", read) is None
            v = _verdicts(root, capsys)
            assert (v["next"], v["mend"]) == ("mend", ["code"]), v
            said = iter(["VERDICT: CHANGES\n- CHANGE: src/a.py:1: say why\n",
                         "- DROPPED: code: src/a.py:1: say why\n"])  # fmt: skip
            monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, next(said), None, None, None))
            (folder / "runs").mkdir(exist_ok=True)
            (folder / "runs" / "code.sessions").write_text(f"{uuid.uuid4()}\n", encoding="utf-8")
            code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-mend", "code", None)
    >       assert code == 0, out
    E       AssertionError: {'refusals': ['no code session to resume: run --task review first']}
    E       assert 1 == 0

    tests/test_patch_round.py:858: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
    1 failed in 0.72s

### Call 31

Command:
    grep -n "session to resume: run --task" -B12 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    11094-            sessions = sessions.parent / f"{old[0]}.sessions"
    11095-        ids = sessions.read_text(encoding="utf-8").split() if sessions.is_file() else []
    11096-        if not ids:
    11097-            first = {"builder": "build", "spec-writer": "spec", "approver": "approve",
    11098-                     "arbiter": "arbitrate"}.get(role, "review")  # fmt: skip
    11099:            return emit({"refusals": [f"no {role} session to resume: run --task {first} first"]}, 1)
    --
    13153-        refusals.append(f"the draft is tier {meta.get('tier')}: only a Tier 2 has a spec")
    13154-    if not refusals and (why := prompt_refusal("spec")):
    13155-        refusals.append(why)
    13156-    words = read_revision(folder, revise) if revise and not refusals else None
    13157-    if revise and not refusals and words is None:
    13158-        refusals.append(
    13159-            f"{revise} isn't a `- [x] {revise} (person, revise): …` line in decisions.md"
    13160-        )
    13161-    sessions = folder / "runs" / "spec-writer.sessions"
    13162-    resumed = bool(revise or recheck)
    13163-    ids = sessions.read_text(encoding="utf-8").split() if sessions.is_file() else []
    13164-    if resumed and not refusals and not ids:
    13165:        refusals.append("no spec-writer session to resume: run --task spec first")

### Call 32

Command:
    grep -n "def agent_name" -A8 plugins/factory/scripts/factory.py; sed -n 11070,11087p plugins/factory/scripts/factory.py | grep -n sessions
Exit: 0
Output:
    9095:def agent_name(role: str) -> str:
    9096-    """The agent definition a role runs as: `reviewer-<role>` for a reviewer."""
    9097-    return f"reviewer-{role}" if role in run_records.REVIEWERS else role
    9098-
    9099-
    9100-def _figures(results: list[dict]) -> dict | None:
    9101-    """A session's figures from its `result` events, numbers only, or None when they hold none.
    9102-    Each result's `usage`, `duration_ms` and `num_turns` are its own turn's, so they are summed;
    9103-    `total_cost_usd` is the session's total so far, the last result's, which on a `--resume`
    7:    sessions = folder / "runs" / f"{agent_name(role)}.sessions"

### Call 33

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    a='(folder / "runs" / "code.sessions")'
    b='(folder / "runs" / "reviewer-code.sessions")'
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
Exit: 1
Output:
            v = _verdicts(root, capsys)
            assert (v["next"], v["mend"]) == ("mend", ["code"]), v
            said = iter(["VERDICT: CHANGES\n- CHANGE: src/a.py:1: say why\n",
                         "- DROPPED: code: src/a.py:1: say why\n"])  # fmt: skip
            monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, next(said), None, None, None))
            (folder / "runs").mkdir(exist_ok=True)
            (folder / "runs" / "reviewer-code.sessions").write_text(f"{uuid.uuid4()}\n", encoding="utf-8")
            code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-mend", "code", None)
            assert code == 0, out
    >       assert _verdicts(root, capsys)["next"] == "arbitrate", "the mended reply counts"
    E       AssertionError: the mended reply counts
    E       assert 'stop' == 'arbitrate'
    E
    E         - arbitrate
    E         + stop

    tests/test_patch_round.py:859: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
    1 failed in 0.81s

### Call 34

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    a='''    assert _verdicts(root, capsys)["next"] == "arbitrate", "the mended reply counts"'''
    b='''    v = _verdicts(root, capsys)
        assert v["next"] == "arbitrate", v'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'stop', 'why': "the code reply still won't read after its mend", ...}
    E       assert 'stop' == 'arbitrate'
    E
    E         - arbitrate
    E         + stop

### Call 35

Command:
    d=$(ls -td <tmp>/pytest-of-<user>/pytest-*/test_agent_records_a_train_rou0 | head -1); cat "$d"/*/.sdlc/work/008-reopen-drafts/reviews/patch-1/code.md 2>/dev/null || find "$d" -name code.md -path "*patch-1*" -exec cat {} \;
Exit: 0
Output:
    (Bash completed with no output)

### Call 36

Command:
    d=$(ls -td <tmp>/pytest-of-<user>/pytest-*/ | head -1); find "$d" -path "*patch-1*" -name "code.*" | head; for f in $(find "$d" -path "*patch-1*" -name "code.md"); do echo "== $f"; cat "$f"; done
Exit: 0
Output:
    <tmp>/pytest-of-<user>/pytest-543/test_agent_records_a_train_rou0/repo/.sdlc/work/008-reopen-drafts/reviews/patch-1/code.md
    <tmp>/pytest-of-<user>/pytest-543/test_agent_records_a_train_rou0/repo/.sdlc/work/008-reopen-drafts/reviews/patch-1/code.build
    == <tmp>/pytest-of-<user>/pytest-543/test_agent_records_a_train_rou0/repo/.sdlc/work/008-reopen-drafts/reviews/patch-1/code.md

### Call 37

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    a='lambda argv, cwd: (0, next(said), None, None, None))'
    b='lambda argv, cwd: (0, [next(said)], None, None, None))'
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format tests/test_patch_round.py && uv run --group dev ruff check tests/test_patch_round.py && uv run --group dev pytest -q tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
    .                                                                        [100%]
    1 passed in 1.01s
    [This command modified 1 file you've previously read: tests/test_patch_round.py. Call Read before editing.]

### Call 38

Command:
    grep -n 'judging = task in ("patch-review", "patch-arbitrate") or (' -A2 plugins/factory/scripts/factory.py
Exit: 0
Output:
    11243:        judging = task in ("patch-review", "patch-arbitrate") or (
    11244-            task == "patch-mend" and role != "builder"
    11245-        )

### Call 39

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
Exit: 1
Output:
            assert (v["next"], v["mend"]) == ("mend", ["code"]), v
            said = iter(["VERDICT: CHANGES\n- CHANGE: src/a.py:1: say why\n",
                         "- DROPPED: code: src/a.py:1: say why\n"])  # fmt: skip
            monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [next(said)], None, None, None))
            (folder / "runs").mkdir(exist_ok=True)
            (folder / "runs" / "reviewer-code.sessions").write_text(f"{uuid.uuid4()}\n", encoding="utf-8")
            code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-mend", "code", None)
            assert code == 0, out
            v = _verdicts(root, capsys)
    >       assert v["next"] == "arbitrate", v
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'check', 'why': None, ...}
    E       assert 'check' == 'arbitrate'
    E
    E         - arbitrate
    E         + check

    tests/test_patch_round.py:860: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
    1 failed in 0.82s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
Exit: 1
Output:
            (folder / "runs").mkdir(exist_ok=True)
            (folder / "runs" / "reviewer-code.sessions").write_text(f"{uuid.uuid4()}\n", encoding="utf-8")
            code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-mend", "code", None)
            assert code == 0, out
            v = _verdicts(root, capsys)
            assert v["next"] == "arbitrate", v
            code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-arbitrate", "arbiter", None)
            assert code == 0, out
            v = _verdicts(root, capsys)
    >       assert (v["next"], v["kept"]) == ("done", []), v
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'arbitrate', 'why': None, ...}
    E       assert ('arbitrate', []) == ('done', [])
    E
    E         At index 0 diff: 'arbitrate' != 'done'
    E         Use -v to get more diff

    tests/test_patch_round.py:864: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
    1 failed in 1.02s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_patch_round.py
Exit: 0
Output:
    ..........................................                               [100%]
    42 passed in 12.33s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_train.py -k "red_laid or kept_lines_alone or autopilot_s_train_never or train_patch_opens or gates_and_reviews or fix_after_a_review or done_round_is_amended or empty_gate_round or fourth_round or each_loop or killed_round or put_back_keeps_the_train or put_back_that_cannot or every_train_step"
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed, 384 deselected in 92.68s (0:01:32)

### Call 43

Command:
    git grep -n -E "\.build\`|<role>\.build|verified\.build" -- docs plugins/factory/README.md plugins/factory/skills plugins/factory/prompts AGENTS.md
Exit: 0
Output:
    docs/REFERENCE.md:279:diff touching a `sensitive` path is `deep`: `/sdlc:ship` runs `commands.build` whatever
    docs/REFERENCE.md:846:`commands.build` is the slow

### Call 44

Command:
    git grep -n -i "build it read\|build its session read\|for the build it" -- docs plugins/factory/README.md plugins/factory/skills
Exit: 0
Output:
    plugins/factory/README.md:945:| `check` | a train's round alone: `gate --patch` and each of its reviewers by kind (`agent --task patch-review`), started together, each reply counted for the build its session read | the longer of `GATE_TIMEO

### Call 45

Command:
    sed -n 944,948p plugins/factory/README.md
Exit: 0
Output:
    | `gate` | `gate --patch`'s attempt on the round's build | `GATE_TIMEOUT` plus `SLOT_WAIT` |
    | `check` | a train's round alone: `gate --patch` and each of its reviewers by kind (`agent --task patch-review`), started together, each reply counted for the build its session read | the longer of `GATE_TIMEOUT` plus `SLOT_WAIT` and `AGEN
    | `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due | `AGENT_TIMEOUT`, the reviewers together |
    | `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes | `AGENT_TIMEOUT` |

### Call 46

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    for a,b in [("started together, each reply counted for the build its session read |",
                 "started together, each reply counted for the build its session read and only as `agent` wrote it (`<role>.build` holds both) |"),
                ("the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes |",
                 "the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes, weighed only for the build it read and as `agent` wrote it (`verified.build`) |")]:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    git diff --stat plugins/factory/README.md
Exit: 0
Output:
     plugins/factory/README.md | 57 ++++++++++++++++++++++++++++++++---------------
     1 file changed, 39 insertions(+), 18 deletions(-)

### Call 47

Command:
    git log --all -S'- FIXED:' --oneline | head -10
Exit: 0
Output:
    (Bash completed with no output)

### Call 48

Command:
    grep -n "def test_fixed_lines_read_in_several_shapes" -B14 -A8 tests/test_patch_round.py; grep -n "FIXED_RE\s*=" -A3 plugins/factory/scripts/factory.py; git log --all -S'- BUILT:' --format=%h -n 3
Exit: 0
Output:
    909-    [
    910-        ("- FIXED: tests/test_a.py::test_b", ["tests/test_a.py::test_b"]),
    911-        ("- FIXED: `tests/test_a.py::test_b`", ["tests/test_a.py::test_b"]),
    912-        ("   - FIXED:   test_drafts_page  ", ["test_drafts_page"]),
    913-        ("- FIXED: test_one; `test_two`", ["test_one; `test_two", "test_one", "test_two"]),
    914-        ("- FIXED: abc", []),
    915-        ("```\n- FIXED: fenced_test\n```", []),
    916-    ],
    917-)
    918:def test_fixed_lines_read_in_several_shapes(line, want) -> None:
    919-    """581 R12 (a): a builder's `- FIXED:` line is read in backticks, indented, or holding a `;`
    920-    (each part too); a text under 4 characters, or a line in a fence, names nothing."""
    921-    assert factory.patch_round.fixed_lines(f"Fixed.\n{line}\n") == want
    4248:FIXED_RE = re.compile(r"^\s*-\s*FIXED:\s*(.+?)\s*$")
    4249-# The terms the landing showed, by kind, as `land_signals()` words each (581 R13).
    4250-TERMS_SAID = {
    4251-    "sensitive": "touches sensitive paths: {}",
    5f7fece9
    26ed8b3b
    237a0518

### Call 49

Command:
    git log --all -p -S'- BUILT:' -n 40 -- '*/build/round-*.md' '*/build/patch-*.md' | grep -E "^\+\s*-\s*BUILT:" | sort -u | head -30
Exit: 0
Output:
    +- BUILT: D1: `status`'s `■ On the remote` lines and the board's `On the remote` section, on 535's `remote_changes()`, `_ended_on_base()` and `sdlc.py checkout`, with no second copy of them.
    +- BUILT: D1: `tests/remote_gate.py` added to `.sdlc/config.toml`'s `[review] sensitive`, with the list's comment saying why, proved by the `checks.md` section *The remote gate's helper gets the deep review*.
    +- BUILT: D1: listed `_ask_remote`, `proposed_entry` and `adopt_proposal` in `CLOSING_NAMES` in `tests/test_modules.py` (four added lines, none removed). The `checks.md` section *No existing test was edited* now allows added lines in that f
    +- BUILT: D1: on the branch you had brought up to date, I built the rest of R27: the `shipped` to `dropped` row, the proposal table's own test file, both diagrams, and the new functions' entries in 523's lists.
    +- BUILT: D1: the hold bullet in the instruct skill's *An effect that belongs to another step* now says the build question offers a hold only when the change already waits on another (its `depends_on:`, or an overlap) and no builder has sta
    +- BUILT: D1: the spike skill's plain `Write` grant is replaced by `Edit(.sdlc/reports/spikes/*/findings.md)`, so writing any other file asks the person first; Step 2 says so, and `test_the_spike_writes_only_its_findings_unasked` pins it.
    +- BUILT: D2: `_after_bump()` now reads its untracked listings with `errors="replace"`, through one new helper, `_others()` in `scripts/sdlc.py`.
    +- BUILT: D2: `_plain_section()` no longer takes the plain reading when any `<n>.` line is one `REQ_ITEM_RE` matches, including a bold title left open (`1. **R1. Saving.** …`). An indented wrapped `R1.` line stays plain. `_plain_words()` ta
    +- BUILT: D2: `_spike_row()`'s `why` is one of its two known reasons, which it words itself, or `sdlc.py branch-figures failed (exit N)`, never the command's output; the test at `tests/test_factory_spike.py:561` checks `why` holds no path,
    +- BUILT: D2: `--post` refuses when auto-merge was turned on after the pull request was read, and says to read it again and ask again. It refuses under every verdict, not only an approval, because the question shown was no longer true.
    +- BUILT: D2: for a re-rank, the skill now says which open line already holds the new rank, as it does for a new line. That other line isn't moved.
    +- BUILT: D3: a resumed `stale` without `unfinished` stops through `_pr_propose()`'s `stop()`, a refusal naming `/sdlc:close NNN` with `way_on`, writing nothing in the worktree (`landing.py`, built in round 1 and unchanged)
    +- BUILT: D6: with auto-merge refused or off, `status` and the board say `waiting on review, auto-merge is off: once approved, Rebase and merge on GitHub, then /sdlc:close NNN`.
    +- BUILT: D8: `reviewers` and `[light]` are read from the base branch's `.sdlc/factory.toml` (`_base_panel()`), with a warning when the checkout's differ. A test pins that a change's own `factory.toml` can't narrow its review panel at eithe
    +- BUILT: D9: a `@needs_node` test in `tests/test_board.py` renders the review cell and pins its hover text, led by `builder skipped <role>: <why>` with skips and unchanged without. The board check is dropped from the person's steps.
    +- BUILT: R1: AGENTS.md's Setup paragraph, reworded from main's current text plus this change's `/sdlc:setup tune` sentence in 19 lines, so the stacked Architecture section is 399 lines, within its 400.
    +- BUILT: R1: test_a_full_run_s_shards_hold_the_whole_suite compares shard_command() against split() given read_times(ROOT / TIMES_PATH), so it holds with or without the times file
    +- BUILT: R1: trimmed `plugins/factory/skills/land/SKILL.md` to 32,926 bytes, under its 33,000-byte budget with the base's 46 extra bytes stacked on it, and added `pr.md` to the land skill's side files that `test_prose_counts_the_factory_s_
    +- BUILT: R2: kept main's Setup paragraph as main wrote it and moved this change's `/sdlc:setup tune` clause into the room at the end of the Updates paragraph. AGENTS.md's Architecture section is 400 lines with no line over 100 columns, on
    +- BUILT: R2: the Architecture section is 386 lines, a net −8 for this change, with the detail left to the places its pointers lead to and no rule dropped

### Call 50

Command:
    grep -n "def fixed_lines" -A30 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    664-                out.append(said)
    665-    return out
    666-
    667-
    668-def round_lines(root: Path, base: str, now: str) -> dict[str, tuple[set, set]] | None:
    669-    """The lines a patch round added and removed (581 R12 (c)), by file, from `base` to `now`
    670-    outside the change folders, each stripped, only those holding a letter or a digit; None when
    671-    git can't say."""
    672-    out = factory._git(
    673-        root, "diff-tree", "-r", "-p", "-U0", "--no-renames", "--no-color", base, now, "--", ".",
    674-        f":(exclude){factory.work_rel(root)}",
    675-    )  # fmt: skip
    676-    if out is None:
    677-        return None
    678-    files: dict[str, tuple[set, set]] = {}
    679-    old = path = None
    680-    head = False
    681-    for line in out.splitlines():
    682-        if line.startswith("diff --git "):
    683-            head, old, path = True, None, None

### Call 51

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    a='''        ("```\\n- FIXED: fenced_test\\n```", []),
        ],
    )
    def test_fixed_lines_read_in_several_shapes(line, want) -> None:
        """581 R12 (a): a builder's `- FIXED:` line is read in backticks, indented, or holding a `;`
        (each part too); a text under 4 characters, or a line in a fence, names nothing."""'''
    b='''        ("```\\n- FIXED: fenced_test\\n```", []),
            # Copied from real builder reports' `- BUILT:` lines, the tag and the id swapped: a name in
            # backticks inside a sentence, and two in one line.
            (
                "- FIXED: the test at `tests/test_factory_spike.py:561` checks `why` holds no path",
                ["the test at `tests/test_factory_spike.py:561` checks `why` holds no path",
                 "tests/test_factory_spike.py:561"],
            ),
            (
                "- FIXED: `test_a_spike_row_why_is_fixed_words_and_the_exit` covers a failed run",
                ["test_a_spike_row_why_is_fixed_words_and_the_exit` covers a failed run",
                 "test_a_spike_row_why_is_fixed_words_and_the_exit"],
            ),
        ],
    )
    def test_fixed_lines_read_in_several_shapes(line, want) -> None:
        """581 R12 (a): a builder's `- FIXED:` line is read in backticks, indented, or holding a `;`
        (each part too), and each name in backticks inside it is a part of its own, as real builder
        reports write their tagged lines; a text under 4 characters, or a line in a fence, names
        nothing."""'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format tests/test_patch_round.py; uv run --group dev pytest -q tests/test_patch_round.py -k fixed_lines
Exit: 1
Output:
                    ],
                ),
            ],
        )
        def test_fixed_lines_read_in_several_shapes(line, want) -> None:
            """581 R12 (a): a builder's `- FIXED:` line is read in backticks, indented, or holding a `;`
            (each part too), and each name in backticks inside it is a part of its own, as real builder
            reports write their tagged lines; a text under 4 characters, or a line in a fence, names
            nothing."""
    >       assert factory.patch_round.fixed_lines(f"Fixed.\n{line}\n") == want
    E       AssertionError: assert ['test_a_spik...a failed run'] == ['test_a_spik...and_the_exit']
    E
    E         Right contains one more item: 'test_a_spike_row_why_is_fixed_words_and_the_exit'
    E         Use -v to get more diff

    tests/test_patch_round.py:939: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_fixed_lines_read_in_several_shapes[- FIXED: the test at `tests/test_factory_spike.py:561` checks `why` holds no path-want6]
    FAILED tests/test_patch_round.py::test_fixed_lines_read_in_several_shapes[- FIXED: `test_a_spike_row_why_is_fixed_words_and_the_exit` covers a failed run-want7]
    2 failed, 6 passed, 36 deselected in 2.56s

### Call 52

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    a='''    """The failures a builder's report names as fixed (581 R12 (a)), each `- FIXED:` line outside
        a fence, indented or not, its text and each `;`-joined part of it, backticks and outer space
        stripped, each at least 4 characters."""
        out: list[str] = []
        for line in factory.run_records.unfenced_lines(text):
            if not (m := factory.FIXED_RE.match(line)):
                continue
            for part in (m.group(1), *m.group(1).split(";")):
    '''
    b='''    """The failures a builder's report names as fixed (581 R12 (a)), each `- FIXED:` line outside
        a fence, indented or not, its text, each `;`-joined part of it and each name in backticks in
        it (a name inside a sentence, as builders write their tagged lines), backticks and outer space
        stripped, each at least 4 characters."""
        out: list[str] = []
        for line in factory.run_records.unfenced_lines(text):
            if not (m := factory.FIXED_RE.match(line)):
                continue
            said = m.group(1)
            for part in (said, *said.split(";"), *re.findall(r"`([^`]+)`", said)):
    '''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/patch_round.py tests/test_patch_round.py && uv run --group dev ruff format --check plugins/factory/scripts/patch_round.py tests/test_patch_round.py && uv run --group dev pytest -q tests/test_patch_round.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted
    ............................................                             [100%]
    44 passed in 12.86s
    [This command modified 1 file you've previously read: plugins/factory/scripts/patch_round.py. Call Read before editing.]

### Call 53

Command:
    uv run --group dev ruff check plugins/factory/scripts/patch_round.py && uv run --group dev ruff format --check plugins/factory/scripts/patch_round.py && uv run --group dev pytest -q tests/test_patch_round.py -k "fixed_lines or train_round"
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    .....................                                                    [100%]
    21 passed, 23 deselected in 3.59s

### Call 54

Command:
    uv run --quiet --script scripts/sdlc.py accept 581
Exit: 0
Output:
      "checks": [
        {
          "name": "The landing's docs say the train patches",
          "command": "for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md; do\n  text=$(tr -s '[:s
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "6545216200ef254953f5bd3e8bf4f893778c769f",
      "problems": [],
      "warnings": []
    }

### Call 55

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py
Exit: 1
Output:
            for line in (*section, ""):
                if line.strip():
                    block.append(line)
                elif block:
                    blocks.append(block)
                    block = []
            longest = max(blocks, key=len)
            assert len(longest) <= MAP_BLOCK_LINES, (
                f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
                " where its pointer leads"
            )
    >       assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"
    E       AssertionError: Architecture runs to 401 lines, past 400
    E       assert 401 <= 400
    E        +  where 401 = len(['## Architecture', '', "This is the map: the boundaries, and the rules no one function shows. Each rule's detail is s... named function's", 'docstring for the rest. Change a rule there; change this map only when

    tests/test_feature_map.py:393: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    1 failed, 57 passed in 4.12s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_train.py::test_each_loop_stops_the_train tests/test_train.py::test_a_killed_round_resumes_from_its_records
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 25.54s

### Call 57

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests
Exit: 0
Output:
    All checks passed!

### Call 58

Command:
    uv run --group dev ruff format --check plugins/factory/scripts scripts tests
Exit: 0
Output:
    233 files already formatted

### Call 59

Command:
    python3 - <<'EOF'
    import textwrap
    p='AGENTS.md'
    ls=open(p).read().split("\n")
    s=next(i for i,l in enumerate(ls) if l.startswith("**Autopilot: `scripts/autopilot.py`.**"))
    e=s
    while ls[e+1].strip(): e+=1
    k=next(i for i in range(s,e+1) if "opens or steps a patch" in ls[i])
    w=textwrap.wrap(" ".join(l.strip() for l in ls[k:e+1]),100,break_long_words=False,break_on_hyphens=False)
    print("before", e-s+1, "after", (k-s)+len(w))
    if (k-s)+len(w) < e-s+1:
        ls[k:e+1]=w
        open(p,'w',newline="\n").write("\n".join(ls))
    EOF
    git diff AGENTS.md
Exit: 0
Output:
    before 22 after 22
    diff --git a/AGENTS.md b/AGENTS.md
    index cb37a75a..a419e342 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -442,8 +442,9 @@ its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and `person` t
     into either, `→ decided by autopilot:` on the ledger (`DECIDED_AUTOPILOT`, never `DECIDED`), and
     `opened_by: autopilot` on an intent. It never upgrades a change, moves, changes or drops a
     requirement, runs cases, reasks an agent, starts a session on Fable, opens or steps a patch
    -round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses.
    -It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
    +round (`NO_PATCH_AUTOPILOT`: a person's or an auto train patches in place, halting on a fourth
    +round, a loop or changed terms, 581), marks a change urgent or runs a check the read-only list
    +refuses. It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
     irreversible` and `sensitive`) or the running plugin's own code whatever `guards` says
     (`own_paths()`), and ends a run whose own code changes under it (`code_changed()`). Its budgets,
     its limits and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`. Its docstring and

### Call 60

Command:
    python3 - <<'EOF'
    import textwrap
    p='AGENTS.md'
    ls=open(p).read().split("\n")
    s=next(i for i,l in enumerate(ls) if l.startswith("**Autopilot: `scripts/autopilot.py`.**"))
    e=s
    while ls[e+1].strip(): e+=1
    old="(`NO_PATCH_AUTOPILOT`: a person's or an auto train patches in place, halting on a fourth round, a loop or changed terms, 581)"
    variants=[old,
     "(`NO_PATCH_AUTOPILOT`: a person's or auto train patches in place, halting on a fourth round, a loop or changed terms, 581)",
     "(`NO_PATCH_AUTOPILOT`; others' trains patch in place, halting on a fourth round, a loop or changed terms, 581)"]
    for v in variants:
        for start in ("k","s"):
            k=next(i for i in range(s,e+1) if "opens or steps a patch" in ls[i])
            f = k if start=="k" else s
            text=" ".join(l.strip() for l in ls[f:e+1]).replace(old,v)
            w=textwrap.wrap(text,100,break_long_words=False,break_on_hyphens=False)
            print(start, (f-s)+len(w), v[:60])
    EOF
Exit: 0
Output:
    k 22 (`NO_PATCH_AUTOPILOT`: a person's or an auto train patches i
    s 22 (`NO_PATCH_AUTOPILOT`: a person's or an auto train patches i
    k 22 (`NO_PATCH_AUTOPILOT`: a person's or auto train patches in p
    s 22 (`NO_PATCH_AUTOPILOT`: a person's or auto train patches in p
    k 22 (`NO_PATCH_AUTOPILOT`; others' trains patch in place, haltin
    s 22 (`NO_PATCH_AUTOPILOT`; others' trains patch in place, haltin

### Call 61

Command:
    python3 - <<'EOF'
    import textwrap
    ls=open('AGENTS.md').read().split("\n")
    a=ls.index("## Architecture"); b=ls.index("## Invariants the tests enforce")
    blocks=[];cur=[]
    for i in range(a,b+1):
        if ls[i].strip(): cur.append(i)
        elif cur: blocks.append(cur); cur=[]
    for bl in blocks:
        text=" ".join(ls[i].strip() for i in bl)
        w=textwrap.wrap(text,100,break_long_words=False,break_on_hyphens=False)
        if len(w)<len(bl): print(len(bl),len(w),ls[bl[0]][:50])
    print(b-a)
    EOF
Exit: 0
Output:
    30 29 **Writes before a WAIT.** Ten, each a named except
    17 16 **Ship.** Context docs are checked at ship, not cl
    15 13 **The skills' cases: `evals/`.** A `claude plugin
    401

### Call 62

Command:
    python3 - <<'EOF'
    import textwrap
    ls=open('AGENTS.md').read().split("\n")
    for head in ("**Ship.**","**The skills' cases: `evals/`.**"):
        s=next(i for i,l in enumerate(ls) if l.startswith(head)); e=s
        while ls[e+1].strip(): e+=1
        for f in range(e, s-1, -1):
            w=textwrap.wrap(" ".join(l.strip() for l in ls[f:e+1]),100,break_long_words=False,break_on_hyphens=False)
            if len(w) < e-f+1:
                print(head, "reflow from line", f+1, "to", e+1, ":", e-f+1, "->", len(w)); break
    EOF
Exit: 0
Output:
    **Ship.** reflow from line 379 to 381 : 3 -> 2
    **The skills' cases: `evals/`.** reflow from line 396 to 397 : 2 -> 1

### Call 63

Command:
    sed -n 394,397p AGENTS.md
Exit: 0
Output:
    *Your own skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
    `tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
    breaks one fails the gate, not a paid run.
    CONTRIBUTING.md, *The skills' cases*.

### Call 64

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py
Exit: 0
Output:
    ..........................................................               [100%]
    58 passed in 4.12s

### Call 65

Command:
    uv run --quiet --script scripts/sdlc.py accept 581
Exit: 0
Output:
      "checks": [
        {
          "name": "The landing's docs say the train patches",
          "command": "for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md; do\n  text=$(tr -s '[:s
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "6545216200ef254953f5bd3e8bf4f893778c769f",
      "problems": [],
      "warnings": []
    }

### Call 66

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 581
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 9ea45a85-bffb-4f69-9d47-584151546b56
Task: mend
Replaced: f290090aaa4ae583

### Call 1

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.30s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_reply_rewritten_after_its_record_counts_for_nothing
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.65s

