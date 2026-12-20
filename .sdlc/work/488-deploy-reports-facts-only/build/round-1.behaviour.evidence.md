# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ca0a2165-1293-4438-aac8-54749614a373
Task: review

### Call 1

Command:
    cd .sdlc/work/488-deploy-reports-facts-only && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 78cdf8d32aece3ae923a82c8ca4c95d92dcc5cd3
    Changed: 3850614cdfab1e73ce0ddf20384ca52103797882bd46e7bb2de3ce5402b3b36d
    Build: cb7962166f676252
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 371.8
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
    78020df2 Close 484-landing-reuses-a-green-build-gate
    a3cbb494 A landing reuses a change's green build gate when the base moved by the register alone
    368ac72e File 2026-12-20-30

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only && git status --short | head -30; git diff --stat HEAD | tail -5; grep -rlE 'SDLC-OWED|DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS' scripts plugins/factory/scripts skills plugins/factory/skills; grep -n 'older_deploy' -B2 -A3 .sdlc/deprecations.toml; grep -c SDLC-OWED docs/REFERENCE.md AGENTS.md README.md docs/FEATURES.md plugins/factory/README.md
Exit: 0
Output:
     M tests/test_board.py
     M tests/test_deploy.py
     M tests/test_land.py
     M tests/test_status.py
     M tests/test_train.py
    ?? .sdlc/work/488-deploy-reports-facts-only/
     tests/test_deploy.py                      | 667 +++++++++++++++++++++---------
     tests/test_land.py                        |   4 +-
     tests/test_status.py                      | 103 +++--
     tests/test_train.py                       |  77 ++--
     20 files changed, 1142 insertions(+), 626 deletions(-)
    14-name = "older-deploy-record"
    15-remove_in = "3.1.0"
    16:where = "scripts/sdlc.py older_deploy"
    17-test = "tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped"
    docs/REFERENCE.md:1
    AGENTS.md:0
    README.md:0
    docs/FEATURES.md:0
    plugins/factory/README.md:0

### Call 3

Command:
    grep -n 'SDLC-OWED' docs/REFERENCE.md; for f in docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; do echo $f; grep -c 'deploying' $f; grep -c 'stopped' $f; grep -c 'sdlc.py deployed' $f; done; grep -nE "deploy[^.]*\b(owed|pending)\b|\b(owed|pending)\b[^.]*deploy" docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; grep -n 'land_deploy' -A3 scripts/sdlc.py | grep -c OWED
Exit: 0
Output:
    179:never its shell alone, and is stopped. A host's `SDLC-OWED:` lines are no longer read; they show as printed, like any other line.
    docs/REFERENCE.md
    3
    36
    1
    skills/close/SKILL.md
    1
    6
    2
    plugins/factory/skills/land/SKILL.md
    1
    4
    1
    0

### Call 4

Command:
    uv run --group dev pytest tests/test_deploy.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............................................                          [100%]
    47 passed in 17.66s

### Call 5

Command:
    uv run --group dev pytest tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_land.py -q -n "${SDLC_CPUS:-2}" -k "deploy" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....................                                                    [100%]
    21 passed in 35.65s

