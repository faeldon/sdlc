# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a61077a0-6558-4330-a148-4f5d0652d4b9
Task: land-review

### Call 1

Command:
    ls .sdlc/work/582-cite-only-unpiped-runs .sdlc/work/582-cite-only-unpiped-runs/build; cat .sdlc/work/582-cite-only-unpiped-runs/intent.md; git diff 09b2505e2652f2498e5e4ef2d94f763ef984dea3...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/behaviour.md                   |  23 +++
     .../reviews/round-1/code.md                        |  17 ++
     .../reviews/round-1/docs.md                        |   9 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../582-cite-only-unpiped-runs/runs/costs.jsonl    |   5 +
     .../582-cite-only-unpiped-runs/runs/land-step.md   |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  20 ++
     .sdlc/work/582-cite-only-unpiped-runs/runs/owed.md |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .sdlc/work/582-cite-only-unpiped-runs/runs/step.md |   6 +
     plugins/factory/agents/builder.md                  |   9 +-
     plugins/factory/agents/resolver.md                 |   9 +-
     tests/test_evidence_record.py                      |  16 +-
     28 files changed, 584 insertions(+), 15 deletions(-)

### Call 2

Command:
    git diff 09b2505e2652f2498e5e4ef2d94f763ef984dea3...HEAD -- plugins tests; cat .sdlc/work/582-cite-only-unpiped-runs/build/land-1.gate.md | head -20; ls .sdlc/work/582-cite-only-unpiped-runs/checks.md; uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -5; echo exit ${PIPESTATUS[0]}
Exit: 0
Output:
    Command: ./check.sh --remote
    Remote: land_remote
    Build: 3590952fc33fa4e0
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 495.4
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
    ls: .sdlc/work/582-cite-only-unpiped-runs/checks.md: No such file or directory
    ........................................................................ [ 61%]
    ..............................................                           [100%]
    118 passed in 17.72s
    exit

