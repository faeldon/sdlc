# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The approver is told when to propose a nit

A sentence in the approver's brief: only a revert of it could fail.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'rather than `→ seed:` for a small, local fix on named paths that a later change on those paths can take in'
```

## The spec-writer takes in offered nits and names them

A sentence in the spec-writer's brief: only a revert of it could fail.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF 'Name in your questions each offered nit you took and each you left.'
```

## The build skill's S2 takes in the offered nits for a Tier 1

S2's sentence replaces "Take in no nit but the group's": only a revert could bring it back.

```sh
tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "Beyond the group's nits, take in only those \`seed\`'s \`offered_nits\` names" && ! grep -qF "Take in no nit but the group's" plugins/factory/skills/build/SKILL.md
```

## The land skill shows and ticks an approver's nit

The land skill's dispositions and `entries.md` lines: only a revert of them could fail.

```sh
tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'filed as a nit, [nit] <title> (<theme>, <cost>, <value>; <paths>)' && tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'ticked `→ nit: <id>`'
```

## The factory README's landing paragraph names the approver's nit

A sentence in the README's landing paragraph: only a revert of it could fail.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'one it proposed as a nit, a small, local fix on named paths'
```

## REFERENCE.md says an approver's nit names no pass

A sentence in REFERENCE.md's `[nit]` fields: only a revert of it could fail.

```sh
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'has a bare `Raised by: NNN-slug`, with no pass'
```
