# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Findings never hold a change, in the docs

Only a revert of the doc edits brings `read finding D` back into the docs or takes the landing's
words for findings out of the skills and the reference (479 R11).

```sh
! grep -q "read finding D" docs/REFERENCE.md plugins/factory/README.md scripts/sdlc.py && grep -q "its agents' findings read as shown" plugins/factory/skills/land/SKILL.md && grep -q "Findings to read" plugins/factory/skills/land/SKILL.md && grep -q "Findings seen:" plugins/factory/skills/land/SKILL.md && tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "offered by \`/sdlc-factory:decide\` to a person who wants to answer it first, and otherwise listed at the landing" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "seen at landing"
```
