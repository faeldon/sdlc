# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 32b92815-6779-456b-aa9d-0a0b82685a4e
Task: review

### Call 1

Command:
    cd .sdlc/work/460-hold-only-on-depends-on && ls -R . | head -50 && cat intent.md && cat checks.md 2>/dev/null; git log --oneline -5; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
    ## The hold rule where it is read

    R10: `waits_on()`'s docstring, the build skill and the factory README state that only a
    `depends_on:` wait holds, and that a new overlap stops nothing. Only a deliberate revert of those
    words could fail it.

    ```sh
    grep -qF 'true for `depends_on` alone' plugins/factory/scripts/holding.py && grep -qF 'only for a `depends_on:` wait' plugins/factory/skills/build/SKILL.md && grep -qF 'only for a `depends_on:` wait' plugins/factory/README.md && grep -qF 'a
    ```
    bd9fe1fe File 2026-12-19-18
    b587fb9b File 2026-12-19-17
    7ab5f3ff Close 456-answers-built-before-landing
    6b74a86a Answers are built before landing, and the landing never edits code
    d09130b2 File 2026-12-19-16
     plugins/factory/README.md             |  19 ++--
     plugins/factory/scripts/holding.py    | 100 +++++++++++------
     plugins/factory/skills/build/SKILL.md |  28 +++--
     tests/test_holding.py                 | 195 +++++++++++++++++++++++++---------
     4 files changed, 240 insertions(+), 102 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/460-hold-only-on-depends-on && cat .sdlc/work/460-hold-only-on-depends-on/spec.md | head -120; cat .sdlc/work/460-hold-only-on-depends-on/build/round-1.gate.md | head -30
Exit: 0
Output:
    Seconds: 274.5
    Waited: 10.0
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

### Call 3

Command:
    uv run --group dev pytest tests/test_holding.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 86%]
    ...........                                                              [100%]
    83 passed in 14.11s

### Call 4

Command:
    grep -n 'depends_on. alone\|only for a .depends_on:. wait\|a new overlap stops nothing' plugins/factory/scripts/holding.py plugins/factory/skills/build/SKILL.md plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/scripts/holding.py:547:    The rule (460 R1, after 302 R6): a wait's `hold` is true for `depends_on` alone, or for a
    plugins/factory/skills/build/SKILL.md:207:also has `hold`, the script's rule from `waits_on()`'s docstring: true for `depends_on` alone,
    plugins/factory/skills/build/SKILL.md:218:only for a `depends_on:` wait (or a path git couldn't read), and then its `question` and
    plugins/factory/skills/build/SKILL.md:228:`depends_on:` wait (a new overlap stops nothing: it is shown in the preview as the run starts),
    plugins/factory/skills/build/SKILL.md:580:only for a `depends_on:` wait (or a path git couldn't read), its first answer is
    plugins/factory/README.md:52:only for a `depends_on:` wait (or a path git couldn't read; the rule is `waits_on()`'s docstring).
    plugins/factory/README.md:72:as the run starts: a new overlap stops nothing); `start` spends the yes before that
    plugins/factory/README.md:972:                                absorbs, the same code included (a new overlap stops nothing:

