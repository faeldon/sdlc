VERDICT: PASS

No `- CHANGE:` lines.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec names no command a person would run. I ran the closest path, which is the change's own tests. The autopilot end-to-end test, `test_autopilot_run_lands_a_seed_through_real_subprocesses`, got an added assertion that the committed `session-start.jsonl` holds one row per new session. I didn't run it. It is part of the suite, which the gate record covers: `build/round-1.gate.md` is PASS with `Scope: round`, and the landing's own gate is `land-1.gate.md`.
- I didn't rerun the gate.

## Evidence
I read the diff against 55ff7af. In `factory.py`, `_append_ledger()` now splits into `_records_locked()`, a context manager that keeps the same lock file, wait and OSError. `_ledger_append_held()` does the append itself. `record_session_start()` now does these steps under that lock:
1. It reads the file.
2. It raises OSError if the file exists but isn't `vouched_text()`.
3. It appends the ledger line without taking the lock again.
4. It replaces the file with `_write_atomic()`.

The ledger line comes before the file write, as the contract requires, and the lock isn't taken twice. `vouched_text` and `_write_atomic` both exist.

I ran the named tests with `pytest tests/test_factory_agent.py -k "session_start or reader_never or lose_no_row or resumed_session_keeps"`: 4 passed in 55s. They cover the following:
- **No lost rows:** 8 threads × 20 calls leave 160 distinct rows, and `vouched()` is true.
- **No torn read:** a reader looping `_unvouched_refusal()` while 4 threads append never gets a refusal, and the file ends with 101 rows.
- **Edited file:** an edited file is still refused. The new re-check test raises OSError and writes nothing, and the existing resumed-session test, which refuses an edited file, stays green.
