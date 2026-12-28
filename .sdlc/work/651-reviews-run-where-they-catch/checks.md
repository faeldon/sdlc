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

## The docs name the trimmed panels

R17: the factory README and the tuning notes stop saying a Tier 2's light rounds add the test
reviewer and that a patch round is read by the run's full-depth reviewers, and the README names
the UI reviewers' rule; only a revert of the prose could bring the old words back. Each `grep -z`
reads a file as one record, and the space class between words matches across a rewrap; a gone
phrase found runs `false`, the last command of its `&&` list, which fails the check.

```sh
grep -Ezq "a[[:space:]]+Tier[[:space:]]+2's[[:space:]]+add[[:space:]]+the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+too" plugins/factory/README.md plugins/factory/scripts/tuning.py && false
grep -Ezq 'and[[:space:]]+"test"[[:space:]]+for[[:space:]]+a[[:space:]]+Tier[[:space:]]+2' plugins/factory/README.md plugins/factory/scripts/tuning.py && false
grep -Ezq "the[[:space:]]+run's[[:space:]]+full-depth[[:space:]]+reviewers[[:space:]]+read[[:space:]]+its[[:space:]]+diff" plugins/factory/README.md plugins/factory/scripts/tuning.py && false
grep -Ezq "the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+at[[:space:]]+Tier[[:space:]]+2" plugins/factory/README.md plugins/factory/scripts/tuning.py && false
grep -Ezq "screenshots[[:space:]]+match[[:space:]]+the[[:space:]]+base's" plugins/factory/README.md
```
