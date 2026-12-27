# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 52d2328e-52fc-4d9e-926a-871edbcb1bf3
Task: land-review

### Call 1

Command:
    ls .sdlc/work/632-*/ .sdlc/work/632-*/build 2>&1 | head -30; cat .sdlc/work/632-*/intent.md; git diff 35ccf91d14d06d9682a7cc9743c69c2cacf1773f...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    8 +
     .../runs/spec-draft.md                             |  255 ++
     .../runs/spec-questions.md                         |   37 +
     .../runs/spec-writer.sessions                      |    1 +
     .../632-landing-runs-once-on-the-yes/runs/step.md  |    6 +
     .../work/632-landing-runs-once-on-the-yes/spec.md  |  255 ++
     AGENTS.md                                          |   10 +-
     docs/CONTRIBUTING.md                               |    8 +-
     plugins/factory/README.md                          |   21 +-
     plugins/factory/scripts/factory.py                 |    6 +-
     plugins/factory/scripts/landing.py                 |  135 +-
     plugins/factory/scripts/train.py                   |   56 +-
     plugins/factory/skills/land/SKILL.md               |   47 +-
     plugins/factory/skills/land/cases.md               |   46 +-
     tests/test_land.py                                 |  105 +-
     tests/test_skills.py                               |   64 +-
     tests/test_stage_lifecycle.py                      |    3 +-
     tests/test_train.py                                |  263 ++
     54 files changed, 4794 insertions(+), 143 deletions(-)

### Call 2

Command:
    cat .sdlc/work/632-*/checks.md; head -40 .sdlc/work/632-*/build/round-1.gate.md; cat .sdlc/work/632-*/reviews/round-1/behaviour.md; sed -n 1,80p .sdlc/work/632-*/build/land-accept.md
Exit: 0
Output:
    ## Attempt 2

    Verdict: PASS
    Build: 3ad010cddaa4b20c

    - Writes before a WAIT: exit 0, passed, 0.1s
        (no output)
    - Landing docs: exit 0, passed, 0.0s
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: 536f86cc2687d40c
    By: train

    - Writes before a WAIT: exit 0, passed, 0.1s
        (no output)
    - Landing docs: exit 0, passed, 0.0s
        (no output)

### Call 3

Command:
    for f in 'plugins/factory/README.md|shown `to run after your yes` and run after it through `factory.py cases`' 'plugins/factory/README.md|leaves its change out of the train, the rest landing' 'plugins/factory/README.md|then the acceptance checks `--begin` names as still to run on the tree that will be committed' "plugins/factory/README.md|a far-behind change's, whose bring-up moved it" 'docs/CONTRIBUTING.md|noted after the yes leaves its change out of the train' 'AGENTS.md|**Writes before a WAIT.** Ten, each' 'AGENTS.md|outside the ten above' "plugins/factory/scripts/factory.py|It runs after \`land\`'s yes"; do p=${f%%|*}; s=${f#*|}; echo "$(tr -s '[:space:]' ' ' < $p | grep -cF -- "$s") $s"; done; tr -s '[:space:]' ' ' < AGENTS.md | grep -cF "the factory's \`cases\` (\`cmd_cases()\`)"; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_train.py tests/test_land.py tests/test_skills.py -k "land or unseen or begin or cases" 2>&1 | tail -4
Exit: 0
Output:
    1 shown `to run after your yes` and run after it through `factory.py cases`
    1 leaves its change out of the train, the rest landing
    1 then the acceptance checks `--begin` names as still to run on the tree that will be committed
    1 a far-behind change's, whose bring-up moved it
    1 noted after the yes leaves its change out of the train
    1 **Writes before a WAIT.** Ten, each
    1 outside the ten above
    1 It runs after `land`'s yes
    0
    ........................................................................ [ 75%]
    ........................................................................ [ 90%]
    ...............................................                          [100%]
    479 passed in 187.08s (0:03:07)

