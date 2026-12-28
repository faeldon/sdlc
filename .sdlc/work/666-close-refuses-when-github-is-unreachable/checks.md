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

## Close's docs say an unreachable GitHub refuses

R7: only a revert of the close skill's or REFERENCE's wording could fail it: the old "or GitHub
can't be reached" answer gone from the skill, its new way on there, and REFERENCE's sentence that
close refuses and a rerun lands the change archived.

```sh
grep -czE "GitHub[[:space:]]+can't[[:space:]]+be[[:space:]]+reached" skills/close/SKILL.md | grep -qx 0
grep -qzE 'only[[:space:]]+where[[:space:]]+`archive.target`[[:space:]]+is[[:space:]]+`none`' skills/close/SKILL.md
grep -qzE 'put[[:space:]]+`gh`[[:space:]]+on[[:space:]]+the[[:space:]]+PATH[[:space:]]+of[[:space:]]+the[[:space:]]+process[[:space:]]+that[[:space:]]+runs[[:space:]]+close' skills/close/SKILL.md
grep -qzE 'close[[:space:]]+refuses[[:space:]]+before[[:space:]]+it[[:space:]]+writes[[:space:]]+anything' docs/REFERENCE.md
grep -qzE 'a[[:space:]]+rerun[[:space:]]+once[[:space:]]+both[[:space:]]+are[[:space:]]+there[[:space:]]+lands[[:space:]]+it[[:space:]]+archived' docs/REFERENCE.md
```
