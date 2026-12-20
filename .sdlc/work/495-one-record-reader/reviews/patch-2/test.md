VERDICT: PASS

R2 is covered. The ten copies are gone from `machine_pool.py`, and no `machine_pool.<name>` reference to them is left. `FACTORY_SIDE` now holds `MACHINE_PY`, so `test_no_record_reader_is_defined_twice` scans it. I did not run that test or any other. The suite result below is the gate's.

- **Gate:** `build/patch-2.gate.md` is `GATE: PASS`. It ran `./check.sh --round` with `Scope: round`, exit 0, 236.6 s. I did not read its test count.
- **The two-copy tests:** each of the 15 tests that ran on both copies now runs once, on `run_records`. Each one that checked real behaviour still checks it.
- **The ticket test:** `test_the_queue_copies_are_the_factorys` became `test_a_ticket_reads_only_when_every_field_holds`. The old test compared the module with itself. The new one asserts a fixed answer for each ticket shape, for the urgent marks and for the queue order, so it can fail. The builder reports making it fail by letting `read_ticket` accept `urgent`.
- **R5:** the builder reports the scan failed with exactly the ten `('machine_pool.py', <name>)` pairs before the fold and passed after.
- **Test removed:** `test_the_weight_copies_are_the_factorys` no longer exists, which is right, since it would compare `run_records` with itself.
- **Moved test:** `test_every_bound_record_name_exists` now reaches `MACHINE_PY` through `FACTORY_SIDE` rather than by a separate entry in its list.
- **`checks.md`:** I did not read it or run any check.

## Notes
- Covered well: the single-reader form of the weight, queue, ticket and slot-pick tests, and the docstring and `FACTORY_SIDE` pins.
- I did not read the full `test_machine.py` diff, the `run_records.py` docstring edits or the `factory.py` and `sdlc.py` edits. I relied on the gate and the grep for the removed names.
