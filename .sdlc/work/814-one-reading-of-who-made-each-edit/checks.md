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

## The module is reviewed in depth and named

Only a revert of the config line or the Layout row could fail it: the README's *Mechanism* naming
the module is already held by `test_the_docs_name_every_factory_module`.

```sh
grep -qF '"plugins/factory/scripts/round_edits.py",' .sdlc/config.toml
grep -qF '`plugins/factory/scripts/round_edits.py`' docs/CONTRIBUTING.md
```

## Retired readers

Only a revert that brought a retired reader back, or left a moved one in `landing.py`, could fail
it.

```sh
grep -rcE 'def (_patch_strays|_patch_wrote|patch_snapshot)\(' plugins/factory/scripts/ | grep -v ':0$' | grep -c . | grep -qx 0
grep -rcE '^PATCH_STRAYS\b' plugins/factory/scripts/ | grep -v ':0$' | grep -c . | grep -qx 0
grep -cE '^def (round_owners|unmade_edits|put_back_owners)\(' plugins/factory/scripts/landing.py | grep -qx 0
grep -cE '^def (round_owners|unmade_edits|put_back_owners)\(' plugins/factory/scripts/round_edits.py | grep -qx 3
```
