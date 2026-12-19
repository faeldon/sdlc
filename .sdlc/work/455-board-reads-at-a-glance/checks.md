# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## opened_at lives beside OPENED_FORMAT

The move of one function from `closing.py` into `sdlc.py` (455 R9): only moving it back fails it.

```sh
grep -q '^def opened_at(text: str) -> datetime | None:' scripts/sdlc.py && ! grep -q '^def opened_at' scripts/closing.py && grep -q 'sdlc\.opened_at(text)' scripts/closing.py
```

## The docs say the board's new words

The reference's board paragraphs and the feature map's Landing line (455 R31): only putting the old
words back fails it.

```sh
! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'its base branch and the live status line' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '8 of 10 slots in use (gate 7' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'every ready or waiting idea and bug' && grep -F -- '- **`Landing`**:' docs/FEATURES.md | grep -qF 'being shipped'
```
