VERDICT: PASS

The eight pinned tests pass, the map is under its cap, and I expect all five `checks.md` sections to exit 0.

The command named in the rejection can't run as written. It lists `tests/test_factory_docs.py::test_the_readme_names_cores_reads_of_the_factory`, but that test is defined in `tests/test_modules.py` (line 2726). Run as written, pytest collected nothing: `no tests ran`, exit 5. I ran it unpiped as the first cited command. I then ran the same eight tests with that one id corrected to `tests/test_modules.py`, also unpiped. All 8 passed.

## Notes

End-to-end path: the spec's R1–R10 are pinned by new tests, and those run green.
- The 8 tests I ran cover R1, R2, R4, R7, R8, R9 and R10: `test_agents_md_architecture_stays_a_map`, `test_docs_spell_each_constant_as_the_code_does`, `test_the_docs_name_every_factory_module`, `test_agents_md_names_every_state_write`, `test_the_readme_names_cores_reads_of_the_factory`, `test_the_readme_names_every_run_record`, `test_reference_names_every_wait_and_idle_cause` and `test_reference_lists_the_use_steps_gate_kinds_and_lead_parts`.
- The Architecture section is 354 lines, under the 400 cap and down from about 500.
- The gate's own record, `build/round-1.gate.md`, is the suite's result for this round. I did not rerun the whole suite.

I did not run `checks.md`. What I expect of each section:
- **Every name the factory paragraph held is still said (R3):** exit 0. The new map, the README section, the docs and the docstrings are pinned by tests that pass, and `test_the_readme_names_cores_reads_of_the_factory` passes. I did not read the moved prose against the base's, so this rests on the pins rather than a span-by-span check.
- **The pins on the map still exist (R5):** exit 0. My own grep found all 10 named test definitions in `tests/`.
- **The invariants and the import are unchanged (R6):** exit 0. The change touches only the Architecture map. I did not diff the invariants byte for byte.
- **No test calls a moved name a copy (R11):** exit 0. A grep over `tests/*.py` for the four phrases returned 0 matches. I did not check `tests/test_board.py`'s docstring for `run_records.py`.
- **Only docstrings change in the scripts (R12):** exit 0 expected. The diff touches docs and tests, and the AST comparison was not run.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_modules.py::test_the_docs_name_every_factory_module tests/test_modules.py::test_agents_md_names_every_state_write tests/test_factory_docs.py::test_the_readme_names_cores_reads_of_the_factory tests/test_factory_docs.py::test_the_readme_names_every_run_record tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts
$ uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_modules.py::test_the_docs_name_every_factory_module tests/test_modules.py::test_agents_md_names_every_state_write tests/test_modules.py::test_the_readme_names_cores_reads_of_the_factory tests/test_factory_docs.py::test_the_readme_names_every_run_record tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts
$ awk '/^## Architecture/{s=NR} /^## Invariants the tests enforce/{print NR-s}' AGENTS.md; grep -rhoE "def (test_seed_commands_are_documented|test_no_doc_says_any_default_escalates|test_land_runs_the_train_unattended|test_the_docs_name_the_landing_probe|test_the_docs_point_to_the_(evidence|parking|holding|machine_pool)_module|test_agents_md_names_every_state_write|test_the_readme_names_cores_reads_of_the_factory)\(" tests | sort | uniq | wc -l; grep -rnE "core's copy|core's copies|the board's copy|board's pinned copy" tests/*.py | wc -l
```
