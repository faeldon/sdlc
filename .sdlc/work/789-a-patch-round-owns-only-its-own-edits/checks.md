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

## A round's ownership in the README

789 R12: the factory README says where a patch round's ownership of an edit comes from, in three
places: the patch-round paragraph (the round's trees, an edit after a round, taking in a stopped
round's edits), the `done` and `stop` rows of the patch-steps table (`DONE-TREE:` for every done
round, `STOP-TREE:`), and the records list's `build/patch-<k>.done.md` entry. Prose only a revert
of the README could lose.

```sh
grep -qzE 'its[[:space:]]+end[[:space:]]+tree' plugins/factory/README.md
grep -qzE 'changed[[:space:]]+after[[:space:]]+it[[:space:]]+ended' plugins/factory/README.md
grep -qzE 'takes[[:space:]]+in[[:space:]]+the[[:space:]]+edits' plugins/factory/README.md
grep -qF '| `done` | nothing: `patch-verdicts --record` wrote its done record, its snapshot and `DONE-TREE:`' plugins/factory/README.md
grep -qF 'with `STOP-TREE:`' plugins/factory/README.md
grep -qzE 'DONE,[[:space:]]+REVIEWED:[[:space:]]+yes[[:space:]]+or[[:space:]]+no[[:space:]]+and[[:space:]]+DONE-TREE:' plugins/factory/README.md
grep -qzE 'STOP,[[:space:]]+WHY:[[:space:]]+and[[:space:]]+STOP-TREE:' plugins/factory/README.md
```
