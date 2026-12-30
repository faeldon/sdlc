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

## This repo lands through a pull request, with a direct landing for admin

Only reverting the two lines of `.sdlc/config.toml`'s `[git]` section could fail it.

```sh
grep -qx 'land = "pr"' .sdlc/config.toml
grep -qx 'direct = "admin"' .sdlc/config.toml
grep -cx 'land = "local"' .sdlc/config.toml | grep -qx 0
```
