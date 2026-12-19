# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs no longer quote the old strip

The strip's words `mem ok` and `cpu <load>/<cores>` are gone from the page, so only a revert of
the docs would put them back.

```sh
for doc in plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$doc" | grep -qF '`mem ok`' && exit 1; tr -s '[:space:]' ' ' < "$doc" | grep -qF '`cpu 11.7/10`' && exit 1; tr -s '[:space:]' ' ' < "$doc" | grep -qF 'mem ok · 3m ago' && exit 1; done; exit 0
```
