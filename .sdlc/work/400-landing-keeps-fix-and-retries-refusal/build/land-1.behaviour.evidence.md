# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2a3dd9ea-d399-42cf-bec4-44198ce46b31
Task: land-review

### Call 1

Command:
    ls .sdlc/work/400-landing-keeps-fix-and-retries-refusal .sdlc/work/400-landing-keeps-fix-and-retries-refusal/build; git diff --stat 59eede6b8e3850b6940e5ba801d9ab46ab406fe9...HEAD
Exit: 0
Output:
     .../runs/mend-causes                               |    2 +
     .../runs/mended                                    |    2 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/spec-draft.md                             |  138 ++
     .../runs/spec-questions.md                         |   13 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  138 ++
     plugins/factory/README.md                          |   22 +-
     plugins/factory/scripts/autopilot.py               |   12 +-
     plugins/factory/scripts/landing.py                 |  219 +-
     plugins/factory/skills/land/SKILL.md               |   24 +-
     tests/test_autopilot.py                            |   28 +
     tests/test_land.py                                 |   78 +-
     tests/test_train.py                                |  324 ++-
     44 files changed, 4385 insertions(+), 64 deletions(-)

### Call 2

Command:
    cat .sdlc/work/400-landing-keeps-fix-and-retries-refusal/spec.md .sdlc/work/400-landing-keeps-fix-and-retries-refusal/checks.md; head -30 .sdlc/work/400-landing-keeps-fix-and-retries-refusal/build/round-1.gate.md; git diff 59eede6b8e3850b6940e5ba801d9ab46ab406fe9...HEAD -- plugins/factory/scripts plugins/factory/skills
Exit: 0
Output:
    # 400 — A landing keeps its fix through an ejection, and retries a refusal whose cause is gone · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    Nits taken in: 2026-12-13-3, 2026-12-14-31

    **A fix survives a put-back: its code and its documents go back together, and the fix is carried to be made again.**

    R1. When `train --eject` or `train --stop` puts a change back (`_put_back()`), each of the change's `FIX_DOCS` ends up as it is in the pre-train commit, and a doc the pre-train commit doesn't have is removed. The landing's run records (`bui

    R2. A put-back records an approved fix that isn't on the branch any more. For any change whose train entry stores a fix (`_fix_of()`: made, opened or never reached), `_train_eject()` and `_train_stop()` write `runs/land-fix-carried` in the

    ...
    </persisted-output>

### Call 3

Command:
    sed -n 20,140p .sdlc/work/400-landing-keeps-fix-and-retries-refusal/spec.md; cat .sdlc/work/400-landing-keeps-fix-and-retries-refusal/checks.md; head -20 .sdlc/work/400-landing-keeps-fix-and-retries-refusal/build/round-1.gate.md; head -20 .sdlc/work/400-landing-keeps-fix-and-retries-refusal/build/land-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 04eb674807c52617
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 491.4
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish

### Call 4

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} -k "put_back or carried_fix or carries_its_fix or ejected_fix or refusal or retried_resolution or gate_or_review_fault or train_begin or fix_to_the_changes_own or land_check_shows or land_question or holds_a_change_carrying" tests/test_train.py tests/test_land.py tests/test_autopilot.py 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............................................................            [100%]
    61 passed in 69.57s (0:01:09)

### Call 5

Command:
    for f in plugins/factory/skills/land/SKILL.md plugins/factory/README.md; do echo == $f; tr -s '[:space:]' ' ' < $f > /tmp/b400.$$.txt; for s in "nothing is newly allowed or refused in what that capture shows. A newer \`claude\` holds per command on the same reading, and the session audit (\`sdlc-factory-command-slots-off.json\`, below) is the guard should a later version bind otherwise." "A put-back keeps the landing's records, but not a fix's edit to the change's own documents" "their words replace the carried fix: show the carried \`words\` as plain text first" "its carried fixes made again as shown, with how to recover shown" "the rerun's reading goes on at the step that refused" "its landing records come back into its folder, but not a fix's edit to its own documents" "\`yes, with a change\` naming that change replaces it with your new words" "goes on at the step that refused, with no ejection and no new question"; do printf '%s => ' "${s:0:50}"; grep -cF -- "$s" /tmp/b400.$$.txt; done; done; grep -nE '^  runs/land-fix-carried ' plugins/factory/README.md; rm -f /tmp/b400.$$.txt
Exit: 0
Output:
    == plugins/factory/skills/land/SKILL.md
    nothing is newly allowed or refused in what that c => 0
    A put-back keeps the landing's records, but not a  => 1
    their words replace the carried fix: show the carr => 1
    its carried fixes made again as shown, with how to => 1
    the rerun's reading goes on at the step that refus => 1
    its landing records come back into its folder, but => 0
    `yes, with a change` naming that change replaces i => 0
    goes on at the step that refused, with no ejection => 1
    == plugins/factory/README.md
    nothing is newly allowed or refused in what that c => 1
    A put-back keeps the landing's records, but not a  => 0
    their words replace the carried fix: show the carr => 0
    its carried fixes made again as shown, with how to => 0
    the rerun's reading goes on at the step that refus => 0
    its landing records come back into its folder, but => 1
    `yes, with a change` naming that change replaces i => 1
    goes on at the step that refused, with no ejection => 1
    855:  runs/land-fix-carried         R<n>: the person's landing fix a train's eject or stop took off

