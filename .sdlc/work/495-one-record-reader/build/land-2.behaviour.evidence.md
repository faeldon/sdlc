# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a7d855c5-e76d-4ec7-b156-17355ff022af
Task: land-review

### Call 1

Command:
    ls .sdlc/work/495-one-record-reader .sdlc/work/495-one-record-reader/build; git diff --stat eae79e9b15056a251df65cffb8bbbf598a567046...HEAD | tail -30
Exit: 0
Output:
     tests/test_land.py                                 |  122 +-
     tests/test_machine.py                              |  339 +-
     tests/test_metrics.py                              |   48 +-
     tests/test_modules.py                              |  854 ++---
     tests/test_output_checks.py                        |    4 +-
     tests/test_patch_round.py                          |   10 +-
     tests/test_preflight.py                            |    2 +-
     tests/test_prompts.py                              |    2 +-
     tests/test_records_ledger.py                       |   10 +-
     tests/test_retro.py                                |   48 +-
     tests/test_sdlc.py                                 |   18 +-
     tests/test_ship_ledger.py                          |    8 +-
     tests/test_stalled.py                              |   10 +-
     tests/test_status.py                               |    4 +-
     tests/test_supervisor.py                           |   36 +-
     tests/test_train.py                                |   97 +-
     tests/test_unrun.py                                |   46 +-
     tests/test_windows.py                              |    2 +-
     tests/train_driver.py                              |    6 +-
     129 files changed, 11885 insertions(+), 3651 deletions(-)

### Call 2

Command:
    git grep -n factory_records -- scripts plugins tests ':!tests/fixtures' docs AGENTS.md README.md | head; git grep -n -E "test_every_shared_name_is_the_factorys|test_the_park_records_names_stay_pinned|test_the_hold_records_names_stay_pinned|test_the_stall_records_names_stay_pinned|test_the_machine_records_names_stay_pinned|test_the_ready_wait_records_names_stay_pinned" -- tests | head -3; grep -q sdlc_path scripts/run_records.py; echo a$?; grep -q run_records plugins/factory/scripts/factory.py; echo b$?; git grep -n -E "run_records[^\n]*(keeps a copy|keeps copies|copies)" -- plugins/factory/scripts | head -3; grep -l "run_records.py" AGENTS.md docs/REFERENCE.md plugins/factory/README.md | wc -l; grep -c sdlc_path AGENTS.md; tail -5 .sdlc/work/495-one-record-reader/build/land-2.gate.md; head -5 .sdlc/work/495-one-record-reader/build/land-2.gate.md
Exit: 0
Output:
    a0
    b0
           3
    3
        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    GATE: PASS

    ## Attempt 1

    Verdict: PASS

### Call 3

Command:
    uv run --group dev pytest tests/test_modules.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 39%]
    ........................................................................ [ 79%]
    .....................................                                    [100%]
    181 passed in 15.77s

### Call 4

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py --help 2>&1 | head -8; uv run --quiet --script scripts/sdlc.py status 2>&1 | head -8
Exit: 0
Output:
    usage: factory.py [-h]
                      {config,start,seed,open-seed,fresh,verdicts,decisions,ask,carry,defuse,snapshot,gate,check,park,shots,write-spec,stage,hold,urgent,restart,upgrade,move,precheck,agent,sdlc-path,land-check,land,resolve,train,land-verdicts,a
                      ...

    The sdlc-factory layer's mechanism.

    positional arguments:
      {config,start,seed,open-seed,fresh,verdicts,decisions,ask,carry,defuse,snapshot,gate,check,park,shots,write-spec,stage,hold,urgent,restart,upgrade,move,precheck,agent,sdlc-path,land-check,land,resolve,train,land-verdicts,accept,cases,read
    <path-to-clone>/.claude/worktrees/495-one-record-reader/.sdlc/work — 0 open, 1 total   today: 2026-12-21

    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 0

