# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 118618ff-558f-420f-813c-8cb43bc018de
Task: review

### Call 1

Command:
    cd .sdlc/work/465-escalate-carries-only-choices && ls . build 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
     plugins/factory/scripts/landing.py     | 173 +++++++++++++++++---
     plugins/factory/scripts/run_state.py   |  27 +++-
     plugins/factory/skills/decide/SKILL.md |  45 ++++--
     plugins/factory/skills/land/SKILL.md   |  17 +-
     scripts/board.py                       |  13 +-
     scripts/factory_records.py             | 212 +++++++++++++++++++-----
     scripts/retro.py                       |  17 +-
     scripts/sdlc.py                        |  22 ++-
     tests/prompts/mend-reason.txt          |   2 +-
     tests/test_autopilot.py                |  69 +++++++-
     tests/test_board.py                    |  95 +++++++++--
     tests/test_factory_decisions.py        | 287 ++++++++++++++++++++++++++++++---
     tests/test_factory_loop.py             |  13 +-
     tests/test_land.py                     | 198 ++++++++++++++++++++++-
     tests/test_modules.py                  |  73 ++++++++-
     tests/test_prompts.py                  |   8 +
     tests/test_retro.py                    |  60 ++++++-
     tests/test_sdlc.py                     |   8 +-
     tests/test_skills.py                   |  19 ++-
     25 files changed, 1501 insertions(+), 258 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/465-escalate-carries-only-choices && head -20 .sdlc/work/465-escalate-carries-only-choices/build/round-1.gate.md; uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_land.py tests/test_board.py tests/test_modules.py -k "shown or risk or reconsider or look or person_step or unbuilt" 2>&1 | tail -8
Exit: 0
Output:
    Scope: round
    Build: 818336035de73b7d
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 391.3
    Waited: 25.2
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
    bringing up nodes...
    bringing up nodes...

    ...........................................s......s.s.....sss..s........ [ 84%]
    .............                                                            [100%]
    78 passed, 7 skipped in 8.49s

### Call 3

Command:
    grep -c "SHOWN" plugins/factory/agents/approver.md; grep -n "checked something\|decided: seen" plugins/factory/skills/decide/SKILL.md; grep -n "a look as seen" plugins/factory/README.md; grep -c "Looks filed" plugins/factory/skills/land/SKILL.md docs/REFERENCE.md; grep -c "accept as built" plugins/factory/skills/decide/SKILL.md plugins/factory/README.md
Exit: 75
Output:
    465-escalate-carries-only-choices: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 4

Command:
    for p in 'Information is no reason to escalate' 'An open finding of any severity is never a SHOWN line' 'That section asks for a restart' 'What escalates still escalates'; do tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -cF "$p"; done; for p in 'Its answers are its two options, `restart`' 'and its `risk`' '`fix it` records `fix: <words>`'; do tr -s '[:space:]' ' ' < plugins/factory/skills/decide/SKILL.md | grep -cF "$p"; done; for p in '`decide D<n>` for each `look` the approver escalated for' '`restart it: /sdlc-factory:build NNN`' '`accepted` (`accepted as built`), `filed` (`file as …`), `fixed` (`fix: …`)'; do tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF "$p"; done; for p in 'with three choices: `accept as built`, `file it`' 'autopilot never answers one' "no call of autopilot's carries it any more"; do tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF "$p"; done; tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -cF '`Shown at landing:`, the approver'
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1
    1
    1
    1
    1
    1
    1
    1

### Call 5

Command:
    grep -n "checked something\|decided: seen" plugins/factory/skills/decide/SKILL.md; grep -n "a look as seen" plugins/factory/README.md; echo done
Exit: 0
Output:
    done

