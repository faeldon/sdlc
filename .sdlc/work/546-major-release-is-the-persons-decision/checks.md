# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs name breaking

R16. The guide and REFERENCE.md hold the new table and rule, name `impact: major` only where they say
history's is read as `breaking`, and the direction template says a person decides a major: only
putting the old wording back could fail it.

```sh
set -e
flat() { tr -s '[:space:]' ' ' < "$1"; }
for doc in guide/process.md docs/REFERENCE.md; do
  grep -qF '| `breaking` |' "$doc"
  if grep -qF '| `major` |' "$doc"; then exit 1; fi
  test "$(flat "$doc" | grep -oF 'impact: major' | wc -l)" -eq 1
  flat "$doc" | grep -qF 'An `impact: major` in history, from before `breaking`, is read as `breaking`'
  flat "$doc" | grep -qF '/sdlc:release X.0.0'
done
flat guide/process.md | grep -qF 'never added up from changes'
flat docs/REFERENCE.md | grep -qF 'next_major'
sed -n '/^## Next major release/,/^## Dropped/p' templates/direction.md | tr -s '[:space:]' ' ' |
  grep -qF "A major is a person's decision, never added up from the changes' impacts"
```

## No skill offers major

R17. No skill, agent prompt, README or map gives `major` as an impact, and the release skill shows
`next_major`: only writing the old value back into one could fail it.

```sh
set -e
files='skills plugins/factory/skills plugins/factory/agents plugins/factory/README.md README.md
docs/FEATURES.md docs/PROCESS.md'
if grep -rnE '`major`|impact: major|major ?\||\| ?major|major (change|impact)' $files; then exit 1; fi
grep -qF 'next_major' skills/release/SKILL.md
tr -s '[:space:]' ' ' < skills/release/SKILL.md | grep -qF 'a major version, 1.0.0 included, is only ever one they name'
```
