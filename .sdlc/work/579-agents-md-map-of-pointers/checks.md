# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The Architecture section runs to about 300 lines, no block over 20

The suite's own cap stays at 400 lines and 30 a block, so only putting the cut detail back could
fail this.

```sh
arch() { awk '/^## Architecture$/{f=1} /^## Invariants the tests enforce$/{f=0} f' "$1"; }
lines=$(arch AGENTS.md | wc -l)
longest=$(arch AGENTS.md | awk 'BEGIN{RS="";FS="\n"} {if (NF > m) m = NF} END {print m}')
test "$lines" -le 310 && test "$longest" -le 20
```
