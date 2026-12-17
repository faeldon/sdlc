VERDICT: PASS

The change's end-to-end path is the train test file, `tests/test_train.py`. It passes together with `tests/test_records_ledger.py`: 282 passed, 1 skipped.

## Notes
- **`checks.md`:** the change has none, so there are no acceptance checks to read or predict.
- **Old test names:** the first grep returned nothing. None of the old per-test names (`test_a_train_of_three_lands_as_three_closes` and the rest) appear outside `.git` and the work folders. That fits the diff, which rewrites `tests/test_train.py` (639 lines changed) to build each setup once. No stale reference to a removed name is left.
- **Gate:** I read the gate record, `build/round-1.gate.md`, and did not rerun the gate. Attempt 1 failed on `tests/test_surface.py::test_growth_reads_each_release_tag`, where a `git add -A` exited 128 in a temp repo. This change doesn't touch that test. Attempt 2 passed.

## Evidence
```
$ grep -rnE 'test_a_train_of_three_lands_as_three_closes|test_a_stopped_train_puts_every|test_each_landed_change_records|test_a_driven_train_reads_git|test_a_driven_trains_steps|test_a_reading_asks_git|test_a_stopped_trains_rows|test_an_ejection_is_recorded|test_a_fix_the_gate_needs|test_a_gate_ejection_keeps|test_a_driven_train_of_two' --include=* . --exclude-dir=.git --exclude-dir=work
$ grep -E '^(## Attempt|Verdict|Scope)' .sdlc/work/416-train-tests-build-each-setup-once/build/round-1.gate.md
$ uv run --group dev pytest tests/test_train.py tests/test_records_ledger.py -q -n "${SDLC_CPUS:-2}" --dist worksteal
```
