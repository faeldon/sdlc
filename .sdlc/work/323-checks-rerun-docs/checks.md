# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## _run_check()'s docstring names it the one function for the check and the build

Only a revert of the docstring could bring back "the one place this script runs a host's command".

```sh
tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'the one function that runs a host' && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF "other commands are \`open-seed\`'s worktree setup, \`_run_setup()\`, and \`shots()\`" && ! grep -qF "the one place this script runs a host's command" plugins/factory/scripts/factory.py
```

## The feature map's checks.md entry names the factory landing's accept, and when it runs

Only a revert of the entry could drop `factory.py accept` from it, or the precheck and the move
that decide when it runs.

```sh
grep -F -- '- **`checks.md`**' docs/FEATURES.md | grep -F 'factory.py accept' | grep -F 'unless the build' | grep -qF 'once the train moves the change'
```

## The process guide says when the factory landing reruns the checks

Only a revert of the guide's Acceptance bullet could drop it.

```sh
tr -s '[:space:]' ' ' < guide/process.md | grep -qF 'reruns it through `factory.py accept`, before its commit unless the build'"'"'s `precheck` already passed it on the change as it stands, and again once the train moves the change'
```

## The land skill's fullest question reads as land_question() words it

Only a revert of the skill's copy could bring back "its build check" or drop the cases' or the
bugs' clause.

```sh
grep -qF 'its slow gate run once at the tip, its failed, inconclusive or skipped skills' plugins/factory/skills/land/SKILL.md && grep -qF 'its undone notes carried, filed as bugs or dropped' plugins/factory/skills/land/SKILL.md && ! grep -qF 'its build check run once' plugins/factory/skills/land/SKILL.md
```
