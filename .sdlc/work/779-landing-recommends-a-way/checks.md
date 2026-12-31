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

## R10: the docs say which landing answer is recommended

Only a deliberate revert of the three direct-landing paragraphs could fail it: each names the
recommendation, and none gives a host's timings.

```sh
grep -qF 'Recommended:' plugins/factory/skills/land/pr.md
grep -qzE 'holds[[:space:]]+`yes,[[:space:]]+land[[:space:]]+directly`,[[:space:]]+`yes`' plugins/factory/skills/land/pr.md
grep -qzE 'on[[:space:]]+a[[:space:]]+base[[:space:]]+that[[:space:]]+names[[:space:]]+no[[:space:]]+`\[commands\][[:space:]]+check`,[[:space:]]+it[[:space:]]+holds[[:space:]]+`yes`' plugins/factory/skills/land/pr.md
grep -qzE 'says[[:space:]]+which[[:space:]]+answer[[:space:]]+is[[:space:]]+recommended' docs/REFERENCE.md
grep -qzE 'plain[[:space:]]+`yes`,[[:space:]]+first,[[:space:]]+for[[:space:]]+one[[:space:]]+change' docs/REFERENCE.md
grep -qzE 'recommended[[:space:]]+and[[:space:]]+first[[:space:]]+for[[:space:]]+two[[:space:]]+or[[:space:]]+more[[:space:]]+changes' plugins/factory/README.md
grep -qzE 'plain[[:space:]]+`yes`[[:space:]]+is[[:space:]]+recommended[[:space:]]+and[[:space:]]+first[[:space:]]+for[[:space:]]+one[[:space:]]+change' plugins/factory/README.md
grep -chzE '(15[[:space:]]+to[[:space:]]+20|18)[[:space:]]+minutes' plugins/factory/skills/land/pr.md docs/REFERENCE.md plugins/factory/README.md | grep -cvx 0 | grep -qx 0
```
