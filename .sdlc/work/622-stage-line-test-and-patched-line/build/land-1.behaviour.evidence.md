# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 07773719-3994-4fb2-808b-288c6b966bbd
Task: land-review

### Call 1

Command:
    ls .sdlc/work/622-stage-line-test-and-patched-line/ .sdlc/work/622-stage-line-test-and-patched-line/build 2>&1 | head -30; cat .sdlc/work/622-stage-line-test-and-patched-line/intent.md; git diff 21a97526f7e4e2a8a60fd1218cd74b5aa507d59e...HEAD --stat
Exit: 0
Output:
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  50 +++
     .../runs/marshal-1.checked.md                      |   5 +
     .../runs/marshal-1.md                              |  10 +
     .../runs/marshal.sessions                          |   1 +
     .../runs/mend-causes                               |   1 +
     .../runs/mended                                    |   1 +
     .../runs/owed.md                                   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   8 +
     .../runs/step.md                                   |   6 +
     plugins/factory/scripts/landing.py                 |  13 +-
     tests/test_land.py                                 |  21 +
     tests/test_machine.py                              |   4 +-
     36 files changed, 1082 insertions(+), 3 deletions(-)

### Call 2

Command:
    git diff 21a97526f7e4e2a8a60fd1218cd74b5aa507d59e...HEAD -- plugins tests; head -30 .sdlc/work/622-stage-line-test-and-patched-line/build/round-1.gate.md
Exit: 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 590.0s, ended 2026-12-27T03:44:30Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 501f1141d90b81620b9eb496e11f38f45cbe7a6c
    Changed: 22a887feabb521e085c0d148be3157839b890cc373d4c967cf873d9bf7aa1094
    Remote: round_remote
    Build: 33353adcae022887
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person "tests/test_machine.py::test_every_captured_run_leaves_one_stage_line" 2>&1 | tail -5; for i in 1 2 3 4 5; do bash -c 'set -e; true | false'; echo -n "$? "; done
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 9.48s
    1 1 1 1 1

