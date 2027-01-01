# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4876aaa2-759f-4e43-a026-74e4996aabb7
Task: review

### Call 1

Command:
    cd .sdlc/work/817-a-landing-records-what-made-it-ask && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat 85bb37a624cdc4ea2366d1622b7ce67492e80268 | tail -20
Exit: 0
Stages: 0 0
Output:
    question shows them, and then they are gone: the change's commit says who approved it (`by=`) and
    how it was gated (`gate=`), never what made it ask. So no retrospective can name the commonest
    signal, or say whether it earns the stop it costs the person.

    **The landing asks git for answers it doesn't use.** It works out which paths a change touches when
    nothing reads them, or when it already has them:

    - `train --begin` does it for every ready change, through `parking.ready()`, and begin reads neither
      the paths nor the overlaps.
    - `_behind_base()` does it however little the base branch has moved, and its answer is used only for a
      change at least `[land] behind` commits behind.
    - `change_entry()` works out the same parts of a change twice, once inside `land_signals()`.

    The survey of 2027-01-01 put this at about seven git calls for each change landed, and about 5,800
    of the 628,808 processes the test suite starts.

    ## Outcome

    ...
    </persisted-output>

### Call 2

Command:
    sed -n 30,200p intent.md | head -60; echo ======; cat spec.md; echo =====; cat checks.md; echo ====; head -30 build/round-1.gate.md
Exit: 0
Output:
    ```
    ====
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 5355a1cc5913d26830ece134aacd712a04d61c30
    Changed: 8280bb6a259331f36b1739a1a33779dd21fedba84027880d7b5de8e5d661a2ad
    Build: d6b9541888e12a65
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 437.7s, ended 2027-01-01T15:27:01Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/817-a-landing-records-what-made-it-ask && grep -c 'signals=' scripts/metrics.py docs/REFERENCE.md plugins/factory/README.md docs/FEATURES.md; grep -n 'last field' scripts/metrics.py; grep -nE 'gate=[^ ]* signals=|after .gate=.' scripts/metrics.py docs/REFERENCE.md plugins/factory/README.md docs/FEATURES.md; git status --short | head
Exit: 0
Stages: 0 0
Output:
    scripts/metrics.py:4
    docs/REFERENCE.md:3
    plugins/factory/README.md:2
    docs/FEATURES.md:1
    237:How the landing was gated (484) is the line's last field, `gate=<kind>`, written by `land --close`
    2362:    `ready_wait=`. In each, the last field is the minutes the others leave, so they add up to
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/train.py
     M scripts/metrics.py
     M scripts/retro.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/817-a-landing-records-what-made-it-ask && SDLC_CPUS=${SDLC_CPUS:-2} uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_land.py tests/test_train.py tests/test_land_question.py tests/test_retro.py tests/test_metrics.py tests/test_land_base.py tests/test_autopilot.py -k "signal or behind or begin or clearing or ready or parts" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 59%]
    .................................................                        [100%]
    121 passed in 40.23s

