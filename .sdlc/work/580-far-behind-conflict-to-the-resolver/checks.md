# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## No doc leaves a far-behind conflict to the person

R9: only putting the old words back into a doc, or taking `to_resolve` out of the land skill,
could fail it.

```sh
! grep -rnE "can't settle left out|left out of the train, as it was|leaves out one whose conflict git can't settle|never resolved by an agent" plugins/factory scripts docs README.md AGENTS.md && grep -q 'to_resolve' plugins/factory/skills/land/SKILL.md
```
