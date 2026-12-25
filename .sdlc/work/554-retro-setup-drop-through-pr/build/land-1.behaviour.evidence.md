# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 84ba44ec-6e74-44c7-9b43-61e53481a945
Task: land-review

### Call 1

Command:
    ls .sdlc/work/554-retro-setup-drop-through-pr .sdlc/work/554-retro-setup-drop-through-pr/build; git diff c87d4217933c719e32eade72447946232d413b47...HEAD --stat; cat .sdlc/work/554-retro-setup-drop-through-pr/intent.md
Exit: 0
Output:
    - Nothing is merged, approved or reviewed by the plugin; it never pushes the base branch in this
      mode, and every push names in its lease the commit it expects.
    - With `land = "local"`, nothing changes.
    - A rerun resumes and never proposes or records anything twice.
    - The register still never rides on a change's branch; a retrospective's register edits ride only
      on its own pull request, whole.
    - The factory still refuses pull-request mode (2026-12-24-24 changes that, not this).

    ## Open questions

    - ~~One branch name per kind, or one per run?~~ Resolved: per run for a retrospective and setup
      (`sdlc-retro-<date>-<hex>`, `sdlc-setup-<hex>`), so teammates' never collide (spec R3).
    - ~~Does a drop's record need a pull request at all?~~ Resolved: no; in PR mode it is recorded on
      its issue, closed as not planned, with its tip kept under `refs/sdlc/dropped/<NNN-slug>` (spec
      R21–R23).
    - ~~Should a proposed retrospective block a second one on the same machine?~~ Resolved: yes, as a
      release does, until its pull request is closed (spec R11).
    - ~~How does the next window treat a teammate's open one?~~ Resolved: it bounds nothing until it
      merges, and `retro-commit --check` lists it (spec R20).

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr/.sdlc/work/554-retro-setup-drop-through-pr && cat checks.md; cat build/land-1.gate.md | head -30; cat reviews/round-2/behaviour.md; cat build/land-accept.md | head -40
Exit: 0
Output:
    ## Attempt 3

    Verdict: PASS
    Build: c0105e7356e20691

    - Its limits: exit 0, passed
        (no output)
    - pr-check: exit 0, passed
        (no output)

    ## Attempt 4

    Verdict: PASS
    Build: 2eaa406ebca68df3
    By: train

    - Its limits: exit 0, passed
        (no output)
    - pr-check: exit 0, passed
        (no output)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr && git rev-parse --short HEAD && awk '/^### Landing through a pull request/{p=1; print; next} /^### /{p=0} p' docs/REFERENCE.md | awk '/^\*\*Its limits:\*\*/{p=1} p' ; for n in Sdlc-Counted sdlc-records.json sdlc-retro- sdlc-setup- refs/sdlc/dropped/; do awk '/^### Landing through a pull request/{p=1; print; next} /^### /{p=0} p' docs/REFERENCE.md | grep -cF -- "$n"; done; SDLC_CPUS=2 uv run --group dev pytest -q tests/test_record_pull_request.py tests/test_record_lifecycle.py -n 2 2>&1 | tail -5
Exit: 0
Output:
      factory built is shipped and closed by hand.
    - **GitHub can merge before close folds.** Auto-merge can stay on when somebody with write access
      pushes, so a teammate's commit can merge as it is, and close then refuses the shape. A rule that
      dismisses approvals on a new push (*Dismiss stale pull request approvals when new commits are
      pushed*) leaves time for close to run.
    - **The `Close` commit isn't signed,** nor is the change's own once close folds commits into it, so a
      base branch that requires signed commits won't take them.
    - **A change is numbered before it is proposed,** so two proposed at once can hold the same register
      id. The second is given the next free one, and close says which.

    1
    1
    1
    1
    2

    ........................................................................ [ 35%]
    ........................................................................ [ 70%]
    ...........................................................              [100%]
    203 passed in 142.71s (0:02:22)

