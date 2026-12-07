VERDICT: PASS

## Notes

**The kept changes are all made**
- **`runs/unrecorded` (code and behaviour):** a truncated note stays unvouched after another reply's run is recorded, and both replies still stop with "isn't a record the script wrote". The new test for this passes.
- **R3, R8 and R12 tests:** all three exist and pass.

**The end-to-end path**
- The spec names no single command a person runs. Its live check (a wrapped `- RECOVER:` line on a real train) is left to the person after landing.
- I ran the closest paths: a scratch-repo script driving the evidence note, and 11 named tests.
- The whole suite's result is the round 2 gate record, `build/round-2.gate.md`, which is green.

**One edge left in the fix, not raised as a change**
- A tampered note can still become trusted again in one sequence. After the tampering, a second reply records, then fails, then records again. The note then holds only that reply's line, so it is vouched again, and the first reply no longer stops. The last step of my script shows this.
- It comes from the exception last round's kept change asked for ("every line was this reply's own"). It needs a hand edit and more runs of another reply while every reply is already stopped.
- The stop's own advice, "remove it, then rerun", clears the note in the same way.

**checks.md**
- The change folder has no `checks.md`, so there are no acceptance checks to predict.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python "$TMPDIR/b298r2/repro.py" "$PWD" "$TMPDIR/b298r2"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run tests/test_evidence_record.py::test_an_unrecorded_note_with_a_line_deleted_is_a_stop tests/test_evidence_record.py::test_a_note_the_script_rewrote_is_still_read tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_land.py::test_a_fix_reads_an_untracked_list_it_didnt_write_as_none tests/test_land.py::test_conflict_markers_outside_a_train_keep_their_words tests/test_train.py::test_resolve_continue_refuses_when_status_cant_be_read tests/test_train.py::test_resolve_continue_reads_status_once tests/test_land.py::test_a_recover_line_in_backticks_counts_as_written tests/test_factory_edits.py::test_a_builder_that_deletes_an_unrecorded_line_is_stopped
