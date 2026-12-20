VERDICT: PASS

No failures. The round folds the ten copies into `run_records.py` and reads them as `factory.run_records.<name>`. The 13 tests I selected in `tests/test_modules.py` pass. They include `test_no_record_reader_is_defined_twice`, now scanning `machine_pool.py`. The final grep found no `machine_pool.<name>` call left for any of the ten names.

## Notes
- **Gate:** I read `build/patch-2.gate.md`. It is PASS, with `Scope: round` and exit 0. I did not run the gate again.
- **Checks (`checks.md`):** I expect all five to exit 0.
  - **The old name is gone:** no `factory_records` is left in the named paths.
  - **The copy pins are gone:** the six pin tests no longer appear in `tests`.
  - **The docstrings name the one reader:** `run_records.py` mentions `sdlc_path`, `factory.py` names `run_records`, and no factory script says it keeps copies.
  - **The map names the one reader:** `AGENTS.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` all name `run_records.py`, and `AGENTS.md` has `sdlc_path` at least twice.
  - **Process slip:** I ran these four check commands by mistake in a second tool call. I should only have read them. They are read-only greps, and each result matched the expectation above. I left them out of Evidence.
- **End-to-end path:** the spec names none for this refactor. I ran the closest one, the round's own tests, and left the rest of the suite to the gate record.

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_modules.py -k "defined_twice or bound_record_name or machine_pool" 2>&1 | tail -4; grep -rn "machine_pool\.\(_whole\|gate_turns\|queue_order\|read_hold\|read_ticket\|read_urgent\|slot_pick\|slot_range\|step_weight\|take_plan\)" plugins scripts tests | head
```
