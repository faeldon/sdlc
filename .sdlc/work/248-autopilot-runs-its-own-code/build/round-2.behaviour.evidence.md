# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6eee4c9e-2b3a-4349-b379-45ba2c790a20
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/248-autopilot-runs-its-own-code; cat .sdlc/work/248-autopilot-runs-its-own-code/build/round-2.gate.md | head -20; git diff --stat HEAD~1 -- tests/test_autopilot.py; grep -n "cancel\|runs\[:5\]\|moved\[:5\]" scripts/../plugins/factory/scripts/autopilot.py | head -30
Exit: 0
Output:
    1414:    if got.get("cancelled"):
    1415:        state["cancel"] = True
    1455:def cancelled(main: Path) -> bool:
    1461:    """The loop (R13–R17, R27): read the cancel file and the budgets, start what may start, at
    1465:    sleeps until its retry in slices of at most `PARK_SLICE` seconds, reading the cancel file
    1466:    and the budgets after each, and ends only once a cancel or a spent hour or dollar cap stops
    1474:    state["cancel"] = False
    1493:            if (cancelled(main) or state.get("code_changed")) and not state["cancel"]:
    1494:                state["cancel"] = True
    1496:                    run_step(main, list(TRAIN_COMMANDS["cancel"]), main)
    1497:            if not state["cancel"]:
    1507:            parked = bool(retries) and not state["cancel"] and not hard_stops(main, state)
    1519:        return f"{CODE_CHANGED}: {', '.join(moved[:5])}"
    1520:    if state.get("cancel"):
    1521:        return "cancelled by autopilot --cancel"
    1792:        refusals.append("an autopilot run is under way: --run resumes it, or --cancel ends it")
    1801:    """`autopilot --preview|--begin|--run|--cancel|--summary`: the one WAIT's words, the run's
    1827:    if mode == "cancel":
    1832:        (where / AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
    1833:        return factory.emit({"state": "cancelling", "after": "the steps in flight"})

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/248-autopilot-runs-its-own-code; git status --short | head; grep -n "code_changed\|def test_.*five\|def test_.*cap\|train --cancel\|\"--cancel\"" tests/test_autopilot.py | head -40
Exit: 0
Output:
    1258:def test_autopilot_runs_no_paid_or_unlisted_command(tmp_path, capsys, monkeypatch) -> None:
    1277:def test_summary_names_every_call_and_no_machine(tmp_path, capsys, monkeypatch) -> None:
    1323:def test_autopilot_prompt_parts_sent_only_under_the_lock(tmp_path, capsys, monkeypatch) -> None:
    1351:def test_an_agent_session_never_carries_the_loops_markers(tmp_path, capsys, monkeypatch) -> None:
    1429:def test_an_agent_run_reads_the_closes_once(tmp_path, capsys, monkeypatch) -> None:
    2064:def test_a_seed_the_planner_leaves_is_left_for_the_person(tmp_path, capsys, monkeypatch) -> None:
    2093:def test_the_intent_brief_carries_the_plan(tmp_path, capsys, monkeypatch) -> None:
    2156:def test_a_run_begun_without_a_goal_resumes(tmp_path, capsys, monkeypatch) -> None:
    2273:def test_a_run_never_lands_the_code_it_runs(tmp_path, capsys, monkeypatch) -> None:
    2297:def test_begin_fixes_the_running_codes_digests(tmp_path, capsys, monkeypatch) -> None:
    2313:def test_a_run_ends_when_its_code_changes_under_it(tmp_path, capsys, monkeypatch) -> None:
    2336:def test_a_run_begun_without_digests_runs_as_before(tmp_path, capsys, monkeypatch) -> None:
    2345:    assert ap.code_changed(state) == []
    2384:def test_the_running_code_cause_names_five_paths_at_most(tmp_path, monkeypatch) -> None:
    2392:def test_the_code_changed_reason_names_five_files_at_most(tmp_path, monkeypatch) -> None:
    2399:    moved = ap.code_changed(state)
    2401:    reason = ap.end_reason({"code_changed": moved})
    2409:    """248 R5: the code changes while a train runs: the loop runs `train --cancel` exactly once,
    2424:        if argv[1] == "--cancel":
    2439:    cancels = [i for i, (_, a) in enumerate(steps.log) if a == ["train", "--cancel"]]

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/248-autopilot-runs-its-own-code; sed -n 2375,2460p tests/test_autopilot.py; uv run --group dev pytest tests/test_autopilot.py -q -k "five or train_is_running or code" 2>&1 | tail -5
Exit: 0
Output:
        steps.hooks["train"] = train
        real_reply = steps.reply

        def reply(argv, cwd):
            if argv[:2] == ["train", "--run"]:
                return {"landed": [], "ejected": [], "stopped": {"next": "cancel", "reason": "x"}}
            return real_reply(argv, cwd)

        steps.reply = reply
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        assert out["reason"].startswith(ap.CODE_CHANGED), out
        cancels = [i for i, (_, a) in enumerate(steps.log) if a == ["train", "--cancel"]]
        assert len(cancels) == 1, steps.log
        after = [a for _, a in steps.log[cancels[0] + 1 :]]
        assert all(a[0] == "train" and a[1] != "--begin" for a in after), after
        assert not out["landed"], out
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed, 82 deselected in 17.50s

## Run 2

Session: a2bffa25-fe9b-44a0-8246-f5c95757f536
Task: mend

### Call 1

Command:
    cat .sdlc/work/248-autopilot-runs-its-own-code/build/round-2.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/248-autopilot-runs-its-own-code/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -k "five or train_is_running or code"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed, 82 deselected in 4.39s

### Call 3

Command:
    cat .sdlc/work/248-autopilot-runs-its-own-code/checks.md; ls .sdlc/work/248-autopilot-runs-its-own-code
Exit: 0
Output:
    [31m[bat error][0m: '.sdlc/work/248-autopilot-runs-its-own-code/checks.md': No such file or directory (os error 2)
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 4

Command:
    grep -n "^## \|^- \*\*R\|^R[0-9]\|^### R" .sdlc/work/248-autopilot-runs-its-own-code/spec.md | head -40; ls .sdlc/work/248-autopilot-runs-its-own-code/reviews .sdlc/work/248-autopilot-runs-its-own-code/reviews/round-1 2>/dev/null; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15
Exit: 0
Output:
    188:## Alternatives rejected
    212:- **Refuse `--begin` where the plugin is read in place.** That rules out this repo's own bounded run
    219:## Verification
    .sdlc/work/248-autopilot-runs-its-own-code/reviews:
    round-1
    round-2

    .sdlc/work/248-autopilot-runs-its-own-code/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md
     AGENTS.md                                 |   4 +-
     plugins/factory/README.md                 |  14 +-
     plugins/factory/scripts/autopilot.py      | 104 +++++++++++-
     plugins/factory/skills/autopilot/SKILL.md |   6 +-
     tests/test_autopilot.py                   | 253 +++++++++++++++++++++++++++++-
     5 files changed, 366 insertions(+), 15 deletions(-)

### Call 5

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -k "own_paths or hold or digest or preview or README or readme"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............                                                          [100%]
    15 passed, 78 deselected in 4.20s

### Call 6

Command:
    grep -n "own_paths\|code_changed\|code_digests\|def hold_causes" plugins/factory/scripts/autopilot.py | head -30
Exit: 0
Output:
    221:    rest of the run is held whatever `guards` says (`own_paths()`, 248), never by this list."""
    603:def own_paths(main: Path) -> list[str]:
    618:def code_digests() -> dict[str, str]:
    637:def code_changed(state: dict) -> list[str]:
    643:    now = code_digests()
    820:def hold_causes(main: Path, tree: Path, folder: Path, mine: dict) -> list[str]:
    822:    `[autopilot] guards`, a path of the code the run runs (`own_paths()`, 248), whatever `guards`
    835:    if runs := factory.risk_paths(changed, own_paths(main)):
    1473:    state.pop("code_changed", None)  # read again: the code as it is now, against `--begin`'s
    1491:            if not state.get("code_changed") and (moved := code_changed(state)):
    1492:                state["code_changed"] = moved
    1493:            if (cancelled(main) or state.get("code_changed")) and not state["cancel"]:
    1518:    if moved := state.get("code_changed"):
    1698:    own = own_paths(main)
    1822:                 "code": code_digests(), "waves": [], "plans": [], "seeds": {}, "changes": {},

