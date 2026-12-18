# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Skills read the sweep

Only a revert of R13's lines could take the sweep out of the build and land skills, whose rules
`tests/test_skills.py` already holds to the commands they run.

```sh
for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md; do grep -q 'scripts/factory.py sweep$' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'After a context summary, and before answering "what'"'"'s next",' || exit 1; done
```

## Docs name the stalled reading

Only a revert of R14's paragraphs could take the Stalled section, the owed record and the busy
lock out of the docs.

```sh
grep -qF '■ Stalled' docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`status --json` gives every open change, under `changes`' && grep -qF 'runs/owed.md' plugins/factory/README.md && grep -qF 'sdlc-factory-busy-<change>.<token>.lock' plugins/factory/README.md && grep -qF '(`sweep`, read-only' plugins/factory/README.md && grep -qF -- '- **`sweep`**:' docs/FEATURES.md && grep -qF -- '- **`Stalled`**:' docs/FEATURES.md && grep -qF 'runs/owed.md' AGENTS.md
```
