# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 39134f49-f4cb-4e8d-8cd5-62e2ecd4ad6d
Task: land-review

### Call 1

Command:
    D=.sdlc/work/792-a-landing-finishes-every-close-it-started; ls $D $D/build; cat $D/intent.md; cat $D/spec.md 2>/dev/null | head -80; cat $D/checks.md; cat $D/build/land-1.md | head -40; git diff --stat 4a14d6072f0e9e6909bd80aed085a8c2d1734d61...HEAD
Exit: 0
Output:
     plugins/factory/skills/land/steps.md               |    4 +
     scripts/closing.py                                 |   35 +-
     scripts/land_change.py                             |   17 +
     scripts/sdlc.py                                    |   55 +-
     scripts/trackers/github.py                         |   22 +-
     tests/test_archive.py                              |   62 +
     tests/test_board.py                                |    5 +-
     tests/test_direct_landing.py                       |   33 +
     tests/test_land_direct_train.py                    |  118 +
     tests/test_land_pr.py                              |  192 +
     tests/test_land_question.py                        |    4 +-
     tests/test_modules.py                              |   24 +
     tests/test_register_github.py                      |   30 +
     tests/test_stage_lifecycle.py                      |    4 +-
     tests/test_status.py                               |   72 +
     tests/test_train.py                                |  128 +
     tests/test_train_lifecycle.py                      |   16 +-
     tests/test_train_loop.py                           |   68 +
     tests/train_driver.py                              |    4 +
     90 files changed, 10325 insertions(+), 39 deletions(-)

### Call 2

Command:
    D=.sdlc/work/792-a-landing-finishes-every-close-it-started; cat $D/build/land-1.gate.md | head -30; echo ----; export SDLC_CPUS=${SDLC_CPUS:-2}; uv run --quiet --group dev pytest -q -n 2 tests/test_train.py tests/test_status.py tests/test_archive.py tests/test_land_pr.py tests/test_land_direct_train.py tests/test_train_loop.py tests/test_direct_landing.py -k "finish or unfinished or landed or archive or fixes_unknown or closed" 2>&1 | tail -8
    f=plugins/factory/README.md
    grep -qzE 'next[[:space:]]+step[[:space:]]+is[[:space:]]+`finish`' $f; echo $?
    grep -czE "kept[[:space:]]+in[[:space:]]+the[[:space:]]+train's[[:space:]]+state[[:space:]]+from" $f
    grep -qzE 'next[[:space:]]+step[[:space:]]+is[[:space:]]+`finish`,[[:space:]]+before[[:space:]]+any[[:space:]]+other' plugins/factory/skills/land/resume.md; echo $?
    grep -qzE 'GitHub[[:space:]]+already[[:space:]]+closed,[[:space:]]+as[[:space:]]+a[[:space:]]+direct' docs/REFERENCE.md; echo $?
    grep -qzE 'counts[[:space:]]+as[[:space:]]+archived[[:space:]]+only[[:space:]]+once[[:space:]]+it[[:space:]]+holds[[:space:]]+the[[:space:]]+landed[[:space:]]+text[[:space:]]+and[[:space:]]+labels' docs/REFERENCE.md; echo $?
    grep -qzE 'writes[[:space:]]+the[[:space:]]+landed[[:space:]]+text[[:space:]]+and[[:space:]]+labels[[:space:]]+over[[:space:]]+it' docs/REFERENCE.md; echo $?
Exit: 0
Output:
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
    ----
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 70%]
    ........................................................................ [ 93%]
    ....................                                                     [100%]
    308 passed in 86.78s (0:01:26)
    0
    0
    0
    0
    0
    0

