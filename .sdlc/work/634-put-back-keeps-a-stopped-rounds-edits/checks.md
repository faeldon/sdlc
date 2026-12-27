# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## A put-back's account names a stopped round's edits

R10: the factory README says a running or stopped round's edits come back uncommitted or the
put-back refuses naming them, and the 614 R11 test's docstring no longer says such a change is
never put back; only rewording either back could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A running or stopped round'"'"'s edits, and anything else uncommitted outside the change'"'"'s folder, come back uncommitted on that commit, never committed' &&
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'the refusal names each path for you to keep or discard' &&
! grep -qF 'a change whose round left edits is never put back' tests/test_train.py
```
