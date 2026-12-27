# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6783bac6-8082-43b1-97da-6628a39b6afd
Task: land-review

### Call 1

Command:
    ls .sdlc/work/640-stop-names-its-own-way-on .sdlc/work/640-stop-names-its-own-way-on/build; cat .sdlc/work/640-stop-names-its-own-way-on/intent.md; cat .sdlc/work/640-stop-names-its-own-way-on/checks.md; git diff --stat 00aa57bd52c17cb3c242324162c3217300c3f426...HEAD
Exit: 0
Output:
     .../640-stop-names-its-own-way-on/runs/costs.jsonl |  16 +
     .../640-stop-names-its-own-way-on/runs/held.md     |   5 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  68 +++
     .../640-stop-names-its-own-way-on/runs/mend-causes |   1 +
     .../work/640-stop-names-its-own-way-on/runs/mended |   1 +
     .../640-stop-names-its-own-way-on/runs/owed.md     |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-security.sessions                |   2 +
     .../runs/reviewer-test.sessions                    |   2 +
     .../runs/session-start.jsonl                       |  13 +
     .../640-stop-names-its-own-way-on/runs/step.md     |   6 +
     plugins/factory/README.md                          |   9 +-
     plugins/factory/scripts/train.py                   |  51 +-
     plugins/factory/skills/land/resume.md              |  12 +-
     tests/test_train.py                                |  40 +-
     50 files changed, 1825 insertions(+), 28 deletions(-)

### Call 2

Command:
    git diff 00aa57bd52c17cb3c242324162c3217300c3f426...HEAD -- plugins tests; head -30 .sdlc/work/640-stop-names-its-own-way-on/build/land-1.gate.md
Exit: 0
Output:
    Seconds: 723.6
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them tests/test_train.py::test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed in 28.44s

