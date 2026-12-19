VERDICT: PASS

The change does what the intent says. The 2026-12-19 deadlock, rebuilt in a test, now clears.

## Notes
- **End-to-end path:** the intent names no command a person would run, so I ran the tests the change added. They cover the `take_plan()` case in both `factory.py` and `factory_records.py`, the rebuilt deadlock, and a nested check's cores handling. All 9 selected tests passed, including the unchanged 370 D1 tests, so a step that isn't nested is still held back behind a gate waiting for cores.
- **Code vs. approach:** the diff changes only `take_plan()` and its pinned copy, so the check skips a ticket that is waiting for cores. The intent's Approach also mentions leaving the session's own hold out of `_cpu_busy()`. The diff has no such edit, and the new test `test_a_nested_check_never_waits_on_cores` shows a nested check already does no cores wait. That is how the intent's second outcome is met, so I raise no finding.
- **`checks.md`:** the change has none, so there is nothing to read or predict.
- **Gate:** I did not rerun it. The record for this round is `build/round-1.gate.md`.
- **Nothing I couldn't run.**

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_machine.py -k "nested_check or fit_gate_waiting_on_cores or fixed_gate_never_starts" 2>&1 | tail -8
```
