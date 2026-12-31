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

## The docs say a landing finishes its closes

R15: the factory README names the `finish` step and no longer says the unread bug's note is kept
in the train's state from the proposal, the land skill's `resume.md` names `finish` under *Where
the loop stops*, and REFERENCE.md's *Trackers* says close writes the landed text and labels to an
issue GitHub already closed. Prose, so only an edit that takes the sentences out fails it. Each
phrase is found once in its file, in the sentence this change wrote, so no section is cut out.

```sh
grep -qzE 'next[[:space:]]+step[[:space:]]+is[[:space:]]+`finish`' plugins/factory/README.md
grep -czE "kept[[:space:]]+in[[:space:]]+the[[:space:]]+train's[[:space:]]+state[[:space:]]+from" plugins/factory/README.md | grep -qx 0
grep -qzE 'next[[:space:]]+step[[:space:]]+is[[:space:]]+`finish`,[[:space:]]+before[[:space:]]+any[[:space:]]+other' plugins/factory/skills/land/resume.md
grep -qzE 'GitHub[[:space:]]+already[[:space:]]+closed,[[:space:]]+as[[:space:]]+a[[:space:]]+direct' docs/REFERENCE.md
grep -qzE 'counts[[:space:]]+as[[:space:]]+archived[[:space:]]+only[[:space:]]+once[[:space:]]+it[[:space:]]+holds[[:space:]]+the[[:space:]]+landed[[:space:]]+text[[:space:]]+and[[:space:]]+labels' docs/REFERENCE.md
grep -qzE 'writes[[:space:]]+the[[:space:]]+landed[[:space:]]+text[[:space:]]+and[[:space:]]+labels[[:space:]]+over[[:space:]]+it' docs/REFERENCE.md
```
