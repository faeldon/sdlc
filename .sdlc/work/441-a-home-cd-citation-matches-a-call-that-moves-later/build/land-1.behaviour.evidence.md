# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 77b1fe53-905f-4819-99c2-389c7f263ac9
Task: land-review

### Call 1

Command:
    cd .sdlc/work/441-*/ && ls && cat intent.md && ls build reviews 2>/dev/null; cat checks.md 2>/dev/null; git diff f088aa9f5ff47f2a878199bd8e462fc8fbe1d2a0...HEAD --stat
Exit: 0
Output:
     .../notes.md                                       |   3 +
     .../reviews/round-1/behaviour.md                   |  25 ++
     .../reviews/round-1/code.md                        |  16 +
     .../reviews/round-1/docs.md                        |  10 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   6 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  38 ++
     .../runs/machine-waits.jsonl                       |  23 ++
     .../runs/owed.md                                   |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     plugins/factory/scripts/evidence.py                |  61 ++-
     tests/test_evidence_record.py                      |  44 ++
     tests/test_factory_loop.py                         |   2 +-
     tests/test_modules.py                              |   3 +-
     28 files changed, 1202 insertions(+), 19 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/441-a-home-cd-citation-matches-a-call-that-moves-later && git diff f088aa9f5ff47f2a878199bd8e462fc8fbe1d2a0...HEAD -- plugins tests; head -20 .sdlc/work/441-*/build/round-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: FAIL
    Command: ./check.sh
    Build: 805fa35d65954dc4
    Exit: 1
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 449.6
    Waited: 5.0
    Tree: unchanged

    Last 80 lines of its output:

        ........................................................................ [ 58%]
        ........................................................................ [ 59%]
        ........................................................................ [ 60%]
        ........................................................................ [ 62%]
        ........................................................................ [ 63%]

### Call 3

Command:
    uv run --group dev pytest tests/test_evidence_record.py -q -k "cd_home or cd_into or cd_elsewhere" -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 37.96s

### Call 4

Command:
    grep -n "^GATE\|^Verdict\|^## Attempt" .sdlc/work/441-*/build/land-1.gate.md
Exit: 0
Output:
    1:GATE: PASS
    3:## Attempt 1
    5:Verdict: PASS

