VERDICT: PASS

Every requirement R1–R11 has a test or check that would fail without the change. I ran no tests myself. This review rests on reading the diff and the gate record.

## Notes

- **R1:** `test_every_command_function_opens_the_memo` fails on any `cmd_*` without the `_memo_call` mark. It covers `factory.py` and the landing, autopilot, holding and parking modules, and it asserts each module appears and that at least 48 commands are found. A glob matching nothing would fail it.
- **R2:** `test_a_command_called_directly_asks_each_read_once` calls `cmd_verdicts` directly and fails on any repeated `keep`-class git call. It also asserts the memo is closed afterwards, and it asserts `kept` is non-empty so it can't pass on zero calls.
- **R3:** `test_a_command_memo_nests_and_ends_with_its_call` covers nesting, a raising call, and a call inside `git_memo_off()`.
- **R4:** two tests cover it.
  - `test_a_write_inside_a_command_memo_is_seen` reads a tip, commits, and reads again.
  - `test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait` moves the tip during the slot wait. It checks that no memo entry from before the wait survives and that the tip the check reads is git's.
- **R5:** `test_the_base_factory_is_read_once_a_commit` checks one `show` across three calls, that each caller gets its own dict, that the new table appears after the base moves, and that a base with no file is kept as none.
- **R6:** the `_BASE_FILES` entry is in `RESET`, and `test_every_module_cache_is_reset_or_named` is seeded with it.
- **R7:** `test_a_worker_thread_never_opens_or_reads_the_memo` checks that a worker thread leaves the main thread's memo in place, never reads its planted answer, and adds nothing to it.
- **R8:** the landing-step test now fails if any step emits without a memo. The old exception for a build round's `gate` is retired.
- **R9:** `TRAIN_GIT_BOUND` goes from 588 to 559 and `STEP_GIT_BOUND` from 175 to 156. Both equal the measured figure plus 10%, and the "not half" wording is gone from the comment.
- **R10:** the `## Measurements recorded` check in `checks.md` is a single `grep` chain on `notes.md`. It fails only if the record is removed, and it leaves the tree unchanged. I did not run it. I expect it to pass.
- **R11:** `test_the_memo_changes_no_reading` and `test_the_step_memos_change_no_step` are unchanged. They are covered by the round's gate.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS`, `Scope: round`, exit 0, in 602.3 seconds. It prints no test count, only plugin-validation output in its tail.
- **Commands run:** none. I ran no named tests.

- NIT: tests/test_git_reads.py:600: R7's test ends on `assert "config" in seen`, which only shows the worker finished. The real checks are the memo-equality assertions above it. {tests S low}
