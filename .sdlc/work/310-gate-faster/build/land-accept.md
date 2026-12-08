ACCEPT: FAIL

## Attempt 1

Held: Slow train tests: `out=$(uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 tests/test_train.py::test_an_ejection_is_recorded_and_amended_in tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop) && echo "$out" | awk '$2 == "call" { sub(/s$/, "", $1); if ($1 + 0 >= 15.0) { print; bad = 1 } } END { exit bad }'` isn't read-only: `$` outside single quotes
Build: ac75a270686a61b6
By: precheck

- held: Slow train tests: `out=$(uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 tests/test_train.py::test_an_ejection_is_recorded_and_amended_in tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop) && echo "$out" | awk '$2 == "call" { sub(/s$/, "", $1); if ($1 + 0 >= 15.0) { print; bad = 1 } } END { exit bad }'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: FAIL
Build: ac75a270686a61b6

- Slow train tests: exit 1, failed
    49.92 call tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes
    47.09 call tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    46.16 call tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest
    38.75 call tests/test_train.py::test_an_ejection_is_recorded_and_amended_in
    33.10 call tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes
    28.08 call tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
- Removed tests are accounted for: exit 0, passed
    (no output)
- Cited tests still exist: exit 0, passed
    (no output)
- Drifted files reviewed: exit 0, passed
    (no output)
- Nothing newly skipped: exit 0, passed
    (no output)
- Gate time recorded: exit 0, passed
    (no output)
