# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The judge's docstrings say the new rules

R9: the words of the old rules (an untold run never outranking a told one, the first unused line
left for a later call) are gone from `evidence.py`; only a revert would bring them back.

```sh
! grep -n "never outranks one that tells" plugins/factory/scripts/evidence.py && ! grep -n "first unused line" plugins/factory/scripts/evidence.py && ! grep -n "left for a later call" plugins/factory/scripts/evidence.py
```
