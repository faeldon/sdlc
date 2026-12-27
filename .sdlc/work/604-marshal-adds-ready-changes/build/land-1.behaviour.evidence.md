# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 64a585fa-88ed-4049-b25f-665d908c7684
Task: land-review

### Call 1

Command:
    ls .sdlc/work/604-marshal-adds-ready-changes .sdlc/work/604-marshal-adds-ready-changes/build; cat .sdlc/work/604-marshal-adds-ready-changes/intent.md; git diff e3d656b26ec619675e7aab32be832c2de09bdf21...HEAD --stat
Exit: 0
Output:
     docs/REFERENCE.md                                  |    6 +-
     plugins/factory/README.md                          |   21 +-
     plugins/factory/agents/marshal.md                  |   27 +-
     plugins/factory/prompts/marshal.md                 |    8 +-
     plugins/factory/scripts/factory.py                 |    2 +-
     plugins/factory/scripts/landing.py                 |  146 +-
     plugins/factory/scripts/train.py                   |  318 +-
     plugins/factory/skills/land/resume.md              |    5 +-
     scripts/metrics.py                                 |    5 +-
     scripts/run_records.py                             |   48 +-
     scripts/sdlc.py                                    |   20 +-
     tests/prompts/marshal-fault.txt                    |    7 +-
     tests/prompts/marshal-plan.txt                     |    7 +-
     tests/test_land.py                                 |   39 +
     tests/test_prompts.py                              |   21 +-
     tests/test_stage_lifecycle.py                      |    2 +-
     tests/test_status.py                               |   25 +
     tests/test_train.py                                |  359 +++
     tests/test_train_lifecycle.py                      |   45 +-
     64 files changed, 5840 insertions(+), 140 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/604-marshal-adds-ready-changes/.sdlc/work/604-marshal-adds-ready-changes && cat checks.md; cat build/round-1.gate.md | head -30; cat build/land-1.gate.md | head -30; cat reviews/round-1/behaviour.md; grep -n "^## \|^### " spec.md | head -40
Exit: 0
Stages: 0 0
Output:
    - The spec names no person-run command for this change. The closest end-to-end path is the factory train driven through a fake marshal, which the change's own tests exercise.

    ## Evidence
    I ran the tests that cover the spec's requirements, using 2 workers (`SDLC_CPUS=2`). The command was `pytest -n 2` over `tests/test_train.py`, `test_land.py`, `test_status.py` and `test_train_lifecycle.py`, filtered by `-k` on add, joined,

    All 83 selected tests passed in 89 seconds. Judging by the `-k` filter, they should include:
    - the ADD-line reader (R1);
    - the refusal cases for who may join, dependencies, the batch limit, autopilot's train and a train begun before 604 (R2, R5–R7);
    - a signal, or `land.auto` off, sending a change to the next landing (R3, R4);
    - a stop taking no addition, and an addition riding on a fault call (R8);
    - the mid-train join, its commit message, and a change leaving at its commit (R9–R11);
    - the status output (R13);
    - the lifecycle table (R14).

    I didn't list the test names to confirm each one ran.
    16:## Requirements
    188:## Design
    249:## Contracts touched
    285:## Alternatives rejected
    320:## Verification

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/604-marshal-adds-ready-changes && for p in "ADD: <change>|plugins/factory/agents/marshal.md" "a clear, newly ready one|plugins/factory/agents/marshal.md" "ADD: <change>: <outcome>|plugins/factory/README.md" "by=auto joined=mid-train|plugins/factory/README.md" "run_records.train_next()|plugins/factory/README.md" "exit JSON's \`joined\`|plugins/factory/skills/land/resume.md" "Sdlc-Landed: by=auto joined=mid-train|docs/REFERENCE.md" 'carries `joined=mid-train` right after|scripts/metrics.py'; do f=${p#*|}; s=${p%%|*}; tr -s '[:space:]' ' ' < $f | grep -qF -- "$s" && echo ok || echo MISSING "$s"; done
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_train.py tests/test_land.py tests/test_status.py tests/test_train_lifecycle.py tests/test_prompts.py -k "add or joined or join or next or lifecycle or marshal or ruling" 2>&1 | tail -8
Exit: 0
Output:
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 83%]
    ..............                                                           [100%]
    86 passed in 88.41s (0:01:28)

