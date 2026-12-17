# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Reviewer briefs say what to do when no command runs

Each of the seven reviewer briefs tells its reviewer to answer `UNRUN:` rather than guess a
verdict (R15): prose only a revert would take out.

```sh
for r in code security test behaviour ui ux docs; do grep -q 'UNRUN:' "plugins/factory/agents/reviewer-$r.md" || exit 1; done
```

## The docs name runs/unrun

`AGENTS.md`, `run_state.py`'s docstring and the factory README name the new file `verdicts` reads
(R16): prose only a revert would take out.

```sh
grep -q 'runs/unrun' AGENTS.md && grep -q 'runs/unrun' plugins/factory/scripts/run_state.py && grep -q 'runs/unrun' plugins/factory/README.md
```
