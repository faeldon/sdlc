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

## The docs name the new filters and count

R16: the docs' words on the board's Seeds filters and count, and on `status`'s new lines, are
prose only a deliberate revert would take back.

```sh
grep -qzE '`Not[[:space:]]+started`' docs/REFERENCE.md
grep -qzE '`In[[:space:]]+progress`' docs/REFERENCE.md
grep -qF 'next_up.not_started' docs/REFERENCE.md
grep -qF '`unranked`' docs/REFERENCE.md
grep -qzE '`waits[[:space:]]+on`' docs/REFERENCE.md
grep -qzE 'Not[[:space:]]+started:[[:space:]]+3' docs/REFERENCE.md
grep -qzE '<title>[[:space:]]+—[[:space:]]+waits[[:space:]]+on[[:space:]]+<ids>' docs/REFERENCE.md
grep -czE 'Not[[:space:]]+taken' docs/REFERENCE.md | grep -qx 0
grep -cF '`Waiting`' docs/REFERENCE.md | grep -qx 0
grep -cF 'next_up.startable' docs/REFERENCE.md | grep -qx 0
grep -qzE 'Not[[:space:]]+started:[[:space:]]+<n>[[:space:]]+·[[:space:]]+In[[:space:]]+progress:[[:space:]]+<m>' skills/status/SKILL.md
grep -qzE '<title>[[:space:]]+—[[:space:]]+waits[[:space:]]+on[[:space:]]+<ids>' skills/status/SKILL.md
grep -qF '`not_started`' scripts/board.py
grep -czE 'is[[:space:]]+its[[:space:]]+`startable`' scripts/board.py | grep -qx 0
```
