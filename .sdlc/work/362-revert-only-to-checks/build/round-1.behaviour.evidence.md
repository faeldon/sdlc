# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c50e59aa-e79f-4256-b569-cd1454589a2c
Task: review

### Call 1

Command:
    ls -R .sdlc/work/362-revert-only-to-checks && cat .sdlc/work/362-revert-only-to-checks/{intent,spec}.md; git log --oneline main..HEAD; git diff --stat main...HEAD; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
      alone could break moves to `checks.md`.
    - No rule is restated where it already lives: the prompts point at the process doc's
      *Acceptance* rather than copying it.

    ## Open questions

    - Should `/sdlc:spec`'s own skill, which drafts a spec by hand, say it too?

    ## Approach

    Add one sentence to the spec-writer's *Requirements are the point* bullet: a requirement only a
    deliberate revert could break names a `checks.md` section as its check, never a new suite test
    (the process doc's *Acceptance*). Add a clause to `templates/spec.md`'s Requirements prompt saying
    the same. In `reviewer-test.md`'s *How each test could fail*, add that this holds even when the
    spec's requirement names the test. In `builder.md`'s `checks.md` paragraph, add that a spec naming
    a suite test for such a requirement gets the `checks.md` section instead, said in the report. Check
    `skills/spec/SKILL.md` for the same rule and add the line if it words requirements' checks. Run
    `sdlc.py record` from the change's checkout if `drift` reports the template.
    cat: .sdlc/work/362-revert-only-to-checks/spec.md: No such file or directory
    cpus=1

### Call 2

Command:
    cat .sdlc/work/362-revert-only-to-checks/{checks.md,plan.md,build/round-1.md,build/round-1.gate.md,build/round-1.files}; ls .sdlc/work/362-revert-only-to-checks/decisions.md; git status --short; git diff main...HEAD -- . ':!.sdlc/work'
Exit: 0
Output:
        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    67bd69486e4f4f081597c955723608784b80e247b328cf08362ec9f362562754  .sdlc/setup.json
    e371b5fe06abd69ebf5cda7b4fe3a9c4ee8ac1bbd093d55aa87e31a75ead6856  plugins/factory/agents/builder.md
    600251ecfca821cdbe59e2bfa32022fda56d90d46db8fcfe13067ff04e8418ea  plugins/factory/agents/reviewer-test.md
    a63317a01da6d8411a28c28c52df270edd22d87ff0df4e057cc9c9e6317ecd54  plugins/factory/agents/spec-writer.md
    ce5eb77284eb66113dc5a146ff9cc91213650c6db48da2121c41d2b379f246b9  skills/spec/SKILL.md
    040378687c8d7a40f7b6bc441df61f08be77cd4fc1c429acfb8871daf2650bec  templates/spec.md
    ls: .sdlc/work/362-revert-only-to-checks/decisions.md: No such file or directory
     M .sdlc/setup.json
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/agents/spec-writer.md
     M skills/spec/SKILL.md
     M templates/spec.md
    ?? .sdlc/work/362-revert-only-to-checks/

### Call 3

Command:
    git diff HEAD; git merge-base main HEAD; git rev-parse HEAD main; grep -n -i "acceptance" -A14 guide/process.md | head -40; grep -n -i "acceptance" .sdlc/SDLC.md; grep -rn -i "test that would fail\|would fail without\|fails without\|test it\b" --include=*.md plugins skills templates guide defaults agents
Exit: 0
Output:
    292-  while the outcome holds; `/sdlc:ship` reruns it before it commits, and for a factory change
    293-  the landing reruns it through `factory.py accept`, before its commit unless the build's
    294-  `precheck` already passed it on the change as it stands, and again once the train moves the
    295-  change onto those landing ahead of it. One that can't run, such as
    296-  looking at a rendered page, is recorded in `notes.md`: what was done and what it showed. Either
    297-  way it reaches history with the folder and stays out of the suite, where every later run would
    298-  pay for a check nothing can break by accident.
    299-
    300-A test run that collected nothing is a failure, not a pass: it means discovery broke, and a green
    301-gate that ran zero tests is the quietest way for a broken change to reach `main`.
    302-
    303-#### The gate and the slow gate
    304-
    plugins/factory/agents/spec-writer.md:41:  naming the test that would fail without it: "R4. Saving a draft twice keeps one draft, and a
    plugins/factory/agents/reviewer-code.md:67:   with no code is a finding; so is one with code but no test that would fail without it. Then
    plugins/factory/agents/reviewer-test.md:57:- **Every requirement has a test that would fail without it.** Map each `R<n>` to the test that
    plugins/factory/agents/reviewer-test.md:100:no test that would fail without it, a test can't fail, or the suite fails; PASS otherwise.
    guide/review.md:23:- **tests-fail**: every requirement has a test that would fail without its code. Ship: the
    guide/review.md:65:requirement with code but no test that would fail without it is one too, unless only a revert
    guide/review.md:69:A requirement's test is the one that would fail without its code. For every requirement, the

### Call 4

Command:
    sed -n 36,52p plugins/factory/agents/spec-writer.md; echo ---; sed -n 54,104p plugins/factory/agents/reviewer-test.md; echo ---; sed -n 60,72p guide/review.md; echo ---; sed -n 92,126p plugins/factory/agents/builder.md; echo ---; git diff --stat d0acae26 main -- plugins/factory/agents templates skills/spec .sdlc/setup.json guide
Exit: 0
Output:
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## <What the check proves, as its name>

    <Why only a revert could fail it, in a sentence.>

    ```sh
    <the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    ```
    ````

    When the build departs from `plan.md`, update `plan.md`: a plan that no longer says what was built
    misleads the review that reads it.

    ## Decisions that aren't yours

    Some calls belong to the person, not to you: a trade-off the spec leaves open, a policy, a change
    of scope, anything the intent's constraints or the policy doc don't settle, and anything the spec
    turns out to have wrong. Don't guess at one, and don't bury it in a comment. Raise it, one line
    ---

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/362-revert-only-to-checks/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

### Call 6

Command:
    S=$(mktemp -d) && W="$PWD" && echo "$S" && cd "$S" && git init -q -b main && git commit -q --allow-empty -m init && uv run --quiet --script "$W"/scripts/sdlc.py new --help
Exit: 0
Output:
    <tmp>/tmp.W9xMMxapuu
    usage: sdlc.py new [-h] [--tier {1,2}] [--title TITLE] [--worktree]
                       [--base BASE]
                       slug

    positional arguments:
      slug           kebab-case name, e.g. reopen-drafts

    options:
      -h, --help     show this help message and exit
      --tier {1,2}   1 = intent only (default), 2 = intent + spec + plan
      --title TITLE  H1 for the artifacts (default: the slug, de-hyphenated)
      --worktree     create the change in its own worktree and branch,
                     .claude/worktrees/NNN-slug
      --base BASE    what --worktree branches from (git.base)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/362-revert-only-to-checks

### Call 7

Command:
    S=$(mktemp -d) && W="$PWD" && cd "$S" && git init -q -b main && git commit -q --allow-empty -m init && uv run --quiet --script "$W"/scripts/sdlc.py new --tier 2 reopen-drafts && grep -A9 '^## Requirements' .sdlc/work/*-reopen-drafts/spec.md
Exit: 0
Output:
      created  <tmp>/tmp.RlVhbKjFQX/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)
      created  <tmp>/tmp.RlVhbKjFQX/.sdlc/work/001-reopen-drafts/spec.md  (plugin template)
      created  <tmp>/tmp.RlVhbKjFQX/.sdlc/work/001-reopen-drafts/plan.md  (plugin template)

    ■ 001-reopen-drafts — tier 2, stage: plan
        next: fill in <tmp>/tmp.RlVhbKjFQX/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome, then /sdlc:spec)
    ## Requirements

    <Numbered, each one checkable. "R3. Saving a draft twice keeps one draft, and the test asserting it
    fails if a second row appears" — not "should work correctly". These become the review's checklist
    and the test names. One only a deliberate revert could break (a file moved, a sentence added) names
    a `checks.md` section, never a suite test: the process doc's *Acceptance*.>

    1.
    2.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/362-revert-only-to-checks

### Call 8

Command:
    git diff HEAD --stat
Exit: 0
Output:
     .sdlc/setup.json                        | 2 +-
     plugins/factory/agents/builder.md       | 4 +++-
     plugins/factory/agents/reviewer-test.md | 3 ++-
     plugins/factory/agents/spec-writer.md   | 4 +++-
     skills/spec/SKILL.md                    | 5 +++--
     templates/spec.md                       | 3 ++-
     6 files changed, 14 insertions(+), 7 deletions(-)

