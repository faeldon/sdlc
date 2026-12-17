# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The resolver keeps a deletion

The resolver's brief is prose read by a model; only an edit removing the rule could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/resolver.md | grep -qF 'A side that deletes lines is a deletion to keep, never "keep both".'
```
