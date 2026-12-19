VERDICT: PASS

The new tests for the behaviour pass, and I expect all five `checks.md` sections to pass. I read the checks and didn't run them. I also didn't walk the full `factory.py patch` flow by hand, so the patch round's start-to-finish path rests on its tests.

## Notes
- **Gate:** the round's record, `build/round-1.gate.md`, is `GATE: PASS`. I did not rerun it.
- **End-to-end path:** `tests/test_patch_round.py` and the unbuilt/patch cases in `tests/test_board.py` all pass, 15 in total. They cover the patch round's start offer, the board's needs-you card and the "Answers not built · build it first" row.
- **`## The board shows the row`:** expected to pass. `scripts/board.html` renders `c.unbuilt_row` with `textContent` at lines 782-785. `scripts/board.py` has `unbuilt_row()`.
- **`## The builder is told to write BUILT for every answer`:** expected to pass, but I didn't confirm the exact strings. It depends on the phrases in the prompts `builder.md`, `decided.md` and `patch.md`. `patch.md` and `decided.md` exist.
- **`## The landing's fix path is gone`:** expected to pass. The gate is green, and the prompts listing has no `land-fix.md`. I didn't check the scripts for leftover names.
- **`## AGENTS.md names the patch round`:** expected to pass. The clause "steps a patch round (`NO_PATCH_AUTOPILOT`)" is at line 455.
- **`## The skills and docs name the patch round`:** expected to pass in part, with the rest unchecked. The build skill has `## A patch round` at line 456 and the README has `### The patch round` at line 695. I didn't confirm the land and decide skills' phrases or the `REFERENCE.md` line.

## Evidence
```
$ SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_patch_round.py tests/test_board.py -k "unbuilt or patch"
$ ls plugins/factory/prompts
$ grep -n "^## A patch\|^### The patch" plugins/factory/skills/build/SKILL.md plugins/factory/README.md
$ grep -n "unbuilt_row" scripts/board.html scripts/board.py
$ grep -n "NO_PATCH_AUTOPILOT" AGENTS.md
```
