VERDICT: PASS

## Notes

All five kept changes for tests were made, and the nit handed to the builder was too.

- **R5's order:** `test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop` covers it. I1 is named by both a built and a dropped change. I2 and I3 are built changes that the doc now strikes Dropped or no longer holds. All three expect `done`.
- **Open change at `stage: dropped` (D2):** I4 in the same test expects `dropped`, with that change.
- **`I` lines with no heading (R8):** the third parametrize case of `test_an_older_retrospective_s_intents_are_unmeasured_once` expects one row and no "intent titles" line in `missing`.
- **R9's wording:** `test_the_report_counts_the_proposed_intents` asserts `intents 1 of 2`.
- **R12's stop:** `test_intent_skill_writes_proposed` now asserts the "name it and stop" sentence.
- **Same-title nit:** change `006-same-title` both names I5 and shares its title, and the test asserts no row has `same_title`.

Every requirement, R1 to R13, has a test that would fail without it. The change has no `checks.md`, so there was no check to judge.

**The run:** `build/round-2.gate.md` reads `Verdict: PASS`, `Exit: 0`, `Scope: round` (`./round-check.sh`). Its last 80 lines show only plugin validation, so it gives no test count. The landing's gate runs the whole suite.

I ran these named tests in the foreground, with `11 passed in 77.31s`:

`uv run --group dev pytest -q tests/test_retro.py::test_follow_through_scores_the_proposed_intents tests/test_retro.py::test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once tests/test_retro.py::test_the_report_counts_the_proposed_intents tests/test_retro.py::test_the_template_itself_holds_no_items tests/test_retro.py::test_the_templates_example_parses_to_its_ids tests/test_retro.py::test_reference_describes_every_follow_through_kind tests/test_skills.py::test_intent_skill_writes_proposed tests/test_skills.py::test_retro_skill_records_intent_titles 2>&1 | tail -20`
