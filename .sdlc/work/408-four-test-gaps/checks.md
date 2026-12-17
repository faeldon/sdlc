# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The SHARED_CHILDREN comment names a step's share of the machine's slots

A comment changes no behaviour, so only a revert of the wording could fail this.

```sh
tr -s '[:space:]' ' ' < tests/test_modules.py | grep -qF "with a step's share of \`[machine] slots\` (one argument)" && ! grep -qF 'the share of `gate_jobs`' tests/test_modules.py
```
