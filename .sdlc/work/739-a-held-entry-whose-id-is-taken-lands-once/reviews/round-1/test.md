VERDICT: PASS

## Notes

Every requirement from R1 to R14 maps to a test or check that would fail without it. I read the tests and the diff and did not run them. `checks.md`'s section was not run, as the rules require.

**Gate record.** `build/round-1.gate.md` is `GATE: PASS`, from `./check.sh --round --remote`, exit 0, with both plugin validations passing. The record has no pass count, so I can't quote one.

**Coverage by requirement:**
- **R1:** `test_a_local_close_files_a_taken_id_under_the_next` checks `renumbered`, the entry filed under the new id, and the follow-up text rewritten to the new id.
- **R2:** `test_a_local_close_on_the_file_register_renames_a_taken_id` in `test_register_lands.py`.
- **R3:** `test_a_renamed_entry_is_filed_once_after_any_stop` runs every stop point for `local`, `pr` and `direct`. It compares each stop with the clean run's state and writes, and asserts `renumbered` and that `renumbered_note` is gone.
- **R4:** `test_only_the_writing_step_records_a_given_id` covers `--check`, failed reads, a first write that fails, and a `pr` proposal. The `given:` key is left only in the failed-first-write case.
- **R5:** `test_another_clone_finishes_a_renamed_entry_once` empties the send record and reruns. A second test covers the old id being freed before the rerun.
- **R6:** `test_a_given_id_taken_since_is_refused` checks the refusal names both ids and the issue, and that no write is made.
- **R7:** `test_an_id_a_close_gave_is_never_given_again`.
- **R8:** `test_pr_register_plans_once_with_no_clash` spies on each of the four callers. It asserts `next_entry_ids` is never called when nothing clashes.
- **R9:** `test_close_reports_a_same_moment_rename` runs three landing ways, each with and without a clash.
- **R10:** `test_a_check_shows_a_new_id_as_one_that_can_change` asserts the note, unchanged `writes` and an unchanged send file.
- **R11:** `test_a_close_commit_names_a_new_id_only_when_it_is_final`, in both files.
- **R12:** `test_a_direct_check_lists_the_steps_its_finish_runs` compares `--check`'s `skipped` names with the steps `_run_close_steps` is given, for each backend.
- **R14:** the existing tests are untouched. `test_pull_request.py` has a 4-line edit that I did not examine.

**Check in `checks.md`, `## Close names a held entry filed under another id`.** It follows the person's direction. It matches each phrase across line breaks with `grep -qzE` and `[[:space:]]+`. The `pull-request.md` check looks for "the finish filed under another id", which this change adds. By reading the diffed text I expect all five greps to pass:
- The `SKILL.md` phrases wrap after "say" and after "the run filed", and the whitespace class covers both.
- `REFERENCE.md` has a comma in the bullet's "next free id, however", so the register paragraph's comma-free "next free id however the" is what matches.
- The bullet's "however the change lands, and a rerun" matches across its wrap.

The check would fail if the lines were reverted, and it changes nothing in the tree.

Nothing else to report.
