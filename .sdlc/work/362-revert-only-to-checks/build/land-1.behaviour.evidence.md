# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7d444d31-c0fa-4547-a4a5-6221f1293f8e
Task: land-review

### Call 1

Command:
    git log --oneline d8a1a3f3046018c6f24efe3c0684790ad79f06e8..HEAD && git diff --stat d8a1a3f3046018c6f24efe3c0684790ad79f06e8...HEAD && git status --short && ls .sdlc/work/362-revert-only-to-checks .sdlc/work/362-revert-only-to-checks/build .sdlc/work/362-revert-only-to-checks/reviews/* ; echo $SDLC_CPUS
Exit: 0
Output:
    notes.md
    plan.md
    reviews
    runs

    .sdlc/work/362-revert-only-to-checks/build:
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/362-revert-only-to-checks/reviews/land-1:

    .sdlc/work/362-revert-only-to-checks/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    1

### Call 2

Command:
    git diff d8a1a3f3046018c6f24efe3c0684790ad79f06e8...HEAD -- .sdlc/setup.json plugins skills templates; cat .sdlc/work/362-revert-only-to-checks/intent.md .sdlc/work/362-revert-only-to-checks/checks.md .sdlc/work/362-revert-only-to-checks/plan.md
Exit: 0
Output:
    - `plugins/factory/agents/reviewer-test.md`: *How each test could fail* says the CHANGE stands even
      when the spec's requirement names the suite test.
    - `plugins/factory/agents/builder.md`: the `checks.md` paragraph says a spec naming a suite test for
      such a requirement gets the `checks.md` section instead, said in the report.
    - `.sdlc/setup.json`: `sdlc.py record`, since it hashes `templates/spec.md`.

    ## Work order

    One slice: prose only, no code path. Each edit points at the process doc's *Acceptance* rather than
    restating where the line is.

    ## Tests

    Every outcome is a sentence only a deliberate revert could remove, so each is a `checks.md`
    section, not a suite test (the rule this change writes down). The gate's own `drift` check proves
    `setup.json` matches the template.

    ## Rollback

    `git revert` undoes it all; nothing is written outside the repo.

### Call 3

Command:
    cat .sdlc/work/362-revert-only-to-checks/decision.md .sdlc/work/362-revert-only-to-checks/build/round-1.gate.md .sdlc/work/362-revert-only-to-checks/build/land-accept.md; ls .sdlc/work/362-revert-only-to-checks/spec.md .sdlc/work/362-revert-only-to-checks/decisions.md
Exit: 1
Output:
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: bf17c30057ca8914
    By: train

    - The spec-writer sends a revert-only requirement to checks.md: exit 0, passed
        (no output)
    - The spec template asks the same: exit 0, passed
        (no output)
    - The spec skill asks the same: exit 0, passed
        (no output)
    - reviewer-test asks for checks.md even when the spec names the test: exit 0, passed
        (no output)
    - The builder writes checks.md over a spec's suite test, and says so: exit 0, passed
        (no output)
    ls: .sdlc/work/362-revert-only-to-checks/decisions.md: No such file or directory
    ls: .sdlc/work/362-revert-only-to-checks/spec.md: No such file or directory

### Call 4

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

### Call 5

Command:
    grep -n -A14 '^## Acceptance' guide/process.md; grep -n -A8 'Acceptance' .sdlc/SDLC.md; uv run --quiet --script scripts/sdlc.py new --help
Exit: 0
Output:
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

### Call 6

Command:
    grep -rn -i 'acceptance' guide/process.md defaults/SDLC.md .sdlc/SDLC.md
Exit: 0
Output:
    guide/process.md:290:- **Acceptance:** only a deliberate revert breaks it: a file moved, a key renamed, a section

### Call 7

Command:
    S=$(mktemp -d) && W=<path-to-clone>/.claude/worktrees/362-revert-only-to-checks && git -C "$S" init -q -b main && git -C "$S" -c user.name=t -c user.email=t@example.com commit -q --allow-empty -m init && cd "$S" && uv run --quiet --script "$W/scripts/sdlc.py" new reopen-drafts --tier 2 && cat "$S"/.sdlc/work/*/spec.md; echo "$S"
Exit: 0
Output:
    <How it works. The pieces and how they connect, the data each one owns, what happens on the edge
    cases the requirements name. Name the existing code you're reusing rather than re-deriving it.>

    ## Contracts touched

    <For each invariant in the repo's policy doc this comes near: what it says, and how this design
    stays inside it. If it needs to *change* one, say so here loudly — that's a policy edit and its own
    decision, not a side effect.>

    ## Alternatives rejected

    <Say what you didn't do and why. This is the section that pays for itself six months later, when
    someone proposes the thing you already thought through.>

    ## Verification

    <The commands to run and what healthy output looks like. This is what Stage 4 executes and what
    plan.md's Tests section implements.>
    <tmp>/tmp.2aow3yivp6
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/362-revert-only-to-checks

### Call 8

Command:
    uv run --group dev pytest tests/test_defaults.py -q -p no:cacheprovider
Exit: 0
Output:
    ........................................................................ [ 55%]
    .........................................................                [100%]
    129 passed in 41.84s

### Call 9

Command:
    uv run --group dev pytest tests/test_skills.py -q -p no:cacheprovider
Exit: 0
Output:
    ........................................................................ [ 13%]
    ........................................................................ [ 27%]
    ........................................................................ [ 41%]
    ........................................................................ [ 55%]
    ........................................................................ [ 69%]
    ........................................................................ [ 83%]
    ........................................................................ [ 96%]
    ................                                                         [100%]
    520 passed in 2.75s

