# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: eb9bbca5-8d3c-4dbe-8fb2-002f51fe0f0d
Task: land-review

### Call 1

Command:
    cd .sdlc/work/409-record-appends-never-follow-a-link && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30; ls build; git diff --stat b713e47b5be689b11450bf8852ef54e750a3ace7...HEAD
Exit: 0
Output:
     .../decision.md                                    |  26 +++
     .../findings.md                                    |  38 ++++
     .../intent.md                                      |  74 +++++++
     .../reviews/round-1/behaviour.md                   |  22 ++
     .../reviews/round-1/code.md                        |   9 +
     .../reviews/round-1/docs.md                        |  12 ++
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   2 +
     .../runs/machine-use.jsonl                         |  27 +++
     .../runs/machine-waits.jsonl                       |  14 ++
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     plugins/factory/scripts/factory.py                 |  15 +-
     tests/test_machine.py                              |  22 ++
     26 files changed, 745 insertions(+), 5 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/409-record-appends-never-follow-a-link && git diff b713e47b5be689b11450bf8852ef54e750a3ace7...HEAD -- plugins tests; head -20 .sdlc/work/409-*/build/round-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 34b0caf4953e2afc
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 450.6
    Waited: 466.6
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish

### Call 3

Command:
    uv run --group dev pytest tests/test_machine.py::test_a_record_append_never_follows_a_symlink -q -p no:cacheprovider -n 0 2>&1 | tail -5
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 33.75s

### Call 4

Command:
    grep -n '^SINCE_RE = \|^FENCE_RE = ' plugins/factory/scripts/factory.py
Exit: 0
Output:
    7180:SINCE_RE = re.compile(r"^SINCE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    10338:FENCE_RE = re.compile(r"^\s*(```|~~~)")

