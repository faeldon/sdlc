Round 2 is done: the R4 bug both reviewers found is fixed, and every kept test and the nit are added. The six test files the spec names pass (519 passed, 1 skipped), and lint and format are clean. The work is still uncommitted in the worktree.

**The R4 bug.** `_note_unrecorded()` now leaves a `runs/unrecorded` note the ledger doesn't vouch for unvouched when it rewrites it. A hand-edited note therefore stays a stop after another reply's run is recorded. The one exception is the one the reviewer proposed: if every line in the old note was the recorded reply's own (its vouch had failed), that reply's next recorded run replaces the note and vouches it again.

The new test, `test_a_tampered_note_stays_a_stop_after_another_replys_run` in `tests/test_evidence_record.py`, covers both cases. It failed before the fix, at its "a tampered note is never vouched again" check. `test_a_failed_record_files_the_reply_and_is_named` still passes unchanged.

**Kept changes, one line each:**
- **code, `evidence.py:204` (tampered note becomes trusted):** fixed as above, with the reviewer's exception and the requested test.
- **behaviour, `evidence.py:213` (same fault):** the same fix and test.
- **test, R3 (an unvouched list is never written):** added `test_a_fix_list_that_cant_be_vouched_is_never_written` (`tests/test_land.py`). With `_vouch` refusing, `--ask` still opens round 1 and writes no `build/land-1.untracked`; `--commit` then refuses `stray.txt` and amends nothing.
- **test, R12 (a failed status read refuses):** added `test_resolve_continue_refuses_when_status_cant_be_read` (`tests/test_train.py`). It gets the "git status failed in the change's worktree" refusal, the rebase is still under way and `README.md` is still unmerged.
- **test, R8 (words unchanged outside a train):** added `test_conflict_markers_outside_a_train_keep_their_words` (`tests/test_land.py`). The plain line names `sdlc.py resolve 001 --continue` and `--abort`, and neither `eject` nor `factory.py resolve`.
- **nit, `test_land.py:3887`:** covered by the R3 test above.

I put the R12 mutant the reviewer named (`entries = _status_entries(root) or []`) and an always-on train wording into `landing.py` temporarily. Both new tests failed on them, and I then restored the file.

`plan.md` lists the round's fix and its new tests. Nothing was added to `notes.md`. I raised no decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_land.py tests/test_train.py tests/test_evidence_record.py tests/test_factory_edits.py tests/test_modules.py tests/test_records_ledger.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
