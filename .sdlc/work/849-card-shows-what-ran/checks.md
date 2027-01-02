# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The card names no command the person doesn't run

849 R11 removed the line naming `train --run`, which only putting the line back could undo.

```sh
grep -czE 'train[[:space:]]+--run[[:space:]]+takes[[:space:]]+each[[:space:]]+step' scripts/board.html | grep -qx 0
grep -czE 'train[[:space:]]+--run[[:space:]]+takes[[:space:]]+each[[:space:]]+step' scripts/board.py | grep -qx 0
```

## REFERENCE.md says what the card draws

849 R14's words in the board's paragraphs, which only rewriting them away could remove.

```sh
grep -qzE '`✗[[:space:]]+gate`' docs/REFERENCE.md
grep -qzE 'then[[:space:]]+P<k>' docs/REFERENCE.md
grep -qzE 'landing[[:space:]]+<dur>' docs/REFERENCE.md
grep -czE 'train[[:space:]]+--run[[:space:]]+takes[[:space:]]+each[[:space:]]+step' docs/REFERENCE.md | grep -qx 0
```
