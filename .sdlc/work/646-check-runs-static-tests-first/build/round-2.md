I've added the end-to-end test the reviewers asked for, and the full check passed (exit 0). The remote gate's budget is still spent, so it ran here.

**The kept change (C1):** the new test is `test_static_refuses_a_set_naming_a_missing_or_fixture_taking_test` in `tests/test_static_gate.py`. It writes a small plugin into `tmp_path` that adds one id to `static_gate.STATIC`, then runs a real `pytest -p plant_static --static --collect-only`. It has two cases:
- **`missing`:** the added id is a test that doesn't exist (`tests/test_skills.py::test_no_such_test_here`).
- **`takes-tmp_path`:** the added id is a real test that takes `tmp_path` (`tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing`).

Both cases check for exit 4 and that stderr names the planted id. `_pytest()` now accepts an `env`, which the test uses to put `tmp_path` on `PYTHONPATH`.

**Proof it can fail:** I broke both refusal calls in `conftest.py`'s `_keep_static` with Edit, appending `[:0]` to `missing(items)` and to `offenders(kept)`. Both cases went red on `assert 0 == 4`. Each case can only fail through its own check: the missing id is never collected, so the fixture check never sees it, and the `tmp_path` test is collected, so the missing-id check passes. I put both calls back with Edit, and the tests went green again.

No new decisions this round. `- UNTESTABLE: none`

## Evidence

- With the refusals broken, `pytest -q -p no:cacheprovider tests/test_static_gate.py -k refuses_a_set` gave 2 failed (`assert 0 == 4`). Restored, it gave 2 passed.
- `pytest -q -p no:cacheprovider tests/test_static_gate.py`: 9 passed.
- `ruff check tests`: clean. I also ran `ruff format` on the test file.
- `factory.py check 646`: exit 0. It ended on "✔ Validation passed", with the warning that remote gates fall back to this machine until 2027-01-01.
