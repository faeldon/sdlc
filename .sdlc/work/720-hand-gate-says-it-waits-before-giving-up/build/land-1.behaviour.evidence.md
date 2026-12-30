# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1829cef4-4ee4-4543-aa18-a825d6dabdfe
Task: land-review

### Call 1

Command:
    git diff 6165db2b73085680c95229589383299beb960d82...HEAD --stat && ls .sdlc/work/720-hand-gate-says-it-waits-before-giving-up/ && cat .sdlc/work/720-hand-gate-says-it-waits-before-giving-up/intent.md && cat .sdlc/work/720-hand-gate-says-it-waits-before-giving-up/checks.md; ls .sdlc/work/720-hand-gate-says-it-waits-before-giving-up/build
Exit: 0
Output:
    ## Open questions

    ## Approach

    In `_hand_slot()`, move each `if time.monotonic() - start >= wait: raise …` below what its branch
    prints: `MemoryTimeout` after the memory line, `SlotTimeout` after the waiting line and the place in
    line, each still before its sleep and still after its ticket's cause is noted. That is
    `machine_slots()`'s order.

    The new test, in `tests/test_hand_gate.py`, takes `_hand_slot()` with a limit of 0 seconds, once with
    the slot held and once with the slot free under memory pressure, and asserts the waiting line was
    printed before the timeout was raised, and no ticket left. A limit of 0 is past at the first look on
    any machine, so it needs no short sleep and no guess at speed.
    (eval):1: no matches found: .sdlc/work/720-hand-gate-says-it-waits-before-giving-up/checks.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 2

Command:
    git diff 6165db2b73085680c95229589383299beb960d82...HEAD -- scripts/sdlc.py tests/test_hand_gate.py; head -20 .sdlc/work/720-hand-gate-says-it-waits-before-giving-up/build/round-1.gate.md
Exit: 0
Output:
         it says, and gives up on, memory (`MemoryTimeout`), never a busy slot; with every slot held it
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 44874265ec8e0f92296cd0ce9f6f0772494bbb21
    Changed: 3bfda77d3e5f6ec40c344496933efbdc1fd0f7f6020b0b736f0170ef4013c0b3
    Weighed: round_check 495.0s here, round_remote 68.6s overhead, so remote
    Remote: round_remote
    Build: cb07ec4546ce3737
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 345.6
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py -k "hand_gate" -n 0 2>&1 | tail -5
    git show 6165db2b:scripts/sdlc.py > /tmp/old_sdlc.py 2>/dev/null; mkdir -p /tmp/oldchk && cp -r . /tmp/oldchk/w 2>/dev/null; cd /tmp/oldchk/w && git checkout -q 6165db2b -- scripts/sdlc.py && uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py -k "past_its_limit" -n 0 2>&1 | tail -5
Exit: 0
Stages: 2 0
Output:
    ........................................................................ [ 77%]
    .....................                                                    [100%]
    93 passed in 30.70s

    [stderr]
    dyld[25303]: Library not loaded: @executable_path/../lib/libpython3.12.dylib
      Referenced from: <4C4C4445-5555-3144-A1BD-5CFFB576267D> /private/tmp/oldchk/w/.venv/bin/python
      Reason: tried: '/private/tmp/oldchk/w/.venv/lib/libpython3.12.dylib' (no such file)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/720-hand-gate-says-it-waits-before-giving-up

### Call 4

Command:
    cd /tmp/oldchk/w && rm -rf .venv && W=<path-to-clone>/.claude/worktrees/720-hand-gate-says-it-waits-before-giving-up && $W/.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_hand_gate.py -k "past_its_limit" -n 0 2>&1 | tail -6; rm -rf /tmp/oldchk /tmp/old_sdlc.py
Exit: 0
Output:
    E         Use -v to get more diff

    tests/test_hand_gate.py:1530: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for
    1 failed, 92 deselected in 1.60s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/720-hand-gate-says-it-waits-before-giving-up

