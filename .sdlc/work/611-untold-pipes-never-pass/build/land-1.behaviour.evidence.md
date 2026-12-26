# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f3abd949-2eaf-4fb4-b457-a901dc2f9499
Task: land-review

### Call 1

Command:
    ls .sdlc/work/611-untold-pipes-never-pass .sdlc/work/611-untold-pipes-never-pass/build; cat .sdlc/work/611-untold-pipes-never-pass/intent.md; git diff 004231fd69cc9ebb9221244149888ad59bb03a18...HEAD --stat
Exit: 0
Output:
     .../611-untold-pipes-never-pass/runs/mend-causes   |    1 +
     .sdlc/work/611-untold-pipes-never-pass/runs/mended |    1 +
     .../work/611-untold-pipes-never-pass/runs/owed.md  |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    4 +
     .../611-untold-pipes-never-pass/runs/spec-draft.md |  146 +++
     .../runs/spec-questions.md                         |   13 +
     .../runs/spec-writer.sessions                      |    1 +
     .../work/611-untold-pipes-never-pass/runs/step.md  |    6 +
     .sdlc/work/611-untold-pipes-never-pass/spec.md     |  146 +++
     plugins/factory/README.md                          |    8 +-
     plugins/factory/scripts/evidence.py                |  143 ++-
     plugins/factory/scripts/factory.py                 |  160 ++-
     tests/test_evidence_record.py                      |  164 ++-
     tests/test_machine.py                              |   60 +-
     44 files changed, 2647 insertions(+), 137 deletions(-)

### Call 2

Command:
    W=.sdlc/work/611-untold-pipes-never-pass; cat $W/checks.md; head -30 $W/build/round-1.gate.md; cat $W/decisions.md; sed -n 1,146p $W/spec.md
Exit: 0
Output:
    ## Alternatives rejected

    - **Only a later piped untold run stops the walk** (the Outcome's narrow reading). This was rejected because `cd wt; X || true`, `X; echo done` and a red `X && Y` hide a red `X` exactly as a pipe does, so the narrow rule closes one door of
    - **Fall back to an earlier told run when nothing changed in between** (the intent's open question 1). The record can't say. `session_calls()` reads shell calls alone, so an `Edit` or `Write` tool's change is in no record, and even a shell
    - **A mend cause of its own for a pipe before the final one** (open question 2). A new cause needs `run_records.MEND_CAUSE_NAMES` and the retrospective's counts to learn it. The piped words already tell the agent what to do in one try, so `
    - **Capture every pipeline's stage exits, so a pipe before the final one could be told.** That would put capture text between the agent's commands, not after its last line, which risks 607 R2's "behaves as it would" for every chain. A pipe
    - **Give each run an id the stage line carries** (exact pairing). `command-run` is never told the call's `tool_use` id, so the reader would have nothing to match the id against. A scratch file per run gives one line per run without it.
    - **Write a key-alone "begin" line before each run and the exits after.** Two lines per run make pairing ambiguous for identical commands that overlap, and the reader would need two line kinds. The scratch file keeps one line per run and on
    - **Keep "first unused line that agrees" and only count key-alone lines** (the smallest edit to the reader). The errexit run writes no line at all, so the reader alone can't know its slot. The writer has to change, and once every run leaves
    - **Remove the capture** (the subtraction the intent weighs). The capture is what lets a piped run count at all. Without it, every piped citation goes back to "run it unpiped".
    - **Refuse a whole-pipe citation that has no stage exits** (607 R8), and **judge a whole-call citation by its pipes** (550 R7). Both rules close the same family of holes, but each overturns a decision those changes made on purpose and would

    ## Verification

    - `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_machine.py -n auto --dist worksteal`: every test passes. Following the bug-fix rule, the tests named in R1 and R3 to R8 are committed first and fail on the base branch
    - `uv run --group dev pytest -q -m portable`: passes, the new pure evidence tests included.
    - The `checks.md` section *The judge's docstrings say the new rules* exits 0, run by `/sdlc:ship` or the landing's `factory.py accept`.
    - `./check.sh`: exits 0, with ruff and the format check clean, pytest all passed with none collected-zero, and `claude plugin validate --strict` ok.
    - The person's, optional and unpaid beyond normal use: over the next few factory runs, compare `runs/mend-causes` for `part-run` against before. A rise would say whether a builder needs a sentence about the latest run deciding (second quest

### Call 3

Command:
    export SDLC_CPUS=${SDLC_CPUS:-2}; grep -n "never outranks one that tells\|first unused line\|left for a later call" plugins/factory/scripts/evidence.py; echo grep=$?; uv run --group dev pytest -q -n 2 tests/test_evidence_record.py -k "later_untold or later_told or pipe_before_the_final or latest_run_wins or told_only_when" 2>&1 | tail -5; uv run --group dev pytest -q -n 2 tests/test_machine.py -k "shlex_cant or every_captured_run or no_stage_file or hook_refused_call or no_stage_line or verbose or alias_or_set" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    grep=1
    bringing up nodes...
    bringing up nodes...

    .....                                                                    [100%]
    5 passed in 1.96s
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 10.15s

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_machine.py -k "hook_refused_call or no_stage_line or alias_or_set or stage_lines_go" 2>&1 | tail -4; grep -n "command-run" plugins/factory/scripts/factory.py | head -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 0.80s
    6817:# `agent`'s start and `command-run`'s give-up line read it, admission never.
    6965:    for `command-run`'s line alone."""
    9533:    each shell command it runs goes through `command-run`, and each Bash call but a slot-free
    9541:    carry the stage exits `command-run` wrote for them (`evidence.staged_calls()`), with any
    9542:    run's scratch file a killed `command-run` left beside it (611 R5); a fallback session's carry

### Call 5

Command:
    git status --short | head -3; ! grep -n "never outranks one that tells" plugins/factory/scripts/evidence.py && ! grep -n "first unused line" plugins/factory/scripts/evidence.py && ! grep -n "left for a later call" plugins/factory/scripts/evidence.py; echo exit=$?
Exit: 0
Output:
     M .sdlc/work/611-untold-pipes-never-pass/build/land-accept.md
     M .sdlc/work/611-untold-pipes-never-pass/runs/land-step.md
     M .sdlc/work/611-untold-pipes-never-pass/runs/land-times.jsonl
    exit=0

