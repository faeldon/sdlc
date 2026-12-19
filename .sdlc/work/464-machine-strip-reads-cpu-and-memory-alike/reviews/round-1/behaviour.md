VERDICT: PASS

## Notes

- **End-to-end path:** the spec has no command a person runs, apart from the board look in its Verification section, which needs a browser. I ran the nearest paths: the new reading on this macOS machine, and the spec's `real_memory and portable` figures test.
  - `memory_figures()` returned real figures. They are 28.06 GB wanted of 34.36 GB, a ratio of about 0.82×, with parts `in_use`, `compressed`, `compressor` and `swapped`, and `critical` False. This matches R1 and R2: whole bytes, the parts listed, and `critical` from the pressure level.
  - The `real_memory and portable` figures test passed (2 passed).
- **Gate:** the gate record `build/round-1.gate.md` is PASS (Scope: round, exit 0, tree unchanged). I did not rerun the gate.
- **checks.md:** it has one section, "The docs no longer quote the old strip". I read it and did not run it. I grepped `plugins/factory/MACHINE.md`, `docs/REFERENCE.md` and `scripts/board.html` for `mem ok`, `cpu 11.7/10` and `mem ok · 3m ago`, and found none. I expect the check to exit 0.
- **Not run:** the board look in the spec's Verification (bar under the last cell at 10 and 18 slots, and when the window narrows) needs a browser. That is a person's check, not a requirement's. I did not run `board`, and the node tests for `machineLine()` and `status` are covered by the gate's record.

## Evidence

```
$ uv run --quiet --python 3.12 python - <<'E'
import importlib.util
s=importlib.util.spec_from_file_location("f","plugins/factory/scripts/factory.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
print(m.memory_figures())
E
$ uv run --group dev pytest -q -m "real_memory and portable" -k figures -p no:cacheprovider
```
