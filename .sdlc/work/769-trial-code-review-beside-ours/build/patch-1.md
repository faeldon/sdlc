Patch round 1 is built: a round where neither reviewer finds anything now counts toward the trial, as you answered D8. The full gate is green (remote run 52870543279, and the plugin validates).

- BUILT: D8: `change_figures()` in `plugins/factory/scripts/trial.py` now counts a change whose record is `FILED` when nothing is pooled. That means our code reviewer said `PASS` and `/code-review` found nothing, so no arbiter answer is owed; it counts with no findings and nothing kept. A round with a finding pooled still waits for the arbiter's answer, as before. The module docstring now states the rule.

I edited only `plugins/factory/scripts/trial.py` (that function and the module docstring) and `tests/test_trial.py`. I ran no git command myself; the tests and the gate run git inside their own scratch repos.

## Test

`test_a_round_where_neither_reviewer_finds_anything_counts` lands two changes, each with a filed record and no arbiter answer:
- `101-clean`: our reviewer said `PASS` and `/code-review` found nothing. It is `counted`, with no findings and nothing kept.
- `102-waits`: our reviewer raised one change. It stays `unsettled`.

The count is 1.

The test failed twice before it went green:
- Written before the code: red on `'unsettled' == 'counted'`.
- With the new rule disabled (`if False and not pooled`): red on the same assertion. I restored it with Edit and reran it green.

## Evidence

- `pytest -q tests/test_trial.py::test_a_round_where_neither_reviewer_finds_anything_counts`: red before the code and red with the rule disabled, both on `assert 'unsettled' == 'counted'`; 1 passed after the restore.
- `pytest -q -n 4 tests/test_trial.py`: 24 passed. With `tests/test_modules.py` added: 264 passed.
- `ruff check` on `trial.py` and `test_trial.py`: clean, after rewrapping two docstring lines that went over 100 characters. `ruff format --check .`: 579 files already formatted.
- Docs search: I grepped the factory README, `docs/` and `trial.py` for wording on when a change counts. Only `trial.py`'s module docstring said it, and it is updated; the README and FEATURES speak only of "30 counted changes", which still holds.
- `factory.py check 769`: exit 0, remote run 52870543279 passed, validation passed.
