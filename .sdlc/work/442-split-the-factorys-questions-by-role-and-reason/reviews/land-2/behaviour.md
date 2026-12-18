VERDICT: PASS

The fix is what the person asked for. In `tests/test_factory_decisions.py`, `test_a_reason_changes_no_stop_hold_or_signal` now drops the `head` key from each `_verdicts()` reading before it compares the two runs. The commit-dependent `head` is the only thing left out. The `decisions` output, the rest of the verdicts and the landing signals are still compared. The with-reasons and without-reasons ledgers are still checked as before.

I ran the one named test and it passed.

## Notes
- **`checks.md`, "Reasons are taught and described":** I expect it to pass. It greps the eight agent prompts, the factory README, `factory.py`'s docstring and `docs/REFERENCE.md` for the reason wording. This round's fix touches only the test file, so none of those texts changed after the earlier rounds. I did not run it.
- I did not run the gate. Its result is in `build/land-2.gate.md`, which I did not read. I ran only the one named test.

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_a_reason_changes_no_stop_hold_or_signal
```
