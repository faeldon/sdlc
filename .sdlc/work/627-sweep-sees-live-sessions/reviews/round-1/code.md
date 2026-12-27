VERDICT: PASS

I found no Critical or Required findings. I did not run the gate or any test myself. I read the green gate record, `build/round-1.gate.md`.

Each Outcome and Constraint item has code and a test that would fail without it:
- **`session` field:** `change_session()` takes the newest id of each `runs/<agent>.sessions` file and matches by `sessionId` only. `test_sweep_names_the_changes_listed_session` and `test_sweep_matches_a_session_by_its_id_alone` cover it.
- **Unreadable listing:** `live_sessions()` returns null plus a `why` for a missing binary, a timeout, a non-zero exit, non-JSON output, a non-array, and a row without a `sessionId`. Sweep's other fields, `stalled` included, are unchanged. The tests cover this for five bad outputs and for a missing `claude`.
- **`disagree`:** `disagreement()` covers a lock held with no session listed, and a busy session with no lock. It never touches `stalled`.
- **One call per sweep:** `test_sweep_lists_sessions_once_however_many_changes` covers it.
- **Output and read-only:** no `cwd` or `name` is passed on, and sweep writes nothing.
- **Windows rules:** the call names `encoding="utf-8"`, uses no shell, and runs through `child_env()`.

Decisions D1 and D2 are open defaults, and I reviewed against them. D1 reads a row that has a `sessionId` but no `status` as listed with a null `status`. The real `claude agents --json` listing shows background sessions with `state` instead of `status`. That means the intent's "any other shape is unreadable" would have nulled the field whenever one was running. The test fixture includes such a row. D2 puts `why` beside a null `session` on each change.

- FINDING: The intent said `claude agents --json` rows have `status`, but real background sessions carry `state`. D1 handles this, so the person should confirm or reject that default.

## Notes
- NIT: plugins/factory/scripts/factory.py:12156: `change_session` returns `"none"` as a string or a dict, which forces callers to compare against a magic string (`session == "none"` in `disagreement`). It works, but it is easy to get wrong later. {refactor S low}
- Done well: the tests are built from the real listing shape, a mixed `status`/`state` listing. The `real_sessions` marker and conftest stand-in keep every other test off this machine's session list, and `test_git_reads.py`'s no-ref-move list gained the new reader.
- Ran nothing.
