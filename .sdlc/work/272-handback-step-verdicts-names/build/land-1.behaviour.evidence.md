# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 41911e99-f6e0-49e1-bebc-06bcba1de320
Task: land-review

### Call 1

Command:
    ls .sdlc/work/272-handback-step-verdicts-names .sdlc/work/272-handback-step-verdicts-names/build; cat .sdlc/work/272-handback-step-verdicts-names/intent.md; git diff --stat dca251ef4e62a2445833ac308c9a43b7ab6f5ea2...HEAD
Exit: 0
Output:
     .../272-handback-step-verdicts-names/runs/mended   |    1 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/reviewer-ui.sessions                      |    1 +
     .../runs/reviewer-ux.sessions                      |    1 +
     .../272-handback-step-verdicts-names/runs/step.md  |    6 +
     plugins/factory/README.md                          |    5 +-
     plugins/factory/scripts/autopilot.py               |   11 +-
     plugins/factory/scripts/factory.py                 |    2 +-
     plugins/factory/scripts/run_state.py               |    4 +
     plugins/factory/skills/build/SKILL.md              |   15 +-
     scripts/board.py                                   |    7 +-
     tests/test_autopilot.py                            |   14 +
     tests/test_board.py                                |    9 +
     tests/test_factory_loop.py                         |   14 +
     tests/test_skills.py                               |    6 +-
     41 files changed, 1981 insertions(+), 17 deletions(-)

### Call 2

Command:
    git diff dca251ef4e62a2445833ac308c9a43b7ab6f5ea2...HEAD -- plugins scripts tests; head -20 .sdlc/work/272-handback-step-verdicts-names/build/round-1.gate.md; ls .sdlc/work/272-handback-step-verdicts-names/checks.md
Exit: 1
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 9fed08ebfeac54df
    Exit: 0
    Seconds: 281.2
    Waited: 2773.6
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    ls: .sdlc/work/272-handback-step-verdicts-names/checks.md: No such file or directory

### Call 3

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_decision_at_stage_build_is_handed_back_before_done tests/test_board.py::test_a_handback_step_fills_the_track tests/test_skills.py::test_the_build_skill_handles_every_step_verdicts_names 2>&1 | tail -5; git diff dca251ef4e62a2445833ac308c9a43b7ab6f5ea2...HEAD -- plugins/factory/scripts/run_state.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 68.63s (0:01:08)
    diff --git a/plugins/factory/scripts/run_state.py b/plugins/factory/scripts/run_state.py
    index ef58d1f..facffbb 100644
    --- a/plugins/factory/scripts/run_state.py
    +++ b/plugins/factory/scripts/run_state.py
    @@ -274,6 +274,10 @@ def loop_state(
             out["next"], out["round"] = "spec", upgrade["round"]
             spec = folder / "spec.md"
             out["written"] = spec.is_file() and not factory._scaffold(spec.read_text(encoding="utf-8"))
    +    elif decision and stage == "build":
    +        # The move to `stage: test` is a step the loop names (272), never one to remember; only
    +        # `stage` writes it, so a change still at `build` reads `handback` until it has run.
    +        out["next"] = "handback"
         elif decision:
             out["next"] = "done"
         elif restart and restart["round"] > built:

### Call 4

Command:
    cat .sdlc/work/272-handback-step-verdicts-names/build/round-1.gate.md | head -3
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

