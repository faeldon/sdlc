VERDICT: PASS

## Notes

All five changes kept from round 1 were made. The security-relevant one is the fix to the unvouched `runs/unrecorded` rewrite.

**What I checked**
- **`plugins/factory/scripts/evidence.py:196–226`**: `_note_unrecorded()` now works out `trusted` before it rewrites the note. The note counts as trusted when it is absent, when the ledger vouches for it, or when it had lines and every line belonged to this reply. It vouches the rewrite only in those cases, so a note that was present and unvouched stays unvouched and keeps stopping every reply (`unrecorded()` → `UNRECORDED_FORGED`). This is the fix round 1 asked for, and the docstring states the rule.
- **The new tests:** `test_a_tampered_note_stays_a_stop_after_another_replys_run`, `test_an_unrecorded_note_with_a_line_deleted_is_a_stop` and `test_a_note_the_script_rewrote_is_still_read` cover R4.
  - `test_a_fix_list_that_cant_be_vouched_is_never_written` covers R3: `_vouch` raises, the ask still opens round 1, no `land-1.untracked` is written, and `--commit` refuses `stray.txt` without amending.
  - `test_resolve_continue_refuses_when_status_cant_be_read` covers R12: the exact refusal, the rebase still under way, the conflict still unstaged.
  - `test_conflict_markers_outside_a_train_keep_their_words` covers R8: `sdlc.py resolve 001 --continue` and `--abort` are present, `eject` is absent.
- **Test runs:** I ran the three evidence tests (kept for R4) and `test_a_failed_record_files_the_reply_and_is_named` (`-k`), and separately the three named land and train tests. All 7 pass. The gate record `build/round-2.gate.md` is PASS (`./check.sh`, exit 0).

**Medium (one gap left by the exception):** `evidence.py:211`. Allowing `(bool(old) and not lines)` lets one hand edit still clear another reply's stop. Take a vouched note holding `round-1: …` and `round-2: …`. If someone deletes only the `round-1` line, the note holds just round-2's line, unvouched. When round-2's next run is recorded, `trusted` is true, the empty note is vouched, and `unrecorded(round-1)` returns None.
- **Why it isn't High:** it needs someone to edit the file in the worktree. A builder or resolver session that does it is already stopped through `session_edits()` (the vouched `runs/edited.md`), and the judging agents have no Write. So the way left open is a person editing by hand.
- **Possible fix:** in the exception, also check that every line of the old note is in the last vouched version (ledger hash), or trust it only when the old note is exactly one line. Either keeps `test_a_failed_record_files_the_reply_and_is_named` working.
- **Not open to an injection:** the rewritten line goes through `_own_folder()` and `_placeholders()`, so an OSError's path doesn't leak into the note.

**Done well:** an unvouched note that fails to rewrite still stops the reply (the write is unvouched, not skipped). The `--ask` list is never written unvouched, so a forged list can't widen what `--commit` accepts. And a `git status` that can't be read now refuses instead of reading as an empty listing.

- NIT: plugins/factory/scripts/landing.py:1202: the refusal now says "grep (ugrep)", which still names ugrep for a GNU or BSD grep user; "this grep option" would be neutral, as R13 intended {docs S low}
