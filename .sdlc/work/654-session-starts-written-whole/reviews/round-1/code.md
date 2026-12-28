VERDICT: PASS

The change meets all four outcomes in the intent. The gate record, `build/round-1.gate.md`, is `GATE: PASS`.

- **Lock and atomic write.** `record_session_start()` now holds `_records_locked(root)` across its read, vouch check, ledger append and write. It appends the ledger line with `_ledger_append_held()`, which doesn't take the lock again, so it avoids the self-deadlock the intent warned about. Then it replaces the file whole with `_write_atomic()`. The ledger line is written first, so a reader without the lock only ever sees a vouched version.
- **Re-check under the lock.** An existing file that isn't `vouched_text(...)` raises `OSError` and writes nothing. This is the intent's recommended answer to its first open question.
- **Failure to lock.** `_records_locked()` keeps the original lock file, wait and `OSError`. `_append_ledger()` is now just the lock plus the append.

I did not run any tests myself. I read the gate record and the diff.

- **Lost rows:** `test_session_starts_recorded_at_once_lose_no_row` runs 8 threads × 20 calls and checks for 160 unique rows and `vouched()` true.
- **Torn reads:** `test_a_reader_never_refuses_session_starts_being_written` loops `_unvouched_refusal()` against 4 writers and expects no refusals.
- **Edited file:** `test_a_session_start_is_never_added_to_an_edited_file` checks that an edited file raises `OSError` and is left as it was.
- **Autopilot:** `test_autopilot_run_lands_a_seed_through_real_subprocesses` now checks that the committed `session-start.jsonl` has one row per session.
- **Row written under the lock:** the intent asked for a test that pins the row being written because `_vouch()` would deadlock. The 160-row test covers this, since it would find no rows if the write were silently skipped.

## Notes
- NIT: plugins/factory/scripts/factory.py:6392: the `path.is_file()` check is made twice, once for `before` and once for the vouch test. Folding them into one `exists` variable would read more cleanly. {style S low}
- Done well: the lock is split into a context manager rather than copied, the not-reentrant caveat is written into its docstring, and the tests use threads against the real ledger.
- I didn't check the Windows lock import path. The diff leaves the existing `_lock` and `_unlock` calls where they were.
