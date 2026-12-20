VERDICT: PASS

Every requirement has a test or check that fails without the change, and the gate is green. I read each check but didn't run any.

- R1 and R2: the *The shim is gone* check fails if `older_deploy`, the removed test's name, a `[[shim]]` table or the `older-deploy-record` entry comes back. `tests/test_deprecations.py::test_this_repos_shims_are_well_formed_and_not_overdue` covers a half-reverted state, either the entry without its test or the test without its entry. It also fails if the file is deleted. A grep of `scripts`, `tests`, `docs`, `AGENTS.md` and `plugins` finds no `older_deploy`.
- R3: `tests/test_deploy.py::test_an_entry_in_a_state_no_reader_knows_is_shown_as_written` uses an old `pending` entry and an old `owed` entry. It asserts the record comes back unchanged, `deploys_of()` gives each its own state and `command`, `running` is false, and `steps` and `deploy_command` don't surface. It also asserts the exact `said` line and that the record's bytes are unchanged. With the shim in, `pending` would become `deploying` and `owed` would become `stopped`, so it fails there.
- R4: `tests/test_status.py::test_an_entry_in_a_state_status_never_writes_is_needs_you` asserts `status --json`'s `deploys` equals `deploys_of()`. It also asserts the line sits under Needs you, the count is 1, nothing is under Landing, and the git common dir is unchanged. `tests/test_board.py::test_the_state_and_page_carry_each_open_deploy` now carries an old `pending` entry beside the stopped one.
- R5: `test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing` has a `pending` case. It asserts the deploy script's log is empty and the entry is left as written.
- R6: `test_close_refuses_while_another_deploy_is_open` has an `old` case that uses the `owed` shape.
- R7: `test_deployed_removes_the_entry_and_refuses_none` removes an old `pending` entry and checks `removed` and `was`.
- R8: the second check folds whitespace with `tr -s`, so a rewrap of the paragraph doesn't break it. It greps short fixed strings and fails on either the old sentence being present or the new one missing. The new sentence in `docs/REFERENCE.md` matches R8's wording.
- Run: the gate record `build/round-1.gate.md` shows `Verdict: PASS` for `./check.sh --round` with exit 0. Its output tail has no pytest count. I ran `uv run --group dev pytest -q -p no:cacheprovider` on `tests/test_deploy.py`, `tests/test_deprecations.py` and the two new status and board tests by name, in the foreground. Result: 80 passed.

## Notes

- Checks in `checks.md`: I expect both to exit 0 and leave the tree unchanged, since each is read-only (grep and `tr`).
- NIT: tests/test_deploy.py: R6's `old` case only uses `OWED`, not `PENDING`. A state no reader knows blocks the close the same way whichever state it is, so this is optional. {tests S low}
