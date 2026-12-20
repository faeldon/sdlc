# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The review doc's Pass 1 names a new rule blind to a kind already there

Only taking the bullet back out of `.sdlc/REVIEW.md`'s Pass 1 could fail it.

```sh
awk '/^## Pass 1/{p=1} /^## Pass 2/{p=0} p' .sdlc/REVIEW.md | tr -s '[:space:]' ' ' | grep -qF '**A new rule blind to a kind already there.** A reading over the decision ledger, a run'"'"'s records or a change'"'"'s stages'
```
