The review's one KEPT change is done: the new test now runs the `chromium` fixture itself. The full gate (`factory.py check 653`) exited 0 after the last edit: 11,034 passed, 94 skipped.

**What changed:** `test_a_missing_browser_fails_where_it_is_required` in `tests/test_board_browser.py` now calls the fixture's own function (`chromium.__wrapped__()`; `__wrapped__` works on the installed pytest 9.1.1). It runs in two forms:
- **No library:** `playwright` is set to `None` in `sys.modules`, so the fixture's import fails.
- **No Chromium:** a small stand-in `playwright` (`_no_executable()`) whose launch raises the "Executable doesn't exist" error.

In each form the test sets `SDLC_BROWSER` to `required`, unset, empty and `no`. It asserts that `required` fails the test and the other three skip it, with the same reason text each time. This replaces the round-1 test that only called the `_missing` helper, since driving the fixture covers the helper too. No other code changed.

**Breaking it on purpose:** I put both of the fixture's calls back to `pytest.skip(...)`, as they were before this change. The no-library case went red on its assertion: `('Skipped', …) == ('Failed', …)`. So did the no-Chromium case. I restored both with Edit, and the file's tests ran green again (24 passed).

- KEPT C1 (R4 tested only through `_missing`): done. The test now goes through the `chromium` fixture's own function, for both the failed import and the "Executable doesn't exist" launch, and each case fails if the fixture's call goes back to `pytest.skip`.

The round-1 `- PERSON:` step and the two `[default]` decisions still stand as raised; this round raises no new decisions.

## Evidence

`uv run --group dev pytest -q tests/test_board_browser.py -k "missing_browser or drawer_holds_focus"`: 3 passed. With both fixture calls changed back to `pytest.skip`, `-k missing_browser`: 2 failed, `[no-library]` and `[no-chromium]`, each on its `('Skipped', …) == ('Failed', …)` assertion. After restoring: `ruff check` and `ruff format --check` on the file were clean, and `pytest -q -n 4 tests/test_board_browser.py` gave 24 passed. `factory.py check 653`, the last command run: exit 0, 11034 passed and 94 skipped, then "Validation passed" from each `claude plugin validate`.
