# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The spike is documented

Each line is prose a change adds to the docs (R17), which only removing it again could fail.

```sh
set -e
readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)
reference=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md)
guide=$(tr -s '[:space:]' ' ' < guide/process.md)
agents=$(tr -s '[:space:]' ' ' < AGENTS.md)
printf '%s' "$readme" | grep -qF -- '- **`/sdlc-factory:spike <register id> [question]`**'
printf '%s' "$readme" | grep -qF '.sdlc/reports/spikes/<id>/'
printf '%s' "$readme" | grep -qF 'runs/spike.jsonl each spike run'
printf '%s' "$readme" | grep -qF "**A change's spike rows**"
printf '%s' "$reference" | grep -qF 'sdlc.py branch-figures'
printf '%s' "$reference" | grep -qF 'seed_kept='
printf '%s' "$guide" | grep -qF '/sdlc-factory:spike'
printf '%s' "$agents" | grep -qF 'Eleven, each a named exception'
printf '%s' "$agents" | grep -qF '(`cmd_spike()`)'
printf '%s' "$agents" | grep -qF '`decide`, `instruct` and `spike`'
```
