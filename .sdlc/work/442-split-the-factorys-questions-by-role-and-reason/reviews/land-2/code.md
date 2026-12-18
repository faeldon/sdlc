VERDICT: PASS

The round-2 fix is what the person asked for. In `test_a_reason_changes_no_stop_hold_or_signal` (`tests/test_factory_decisions.py:633`), the `_verdicts()` reading now drops its `head` key before the comparison. A comment above the line says why. The `decisions` output and the landing signals are still compared in full. The remaining verdicts keys are still compared too.

I read the rest of the diff only in outline and raised nothing new; earlier rounds already passed that code.

## Notes
- Done well: the fix is one line and removes the dependence on the second each repo was made. It leaves the commits as they are, so the test needs no change to how the repos are built.
- Ran: `uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_a_reason_changes_no_stop_hold_or_signal`. It passed. I did not run the gate.
