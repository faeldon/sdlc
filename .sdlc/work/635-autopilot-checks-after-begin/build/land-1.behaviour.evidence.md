# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 77b6d548-aa2f-42b9-adfe-b90e85125043
Task: land-review

### Call 1

Command:
    ls .sdlc/work/635-autopilot-checks-after-begin .sdlc/work/635-autopilot-checks-after-begin/build; cat .sdlc/work/635-autopilot-checks-after-begin/intent.md; git diff 8aba6d0b08275908fa551cc850e31c6a923b5fe3...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    9 +
     .../runs/spec-draft.md                             |  111 ++
     .../runs/spec-questions.md                         |   25 +
     .../runs/spec-writer.sessions                      |    1 +
     .../635-autopilot-checks-after-begin/runs/step.md  |    6 +
     .../work/635-autopilot-checks-after-begin/spec.md  |  111 ++
     docs/REFERENCE.md                                  |    2 +-
     plugins/factory/README.md                          |    9 +-
     plugins/factory/scripts/autopilot.py               |   75 +-
     plugins/factory/scripts/factory.py                 |    8 +-
     plugins/factory/scripts/landing.py                 |    3 +-
     plugins/factory/scripts/train.py                   |   88 +-
     tests/test_autopilot.py                            |  214 +-
     tests/test_train.py                                |  116 ++
     50 files changed, 3401 insertions(+), 95 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/635-autopilot-checks-after-begin/.sdlc/work/635-autopilot-checks-after-begin && cat checks.md spec.md build/round-1.gate.md; git log --oneline -3; echo $SDLC_CPUS
Exit: 0
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: d5ce1d487e59145a46a497eb981be2bd640cefb4
    Changed: e53022bede8af7f7cf0ad583de570a6da5d38b96262275b20c2880c4a360c35f
    Build: e397897f0ee8c73c
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 623.1s, ended 2026-12-27T15:20:32Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    6422661b Autopilot runs a change's acceptance checks once, after the train begins
    8aba6d0b A put-back removes a left path only inside its worktree, and says why when it can't
    4b7c6103 Close 638-board-track-after-a-mend
    1

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/635-autopilot-checks-after-begin && uv run --group dev pytest -q -n 1 tests/test_autopilot.py tests/test_train.py -k "begin_names_after or far_behind_change_whose_checks or fail_after_begin or eject or every_change_left or out_of_time or current_pass or couldnt_be_brought_up or unlisted_command or eject_is_refused or bring_up_undo" 2>&1 | tail -15
    git diff 8aba6d0b08275908fa551cc850e31c6a923b5fe3...HEAD -- docs/REFERENCE.md plugins/factory/README.md plugins/factory/scripts/factory.py | grep '^[+-]'
Exit: 0
Stages: 0 0
Output:
    +++ b/plugins/factory/README.md
    -waiting up to `wait` minutes for a change nearly ready when landing them together saves a run.
    +running each change's acceptance checks after its train begins, never before it: `factory.py
    +accept` for each change `--begin` names as still to run, on the tree as brought up, so each runs
    +once. A change whose checks don't pass there is held in the words a run out of time or a failure
    +gets, and taken out with `train --eject`, whose fault, where the train names none, is checks still
    +due before the commit (cause `refusal`, recorded as a change `--begin` leaves out, its way on
    +`/sdlc-factory:land <NNN>`, which runs them again after its yes); the rest lands. An eject
    +refused there ends the train with `train --stop`. It waits up to `wait` minutes for a change
    +nearly ready when landing them together saves a run.
    --- a/plugins/factory/scripts/factory.py
    +++ b/plugins/factory/scripts/factory.py
    -    changed ones both the read-only list and the approver cleared; and autopilot before its
    -    train. A loop's attempt carries its `By:` line (`_accept_by()`), so only a person's is counted
    -    as a stop. Before
    -    the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
    +    changed ones both the read-only list and the approver cleared; and autopilot after its train
    +    begins, for the changes `train --begin`'s `accept` names (635). A loop's attempt carries its
    +    `By:` line (`_accept_by()`), so only a person's is counted as a stop. Before the landing's
    +    commit it records the landing step `checks` (`_record_land()`), for the board;

