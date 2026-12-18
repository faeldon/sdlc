# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f14d71fc-9812-4a91-a550-940a91f20fe7
Task: land-review

### Call 1

Command:
    ls .sdlc/work/435-*/ .sdlc/work/435-*/build && cat .sdlc/work/435-*/intent.md && git diff 016f6b2c4e1dd5e18bebbd82e0f4f829e42b74c2...HEAD --stat
Exit: 0
Output:
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  104 +
     AGENTS.md                                          |    3 +
     docs/FEATURES.md                                   |    2 +
     docs/REFERENCE.md                                  |   22 +-
     plugins/factory/README.md                          |   19 +-
     plugins/factory/scripts/factory.py                 |  231 +-
     plugins/factory/skills/build/SKILL.md              |   14 +
     plugins/factory/skills/land/SKILL.md               |   14 +
     scripts/board.html                                 |    4 +
     scripts/board.py                                   |   21 +-
     scripts/factory_records.py                         |   38 +
     scripts/sdlc.py                                    |  121 +-
     skills/status/SKILL.md                             |    6 +-
     tests/test_board.py                                |    8 +-
     tests/test_factory_sweep.py                        |  420 +++
     tests/test_modules.py                              |   34 +
     tests/test_skills.py                               |    4 +-
     tests/test_stalled.py                              |  199 ++
     61 files changed, 6175 insertions(+), 20 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/435-*/ && cat .sdlc/work/435-*/checks.md; cat .sdlc/work/435-*/build/land-1.md | head -30; grep -n "sweep" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    - **`tests/test_skills.py`:** the land rule list is now `config`, `sdlc-path`, `land-check`, `train`, `instruct` and `sweep`, with 435's R13 comment.

    **A mistake I fixed along the way:** a first scripted edit cut the tails off `tests/test_modules.py` and `tests/test_skills.py`. I rebuilt both from the index stages with read-only `git show`. The final diff against `HEAD` is additions only

    I noticed nothing else to flag.

    ## Evidence

    ```
    $ uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_skills.py
    $ uv run --group dev pytest -q -n 4 tests/test_sdlc.py -k "status or stall or instruction"
    ```
    231:    "cases", "land-fix", "ready", "sweep", "escapes", "report-dir", "score", "slice", "answer",
    6031:# matching another's longer slug (a slug holds no dot). `sweep` and `sdlc.py` (`busy_held()`,
    7992:# when. `sweep` and `sdlc.py`'s status and board read it (`factory_records.py`'s copies, pinned).
    8000:# Minutes a step the supervisor owes may sit with nothing running before `sweep`, `status` and
    10443:def cmd_sweep(root: Path, now: datetime | None = None) -> int:
    10478:    "sweep",
    10481:def cli_sweep(root: Path, args) -> int:
    10482:    return cmd_sweep(root)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/435-*/ && head -12 .sdlc/work/435-*/build/land-1.gate.md; uv run --quiet --script plugins/factory/scripts/factory.py sweep; echo "exit $?"
Exit: 0
Output:
          "change": "436-setup-commits-what-it-wrote",
          "next": "review",
          "round": 1,
          "owed": "supervisor",
          "live": false,
          "idle_since": null,
          "stalled": null
        },
        {
          "change": "437-release-units",
          "next": "build",
          "round": 1,
          "owed": "supervisor",
          "live": false,
          "idle_since": null,
          "stalled": null
        }
      ]
    }
    exit 0

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/435-*/ && uv run --group dev pytest -q -n 2 tests/test_stalled.py tests/test_factory_sweep.py 2>&1 | tail -4
Exit: 0
Output:
    bringing up nodes...

    ........................................                                 [100%]
    40 passed in 9.93s

### Call 5

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py sweep
Exit: 0
Output:
        {
          "change": "436-setup-commits-what-it-wrote",
          "next": "review",
          "round": 1,
          "owed": "supervisor",
          "live": false,
          "idle_since": null,
          "stalled": null
        },
        {
          "change": "437-release-units",
          "next": "build",
          "round": 1,
          "owed": "supervisor",
          "live": false,
          "idle_since": null,
          "stalled": null
        }
      ]
    }

### Call 6

Command:
    uv run --group dev pytest -q -n 2 tests/test_stalled.py tests/test_factory_sweep.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................                                 [100%]
    40 passed in 45.30s

