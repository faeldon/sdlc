# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## `_wrong()` takes `(text, run)` and `_judged()` calls it so

Only putting the unused `role` parameter back could fail it.

```sh
grep -q '^def _wrong(text: str, run: Run) -> str | None:$' plugins/factory/scripts/evidence.py && grep -q 'wrong := _wrong(part or command, run):' plugins/factory/scripts/evidence.py && ! grep -q '_wrong(.*role' plugins/factory/scripts/evidence.py
```

## The evidence note says whose replies are checked against the record

Only rewording the note back could fail it.

```sh
python3 -c 'import ast, sys; t = ast.parse(open("plugins/factory/scripts/evidence.py").read()); n = [ast.literal_eval(a.value) for a in t.body if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", "") == "EVIDENCE_NOTE"][0]; sys.exit(0 if "A builder\x27s or a resolver\x27s reply cites commands in its `## Evidence`, and the script checks each against this record\x27s last run of it; a behaviour reviewer\x27s record is judged alone, by what it ran." in n and n.endswith("Never edited: `land` refuses a record it didn\x27t write.") else 1)'
```
