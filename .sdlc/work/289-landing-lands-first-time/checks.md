# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The land skill asks a fix for one or more changes (R12)

Only rewording the skill back to one fix would fail it; it joins the skill's lines first, so a rewrap can't.

```sh
! tr '\n' ' ' < plugins/factory/skills/land/SKILL.md | tr -s ' ' | grep -qF 'a fix to one change' && tr '\n' ' ' < plugins/factory/skills/land/SKILL.md | tr -s ' ' | grep -qF 'a fix for one or more changes' && tr '\n' ' ' < plugins/factory/skills/land/SKILL.md | tr -s ' ' | grep -qF 'one `--fix <NNN>=R<n>` to `--begin` for each change'
```

## The checks template and the builder's brief say a prose check joins lines first (R13)

Only a revert of the template's prompt line, and the builder's verbatim copy of it, would fail it.

```sh
grep -qF 'joins lines first' templates/checks.md && grep -qF 'joins lines first' plugins/factory/agents/builder.md
```

## The test reviewer asks for a change to a one-line phrase grep (R14)

Only a revert of the reviewer's bullet would fail it; it joins the file's lines first.

```sh
tr '\n' ' ' < plugins/factory/agents/reviewer-test.md | tr -s ' ' | grep -qF 'a rewrap breaks it while the text is still there'
```

## The docs name `behind`, a fix for each change, and a kept resolution (R16)

Only a revert of the README's `[land]` block and prose, REFERENCE.md's `[land]` sentence and `_land()`'s words would fail it.

```sh
grep -qE '^behind = 20 +#' plugins/factory/README.md && tr '\n' ' ' < plugins/factory/README.md | tr -s ' ' | grep -qF '`--fix`, once for each change' && grep -qF 'runs/land-resolution' plugins/factory/README.md && grep -qF '[land] behind' docs/REFERENCE.md && grep -qF 'and `behind`, how' plugins/factory/scripts/factory.py && grep -qF 'batch, moves or behind = a whole number' plugins/factory/scripts/factory.py
```
