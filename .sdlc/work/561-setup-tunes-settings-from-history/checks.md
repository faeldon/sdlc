# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The prompt names its goal and three outlets

R13: prose in `tune.md`, which only an edit of it removes.

```sh
flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
for said in 'changes done faster, without weakening review' 'A config edit that works on its own' \
  "A seed for a change to this repo's code" 'any config key that needs that code' \
  'A gap in the plugin itself' '/sdlc:bug'; do
  printf '%s' "$flat" | grep -qF -- "$said" || exit 1
done
```

## A key never lands ahead of its code

R14: prose in `tune.md`, which only an edit of it removes.

```sh
flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
printf '%s' "$flat" | grep -qF "A key naming a command the base branch doesn't have yet goes only in the seed for that code" &&
printf '%s' "$flat" | grep -qF "never in this run's config edits"
```

## A lighter review is shown as one

R15: prose in `tune.md`, which only an edit of it removes.

```sh
flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
printf '%s' "$flat" | grep -qF 'starts `lightens review:` and says what is no longer checked' &&
printf '%s' "$flat" | grep -qF "here and in the question's preview"
```

## Nothing to change writes nothing

R16: prose in `tune.md`, which only an edit of it removes.

```sh
flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
printf '%s' "$flat" | grep -qF 'With nothing worth changing, say so and stop' &&
printf '%s' "$flat" | grep -qF 'ask nothing and write nothing'
```

## Seeds are filed before the config is written

R18: the order is prose in the skill, which only an edit of it changes. `tests/test_tune.py` proves
why it matters.

```sh
tr -s '[:space:]' ' ' < skills/setup/tune.md | grep -qF 'Seeds first, while nothing else is uncommitted' &&
sed -n '/^## Step 5/,/^## Step 6/p' skills/setup/SKILL.md | tr -s '[:space:]' ' ' |
  grep -qF 'they are committed before the config is written'
```

## The docs name tune

R19: each doc's passage goes only when someone removes it.

```sh
grep -qF 'sdlc.py tune' docs/REFERENCE.md && grep -qF '/sdlc:setup tune' docs/REFERENCE.md &&
grep -qF -- '- **`tune`**' docs/FEATURES.md &&
grep -F 'setup["/sdlc:setup' docs/PROCESS.md | grep -qF 'tune, next-entry, inbox-commit' &&
grep -qF '/sdlc:setup tune' README.md && grep -qF '`tune.md`' docs/CONTRIBUTING.md &&
grep -qF '/sdlc:setup tune' AGENTS.md
```
