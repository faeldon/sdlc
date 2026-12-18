# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e63ea794-0b67-4e44-b076-3b1119ae4057
Task: land-review

### Call 1

Command:
    ls .sdlc/work/448-run-a-hosts-deploys-after-each-landing .sdlc/work/448-run-a-hosts-deploys-after-each-landing/build; git diff --stat 707b338f2f2369ae9686ccfe7e27923be23141e2...HEAD | tail -30
Exit: 75
Output:
    448-run-a-hosts-deploys-after-each-landing: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/448-run-a-hosts-deploys-after-each-landing .sdlc/work/448-run-a-hosts-deploys-after-each-landing/build; git diff --stat 707b338f2f2369ae9686ccfe7e27923be23141e2...HEAD | tail -30
Exit: 0
Output:
     plugins/factory/scripts/factory.py                 |   84 +-
     plugins/factory/scripts/landing.py                 |   99 +-
     plugins/factory/skills/autopilot/SKILL.md          |    5 +
     plugins/factory/skills/build/SKILL.md              |    6 +-
     plugins/factory/skills/land/SKILL.md               |    4 +
     scripts/board.html                                 |   18 +-
     scripts/board.py                                   |    5 +
     scripts/closing.py                                 |  126 +-
     scripts/sdlc.py                                    |  123 +-
     skills/close/SKILL.md                              |   19 +-
     tests/test_autopilot.py                            |  109 +
     tests/test_board.py                                |   28 +-
     tests/test_config_resolution.py                    |   13 +
     tests/test_deploy.py                               |  322 +++
     tests/test_factory_loop.py                         |   99 +
     tests/test_land.py                                 |   41 +
     tests/test_skills.py                               |    1 +
     tests/test_status.py                               |   33 +
     tests/test_train.py                                |   50 +
     67 files changed, 6016 insertions(+), 55 deletions(-)

### Call 3

Command:
    uv run --group dev pytest tests/test_deploy.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................                                                 [100%]
    24 passed in 48.91s

