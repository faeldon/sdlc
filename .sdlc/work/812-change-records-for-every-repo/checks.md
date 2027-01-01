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

## The records docs say the reuse rule

R13: the reference, the feature map and the contributor's layout row say the reuse rule, the four
tables, `rebuilt`, the null rule and what other repos' rows hold; only a revert of the docs could
take the words out.

```sh
grep -qzE '"rebuilt":[[:space:]]+false' docs/REFERENCE.md
grep -qzE 'The[[:space:]]+file[[:space:]]+is[[:space:]]+reused[[:space:]]+until' docs/REFERENCE.md
grep -qzE 'is[[:space:]]+null,[[:space:]]+never[[:space:]]+0' docs/REFERENCE.md
grep -qzE '`stage`:[[:space:]]+each[[:space:]]+`Sdlc-Stage`[[:space:]]+line' docs/REFERENCE.md
grep -qzE '`review`:[[:space:]]+one[[:space:]]+row[[:space:]]+a[[:space:]]+change' docs/REFERENCE.md
grep -qzE '`finding`:[[:space:]]+each[[:space:]]+finding' docs/REFERENCE.md
grep -qzE '`fixed_bug`:[[:space:]]+each[[:space:]]+bug[[:space:]]+a[[:space:]]+change[[:space:]]+fixed' docs/REFERENCE.md
grep -qzE 'its[[:space:]]+`introducer`[[:space:]]+as[[:space:]]+`host-<k>:<n>`' docs/REFERENCE.md
grep -qzE 'with[[:space:]]+`rebuilt`,[[:space:]]+whether[[:space:]]+this[[:space:]]+query[[:space:]]+rebuilt[[:space:]]+it' docs/FEATURES.md
grep -qzE 'is[[:space:]]+reused[[:space:]]+until[[:space:]]+something[[:space:]]+it[[:space:]]+was[[:space:]]+built[[:space:]]+from[[:space:]]+changes' docs/FEATURES.md
grep -qzE 'rows[[:space:]]+hold[[:space:]]+counts[[:space:]]+and[[:space:]]+fixed[[:space:]]+words[[:space:]]+alone' docs/FEATURES.md
grep -czE 'from[[:space:]]+history[[:space:]]+each[[:space:]]+run' docs/FEATURES.md | grep -qx 0
grep -qzE 'the[[:space:]]+`built`[[:space:]]+key[[:space:]]+the[[:space:]]+file[[:space:]]+is[[:space:]]+reused[[:space:]]+by' docs/CONTRIBUTING.md
grep -qzE 'null[[:space:]]+where[[:space:]]+a[[:space:]]+commit[[:space:]]+recorded[[:space:]]+none' docs/CONTRIBUTING.md
```
