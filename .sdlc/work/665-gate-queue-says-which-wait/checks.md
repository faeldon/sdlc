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

## The docs name each kind of wait

R16: the machine's doc, the reference and the factory README name the kinds of wait, `deciding`
and the fallback step; only a deliberate edit of the docs could drop them.

```sh
grep -qF 'cores booked' plugins/factory/MACHINE.md
grep -qF 'behind' plugins/factory/MACHINE.md
grep -qF 'deciding' plugins/factory/MACHINE.md
grep -qF 'fallback' plugins/factory/MACHINE.md
grep -qF 'cores booked' docs/REFERENCE.md
grep -qF 'behind' docs/REFERENCE.md
grep -qF 'deciding' docs/REFERENCE.md
grep -qF 'fallback' docs/REFERENCE.md
grep -qF 'cores booked' plugins/factory/README.md
grep -qF 'behind' plugins/factory/README.md
grep -qF 'deciding' plugins/factory/README.md
grep -qF 'fallback' plugins/factory/README.md
```
