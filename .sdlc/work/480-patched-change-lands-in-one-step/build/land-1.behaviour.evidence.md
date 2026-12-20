# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 73b132e2-fd34-444b-a49b-d2518bf0ccef
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/480-patched-change-lands-in-one-step; ls .sdlc/work/480-patched-change-lands-in-one-step .sdlc/work/480-patched-change-lands-in-one-step/build; git diff --stat 330ef400ab508d05e6fcc682e217f5e6726096de...HEAD
Exit: 0
Output:
     .../runs/machine-waits.jsonl                       |  16 +
     .../runs/mend-causes                               |   1 +
     .../runs/mended                                    |   1 +
     .../runs/owed.md                                   |   5 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   9 +
     .../runs/spec-draft.md                             |  97 +++
     .../runs/spec-questions.md                         |   9 +
     .../runs/spec-writer.sessions                      |   1 +
     .../runs/step.md                                   |   6 +
     .../480-patched-change-lands-in-one-step/spec.md   |  97 +++
     plugins/factory/README.md                          |   8 +-
     plugins/factory/scripts/landing.py                 | 125 +++-
     tests/test_land.py                                 | 108 +++
     tests/test_train.py                                |  40 ++
     41 files changed, 2075 insertions(+), 29 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/480-patched-change-lands-in-one-step; git diff 330ef400ab508d05e6fcc682e217f5e6726096de...HEAD -- plugins/factory/scripts/landing.py; head -30 .sdlc/work/480-patched-change-lands-in-one-step/build/round-1.gate.md
Exit: 0
Output:
    Seconds: 375.3
    Waited: 0.0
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

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/480-patched-change-lands-in-one-step; uv run --group dev pytest tests/test_land.py tests/test_train.py -k "patch or put_back" -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 18.64s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/480-patched-change-lands-in-one-step; grep -n -A3 "before its first landing" plugins/factory/README.md
Exit: 0
Output:
    749:done before its first landing goes into that landing's own commit, with its `Patched
    750-(patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and
    751-the train stacks it next.
    752-

## Run 2

Session: 740755bf-bc20-4a75-aa80-4654ac353d27
Task: land-mend
Replaced: a51926a8c62c3e90

### Call 1

Command:
    uv run --group dev pytest tests/test_land.py tests/test_train.py -k "patch or put_back" -q -n "${SDLC_CPUS:-2}"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 18.96s

### Call 2

Command:
    ls .sdlc/work/480-patched-change-lands-in-one-step .sdlc/work/480-patched-change-lands-in-one-step/reviews 2>&1; git diff --stat 330ef400ab508d05e6fcc682e217f5e6726096de...HEAD | tail -15
Exit: 0
Output:
    spec.md

    .sdlc/work/480-patched-change-lands-in-one-step/reviews:
    land-1
    round-1
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   9 +
     .../runs/spec-draft.md                             |  97 +++
     .../runs/spec-questions.md                         |   9 +
     .../runs/spec-writer.sessions                      |   1 +
     .../runs/step.md                                   |   6 +
     .../480-patched-change-lands-in-one-step/spec.md   |  97 +++
     plugins/factory/README.md                          |   8 +-
     plugins/factory/scripts/landing.py                 | 125 +++-
     tests/test_land.py                                 | 108 +++
     tests/test_train.py                                |  40 ++
     41 files changed, 2075 insertions(+), 29 deletions(-)

### Call 3

Command:
    cat .sdlc/work/480-patched-change-lands-in-one-step/checks.md; sed -n 1,97p .sdlc/work/480-patched-change-lands-in-one-step/spec.md
Exit: 0
Output:
    ## Alternatives rejected

    - **`patch_unamended()` skips rounds that the landing commit already holds** (the intent's second option). The commit would then never carry the `Patched (patch-<k>):` paragraph, which is the only place history says what a round patched. De
    - **Removing the `pre is None and patch_unamended()` check from the train's reading** (the subtraction). It's what amends a put-back change's later round into its kept commit. Without it, 456 R18 breaks: a second put-back would drop the rou
    - **Committing first, then calling `_amend_patch()` in the same `land` call.** One call would still finish the step. But it makes two git writes where one is enough. And `_amend_patch()`'s check for untracked files from before the round wou
    - **Letting `_run_loop()` allow one repeated `commit`.** That only hides the mismatch, and it weakens the stop that catches a step that really didn't take.
    - **Writing the record after ship and staging it alone.** That also works, but writing it before `_record_land("ship")` follows the same pattern as the `ship` step record, and lets ship's staging carry it. If ship turns out not to stage the

    ## Verification

    Run unattended (the factory's gate):

    - `uv run --group dev pytest tests/test_land.py -k "patch" -q`: R1, R2 and R4's tests pass, with no failures.
    - `uv run --group dev pytest tests/test_train.py -k "patch or put_back" -q`: R3's new test and `test_a_put_back_change_takes_its_patch_into_its_landing_commit` (R5) pass. On today's code, R3's test fails with the reason `train named commit
    - `grep -n "before its first landing" plugins/factory/README.md`: prints one line (R6, the `checks.md` section).
    - `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict` all pass.

    The person's, after it lands:

    - The next real train that holds a change whose patch round ended `done` at `stage: test` reaches `stack` for it in one `land` call, without the "twice in a row" stop. Its landed commit has the `Patched (patch-<k>):` paragraph and `build/pa

### Call 4

Command:
    grep -n "before its first landing\|first landing" plugins/factory/README.md
Exit: 0
Output:
    749:done before its first landing goes into that landing's own commit, with its `Patched

### Call 5

Command:
    sed -n 745,753p plugins/factory/README.md
Exit: 0
Output:
    `spec.md`, the stage and every archived decision stay as they were, and autopilot never opens or
    steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    its paths in the landing's `unreviewed` signal. The landing then commits the patch with the rest
    of the change, or, for a change a train put back, amends it into the landing commit. A round
    done before its first landing goes into that landing's own commit, with its `Patched
    (patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and
    the train stacks it next.

    <!-- patch steps -->

