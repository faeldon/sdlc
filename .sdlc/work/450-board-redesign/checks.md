# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Board docs

R16: the docs describe the redesigned board, and only a revert of that prose could undo it.

```sh
ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) &&
machine=$(tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md) &&
readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) &&
features=$(tr -s '[:space:]' ' ' < docs/FEATURES.md) &&
! printf '%s' "$ref" | grep -qF "the board's last column" &&
printf '%s' "$ref" | grep -qF 'attention band' &&
printf '%s' "$ref" | grep -qF 'Machine strip' &&
printf '%s' "$ref" | grep -qF 'collapse switch' &&
printf '%s' "$ref" | grep -qF 'theme switch' &&
printf '%s' "$ref" | grep -qF '`Ready to build`' &&
printf '%s' "$ref" | grep -qF '`Needs a decision`' &&
printf '%s' "$ref" | grep -qF 'Its files are grouped' &&
printf '%s' "$ref" | grep -qF '`FAIL→PASS`' &&
printf '%s' "$machine" | grep -qF "The board's Machine strip" &&
printf '%s' "$machine" | grep -qF 'Waiting on others' &&
printf '%s' "$machine" | grep -qF 'Gate queue · N' &&
printf '%s' "$readme" | grep -qF 'Machine strip' &&
printf '%s' "$readme" | grep -qF 'Waiting on others' &&
! printf '%s' "$readme" | grep -qF 'the board shows it as a strip' &&
printf '%s' "$features" | grep -qF '**`attention band`**' &&
printf '%s' "$features" | grep -qF '**`Machine strip`**'
```
