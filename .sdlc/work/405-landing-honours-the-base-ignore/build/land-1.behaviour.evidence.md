# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 32c76fb8-1c4d-4187-af6d-62a981b4acf5
Task: land-review

### Call 1

Command:
    cd .sdlc/work/405-landing-honours-the-base-ignore && cat intent.md; ls . build; cat decisions.md 2>/dev/null | head -30; git diff a604975aba7ac0f1fe271ea52041eec3d0ec089d...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/test.md                        |   18 +
     .../runs/approver.sessions                         |    1 +
     .../runs/builder.sessions                          |    1 +
     .../runs/costs.jsonl                               |    7 +
     .../runs/land-step.md                              |    7 +
     .../runs/land-times.jsonl                          |    1 +
     .../runs/machine-use.jsonl                         |   69 ++
     .../runs/machine-waits.jsonl                       |   71 ++
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/step.md                                   |    6 +
     plugins/factory/scripts/factory.py                 |    4 +-
     plugins/factory/scripts/landing.py                 |   93 +-
     plugins/factory/skills/land/SKILL.md               |    4 +-
     tests/test_land.py                                 |   61 ++
     tests/test_modules.py                              |    5 +
     35 files changed, 1959 insertions(+), 21 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/405-landing-honours-the-base-ignore && git diff a604975aba7ac0f1fe271ea52041eec3d0ec089d...HEAD -- plugins tests; ls .sdlc/work/405-landing-honours-the-base-ignore/checks.md; head -30 .sdlc/work/405-landing-honours-the-base-ignore/build/round-1.gate.md
Exit: 0
Output:
    Waited: 416.9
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
    uv run --group dev pytest tests/test_land.py::test_a_landing_leaves_out_what_the_base_ignores -q -p no:cacheprovider -n 0
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.87s

