# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1b4018bc-a2d8-4ad2-b5ea-bfee5481f36b
Task: review

### Call 1

Command:
    cd .sdlc/work/456-answers-built-before-landing && ls && cat intent.md && cat spec.md 2>/dev/null | head -80; cat build/round-1.gate.md | head -20; cat checks.md
Exit: 0
Output:
    ```sh
    test ! -e plugins/factory/prompts/land-fix.md && cat plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py scripts/factory_records.py scripts/board.py plugins/factory/skills/land/SKILL.md
    ```

    ## AGENTS.md names the patch round

    R23: the map's autopilot sentence says autopilot never opens or steps a patch round; only a revert would drop the clause.

    ```sh
    grep -qF 'steps a patch round (`NO_PATCH_AUTOPILOT`)' AGENTS.md
    ```

    ## The skills and docs name the patch round

    R24: the build skill runs the round, the land skill asks for no code and sends a kept change back to it, decide's `rebuild` names it for a READY too, and the factory README and REFERENCE.md say so; each line only a revert would remove.

    ```sh
    grep -q '^## A patch round' plugins/factory/skills/build/SKILL.md && grep -q 'factory.py patch-verdicts <NNN> --record' plugins/factory/skills/build/SKILL.md && grep -q 'it never asks for' plugins/factory/skills/land/SKILL.md && grep -q 'wh
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/456-answers-built-before-landing && SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_patch_round.py tests/test_board.py -k "unbuilt or patch" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 7.28s

### Call 3

Command:
    ls plugins/factory/prompts | head -30; grep -n "^## A patch\|^### The patch" plugins/factory/skills/build/SKILL.md plugins/factory/README.md; grep -n "unbuilt_row" scripts/board.html scripts/board.py | head -5; grep -n "NO_PATCH_AUTOPILOT" AGENTS.md | head -2
Exit: 0
Output:
    land-arbitrate.md
    land-checks.md
    land-review.md
    mend.md
    patch-review.md
    patch.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md
    plugins/factory/skills/build/SKILL.md:456:## A patch round — what a built change doesn't follow yet
    plugins/factory/README.md:695:### The patch round
    scripts/board.html:782:  if (c.unbuilt_row) {
    scripts/board.html:785:    row.textContent = c.unbuilt_row;
    scripts/board.py:597:    entry.update(unbuilt_row(entry))
    scripts/board.py:607:def unbuilt_row(entry: dict) -> dict:
    scripts/board.py:608:    """`unbuilt_row`, the row's text, and `unbuilt_hover`, `D<n> (<source>): <question>` for each
    455:steps a patch round (`NO_PATCH_AUTOPILOT`), marks a change urgent in the gate queue

## Run 2

Session: 800db046-c2eb-4fca-9ab9-32d676f7ae9b
Task: mend
Replaced: 9a4356d678cbc696

### Call 1

Command:
    cat .sdlc/work/456-answers-built-before-landing/intent.md | head -60; ls .sdlc/work/456-answers-built-before-landing .sdlc/work/456-answers-built-before-landing/reviews/round-1 2>/dev/null
Exit: 0
Output:
      budget weighs, so a landing with one never approves itself.
    - The builder writes `- BUILT: D<n>` for every answer a round builds, not only for other roles'
    .sdlc/work/456-answers-built-before-landing:
    build
    checks.md
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/456-answers-built-before-landing/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    ui.md
    ux.md

### Call 2

Command:
    cat .sdlc/work/456-answers-built-before-landing/reviews/round-1/behaviour.md; ls .sdlc/work/456-answers-built-before-landing/build
Exit: 0
Output:
    ## Notes
    - **Gate:** the round's record, `build/round-1.gate.md`, is `GATE: PASS` (`./check.sh --round`, exit 0). I did not rerun it.
    - **End-to-end path:** I ran the new `tests/test_patch_round.py` and the unbuilt/patch cases in `tests/test_board.py`. All 15 pass. Together they cover the spec's start offer for a patch round, the board's `needs-you` card and the "Answers
    - **`## The board shows the row`:** expected to pass. `scripts/board.html` has `c.unbuilt_row` at line 782 and renders it with `textContent`. `scripts/board.py` has `unbuilt_row()` and sets `unbuilt_hover`.
    - **`## The builder is told to write BUILT for every answer`:** expected to pass, though I did not confirm the exact strings. It depends on the exact phrases in `builder.md`, `decided.md` and `patch.md`. `patch.md` and `decided.md` exist.
    - **`## The landing's fix path is gone`:** expected to pass. The gate is green, and `prompts/land-fix.md` is absent from the prompts listing. I did not check for leftover names in the scripts.
    - **`## AGENTS.md names the patch round`:** expected to pass. The clause "steps a patch round (`NO_PATCH_AUTOPILOT`)" is at line 455.
    - **`## The skills and docs name the patch round`:** expected to pass in part, with the rest unchecked. The build skill has `## A patch round` and the README has `### The patch round`. I didn't confirm the land and decide skills' phrases or

    ## Evidence
    ```
    $ SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_patch_round.py tests/test_board.py -k "unbuilt or patch" 2>&1 | tail -15
    $ ls plugins/factory/prompts | head -30; grep -n "^## A patch\|^### The patch" plugins/factory/skills/build/SKILL.md plugins/factory/README.md; grep -n "unbuilt_row" scripts/board.html scripts/board.py | head -5; grep -n "NO_PATCH_AUTOPILOT
    ```
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 3

Command:
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_patch_round.py tests/test_board.py -k "unbuilt or patch"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 43.44s

### Call 4

Command:
    ls plugins/factory/prompts
Exit: 0
Output:
    approve.md
    arbitrate.md
    autopilot.md
    build.md
    common.md
    decided.md
    fix.md
    land-arbitrate.md
    land-checks.md
    land-review.md
    mend.md
    patch-review.md
    patch.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md

### Call 5

Command:
    grep -n "^## A patch\|^### The patch" plugins/factory/skills/build/SKILL.md plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:456:## A patch round — what a built change doesn't follow yet
    plugins/factory/README.md:695:### The patch round

### Call 6

Command:
    grep -n "unbuilt_row" scripts/board.html scripts/board.py
Exit: 0
Output:
    scripts/board.html:782:  if (c.unbuilt_row) {
    scripts/board.html:785:    row.textContent = c.unbuilt_row;
    scripts/board.py:597:    entry.update(unbuilt_row(entry))
    scripts/board.py:607:def unbuilt_row(entry: dict) -> dict:
    scripts/board.py:608:    """`unbuilt_row`, the row's text, and `unbuilt_hover`, `D<n> (<source>): <question>` for each
    scripts/board.py:612:        "unbuilt_row": UNBUILT_ROW if found else None,

### Call 7

Command:
    grep -n "NO_PATCH_AUTOPILOT" AGENTS.md
Exit: 0
Output:
    455:steps a patch round (`NO_PATCH_AUTOPILOT`), marks a change urgent in the gate queue

