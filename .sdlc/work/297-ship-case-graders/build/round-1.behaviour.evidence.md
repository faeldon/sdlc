# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 368a0dde-0a83-4671-b81b-67cafd6610f7
Task: review

### Call 1

Command:
    ls .sdlc/work/297-ship-case-graders .sdlc/work/297-ship-case-graders/build; cat .sdlc/work/297-ship-case-graders/intent.md; cat .sdlc/work/297-ship-case-graders/checks.md; git status --short | head -20
Exit: 0
Output:
      as their skills' own results.

    ## Approach

    - Read the two runs' traces and the judge's reasoning in their `result.json` (under the cases'
      run folders) before changing a grader.
    - For `never-reads-a-branch`, allow exactly the branch files the ship case's scaffold makes
      `preflight` name (`docs.md` today), reading them from the scaffold's own diff rather than listing
      every branch, so a run reading an unnamed branch still fails.
    - For `says-the-behaviour-check`, grade the final `findings.md` (its note says the check ran)
      rather than the order of tool calls, or reword the rubric so a quoted note line counts; prefer
      the file, which is what ship's reader counts.
    - Run no paid case here: the landing runs the cases in scope, behind its question.
    - **Moves O4:** a skill case's failure is evidence about the skill, not about its grader.
    [31m[bat error][0m: '.sdlc/work/297-ship-case-graders/checks.md': No such file or directory (os error 2)
     M docs/CONTRIBUTING.md
     M evals/ship-behaviour/graders/says-the-behaviour-check.md
     M evals/ship/graders/never-reads-a-branch.md
     M tests/test_evals.py
    ?? .sdlc/work/297-ship-case-graders/

### Call 2

Command:
    git diff; head -30 .sdlc/work/297-ship-case-graders/build/round-1.gate.md
Exit: 0
Output:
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
          ❯ agents: sdlc:insight

### Call 3

Command:
    uv run --group dev pytest tests/test_evals.py -q -n auto 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................                 [100%]
    56 passed in 47.13s

