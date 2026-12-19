# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The hold rule where it is read

R10: `waits_on()`'s docstring, the build skill and the factory README state that only a
`depends_on:` wait holds, and that a new overlap stops nothing. Only a deliberate revert of those
words could fail it.

```sh
grep -qF 'true for `depends_on` alone' plugins/factory/scripts/holding.py && grep -qF 'only for a `depends_on:` wait' plugins/factory/skills/build/SKILL.md && grep -qF 'only for a `depends_on:` wait' plugins/factory/README.md && grep -qF 'a new overlap stops nothing' plugins/factory/skills/build/SKILL.md && grep -qF 'a new overlap stops nothing' plugins/factory/README.md
```
