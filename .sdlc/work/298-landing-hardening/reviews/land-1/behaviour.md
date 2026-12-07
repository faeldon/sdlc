VERDICT: PASS

## Notes

**The rebased change**
- The behaviour I exercised still matches the spec after the rebase.
- The spec names no single end-to-end command. Its live check, a wrapped `- RECOVER:` line on a real train, is left to the person after landing.
- I ran the closest paths: the named tests for R1–R13 (72 passed) and a scratch script against the built `landing.py`.
- The script showed:
  - The bare recovery line and both wrapped shapes read as the same item.
  - A wrapped line with no way back is quoted as written.
  - Eight brace groups give 256 paths, while nine and twenty give `None`.
  - The grep refusal reads "makes grep (ugrep) …".
- The whole suite's result for this round is the gate record, `build/land-1.gate.md`, which is green. I did not run the suite again.

**checks.md**
- The change folder has no `checks.md`, so there are no acceptance checks to predict.

**Worktree**
- `git status` after my runs lists only files under the change's folder: run records, the land-1 gate and evidence records, and `reviews/land-1/`.

**This reply**
- The script reported that my earlier session had not run the scratch script command. I ran all three commands below again in this session, unpiped.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_a_recover_line_in_backticks_counts_as_written tests/test_land.py::test_a_wrapped_recover_line_ends_the_item_above_and_is_quoted_as_written tests/test_land.py::test_a_recover_subject_with_too_many_brace_paths_is_none tests/test_land.py::test_a_fix_reads_an_untracked_list_it_didnt_write_as_none tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_land.py::test_conflict_markers_outside_a_train_keep_their_words tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_evidence_record.py::test_an_unrecorded_note_with_a_line_deleted_is_a_stop tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run tests/test_evidence_record.py::test_a_note_the_script_rewrote_is_still_read tests/test_factory_edits.py::test_a_builder_that_deletes_an_unrecorded_line_is_stopped tests/test_train.py::test_conflict_stages_keep_each_sides_mode tests/test_train.py::test_a_replay_never_writes_through_a_symlink tests/test_train.py::test_a_sed_backup_refusal_quotes_each_path tests/test_train.py::test_resolve_continue_reads_status_once tests/test_train.py::test_resolve_continue_refuses_when_status_cant_be_read tests/test_train.py::test_a_train_stop_has_a_plain_line_over_its_raw_text tests/test_train.py::test_read_only_command
$ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python "$TMPDIR/b298land/e2e.py" "$PWD" "$TMPDIR/b298land"
$ git status --short
