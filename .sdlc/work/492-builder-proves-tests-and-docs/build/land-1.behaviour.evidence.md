# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 09b43c04-87d7-408e-a4e0-fe4bf23e8766
Task: land-review

### Call 1

Command:
    ls .sdlc/work/492-builder-proves-tests-and-docs .sdlc/work/492-builder-proves-tests-and-docs/build; git diff --stat 70037e8897d7beee44814e5c5a4cb8777d8f69e6...HEAD
Exit: 0
Output:
     .../492-builder-proves-tests-and-docs/intent.md    | 120 +++++++
     .../reviews/round-1/behaviour.md                   |  27 ++
     .../reviews/round-1/code.md                        |  14 +
     .../reviews/round-1/docs.md                        |  10 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   2 +
     .../runs/machine-use.jsonl                         |  34 ++
     .../runs/machine-waits.jsonl                       |  21 ++
     .../492-builder-proves-tests-and-docs/runs/owed.md |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../492-builder-proves-tests-and-docs/runs/step.md |   6 +
     plugins/factory/README.md                          |   6 +
     plugins/factory/agents/builder.md                  |  36 +-
     28 files changed, 1003 insertions(+), 8 deletions(-)

### Call 2

Command:
    cat .sdlc/work/492-builder-proves-tests-and-docs/checks.md; git diff 70037e8897d7beee44814e5c5a4cb8777d8f69e6...HEAD -- plugins/; head -30 .sdlc/work/492-builder-proves-tests-and-docs/build/round-1.gate.md
Exit: 0
Output:
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 244.6
    Waited: 0.0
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

### Call 3

Command:
    git grep -nE "step [0-9]|three steps|Refactor\*\*|\*\*Green" -- plugins/factory/agents/builder.md plugins/factory/README.md plugins/factory/skills docs | head -20
Exit: 0
Output:
    plugins/factory/agents/builder.md:57:2. **Green.** The least code that makes it pass. Simplest thing first: no abstraction with one
    plugins/factory/agents/builder.md:60:   on the behaviour, so step 1 proves only that the test came first. For each numbered requirement
    plugins/factory/agents/builder.md:70:4. **Refactor**, with the tests green, then run the slice's own tests by name, not the whole
    plugins/factory/skills/build/SKILL.md:767:Then go to step 2: `verdicts` names `build` at round `<R>`. **On a rerun whose `start` gave a
    plugins/factory/skills/build/SKILL.md:775:It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
    plugins/factory/skills/build/SKILL.md:777:asking each of its `roles` afresh: after the yes and before step 2, run one for each role, in the
    plugins/factory/skills/build/SKILL.md:778:background, all together, then go to step 2 once each has exited:
    plugins/factory/skills/build/SKILL.md:786:`verdicts` no longer names; a refusal or a `problem` is reported, and step 2 reads the run as it
    plugins/factory/skills/build/SKILL.md:802:read `verdicts` for it (step 2), and take the step `verdicts` names; a change whose step is
    plugins/factory/skills/build/SKILL.md:855:     restart's or an upgrade's round has none: go back to step 1. At an upgrade's round the
    plugins/factory/skills/build/SKILL.md:877:     change the same way. It is no failure and no reply: go back to step 2.
    plugins/factory/skills/build/SKILL.md:881:     wait for the retry, with `run_in_background`, then go back to step 2.
    plugins/factory/skills/build/SKILL.md:1046:     before it reaches ready, as the yes said, then ask the script again (step 2):
    plugins/factory/skills/build/SKILL.md:1060:     Hand it back, then ask the script again (step 2), which names `done` once the move is made:

