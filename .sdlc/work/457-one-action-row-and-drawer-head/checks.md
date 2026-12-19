# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Docs name the action row

R16: REFERENCE.md's board paragraph says what the board now shows (the action row, the Yours
section), and no longer the `escalated: answered` badge or a card's `next:` line; only a revert of
the docs could bring the old words back.

```sh
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Yours section' &&
  tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'action row' &&
  ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'escalated: answered' &&
  ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`next:` line' &&
  grep -qF 'action row' docs/FEATURES.md &&
  grep -qF 'Yours section' docs/FEATURES.md &&
  ! tr -s '[:space:]' ' ' < scripts/board.py | grep -qF "card's \`needs you:\` line"
```
