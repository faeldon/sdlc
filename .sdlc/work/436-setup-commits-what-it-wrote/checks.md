# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Setup's docs say it commits its own paths

Only a deliberate revert of the docs' wording would bring back "setup never commits" or drop the
command from the maps, so the check pins the words rather than the suite.

```sh
! grep -q 'it never commits' skills/setup/SKILL.md &&
! grep -q 'commits nothing' skills/setup/SKILL.md &&
! grep -q 'The human commits' skills/setup/SKILL.md &&
! tr -s '[:space:]' ' ' < README.md | grep -qF 'never commits: it ends by printing' &&
awk '/^\*\*Taking a release\*\*/,/^\*\*How a release is noticed/' docs/REFERENCE.md | grep -q 'setup-commit' &&
grep -E '^ *setup\["/sdlc:setup' docs/PROCESS.md | grep -q 'setup-commit'
```
