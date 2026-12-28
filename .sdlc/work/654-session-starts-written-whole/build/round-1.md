The fix is built and left uncommitted: sessions that start at the same time now record their starts without losing a row or tearing the file. The new tests and the autopilot test pass, and lint is clean. I did not run the full gate; it runs on the build next.

**What changed** (`plugins/factory/scripts/factory.py`), following the Approach:
- **The lock is its own step now.** The ledger lock is split out of `_append_ledger()` into `_records_locked(root)`, with the same lock file, wait and error. A new `_ledger_append_held()` does the append for a caller that already holds the lock. `_append_ledger()` is now the lock plus the append, and behaves as before.
- **`record_session_start()` runs entirely under the lock.** It reads the file and checks it is vouched again (raising OSError and writing nothing if not). It then appends the ledger line without taking the lock a second time and writes the file with `_write_atomic()`. The docstring now says appends are serialised.
- **Open questions:** on the first, I re-check under the lock, as recommended. On the second, I left `cmd_open_seed`'s vouch-after-move order alone and put it in `notes.md` as an unticked line.

**Tests added**
- `tests/test_factory_agent.py::test_session_starts_recorded_at_once_lose_no_row`: 8 threads × 20 calls leave 160 distinct rows, and the file is vouched. Before the fix it found 20.
- `tests/test_factory_agent.py::test_a_reader_never_refuses_session_starts_being_written`: a loop runs `_unvouched_refusal()` while 4 threads append, and is never refused. Before the fix it got 23 refusals.
- `tests/test_factory_agent.py::test_a_session_start_is_never_added_to_an_edited_file`: a row edited after it was written makes the next call raise OSError and leaves the file as edited.
- `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` now also checks that the committed `runs/session-start.jsonl` holds one row for each new session in the change (builder, the five reviewers, approver), each with its own id.

**Proving the tests can fail** (each break made with Edit and then put back; the diff has none of them):
- I removed the lock (`with nullcontext(_slot_dir(root)) as where:`). The lost-row test went red (`assert (22 == 160)`), and the autopilot test went red on its roles assertion in 2 of 3 runs.
- I swapped `_write_atomic` back to `path.write_text`. The reader test went red on its refusal list in 2 of 2 runs.
- I turned the re-check off (`if False and …`). The edited-file test failed with `DID NOT RAISE OSError`.
- The test that the lock is not taken twice is the lost-row test: a second take would wait 30 seconds and raise, and no row would be written.

**Docs:** `git grep -n "_append_ledger\|record_session_start" -- docs README.md plugins/factory/README.md` found nothing to update.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_factory_agent.py -k "session_starts_recorded_at_once or reader_never_refuses or never_added_to_an_edited"`: before the fix, 3 failed on their assertions. With the fix, the same filter plus `session_start or resume` gave 9 passed.
- `uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses`: 1 passed in each of 3 runs, and 1 more after the code was put back.
- `uv run --group dev pytest -q -n 4 tests/test_factory_agent.py tests/test_records_ledger.py tests/test_factory_spike.py tests/test_windows.py`: 615 passed.
- `uv run --group dev ruff check` and `ruff format --check` on the three changed files: clean.
- `git diff plugins/factory/scripts/factory.py | grep -n "False and\|nullcontext(_slot\|path.write_text(text"`: the only match is the removed `-` line, so nothing from the breaks is left.
