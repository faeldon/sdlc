VERDICT: PASS

Every requirement R1–R13 has a test that fails without the change. I found nothing that needs rework.

## Notes

- **Gate record** (`build/round-1.gate.md`): attempt 1 failed with `1 failed, 4546 passed, 30 skipped`. The failure was `tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses` ("drop the argument"). Attempt 2 is `Verdict: PASS` and the record's top line is `GATE: PASS`.
- **My run:** I ran `uv run --group dev pytest -q -n 4 tests/test_factory_depth.py -k "docs or max_runs"` in the foreground. Result: `12 passed`.
- **Coverage map:**
  - R1: `test_a_light_run_whose_last_round_keeps_only_a_doc_edit_gets_one_more_round`.
  - R2: the parametrized `test_a_light_run_whose_last_round_keeps_a_code_edit_exhausts`. It covers code, doc-and-code, test and the change's own folder.
  - R3: `test_a_full_run_s_last_round_never_gets_a_docs_round`.
  - R4: `test_no_docs_round_when_light_rounds_equal_full_rounds`.
  - R5: `test_the_docs_round_s_own_kept_change_exhausts`.
  - R6: `test_the_docs_round_is_reviewed_by_the_docs_reviewer_alone`. It checks `missing == ["docs"]` and that the depth stays light.
  - R7: `test_a_docs_round_that_strays_from_the_docs_turns_the_run_full`, in the stray-delta and no-snapshot cases.
  - R8: `test_the_docs_round_is_gated`.
  - R9: `test_the_docs_round_rework_prompt_names_only_doc_paths`, plus the `rework-docs` prompt case in `tests/test_prompts.py`.
  - R10: `test_the_docs_round_raises_the_limit_by_one`. It checks both `verdicts` and `runs/step.md`.
  - R11: the updated question and preview assertions, plus the new omission test.
  - R13: `test_readme_names_the_docs_round`.
- **Real boundaries:** the tests build real git repos, snapshots and review files, with no mocks between the change's own functions.
- **Checks:** there is no `checks.md` in this change, and none is needed.
- NIT: tests/test_factory_depth.py:933: `test_a_light_run_with_its_docs_round_stays_within_max_runs` is arithmetic over `max_runs()` and the constants. It never drives a run, so it would only fail if the formula or `GATE_FIXES` changed. That is acceptable, since the spec itself defines R12 as a count. {tests S low}
