# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Factory README names the first-commit patch

Only a revert of the README's sentence could fail it: the factory README says a patch round done
before a change's first landing goes into that landing's own commit, with its `Patched
(patch-<k>): …` paragraph (R6).

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "done before its first landing goes into that landing's own commit, with its \`Patched (patch-<k>): …\` paragraph"
```
