# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## the docs name each table

The docs name each table by hand, in prose no test reads, so only an edit that takes the name out
fails it.

```sh
grep -q '^### The lifecycle tables$' docs/CONTRIBUTING.md && ! grep -q "patch round's states" docs/CONTRIBUTING.md && grep -q STAGE_LIFECYCLE docs/CONTRIBUTING.md && grep -q PATCH_LIFECYCLE docs/CONTRIBUTING.md && grep -q TRAIN_LIFECYCLE docs/CONTRIBUTING.md && grep -q MEMBER_LIFECYCLE docs/CONTRIBUTING.md && grep -q DEPLOY_LIFECYCLE docs/CONTRIBUTING.md && grep -q test_stage_lifecycle docs/CONTRIBUTING.md && grep -q test_lifecycles docs/CONTRIBUTING.md && grep -q STAGE_LIFECYCLE AGENTS.md && grep -q PATCH_LIFECYCLE AGENTS.md && grep -q TRAIN_LIFECYCLE AGENTS.md && grep -q MEMBER_LIFECYCLE AGENTS.md && grep -q DEPLOY_LIFECYCLE AGENTS.md && grep -q STAGE_LIFECYCLE plugins/factory/README.md && grep -q PATCH_LIFECYCLE plugins/factory/README.md && grep -q TRAIN_LIFECYCLE plugins/factory/README.md && grep -q MEMBER_LIFECYCLE plugins/factory/README.md
```
