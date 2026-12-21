# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5ec06147-39d1-4300-ae66-eb23ea4f8a39
Task: land-review

### Call 1

Command:
    ls .sdlc/work/510-landing-preview-says-what-changed .sdlc/work/510-landing-preview-says-what-changed/build; git diff aab61523a9867ee139726d9a36cf616879f76683...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-behaviour.sessions               |    3 +
     .../runs/reviewer-code.sessions                    |    3 +
     .../runs/reviewer-docs.sessions                    |    3 +
     .../runs/reviewer-security.sessions                |    3 +
     .../runs/reviewer-test.sessions                    |    3 +
     .../runs/session-start.jsonl                       |   16 +
     .../runs/spec-draft.md                             |  180 +++
     .../runs/spec-questions.md                         |   15 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../510-landing-preview-says-what-changed/spec.md  |  180 +++
     AGENTS.md                                          |    9 +-
     plugins/factory/README.md                          |   10 +
     plugins/factory/scripts/factory.py                 |    3 +-
     plugins/factory/scripts/landing.py                 |  205 ++-
     plugins/factory/skills/land/SKILL.md               |   68 +-
     tests/test_autopilot.py                            |    3 +-
     tests/test_land.py                                 |  368 ++++-
     tests/test_skills.py                               |    2 +-
     85 files changed, 5500 insertions(+), 47 deletions(-)

### Call 2

Command:
    cat .sdlc/work/510-landing-preview-says-what-changed/checks.md; sed -n 1,200p .sdlc/work/510-landing-preview-says-what-changed/spec.md; cat .sdlc/work/510-landing-preview-says-what-changed/build/land-2.gate.md | head -30
Exit: 0
Output:
    Waited: 463.6
    Tree: unchanged

    Last 80 lines of its output:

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
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer

### Call 3

Command:
    uv run --group dev pytest tests/test_land.py -q -n 2 -k "shown or asking or changed or preview or joined" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 9.88s

### Call 4

Command:
    grep -q "sdlc-factory-land-shown" plugins/factory/README.md; echo $?; grep -c "land-check\`'s \`preview\`" AGENTS.md; grep -c "land-check\`'s \`shown\`), and as text" AGENTS.md
Exit: 0
Output:
    0
    1
    0

