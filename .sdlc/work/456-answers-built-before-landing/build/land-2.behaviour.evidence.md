# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 02fa9951-684c-4c65-9b84-dedd4cdbb43d
Task: land-review

### Call 1

Command:
    ls .sdlc/work/456-answers-built-before-landing && git diff --stat d09130b23188ace503525882e594c728fa95ced6...HEAD | tail -30
Exit: 0
Output:
     tests/prompts/patch-mend-verdict.txt               |    1 +
     tests/prompts/patch-review.txt                     |    1 +
     tests/prompts/patch.txt                            |    7 +
     tests/test_autopilot.py                            |  102 +-
     tests/test_board.py                                |  119 +-
     tests/test_factory_agent.py                        |   18 +-
     tests/test_factory_decisions.py                    |  214 +-
     tests/test_factory_docs.py                         |    4 +-
     tests/test_factory_edits.py                        |    2 +-
     tests/test_factory_loop.py                         |    6 +-
     tests/test_indicators.py                           |    2 +-
     tests/test_land.py                                 |  711 +-
     tests/test_modules.py                              |   67 +-
     tests/test_patch_round.py                          |  526 ++
     tests/test_prompts.py                              |   56 +-
     tests/test_retro.py                                |   13 +
     tests/test_skills.py                               |   65 +-
     tests/test_train.py                                |  696 +-
     tests/train_driver.py                              |   16 +-
     127 files changed, 18320 insertions(+), 1929 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/456-answers-built-before-landing/.sdlc/work/456-answers-built-before-landing && cat checks.md; ls build reviews | tail -30; grep -n -i -A30 '^## Verification' spec.md | head -60; ls build/*.gate.md | tail -2
Exit: 0
Output:
    reviews:
    land-1
    land-2
    round-1
    round-2
    round-3
    259:## Verification
    260-
    261-- `./check.sh` ends with ruff, the formatter, pytest and `claude plugin validate --strict` all passing. pytest reports the new `tests/test_patch_round.py` tests passing and zero collected-nothing files.
    262-- `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_modules.py tests/test_board.py tests/test_land.py tests/test_train.py tests/test_patch_round.py tests/test_autopilot.py tests/test_prompts.py tests/test_skills.p
    263-- Each `checks.md` section's `sh` block exits 0 when run from the change's worktree. `factory.py precheck` passes them, since each command is a `grep` or the script's own refusal.
    264-- For the person, outside the factory's checks:
    265-  - start a patch round on a READY in a scratch host with `/sdlc-factory:build NNN`, and look at the question and preview;
    266-  - on `sdlc.py board`, check that a change with a changed answer sits under Needs you with the `Answers not built · build it first` row and its hover. This is a rendered page.
    267-  - Neither is a requirement's check.
    268-- The skills' cases (`sdlc.py run-cases`) for the build, decide and land skills are a paid run and the person's. If they are in scope, run them before the landing.
    269-
    build/round-2.gate.md
    build/round-3.gate.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/456-answers-built-before-landing && cat .sdlc/work/456-answers-built-before-landing/build/land-2.gate.md | head -20; uv run --group dev pytest -q tests/test_patch_round.py -n "${SDLC_CPUS:-2}" --dist worksteal 2>&1 | tail -5
Exit: 0
Output:
    Command: ./check.sh
    Build: b95a55cc40c4774b
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 431.7
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 7.45s

### Call 4

Command:
    ls plugins/factory/prompts/land-fix.md; grep -rn -e '"--fix"' -e '"land-fix"' -e 'def cmd_land_fix' -e 'LANDING_FIXED' -e 'FIX_DOCS' -e 'CARRIED_SAID' plugins/factory/scripts scripts plugins/factory/skills | head; grep -c 'c.unbuilt_row' scripts/board.html; grep -c 'unbuilt_hover' scripts/board.html; grep -c 'steps a patch round' AGENTS.md; grep -c '^## A patch round' plugins/factory/skills/build/SKILL.md; grep -c 'for a READY and an ESCALATE alike' plugins/factory/skills/decide/SKILL.md; grep -c '^### The patch round' plugins/factory/README.md; grep -c 'whose patch round builds them on its branch' docs/REFERENCE.md; grep -c 'it never asks for' plugins/factory/skills/land/SKILL.md; grep -c 'whose patch round' plugins/factory/skills/land/SKILL.md; grep -c 'never edits code.\*\* A change ejected' plugins/factory/README.md; grep -c 'Every answer a round builds gets one line' plugins/factory/agents/builder.md; grep -c 'patch-verdicts <NNN> --record' plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    ls: plugins/factory/prompts/land-fix.md: No such file or directory
    2
    1
    1
    1
    1
    1
    1
    1
    4
    1
    1
    1

