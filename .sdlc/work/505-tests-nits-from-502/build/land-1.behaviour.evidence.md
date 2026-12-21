# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 035880fb-bdca-4e40-833b-701f6db0a809
Task: land-review

### Call 1

Command:
    cd .sdlc/work/505-tests-nits-from-502 && ls; cat intent.md | head -60; git diff 9344ca681d863bdefffbe657a5a1c2d31232e1ff...HEAD --stat
Exit: 0
Output:
     .../work/505-tests-nits-from-502/runs/costs.jsonl  |   6 +
     .../work/505-tests-nits-from-502/runs/land-step.md |   7 +
     .../505-tests-nits-from-502/runs/land-times.jsonl  |   1 +
     .../505-tests-nits-from-502/runs/machine-use.jsonl |  61 ++
     .../runs/machine-waits.jsonl                       |  16 +
     .../work/505-tests-nits-from-502/runs/mend-causes  |   1 +
     .sdlc/work/505-tests-nits-from-502/runs/mended     |   1 +
     .../505-tests-nits-from-502/runs/never-ran.jsonl   |   1 +
     .sdlc/work/505-tests-nits-from-502/runs/owed.md    |   5 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   6 +
     .sdlc/work/505-tests-nits-from-502/runs/step.md    |   6 +
     tests/test_factory_depth.py                        |   3 +
     tests/test_factory_seed.py                         |   9 +-
     tests/test_indicators.py                           |  59 ++
     tests/test_train.py                                |  39 +-
     tests/train_driver.py                              |   7 +-
     35 files changed, 1600 insertions(+), 11 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/505-tests-nits-from-502 && git diff 9344ca681d863bdefffbe657a5a1c2d31232e1ff...HEAD -- tests/ ; sed -n 60,103p .sdlc/work/505-tests-nits-from-502/intent.md; ls .sdlc/work/505-tests-nits-from-502/checks.md
Exit: 1
Output:
      as such, not worked around.

    ## Approach

    - Give the driver's reask branch `_recorded(reply)` and drive one landing reask in a test.
    - Derive the driver's steps from `inspect.getsource(drive_train)`, through its
      `nxt == "<step>"` branches, and check that set against `TRAIN_STEPS`.
    - Add the change-number case to the seed routing test.
    - Rework or remove the "unlisted" half.
    - Write the four indicator unit tests from each function's docstring.

    Nits taken in: 2026-12-20-44, 2026-12-20-45, 2026-12-20-47, 2026-12-20-48, 2026-12-20-49.

    ## Open questions

    - For the "unlisted" half: is there a setup with no sensitive list in which a broken rule would
      name a docs round, or should that half simply be removed?
    - Does anything outside `test_train.py` import `DRIVER_STEPS`? If so, it stays, checked against
      the branches.
    ls: .sdlc/work/505-tests-nits-from-502/checks.md: No such file or directory

### Call 3

Command:
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_indicators.py tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...


    no tests ran in 0.18s

### Call 4

Command:
    grep -rn "_docs_round_can\|DRIVER_STEPS" tests plugins scripts | head; grep -n "reask" tests/test_train.py | head
Exit: 0
Output:
    ugrep: warning: tests: No such file or directory
    ugrep: warning: plugins: No such file or directory
    ugrep: warning: scripts: No such file or directory
    ugrep: warning: tests/test_train.py: No such file or directory

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/505-tests-nits-from-502 && SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_indicators.py tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full tests/test_train.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 17%]
    ........................................................................ [ 34%]
    ........................................................................ [ 52%]
    ...............................................................s........ [ 69%]
    ........................................................................ [ 87%]
    .....................................................                    [100%]
    412 passed, 1 skipped in 282.41s (0:04:42)

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/505-tests-nits-from-502 && grep -rn "_docs_round_can\|DRIVER_STEPS" tests plugins scripts | head; git diff 9344ca681d863bdefffbe657a5a1c2d31232e1ff...HEAD --stat -- scripts plugins | tail -2
Exit: 75
Output:
    505-tests-nits-from-502: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 7

Command:
    grep -rn "_docs_round_can\|DRIVER_STEPS" tests plugins scripts | head; git diff 9344ca681d863bdefffbe657a5a1c2d31232e1ff...HEAD --stat -- scripts plugins | tail -2
Exit: 0
Output:
    tests/test_factory_depth.py:941:    assert factory._docs_round_can(out), "a light run could take its docs round here"
    plugins/factory/scripts/factory.py:2088:def _docs_round_can(start: dict) -> bool:
    plugins/factory/scripts/factory.py:2147:    names the docs round only where one can run (`_docs_round_can()`); the
    plugins/factory/scripts/factory.py:2212:            if _docs_round_can(start)
    plugins/factory/scripts/factory.py:2247:    docs round is named where the question names it (`_docs_round_can()`), with a `sensitive`
    plugins/factory/scripts/factory.py:2259:        f"{DOCS_ROUND_CLAUSE if sensitive and _docs_round_can(start) else ''}; at most "

