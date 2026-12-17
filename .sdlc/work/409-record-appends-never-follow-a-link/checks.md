# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## factory.py binds SINCE_RE and FENCE_RE once each, the strict SINCE_RE in force

Only re-adding a removed binding could fail it: no reader depends on how many bindings there are.

```sh
test "$(grep -c '^SINCE_RE = ' plugins/factory/scripts/factory.py)" = 1 && test "$(grep -c '^FENCE_RE = ' plugins/factory/scripts/factory.py)" = 1 && grep -qF 'SINCE_RE = re.compile(r"^SINCE: (\d{4}-' plugins/factory/scripts/factory.py
```
