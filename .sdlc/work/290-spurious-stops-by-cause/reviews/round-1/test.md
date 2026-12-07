VERDICT: PASS

The tests cover every requirement, and each one can fail. The gate record is green.

## Notes

- **R1, R2:** `test_a_mend_records_its_cause_beside_its_line` covers a build mend, a reask and a failed session. `test_a_landing_mend_records_its_cause_beside_its_line` in `tests/test_land.py` covers the landing mend and reask, with the exact `runs/mended` text asserted.
- **R3, R4:** `test_each_mend_cause_comes_from_its_own_stop` is parametrised over every cause but `other`. It builds each problem through the real constructors. `test_a_mend_cause_of_no_known_shape_is_other` covers `other`. The `read-cited` case covers R4.
- **R5, R6, R7, R11:** `test_autonomy_counts_read_each_mend_cause`, `test_retro_autonomy_names_stops_by_cause` and `test_autonomy_text_names_stops_by_cause` cover the counts and the line's order. The `spurious_stops` whole-dict assertion now includes `by_cause` and `by_role`. `test_the_reference_names_stops_by_cause` checks the docs.
- **R8:** the two names are in `RECORD_NAMES` and in the shared-name set in `tests/test_modules.py`.
- **R9:** the `test_factory_depth.py` assertion now says the brief holds no `cat .sdlc/work`, no "in a shell" before "A file you read", and no "cite it as you ran it". The brief diff matches the spec.
- **R10:** `test_mend_causes_decide_nothing` feeds `runs/mend-causes` a garbled file and compares `verdicts`' JSON with and without it. A `\bMEND_CAUSES\b` source check sits beside it. A grep of `plugins/factory/scripts/` outside `factory.py` finds nothing.
- **Gate:** `build/round-1.gate.md` reads `GATE: PASS` for `./check.sh`, exit 0. I ran no tests myself, and the record's test count is beyond the 30 lines I read.
- **`checks.md`:** the change has none.

- NIT: tests/test_retro.py: `test_autonomy_text_names_stops_by_cause` asserts the line's wording, which the spec's example words differently ("by cause: …" against the code's "by cause, a mend with two counted under each: …"). Both are consistent with R7, so only the pinned text needs to stay in step {tests S low}
