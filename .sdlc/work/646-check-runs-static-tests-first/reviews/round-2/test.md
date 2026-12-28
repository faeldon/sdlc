VERDICT: PASS

The kept change from round 1 is made. `tests/test_static_gate.py::test_static_refuses_a_set_naming_a_missing_or_fixture_taking_test` runs a real `pytest --static --collect-only` with a plugin that adds one id to `static_gate.STATIC`. It has two cases:
- **`missing`:** the id is `tests/test_skills.py::test_no_such_test_here`.
- **`takes-tmp_path`:** the id is `tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing`, which takes `tmp_path` (line 306).

Each case asserts exit 4 and that stderr names the planted id. If `_keep_static` stopped calling `missing()` or `offenders()`, the run would exit 0 and both cases would fail. I ran them: 2 passed.

## Notes
- The gate record `build/round-2.gate.md` is PASS (`./check.sh --round --remote`, Scope: round, attempt 1). I did not run the gate or the whole suite.
- The tests that were already there still cover the other parts:
  - `test_static_collects_exactly_the_set` checks the set itself.
  - `test_the_set_passes_within_its_budget` checks the 5 s budget.
  - `test_static_with_another_selection_is_a_usage_error` checks that `--static` can't be combined with `--round`, `--rest` or `--failed`.
  - The two helper unit tests (`offenders`, `missing`) remain.
- There is no `checks.md` in the build folder I listed, so there is no acceptance check to review.
- Test command I ran: `uv run --group dev pytest tests/test_static_gate.py -q -k refuses`, which gave 2 passed.
- NIT: tests/test_static_gate.py:41: the 5 s budget is checked against pytest's own time under whatever load the gate has; the set takes about 1.6–2.5 s here, so a loaded shared machine could trip it {tests S low}
- NIT: tests/conftest.py:177: `pytest_ignore_collect` returns True for every file the set doesn't name, so `--static --collect-only` on a named test file gives no hint that other files were skipped. A one-line comment would say so {docs S low}
