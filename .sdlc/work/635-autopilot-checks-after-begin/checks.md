# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Autopilot's checks are said to run after --begin

635 R12: only an edit putting the old order back in the docs could fail it.

```sh
! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "autopilot's, before its train" && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'and autopilot before its' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "autopilot's, after its train begins" && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'is checks still due before the commit'
```
