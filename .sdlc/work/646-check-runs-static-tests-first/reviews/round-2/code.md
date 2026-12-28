VERDICT: PASS

The change kept last round is now made. `test_static_refuses_a_set_naming_a_missing_or_fixture_taking_test` runs a real `pytest --static --collect-only`. A small plugin adds one id to `static_gate.STATIC` first. It runs once with a nonexistent id and once with `test_no_doc_uses_a_retired_phrasing`, which takes `tmp_path`. Each run must exit 4 and name the id on stderr. Only `conftest.py`'s `_keep_static` raises those refusals, so the test fails if its calls to `missing()` or `offenders()` are removed. I ran the two cases and both pass.

## Notes
- NIT: tests/test_static_gate.py:41: `test_the_set_passes_within_its_budget` asserts a wall-clock time (under 5 s) against a roughly 1.5 s run. It could flake on a loaded machine, and the factory runs several builds at once. A looser bound, or a time taken from the in-process run, would be steadier. {robustness S low}
- Done well: the plant is a real plugin on `PYTHONPATH`, and the `_pytest` helper strips stale `SDLC_*` and `PYTEST_*` variables from the child's environment, so the test is hermetic.
- The earlier nit that nothing proves `conftest.py` calls the fixture refusal is resolved.
- I ran only the two `refuses` tests, in the foreground. I didn't read `build/round-N.gate.md` or `build/round-N.evidence.md`.
