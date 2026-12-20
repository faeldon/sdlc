# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The update's first part is headed Focus priorities

A heading renamed in the supervisor's prompt, which only a revert of the rename could undo.

```sh
grep -q '^\*\*Focus priorities\.\*\*' plugins/factory/prompts/orienting.md && grep -qx '\*\*FOCUS PRIORITIES\*\*' plugins/factory/prompts/orienting.md && ! grep -q '^\*\*Focus\.\*\*' plugins/factory/prompts/orienting.md
```

## The update is laid out as the person directed (R1 to R4)

The prompt's prose and example, which only a revert of them could undo: no checkboxes and no
`(counted)` on an item, the parts set apart by a rule, two bold status groups, a numbered list.

```sh
f=plugins/factory/prompts/orienting.md && ! grep -qF -- '- [ ]' "$f" && ! grep -qF -- '- [x]' "$f" && ! grep -qF '(counted)' "$f" && grep -qx -- '---' "$f" && grep -qx -- '- \*\*In progress\*\*' "$f" && grep -qx -- '- \*\*Blocked\*\*' "$f" && grep -q '^   2\.1\. ' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never checkboxes, so the person can say "do 2"'
```

## The build skill has the supervisor write the name file

A step added to the build skill's *Words about the queue*, which only a revert of it could undo.

```sh
grep -qF '.sdlc/reports/instruction-name.md' plugins/factory/skills/build/SKILL.md && tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'Draft a short name too'
```
