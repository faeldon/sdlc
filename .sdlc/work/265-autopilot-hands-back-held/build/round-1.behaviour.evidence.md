# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 763e25cf-9d85-4632-b214-f2d9eb9d67bb
Task: review

### Call 1

Command:
    cd .sdlc/work/265-autopilot-hands-back-held && ls; cat intent.md; cat build/round-1.gate.md | head -30; cat checks.md; cat decisions.md 2>/dev/null | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)
    # Decisions

    - [ ] D1 (builder round 1, default): Hand back a held ESCALATE at `stage: test` as well as a held READY, as the supervisor's step 3 does for any finished run. Going ahead unless told otherwise.
      - OPTION: both READY and ESCALATE — matches the supervisor and the run that isn't held (`finish()` already moves an ESCALATE it doesn't hold to `test`); `land-check` still reports an ESCALATE as one
      - OPTION: READY only — a held ESCALATE stays at `build`, so the person moves it by hand, the step this change removes
      - WHY: the intent's open question; one rule for both decisions matches what the supervisor does
    69797a0 Close 260-card-stop-one-line
    3e13c7b A board card says in one line what a stop needs, and keeps the raw problems folded
    5e48a3d Close 259-evidence-citable-commands

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/265-autopilot-hands-back-held && git status --short; git diff HEAD --stat; git diff HEAD -- plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    +        intent = tree / factory.work_rel(tree) / name / "intent.md"
    +        if not intent.is_file():
    +            continue
    +        if factory.frontmatter(intent.read_text(encoding="utf-8")).get("stage") != "build":
    +            continue
    +        result = run_step(main, commands("finish", num=name.split("-")[0])[0], tree)
    +        if why := _failed(result):
    +            note(main, state, name, f"not handed back at stage: test: {why}")
    +        else:
    +            note(main, state, name, "handed back at stage: test, held for your landing")
    +
    +
     def end_run(main: Path, state: dict) -> int:
         where = factory._slot_dir(main)
         if where:
             (where / AUTOPILOT_CANCEL).unlink(missing_ok=True)
    +    hand_back(main, state)
         state["ended"] = {"at": _stamp(), "reason": end_reason(state)}
         if isinstance(state.get("register"), dict):
             state["register"]["end"] = register_ids(main)

### Call 3

Command:
    git diff HEAD -- tests/test_autopilot.py | grep '^+def '; uv run --group dev pytest tests/test_autopilot.py -q -k "hand or held or finish" 2>&1 | tail -8
Exit: 0
Output:
    +def _stage_of(folder: Path) -> str | None:
    +def _held_change(tmp_path, capsys, monkeypatch, readings, refuse_test: int = 0) -> tuple:
    +def test_a_held_ready_change_is_handed_back_at_stage_test(tmp_path, capsys, monkeypatch) -> None:
    +def test_a_held_change_whose_run_is_not_done_stays_at_build(tmp_path, capsys, monkeypatch) -> None:
    +def test_the_run_s_end_hands_back_a_held_change_it_missed(tmp_path, capsys, monkeypatch) -> None:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............                                                          [100%]
    15 passed, 87 deselected in 57.78s

### Call 4

Command:
    grep -n "land-check\|land_check" tests/test_autopilot.py | head
Exit: 0
Output:
    258:    `SIGNAL_KINDS`; and `land-check` prints them as `signal_kinds`."""
    293:    # `land-check` prints each change's kinds beside its signals.
    304:    code, out = _run(capsys, L.cmd_land_check, root, [])
    312:    """250 R11: a change whose `land-check` signals include a person's step is held for the
    322:    outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
    723:        if argv[0] == "land-check":
    998:        if template[0] == "land-check" and argv[0] == "land-check":
    1291:    "excluded": (ENABLED, "land-check excludes it"),
    1340:        if argv[0] == "land-check" and cause in ("excluded", "cases"):
    1403:    step 3 does, so `land-check` (through `ready()`) lists it; it is still held, never landed."""

## Run 2

Session: d5624b71-9221-4122-8021-d6f36f2b178c
Task: mend

### Call 1

Command:
    cat .sdlc/work/265-autopilot-hands-back-held/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/265-autopilot-hands-back-held/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    git diff $(git merge-base HEAD main) --stat; ls .sdlc/work/265-autopilot-hands-back-held
Exit: 0
Output:
     plugins/factory/README.md            |  4 ++-
     plugins/factory/scripts/autopilot.py | 29 +++++++++++++++--
     tests/test_autopilot.py              | 63 ++++++++++++++++++++++++++++++++++++
     3 files changed, 93 insertions(+), 3 deletions(-)
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs

### Call 3

Command:
    git diff $(git merge-base HEAD main) -- plugins/factory/scripts/autopilot.py tests/test_autopilot.py
Exit: 0
Output:
    +    assert mine["place"] == "held" and _stage_of(folder) == "build"
    +    assert not [a for _, a in steps.ran("stage") if a[2] == "test"]
    +    assert factory.ready(root) == []
    +
    +
    +def test_the_run_s_end_hands_back_a_held_change_it_missed(tmp_path, capsys, monkeypatch) -> None:
    +    """265: a held change whose `verdicts` read `done` but which the hold left at `stage: build`
    +    (its move refused) is moved to `stage: test` as the run ends, and its record says so."""
    +    root, steps, _ = _held_change(tmp_path, capsys, monkeypatch, list(HAPPY), refuse_test=1)
    +    name, mine, folder = _only(root)
    +    assert mine["place"] == "held" and "touches guarded paths" in mine["why"]
    +    assert len([a for _, a in steps.ran("stage") if a[2] == "test"]) == 2
    +    assert _stage_of(folder) == "test"
    +    record = (folder / "runs" / "autopilot.md").read_text(encoding="utf-8")
    +    assert "handed back at stage: test" in record
    +
    +
     def test_autopilot_runs_no_paid_or_unlisted_command(tmp_path, capsys, monkeypatch) -> None:
         """R21: acceptance checks every one of which `read_only_command()` passes run through
         `accept` before the train; one it refuses holds the change; `cases` and `run-cases` never

### Call 4

Command:
    cat .sdlc/work/265-autopilot-hands-back-held/decisions.md
Exit: 0
Output:
    # Decisions

    - [ ] D1 (builder round 1, default): Hand back a held ESCALATE at `stage: test` as well as a held READY, as the supervisor's step 3 does for any finished run. Going ahead unless told otherwise.
      - OPTION: both READY and ESCALATE — matches the supervisor and the run that isn't held (`finish()` already moves an ESCALATE it doesn't hold to `test`); `land-check` still reports an ESCALATE as one
      - OPTION: READY only — a held ESCALATE stays at `build`, so the person moves it by hand, the step this change removes
      - WHY: the intent's open question; one rule for both decisions matches what the supervisor does

### Call 5

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -k "handed_back or stays_at_build or hands_back_a_held" -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 99 deselected in 29.49s

## Run 3

Session: 9a18c46b-b100-4ebf-a73e-63458ee6d4ce
Task: reask

### Call 1

Command:
    git diff $(git merge-base HEAD main) --stat
Exit: 0
Output:
     plugins/factory/README.md            |  4 ++-
     plugins/factory/scripts/autopilot.py | 29 +++++++++++++++--
     tests/test_autopilot.py              | 63 ++++++++++++++++++++++++++++++++++++
     3 files changed, 93 insertions(+), 3 deletions(-)

### Call 2

Command:
    ls .sdlc/work/265-autopilot-hands-back-held
Exit: 0
Output:
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs

### Call 3

Command:
    cat .sdlc/work/265-autopilot-hands-back-held/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/265-autopilot-hands-back-held/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 4

Command:
    git diff $(git merge-base HEAD main) -- plugins/factory/scripts/autopilot.py tests/test_autopilot.py plugins/factory/README.md
Exit: 0
Output:
    +    assert mine["place"] == "held" and _stage_of(folder) == "build"
    +    assert not [a for _, a in steps.ran("stage") if a[2] == "test"]
    +    assert factory.ready(root) == []
    +
    +
    +def test_the_run_s_end_hands_back_a_held_change_it_missed(tmp_path, capsys, monkeypatch) -> None:
    +    """265: a held change whose `verdicts` read `done` but which the hold left at `stage: build`
    +    (its move refused) is moved to `stage: test` as the run ends, and its record says so."""
    +    root, steps, _ = _held_change(tmp_path, capsys, monkeypatch, list(HAPPY), refuse_test=1)
    +    name, mine, folder = _only(root)
    +    assert mine["place"] == "held" and "touches guarded paths" in mine["why"]
    +    assert len([a for _, a in steps.ran("stage") if a[2] == "test"]) == 2
    +    assert _stage_of(folder) == "test"
    +    record = (folder / "runs" / "autopilot.md").read_text(encoding="utf-8")
    +    assert "handed back at stage: test" in record
    +
    +
     def test_autopilot_runs_no_paid_or_unlisted_command(tmp_path, capsys, monkeypatch) -> None:
         """R21: acceptance checks every one of which `read_only_command()` passes run through
         `accept` before the train; one it refuses holds the change; `cases` and `run-cases` never

### Call 5

Command:
    cat .sdlc/work/265-autopilot-hands-back-held/decisions.md
Exit: 0
Output:
    # Decisions

    - [ ] D1 (builder round 1, default): Hand back a held ESCALATE at `stage: test` as well as a held READY, as the supervisor's step 3 does for any finished run. Going ahead unless told otherwise.
      - OPTION: both READY and ESCALATE — matches the supervisor and the run that isn't held (`finish()` already moves an ESCALATE it doesn't hold to `test`); `land-check` still reports an ESCALATE as one
      - OPTION: READY only — a held ESCALATE stays at `build`, so the person moves it by hand, the step this change removes
      - WHY: the intent's open question; one rule for both decisions matches what the supervisor does

### Call 6

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -k "hand or held or finish"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............                                                          [100%]
    15 passed, 87 deselected in 26.97s

### Call 7

Command:
    git diff HEAD -- tests/test_autopilot.py
Exit: 0
Output:
    +    assert mine["place"] == "held" and _stage_of(folder) == "build"
    +    assert not [a for _, a in steps.ran("stage") if a[2] == "test"]
    +    assert factory.ready(root) == []
    +
    +
    +def test_the_run_s_end_hands_back_a_held_change_it_missed(tmp_path, capsys, monkeypatch) -> None:
    +    """265: a held change whose `verdicts` read `done` but which the hold left at `stage: build`
    +    (its move refused) is moved to `stage: test` as the run ends, and its record says so."""
    +    root, steps, _ = _held_change(tmp_path, capsys, monkeypatch, list(HAPPY), refuse_test=1)
    +    name, mine, folder = _only(root)
    +    assert mine["place"] == "held" and "touches guarded paths" in mine["why"]
    +    assert len([a for _, a in steps.ran("stage") if a[2] == "test"]) == 2
    +    assert _stage_of(folder) == "test"
    +    record = (folder / "runs" / "autopilot.md").read_text(encoding="utf-8")
    +    assert "handed back at stage: test" in record
    +
    +
     def test_autopilot_runs_no_paid_or_unlisted_command(tmp_path, capsys, monkeypatch) -> None:
         """R21: acceptance checks every one of which `read_only_command()` passes run through
         `accept` before the train; one it refuses holds the change; `cases` and `run-cases` never

