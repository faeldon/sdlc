VERDICT: PASS

I read the diff, the spec and the gate record. I ran no test and no check. The gate record is `build/round-1.gate.md`: `Verdict: PASS`, `Scope: round`, exit 0, 282 s, tree unchanged.

## Notes

**Requirement to test map**
- R1 is `test_agents_md_architecture_stays_a_map` in `tests/test_feature_map.py`. It checks the 30-line block limit and the 400-line section limit, and its failure message names the longest block's lead and its length.
- R2 is `test_the_docs_name_every_factory_module` in `tests/test_modules.py`. It globs `plugins/factory/scripts/*.py` and requires each name in both `AGENTS.md` and the README's `## Mechanism`. A new module fails it until both docs name it.
- R4 is two tests. `test_agents_md_names_every_state_write` keeps the *Updates* half. `test_the_readme_names_cores_reads_of_the_factory` requires the new `###` section under `## Mechanism`, all 16 names the spec lists, and the pointer to the heading in the factory paragraph.
- R5: the pinned tests are still defined. `test_no_doc_says_any_default_escalates` now reads the README's Mechanism for the READY-decision phrase, so the pin moved with the text and was not weakened.
- R7 is `test_reference_names_every_wait_and_idle_cause`. It uses set equality against `metrics.READY_CAUSES` and `metrics.IDLE_CAUSES`, and ordered equality against `retro.READY_SPLIT` and `retro.IDLE_SPLIT`. Both fail on a count-only paragraph.
- R8 is `test_reference_lists_the_use_steps_gate_kinds_and_lead_parts`. It compares ordered lists against `USE_STEPS`, `LANDED_GATES` and `LEAD_PARTS`, and finds each paragraph by a fixed phrase, so a rewrap doesn't break it.
- R9 is `test_the_readme_names_every_run_record`. It reads the constants off `run_records` and asserts more than 10 were found, so a glob that matched nothing would fail.
- R10 is `test_docs_spell_each_constant_as_the_code_does`. It checks module-prefixed names against that module's own text. Its exceptions are in one dict with a reason for each, and a second assert fails if a script spells an excepted name, so no exception outlives its reason.
- R11: the stale "core's copy" prose is reworded in the touched test files, and `checks.md` has the grep section for it.
- R3, R5's grep, R6, R11 and R12 are acceptance checks in `checks.md`. I judge each sound.
  - Each builds from the base branch's text.
  - Each fails on the loss it guards against.
  - Each leaves the tree unchanged.
  - R3 squeezes whitespace before matching, so a rewrap can't break it.
  - R12 compares ASTs with docstrings stripped.
- I expect all five checks to pass against the tree as it stands.

**Not independently verified:** whether the moved prose still says each rule in its new home. The spec leaves that to the docs review.

- NIT: tests/test_metrics.py:2800: `_fields` reads only spans of lowercase letters, so a future cause name with an underscore or a digit would be silently missed by the R7 test {tests S low}
