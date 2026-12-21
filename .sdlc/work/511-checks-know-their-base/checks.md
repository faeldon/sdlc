# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The builder names SDLC_BASE

R9: the builder's prose on `checks.md` names the quoted variable, its example, the way to try a
check by hand and why the quotes matter; only an edit of that prose could take them out.

```sh
grep -qF 'names `"$SDLC_BASE"`, quoted, and never `git merge' plugins/factory/agents/builder.md && grep -qF '`git diff --quiet "$SDLC_BASE" -- <file>`' plugins/factory/agents/builder.md && grep -qF 'HEAD <base>) sh -c' plugins/factory/agents/builder.md && grep -qF 'compares against the index instead and passes silently' plugins/factory/agents/builder.md
```

## The reference states SDLC_BASE

R10: REFERENCE.md's acceptance checks paragraph states the variable, `--base` and the warning;
only an edit of that paragraph could take them out.

```sh
grep -qF 'Every check `accept` runs is told `SDLC_BASE`' docs/REFERENCE.md && grep -qF '`accept --base <commit>`' docs/REFERENCE.md && grep -qF 'variable is unset' docs/REFERENCE.md && grep -qF 'is warned about (the `warnings` of `checks`, `accept`' docs/REFERENCE.md
```

## Ship shows the warnings

R11: ship's Step 1 shows each line of the `checks` part's `warnings` before it runs `accept`; only
an edit of that step could take it out.

```sh
grep -qF 'command, as listed, with each line of the part' skills/ship/SKILL.md && grep -qF '`warnings` naming it, and only then run `sdlc.py accept' skills/ship/SKILL.md
```
