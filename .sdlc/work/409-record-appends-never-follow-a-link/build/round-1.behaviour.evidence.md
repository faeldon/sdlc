# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1ec2f3fb-08ea-4a53-aae6-41718bdf8673
Task: review

### Call 1

Command:
    cd .sdlc/work/409-record-appends-never-follow-a-link && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    - **Contracts:** the scripts run on Windows: `O_NOFOLLOW` doesn't exist there, so the refusal must
      work without it (an `is_symlink()` check, or `O_NOFOLLOW` only where `os` has it); every
      `open()` that writes text passes `newline="\n"`.

    ## Constraints

    - The earlier bindings removed are the dead ones: no reader's match changes.
    - No record path or format changes.

    ## Open questions

    None.

    ## Approach

    In `_record_write()`'s append branch, refuse a path that is a symlink before opening it (raise
    `OSError`, which every caller already drops), and where `os.O_NOFOLLOW` exists open with it so a
    link swapped in between the check and the open is refused too; keep `newline="\n"`. Delete the
    first `SINCE_RE` (line ~2160) and the first `FENCE_RE` (line ~2209), leaving the later bindings in
    force. Add a test with a symlinked record path pointing outside the tree.

### Call 2

Command:
    git log --oneline -5; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
    e8f1cac0 Retire 2026-12-15-12
    8495e1f7 Retire 2026-12-10-10
    05243c01 Close 404-docs-say-what-the-code-does
    07f05921 Six docs that say something the code no longer does
    54a0ef07 Close 403-bash-timeouts-test-ignores-the-runner

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/409-record-appends-never-follow-a-link && git status --short | head; git diff HEAD -- plugins tests | head -150; cat .sdlc/work/409-record-appends-never-follow-a-link/checks.md; head -30 .sdlc/work/409-record-appends-never-follow-a-link/build/round-1.gate.md
Exit: 0
Output:
    Waited: 466.6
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
          ❯ agents: sdlc:docs

### Call 4

Command:
    grep -n '^SINCE_RE = \|^FENCE_RE = ' plugins/factory/scripts/factory.py; grep -c 'SINCE_RE = re.compile(r"^SINCE: (\\d{4}-' plugins/factory/scripts/factory.py
Exit: 0
Output:
    7179:SINCE_RE = re.compile(r"^SINCE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    10314:FENCE_RE = re.compile(r"^\s*(```|~~~)")
    1

### Call 5

Command:
    uv run --group dev pytest tests/test_machine.py::test_a_record_append_never_follows_a_symlink -q -p no:cacheprovider 2>&1 | tail -5
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.12s

