# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8db194c7-2bfb-4149-b750-d271bbdee7a3
Task: land-review

### Call 1

Command:
    cd .sdlc/work/489-review-names-rules-blind-to-old-kinds && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-*.gate.md | tail -20; git diff --stat 6de9fb215ab258be0ad328ace10f6c4b8ea5c07b...HEAD
Exit: 0
Output:
     .../intent.md                                      | 77 +++++++++++++++++
     .../reviews/round-1/behaviour.md                   | 14 ++++
     .../reviews/round-1/code.md                        |  9 ++
     .../reviews/round-1/docs.md                        |  7 ++
     .../runs/approver.sessions                         |  1 +
     .../runs/builder.sessions                          |  1 +
     .../runs/costs.jsonl                               |  5 ++
     .../runs/ejections.jsonl                           |  1 +
     .../runs/land-step.md                              |  5 ++
     .../runs/land-times.jsonl                          |  6 ++
     .../runs/land-train.md                             |  5 ++
     .../runs/machine-use.jsonl                         | 21 +++++
     .../runs/machine-waits.jsonl                       |  7 ++
     .../runs/owed.md                                   |  5 ++
     .../runs/reviewer-behaviour.sessions               |  1 +
     .../runs/reviewer-code.sessions                    |  1 +
     .../runs/reviewer-docs.sessions                    |  1 +
     .../runs/session-start.jsonl                       |  3 +
     .../runs/step.md                                   |  6 ++
     30 files changed, 640 insertions(+)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/489-review-names-rules-blind-to-old-kinds && git diff 6de9fb215ab258be0ad328ace10f6c4b8ea5c07b...HEAD -- .sdlc/REVIEW.md; head -5 .sdlc/work/489-*/build/land-1.gate.md
Exit: 0
Output:
    index d67cd363..6390d347 100644
    --- a/.sdlc/REVIEW.md
    +++ b/.sdlc/REVIEW.md
    @@ -93,6 +93,11 @@
       another from disk: a change's own `sdlc.py` called by the base branch's `landing.py`, or a
       landed edit to `factory.py` run by the next step of the loop that landed it. Look for each
       process that outlives a landing, and what it calls by path afterwards.
    +- **A new rule blind to a kind already there.** A reading over the decision ledger, a run's records
    +  or a change's stages that handles the kinds its change added and not the ones that already
    +  exist: a `Before the slow gate:` line, a patch round done before the first landing, an added
    +  requirement's number, a command in another position. Name every kind the reader can meet, and
    +  test the rule on each.

     ## Pass 2 — Contract

    GATE: FAIL

    ## Attempt 1

    Verdict: FAIL

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/489-review-names-rules-blind-to-old-kinds && uv run --group dev pytest tests/test_defaults.py -q -n 1 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 55%]
    .........................................................                [100%]
    129 passed in 0.89s

### Call 4

Command:
    sed -n 1,40p .sdlc/work/489-*/build/land-1.gate.md; ls .sdlc/work/489-*/build; head -4 .sdlc/work/489-*/build/round-1.gate.md
Exit: 0
Output:
        ........................................................................ [ 40%]
        ........................................................................ [ 41%]
        ........................................................................ [ 42%]
        ........................................................................ [ 43%]
        ........................................................................ [ 44%]
        ........................................................................ [ 45%]
        ........................................................................ [ 46%]
        ........................................................................ [ 47%]
        ........................................................................ [ 48%]
        ........................................................................ [ 49%]
    land-1.gate.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    GATE: PASS

    ## Attempt 1

### Call 5

Command:
    sed -n 90,200p .sdlc/work/489-*/build/land-1.gate.md | grep -v '^    \.\.\.' | head -40
Exit: 0
Output:
        7411 passed, 69 skipped in 416.17s (0:06:56)
        ./check.sh: line 53: claude: command not found

