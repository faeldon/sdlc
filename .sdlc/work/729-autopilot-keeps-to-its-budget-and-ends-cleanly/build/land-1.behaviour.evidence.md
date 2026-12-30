# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 98a36bd6-3594-4002-a79a-e2820289420c
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/729-autopilot-keeps-to-its-budget-and-ends-cleanly; D=.sdlc/work/729-autopilot-keeps-to-its-budget-and-ends-cleanly; cat $D/intent.md; ls $D $D/build; cat $D/checks.md; git diff dc5b41ca07bc4ab311e202ff17a36f0194428119...HEAD --stat
Exit: 0
Output:
     .../runs/owed.md                                   |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    2 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/reviewer-ui.sessions                      |    1 +
     .../runs/reviewer-ux.sessions                      |    1 +
     .../runs/session-start.jsonl                       |   10 +
     .../runs/step.md                                   |    6 +
     plugins/factory/README.md                          |   26 +-
     plugins/factory/scripts/autopilot.py               |  284 ++-
     plugins/factory/scripts/factory.py                 |    8 +-
     plugins/factory/skills/autopilot/SKILL.md          |   17 +-
     scripts/board.py                                   |   15 +-
     tests/test_autopilot.py                            |  324 ++-
     tests/test_modules.py                              |   21 +-
     tests/test_train_lifecycle.py                      |    8 +
     54 files changed, 4387 insertions(+), 68 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/729-autopilot-keeps-to-its-budget-and-ends-cleanly; D=.sdlc/work/729-autopilot-keeps-to-its-budget-and-ends-cleanly; cat $D/build/land-1.gate.md | head -30; SDLC_CPUS=2 uv run --group dev pytest tests/test_autopilot.py tests/test_modules.py -q -n 2 2>&1 | tail -8; uv run --group dev pytest tests/test_autopilot.py -q -k "cancel or landed or train" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:survey
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 48%]
    ........................................................................ [ 64%]
    ........................................................................ [ 80%]
    ........................................................................ [ 96%]
    ...............                                                          [100%]
    447 passed in 29.81s
    ........................                                                 [100%]
    24 passed, 189 deselected in 3.93s

