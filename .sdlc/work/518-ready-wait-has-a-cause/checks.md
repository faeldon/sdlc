# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The handback mark is documented

`metrics.py`'s trailer contract names both new fields, and the factory README's file list and its
*What sdlc reads and writes of the factory's* name the handback row; only an edit that drops one
could fail it.

```sh
grep -qF '`wait_depends`' scripts/metrics.py && grep -qF '`wait_handed`' scripts/metrics.py && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'rows, and a handback row, {"mark": "handback"' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'rows and its handback row, which close reads'
```
