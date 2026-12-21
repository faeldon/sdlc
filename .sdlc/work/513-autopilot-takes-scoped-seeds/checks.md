# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## planner-reads-the-ranking

The planner's doc names the approved order and the one way to depart from it; only an edit
taking the paragraph out could fail it.

```sh
f=plugins/factory/agents/autopilot-planner.md && tr -s '[:space:]' ' ' < "$f" | grep -qF 'in the order the person approved' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'only with a WAITS or LEAVE line saying why' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'out of the approved order'
```

## readme-autopilot-takes-named-seeds

The factory README's *Autopilot* names the named `decide` seeds, the ranking's file, `--ranking`
and the order check; only a revert of its *What it takes* and *How it plans* could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'and the named `decide` seeds' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '.sdlc/reports/autopilot-ranking.md' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`--begin --ranking <hash>`' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'out of the approved order'
```

## agents-md-ninth-write

AGENTS.md's *Writes before a WAIT* counts nine and names the ranking file; only a revert of the
paragraph could fail it.

```sh
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Writes before a WAIT.** Nine, each a named exception' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "And autopilot's ranking, \`.sdlc/reports/autopilot-ranking.md\`" && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'outside the nine above'
```
