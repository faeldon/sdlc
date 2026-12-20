# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The builder proves each new requirement's test can fail

Only a revert of the builder's prompt could take the step out, so it is pinned here, not in the
suite.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '**Prove it can fail.**' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'fail on its assertion' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'Cite only the green run'
```

## The builder checks the counts and lists its docs restate

Only a revert of the builder's prompt could take the step out, so it is pinned here, not in the
suite.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '**The lists your docs restate.**' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'cite the search in `## Evidence`'
```

## The factory README names both steps

Only a revert of the README's line could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**Proved before it is handed back.**'
```
