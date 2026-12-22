# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs name a running patch round

The four docs say what the landing and `status` now do with a running round, that a kept line
waits for a done one, and where the lifecycle is declared: only an edit taking the words out could
fail it.

```sh
flat() { tr -s '[:space:]' ' ' < "$1"; }
flat plugins/factory/README.md | grep -qF 'patch round <k> is running: wait for it' &&
flat plugins/factory/README.md | grep -qF 'never clear until a done patch round names them' &&
flat plugins/factory/README.md | grep -qF 'signal, on a change a train put back too' &&
flat plugins/factory/skills/land/SKILL.md | grep -qF 'or a running patch round' &&
flat plugins/factory/skills/land/SKILL.md | grep -qF 'until a done patch round names it' &&
flat docs/REFERENCE.md | grep -qF '→ the factory is patching it, in patch round <k>: wait for it' &&
flat docs/CONTRIBUTING.md | grep -qF '`PATCH_LIFECYCLE` in `scripts/run_records.py` declares them once' &&
flat docs/CONTRIBUTING.md | grep -qF 'tests/test_patch_lifecycle.py'
```
