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

## Step 0 names --resume as the other way on for a stopped run

Only a revert of the skill's sentence could remove it; no test reads the skill's prose.

```sh
grep -qzE 'Offer[[:space:]]+both[[:space:]]+ways[[:space:]]+on[[:space:]]+for[[:space:]]+a[[:space:]]+stopped[[:space:]]+run' plugins/factory/skills/autopilot/SKILL.md
```

## The skill recommends an allow rule naming resume.command exactly

Only a revert of the skill's sentence could remove it; no test reads the skill's prose.

```sh
grep -qzE 'recommend[[:space:]]+an[[:space:]]+allow[[:space:]]+rule[[:space:]]+of[[:space:]]+their[[:space:]]+own[[:space:]]+naming[[:space:]]+`resume.command`[[:space:]]+exactly' plugins/factory/skills/autopilot/SKILL.md
```
