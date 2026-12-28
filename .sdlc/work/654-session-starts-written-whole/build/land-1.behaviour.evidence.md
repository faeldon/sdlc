# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 992aa295-92e7-4786-b4a6-407f11e4e204
Task: land-review

### Call 1

Command:
    ls .sdlc/work/654-session-starts-written-whole .sdlc/work/654-session-starts-written-whole/build 2>&1; cat .sdlc/work/654-session-starts-written-whole/intent.md; git diff 55ff7af526813ab8f698e5290a22133a29831983...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/behaviour.md                   |  30 ++
     .../reviews/round-1/code.md                        |  20 +
     .../reviews/round-1/docs.md                        |  15 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  36 ++
     .../runs/machine-waits.jsonl                       |  11 +
     .../654-session-starts-written-whole/runs/owed.md  |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../654-session-starts-written-whole/runs/step.md  |   6 +
     plugins/factory/scripts/factory.py                 |  48 +-
     tests/test_autopilot.py                            |   6 +
     tests/test_factory_agent.py                        |  58 +++
     30 files changed, 1172 insertions(+), 13 deletions(-)

### Call 2

Command:
    git diff 55ff7af526813ab8f698e5290a22133a29831983...HEAD -- plugins tests; head -30 .sdlc/work/654-session-starts-written-whole/build/round-1.gate.md; ls .sdlc/work/654-session-starts-written-whole/checks.md
Exit: 1
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 434.0
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
    ls: .sdlc/work/654-session-starts-written-whole/checks.md: No such file or directory

### Call 3

Command:
    grep -n "def vouched_text\|def _write_atomic" plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_factory_agent.py -k "session_start or reader_never or lose_no_row or resumed_session_keeps" -p no:xdist 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    5842:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    6975:def _write_atomic(path: Path, text: str) -> None:
    ....                                                                     [100%]
    4 passed, 170 deselected in 55.01s

