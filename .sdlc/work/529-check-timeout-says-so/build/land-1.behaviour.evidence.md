# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6254a103-85c0-4aa8-a49c-90a7d0f76523
Task: land-review

### Call 1

Command:
    ls .sdlc/work/529-check-timeout-says-so .sdlc/work/529-check-timeout-says-so/*/; cat .sdlc/work/529-check-timeout-says-so/intent.md; git log --oneline 031f047dea5efafc6727cb501ec1061b171d6fa6..HEAD; git diff --stat 031f047dea5efafc6727cb501ec1061b171d6fa6...HEAD; echo $SDLC_CPUS
Exit: 75
Output:
    529-check-timeout-says-so: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 2

Command:
    ls -R .sdlc/work/529-check-timeout-says-so; git log --oneline 031f047dea5efafc6727cb501ec1061b171d6fa6..HEAD; git diff --stat 031f047dea5efafc6727cb501ec1061b171d6fa6...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
     plugins/factory/scripts/landing.py                 |   88 +-
     plugins/factory/scripts/train.py                   |   14 +-
     plugins/factory/skills/build/SKILL.md              |    6 +-
     plugins/factory/skills/land/SKILL.md               |    9 +-
     plugins/factory/skills/land/resume.md              |    9 +-
     scripts/run_records.py                             |   16 +-
     scripts/sdlc.py                                    |  125 +-
     skills/ship/SKILL.md                               |    8 +-
     templates/checks.md                                |    6 +-
     tests/in_process.py                                |    5 +-
     tests/test_acceptance.py                           |  201 +-
     tests/test_autopilot.py                            |   34 +
     tests/test_config_resolution.py                    |   20 +
     tests/test_land.py                                 |  143 +-
     tests/test_machine.py                              |    4 +-
     tests/test_modules.py                              |   22 +-
     tests/test_skills.py                               |    1 +
     tests/test_train.py                                |  107 +
     73 files changed, 6783 insertions(+), 129 deletions(-)
    1

### Call 3

Command:
    ls .sdlc/work/529-check-timeout-says-so/build/ ; git status --short
Exit: 0
Output:
    land-1.gate.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
     M .sdlc/work/529-check-timeout-says-so/build/land-accept.md
     M .sdlc/work/529-check-timeout-says-so/runs/land-step.md
     M .sdlc/work/529-check-timeout-says-so/runs/land-times.jsonl
     M .sdlc/work/529-check-timeout-says-so/runs/machine-use.jsonl
     M .sdlc/work/529-check-timeout-says-so/runs/machine-waits.jsonl
     M .sdlc/work/529-check-timeout-says-so/runs/reviewer-behaviour.sessions
     M .sdlc/work/529-check-timeout-says-so/runs/session-start.jsonl
    ?? .sdlc/work/529-check-timeout-says-so/build/land-1.gate.md

### Call 4

Command:
    ls /tmp/beh529.8ibf60/ ; mktemp -d /tmp/beh529l.XXXXXX
Exit: 0
Output:
    e2e.sh
    repo
    /tmp/beh529l.u2iLSQ

### Call 5

Command:
    bash /tmp/beh529.8ibf60/e2e.sh
Exit: 75
Output:
    529-check-timeout-says-so: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 6

Command:
    bash /tmp/beh529.8ibf60/e2e.sh
Exit: 0
Output:
      "problems": [
        "checks.md: ## Bad: `Timeout:` must be a whole number of seconds from 1 to 1800",
        "checks.md: ## Twice: holds 2 `Timeout:` lines, not one: `Timeout:` must be a whole number of seconds from 1 to 1800"
      ],
      "warnings": []
    }
    exit 1
    {
      "change": "001-slow",
      "checks": [],
      "passed": false,
      "timed_out": false,
      "base": "dbab68c9e4b8040a787d36f0955387ae55d73cba",
      "problems": [
        "checks.md: ## Bad: `Timeout:` must be a whole number of seconds from 1 to 1800",
        "checks.md: ## Twice: holds 2 `Timeout:` lines, not one: `Timeout:` must be a whole number of seconds from 1 to 1800"
      ],
      "warnings": []
    }
    exit 1

### Call 7

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-1} tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out tests/test_land.py::test_a_record_with_no_timeout_reads_as_it_did tests/test_land.py::test_the_landing_shows_a_limit_a_check_sets tests/test_land.py::test_an_accept_is_given_the_time_its_checks_may_take tests/test_land.py::test_sdlc_is_run_under_the_time_it_is_given tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 71.10s (0:01:11)

