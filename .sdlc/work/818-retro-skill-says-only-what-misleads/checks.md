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

## sdlc.py retro prints what it printed before

The change cuts prose alone; only an edit to the scripts or templates could change the output.

```sh
git diff --quiet "$SDLC_BASE" -- scripts/ templates/
```

## Steps 4 to 7, the question and the out-of-scope list keep their words

Everything from Step 4 to the file's end is as it was; only a later edit there could fail this.

```sh
test "$(git show "$SDLC_BASE":skills/retro/SKILL.md | sed -n '/^## Step 4/,$p')" = "$(sed -n '/^## Step 4/,$p' skills/retro/SKILL.md)"
```
