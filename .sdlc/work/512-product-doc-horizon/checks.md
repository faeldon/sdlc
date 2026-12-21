# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The shipped product doc has a Horizon after its Bets

A section added to a shipped doc goes away only if someone removes it.

```sh
grep -n '^## ' defaults/PRODUCT.md | tail -2 | tr '\n' ' ' | grep -qE '## Bets .*## Horizon' && awk '/^## Horizon/{f=1} f' defaults/PRODUCT.md | tr -s '[:space:]' ' ' | grep -qF 'Nothing in the plugin counts them'
```

## The retrospective reads the Horizon and never edits it

Three sentences of the skill's prose, which only a rewrite could drop.

```sh
grep -qF 'and the bets, and the Horizon' skills/retro/SKILL.md && tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -qF 'never the idea whole' && grep -qF "Editing the product doc's users, problem, measures, bets or Horizon" skills/retro/SKILL.md
```

## Setup drafts no Horizon

One line of setup's drafting notes.

```sh
grep -qF -- '- **Horizon:** no question and no draft' skills/setup/drafts.md
```

## The reference and the feature map name the Horizon

Prose in two docs.

```sh
awk '/^## The product doc/{f=1;next} /^## /{f=0} f' docs/REFERENCE.md | grep -qF '**Horizon**' && grep -E '^- \*\*`product doc`\*\*' docs/FEATURES.md | grep -qF 'Horizon'
```

## This repo's product doc holds the autopilot levels in its Horizon

The repo's own first horizon idea, from the retired entry `2026-11-21-33`.

```sh
awk '/^## Horizon/{f=1} f' .sdlc/PRODUCT.md | tr -s '[:space:]' ' ' | grep -qF 'Autopilot levels 2 to 4'
```

## No script reads the Horizon

A parser would have to be written on purpose.

```sh
! git grep -n 'Horizon' -- scripts plugins/factory/scripts
```
