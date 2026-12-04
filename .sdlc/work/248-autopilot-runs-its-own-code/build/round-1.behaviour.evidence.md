# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c762d7f8-f979-4cae-8b6d-166ed94b4923
Task: review

### Call 1

Command:
    cd .sdlc/work/248-autopilot-runs-its-own-code && ls . build reviews 2>&1 | head -40; cat intent.md; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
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

### Call 2

Command:
    git log --oneline -5; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
    d570c77 File 2026-12-04-23
    dd00c4b Close 245-board-shows-what-runs
    61ea88e The board shows what is running, and only what needs you under Needs you
    ed5045b Close 244-evidence-from-transcript
    85589d0 Evidence comes from the agent session's transcript, not the agent's own copy of it
     AGENTS.md                                 |   4 +-
     plugins/factory/README.md                 |  14 ++-
     plugins/factory/scripts/autopilot.py      | 104 ++++++++++++++++-
     plugins/factory/skills/autopilot/SKILL.md |   6 +-
     tests/test_autopilot.py                   | 187 +++++++++++++++++++++++++++++-
     5 files changed, 300 insertions(+), 15 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/248-autopilot-runs-its-own-code && cat .sdlc/work/248-autopilot-runs-its-own-code/spec.md; git diff main -- plugins/factory/scripts/autopilot.py plugins/factory/README.md
Exit: 0
Output:
             f"- change risk limit {cfg['risk']}, weights {json.dumps(cfg['risk_weights'])}",
             f"- guards: {', '.join(cfg['guards']) or 'none'}; a batch waits {cfg['wait']} minutes "
             f"for a nearly ready change; land.batch {land['batch']}",
    +        own_line(main),
             "First candidates toward the goal, in rank order:",
             *[f"- {i['id']} {i.get('title')} ({i.get('label')})" for i in found[:10]],
             *(["- none within the bounds"] if not found else []),
    @@ -1726,9 +1816,11 @@ def cmd_autopilot(
             now = _now()
             # The goal joins the bounds, fixed here once (231 R6), and the register's ids, which the
             # summary counts against its end (R11).
    +        # The running code's digests (248 R4): the loop ends the run once they differ (R5).
             state = {"id": now.strftime(ID_FORMAT), "started": _stamp(now), "bounds": bounds,
                      "config": cfg, "goal": fixed, "register": {"start": register_ids(main)},
    -                 "waves": [], "plans": [], "seeds": {}, "changes": {}, "calls": []}  # fmt: skip
    +                 "code": code_digests(), "waves": [], "plans": [], "seeds": {}, "changes": {},
    +                 "calls": []}  # fmt: skip
             write_state(main, state)
             return factory.emit({"state": "begun", "id": state["id"], "bounds": bounds,
                                  "goal": fixed})  # fmt: skip

### Call 4

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -n auto -k "own_paths or running_code or runs_the_code or never_lands or digests or code_changes or begun_without or preview_names or docs_hold or outside_the_running or quotes_the_preview"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 5.64s

### Call 5

Command:
    cat .sdlc/work/248-autopilot-runs-its-own-code/build/round-1.gate.md | head -12; ls .sdlc/work/248-autopilot-runs-its-own-code; git status --porcelain | head
Exit: 0
Output:
    Command: ./check.sh
    Build: bcb219deadcbf9b1
    Exit: 0
    Seconds: 314.8
    Waited: 0.0
    Tree: unchanged

    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/skills/autopilot/SKILL.md
     M tests/test_autopilot.py
    ?? .sdlc/work/248-autopilot-runs-its-own-code/

### Call 6

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py autopilot --preview 2>&1 | grep -n -i "runs\|read from" | head
Exit: 0
Output:
    103:  "shown": "Goal:\n- M24 \"The gate stays quick with two at once\", from the direction doc, serving G8: 1 candidate within the bounds\n- or M25 \"Autopilot's first goal lands\" (direction, 2 candidates)\n- or M26 \"The factory's new cod

## Run 2

Session: 06407353-576e-4cb5-8278-3daa6c598e3a
Task: mend

### Call 1

Command:
    cat .sdlc/work/248-autopilot-runs-its-own-code/build/round-1.gate.md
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
    uv run --quiet --script plugins/factory/scripts/factory.py autopilot --preview
Exit: 0
Output:
      },
      "candidates": [
        {
          "rule": "milestone",
          "label": "M24 (The gate stays quick with two at once)",
          "title": "Prune the slow and drifted tests",
          "id": "2026-11-22-48",
          "kind": "idea",
          "theme": "tests",
          "issues": [],
          "age_days": 12,
          "command": "/sdlc:intent 2026-11-22-48",
          "group": "ready"
        }
      ],
      "question": "Run autopilot toward M24 \"The gate stays quick with two at once\" (direction) until $None or None hours are spent, review debt reaches 40 or change risk 30, or you turn it off: it plans seeds from the register toward that go
      "shown": "Goal:\n- M24 \"The gate stays quick with two at once\", from the direction doc, serving G8: 1 candidate within the bounds\n- or M25 \"Autopilot's first goal lands\" (direction, 2 candidates)\n- or M26 \"The factory's new code ha
      "warnings": [],
      "land_auto": true
    }

### Call 3

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -n auto -k "own_paths or running_code or runs_the_code or never_lands or digests or code_changes or begun_without or preview_names or docs_hold or outside_the_running or quotes_the_preview"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 1.36s

### Call 4

Command:
    ls .sdlc/work/248-autopilot-runs-its-own-code; cat .sdlc/work/248-autopilot-runs-its-own-code/checks.md
Exit: 1
Output:
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md
    [31m[bat error][0m: '.sdlc/work/248-autopilot-runs-its-own-code/checks.md': No such file or directory (os error 2)

