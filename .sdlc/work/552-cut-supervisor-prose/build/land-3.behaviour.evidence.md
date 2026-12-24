# Evidence: reviews/land-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5cce535f-0859-41f0-884f-3f0cf3fac05f
Task: land-review

### Call 1

Command:
    cat .sdlc/work/552-cut-supervisor-prose/intent.md | head -80; ls .sdlc/work/552-cut-supervisor-prose .sdlc/work/552-cut-supervisor-prose/build; git diff 20c1794d929061d37421eeae1877011c83c6b724...HEAD --stat | tail -20
Exit: 0
Output:
     .../runs/session-start.jsonl                       |   17 +
     .../552-cut-supervisor-prose/runs/spec-draft.md    |  170 ++
     .../runs/spec-questions.md                         |   29 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/552-cut-supervisor-prose/runs/step.md   |    6 +
     .sdlc/work/552-cut-supervisor-prose/runs/unrun     |    0
     .sdlc/work/552-cut-supervisor-prose/spec.md        |  170 ++
     docs/FEATURES.md                                   |    2 +-
     plugins/factory/README.md                          |   20 +-
     plugins/factory/prompts/orienting.md               |  242 +-
     plugins/factory/skills/build/SKILL.md              |  485 +---
     plugins/factory/skills/build/answers.md            |  117 +-
     plugins/factory/skills/build/hold.md               |   87 +-
     plugins/factory/skills/build/park.md               |   41 +-
     plugins/factory/skills/build/patch-round.md        |   64 +-
     plugins/factory/skills/build/rerun.md              |   68 +-
     plugins/factory/skills/build/seed.md               |  195 +-
     plugins/factory/skills/build/words.md              |   55 +-
     tests/test_skills.py                               |  188 +-
     73 files changed, 6663 insertions(+), 997 deletions(-)

### Call 2

Command:
    cat .sdlc/work/552-cut-supervisor-prose/build/land-3.md | head -60; cat .sdlc/work/552-cut-supervisor-prose/checks.md; git status --short | head; ls .sdlc/work/552-cut-supervisor-prose/build/; git diff 20c1794d929061d37421eeae1877011c83c6b724...HEAD --stat -- plugins tests docs | cat; wc -c plugins/factory/prompts/orienting.md plugins/factory/skills/build/*.md; git show 20c1794d929061d37421eeae1877011c83c6b724:plugins/factory/prompts/orienting.md | wc -c
Exit: 0
Output:
     plugins/factory/skills/build/answers.md     | 117 +++----
     plugins/factory/skills/build/hold.md        |  87 ++---
     plugins/factory/skills/build/park.md        |  41 +--
     plugins/factory/skills/build/patch-round.md |  64 +---
     plugins/factory/skills/build/rerun.md       |  68 ++--
     plugins/factory/skills/build/seed.md        | 195 +++++------
     plugins/factory/skills/build/words.md       |  55 ++--
     tests/test_skills.py                        | 188 ++++++++++-
     12 files changed, 567 insertions(+), 997 deletions(-)
        2521 plugins/factory/prompts/orienting.md
        4316 plugins/factory/skills/build/answers.md
        3859 plugins/factory/skills/build/hold.md
        1291 plugins/factory/skills/build/park.md
        2446 plugins/factory/skills/build/patch-round.md
        3321 plugins/factory/skills/build/rerun.md
        7113 plugins/factory/skills/build/seed.md
       31466 plugins/factory/skills/build/SKILL.md
        4355 plugins/factory/skills/build/words.md
       60688 total
       12509

### Call 3

Command:
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_skills.py tests/test_supervisor.py 2>&1 | tail -5; grep -n 'Evidence' plugins/factory/skills/build/SKILL.md; grep -n '^<<<<<<<\|^>>>>>>>' plugins/factory/skills/build/SKILL.md; sed -n 195,210p plugins/factory/skills/build/SKILL.md; export SDLC_BASE=20c1794d929061d37421eeae1877011c83c6b724; git diff --name-only $SDLC_BASE -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land | head
Exit: 0
Output:
    ........................................................................ [ 94%]
    ...................................                                      [100%]
    683 passed in 65.55s (0:01:05)
    456:     names: a missing `## Evidence`, a cited command that doesn't hold, a reviewer's verdict lines
    > `Yes builds NNN-<slug> in the factory: the builder plans and builds it, reviewers check it, and
    > it is left uncommitted for you to land.`
    > `⚠ No gate configured: nothing checks a build before its reviewers read it.`
    > `Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)`

    `start`'s `details` are the full terms the yes approves, whether or not the person opens them:
    the long question, worded by the script as before, up to its answers. Its fullest form without a
    spec draft, each clause there only when the base branch's config names what it says (a
    `[commands] check`, `[review] sensitive` paths, a `[ui]` with `serve`, `shoot` and `paths`):

    > `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>
    > runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
    > <rounds> rounds (or <light reviewers> in up to <light rounds>, plus one docs-only round when the
    > last keeps only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui
    > paths>, the ui and ux reviewers, which start <serve>, an arbiter weighs each round's findings, the
    > approver decides, its acceptance checks run before stage: test when every command is on the

### Call 4

Command:
    f=plugins/factory/prompts/orienting.md; for w in 'sdlc.py status' 'factory.py sweep' 'factory.py train' 'factory.py instruct --list' 'factory.py sdlc-path' 'skills/status/SKILL.md' 'skills/status/factory.md'; do tr -s '[:space:]' ' ' <$f | grep -cF "$w"; done; grep -cE '^#+ (The order of picks|One change or several|Landing now|Noise|Status is one|Claude Code)' $f; for g in plugins/factory/README.md docs/FEATURES.md; do tr -s '[:space:]' ' ' <$g | grep -cF 'one change or several'; grep -cF prompts/orienting.md $g; done; git diff --stat 20c1794d929061d37421eeae1877011c83c6b724 -- tests | cat
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1
    0
    0
    1
    0
    1
     tests/test_skills.py | 188 ++++++++++++++++++++++++++++++++++++++++++++++++++-
     1 file changed, 187 insertions(+), 1 deletion(-)

