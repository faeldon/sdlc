ACCEPT: FAIL

## Attempt 1

Held: The six run under the line: `out=$(mktemp -d) && uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --junitxml="$out/six.xml" tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call >/dev/null; uv run --quiet --group dev python -c ' import sys, xml.etree.ElementTree as ET cases = {c.get("name"): c for c in ET.parse(sys.argv[1]).iter("testcase")} bad = [] for name in sys.argv[2:]: c = cases.get(name) if c is None or any(c.find(t) is not None for t in ("skipped", "failure", "error")): bad.append(name + ": missing, skipped or failed") elif float(c.get("time")) > 10: bad.append(name + ": " + c.get("time") + " s") print("\n".join(bad)) sys.exit(1 if bad else 0) ' "$out/six.xml" test_the_architecture_block_stays_small_however_large_the_repo test_a_register_only_move_lands_with_no_new_gate test_train_run_cancels_between_steps test_unchanged_checks_run_as_stacked_without_a_stop test_each_landing_step_opens_one_memo_for_its_call` isn't read-only: `$` outside single quotes
Build: 3600504b14014e9c
By: precheck

- held: The six run under the line: `out=$(mktemp -d) && uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --junitxml="$out/six.xml" tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call >/dev/null; uv run --quiet --group dev python -c ' import sys, xml.etree.ElementTree as ET cases = {c.get("name"): c for c in ET.parse(sys.argv[1]).iter("testcase")} bad = [] for name in sys.argv[2:]: c = cases.get(name) if c is None or any(c.find(t) is not None for t in ("skipped", "failure", "error")): bad.append(name + ": missing, skipped or failed") elif float(c.get("time")) > 10: bad.append(name + ": " + c.get("time") + " s") print("\n".join(bad)) sys.exit(1 if bad else 0) ' "$out/six.xml" test_the_architecture_block_stays_small_however_large_the_repo test_a_register_only_move_lands_with_no_new_gate test_train_run_cancels_between_steps test_unchanged_checks_run_as_stacked_without_a_stop test_each_landing_step_opens_one_memo_for_its_call` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 3600504b14014e9c

- The six run under the line: exit 0, passed
    (no output)
- What the six prove: exit 0, passed
    (no output)
- The ten are touched: exit 0, passed
    (no output)
- Each file is accounted for: exit 0, passed
    (no output)
- Every removed test is covered: exit 0, passed
    (no output)
- No portable mark is lost: exit 0, passed
    (no output)
- Cited tests still exist: exit 0, passed
    (no output)
- Tests only: exit 0, passed
    (no output)

## Attempt 3

Verdict: FAIL
Build: 91ef2742da9d1063
By: train

- The six run under the line: exit 0, passed
    (no output)
- What the six prove: exit 0, passed
    (no output)
- The ten are touched: exit 0, passed
    (no output)
- Each file is accounted for: exit 0, passed
    (no output)
- Every removed test is covered: exit 1, failed
    unaccounted: test_start_reports_what_a_change_waits_on
- No portable mark is lost: exit 0, passed
    (no output)
- Cited tests still exist: exit 1, failed
    (no output)
- Tests only: exit 1, failed
    (no output)
