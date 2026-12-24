# Rework report: 546, round 1's kept changes

Both kept changes are done, in two test files only. No code, docs, `plan.md` or `checks.md` changed, and there is still no `notes.md`.

- **KEPT C1, `tests/test_release_units.py`:** `test_release_one_unit` has its own `@pytest.mark.portable` again, and the new test above it keeps one too. Run with `-m portable`, both are now selected and pass.
- **KEPT C2, `tests/test_metrics.py`:** `test_a_wrapped_line_opening_with_an_id_is_its_items_own_text` is marked `@pytest.mark.portable`, and all three shapes run under that mark.

**Not added:** the case copied from the real 048 spec. Your prompt quotes it from the reviewer, but `verified.md` keeps "only the mark", because the existing test already covers R18 and the 048 line shows no defect. If you want it anyway, it is one more test.

**Same mistake elsewhere:** C1 came from my inserting a test between a mark and its function. I compared the decorators of every test function in the changed test files against `HEAD`, and no other existing test lost a mark. The only two that differ are parameter lists I changed on purpose, in `tests/test_autopilot.py` and `tests/test_train.py`.

No broken runs were needed this round, since neither change touches what a test asserts. R18's broken run from the last report still stands. I didn't rerun the whole suite.

## Evidence

```
$ uv run --group dev pytest -q -m portable tests/test_release_units.py::test_release_one_unit tests/test_release_units.py::test_the_next_major_release_is_shown_once_for_the_repo tests/test_metrics.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own_text
$ uv run --group dev ruff check tests/test_release_units.py tests/test_metrics.py && uv run --group dev ruff format --check tests/test_release_units.py tests/test_metrics.py
```
