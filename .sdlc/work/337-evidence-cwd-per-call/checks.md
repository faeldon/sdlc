# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## R11: the docs name a copied reply and a move inside the checkout

Only an edit removing the words from the factory README, REFERENCE or the evidence module's
docstring could fail it; each file is checked on its own, its lines joined first so a rewrap
can't.

```sh
for f in plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'copied reply' || exit 1; done && for f in plugins/factory/README.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'inside the checkout' || exit 1; done
```
