VERDICT: PASS

I mapped R1–R14 to tests and found no gaps. R15 is the gate's: its record shows `./check.sh` green, with `claude plugin validate --strict` passing. I ran two files, `tests/test_factory_seed.py` and `tests/test_nits.py`, and all 64 tests passed. I did not run the whole suite.

## Notes
- Coverage by requirement:
  - R1, R2, R4, R12: `test_seed_takes_a_group_into_one_folder`, `test_seed_with_worktree_setup_runs_nothing`, `test_discard_removes_only_the_seed_folder`, and the `test_seed_refuses_each_case_writing_nothing` cases. Those cases are `group-unknown`, `group-taken`, `nit-taken`, `nit-claimed-by-line`, `in-another-folder`, `lead-holds-another-group` and `batch-in-group`. I read the cases' setup in the test file; I did not read the full refusal assertions.
  - R3: `test_nits_names_the_change_that_takes_each_on_its_line`, in `tests/test_nits.py`.
  - R5, R7: `test_seed_question_names_every_id_and_the_setup` and `test_seed_start_refuses_a_nit_not_taken_in`.
  - R6, R8, R9: `test_open_seed_refuses_a_setup_or_group_changed_since_shown`, `test_open_seed_writes_a_group_on_idea_fixes_and_closes` and `test_open_seed_refuses_a_group_member_taken_since_shown`.
  - R10: `test_worktree_setup_runs_once_after_new_and_never_before_the_yes` is strong. It checks the marker's absence before the yes, the placeholders, the working directory, and a single run across reruns stopped both before and after setup. `test_a_failed_worktree_setup_is_reported_not_a_stop` covers the failing command.
  - R11: `test_open_seed_refuses_under_autopilot` holds the lock and sets the marker, then asserts that no `_sdlc` calls ran and no `opened` file was written.
  - R13, R14: `test_build_skill_opens_a_group_and_reports_its_setup` and `test_seed_commands_are_documented`.
- `checks.md` does not exist, so there are no acceptance checks to review. Every requirement has a suite test, which is fine.
- Tests run: `uv run --group dev pytest -q tests/test_factory_seed.py tests/test_nits.py -n 4`, 64 passed.
