VERDICT: PASS

## Notes

- NIT: [correctness] plugins/factory/scripts/evidence.py:212: the "every line was this reply's own" exception can't tell a failed vouch from a hand edit that deleted only other replies' lines. In that case this reply's next recorded run empties the note and vouches it. This needs two failed writes and an edit made outside a builder or resolver session (`WATCHED` stops those), and last round's fix asked for this exception, so it doesn't block. {robustness S low}

**Kept changes, all made**
- **Tampered note (code and behaviour findings):** `_note_unrecorded()` no longer vouches a rewrite of an unvouched note, apart from the stated exception. `test_a_tampered_note_stays_a_stop_after_another_replys_run` covers both the stop surviving and the exception.
- **R3, list that can't be vouched:** `test_a_fix_list_that_cant_be_vouched_is_never_written` covers it, which also does the nit handed to the builder.
- **R12, failed status read:** `test_resolve_continue_refuses_when_status_cant_be_read` checks the refusal, that nothing was staged and that the rebase is still under way.
- **R8, words outside a train:** `test_conflict_markers_outside_a_train_keep_their_words` covers it.

**Done well:** the new tests check state on disk (the ledger's vouch, the unmerged index, the unmoved HEAD) as well as the refusal text.

**What I ran**
- `git status` and `git diff` on the four reworked paths, and read the round 2 gate record (`./check.sh`, PASS).
- Seven named tests in the foreground: the four R4 and R5 cases in `tests/test_evidence_record.py` (including `test_a_failed_record_files_the_reply_and_is_named`) and the new R3, R8 and R12 tests. All 7 passed.
- I did not run the gate or the whole suite.
