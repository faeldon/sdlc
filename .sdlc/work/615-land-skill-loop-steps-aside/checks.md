# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## What the loop does lives in steps.md, not SKILL.md

The section moved as a whole; only moving it back could fail this.

```sh
d=plugins/factory/skills/land
steps=$(tr -s '[:space:]' ' ' < "$d/steps.md") && skill=$(tr -s '[:space:]' ' ' < "$d/SKILL.md") &&
  case "$steps" in *'**What the loop does.**'*) ;; *) exit 1 ;; esac &&
  case "$skill" in *'**What the loop does.**'*) exit 1 ;; esac &&
  for b in commit stack resolve gate build patch marshal eject review accept checks close; do
    case "$steps" in *"- **\`$b\`**"*) ;; *) exit 1 ;; esac
    case "$skill" in *"- **\`$b\`**"*) exit 1 ;; esac
  done
```

## SKILL.md names steps.md with the condition that reads it

The pointer is a line added; only removing it could fail this.

```sh
tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md |
  grep -qF '`steps.md` says what each does: read it when the loop'
```

## The land skill dropped by at least 7,000 bytes

A fixed figure against where the change began; only regrowing the section could fail it.

```sh
before=$(git show "$SDLC_BASE":plugins/factory/skills/land/SKILL.md | wc -c)
after=$(wc -c < plugins/factory/skills/land/SKILL.md)
test $((before - after)) -ge 7000
```

## The land skill's budget is unchanged

The figure stays as it was; only an edit to it could fail this.

```sh
git show "$SDLC_BASE":tests/test_skills.py | grep -qF '"sdlc-factory:land": 33_000' &&
  grep -qF '"sdlc-factory:land": 33_000' tests/test_skills.py
```
