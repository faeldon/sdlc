# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b75e312c-5a5a-4c29-ba43-ea5393b0c85a
Task: review

### Call 1

Command:
    cd .sdlc/work/492-builder-proves-tests-and-docs && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120 && cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 244.6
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

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/492-builder-proves-tests-and-docs && cat .sdlc/work/492-builder-proves-tests-and-docs/checks.md; git status --short; git diff HEAD --stat; git log --oneline -3
Exit: 0
Output:
    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '**The lists your docs restate.**' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'cite the search in `## Evidence`'
    ```

    ## The factory README names both steps

    Only a revert of the README's line could fail it.

    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**Proved before it is handed back.**'
    ```
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
    ?? .sdlc/work/492-builder-proves-tests-and-docs/
     plugins/factory/README.md         |  6 ++++++
     plugins/factory/agents/builder.md | 36 ++++++++++++++++++++++++++++--------
     2 files changed, 34 insertions(+), 8 deletions(-)
    7af3030c File 2026-12-20-31
    28d25bd9 Close 487-put-back-changes-and-quiet-notices
    f6b6bed0 A put-back change names its landing, notices are said once where they hold, and the train's git bound is remeasured

### Call 3

Command:
    git diff HEAD -- plugins/
Exit: 0
Output:
    -to `build/round-N.gate.md`, which the script writes after your report. In a rework round, one line
    -per `- KEPT:` change saying what you did about it. Then every `- DECISION:` line you raised this
    -time. The skill writes the report to `.sdlc/work/NNN-slug/build/round-N.md`, where the decisions are
    -collected.
    +**The lists your docs restate.** Before the report, for each count, list or enumeration the diff
    +adds to or changes (commands, keys, roles, steps, files), search the repo's docs for each place
    +that restates it (`git grep -n`), bring each one in line, and cite the search in `## Evidence`.
    +The docs are the ones your prompt names, `README.md` and `docs/`, and the docstrings of the
    +modules the diff touches. A search that should find nothing left is cited negated:
    +`! git grep -n "<old count>" -- docs`.
    +
    +A short report: the slices built, the tests added and what they prove, with each requirement's
    +broken run (*Prove it can fail*), the named tests you ran and their counts, what changed in
    +`plan.md`, and anything left in `notes.md`. Leave the gate's result to `build/round-N.gate.md`,
    +which the script writes after your report. In a rework round, one line per `- KEPT:` change saying
    +what you did about it. Then every `- DECISION:` line you raised this time. The skill writes the
    +report to `.sdlc/work/NNN-slug/build/round-N.md`, where the decisions are collected.

     Every answer a round builds gets one line, `- BUILT: D<n>: <what you built>`: an answer the
     person gave that changed a call (yours or another role's), a default a reviewer or the approver

### Call 4

Command:
    grep -n -i "step [0-9]\|steps 1\|step 3" plugins/factory/agents/builder.md; git grep -n -i "builder.md.*step [0-9]\|Refactor\*\*" -- plugins docs tests | head
Exit: 0
Output:
    60:   on the behaviour, so step 1 proves only that the test came first. For each numbered requirement
    plugins/factory/agents/builder.md:70:4. **Refactor**, with the tests green, then run the slice's own tests by name, not the whole

