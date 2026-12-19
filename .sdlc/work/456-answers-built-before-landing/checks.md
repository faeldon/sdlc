# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The board shows the row

R6: the page draws the card's `unbuilt_row`, a line of the page's script only a revert would take out.

```sh
grep -q 'c.unbuilt_row' scripts/board.html && grep -q 'unbuilt_hover' scripts/board.html
```

## The builder is told to write BUILT for every answer

R8: the rule sits in the builder's instructions and in the `decided` (and its `again` part, which `direct` sends) and `patch` prompts, text only a revert would remove.

```sh
grep -qF 'Every answer a round builds gets one line, `- BUILT: D<n>: <what you built>`' plugins/factory/agents/builder.md && grep -qF 'say so in your report on its own line, `- BUILT: ${decided}: <what you built>`' plugins/factory/prompts/decided.md && grep -qF 'say so in your report, `- BUILT: ${decided}: <what you built>`' plugins/factory/prompts/decided.md && grep -qF 'with one `- BUILT: D<n>: <what you built>` line for each answer' plugins/factory/prompts/patch.md
```

## The landing's fix path is gone

R20: no name of the landing's fix path is left in the scripts, the skills or the prompts, and `train` takes no `--fix`; only a revert would bring one back.

```sh
test ! -e plugins/factory/prompts/land-fix.md && cat plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py scripts/factory_records.py scripts/board.py plugins/factory/skills/land/SKILL.md plugins/factory/skills/build/SKILL.md | grep -c -e '"--fix"' -e 'land-fix <' -e '"land-fix"' -e 'def cmd_land_fix' -e 'def cli_land_fix' -e 'def _say_fixed' -e 'def _fix_made_path' -e 'def _fix_untracked_path' -e 'def _not_already_made' -e 'def _train_fix' -e '^FIX_DOCS' -e '^LANDING_FIXED' -e '^CARRIED_SAID' -e 'FIX: ALREADY MADE' | grep -qx 0
```

## AGENTS.md names the patch round

R23: the map's autopilot sentence says autopilot never opens or steps a patch round; only a revert would drop the clause.

```sh
grep -qF 'steps a patch round (`NO_PATCH_AUTOPILOT`)' AGENTS.md
```

## The skills and docs name the patch round

R24: the build skill runs the round, the land skill asks for no code and sends a kept change back to it, decide's `rebuild` names it for a READY too, and the factory README and REFERENCE.md say so; each line only a revert would remove.

```sh
grep -q '^## A patch round' plugins/factory/skills/build/SKILL.md && grep -q 'factory.py patch-verdicts <NNN> --record' plugins/factory/skills/build/SKILL.md && grep -q 'it never asks for' plugins/factory/skills/land/SKILL.md && grep -q 'whose patch round' plugins/factory/skills/land/SKILL.md && grep -q 'for a READY and an ESCALATE alike' plugins/factory/skills/decide/SKILL.md && grep -q '^### The patch round' plugins/factory/README.md && grep -qF 'never edits code.** A change ejected' plugins/factory/README.md && grep -q 'whose patch round builds them on its branch' docs/REFERENCE.md
```
