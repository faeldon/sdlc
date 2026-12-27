# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 86c628e1-68ac-4604-a706-69c3b56c1a96
Task: review

### Call 1

Command:
    cd .sdlc/work/632-landing-runs-once-on-the-yes && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat checks.md; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'shown `to run after your yes` and run after it through `factory.py cases`' \
      && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'leaves its change out of the train, the rest landing' \
      && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'then the acceptance checks `--begin` names as still to run on the tree that will be committed' \
      && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "a far-behind change's, whose bring-up moved it" \
      && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'noted after the yes leaves its change out of the train'
    ```
    # Decisions

    - [ ] D1 (builder round 1, default): Only a result under cases that are due leaves a change out (R6, R7). A stale note on a change whose diff no longer reaches a case is ignored. Going ahead with this unless told otherwise.
      - OPTION: only when due — matches "under its cases"; costs one preflight at `--begin`, and only when an unseen result exists
      - OPTION: any note result — simpler; but a stale failure the question can never show leaves the change out every time, so it never lands
      - WHY: the second option would leave that change stuck for good, since no question could ever show the result
      - REASON: spec
    - [ ] D2 (builder round 1, default): When `--begin` refuses because every change is left out, a cases refusal reads `<NNN-slug>: <reason>: <way on>`, while a bring-up refusal keeps its old words. Going ahead with this unless told otherwise.
      - OPTION: name only the new ones — R6 asks for each to be named with its way on; the existing refusal text is untouched
      - OPTION: name all — reads alike; changes a refusal this change wasn't asked to change
      - WHY: the spec covers only changes left out over their cases
      - REASON: spec

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/632-landing-runs-once-on-the-yes; grep -nE "^(GATE|## Attempt|Verdict|Scope|Command)" .sdlc/work/632-*/build/round-1.gate.md; git status --short | head -20; 
    tr -s '[:space:]' ' ' < AGENTS.md | grep -cF '**Writes before a WAIT.** Ten, each'
    tr -s '[:space:]' ' ' < AGENTS.md | grep -cF "the factory's \`cases\` (\`cmd_cases()\`)"
    tr -s '[:space:]' ' ' < AGENTS.md | grep -cF 'outside the ten above'
    tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -cF 'A write before a WAIT, by a named exception: it writes that `Skill evals:` line'
    tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -cF "It runs after \`land\`'s yes"
    for s in 'shown `to run after your yes` and run after it through `factory.py cases`' 'leaves its change out of the train, the rest landing' 'then the acceptance checks `--begin` names as still to run on the tree that will be committed' "a far-behind change's, whose bring-up moved it"; do tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF "$s"; done
    tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -cF 'noted after the yes leaves its change out of the train'
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/cases.md
     M tests/test_land.py
     M tests/test_skills.py
     M tests/test_stage_lifecycle.py
     M tests/test_train.py
    ?? .sdlc/work/632-landing-runs-once-on-the-yes/
    1
    0
    1
    0
    1
    1
    1
    1
    1
    1

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/632-landing-runs-once-on-the-yes; uv run --group dev pytest -q -n 2 tests/test_train.py tests/test_land.py -k "unseen or begin or cases or accept" 2>&1 | tail -8; uv run --group dev pytest -q tests/test_skills.py -k "land" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ............................................................             [100%]
    60 passed in 21.72s
    .............................                                            [100%]
    29 passed, 652 deselected in 0.13s

