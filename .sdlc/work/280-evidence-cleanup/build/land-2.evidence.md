# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 04530f59-ba39-4a9e-9f33-5cf40c845964
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    grep -n '^<<<<<<<\|^=======$\|^>>>>>>>\||||||||' AGENTS.md plugins/factory/scripts/factory.py | head; git status --short | head
Exit: 0
Output:
    A  .sdlc/work/280-evidence-cleanup/build/land-1.evidence.md
    A  .sdlc/work/280-evidence-cleanup/build/land-1.gate.md
    A  .sdlc/work/280-evidence-cleanup/build/land-1.md
    A  .sdlc/work/280-evidence-cleanup/build/round-1.behaviour.evidence.md
    A  .sdlc/work/280-evidence-cleanup/build/round-1.evidence.md
    A  .sdlc/work/280-evidence-cleanup/build/round-1.files
    A  .sdlc/work/280-evidence-cleanup/build/round-1.gate.md
    A  .sdlc/work/280-evidence-cleanup/build/round-1.md
    A  .sdlc/work/280-evidence-cleanup/build/round-2.behaviour.evidence.md
    A  .sdlc/work/280-evidence-cleanup/build/round-2.evidence.md

### Call 3

Command:
    git status --short | grep -v '^A  .sdlc/work'; git diff --name-only --diff-filter=U
Exit: 0
Output:
    AM .sdlc/work/280-evidence-cleanup/runs/land-step.md
    AM .sdlc/work/280-evidence-cleanup/runs/land-times.jsonl
    AM .sdlc/work/280-evidence-cleanup/runs/resolver.sessions
    UU AGENTS.md
    M  plugins/factory/README.md
    UU plugins/factory/scripts/factory.py
    M  plugins/factory/scripts/landing.py
    M  tests/factory_helpers.py
    D  tests/test_evidence_headings.py
    M  tests/test_evidence_record.py
    M  tests/test_factory_depth.py
    M  tests/test_factory_gate.py
    M  tests/test_factory_loop.py
    M  tests/test_land.py
    M  tests/test_records_ledger.py
    M  tests/test_train.py
    M  tests/train_driver.py
    AGENTS.md
    plugins/factory/scripts/factory.py

### Call 4

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md plugins/factory/scripts/factory.py; grep -c '<<<<<<<' AGENTS.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    AGENTS.md:0
    plugins/factory/scripts/factory.py:0

### Call 5

Command:
    git diff | head -50; git log --oneline -3; git diff HEAD --stat -- AGENTS.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    ++`hand`, shipped by hand. No agent but the builder runs `checks.md`
    + (`test_no_agent_but_the_builder_runs_checks`). Only the current `decision.md` is ever a run's
    + decision: an ESCALATE sent back for another build (`restart_state()`, `cmd_restart()`) is kept as
    + `decision-<n>.md`, never written over, and its new run counts its rounds from the round its
    + `build/round-<R>.restart.md` names. The eval and the review write only under `.sdlc/reports/`, and
    + never the register.

      ## Invariants the tests enforce

    diff --cc plugins/factory/scripts/factory.py
    index 870d9070,35753ee6..00000000
    --- a/plugins/factory/scripts/factory.py
    +++ b/plugins/factory/scripts/factory.py
    @@@ -2639,30 -2404,9 +2436,30 @@@ def _flipped(exit: int, flip: bool) ->
    e07faea7 Close 285-build-opens-several-seeds
    e84eae6d Build opens several seeds as one change, and runs worktree_setup after its yes
    b88d72f7 Close 283-board-stop-lines-fold
     AGENTS.md                          |  33 ++--
     plugins/factory/scripts/factory.py | 341 ++++++++-----------------------------
     2 files changed, 89 insertions(+), 285 deletions(-)

### Call 6

Command:
    git diff plugins/factory/scripts/factory.py | sed -n 1,400p
Exit: 0
Output:
    @@@ -7454,15 -7091,13 +7257,15 @@@ def cmd_agent
          if task == "decided":
              out["answered"] = record_answer(root, folder, target, decided, before)
          # What the session ran, from its own stream, beside the reply that owes evidence for it: a
    -     # record that can't be written stops nothing, and the reply is judged as before (R6).
    +     # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
          if role in EVIDENCE_ROLES and evidence_record(folder, target) is not None:
              out["evidence"] = _record_evidence(root, folder, target, session, task, calls)
     -    if task in ("mend", "land-mend"):
     -        rnd = mend_round(state, role) if task == "mend" else f"land-{land_round(folder)}"
     +    if task in ("mend", "land-mend", REASK, "land-reask"):
     +        landed = task in LAND_TASKS
     +        rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
     +        kind = f" {REASK}" if task in (REASK, "land-reask") else ""
              with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:
     -            f.write(f"{role} {rnd}\n")
     +            f.write(f"{role} {rnd}{kind}\n")
          # The reply is filed for the person to read, and the run stops on the edit (276).
          if edited:
              return emit({**out, "problem": edited}, 1)

### Call 7

Command:
    grep -n 'read_evidence\|is_read(' plugins/factory/scripts/*.py AGENTS.md | head; uv run --quiet --script plugins/factory/scripts/factory.py --help >/dev/null && echo ok
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2168:def read_evidence_record(text: str) -> list[dict]:
    plugins/factory/scripts/factory.py:2486:    calls = read_evidence_record(record.read_text(encoding="utf-8"))
    ok

### Call 8

Command:
    uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_loop.py tests/test_land.py 2>&1 | tail -5
Exit: 0
Output:
    tests/test_land.py:3193: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_landing_round_reasks_once_then_stops - Asse...
    1 failed, 307 passed in 85.61s (0:01:25)

### Call 9

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_landing_round_reasks_once_then_stops 2>&1 | grep -B30 'AssertionError' | head -60
Exit: 0
Output:
            sessions = folder / "runs" / "reviewer-behaviour.sessions"
            before = sessions.read_text(encoding="utf-8") if sessions.is_file() else None
            code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
            assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
            [argv] = calls
            assert "--session-id" in argv and "--resume" not in argv
            assert "Review landing round 1" in argv[argv.index("-p") + 1]
            step = factory.read_land_step((folder / factory.LAND_STEP).read_text(encoding="utf-8"))
            assert step["step"] == "mend", step
            assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"
            assert (sessions.read_text(encoding="utf-8") if sessions.is_file() else None) == before
            code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    >       assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
    E       AssertionError: {'change': '001-mended', 'round': 1, 'reviews': {'behaviour': {'verdict': 'PASS', 'changes': []}}, 'missing': [], ...}
    E       assert ('pass', [], []) == ('stop', [], [])
    E
    E         At index 0 diff: 'pass' != 'stop'
    E         Use -v to get more diff

    tests/test_land.py:3193: AssertionError

### Call 10

Command:
    cd plugins/factory/scripts; grep -n 'evidence_problems\|def evidence_record\|def unrecorded\|def _landing_evidence\|def _review_problems' *.py | head -30; sed -n 2468,2500p factory.py
Exit: 0
Output:
        named = f", {record.relative_to(folder).as_posix()}" if record else ""
        if record is None or not record.is_file():
            return [f"{where}: it has no evidence record{named}: {unchecked}"]
        if not vouched(root, folder, record):
            return [f"{where}: its evidence record{named}, isn't one the script wrote: {unchecked}"]
        calls = read_evidence_record(record.read_text(encoding="utf-8"))
        cited = cited_commands(text)
        if cited is None:
            return [f"{where} has no `{EVIDENCE}` section: each command your claims rest on, as "
                    "`$ <command>`"]  # fmt: skip
        printed = {_command_key(line) for call in calls for line in call["output"].splitlines()}
        last = {_command_key(call["command"]): call for call in calls}
        problems, citing = [], 0
        for command in cited:
            key = _command_key(command)
            call, part, flip = _expected_run(calls, key)
            if call is None and part is None and _command_key(f"$ {command}") in printed:
                continue
            citing += 1
            shown = " ".join(command.split())

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/280-evidence-cleanup && sed -n 3600,3640p plugins/factory/scripts/landing.py; git stash list >/dev/null; git show f7550c8d96ec7fa799bb1eecc7e45c271485ea0c --stat | grep -i 'land\|test_land'
Exit: 0
Output:
        owed = {role: found for role, found in mendable.items() if found}
        mends, reasks = land_mended(folder, n), land_reasked(folder, n)
        left = [r for r in owed if r not in mends]
        spent = [r for r in owed if r in mends and r not in reasks]
        replies = {p for found in owed.values() for p in found}
        # A gate or accept record the script didn't write is never read as a verdict (199): a stop,
        # never mended, whatever the round has settled.
        for record in (factory.land_gate_path(folder, n), factory.accept_path(folder)):
            if record.is_file() and not factory.vouched(root, folder, record):
                problems.append(
        Three follow-ups 244-evidence-from-transcript left undone: - "Retire `read_evidence()`, `is_read()` and the fallback once no run in flight predates 244." (2026-12-04-20) - "The agent being checked can force the old-rules fallback for it
        Sdlc-Landed: by=person
     .../280-evidence-cleanup/build/land-1.evidence.md  |  259 ++
     .../work/280-evidence-cleanup/build/land-1.gate.md |   94 +
     .sdlc/work/280-evidence-cleanup/build/land-1.md    |   30 +
     .sdlc/work/280-evidence-cleanup/runs/land-step.md  |    8 +
     .../280-evidence-cleanup/runs/land-times.jsonl     |    6 +
     .sdlc/work/280-evidence-cleanup/runs/land-train.md |    5 +
     plugins/factory/scripts/landing.py                 |    4 +-
     tests/test_land.py                                 |   98 +-

### Call 12

Command:
    git diff HEAD -- tests/test_land.py | head -150; git diff HEAD --stat -- plugins/factory/scripts/landing.py
Exit: 0
Output:
         def fake(argv: list[str], cwd: Path):
             calls.append(argv)
    -        return 0, [reply], None, figures
    +        return 0, [reply], None, figures, said_calls(reply)

         monkeypatch.setattr(factory, "_claude", fake)
         return calls
    @@ -3080,13 +3037,14 @@ def test_a_landing_review_with_no_fork_point_is_refused(tmp_path, capsys, monkey

     @needs_uv
     def test_a_landing_review_missing_an_exit_is_mended_not_stopped(tmp_path, capsys) -> None:
    -    """109 R1: a landing behaviour check whose read has no `exit:` is a mend, not a stop."""
    +    """109 R1: a landing behaviour check with no evidence record (280) is a mend, not a stop."""
         root, tree = _landing(tmp_path, capsys)
         reviews = _folder(tree) / "reviews" / "land-1"
         (reviews / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
         code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
         assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
     plugins/factory/scripts/landing.py | 4 ++--
     1 file changed, 2 insertions(+), 2 deletions(-)

### Call 13

Command:
    grep -n 'calls\b' plugins/factory/scripts/factory.py | sed -n 1,60p; grep -n 'def said_calls' -A12 tests/factory_helpers.py
Exit: 0
Output:
    6366:        return done.returncode or 1, [], why, figures, calls
    6367:    return 0, replies, None, figures, calls
    7229:    calls = streamed[0] if streamed else None
    7262:        out["evidence"] = _record_evidence(root, folder, target, session, task, calls)
    7474:# landing that calls them and the half that answers always come from one tree (269).
    7893:    """Run the skills' cases change `ident`'s diff calls for through `sdlc.py run-cases`, under its
    9576:    helpers only it calls, kept apart from the CLI around them. Loaded by path, never imported,
    111:def said_calls(text: str) -> list[dict]:
    112-    """The calls a reply's `## Evidence` says its session ran: each `$ ` line, with the `exit:`
    113-    typed after it before the next one (0 when none). What a test's stand-in session ran, given
    114-    to `agent` as its stream's calls or written as the reply's record (`_recorded()`)."""
    115-    lines = text.splitlines()
    116-    if "## Evidence" not in [line.strip() for line in lines]:
    117-        return []
    118-    calls: list[dict] = []
    119-    for line in lines[[line.strip() for line in lines].index("## Evidence") + 1 :]:
    120-        if line.lstrip().startswith("$ "):
    121-            calls.append({"command": line.strip()[2:], "exit": 0, "why": None, "output": ""})
    122-        elif calls and (m := factory.EXIT_RE.match(line)):
    123-            calls[-1]["exit"] = int(m.group(1))

### Call 14

Command:
    git diff HEAD -- tests/test_land.py | grep -n 'reask' ; sed -n 3150,3160p tests/test_land.py; git show f7550c8d -- tests/test_land.py | grep -n 'reask'
Exit: 0
Output:
        assert calls[0][-2:] == ["--resume", "s-v"] and "- KEPT: <role>: C<n>:" in calls[0][2]
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "pass", out


    @needs_uv
    def test_a_landing_round_reasks_once_then_stops(tmp_path, capsys, monkeypatch) -> None:
        """264 R8: a landing reply still unread after its one mend is `reask`, counted apart from every
        build round's; `land-reask` runs that role in a fresh session, writes over its reply under
        `reviews/land-<n>/`, records the landing step `mend`, and is refused out of turn, a second
        time, or under autopilot; after it, the round stops naming `/sdlc:ship`."""

