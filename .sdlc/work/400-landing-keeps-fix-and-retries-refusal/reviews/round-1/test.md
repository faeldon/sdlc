VERDICT: PASS

I found no requirement without a test that would fail without it, and no test that can't fail.

## Notes

**Requirement coverage**
- R1: `test_a_put_back_takes_a_landing_fixs_documents_with_its_code`.
- R2: `test_a_put_back_carries_its_fix`, parametrized on eject and stop and on the fix done or not yet reached.
- R3: `test_land_check_shows_a_carried_fix_and_is_never_clear`, `test_a_carried_fix_it_cant_vouch_for_is_none` (parametrized on the ledger and on a ticked line) and `test_the_question_names_a_carried_fix_only_with_one`.
- R4: `test_train_begin_stores_a_carried_fix_and_a_given_fix_replaces_it` and `test_train_begin_refuses_a_carried_fix_not_by_person`, the second parametrized on `--by auto` and `--by autopilot`.
- R5: `test_an_ejected_fix_is_made_again_at_the_next_landing`, end to end with the fake `claude`.
- R6: `test_autopilot_holds_a_change_carrying_a_fix`.
- R7: `test_a_refusal_records_its_worktree_print`.
- R8: `test_a_refusal_whose_cause_is_removed_resumes_at_its_step`, `test_a_refused_commit_whose_stray_is_removed_commits` and `test_a_refusal_with_nothing_changed_stays_an_eject_naming_it`. They replace `test_train_run_stops_at_a_refusal`.
- R9: `test_a_gate_or_review_fault_is_never_retried`, parametrized on the cause.
- R10: `test_a_retried_resolution_runs_only_resolve_continue`. It checks both that a fresh stack still runs the resolver and that the retry runs `resolve --continue` alone.
- R11: `test_a_refusal_with_no_print_stays_an_eject`, parametrized on how the print is missing.
- R12: `test_a_fix_to_the_changes_own_documents_is_a_fix` has a `spec.md` case. `grep -n "spec.md" plugins/factory/scripts/landing.py` shows no `FIX_DOCS` entry for it.
- R13 and R14: `checks.md` has two sections. Each is a single `sh` block of `grep -qF` or `grep -qE` calls over whitespace-squeezed text, so a rewrap of the prose can't break them. They change no files and would fail on a revert of the doc edits. I didn't run them.
- R15: the gate record (`build/round-1.gate.md`) says `GATE: PASS`, with `./check.sh` at exit 0.

**Run**
`uv run --group dev pytest -q -n 2 --dist worksteal tests/test_train.py -k "carries_its_fix or ejected_fix_is_made or refusal or retried or put_back" tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none tests/test_autopilot.py::test_autopilot_holds_a_change_carrying_a_fix` gave 18 passed. I ran only these named tests, not the suite.

- NIT: tests/test_train.py:3027: R5 says `land-fix --commit` also removes the carried file on `FIX: ALREADY MADE`. The end-to-end test only covers the case where the fix is made, and the existing already-made test (`test_a_train_fix_already_made_goes_on_to_the_gate`) has no carried file. Add a carried-then-already-made case that asserts the file is gone after the next record amend. {tests S med}
