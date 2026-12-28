DECISION: READY

**Why:** The change meets all four outcomes in the intent. All three reviewers returned PASS, and the gate record is `GATE: PASS`. `record_session_start()` now holds the records lock across its read, vouch re-check, ledger append and atomic write, so rows aren't lost and a reader never sees a torn file. The builder showed each new test failing without the fix. The only open item is a later nit that the intent already named.

**Open items**
- None. No CHANGE is unresolved. Findings F1 and F2 are minor nits, already dispositioned as below the filing bar.

**Decisions to confirm**
- None. There is no `decisions.md`, so no blocking decision or default is open.

**What the person should see at the landing**
- SHOWN: Both of the intent's open questions took the recommended answer. The vouch is re-checked under the lock, and `cmd_open_seed`'s vouch-after-move order is left alone. — The second is the one undone item below.
- SHOWN: `_records_locked` is not reentrant: a nested take waits out `RECORDS_LOCK_WAIT` and then raises. The docstring says so, and `_ledger_append_held()` exists to avoid it. — A later caller must not call `_vouch()` or `_append_ledger()` under the lock.

**A check only the person runs**
- PERSON: Watch the next remote gate run of `test_autopilot_run_lands_a_seed_through_real_subprocesses`. It should no longer hold with "isn't a record the script wrote". The mirror's GitHub billing limit may keep the jobs from running, so the person runs this once remote gates work again.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py`: `_records_locked()`, `_ledger_append_held()`, `_append_ledger()` and `record_session_start()`. Then look at the three new tests in `tests/test_factory_agent.py` and the added assertion in `tests/test_autopilot.py`.
- No published interface changed. The row, the ledger line and the file format are as before.
- I didn't check the Windows lock path. The existing `_lock` and `_unlock` calls are unmoved, and the intent notes any lock import stays inside its function.

- IMPACT: patch — a race in recording session starts is fixed; nothing anyone receives changed except that it works.

- UNDONE: `cmd_open_seed` vouches after its move (factory.py, the intent's second open question): not this race, left as a later nit. → nit: plugins/factory/scripts/factory.py: `cmd_open_seed` should vouch before its move, as `record_session_start()` now does {correctness S med}
