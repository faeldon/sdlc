VERDICT: PASS

Every requirement R1–R9 still has a test that fails without it. The rebase's conflict resolution kept both sides in `tests/test_prompts.py` and `tests/test_factory_decisions.py`. The diff shows no test lost or weakened.

## Notes

- **Requirement coverage:**
  - R1: `test_a_decided_line_carries_the_version_approved`.
  - R2: `test_a_versioned_line_reads_as_today_for_every_reader`.
  - R3: `test_a_kept_default_with_a_version_is_still_kept`.
  - R4: `test_a_decided_version_reaches_the_builders_prompt`.
  - R5: `test_every_builder_prompt_names_the_approved_versions` and `test_a_ledger_with_no_version_sends_todays_prompt`.
  - R6: `test_a_report_naming_another_version_is_a_mismatch`, four cases.
  - R7: `test_a_version_mismatch_reaches_one_reviewer_as_a_change`.
  - R8: the existing prompt-file test, with three new recorded copies in `tests/prompts/`.
  - R9: `test_the_version_line_is_named_where_it_is_read`.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS`. There is no `land-1.gate.md`, and I did not run the whole suite.
- **Tests run:** `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py -n auto` gave 211 passed. These are the two files the landing conflicts touched.
- **Checks:** there is no `checks.md`, and none is needed.
- NIT: tests/test_factory_decisions.py: no test uses two-digit rounds, so the `round-10` before `round-2` sort guard in `version_mismatches()` could be removed without a failure. Add a case with `round-2.md` and `round-10.md` {tests S low}
- NIT: tests/test_prompts.py: the `(state.get("answered") or state)["reviewers"]` path in `_task_prompt()`'s review branch is never exercised, so a reviewer could be told twice or not at all in that state unnoticed {tests S med}
