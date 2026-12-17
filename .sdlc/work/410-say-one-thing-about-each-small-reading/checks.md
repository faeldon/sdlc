# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Docs read a missing serves: line as no problem

R7: only a revert of the rewording could bring back a sentence calling a missing `serves:` line a
problem or required, or take away REFERENCE.md's new one.

```sh
! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'reports a missing line' &&
! tr -s '[:space:]' ' ' < skills/setup/SKILL.md | grep -qF 'for a missing `serves:` line' &&
! tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'every open change needs a `serves:` line' &&
! grep -qF 'owes no `serves:` line' scripts/sdlc.py &&
! grep -qF 'serves: missing' scripts/sdlc.py &&
! tr -s '[:space:]' ' ' < scripts/retro.py | grep -qF '(`unlinked`, from before the doc)' &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'with no line reads as serving no outcome' &&
tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'with none reads as serving no outcome'
```
