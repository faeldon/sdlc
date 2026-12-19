# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e3b43dd3-af2a-4312-8fbd-a287b234fa99
Task: land-review

### Call 1

Command:
    ls .sdlc/work/478-agent-park-loose-ends .sdlc/work/478-agent-park-loose-ends/build; git diff --stat 90711caa7a553ec51002d00915741b9af1216e0a...HEAD
Exit: 0
Output:
     .../478-agent-park-loose-ends/runs/land-step.md    |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  64 ++
     .../runs/machine-waits.jsonl                       |  36 +
     .../478-agent-park-loose-ends/runs/mend-causes     |   1 +
     .sdlc/work/478-agent-park-loose-ends/runs/mended   |   1 +
     .sdlc/work/478-agent-park-loose-ends/runs/owed.md  |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   7 +
     .sdlc/work/478-agent-park-loose-ends/runs/step.md  |   6 +
     plugins/factory/scripts/autopilot.py               |   3 +
     plugins/factory/scripts/factory.py                 |   8 +-
     plugins/factory/scripts/parking.py                 |  38 +-
     tests/test_autopilot.py                            |  24 +
     tests/test_factory_park.py                         |  47 ++
     36 files changed, 1594 insertions(+), 14 deletions(-)

### Call 2

Command:
    git diff 90711caa7a553ec51002d00915741b9af1216e0a...HEAD -- plugins tests; cat .sdlc/work/478-agent-park-loose-ends/build/round-1.gate.md | head -30; ls .sdlc/work/478-agent-park-loose-ends/checks.md
Exit: 1
Output:
    Waited: 307.3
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
    ls: .sdlc/work/478-agent-park-loose-ends/checks.md: No such file or directory

### Call 3

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_park.py tests/test_autopilot.py -k "sibling_reviewer or parked_build_step or park" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................................................                         [100%]
    48 passed in 18.03s

