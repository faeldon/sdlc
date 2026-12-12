# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 58e0755e-516d-4e6f-b699-0b9a8e0cdc9b
Task: land-review

### Call 1

Command:
    ls .sdlc/work/350-landing-fix-in-own-folder .sdlc/work/350-landing-fix-in-own-folder/build .sdlc/work/350-landing-fix-in-own-folder/reviews/* && git status --short && git log --oneline 4f8ca71f209473db8b2fc4b91041f734c762a53b..HEAD && git diff --stat 4f8ca71f209473db8b2fc4b91041f734c762a53b...HEAD
Exit: 0
Output:
     .../reviews/round-1/docs.md                        |  21 +
     .../reviews/round-1/security.md                    |  23 +
     .../reviews/round-1/test.md                        |  31 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../350-landing-fix-in-own-folder/runs/costs.jsonl |   7 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../350-landing-fix-in-own-folder/runs/step.md     |   6 +
     plugins/factory/README.md                          |   4 +-
     plugins/factory/scripts/landing.py                 |  14 +-
     plugins/factory/skills/land/SKILL.md               |   4 +-
     tests/test_land.py                                 |  33 +
     tests/test_train.py                                |  44 ++
     32 files changed, 1598 insertions(+), 5 deletions(-)

### Call 2

Command:
    git diff 4f8ca71f209473db8b2fc4b91041f734c762a53b...HEAD -- plugins tests && cd .sdlc/work/350-landing-fix-in-own-folder && cat intent.md decisions.md plan.md entries.md
Exit: 0
Output:
    - `test_a_fix_to_the_changes_own_documents_is_a_fix` (test_land.py): Outcome 1 (amended, `Fixed
      while landing`), Outcome 2 (run records alone still stop).
    - `test_a_train_fix_that_removes_a_check_reaches_the_gate` (test_train.py): Outcome 3 (the
      approver's `checks` step before `accept`), Outcome 4 (reaches the gate, lands).

    ## Rollback

    `git revert` undoes it all: nothing is written outside the code and tests.
    # 350-landing-fix-in-own-folder — entries

    ## [2026-12-13-3] [nit] no case covers `spec.md`, so dropping it from `FIX_DOCS` fails no test, although the intent names it; add a `("spec.md", ...)` case, or drop it from the tuple if D2's `runs/edited.md` stop makes it unreachable

    Raised by the test review of 350-landing-fix-in-own-folder, round 1: tests/test_land.py:5528: no case covers `spec.md`, so dropping it from `FIX_DOCS` fails no test, although the intent names it; add a `("spec.md", ...)` case, or drop it fr

    Theme: tests
    Paths: tests/test_land.py
    Cost: S
    Value: med
    Raised by: 350-landing-fix-in-own-folder (correctness)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/350-landing-fix-in-own-folder/.sdlc/work/350-landing-fix-in-own-folder && cat build/land-1.gate.md | head -60; cat reviews/round-1/behaviour.md findings.md; ls checks.md spec.md
Exit: 1
Output:
    plugins/factory/README.md:185: the new sentence about `checks.md` now sits just before "Your words for it go into…", so "it" reads as `checks.md`, not the fix; say "Your words for the fix" and rewrap the long line

    Evidence: plugins/factory/README.md:185
    Class: docs review, round 1
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: docs

    ## F6. [nit] [context] "a `checks.md` it changed goes through `checks` before any `accept`" (and README.md:185, "goes to the approver before it runs") leaves out one case: a changed command that isn't on the read-only list stops at `accept`

    plugins/factory/skills/land/SKILL.md:295: "a `checks.md` it changed goes through `checks` before any `accept`" (and README.md:185, "goes to the approver before it runs") leaves out one case: a changed command that isn't on the read-only lis

    Evidence: plugins/factory/skills/land/SKILL.md:295
    Class: docs review, round 1
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: docs
    ls: checks.md: No such file or directory
    ls: spec.md: No such file or directory

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/350-landing-fix-in-own-folder && uv run --group dev pytest -q tests/test_train.py::test_a_train_fix_that_removes_a_check_reaches_the_gate tests/test_land.py::test_a_fix_to_the_changes_own_documents_is_a_fix
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 15.07s

