# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 07b8f141-f12f-4d94-b4ab-7ca30083775c
Task: land-review

### Call 1

Command:
    ls .sdlc/work/415-*/ .sdlc/work/415-*/build; git diff --stat 2ec2289c702e9d9311d37c3163b8ea044ccbaa96...HEAD
Exit: 0
Output:
     .../runs/costs.jsonl                               |   7 +
     .../runs/land-step.md                              |   6 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  77 +++++++
     .../runs/machine-waits.jsonl                       |  89 ++++++++
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     docs/REFERENCE.md                                  |   3 +-
     plugins/factory/README.md                          |   5 +-
     plugins/factory/agents/resolver.md                 |   4 +
     plugins/factory/scripts/factory.py                 |  79 ++++---
     plugins/factory/scripts/landing.py                 | 124 +++++++++-
     plugins/factory/skills/land/SKILL.md               |   9 +-
     tests/test_land.py                                 | 108 ++++++++-
     tests/test_modules.py                              |   2 +
     39 files changed, 1460 insertions(+), 49 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/415-landing-follow-ups-ignore-retry-and-behind/.sdlc/work/415-*/ && cat intent.md checks.md build/round-1.gate.md | head -220; cat reviews/round-1/behaviour.md
Exit: 0
Output:
    - **Far-behind change.**
      - `train --begin` calls `_bring_up_behind()` before it stacks anything. That function moves the branch with `fresh_branch()`, which is `cmd_fresh`'s code moved into a shared function.
      - A change whose conflict git can't settle is ejected from the start. If every picked change is left out, `--begin` refuses.
      - The question and the `behind` signal both say what the yes does.
      - Both far-behind tests pass.
    - **Open question.** The change settled it on `train --begin`, after the yes, and the question names the move. That fits the intent's constraint.
    - **Resolver brief.** `resolver.md` has the new deletion rule.

    **`checks.md`** has one check, "The resolver keeps a deletion". It runs `grep -qF` for the sentence `A side that deletes lines is a deletion to keep, never "keep both".` in `resolver.md`. The brief contains that sentence on one line, and th

    **Could not run.** My first read-only `ls` and `cat` call was refused with "the machine's slots stayed short for 301.4s, so the command didn't run". I read those files with the Read tool instead, so nothing was lost.

    ## Evidence

    ```
    $ git diff -- plugins tests/test_modules.py
    $ git diff -- tests/test_land.py | grep -E '^\+def test_'
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "far_behind or base_ignores or retried_fix or brought_up"
    $ grep -n "def _say_fixed" -A40 plugins/factory/scripts/landing.py
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/415-landing-follow-ups-ignore-retry-and-behind && uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "far_behind or base_ignores or retried_fix or brought_up"
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 265 deselected in 10.95s

### Call 4

Command:
    tr -s '[:space:]' ' ' < plugins/factory/agents/resolver.md | grep -c 'A side that deletes lines is a deletion to keep, never "keep both".'
Exit: 0
Output:
    1

