# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The field is documented

R16: the trailer contract, the reference, the factory's README and the feature map each name
`signals=`, and none puts `gate=` anywhere but last; only a revert of the docs could fail it.

```sh
grep -qF 'signals=' scripts/metrics.py
grep -qF 'signals=' docs/REFERENCE.md
grep -qF 'signals=' plugins/factory/README.md
grep -qF 'signals=' docs/FEATURES.md
grep -qF 'last field, `gate=<kind>`' scripts/metrics.py
cat scripts/metrics.py docs/REFERENCE.md plugins/factory/README.md docs/FEATURES.md | grep -cE 'gate=[^ ]* signals=|after `gate=`' | grep -qx 0
```
