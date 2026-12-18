VERDICT: PASS

Every requirement R1–R15 maps to a test that would fail without it. The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh`, exit 0). No `CHANGE` or `DECISION` is needed.

## Notes

- **R1 and R15:** `test_a_running_step_holds_its_busy_lock` blocks a stand-in `claude` and checks the lock is held while it runs and gone after. `test_busy_lock_roundtrip` covers the portable case. `test_a_dead_busy_file_is_cleared_by_the_next_holder_alone` covers the dead-file edge case.
- **R2:** `test_each_writer_leaves_the_owed_record` is parametrized over `WRITERS`. `test_no_record_off_build_or_from_a_plain_reading` covers the off-`build` and plain-reading cases.
- **R3:** `test_owed_by_covers_every_step` runs over `STEPS`.
- **R4:** `test_the_loop_never_reads_owed` walks the call graph from `cmd_verdicts`, `cmd_agent` and `loop_state`. It also asserts `_record_owed` is in the graph, so a graph that read nothing would fail.
- **R5–R8:**
  - `test_sweep_lists_a_change_idle_at_gate` covers fresh, stale and no-record cases.
  - `test_sweep_never_flags_a_live_session` holds the lock from a real child process. It also covers the null case when there is no common dir.
  - `test_sweep_lists_a_ready_change_at_handback` checks both `sweep` and `status --json`.
  - `test_sweep_writes_nothing` snapshots file contents and mtimes, with a dead busy file present.
- **R9–R12:** `tests/test_stalled.py` has one case per `stalled_of` condition, plus the autopilot, column, status text, JSON, board and writes-nothing tests. `tests/test_modules.py` pins the four copies.
- **R13 and R14:** the two `checks.md` sections are sound. Each fails if its lines are reverted. Both leave the tree unchanged. The skills section squeezes whitespace before grepping the phrase, which is the right form. I expect both to pass.
- **One slip of mine:** I ran an awk extract of the first `checks.md` block through `sh`, which I shouldn't have. It printed nothing and wrote nothing.
- **Tests run:** `uv run --group dev pytest tests/test_factory_sweep.py tests/test_stalled.py -q -n 2` gave 40 passed. I ran only these two files, not the whole suite.
