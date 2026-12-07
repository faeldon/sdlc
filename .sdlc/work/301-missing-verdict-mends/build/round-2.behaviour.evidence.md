# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c80e7f3b-17e8-4f84-be73-ab74a375c25a
Task: review

### Call 1

Command:
    D=.sdlc/work/301-missing-verdict-mends && ls -R $D && git log --oneline -8 && git status --short
Exit: 0
Output:
    695ed58e A seed waiting on opened seeds can be opened now and held on their changes
    f6d204ea Close 296-factory-test-gaps
    58a7c07d Close five gaps the factory's test reviewers left in its tests
    60e1d2cc Close 295-docs-and-style-paydown
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M tests/fixtures/board/changes/006-draft-purge/runs/stopped.md
     M tests/fixtures/board/changes/013-draft-rename/runs/stopped.md
     M tests/test_factory_agent.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_prompts.py
    ?? .sdlc/work/301-missing-verdict-mends/
    ?? tests/prompts/mend-no-decision.txt
    ?? tests/prompts/mend-no-verdict.txt

### Call 2

Command:
    D=.sdlc/work/301-missing-verdict-mends && cat $D/intent.md $D/plan.md $D/decisions.md $D/notes.md $D/decision-1.md; ls $D/checks.md $D/spec.md 2>&1
Exit: 1
Output:
    DECISION: ESCALATE

    **Why:** The build does what the intent describes for the build loop: all three round-1 reviews pass, the gate record is green, and the behaviour check saw both new ladder tests fail on `main`'s code. The one thing left is D1, whether this

    **Open items**
    - No `CHANGE` is unresolved. The code reviewer's three nits are in `findings.md`: F1 is recorded, F2 and F3 are marked minor.

    **Decisions to confirm**
    - ESCALATED: D1: this decides the change's scope. The intent's Outcome speaks of any reviewer reply with no `VERDICT:` line, while its Problem and Approach describe only the build loop. The build left `landing.land_verdict()` stopping on su

    **For the person at ship**
    - Look first at `run_state.loop_state()`, where a reply now joins `mendable`, and at `unanswered()`, `verdict_unread()` and `verdict_told()` in `plugins/factory/scripts/factory.py`.
    - F1 is worth a look: `WAYS_WHY["mend"]`, shown in the board's drawer, still says the reply lacked its evidence or held answers that disagree. That is wrong for a reply with no answer line.
    - Three existing tests that expected `rerun` for these replies now expect `mend`, as `plan.md` explains. `test_a_stop_names_its_way` now uses a different example for `rerun`.

    - IMPACT: patch — a factory run now mends a reply with no verdict or decision line instead of stopping on it, and nobody has to do anything differently.

    - UNDONE: The landing (`landing.land_verdict()`) still mends only verdict lines that disagree: a landing reply with no `VERDICT:` line at all stops the landing (pinned by `tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended`
    ls: .sdlc/work/301-missing-verdict-mends/checks.md: No such file or directory
    ls: .sdlc/work/301-missing-verdict-mends/spec.md: No such file or directory

### Call 3

Command:
    D=.sdlc/work/301-missing-verdict-mends && cat $D/build/round-2.gate.md $D/build/round-2.md $D/build/round-2.restart.md $D/build/round-2.files $D/reviews/round-1/behaviour.md
Exit: 0
Output:
    **Rest of the ladder.** The CLI script wrote the mend record by hand and ran no agent. The named tests cover the rest with a fake `claude`:
    - The mend resumes the role's own session and the reask starts a fresh one.
    - Both prompts say which line is missing.
    - The cause is recorded as `verdict-lines` or `decision-lines`.
    - After the reask the way is `hand`.

    **Tests against the old code.** Both new ladder tests fail on `main`'s code with `rerun` instead of `mend`, as the intent requires.

    **The gate.** The round 1 gate record, `build/round-1.gate.md`, is green. I did not run the whole suite.

    **`checks.md`.** The change folder has none, so there is no acceptance check to predict.

    **Landing.** A landing reply with no `VERDICT:` line still stops without a mend. The plan and `notes.md` say so, the intent is about the build loop, and I did not run that path.

    ## Evidence

    $ uv run --group dev pytest -q tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed tests/test_fac
    $ uv run --group dev python -B /tmp/b301.2cEqR8/e2e.py <path-to-clone>/.claude/worktrees/301-missing-verdict-mends /tmp/b301.2cEqR8
    $ d=$(mktemp -d /tmp/b301base.XXXXXX) && git archive main plugins scripts templates defaults guide .claude-plugin tests pyproject.toml uv.lock | tar -x -C $d && cp tests/test_factory_agent.py $d/tests/ && uv run --project $d --directory $d

### Call 4

Command:
    git diff -- plugins AGENTS.md tests/fixtures
Exit: 0
Output:
     NEXT: rerun /sdlc-factory:build 006, or /sdlc:ship 006

    -A reply lacked its ## Evidence, or held answers that disagree. Rerunning /sdlc-factory:build 006 asks an agent again, once, for the reply in its shape; if that reply still lacks it, a rerun can ask it once more in a fresh session, or ship
    +A reply lacked its ## Evidence, held answers that disagree, or no answer line the script reads. Rerunning /sdlc-factory:build 006 asks an agent again, once, for the reply in its shape; if that reply still lacks it, a rerun can ask it once

     - PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_purge.py; uv run --group dev ruff check src/purge.py; uv run --group dev ruff format --check src/purge.py; git diff --stat`, whose last run in the session failed (e
     - PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_purge.py; uv run --group dev ruff check src/purge.py; uv run --group dev ruff format --check src/purge.py; git diff --stat` again under its slice 2, with the same e
    diff --git a/tests/fixtures/board/changes/013-draft-rename/runs/stopped.md b/tests/fixtures/board/changes/013-draft-rename/runs/stopped.md
    index 351af726..4f056adb 100644
    --- a/tests/fixtures/board/changes/013-draft-rename/runs/stopped.md
    +++ b/tests/fixtures/board/changes/013-draft-rename/runs/stopped.md
    @@ -1,7 +1,7 @@
     STOPPED: mend
     NEXT: rerun /sdlc-factory:build 013, or /sdlc:ship 013

    -A reply lacked its ## Evidence, or held answers that disagree. Rerunning /sdlc-factory:build 013 asks an agent again, once, for the reply in its shape; if that reply still lacks it, a rerun can ask it once more in a fresh session, or ship
    +A reply lacked its ## Evidence, held answers that disagree, or no answer line the script reads. Rerunning /sdlc-factory:build 013 asks an agent again, once, for the reply in its shape; if that reply still lacks it, a rerun can ask it once

     - PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_rename.py; uv run --group dev ruff check src/rename.py; uv run --group dev ruff format --check src/rename.py; git diff --stat`, whose last run in the session failed
     - PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_rename.py; uv run --group dev ruff check src/rename.py; uv run --group dev ruff format --check src/rename.py; git diff --stat` again under its slice 2, with the sam

### Call 5

Command:
    git diff -- tests/test_land.py; grep -n "def test_a_landing_verdict_that_disagrees_is_mended" -B5 -A55 tests/test_land.py; sed -n 3770,3900p plugins/factory/scripts/landing.py; grep -n "land-verdicts\|reask" plugins/factory/skills/land/SKILL.md | head -40
Exit: 0
Output:
        elif gate and gate["current"] is None:
            out["next"] = "gate"
        elif accept is None:
            out["next"] = "accept"
        elif missing:
            out["next"] = "review"
        elif asks and verified is None:
            out["next"] = "arbitrate"
        elif verified and verified["kept"]:
            out["next"], out["problems"] = (
                "stop",
                [f"the landing review kept {len(verified['kept'])} change(s): ship it by hand"],
            )
        else:
            out["next"] = "pass"
        return out
    266:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
    332:- `reask`: a landing reply from each role in the reading's `verdict`'s `reask` still won't read
    339:  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>`;
    341:  then Step 4 without the loop. A reply that still won't read after its reask stops the landing

### Call 6

Command:
    grep -n "^def _landing\b\|^def _run\b\|^def _replies\|^def _folder\|^from\|^import\|^factory\b\|SPEC\.loader\|def _recorded" -A22 tests/test_land.py | head -150; grep -rn "def _replies\|def fake_claude\|def _claude" -A30 tests/*.py | head -80; sed -n 255,345p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      Step 4, without the loop:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --stop
      ```

    - `reask`: a landing reply from each role in the reading's `verdict`'s `reask` still won't read
      after its one mend. Show the stop's reason, then ask the person with `AskUserQuestion`, `header`
      the skill's name, three answers in this order: `ask it afresh` (one fresh session of each role,
      a paid run), `leave <NNN> out` and `stop the train`. Nothing is written before the answer, and
      dismissed or empty runs nothing. Then run only the chosen one: `ask it afresh`, once for each
      role, in the background, all together, behind the harness's prompt (a paid run, so no rule
      grants it):
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>`;
      `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
      then Step 4 without the loop. A reply that still won't read after its reask stops the landing
      round, and the loop leaves the change out, naming `/sdlc:ship` as the way to land it.
    - `accept` (checks not cleared: show the person the stop's reason, which names each command), or
      a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
      <NNN>`) as above, behind the harness's prompt; the cases never run again once run, since each

### Call 7

Command:
    S=$(mktemp -d /tmp/b301r2.XXXXXX); cat > "$S/test_e2e.py" <<'EOF'
    import json, os, subprocess
    from pathlib import Path

    import test_land as t
    from train_driver import fake_claude

    FACTORY = t.ROOT / "plugins" / "factory" / "scripts" / "factory.py"


    def cli(tree, *args):
        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
        out = subprocess.run(
            ["uv", "run", "--quiet", "--script", str(FACTORY), *args],
            cwd=tree, capture_output=True, encoding="utf-8", env=env,
        )
        print(f"--- factory.py {' '.join(args)} -> exit {out.returncode}")
        try:
            data = json.loads(out.stdout)
        except ValueError:
            print(out.stdout, out.stderr)
            raise
        keys = ("next", "mend", "reask", "missing", "problems", "problem", "task", "role", "resumed")
        print({k: data[k] for k in keys if k in data})
        return data


    def test_landing_ladder(tmp_path, capsys, monkeypatch):
        for name, reply in (("sentence", "I started on it.\n"), ("late", "All good. VERDICT: PASS\n")):
            sub = tmp_path / name
            sub.mkdir()
            root, tree = t._landing(sub, capsys)
            calls = fake_claude(sub, monkeypatch, {"reviewer-behaviour": {"reply": reply}})
            with capsys.disabled():
                print(f"\n===== {name}")
                agent = ("agent", "001", "--role", "behaviour", "--task")
                cli(tree, *agent, "land-review")
                cli(tree, "land-verdicts", "001")
                cli(tree, *agent, "land-mend")
                cli(tree, "land-verdicts", "001")
                cli(tree, *agent, "land-reask")
                cli(tree, "land-verdicts", "001")
                for c in calls():
                    print("PROMPT:", c["prompt"][-420:])
                runs = t._folder(tree) / "runs"
                for f in sorted(runs.iterdir()):
                    if "mend" in f.name or f.name.endswith("sessions"):
                        print(f.name, f.read_text().strip())
    EOF
    echo $S; PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir "$S" -c /dev/null "$S/test_e2e.py"
Exit: 0
Output:
    behaviour land-1 reask verdict-lines
    mended behaviour land-1
    behaviour land-1 reask
    reviewer-behaviour.sessions 0a2133d1-2fd2-4851-8ff3-111810965993
    .
    =============================== warnings summary ===============================
    tests/test_land.py:110
      <path-to-clone>/.claude/worktrees/301-missing-verdict-mends/tests/test_land.py:110: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to avoid this warning - fo
        @pytest.mark.portable

    tests/test_land.py:4040
      <path-to-clone>/.claude/worktrees/301-missing-verdict-mends/tests/test_land.py:4040: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to avoid this warning - f
        @pytest.mark.portable

    tests/test_land.py:4187
      <path-to-clone>/.claude/worktrees/301-missing-verdict-mends/tests/test_land.py:4187: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to avoid this warning - f
        @pytest.mark.portable

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    1 passed, 3 warnings in 21.29s

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended tests/test_land.py::test_a_landing_review_missing_an_exit_is_mended_not_stopped tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed tests/test_factory_loop.py::test_a_stop_names_its_way
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed in 10.28s

### Call 9

Command:
    d=$(mktemp -d /tmp/b301r2base.XXXXXX) && git archive main plugins scripts templates defaults guide .claude-plugin tests pyproject.toml uv.lock | tar -x -C $d && cp tests/test_land.py $d/tests/ && uv run --project $d --directory $d --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped
Exit: 1
Output:
            naming `/sdlc:ship`."""
            root, tree = _landing(tmp_path, capsys)
            folder = _folder(tree)
            reply = folder / "reviews" / "land-1" / "behaviour.md"
            unread = "I started on it.\n"
            reply.write_text(unread, encoding="utf-8")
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
    FAILED tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped
    1 failed in 2.59s

### Call 10

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py -k "stopped or mend"; git status --short
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..s............s.................................                        [100%]
    47 passed, 2 skipped, 375 deselected in 4.71s
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M tests/fixtures/board/changes/006-draft-purge/runs/stopped.md
     M tests/fixtures/board/changes/013-draft-rename/runs/stopped.md
     M tests/test_factory_agent.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_prompts.py
    ?? .sdlc/work/301-missing-verdict-mends/
    ?? tests/prompts/mend-no-decision.txt
    ?? tests/prompts/mend-no-verdict.txt

### Call 11

Command:
    PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir /tmp/b301r2.UhA3Ba -c /dev/null /tmp/b301r2.UhA3Ba/test_e2e.py
Exit: 0
Output:
    behaviour land-1 reask verdict-lines
    mended behaviour land-1
    behaviour land-1 reask
    reviewer-behaviour.sessions 1d9074a9-4074-410c-a892-c39f623a98d8
    .
    =============================== warnings summary ===============================
    tests/test_land.py:110
      <path-to-clone>/.claude/worktrees/301-missing-verdict-mends/tests/test_land.py:110: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to avoid this warning - fo
        @pytest.mark.portable

    tests/test_land.py:4040
      <path-to-clone>/.claude/worktrees/301-missing-verdict-mends/tests/test_land.py:4040: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to avoid this warning - f
        @pytest.mark.portable

    tests/test_land.py:4187
      <path-to-clone>/.claude/worktrees/301-missing-verdict-mends/tests/test_land.py:4187: PytestUnknownMarkWarning: Unknown pytest.mark.portable - is this a typo?  You can register custom marks to avoid this warning - f
        @pytest.mark.portable

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    1 passed, 3 warnings in 8.19s

