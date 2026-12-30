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

## No unreachable floor case

R16: `panel_reading()` reads the floor from `cfg`, so the case for a run whose light panel lacks
the base branch's floor can't be reached and is gone; only putting it back could fail this.

```sh
grep -cF 'REFUSED_UNFLOORED' plugins/factory/scripts/factory.py | grep -qx 0
```

## The README names the new records

R17: the factory README's records table names the moved record and the finished mark, its state
files the decisions lock, and the ledger writers' docstrings no longer say they write with no
lock; only a revert of the docs could fail this.

```sh
grep -qF 'runs/moved.<session>.md' plugins/factory/README.md
grep -qF 'build/round-<N>.finished' plugins/factory/README.md
grep -qF 'sdlc-factory-decisions.lock' plugins/factory/README.md
grep -cF 'rewrites the ledger with no lock' plugins/factory/scripts/factory.py | grep -qx 0
grep -cF 'rewrites `decisions.md` with no lock' plugins/factory/scripts/factory.py | grep -qx 0
```
