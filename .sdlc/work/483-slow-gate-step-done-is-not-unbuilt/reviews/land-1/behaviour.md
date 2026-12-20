VERDICT: PASS

The change does what the intent's Outcome asks. The spec names no end-to-end command, so I ran the closest path: the two new tests, which drive `ask --answered` through `factory.py` and compare core's copy against it.

- A `Before the slow gate:` line answered `done` or `not needed` is skipped by `unbuilt_answers()` and by core's `unbuilt()`. That holds in any case and with the `@ v1` version dropped.
- A line answered in the person's own words, and a plain blocking line answered `done`, still read as changed. A `- BUILT:` line clears them.
- `ask <NNN> --answered` on only the settled lines returns `next: ship` with `unbuilt: []`.
- `tests/test_modules.py` pins the prefix and options in `factory_records.py` to `factory.py`'s by name, and the pin holds.
- The factory README's *Before the slow gate* paragraph carries the new sentence.

## Notes
- **`checks.md`:** the change has none, so there is nothing to read or run.
- **Gate:** I did not rerun it. Its record, `build/land-1.gate.md`, reads `GATE: PASS` with exit 0.
- **Not run:** I did not run the `start --for build` or board paths directly. Both read `unbuilt_answers()` and `unbuilt()`, which the two tests cover.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_decisions.py::test_a_slow_gate_step_answered_done_is_never_unbuilt tests/test_modules.py::test_core_reads_a_slow_gate_step_as_the_factory_does
```
