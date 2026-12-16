# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e9d47e67-623b-4096-82ae-d77bd1256142
Task: land-review

### Call 1

Command:
    ls .sdlc/work/401-board-cards-tell-the-truth .sdlc/work/401-board-cards-tell-the-truth/build; git diff --stat dec95022ecf5e130691dd584c61726721019b876...HEAD
Exit: 0
Output:
     .../runs/approver.sessions                         |    1 +
     .../runs/builder.sessions                          |    2 +
     .../runs/costs.jsonl                               |    7 +
     .../runs/land-step.md                              |    6 +
     .../runs/machine-use.jsonl                         |   82 ++
     .../runs/machine-waits.jsonl                       |   17 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-ui.sessions                      |    1 +
     .../runs/reviewer-ux.sessions                      |    1 +
     .../401-board-cards-tell-the-truth/runs/step.md    |    6 +
     AGENTS.md                                          |    8 +-
     docs/REFERENCE.md                                  |    5 +-
     plugins/factory/scripts/factory.py                 |    5 +-
     scripts/board.py                                   |   77 +-
     scripts/factory_records.py                         |   31 +-
     scripts/sdlc.py                                    |   44 +-
     tests/test_board.py                                |   94 +-
     34 files changed, 2266 insertions(+), 40 deletions(-)

### Call 2

Command:
    git diff dec95022ecf5e130691dd584c61726721019b876...HEAD -- scripts plugins/factory/scripts tests | head -500; head -30 .sdlc/work/401-board-cards-tell-the-truth/build/land-1.gate.md
Exit: 0
Output:
    Waited: 35.4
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

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py -k "wont_decode or upgraded_run_at_plan or no_loop_running or run_lock_name or no_train_no_lock or train_of_three or precedence" 2>&1 | tail -8
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 525 deselected in 38.79s

