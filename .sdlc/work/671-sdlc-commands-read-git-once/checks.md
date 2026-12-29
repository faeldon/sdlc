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

## No new cache, no closing edit, no test lost

R11: the change hands values down within one command and keeps nothing past it, so only an edit
outside its reach, a module-level name bound to an empty container, or a test removed could fail
this.

```sh
git diff --quiet "$SDLC_BASE" -- tests/in_process.py scripts/closing.py plugins/factory/
git diff "$SDLC_BASE" -- scripts/sdlc.py scripts/board.py | grep -cE '^\+[A-Za-z_][A-Za-z0-9_]*(:[^=]*)? *= *(\{\}|\[\]|set\(\)|dict\(\))' | grep -qx 0
git diff "$SDLC_BASE" -- tests/ | grep -oE '^-[[:space:]]*def test_[A-Za-z0-9_]+' | grep -oE 'test_[A-Za-z0-9_]+' | while read -r name; do grep -rqE "def $name\(" tests/ || exit 1; done
```

## The train's bound fell

R12: `TRAIN_GIT_BOUND` was measured again after the change and set to that count, below the 547
it was; only raising it back could fail this.

```sh
grep -qE '^TRAIN_GIT_BOUND = ([0-9]{1,2}|[1-4][0-9]{2}|5[0-3][0-9]|54[0-6])$' tests/test_train.py
```
