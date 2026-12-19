# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 05ea6705-8c1d-4a6a-9267-3a9b31621eca
Task: land-review

### Call 1

Command:
    cd .sdlc/work/466-gate-scratch-folder && ls && cat intent.md && cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; git diff 722fbe8337f8c4bd454f4099f2b396c19e6f8d3c...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/test.md                        |  18 ++
     .../466-gate-scratch-folder/runs/approver.sessions |   1 +
     .../466-gate-scratch-folder/runs/builder.sessions  |   1 +
     .../work/466-gate-scratch-folder/runs/costs.jsonl  |   7 +
     .../work/466-gate-scratch-folder/runs/land-step.md |   7 +
     .../466-gate-scratch-folder/runs/land-times.jsonl  |   1 +
     .../466-gate-scratch-folder/runs/machine-use.jsonl |  38 +++
     .../runs/machine-waits.jsonl                       |  14 +
     .sdlc/work/466-gate-scratch-folder/runs/owed.md    |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   7 +
     .sdlc/work/466-gate-scratch-folder/runs/step.md    |   6 +
     check.sh                                           |  13 +
     docs/CONTRIBUTING.md                               |  26 ++
     tests/test_round_gate.py                           |  66 ++++
     33 files changed, 1097 insertions(+)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/466-gate-scratch-folder && git diff 722fbe8337f8c4bd454f4099f2b396c19e6f8d3c...HEAD -- check.sh tests/test_round_gate.py; cat .sdlc/work/466-gate-scratch-folder/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Build: fbe0a7e19da4ffe1
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 239.4
    Waited: 372.9
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent

### Call 3

Command:
    uv run --group dev pytest tests/test_round_gate.py -q -k "scratch" -p no:cacheprovider
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 9 deselected in 18.33s

### Call 4

Command:
    SDLC_SCRATCH=/nonexistent/path ./check.sh
Exit: 2
Output:
    SDLC_SCRATCH is not a folder that can be written: /nonexistent/path

