`test_a_reason_changes_no_stop_hold_or_signal` no longer depends on the two repos being made in the same second. I took the first option you offered: the test now compares the verdicts readings without their `head`, and leaves the commit dates alone.

- **Why it could fail:** `head` is the short id of the repo's newest commit (`run_state.py:202`), and that id depends on the second each repo was made. Two repos made a second apart gave different `head`s, and the test failed.
- **The change:** one line in `tests/test_factory_decisions.py` drops the `head` key from each `_verdicts()` reading before the comparison, with a comment saying why. Everything else in the verdicts reading is still compared, and so are the `decisions` output and the landing signals.

The test passes, and ruff format and lint are clean on the file. I ran no git command.

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_a_reason_changes_no_stop_hold_or_signal
$ uv run --group dev ruff format --check tests/test_factory_decisions.py && uv run --group dev ruff check tests/test_factory_decisions.py
```
