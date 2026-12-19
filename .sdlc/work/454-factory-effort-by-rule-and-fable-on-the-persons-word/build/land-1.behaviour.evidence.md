# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7e4985ce-880f-46a1-86ec-b703dc8af02e
Task: land-review

### Call 1

Command:
    ls .sdlc/work/454-*/ .sdlc/work/454-*/build | head -50; git diff --stat a0fd215947b6aabe5f6fdb9d46634f645f1cb775...HEAD | tail -30
Exit: 0
Output:
     .../runs/spec-questions.md                         |   21 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  166 ++
     AGENTS.md                                          |   13 +-
     plugins/factory/README.md                          |   71 +-
     plugins/factory/scripts/autopilot.py               |    7 +
     plugins/factory/scripts/factory.py                 |  563 +++-
     plugins/factory/scripts/holding.py                 |    4 +-
     plugins/factory/scripts/run_state.py               |    4 +-
     plugins/factory/skills/build/SKILL.md              |   49 +-
     tests/test_autopilot.py                            |   67 +
     tests/test_factory_agent.py                        |  314 +-
     tests/test_factory_depth.py                        |  128 +-
     tests/test_factory_loop.py                         |    1 +
     tests/test_factory_seed.py                         |   29 +-
     tests/test_holding.py                              |   27 +
     tests/test_land.py                                 |   30 +
     tests/test_train.py                                |    1 +
     51 files changed, 5612 insertions(+), 90 deletions(-)

### Call 2

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config
Exit: 0
Output:
      "effort": {
        "spec-writer": "high",
        "builder": "medium",
        "code": "medium",
        "security": "high",
        "test": "medium",
        "behaviour": "medium",
        "ui": "medium",
        "ux": "medium",
        "docs": "medium",
        "arbiter": "medium",
        "approver": "medium",
        "resolver": "medium",
        "autopilot-planner": "medium",
        "intent-writer": "medium",
        "sensitive-builder": "high",
        "fable": "high"
      },
      "warnings": []
    }

### Call 3

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py tests/test_autopilot.py -k "effort or fable or resumed or session_start or workflows or every_session or cost_row or landing_fix or approving_hold or autopilot_never"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................................                                        [100%]
    33 passed in 13.91s

### Call 4

Command:
    grep -c -e 'yes, on Fable' -e 'factory.py fable' -e 'argument-hint' plugins/factory/skills/build/SKILL.md; grep -c -e 'session-start.jsonl' -e 'CLAUDE_CODE_DISABLE_WORKFLOWS=1' -e 'sensitive-builder' plugins/factory/README.md; grep -c 'starts a session on Fable' AGENTS.md
Exit: 0
Output:
    7
    5
    1

