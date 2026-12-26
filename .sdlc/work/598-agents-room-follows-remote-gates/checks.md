# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs name the wide room

598 R10: the factory README, MACHINE.md and REFERENCE.md each name the wide room and the
`agents <n> of <n>` figure, and the README no longer states the agents' bound without its
exception. Prose edits are the only way these could go, so a revert alone fails it.

```sh
for f in plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'wide room' || exit 1; done && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'agents 6 of 6, small commands 9 of 17' && tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md | grep -qF 'agents <used> of <size>' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'agents <n> of <n>' && ! tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'Agents together never hold more than the pool less'
```
