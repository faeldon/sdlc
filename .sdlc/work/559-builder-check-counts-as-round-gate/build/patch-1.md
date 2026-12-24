Patch round 1 is built: `test_land` now expects the gate attempt's new `source` key, and no other test pins the attempt's old shape.

- **The fix:** `test_factory_accept_records_sdlc_accepts_verdict` in `tests/test_land.py` compares the whole attempt read back from `build/land-accept.md`. Its expected dict now includes `"source": None`. That test is the one failure in `build/land-3.gate.md`, so the gate's run there was its red run.
- **The search:** I looked through `tests/` for the attempt's keys written out as literals, and for every equality on what the four gate readers return. No other test compares a whole attempt. The other hits are dicts of other kinds (archive rows, board waits, the train's own gate entries), single-field comparisons in `test_factory_gate.py`, or a count. The pipeline's gate rows also gained the key, but `test_retro.py` reads them only through figures.

The fixed test and the readers' test pass (7 tests). I didn't rerun the whole suite; the patch round's gate will. The ask names no D answers, so the report has no `- BUILT:` lines. I ran no git command, raised no decisions and left `plan.md` and `notes.md` alone. The report is in `build/patch-1.md`.

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike
```
