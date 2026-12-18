# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Today's release tests stand

R2: a repo with no units sees no change, so the change adds tests beside today's release and shim
tests and edits none of their lines; only an edit to them could fail it.

```sh
! git diff "$(git merge-base HEAD main)" -- tests/test_release.py tests/test_deprecations.py | grep -E '^-[^-]'
```

## The release question names each unit

R14: release's one WAIT, in its units form, names each unit with its next version and its tag; only
a rewrite of Step 2 could take that away.

```sh
sed -n '/^## Step 2/,/^## Step 3/p' skills/release/SKILL.md | grep -qF '<unit> <next> (tag <tag>)'
```

## Units are documented

R15: REFERENCE.md's *Releases* says how units work: the table, the `{name}` placeholder and a
shim's `unit =`; only a deliberate edit of the docs could drop them.

```sh
grep -qF '[[release.unit]]' docs/REFERENCE.md && grep -qF '{name}/v{version}' docs/REFERENCE.md && grep -qF 'unit =' docs/REFERENCE.md
```
