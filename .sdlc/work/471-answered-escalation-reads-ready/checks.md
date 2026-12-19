# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The approver is told a ticked line is no reason to escalate

A sentence in the approver's prompt, which only a revert could take out.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A ledger line already ticked, a finding'"'"'s included, is answered: it is no reason to escalate'
```
