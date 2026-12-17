# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The intent template asks what could go

R1: the section and its prompt are prose; only an edit of the template removes them.

```sh
grep -q '^## Adds or removes$' templates/intent.md && tr -s '[:space:]' ' ' < templates/intent.md | grep -qF 'removing or changing something underneath'
```

## Nothing reads the new section

R2: the script reads only the intent's Problem, Outcome and Open questions; a revert would have to
add the new heading to `TEMPLATE_READS` on purpose.

```sh
tr -s '[:space:]' ' ' < scripts/sdlc.py | grep -qF '"headings": ("Problem", "Outcome", "Open questions"),' && ! grep -q 'Adds or removes' scripts/sdlc.py
```

## Every intent drafter fills it

R3: each drafter names the section in its prose.

```sh
grep -q 'Adds or removes' skills/intent/SKILL.md && grep -q 'Adds or removes' plugins/factory/agents/intent-writer.md && grep -q 'Adds or removes' plugins/factory/skills/build/SKILL.md
```

## The spec weighs the subtraction

R4: the clause is prose in the spec template's prompt and the spec-writer's brief.

```sh
tr -s '[:space:]' ' ' < templates/spec.md | grep -qF "weigh the subtraction (removing or changing what's underneath)" && tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF "weigh the subtraction (removing or changing what's underneath)"
```

## The guide states it once

R5: the block is the guide's own, not shadowed by this repo's answers nor asked of a host.

```sh
grep -q '^#### What a change could remove instead$' guide/process.md && test "$(grep -c 'What a change could remove instead' guide/process.md)" = 1 && ! grep -q 'What a change could remove instead' .sdlc/SDLC.md defaults/SDLC.md
```

## The retrospective asks what to remove

R11: the Process pass's paragraph is prose in the retro skill.

```sh
grep -q 'simplicity.subtraction' skills/retro/SKILL.md && grep -q 'Rethink' skills/retro/SKILL.md
```

## The reference names it

R13: the reference's paragraphs are prose.

```sh
grep -q 'Adds or removes' docs/REFERENCE.md && grep -q 'simplicity.subtraction' docs/REFERENCE.md
```
