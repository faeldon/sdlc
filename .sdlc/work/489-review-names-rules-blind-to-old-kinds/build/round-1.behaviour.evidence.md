# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fb6469d2-4eda-412a-af67-61cbc0930570
Task: review

### Call 1

Command:
    cd .sdlc/work/489-review-names-rules-blind-to-old-kinds && ls && cat intent.md && cat checks.md 2>/dev/null; ls build; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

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
    7af3030c File 2026-12-20-31
    28d25bd9 Close 487-put-back-changes-and-quiet-notices
    f6b6bed0 A put-back change names its landing, notices are said once where they hold, and the train's git bound is remeasured

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/489-review-names-rules-blind-to-old-kinds && git status --short | head; git diff HEAD -- .sdlc/REVIEW.md; awk '/^## Pass 1/{p=1} /^## Pass 2/{p=0} p' .sdlc/REVIEW.md | tail -15
Exit: 0
Output:
    +  exist: a `Before the slow gate:` line, a patch round done before the first landing, an added
    +  requirement's number, a command in another position. Name every kind the reader can meet, and
    +  test the rule on each.

     ## Pass 2 — Contract

      tree whole (everything uncommitted, untracked files included; the register as the main checkout
      holds it), and takes what another session or a tool left there: an untracked lock file, another
      session's half-filed seed. Stage only what the change or the step itself wrote, and refuse
      naming the rest.
    - **Two versions of the plugin's code in one run.** A long-lived process (autopilot's loop, a
      landing run from the base branch) keeps one version in memory while the steps it starts load
      another from disk: a change's own `sdlc.py` called by the base branch's `landing.py`, or a
      landed edit to `factory.py` run by the next step of the loop that landed it. Look for each
      process that outlives a landing, and what it calls by path afterwards.
    - **A new rule blind to a kind already there.** A reading over the decision ledger, a run's records
      or a change's stages that handles the kinds its change added and not the ones that already
      exist: a `Before the slow gate:` line, a patch round done before the first landing, an added
      requirement's number, a command in another position. Name every kind the reader can meet, and
      test the rule on each.

### Call 3

Command:
    uv run --group dev pytest tests/test_defaults.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 55%]
    .........................................................                [100%]
    129 passed in 0.89s

