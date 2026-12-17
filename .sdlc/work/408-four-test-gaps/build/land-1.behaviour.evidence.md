# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9b7e5eb3-e638-4982-a821-ea2d3672ebcd
Task: land-review

### Call 1

Command:
    ls .sdlc/work/408-four-test-gaps .sdlc/work/408-four-test-gaps/build; git diff --stat e805262db967f7184e907c37a92247d7aa66e5c9...HEAD
Exit: 0
Output:
     .../reviews/round-1/behaviour.md                   |  20 +
     .../408-four-test-gaps/reviews/round-1/code.md     |  15 +
     .../408-four-test-gaps/reviews/round-1/docs.md     |   8 +
     .../work/408-four-test-gaps/runs/approver.sessions |   1 +
     .../work/408-four-test-gaps/runs/builder.sessions  |   1 +
     .sdlc/work/408-four-test-gaps/runs/costs.jsonl     |   5 +
     .sdlc/work/408-four-test-gaps/runs/land-step.md    |   6 +
     .../work/408-four-test-gaps/runs/land-times.jsonl  |   1 +
     .../work/408-four-test-gaps/runs/machine-use.jsonl |  48 ++
     .../408-four-test-gaps/runs/machine-waits.jsonl    |  36 ++
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../408-four-test-gaps/runs/reviewer-code.sessions |   1 +
     .../408-four-test-gaps/runs/reviewer-docs.sessions |   1 +
     .sdlc/work/408-four-test-gaps/runs/step.md         |   6 +
     tests/test_factory_seed.py                         |  22 +
     tests/test_gate_queue.py                           |  16 +-
     tests/test_holding.py                              |  25 +
     tests/test_modules.py                              |   6 +-
     tests/test_retro.py                                |  22 +-
     33 files changed, 1376 insertions(+), 8 deletions(-)

### Call 2

Command:
    git diff e805262db967f7184e907c37a92247d7aa66e5c9...HEAD -- tests; cat .sdlc/work/408-four-test-gaps/checks.md; head -30 .sdlc/work/408-four-test-gaps/build/round-1.gate.md
Exit: 0
Output:
    Waited: 15.0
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
    uv run --group dev pytest -q -p no:cacheprovider tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds tests/test_holding.py::test_a_round_check_on_the_base_is_the_same_run_from_start_to_release tests/test_factory_seed.py::test_a_held_seeds_run_carries_the_round_check tests/test_retro.py::test_a_failing_git_call_says_what_git_said 2>&1 | tail -8
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 36.95s

