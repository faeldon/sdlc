# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2c68953e-b30a-42d1-9705-b2e1e63e353f
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/634-put-back-keeps-a-stopped-rounds-edits; ls .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits; cat .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/intent.md | head -60; git diff --stat a99c7e3af6de88eba059a67fc3eb3b78d2542574...HEAD; cat .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/build/round-*.gate.md | tail -20
Exit: 0
Stages: 0 0
Output:
     tests/test_train.py                                |  291 +++-
     61 files changed, 3770 insertions(+), 57 deletions(-)
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 3493f1d345c9eec3610ff7c61e10c5af6a80aff9
    Changed: 769ce01de41d36e766567f8d65ce14e0a668eae2ebff269f4c0e7ce1edba42ab
    Build: 42bc72ad77bec526
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 644.7s, ended 2026-12-27T13:07:42Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/634-put-back-keeps-a-stopped-rounds-edits/.sdlc/work/634-put-back-keeps-a-stopped-rounds-edits; cat checks.md; grep -n "^R[0-9]" spec.md | head -30; cat reviews/round-1/behaviour.md; ls build/round-1.gate.md build/*.gate.md
Exit: 0
Output:
    ## Notes

    - `checks.md` has one check, *A put-back's account names a stopped round's edits*. I expect it to exit 0. The README sentence ("A running or stopped round's edits, … come back uncommitted on that commit, never committed") is present. So is
    - Tests exist for R1 to R9: `test_a_put_back_reads_the_record_s_refusal`, `test_an_eject_carries_a_stopped_round_s_edits`, `test_a_put_back_carries_done_and_left_rounds_together`, `test_left_edits_that_cannot_apply_refuse_naming_them`, `tes
    - I did not run the whole suite or `check.sh`. The round's gate record, `build/round-1.gate.md`, is PASS (exit 0).
    - I did not run the spec's optional scratch-host walk-through. It is marked optional and is not a requirement's check.

    ## Evidence

    I read the intent, spec, `checks.md` and the gate record. The gate record shows a PASS for `./check.sh --round --remote` at scope round.

    I ran the spec's selected tests with 2 workers:

    `pytest tests/test_train.py -k "put_back or left_edits or amend_record_leaves or refused_reset or pair_ends_on_every_way_out or stopped_round or refusal"`

    All 24 passed in 87 seconds. They cover the eject and stop put-back paths, a done round combined with left edits, the clash refusal that names the paths, the refused reset giving the edits back, and `_amend_record`'s `leave` argument. The s
    build/land-1.gate.md
    build/patch-1.gate.md
    build/round-1.gate.md
    build/round-1.gate.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/634-put-back-keeps-a-stopped-rounds-edits; head -12 .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/build/land-1.gate.md; git log --oneline -3; SDLC_CPUS=2 timeout 800 uv run --group dev pytest tests/test_train.py -q -n 2 -k "put_back or left_edits or amend_record_leaves or refused_reset or stopped_round or refusal" 2>&1 | tail -5
    f=plugins/factory/README.md; tr -s '[:space:]' ' ' < $f | grep -cF "A running or stopped round's edits, and anything else uncommitted outside the change's folder, come back uncommitted on that commit, never committed"; tr -s '[:space:]' ' ' < $f | grep -cF 'the refusal names each path for you to keep or discard'; grep -cF 'a change whose round left edits is never put back' tests/test_train.py
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --remote
    Remote: land_remote
    Build: 4b2c60b4720d2b29
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 651.1
    Waited: 0.0
    4b2c60b4 A train puts a change back even when its round left code edits
    a99c7e3a Unseen cases read only their own head, and the docs name seed-spec's session
    8fa7f01d File 2026-12-27-26
    bringing up nodes...
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 38.79s
    1
    1
    0

