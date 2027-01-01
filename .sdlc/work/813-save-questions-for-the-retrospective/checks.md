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

## The bugs question claims no finding was the bug

R12: only a reworded `-- ` line or a renamed column could make the question claim more than it
counts.

```sh
head -n 1 questions/bugs-past-review.sql | grep -q '^-- '
head -n 1 questions/bugs-past-review.sql | grep -ciE 'caught|missed|named|was the bug' | grep -qx 0
grep -oiE ' AS [a-z_]+' questions/bugs-past-review.sql | grep -ciE 'caught|missed|named|was the bug' | grep -qx 0
grep -qF ' AS left_unfixed' questions/bugs-past-review.sql
```

## This repo's question is a file, and no plugin code names it

R13: only removing the file, or naming it in the plugin's code, tests or docs, could fail it.

```sh
test -f .sdlc/questions/code-review-trial.sql
head -n 1 .sdlc/questions/code-review-trial.sql | grep -qF -- '-- How the /code-review trial is going'
grep -rIl --exclude-dir=.sdlc --exclude-dir=.git --exclude-dir=.venv --exclude-dir=__pycache__ --exclude-dir=.pytest_cache --exclude-dir=.ruff_cache -e code-review-trial . | grep -c . | grep -qx 0
```

## The retro skill names the questions field

R14: only a revert of the skill's Step 0 bullet could fail it.

```sh
grep -qzE -- '-[[:space:]]+`questions`:[[:space:]]+each[[:space:]]+saved[[:space:]]+question' skills/retro/SKILL.md
grep -qF '`.sdlc/questions/*.sql`' skills/retro/SKILL.md
```

## The docs name the questions

R15: only a revert of the REFERENCE section, its changed sentence or CONTRIBUTING's rows could fail
it.

```sh
grep -qzE '###[[:space:]]+Your[[:space:]]+own[[:space:]]+questions:[[:space:]]+`\.sdlc/questions/`' docs/REFERENCE.md
grep -qzE 'failure[[:space:]]+figures[[:space:]]+and[[:space:]]+its[[:space:]]+saved[[:space:]]+questions[[:space:]]+read' docs/REFERENCE.md
grep -qzE '\|[[:space:]]+`questions/`[[:space:]]+\|[[:space:]]+the[[:space:]]+saved[[:space:]]+questions[[:space:]]+the[[:space:]]+plugin[[:space:]]+ships' docs/CONTRIBUTING.md
grep -qzE '\|[[:space:]]+`questions/`[[:space:]]+\|[[:space:]]+at[[:space:]]+once:[[:space:]]+read[[:space:]]+in[[:space:]]+place' docs/CONTRIBUTING.md
```
