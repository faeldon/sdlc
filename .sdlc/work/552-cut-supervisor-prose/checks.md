# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Tests only tightened

R7: no test file but `tests/test_skills.py` is touched, and no line of it is removed but the
`FACTORY_BUDGETS` one. Only an edit to this change's own tests could fail it.

```sh
test -n "$SDLC_BASE" || exit 1
git diff --name-only "$SDLC_BASE" -- tests | grep -vx tests/test_skills.py | grep -c . | grep -qx 0 || exit 1
git ls-files --others --exclude-standard -- tests | grep -c . | grep -qx 0 || exit 1
git diff -U0 "$SDLC_BASE" -- tests/test_skills.py | grep '^-' | grep -v '^--- ' | grep -v '^-FACTORY_BUDGETS = ' | grep -c . | grep -qx 0
```

## Orienting keeps its reads and its pointer

R8: the four reads that start an update, and the layout's two files found through `sdlc-path`. The
file is prose, so only a rewrite could drop one: its lines are joined first, so a rewrap can't.

```sh
f=plugins/factory/prompts/orienting.md
for words in 'sdlc.py status' 'factory.py sweep' 'factory.py train' 'factory.py instruct --list' \
  'factory.py sdlc-path' 'skills/status/SKILL.md' 'skills/status/factory.md'; do
  tr -s '[:space:]' ' ' < "$f" | grep -qF "$words" || { echo "gone: $words"; exit 1; }
done
```

## Orienting's weighing is gone

R9: none of the six sections is back. Only a revert would bring one.

```sh
f=plugins/factory/prompts/orienting.md
test -f "$f" || exit 1
grep -cE '^#+ (The order of picks|One change or several|Landing now or waiting|Noise to filter|Status is one input|Claude Code.s own features)' "$f" | grep -qx 0
```

## The docs say what orienting holds

R10: neither doc says the file weighs one change or several, and each still describes it. The lines
are joined first, so a rewrap can't hide the words.

```sh
for f in plugins/factory/README.md docs/FEATURES.md; do
  tr -s '[:space:]' ' ' < "$f" | grep -cF 'one change or several' | grep -qx 0 || { echo "$f"; exit 1; }
  grep -qF 'prompts/orienting.md' "$f" || exit 1
done
```

## Prose alone

R11: no script, and neither the status skill nor the land skill, is touched.

```sh
test -n "$SDLC_BASE" || exit 1
git diff --quiet "$SDLC_BASE" -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land || exit 1
git ls-files --others --exclude-standard -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land | grep -c . | grep -qx 0
```
