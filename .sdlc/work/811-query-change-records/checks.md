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

## The readers are reused

R3: the module reads every record through `run_records.py`'s readers and spells none of a gate
record's own lines; only an edit that parses a record in the module again could fail it.

```sh
grep -qF 'records.read_gate_attempts(' scripts/change_records.py
grep -qF 'records.parse_costs(' scripts/change_records.py
grep -cF '## Attempt' scripts/change_records.py | grep -qx 0
grep -cF 'Verdict:' scripts/change_records.py | grep -qx 0
```

## Records asks first

R17: `records` runs a query the model writes, so it stays out of `READ_ONLY` (and so out of
`ALLOW_RULES`, built from it) and out of every skill; only adding it there could fail this.

```sh
grep -qF 'ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]' scripts/sdlc.py
grep -qzE 'READ_ONLY = \(([^)]|[[:space:]])*"status"' scripts/sdlc.py
grep -czE 'READ_ONLY = \(([^)]|[[:space:]])*"records"' scripts/sdlc.py | grep -qx 0
grep -rhoF 'sdlc.py records' skills plugins/factory/skills | grep -c . | grep -qx 0
```

## The docs name it

R18: the reference names the command, its file and the guards key; only a deletion of that text
could fail it.

```sh
grep -qzE 'sdlc\.py[[:space:]]+records' docs/REFERENCE.md
grep -qF 'sdlc-records.sqlite' docs/REFERENCE.md
grep -qF 'retro.guards' docs/REFERENCE.md
```
