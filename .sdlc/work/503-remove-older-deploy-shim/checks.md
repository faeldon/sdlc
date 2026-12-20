# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The shim is gone

R1, R2: only putting the shim, its test or its registry entry back could fail it.

```sh
! grep -rn "older_deploy" scripts tests docs AGENTS.md && ! grep -n "test_a_deploy_record_from_before_reads_as_deploying_or_stopped" tests/test_deploy.py && ! grep -nE '^\[\[shim\]\]|older-deploy-record' .sdlc/deprecations.toml && test -f .sdlc/deprecations.toml
```

## REFERENCE.md says what an old entry does

R8: only restoring the old sentence, or removing the new one, could fail it.

```sh
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "An entry in any other state, which only an earlier plugin wrote, is read as it was written" && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "An entry an earlier plugin wrote reads as one of the two states"
```
