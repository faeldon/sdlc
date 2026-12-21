# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 89649681-8007-46aa-a650-e9c346723ecc
Task: review

### Call 1

Command:
    cd .sdlc/work/512-product-doc-horizon && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat build/round-1.gate.md | head -30; cat checks.md
Exit: 75
Output:
    512-product-doc-horizon: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/512-product-doc-horizon && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat build/round-1.gate.md | head -30; cat checks.md
Exit: 0
Output:
    ```sh
    awk '/^## The product doc/{f=1;next} /^## /{f=0} f' docs/REFERENCE.md | grep -qF '**Horizon**' && grep -E '^- \*\*`product doc`\*\*' docs/FEATURES.md | grep -qF 'Horizon'
    ```

    ## This repo's product doc holds the autopilot levels in its Horizon

    The repo's own first horizon idea, from the retired entry `2026-11-21-33`.

    ```sh
    awk '/^## Horizon/{f=1} f' .sdlc/PRODUCT.md | tr -s '[:space:]' ' ' | grep -qF 'Autopilot levels 2 to 4'
    ```

    ## No script reads the Horizon

    A parser would have to be written on purpose.

    ```sh
    ! git grep -n 'Horizon' -- scripts plugins/factory/scripts
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/512-product-doc-horizon && uv run --quiet --script scripts/sdlc.py drift; echo; for t in "defaults/PRODUCT.md" ; do grep -n '^## ' $t; done; awk '/^## Horizon/{f=1} f' defaults/PRODUCT.md; grep -n 'Horizon' skills/retro/SKILL.md skills/setup/drafts.md docs/REFERENCE.md docs/FEATURES.md .sdlc/PRODUCT.md
Exit: 0
Output:
    26:## Problem
    31:## Outcomes
    37:## Bets
    42:## Horizon
    ## Horizon

    <What you see coming but won't build soon: a concept, or a stage of a roadmap, each a short
    paragraph of its own, with no ids, priorities or themes. Nothing in the plugin counts them, so
    none reads as work owed. A retrospective may propose the first buildable piece of one, as a seed
    or a milestone, once the evidence or its goals make it due; a seed filed with `/sdlc:idea` does
    the same between retrospectives.>
    skills/retro/SKILL.md:250:  and how each is measured, and the bets, and the Horizon: the long-term ideas the person sees
    skills/retro/SKILL.md:418:   product pass proposed included. A Horizon idea in the product doc that the evidence or a new
    skills/retro/SKILL.md:477:left exactly as it is. A change to its users, problem, measures, bets or Horizon is the
    skills/retro/SKILL.md:584:- Editing the product doc's users, problem, measures, bets or Horizon: only its outcome lines.
    skills/setup/drafts.md:189:  - **Horizon:** no question and no draft: the long-term ideas are the person's own, and the
    docs/REFERENCE.md:1583:its **Horizon**, and its **outcomes**, each with how it is measured:
    docs/REFERENCE.md:1596:The **Horizon**, after the bets, holds what you see coming but won't build soon: a concept, or a
    docs/FEATURES.md:192:- **`product doc`**: the product's outcomes and the evidence the retro scores them by, and its Horizon of long-term ideas, which nothing counts. Specified: `defaults/PRODUCT.md`. Depends on: `outcome`.
    .sdlc/PRODUCT.md:50:## Horizon

### Call 4

Command:
    tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -cF 'never the idea whole'; awk '/^## Horizon/{f=1} f' .sdlc/PRODUCT.md | tr -s '[:space:]' ' ' | grep -cF 'Autopilot levels 2 to 4'; git grep -n 'Horizon' -- scripts plugins/factory/scripts; echo "rc=$?"
Exit: 0
Output:
    1
    1
    rc=1

