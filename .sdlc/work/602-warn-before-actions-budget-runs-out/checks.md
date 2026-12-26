# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The budget warning is documented

R15: the three docs say what a remote may print as `SDLC-REMOTE-WARN:`, and CONTRIBUTING.md how
the forecast is read, the scope it needs and what `budget --fresh` does; only an edit removing
the prose could fail it.

```sh
for f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md; do grep -q 'SDLC-REMOTE-WARN:' "$f" || exit 1; done && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'admin:org' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'budget --fresh' && grep -q 'REMOTE_WARNING' plugins/factory/README.md
```
