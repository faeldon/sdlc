# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The skills show every owed step

R14: only an edit undoing the skills' prose could drop the steps they show, so it stays out of the
suite.

```sh
grep -q 'deploy.steps' skills/close/SKILL.md && grep -q 'deploy.tail' skills/close/SKILL.md && grep -q 'deploy.steps' plugins/factory/skills/land/SKILL.md
```

## The docs state the several-steps form

R15: only an edit undoing the docs' prose could drop the form and what the record keeps.

```sh
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'each line one step' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'One such line is one step' && grep -qF 'deploy_command' docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'the last 20 non-empty lines' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'its last lines `SDLC-OWED:' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the train state (`TRAIN_STATE`), for a landed change'
```
