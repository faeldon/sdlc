VERDICT: CHANGES

- CHANGE: tests/test_static_gate.py: two of the intent's guards have no test that fails when `conftest.py`'s wiring is removed. The intent says "the guard fails on a planted `tmp_path` test in the set", and "each id exists" is named as a guard too. `test_offenders_names_a_test_that_takes_a_fixture` and `test_missing_names_an_id_nothing_collected` call the `static_gate` helpers directly with stand-in items. If `_keep_static` stopped calling `missing()` or `offenders()` (or raising on them), both tests would still pass. The builder says the same: "No test proves that `conftest.py` actually calls the two refusal checks". Add end-to-end tests. Run a real `pytest --static --collect-only -p <plugin>`, where a small plugin module under `tests/` or a `tmp_path` on `PYTHONPATH` sets `static_gate.STATIC` to (a) the real set plus a nonexistent id, and (b) the real set plus a test that takes `tmp_path`. Assert exit 4 and that stderr names the id or test. A refusal that fires on the real set is already caught by `test_static_collects_exactly_the_set`.

## Notes

- NIT: tests/test_static_gate.py:41: the 5 s budget is checked against pytest's own time under whatever load the gate has; the set takes about 1.6–2.5 s here, so a loaded shared machine could trip it {tests S low}
- NIT: tests/conftest.py:177: `pytest_ignore_collect` returns True for every file the set doesn't name, so `--static --collect-only` on a named test file gives no hint that other files were skipped. A one-line comment would say so {docs S low}

What is covered:
- **Static step in `check.sh`:**
  - `test_check_runs_every_step_in_order`, `test_check_stops_at_a_red_step[static]` and the remote tests with `[STATIC, HELPER]` fail if the step is removed or reordered.
  - `test_check_remote_hands_a_red_static_step_back` covers exit 75, the printed line, no helper started, and the helper starting when static is green. It covers the round, full and failed forms.
- **`--static` keeps exactly the set:** `test_static_collects_exactly_the_set` covers this.
- **`--static` with another selection:** `test_static_with_another_selection_is_a_usage_error` covers `--static` beside `--round`, `--rest` and `--failed`.
- **The set runs in under 5 s:** `test_the_set_passes_within_its_budget` covers this.
- **The set is named in one place:** it is in `tests/static_gate.py`.
- **The gate record:** `build/round-1.gate.md` says `GATE: PASS` for `./check.sh --round --remote`, Scope round, exit 0.
- **`checks.md`:** none exists, and none is needed.
- **Tests run:** none by me. I relied on the gate record and the builder's reported runs, and the claims I read in the report and gate record were consistent with each other. The one count I read is the builder's `pytest -q -n 4 tests/test_round_gate.py tests/test_static_gate.py tests/test_feature_map.py`: 92 passed.
