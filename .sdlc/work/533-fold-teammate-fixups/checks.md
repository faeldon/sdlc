# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs say a teammate's commits are folded in

R17: prose, so only an edit that takes it out again could fail it. Whole words, since "folder" is in
both files, and only `docs/REFERENCE.md`'s section on it, since the board's section folds cards.

```sh
set -e
landing() { awk '/^### /{on = /^### Landing through a pull request/} on' docs/REFERENCE.md; }
flat() { tr -s '[:space:]' ' '; }
if flat < docs/REFERENCE.md | grep -qF "aren't taken up"; then exit 1; fi
landing | flat | grep -qiwE "fold|folds|folded"
landing | flat | grep -qF "Co-authored-by"
flat < skills/close/pull-request.md | grep -qiwE "fold|folds|folded"
flat < skills/close/pull-request.md | grep -qF "Co-authored-by"
```
