# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 34ed3816-85d9-4650-9efa-968e0504af18
Task: build

### Call 1

Command:
    ls -R .sdlc/work/301-missing-verdict-mends && cat .sdlc/work/301-missing-verdict-mends/decision-1.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Three existing tests that expected `rerun` for these replies now expect `mend`, as `plan.md` explains. `test_a_stop_names_its_way` now uses a different example for `rerun`.

    - IMPACT: patch — a factory run now mends a reply with no verdict or decision line instead of stopping on it, and nobody has to do anything differently.

    - UNDONE: The landing (`landing.land_verdict()`) still mends only verdict lines that disagree: a landing reply with no `VERDICT:` line at all stops the landing (pinned by `tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended`
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_factory_agent.py
     M tests/test_factory_loop.py
     M tests/test_prompts.py
    ?? .sdlc/work/301-missing-verdict-mends/
    ?? tests/prompts/mend-no-decision.txt
    ?? tests/prompts/mend-no-verdict.txt
    9d94d805 Close 300-evidence-path-placeholder
    c097e4cb The evidence check reads a citation with the path placeholder as the command the session ran
    3efe09ad File 2026-12-07-28

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/301-missing-verdict-mends/.sdlc/work/301-missing-verdict-mends && cat decisions.md build/round-2.restart.md intent.md plan.md notes.md findings.md
Exit: 0
Output:
    ## F2. [nit] [correctness] the comment over `mendable` still names only "verdict lines that disagree in the last round"

    plugins/factory/scripts/run_state.py:213: the comment over `mendable` still names only "verdict lines that disagree in the last round"

    Evidence: plugins/factory/scripts/run_state.py:213
    Class: code review, round 1
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: code

    ## F3. [nit] [correctness] `late` holds "no `DECISION:` line at all", which also covers a reply that never decided; a name like `none_read` says that

    plugins/factory/scripts/factory.py:6408: `late` holds "no `DECISION:` line at all", which also covers a reply that never decided; a name like `none_read` says that

    Evidence: plugins/factory/scripts/factory.py:6408
    Class: code review, round 1
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: code

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/301-missing-verdict-mends && git diff plugins/factory/scripts/ && grep -n "land_verdict\|land-mend\|land-reask\|land_mend\|land_reask\|verdict_told\|verdict_unread\|def preamble\|def unanswered" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6966:        kind = f" {REASK}" if task in (REASK, "land-reask") else ""
    plugins/factory/scripts/factory.py:9476:def cli_land_verdicts(root: Path, args) -> int:
    plugins/factory/scripts/factory.py:9477:    return landing.cmd_land_verdicts(root, args.id, args.record)
    plugins/factory/scripts/landing.py:182:def land_mended(folder: Path, n: int) -> set[str]:
    plugins/factory/scripts/landing.py:191:def land_reasked(folder: Path, n: int) -> set[str]:
    plugins/factory/scripts/landing.py:193:    `<role> land-<n> reask` lines of `runs/mended`, which `land_mended()` skips."""
    plugins/factory/scripts/landing.py:274:    `land_verdict()` for the round its marker names (`runs/land-resolved`'s first line) says
    plugins/factory/scripts/landing.py:302:        if not n or land_verdict(root, folder, cfg, n, settled=True)["next"] != "pass":
    plugins/factory/scripts/landing.py:1265:        # Removed since the yes: nothing runs (`land_verdict()` reads no file as a PASS), and
    plugins/factory/scripts/landing.py:2081:    if n and not untouched and land_verdict(root, folder, cfg, n)["next"] != "pass":
    plugins/factory/scripts/landing.py:2655:    write_train(main, state)  # the gates read, for `_land_gate_state()` under `land_verdict()`
    plugins/factory/scripts/landing.py:2671:        verdict = land_verdict(tree, folder, cfg, n)
    plugins/factory/scripts/landing.py:3014:    "mend": (("agent", "{change}", "--task", "land-mend", "--role", "{role}"),),
    plugins/factory/scripts/landing.py:3151:        asks = ", ".join(f"factory.py agent {num} --task land-reask --role {r}" for r in roles)
    plugins/factory/scripts/landing.py:3738:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    plugins/factory/scripts/landing.py:3749:    once a landing round (`land_mended()`), `reask` once a role's mend is used, with the roles to
    plugins/factory/scripts/landing.py:3750:    ask afresh in `reask`, each once a landing round (`land_reasked()`, 264), or `stop`, with why:
    plugins/factory/scripts/landing.py:3762:    out = land_verdict(root, folder, cfg, n)
    plugins/factory/scripts/landing.py:3768:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    plugins/factory/scripts/landing.py:3812:    mends, reasks = land_mended(folder, n), land_reasked(folder, n)

### Call 4

Command:
    sed -n 3738,3900p plugins/factory/scripts/landing.py && sed -n 6495,6520p plugins/factory/scripts/factory.py && sed -n 6620,6665p plugins/factory/scripts/factory.py && sed -n 6855,6870p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return f"{own[0]} {told}", own[1], False
        if task == "land-review":
            if role not in REVIEWERS:
                return f"land-review needs --role, one of {', '.join(REVIEWERS)}"
        if role == "docs" and task in reviewing and (base := _base(root)):
            prompt += docs_prompt(root, base)
        sessions = folder / "runs" / f"{agent_name(role)}.sessions"
        resumed = (role == "builder" and task in RESUMES) or bool(
            task == "spec" and (revise or recheck)
        )
        resumed = resumed or (task == "mend" and verdict_mend(folder, state, role))
        # An upgraded run's first build carries on the builder that raised the upgrade.
        upgrade = state.get("upgraded")
        at_p = bool(upgrade) and state["next"] == "build" and state["round"] == upgrade["round"]
        resumed = resumed or (task == "build" and at_p)
        resumed = resumed or bool(task == "land-mend" and (role == "arbiter" or preamble(target)))
        if resumed:
            # A run in flight across the rename holds its arbiter's session under the old name.
            old = [k for k, v in RENAMED.items() if v == agent_name(role)]
            if not sessions.is_file() and old and (sessions.parent / f"{old[0]}.sessions").is_file():

### Call 5

Command:
    grep -n "def test_a_landing_verdict_that_disagrees_is_mended" -A80 tests/test_land.py; grep -rn "held answers that disagree" --include=* . 2>/dev/null | grep -v "^./.git/" | head
Exit: 0
Output:
    3121-    folder = _folder(tree)
    3122-    (folder / "reviews" / "land-1" / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
    3123-    # The session runs nothing its reply cites: the mend answers a missing record, the reask a
    3124-    # citation never run.
    3125-    _replies(monkeypatch, NO_EXIT, ran="")
    3126-    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    3127-    assert code == 0, out
    3128-    causes, mended = folder / factory.MEND_CAUSES, folder / factory.MENDED
    3129-    assert causes.read_text(encoding="utf-8") == "behaviour land-1 no-record\n"
    3130-    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    3131-    assert out["next"] == "reask", out
    3132-    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    3133-    assert code == 0, out
    3134-    assert causes.read_text(encoding="utf-8").splitlines() == [
    3135-        "behaviour land-1 no-record", "behaviour land-1 reask never-run"
    3136-    ]  # fmt: skip
    3137-    assert mended.read_text(encoding="utf-8") == "behaviour land-1\nbehaviour land-1 reask\n"
    3138-
    3139-
    (eval):1: no matches found: --include=*

### Call 6

Command:
    git grep -n "held answers that disagree"; grep -n "land-reask\|def test.*land.*reask\|def test.*landing.*mend" tests/test_land.py | head -30; grep -n "^PASSED\|^NO_EXIT\|^def _replies\|^def _recorded" tests/test_land.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5480:        "A reply lacked its ## Evidence, or held answers that disagree. Rerunning"
    tests/fixtures/board/changes/006-draft-purge/runs/stopped.md:4:A reply lacked its ## Evidence, or held answers that disagree. Rerunning /sdlc-factory:build 006 asks an agent again, once, for the reply in its shape; if that reply still lacks
    tests/fixtures/board/changes/013-draft-rename/runs/stopped.md:4:A reply lacked its ## Evidence, or held answers that disagree. Rerunning /sdlc-factory:build 013 asks an agent again, once, for the reply in its shape; if that reply still lack
    3045:def test_a_landing_review_missing_an_exit_is_mended_not_stopped(tmp_path, capsys) -> None:
    3059:def test_a_landing_verdict_that_disagrees_is_mended(tmp_path, capsys) -> None:
    3079:def test_a_landing_stops_for_cause_even_beside_a_mendable_problem(tmp_path, capsys) -> None:
    3093:def test_a_landing_mend_writes_into_its_landing_round(tmp_path, capsys, monkeypatch) -> None:
    3116:def test_a_landing_mend_records_its_cause_beside_its_line(tmp_path, capsys, monkeypatch) -> None:
    3132:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    3141:def test_a_landing_mend_is_once_a_role_a_round(tmp_path, capsys, monkeypatch) -> None:
    3187:def test_a_landing_round_reasks_once_then_stops(tmp_path, capsys, monkeypatch) -> None:
    3189:    build round's; `land-reask` runs that role in a fresh session, writes over its reply under
    3201:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    3210:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    3215:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    3227:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    3231:def test_the_landing_loop_names_its_mend() -> None:
    2961:NO_EXIT = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ uv run pytest -q\n3 passed\n"
    2962:PASSED = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ head -5 intent.md\n---\nexit: 0\n"
    2981:def _replies(

### Call 7

Command:
    sed -n 2940,3058p tests/test_land.py && sed -n 3141,3235p tests/test_land.py && sed -n 5470,5490p plugins/factory/scripts/factory.py && cat plugins/factory/prompts/mend.md | head -60
Exit: 0
Output:
    ## decision

    Your reply holds DECISION: lines that disagree, so the script can't read your decision. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it.

    ## no-decision

    Your reply holds no DECISION: line, so the script can't read your decision: it reads only a line that starts with DECISION: READY or DECISION: ESCALATE, never one run on after a sentence. Reply again, the whole reply, with one DECISION: lin

    ## confirm

    Your decision is READY, but it rests on open defaults it may not carry to the landing: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it: ESCALATE, or give each default named a line i

    ## reason

    Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and neve

    ## arbitrate

    The script couldn't read your answers: ${problems}. Reply again, the whole reply, answering each change exactly once as plain text with no emphasis, `- KEPT: <role>: C<n>: <why>` or `- DROPPED: <role>: C<n>: <the change> — <why>`.

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''    """109 R2, 140 R6–R7: a landing reply whose verdict follows prose is read where it stands;
        one whose verdict lines disagree, none of them first, is a mend for its role."""'''
    new = '''    """109 R2, 140 R6–R7, 301: a landing reply whose verdict follows prose is read where it
        stands; one whose verdict lines disagree, none of them first, or that holds none, is a mend
        for its role."""'''
    assert old in s
    s = s.replace(old, new)
    old = '''    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "stop", "no verdict anywhere: nothing to put first"
    '''
    new = '''    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), "no verdict: asked for one"


    @needs_uv
    def test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """301: a landing reviewer whose reply holds no VERDICT: line is resumed by `land-mend`, told
        the script found none, then asked afresh by `land-reask`, told the same, then the round stops
        naming `/sdlc:ship`."""
        root, tree = _landing(tmp_path, capsys)
        folder = _folder(tree)
        reply = folder / "reviews" / "land-1" / "behaviour.md"
        unread = "I started on it.\\n"
        reply.write_text(unread, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
        told = factory.prompt_part("mend", "no-verdict")
        calls = _replies(monkeypatch, unread)
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
        assert code == 0, out
        assert calls[0][-2:] == ["--resume", "s-b"], "the reviewer resumed to give its verdict"
        assert calls[0][calls[0].index("-p") + 1] == told
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["reask"]) == ("reask", ["behaviour"]), out
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 0, out
        argv = calls[1]
        assert "--session-id" in argv and "--resume" not in argv
        prompt = argv[argv.index("-p") + 1]
        assert "Review landing round 1" in prompt and prompt.endswith(told), prompt
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
        assert "/sdlc:ship 001" in out["problems"][-1], out["problems"]
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "landing_verdict_that_disagrees or no_verdict_is_mended_then" 2>&1 | tail -15
Exit: 0
Output:
            (folder / "runs").mkdir(exist_ok=True)
            (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\n", encoding="utf-8")
            code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    >       assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    E       AssertionError: {'change': '001-mended', 'round': 1, 'reviews': {}, 'missing': ['behaviour'], ...}
    E       assert ('stop', []) == ('mend', ['behaviour'])
    E
    E         At index 0 diff: 'stop' != 'mend'
    E         Use -v to get more diff

    tests/test_land.py:3094: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended - ...
    FAILED tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped
    2 failed, 136 deselected in 7.89s

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); s = p.read_text()
        assert s.count(old) == 1, (path, old)
        p.write_text(s.replace(old, new))
    L = "plugins/factory/scripts/landing.py"
    rep(L, """    # Kept apart as they're added, by the role that mends each, as `loop_state()` keeps them: a
        # missing `## Evidence`, verdict lines that disagree, the arbiter's unread answers.""",
    """    # Kept apart as they're added, by the role that mends each, as `loop_state()` keeps them: a
        # missing `## Evidence`, no verdict read (lines that disagree, or none at all, 301), the
        # arbiter's unread answers.""")
    rep(L, """            if factory.preamble(file):
                    mendable""", """            if factory.verdict_unread(file):
                    mendable""")
    rep(L, """    agent that wrote it can answer again (a behaviour check's missing `## Evidence` or `exit:`,
        verdict lines that disagree, the arbiter's unread answers), with the roles in `mend`, each""",
    """    agent that wrote it can answer again (a behaviour check's missing `## Evidence` or `exit:`,
        a reply with no verdict read, its lines disagreeing or none at all (301), the arbiter's
        unread answers), with the roles in `mend`, each""")
    rep(L, """    a red gate or check, a kept change, a reply without a verdict, a mendable problem beside one of
        those,""", """    a red gate or check, a kept change, a mendable problem beside one of those,""")
    F = "plugins/factory/scripts/factory.py"
    rep(F, """        if preamble(where / f"{role}.md"):
                return prompt_part("mend", "verdict"), where / f"{role}.md", False""",
    """        if verdict_unread(where / f"{role}.md"):
                return verdict_told(where / f"{role}.md"), where / f"{role}.md", False""")
    rep(F, """        elif preamble(where / f"{role}.md"):
                told = prompt_part("mend", "verdict")""", """        elif verdict_unread(where / f"{role}.md"):
                told = verdict_told(where / f"{role}.md")""")
    rep(F, """    resumed = resumed or bool(task == "land-mend" and (role == "arbiter" or preamble(target)))""",
    """    resumed = resumed or bool(
            task == "land-mend" and (role == "arbiter" or verdict_unread(target))
        )""")
    rep(F, """        "A reply lacked its ## Evidence, or held answers that disagree. Rerunning\"""",
    """        "A reply lacked its ## Evidence, held answers that disagree, or no answer line the script"
            " reads. Rerunning\"""")
    EOF
    sed -n 3768,3775p plugins/factory/scripts/landing.py; uv run --group dev pytest -q tests/test_land.py -k "landing_verdict_that_disagrees or no_verdict_is_mended_then" 2>&1 | tail -15
Exit: 0
Output:
    def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
        """Landing round `n`'s verdicts and the step it takes next, as `land-verdicts` emits them for
        the round under way: the one reading of whether a landing review passed, which
        `resolution_signals()` asks too, `settled` (see `_land_gate_state()`)."""
        path = folder / "reviews" / f"land-{n}"
        resolved = (folder / "runs" / "land-resolved").is_file()
        fixed = factory.land_ask(folder, n) is not None
        rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 136 deselected in 7.15s

### Call 10

Command:
    git diff AGENTS.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md | head -80; git grep -n -i "without a verdict\|no verdict\|verdict lines that disagree" -- plugins/factory/skills plugins/factory/README.md AGENTS.md docs | head -30
Exit: 0
Output:
    diff --git a/plugins/factory/skills/build/SKILL.md b/plugins/factory/skills/build/SKILL.md
    index c2e5bb50..4ca2cf98 100644
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    @@ -723,9 +723,9 @@ the next step for that change. A `problem` is a stop, reported for that change a
          names: a missing `## Evidence`, or a cited command the session never ran, ran with no exit
          or, the builder's, ran red (the builder resumed, or a new behaviour check for that round,
          told each command and asked to run what its claims rest on again), a reviewer's verdict lines that
    -     disagree, none of them first (that reviewer resumed, asked to reply again with one
    -     `VERDICT:` line first), the approver's decision lines that disagree (`approver`, resumed for
    -     one `DECISION:` line first),
    +     disagree, none of them first, or no verdict line at all (that reviewer resumed, asked to reply
    +     again with one `VERDICT:` line first), the approver's decision lines that disagree, or none
    +     the script reads (`approver`, resumed for one `DECISION:` line first),
          or answers in `verified.md` the script couldn't read (`arbiter`, resumed with what the
          script found). Each reply is written over the old one.

    plugins/factory/README.md:369:  build round's reply with no verdict or decision line at all, or an arbiter's answers in another
    plugins/factory/skills/build/SKILL.md:719:     and the other changes run on. A reviewer reply with no verdict the script reads, a decision
    plugins/factory/skills/build/SKILL.md:726:     disagree, none of them first, or no verdict line at all (that reviewer resumed, asked to reply

### Call 11

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); s = p.read_text()
        assert s.count(old) == 1, (path, old)
        p.write_text(s.replace(old, new))
    rep("AGENTS.md", "`decision_preamble()`), or, in the build loop, none at all (`unanswered()`), a READY decision\nthat",
        "`decision_preamble()`), or none at all (`unanswered()`), a READY decision\nthat")
    rep("plugins/factory/README.md", "a\n  build round's reply with no verdict or decision line at all,", "a\n  reply with no verdict or decision line at all,")
    EOF
    sed -n 380,392p AGENTS.md; git grep -n -i "verdict" -- plugins/factory/skills/land | head -20; for f in tests/fixtures/board/changes/006-draft-purge/runs/stopped.md tests/fixtures/board/changes/013-draft-rename/runs/stopped.md; do sed -n 4p $f; done; git grep -n "held answers that disagree\|WAYS_WHY" tests | head
Exit: 0
Output:
    holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    `decision_preamble()`), or none at all (`unanswered()`), a READY decision
    that leaves an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no
    reason the script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of
    backticks is read unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a
    `verified.md` the script can't read, is the one stop a run mends, once a round for each role, a
    landing round counting as its own (`agent --task mend` or
    plugins/factory/skills/land/SKILL.md:258:  verdict: `land` refuses the change and the train stops, naming the file. Remove it and run its
    plugins/factory/skills/land/SKILL.md:266:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
    plugins/factory/skills/land/SKILL.md:332:- `reask`: a landing reply from each role in the reading's `verdict`'s `reask` still won't read
    A reply lacked its ## Evidence, or held answers that disagree. Rerunning /sdlc-factory:build 006 asks an agent again, once, for the reply in its shape; if that reply still lacks it, a rerun can ask it once more in a fresh session, or ship i
    A reply lacked its ## Evidence, or held answers that disagree. Rerunning /sdlc-factory:build 013 asks an agent again, once, for the reply in its shape; if that reply still lacks it, a rerun can ask it once more in a fresh session, or ship i
    tests/fixtures/board/changes/006-draft-purge/runs/stopped.md:4:A reply lacked its ## Evidence, or held answers that disagree. Rerunning /sdlc-factory:build 006 asks an agent again, once, for the reply in its shape; if that reply still lacks
    tests/fixtures/board/changes/013-draft-rename/runs/stopped.md:4:A reply lacked its ## Evidence, or held answers that disagree. Rerunning /sdlc-factory:build 013 asks an agent again, once, for the reply in its shape; if that reply still lack
    tests/test_board.py:426:        why = factory.WAYS_WHY[way].format(**words)
    tests/test_factory_loop.py:365:    sentence is `WAYS_WHY`'s, in the record's body."""
    tests/test_factory_loop.py:366:    assert set(factory.WAYS) == set(factory.WAYS_WHY) == {
    tests/test_factory_loop.py:378:        assert len(line) < len(factory.WAYS_WHY[way].format(**words)), way
    tests/test_factory_loop.py:380:        assert "mend" not in line and "mend" not in factory.WAYS_WHY[way], way
    tests/test_factory_loop.py:395:        assert factory.WAYS_WHY[way].split()[0] in text, way

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f in ["tests/fixtures/board/changes/006-draft-purge/runs/stopped.md","tests/fixtures/board/changes/013-draft-rename/runs/stopped.md"]:
        p = Path(f); s = p.read_text()
        old = "A reply lacked its ## Evidence, or held answers that disagree."
        assert s.count(old) == 1
        p.write_text(s.replace(old, "A reply lacked its ## Evidence, held answers that disagree, or no answer line the script reads."))
    EOF
    sed -n 262,280p plugins/factory/skills/land/SKILL.md; sed -n 415,432p tests/test_board.py
Exit: 0
Output:
      builder (`agent <NNN> --task land-fix`), `land-fix <NNN> --commit`; the train then stacks what
      is above it on the fixed commit, so the tip's gate and every reviewer at the run's depth read it.
        assert card["next"] == "read runs/stopped.md"


    @pytest.mark.portable
    def test_the_stop_record_says_why_and_reads_as_before(tmp_path) -> None:
        """120 (2026-11-17-82): the record's body holds the longer sentence, for the drawer, and the
        fields `status` and the card read are the short `NEXT:` and the problems, as before."""
        for way in factory.WAYS:
            text = factory.stop_text("013-draft-escapes", way, ["it broke"])
            # The words `stop_text()` fills a way with when it has no park to name.
            words = {"id": "013", "resource": "the resource", "holder": "unknown"}
            why = factory.WAYS_WHY[way].format(**words)
            assert why in text.splitlines(), way
            for regex in (factory.STOPPED_RE, factory.NEXT_RE, factory.PROBLEM_RE):
                assert not regex.match(why), (way, regex.pattern)
            _write(tmp_path / factory.STOPPED, text)
            assert sdlc.factory_records.read_stop(tmp_path) == {
                "way": way, "next": factory.WAYS[way].format(**words), "problems": ["it broke"]

### Call 13

Command:
    cd <path-to-clone>/.claude/worktrees/301-missing-verdict-mends/.sdlc/work/301-missing-verdict-mends && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plan.md"); s = p.read_text()
    old = """- Landing (`landing.land_verdict()`) is left as it is: the intent names the build loop; noted in
      `notes.md`."""
    new = """- `plugins/factory/scripts/landing.py` (round 2, D1 decided `add it here`): `land_verdict()`
      puts a landing reply on `mendable` when `factory.verdict_unread()`, not `preamble()` alone, so a
      landing reply with no `VERDICT:` line takes the same `mend` → `reask` → stop ladder;
      `cmd_land_verdicts`'s docstring says so.
    - `factory.py`'s landing tasks: `land-mend` and `land-reask` ask `verdict_unread()` and say
      `verdict_told()`, and `agent` resumes the reviewer for a `land-mend` when `verdict_unread()`.
    - `WAYS_WHY["mend"]` (finding F1) names a reply with no answer line the script reads; the two
      board fixtures' `stopped.md` carry the same sentence."""
    assert old in s; s = s.replace(old, new)
    old = """3. Golden prompts for the two new parts."""
    new = """3. Golden prompts for the two new parts.
    4. (Round 2) A landing reply with no verdict line: `land-verdicts` reads `mend`, `land-mend`
       resumes the reviewer with the `no-verdict` words, `land-reask` asks afresh with them, then the
       round stops naming `/sdlc:ship`."""
    assert old in s; s = s.replace(old, new)
    old = """- Outcome 3 (a missing file"""
    new = """- `tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped`
      — outcomes 1, 2 and 4 for the landing (round 2). `test_a_landing_verdict_that_disagrees_is_mended`'s
      last lines pinned today's `stop` for a landing reply with no verdict: now `mend`.
    - Outcome 3 (a missing file"""
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    Path("notes.md").write_text("""# Notes

    - [x] The landing (`landing.land_verdict()`) now takes the same ladder for a reply with no
      `VERDICT:` line (round 2, D1 decided `add it here`).
    """)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/301-missing-verdict-mends && uv run --group dev pytest -q -n auto tests/test_land.py tests/test_board.py tests/test_factory_loop.py tests/test_factory_agent.py tests/test_prompts.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ....ss..................................s..s...s.s.s.s.s.s.....s........ [  7%]
    ..................................s................s.s.s.s.s..s......s.. [ 15%]
    ....s.ss..s.s.................ss......s....s....s....................... [ 22%]
    ........................................................................ [ 30%]
    ........................................................................ [ 37%]
    ........................................................................ [ 45%]
    ........................................................................ [ 52%]
    ........................................................................ [ 60%]
    ........................................................................ [ 67%]
    ........................................................................ [ 75%]
    ........................................................................ [ 82%]
    ........................................................................ [ 90%]
    ........................................................................ [ 98%]
    ...................                                                      [100%]
    926 passed, 29 skipped in 61.71s (0:01:01)

### Call 15

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (154 > 100)
        --> plugins/factory/scripts/landing.py:3752:101
         |
    3750 | …e's mend is used, with the roles to
    3751 | …asked()`, 264), or `stop`, with why:
    3752 | …ide one of those, or one still there after its mend and its reask, which names `/sdlc:ship`.
         |                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    3753 | …passes: then a `stop` is written to
    3754 | …
         |

    Found 1 error.

### Call 16

Command:
    sed -n 3746,3754p plugins/factory/scripts/landing.py
Exit: 0
Output:
        when one asks for changes, `pass` when none is kept, `mend` when every problem is one the
        agent that wrote it can answer again (a behaviour check's missing `## Evidence` or `exit:`,
        a reply with no verdict read, its lines disagreeing or none at all (301), the arbiter's
        unread answers), with the roles in `mend`, each
        once a landing round (`land_mended()`), `reask` once a role's mend is used, with the roles to
        ask afresh in `reask`, each once a landing round (`land_reasked()`, 264), or `stop`, with why:
        a red gate or check, a kept change, a mendable problem beside one of those, or one still there after its mend and its reask, which names `/sdlc:ship`.
        It writes nothing but with `record`, which the land skill passes: then a `stop` is written to
        `runs/land-step.md` with its problems, for the board."""

### Call 17

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q tests/test_land.py -k "landing_verdict_that_disagrees or no_verdict_is_mended_then or reasks_once_then_stops or mend_is_once" && uv run --group dev pytest -q tests/test_modules.py tests/test_feature_map.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    unformatted: File would be reformatted
        --> plugins/factory/scripts/factory.py:6867:31
         |
    6866 |     resumed = resumed or (task == "build" and at_p)
         -     resumed = resumed or bool(
         -         task == "land-mend" and (role == "arbiter" or verdict_unread(target))
         -     )
    6867 +     resumed = resumed or bool(task == "land-mend" and (role == "arbiter" or verdict_unread(target)))
    6868 |     if resumed:
         |

    1 file would be reformatted, 2 files already formatted

### Call 18

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py && git diff --stat
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted
     AGENTS.md                                          | 11 ++--
     plugins/factory/README.md                          |  5 +-
     plugins/factory/prompts/mend.md                    |  8 +++
     plugins/factory/scripts/factory.py                 | 70 +++++++++++++--------
     plugins/factory/scripts/landing.py                 | 16 ++---
     plugins/factory/scripts/run_state.py               |  7 ++-
     plugins/factory/skills/build/SKILL.md              |  6 +-
     .../board/changes/006-draft-purge/runs/stopped.md  |  2 +-
     .../board/changes/013-draft-rename/runs/stopped.md |  2 +-
     tests/test_factory_agent.py                        | 73 ++++++++++++++++++++--
     tests/test_factory_loop.py                         |  7 ++-
     tests/test_land.py                                 | 42 ++++++++++++-
     tests/test_prompts.py                              | 15 +++++
     13 files changed, 206 insertions(+), 58 deletions(-)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 19

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q tests/test_land.py -k "landing_verdict_that_disagrees or no_verdict_is_mended_then or reasks_once_then_stops or mend_is_once" && uv run --group dev pytest -q tests/test_modules.py tests/test_feature_map.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 134 deselected in 44.97s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 69%]
    ................................                                         [100%]
    104 passed in 14.24s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

