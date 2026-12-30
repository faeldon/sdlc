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

## Close names a held entry filed under another id

R13: the close skill tells the person of each entry filed under another id, before the question
and in the report, for a finished pull request too, and REFERENCE.md says it holds however the
change lands; prose only a deliberate revert would take out. Each phrase is matched across line
breaks, and each is wording this change adds.

```sh
grep -qzE 'say[[:space:]]+`renumbered_note`[[:space:]]+as[[:space:]]+printed' skills/close/SKILL.md
grep -qzE 'the[[:space:]]+run[[:space:]]+filed[[:space:]]+under[[:space:]]+another[[:space:]]+id' skills/close/SKILL.md
grep -qzE 'the[[:space:]]+finish[[:space:]]+filed[[:space:]]+under[[:space:]]+another[[:space:]]+id' skills/close/pull-request.md
grep -qzE 'next[[:space:]]+free[[:space:]]+id[[:space:]]+however[[:space:]]+the[[:space:]]+change[[:space:]]+lands' docs/REFERENCE.md
grep -qzE 'however[[:space:]]+the[[:space:]]+change[[:space:]]+lands,[[:space:]]+and[[:space:]]+a[[:space:]]+rerun' docs/REFERENCE.md
```
