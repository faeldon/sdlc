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

## Each of the split test files and helper modules is at most 2,600 lines

Only a file put back whole, or grown well past its subject, could fail it: no test in the suite
counts a file's lines.

```sh
wc -l tests/train_helpers.py tests/land_helpers.py tests/test_close_lock.py tests/test_train_gate.py tests/test_train_loop.py tests/test_train_marshal.py tests/test_train_patch.py tests/test_train_resolve.py tests/test_land_question.py tests/test_land_checks.py tests/test_land_base.py
tail -n +2601 tests/train_helpers.py | grep -c '' | grep -qx 0
tail -n +2601 tests/land_helpers.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_close_lock.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_train.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_train_gate.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_train_loop.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_train_marshal.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_train_patch.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_train_resolve.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_land.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_land_question.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_land_checks.py | grep -c '' | grep -qx 0
tail -n +2601 tests/test_land_base.py | grep -c '' | grep -qx 0
```
