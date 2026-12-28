VERDICT: PASS

The change does what the intent says. No `spec.md` exists, because this is Tier 1. I used the Approach and Outcome as the spec.

## Notes
- `checks.md`: there is none, so there is nothing to read or run.
- The gate record `build/round-1.gate.md` shows `GATE: PASS` (`Scope: round`, attempt 1). I did not run the gate again.
- The intent leaves two points open. The change took the recommended answer to both: it re-checks `vouched_text` under the lock, and it leaves `cmd_open_seed`'s vouch-after-move order alone. Neither needs a decision.
- I did not run the 8-thread × 20-call stress test more than once. The one run passed, and I did not repeat it to measure how often it would have failed before the fix.

## Evidence
I read the diff against the merge base. It touches `factory.py` and two test files.

- **Lock:** `_records_locked()` is a context manager split out of `_append_ledger()`. It uses the same lock file, wait and OSError as before.
- **Ledger append:** `_ledger_append_held()` appends without taking the lock again, so the nested-lock hang the Approach warned about cannot happen.
- **Session starts:** `record_session_start()` now does these steps under the lock:
  - It reads the file.
  - If the file exists and `vouched_text()` is false, it raises OSError and writes nothing.
  - It appends the ledger line for the new text.
  - It replaces the file with `_write_atomic()`.
- **Order:** the vouch comes before the write, and a reader without the lock sees only whole versions. The row, ledger line and file format are unchanged.
- **Helpers:** `vouched_text` and `_write_atomic` already exist, and `contextmanager` is already imported at the top of the script.

I ran the new and related tests with `SDLC_CPUS=2`.
- `tests/test_factory_agent.py -k "session_start or unvouched or edited"`: 5 passed. This includes the existing refusal test for an edited file.
- The three new tests, run by name, all passed:
  - `test_session_starts_recorded_at_once_lose_no_row`
  - `test_a_reader_never_refuses_session_starts_being_written`
  - `test_a_session_start_is_never_added_to_an_edited_file`
- `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses`: 1 passed in 15s. This is the end-to-end path. Its new assertion checks that the committed `runs/session-start.jsonl` holds one row per session role, with unique session ids.
