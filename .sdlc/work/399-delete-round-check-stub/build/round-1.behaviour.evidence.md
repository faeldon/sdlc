# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 590cb869-1f12-4261-9b36-d3d65829f852
Task: review

### Call 1

Command:
    cd .sdlc/work/399-delete-round-check-stub && ls && cat intent.md && cat checks.md 2>/dev/null; ls build; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat main...HEAD | tail -20
Exit: 0
Output:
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
    8c86b3b1 Close 398-delete-round-selector
    b8288363 Delete this repo's round-test selector and run the whole suite in a build round
    16990311 File 2026-12-16-7

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/399-delete-round-check-stub && test ! -e round-check.sh; echo $?; git status --short | head
Exit: 0
Output:
    0
     D round-check.sh
    ?? .sdlc/work/399-delete-round-check-stub/

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/399-delete-round-check-stub && git grep -l "round-check" -- . ':!tests/test_holding.py' ':!tests/test_modules.py' ':!tests/fixtures/evidence-327-behaviour*.md' ':!.sdlc/work/inbox.md' ':!.sdlc/work/399-delete-round-check-stub'; echo "exit $?"
Exit: 0
Output:
    exit 1

## Run 2

Session: a51fcf08-f189-4362-b5cf-c19c93a59e40
Task: mend
Replaced: 80e75c62bf4214dc

### Call 1

Command:
    ls .sdlc/work/399-delete-round-check-stub .sdlc/work/399-delete-round-check-stub/build; cat .sdlc/work/399-delete-round-check-stub/intent.md; cat .sdlc/work/399-delete-round-check-stub/checks.md
Exit: 0
Output:
    > fail, so it stays out of the suite. The landing reruns every one from the checkout root before
    > it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
    > and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## round-check.sh is gone from the repo

    Only restoring the deleted file could fail it.

    ```sh
    test ! -e round-check.sh
    ```

    ## Nothing names round-check.sh but sample strings, fixtures and the register

    Only a revert, or a new reference added on purpose, could fail it.

    ```sh
    test -z "$(git grep -l "round-check" -- . ':!tests/test_holding.py' ':!tests/test_modules.py' ':!tests/fixtures/evidence-327-behaviour*.md' ':!.sdlc/work/inbox.md' ':!.sdlc/work/399-delete-round-check-stub')"
    ```

### Call 2

Command:
    test ! -e round-check.sh; echo $?
Exit: 0
Output:
    0

### Call 3

Command:
    git grep -l "round-check" -- . ':!tests/test_holding.py' ':!tests/test_modules.py' ':!tests/fixtures/evidence-327-behaviour*.md' ':!.sdlc/work/inbox.md' ':!.sdlc/work/399-delete-round-check-stub'; echo "exit $?"
Exit: 0
Output:
    exit 1

