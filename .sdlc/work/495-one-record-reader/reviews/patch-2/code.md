VERDICT: PASS

I found no problems in the fold. I read the diff and the builder's report. I did not run any tests. I used the round's gate record, `build/patch-2.gate.md`, which shows PASS.

## Notes
- `read_hold` and `read_ticket` in `run_records.py` match the deleted `machine_pool.py` bodies. The shapes are the same, apart from the `run_records.` prefix on the constants the old copies named. Only the docstrings changed.
- All the other deleted definitions (`step_weight`, `gate_turns`, `slot_range`, `slot_pick`, `take_plan`, `read_urgent`, `queue_order`) also moved to `run_records.py` with their logic unchanged.
- Every call site in `machine_pool.py` and `factory.py` now goes through `run_records`. A grep finds no `machine_pool.<moved name>` left in `plugins`, `scripts` or `tests`.
- Putting `machine_pool.py` in `FACTORY_SIDE` means `test_no_record_reader_is_defined_twice` now scans it. The builder showed that test failing on the ten pairs before the fold and passing after.
- Done well: the builder turned the "both copies agree" tests into one table test, `test_a_ticket_reads_only_when_every_field_holds`. The builder also showed that test failing when `read_ticket` was loosened.
- `machine_pool.py:1067`: `outside_pressure` calls `factory.run_records._whole`, a private name in another module. Making it public or keeping a local one-line check would be cleaner. This is a nit only.
- NIT: plugins/factory/scripts/machine_pool.py:1067: `_whole` is reached across a module boundary by its private name; rename it `whole` in `run_records.py`, or inline the check {refactor S low}
