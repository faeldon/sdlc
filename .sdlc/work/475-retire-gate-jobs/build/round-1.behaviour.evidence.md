# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1eba1077-7614-4700-a069-acb049e6765a
Task: review

### Call 1

Command:
    ls .sdlc/work/475-retire-gate-jobs .sdlc/work/475-retire-gate-jobs/build; cat .sdlc/work/475-retire-gate-jobs/intent.md; git log --oneline -3; git diff --stat $(git merge-base HEAD main) | tail -20
Exit: 75
Output:
    475-retire-gate-jobs: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/475-retire-gate-jobs .sdlc/work/475-retire-gate-jobs/build
Exit: 0
Output:
    .sdlc/work/475-retire-gate-jobs:
    build
    checks.md
    decisions.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md

    .sdlc/work/475-retire-gate-jobs/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 3

Command:
    git status --short | head
Exit: 0
Output:
     M .sdlc/deprecations.toml
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/parking.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_factory_gate.py

### Call 4

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config
Exit: 0
Output:
      "effort": {
        "spec-writer": "high",
        "builder": "medium",
        "code": "medium",
        "security": "high",
        "test": "medium",
        "behaviour": "medium",
        "ui": "medium",
        "ux": "medium",
        "docs": "medium",
        "arbiter": "medium",
        "approver": "medium",
        "resolver": "medium",
        "autopilot-planner": "medium",
        "intent-writer": "medium",
        "sensitive-builder": "high",
        "fable": "high"
      },
      "warnings": []
    }

### Call 5

Command:
    uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does tests/test_factory_park.py::test_a_gate_that_isnt_busy_leaves_an_agent_park 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 48%]
    ........................................................................ [ 65%]
    ........................................................................ [ 81%]
    ........................................................................ [ 97%]
    .........                                                                [100%]
    441 passed in 38.69s

### Call 6

Command:
    grep -rnE '_gate_jobs\(|_gate_jobs_warning|DEFAULTS\["gate_jobs"\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\(.gate_jobs.' scripts plugins/factory/scripts; grep -c gate-jobs .sdlc/deprecations.toml
Exit: 0
Output:
    0

### Call 7

Command:
    grep -n 'gate_jobs' docs/REFERENCE.md plugins/factory/README.md plugins/factory/MACHINE.md AGENTS.md
Exit: 0
Output:
    docs/REFERENCE.md:356:quarters of the pool, an agent one slot, a UI reviewer two. The top-level `gate_jobs` key is no
    docs/REFERENCE.md:701:dropped (`FACTORY_KEYS` in `sdlc.py`; today `gate_jobs`, which the factory no longer reads, its
    docs/REFERENCE.md:1281:read from the base branch's `.sdlc/factory.toml`, *The machine's share*; `gate_jobs` is no longer
    plugins/factory/README.md:348:  three quarters of the pool, one gate on its fixed weight at a time (the top-level `gate_jobs` key
    plugins/factory/MACHINE.md:45:   fixed weight run one at a time and don't pile up. (`gate_jobs`, which once counted the turns,
    AGENTS.md:347:`gate_jobs`, which is no longer read: `[machine] slots` replaces it) and the machine slots' lock

