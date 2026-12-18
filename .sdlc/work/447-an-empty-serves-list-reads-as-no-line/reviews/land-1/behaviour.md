VERDICT: PASS

The change does what the intent says. A bare `serves:` and `serves: []` are now read as no line. `vet` raises no problem for either, with or without a product doc. A building change stays out of Needs you. The output check reports the missing-line gap. `retro` counts both under `unlinked`, not `none`. The factory's `serving_clause("[]")` still gives `serving no outcome`.

The change adds one reader, `serves_of()`, and uses it in `load_change`, `artifact_gaps` and `_change_record`. It drops the `serves: empty` branch from `serves_errors`.

I found nothing to fix. The unrun intent line is that `serves: none`, outcome lists, unknown ids and mixed `none` kept their parametrized test cases. I read those rows in the diff and ran them as part of the `serves` selection.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- I didn't run the gate or the full suite. The gate record for the landing, `build/land-1.gate.md`, and the round record, `build/round-1.gate.md`, cover them. `round-1.gate.md` shows `GATE: PASS` with exit 0.
- The spec names no command a person would run, so I ran the tests that exercise the path end to end. These are the new tests in `tests/test_sdlc.py`, `tests/test_output_checks.py`, `tests/test_retro.py` and `tests/test_factory_seed.py`.
- The REFERENCE.md edit leaves one very long line where the new sentence was inserted. That is cosmetic.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py -k "serves" tests/test_output_checks.py::test_an_empty_serves_line_is_the_missing_lines_gap tests/test_retro.py::test_an_empty_serves_line_counts_as_unlinked tests/test_factory_seed.py::test_seed_question_names_tier_serving_origin_issue_and_spend 2>&1 | tail -8
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_output_checks.py::test_an_empty_serves_line_is_the_missing_lines_gap tests/test_retro.py::test_an_empty_serves_line_counts_as_unlinked tests/test_factory_seed.py::test_seed_question_names_tier_serving_origin_issue_and_spend 2>&1 | tail -5
```
