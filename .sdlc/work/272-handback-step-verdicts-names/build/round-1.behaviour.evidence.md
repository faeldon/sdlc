# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6d6902d8-1beb-42ce-8a06-95339c036528
Task: review

### Call 1

Command:
    cd .sdlc/work/272-handback-step-verdicts-names && ls . build reviews 2>/dev/null; cat intent.md; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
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
    # Decisions

    - [ ] D1 (builder round 1, default): Ship 272 independently of 265, in either order. Going ahead unless told otherwise.
      - OPTION: either order — autopilot sends `handback` to the same `finish()` as `done`, so a change it holds still stays at `stage: build` and 265 can hand those back with or without this change; downside: a held change reads `handback` ins
      - OPTION: after 265 — 265 can build on `handback` directly; downside: this fix waits on 265
      - WHY: the intent's open question; nothing in this change depends on 265

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/272-handback-step-verdicts-names && git diff $(git merge-base HEAD main)..HEAD --stat | tail -20; git diff $(git merge-base HEAD main) -- plugins/factory/scripts plugins/factory/skills | head -250
Exit: 0
Output:
    +     ```bash
    +     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
    +     ```
    +
    +     A refusal is a stop for the change, reported; it stays at `stage: build`.
    +   - **`done`**: the change is handed back, at `stage: test`. Go to Step 4.
        - **`stop`**: report its `problems` for the change, and leave it. It stays at `stage: build`,
          and the other changes run on. A reviewer reply with no verdict the script reads, a decision
          with none, a third red gate in a round, or `HEAD` moving (an agent committed) is a stop:
    @@ -523,11 +531,6 @@ the next step for that change. A `problem` is a stop, reported for that change a
          sentence, which the board and `/sdlc:status` show the person. Name that sentence in your
          report. Never write, edit or delete `runs/stopped.md` yourself: only a reading that finds the
          cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.
    -3. **Hand it back.**
    -
    -   ```bash
    -   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
    -   ```

     ## Step 4 — Report it ready to ship

### Call 3

Command:
    git diff $(git merge-base HEAD main) --stat | cat; grep -rn '"done"' plugins/factory/scripts scripts --include=*.py | grep -i -E 'next|verdict|reading' | head -20
Exit: 0
Output:
     plugins/factory/README.md             |  5 +++--
     plugins/factory/scripts/autopilot.py  | 11 +++++++----
     plugins/factory/scripts/factory.py    |  2 +-
     plugins/factory/scripts/run_state.py  |  4 ++++
     plugins/factory/skills/build/SKILL.md | 15 +++++++++------
     scripts/board.py                      |  7 ++++---
     tests/test_autopilot.py               | 14 ++++++++++++++
     tests/test_board.py                   |  9 +++++++++
     tests/test_factory_loop.py            | 14 ++++++++++++++
     tests/test_skills.py                  |  6 +++++-
     10 files changed, 70 insertions(+), 17 deletions(-)
    (eval):1: no matches found: --include=*.py

### Call 4

Command:
    git diff $(git merge-base HEAD main) -- scripts/board.py tests/test_factory_loop.py | cat; uv run --group dev pytest -q tests/test_factory_loop.py tests/test_board.py tests/test_autopilot.py tests/test_skills.py -k "handback or done or step" 2>&1 | tail -8
Exit: 0
Output:
    +    root = _change(tmp_path, stage="build")
    +    _round(root, 1)
    +    folder = root / ".sdlc" / "work" / NAME
    +    (folder / "decision.md").write_text("DECISION: READY\n\nAll pass.\n", encoding="utf-8")
    +    out = _verdicts(root, capsys)
    +    assert (out["next"], out["decision"], out["round"]) == ("handback", "READY", None), out
    +    assert "stage: build" in (folder / "intent.md").read_text(encoding="utf-8")
    +    _run(capsys, factory.cmd_stage, root, "008", "test")
    +    assert _verdicts(root, capsys)["next"] == "done"
    +
    +
     def test_a_reply_without_a_verdict_stops_the_run(tmp_path, capsys) -> None:
         root = _change(tmp_path)
         _round(root, 1)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........................................ss........................... [ 29%]
    ........s.sssssss...................s............................s...... [ 58%]
    ...................sssssss.............sssss........s......s.....s....s. [ 88%]
    ..s..........................                                            [100%]
    216 passed, 29 skipped, 877 deselected in 39.99s

## Run 2

Session: c82de02c-e71a-4783-ab0b-9bef36f636d2
Task: mend

### Call 1

Command:
    cat .sdlc/work/272-handback-step-verdicts-names/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/272-handback-step-verdicts-names/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_board.py tests/test_autopilot.py tests/test_skills.py -k "handback or done or step"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........................................ss........................... [ 29%]
    ........s.sssssss...................s............................s...... [ 58%]
    ...................sssssss.............sssss........s......s.....s....s. [ 88%]
    ..s..........................                                            [100%]
    216 passed, 29 skipped, 877 deselected in 35.40s

### Call 3

Command:
    git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) --stat; grep -rn "handback" plugins/factory --include=*.py --include=*.md | head -30
Exit: 0
Output:
     plugins/factory/README.md             |  5 +++--
     plugins/factory/scripts/autopilot.py  | 11 +++++++----
     plugins/factory/scripts/factory.py    |  2 +-
     plugins/factory/scripts/run_state.py  |  4 ++++
     plugins/factory/skills/build/SKILL.md | 15 +++++++++------
     scripts/board.py                      |  7 ++++---
     tests/test_autopilot.py               | 14 ++++++++++++++
     tests/test_board.py                   |  9 +++++++++
     tests/test_factory_loop.py            | 14 ++++++++++++++
     tests/test_skills.py                  |  6 +++++-
     10 files changed, 70 insertions(+), 17 deletions(-)
    (eval):1: no matches found: --include=*.py

### Call 4

Command:
    git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) -- plugins/factory/scripts scripts/board.py plugins/factory/skills
Exit: 0
Output:
     # A factory card's step track: the six positions of a round, and where each step the record names
     # sits on it (`fix` is the gate, fixing; `parked` the gate, waiting on a host resource; a step
     # from before the verifier became the arbiter is read as its name now, `factory_records.RENAMED`).
    -# A pause (`factory_records.PAUSES`, `factory.py`'s) keeps the position it paused at; `done` is
    -# past them all. An estimate never fills its bar past `CAP` while the step runs.
    +# A pause (`factory_records.PAUSES`, `factory.py`'s) keeps the position it paused at; `done`, and
    +# `handback`, the decision in and only the move to `stage: test` owed, are past them all. An
    +# estimate never fills its bar past `CAP` while the step runs.
     TRACK = ("build", "gate", "review", "arbitrate", "rework", "approve")
     AT = {
         "build": 0, "gate": 1, "fix": 1, "parked": 1, "review": 2, "arbitrate": 3, "rework": 4,
    @@ -556,7 +557,7 @@ def _progress(
         paused = step in sdlc.factory_records.PAUSES
         after = renamed.get(rec.get("after") or "", rec.get("after") or "")
         at = AT.get(after) if paused else AT.get(step)
    -    if step == "done":
    +    if step in ("handback", "done"):
             at = len(TRACK)
         if at is None:
             return None

