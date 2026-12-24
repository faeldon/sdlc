# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The product doc holds the four principles and their bet

Prose nothing executes: only taking the section, a principle or the bet out could fail it.

```sh
set -e
doc=.sdlc/PRODUCT.md
test "$(grep '^## ' "$doc" | grep -A1 -x '## Problem' | tail -n 1)" = '## Principles'
section=$(sed -n '/^## Principles$/,/^## Outcomes$/p' "$doc")
test "$(printf '%s\n' "$section" | grep -c '^- \*\*')" -eq 4
for lead in 'saddle' 'Facts and tools' 'own first' 'Delete before adding'; do
  printf '%s\n' "$section" | grep -q "^- \*\*.*$lead"
done
sed -n '/^## Bets$/,/^## Horizon$/p' "$doc" | grep -q '^- Removing a prescription'
```

## Every outcome line is unchanged

The retrospective reads the `- O<n>.` items: only an edit to the Outcomes section could fail it.

```sh
set -e
outcomes() { sed -n '/^## Outcomes$/,/^## Bets$/p'; }
before=$(git show "$SDLC_BASE":.sdlc/PRODUCT.md | outcomes)
after=$(outcomes < .sdlc/PRODUCT.md)
test -n "$before"
test "$before" = "$after"
```

## AGENTS.md points at the principles from its own section

Prose nothing executes: only removing the rule, or moving it into the map, could fail it.

```sh
set -e
test "$(grep '^## ' AGENTS.md | grep -B1 -x '## Architecture' | head -n 1)" = '## Design rule'
rule=$(sed -n '/^## Design rule$/,/^## Architecture$/p' AGENTS.md | tr -s '[:space:]' ' ')
printf '%s\n' "$rule" | grep -qF '.sdlc/PRODUCT.md'
printf '%s\n' "$rule" | grep -qF 'Principles'
```

## The review's cost pass holds the class

Prose nothing executes: only removing the class could fail it.

```sh
set -e
pass=$(sed -n '/^## Pass 3 — Cost and simplification$/,$p' .sdlc/REVIEW.md)
test "$(printf '%s\n' "$pass" | grep -c '^- \*\*')" -eq 1
printf '%s\n' "$pass" | tr -s '[:space:]' ' ' |
  grep -qF 'A prescription added where a fact, a tool or a built-in would do'
```

## The intent names the proposed intent it opens

The next retrospective scores I1 done from this line alone: only removing it could fail it.

```sh
grep -qx 'proposed: \[I1\]' .sdlc/work/549-simple-harness-rule/intent.md
```
