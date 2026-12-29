# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 89cfe53d-e68d-4187-98e9-797622ab4fa1
Task: land-review

### Call 1

Command:
    ls .sdlc/work/671-sdlc-commands-read-git-once .sdlc/work/671-sdlc-commands-read-git-once/build; git diff --stat 94d0373ffd0f87fea57801d6d752571119343053...HEAD | tail -20; cat .sdlc/work/671-sdlc-commands-read-git-once/intent.md
Exit: 0
Output:
      before its first write, and its status read after the stamp stays its own.
    - The board passes values within one `state()` and keeps none in a module global.
    - No test is renamed, merged or deleted.
    - `factory.py`'s own repeated reads, and close's and the retrospective's, are other seeds'.

    ## Open questions

    - ~~One change, as asked here, or the reads with no signature change first (`main()`'s duplicate,
      `_config_at`'s probe, `_host_cases`) and the hand-downs after?~~ Resolved: one change, approved as drafted, its cut marked between R2 and R3
    - ~~Do the hand-downs keep today's function signatures, going around the functions tests stand in
      for, or do those tests change with the code?~~ Resolved: the tests that stand in for a function on the hand-down path take the new keyword; every hand-down is optional and no test is renamed
    - ~~`_config_at`: show first and ask `rev-parse` only when the show fails, or one `cat-file --batch`
      answering both?~~ Resolved: show first, `rev-parse` only when the show fails (spec R1)
    - ~~Is the combined read of the root and the common dir taken? Only after a test shows one
      `rev-parse` answers both alike in a worktree, a subdirectory, outside git and on a bare layout.~~ Resolved: not taken
    - ~~Is `work_ignored` folded into the one `check-ignore --stdin` call? Only after a test shows a
      directory pattern is still reported before the folder exists.~~ Resolved: taken, behind a test written first; the build stops and asks if that test fails (spec R6)
    - ~~Is the detected base name re-keyed by common dir at all, given the two skeptics disagree on
      whether anything is saved?~~ Resolved: not taken; Verification names the row to look at after this change
    - ~~Base files in read-only commands: reuse `base_config`, or hand a value down?~~ Resolved: a value handed down, for `factory.toml` in `status` and the board alone (spec R9)

### Call 2

Command:
    D=.sdlc/work/671-sdlc-commands-read-git-once; cat $D/checks.md; sed -n 1,200p $D/spec.md | head -170; head -40 $D/build/round-1.gate.md $D/build/land-1.gate.md
Exit: 0
Output:
        .venv/lib/python3.12/site-packages/playwright/_impl/channel_owner.py:352: in finish
            result = await zone.run_async(lambda: awaitable)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

        self = <playwright._impl.utils.zones.Zone object at 0x11c311880>
        func = <function ChannelOwner._wrap_api_call.<locals>.finish.<locals>.<lambda> at 0x11ea82b60>

            async def run_async(self, func: Callable[[], Awaitable[R]]) -> R:
                # Python: run() of an async function. The coroutine runs when it is awaited,
                # so the zone must be current while it is awaited, not while it is created.
                token = <redacted>
                try:
        >           return await func()
                           ^^^^^^^^^^^^
        E           playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 120000ms exceeded.
        E           Call log:
        E             - waiting for locator("#col-needs-you") to be visible

        .venv/lib/python3.12/site-packages/playwright/_impl/utils/zones.py:58: TimeoutError

### Call 3

Command:
    D=.sdlc/work/671-sdlc-commands-read-git-once; grep -nE '^## Attempt|^Verdict|^Scope|^Command|^Exit' $D/build/land-1.gate.md; cat $D/build/land-accept.md | head -30; grep -n TRAIN_GIT_BOUND tests/test_train.py | head -3; echo $SDLC_BASE; git rev-parse HEAD
Exit: 0
Output:
    - No new cache, no closing edit, no test lost: exit 0, passed, 0.0s
        (no output)
    - The train's bound fell: exit 0, passed, 0.0s
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: f70a1c911828fd92
    By: train

    - No new cache, no closing edit, no test lost: exit 0, passed, 0.0s
        (no output)
    - The train's bound fell: exit 0, passed, 0.0s
        (no output)
    6709:TRAIN_GIT_BOUND = 494
    6721:    `TRAIN_GIT_BOUND` git processes, every in-process step's and `sdlc.py` call's counted."""
    6746:    assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"

    f70a1c911828fd929afe8a5be5fdc06d2ae2d40c

### Call 4

Command:
    B=94d0373ffd0f87fea57801d6d752571119343053; git diff --stat $B -- tests/in_process.py scripts/closing.py plugins/factory/ | tail -2; git diff $B -- scripts/sdlc.py scripts/board.py | grep -cE '^\+[A-Za-z_][A-Za-z0-9_]*(:[^=]*)? *= *(\{\}|\[\]|set\(\)|dict\(\))'; git diff $B -- tests/ | grep -oE '^-[[:space:]]*def test_[A-Za-z0-9_]+' | head; 
    D=.sdlc/work/671-sdlc-commands-read-git-once
    uv run --quiet --script scripts/sdlc.py preflight $D 2>&1 | head -40; echo EXIT $?
    uv run --group dev pytest tests/test_git_reads.py tests/test_preflight.py tests/test_folder_ignores.py -q -n ${SDLC_CPUS:-2} 2>&1 | tail -5
Exit: 0
Output:
    0
    ⚠  no change matching '.sdlc/work/671-sdlc-commands-read-git-once'
    EXIT 0
    bringing up nodes...

    ........................................................................ [ 50%]
    ........................................................................ [100%]
    144 passed in 15.08s

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py preflight 671 2>&1 | head -30; echo EXIT ${pipestatus[1]}; uv run --quiet --script scripts/sdlc.py status 2>&1 | head -8
Exit: 0
Stages: 0 0
Output:
      "checks": {
        "change": "671-sdlc-commands-read-git-once",
        "path": "checks.md",
        "exists": true,
        "checks": [
          {
            "name": "No new cache, no closing edit, no test lost",
            "command": "git diff --quiet \"$SDLC_BASE\" -- tests/in_process.py scripts/closing.py plugins/factory/\ngit diff \"$SDLC_BASE\" -- scripts/sdlc.py scripts/board.py | grep -cE '^\\+[A-Za-z_][A-Za-z0-9_]*(:[^=]*)? *= *(\\{\\}|\\[\\]|s
            "timeout": 300,
            "timeout_set": false
          },
    EXIT 0
    <path-to-clone>/.claude/worktrees/671-sdlc-commands-read-git-once/.sdlc/work — 3 open, 4 total   today: 2026-12-29
    ■ Factory: enabled

    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 3

