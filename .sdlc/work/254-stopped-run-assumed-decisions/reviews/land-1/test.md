VERDICT: PASS

I found no changes needed to the tests. All 12 requirements have a test that fails without them.

## Notes
- **Gate record:** `build/land-1.gate.md` doesn't exist. I read `build/round-1.gate.md` instead, which ends `✔ Validation passed`. The landing round said it ran only `tests/test_base_ci.py` and `tests/test_findings.py` (94 tests) after resolving the `ship_question` conflicts.
- **Run:** `uv run --group dev pytest -q tests/test_ship_ledger.py tests/test_preflight.py tests/test_modules.py tests/test_skills.py -n auto` gave 666 passed. These cover the files the conflict resolution touched. They give a green result on the merged tree.
- **R1, R3:** `test_preflight_reads_the_ledger_s_open_lines`, `test_preflight_s_decisions_part_is_empty_without_a_ledger` and `test_preflight_refuses_an_open_blocking_line` cover them.
- **R2:** the `test_ship_branches_condition` rows cover the open default, the open blocking line and the all-ticked ledger. `test_preflight_names_assumed_md_for_a_stopped_run` covers the stopped run with and without a `decision.md`.
- **R4, R5, R6:** `test_ship_question_confirms_each_open_default`, `test_ship_question_names_a_changed_default` (the singular and plural clauses, a repeated `--changed`), the changed-id refusal test, `test_ship_preview_lists_each_assumed_decision` and `test_preview_refuses_question_only_flags_but_changed` cover them.
- **R7, R8:** `tests/test_ship_ledger.py` covers them. It has the refusal-then-ship test, the garbled-box test, the exact-landing-tick test, the blocking-or-unknown-id test, the rerun test and the command-line `--confirmed` test.
- **R9:** `test_sub_lines_is_the_factorys` and the `RECORD_NAMES` additions pin the copies.
- **R10:** `test_a_change_without_a_ledger_ships_as_before` covers it.
- **R11:** no `plugins/factory` change appears in the diff.
- **R12:** `test_ship_s_assumed_branch_confirms_and_changes_by_the_script` plus the two updated ship tests cover it.
- **`checks.md`:** the change has none, and I expect none, because every requirement is covered by tests.
