---
id: 468
slug: park-under-outside-memory-pressure
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 468 — Under memory pressure the factory didn't cause, it parks the change and names the cause instead of starting sessions that time out · plan

> Written by the builder after reading the code it changes: the files, the order of the slices,
> the test that proves each requirement, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`: the reading's new pure readers (`processes_of()`,
  `memory_split()`, `outside_pressure()`), `process_list()` beside `memory_figures()`,
  `_factory_roots()` (live holds' token pids and live busy locks' pids), `_read_memory()` keeping
  `mem_own`/`mem_outside` under pressure and the dict it wrote in `_LAST_READING`, `_busy()`
  writing its pid once held, `MemoryWaitExpired` carrying the last reading, `PARKED_RE` reading
  `agent`, `OUTSIDE_BUSY`, `ROOM_WHAT`'s third value and a named group in `ROOM_RE`,
  `OUTSIDE_MARK` in `unrun_reply()`, `outside_reruns()` and the `outside` line of `runs/mended`,
  and `cmd_agent()`'s read before its hold, its park, its removal of an agent park as the session
  starts, and its outside rerun's line. Reuses `_slot_dir()`, `_ticket_alive()`, `HOLD_GLOB`,
  `BUSY_NAME`, `_write_atomic()`, `_vouch()`, `vouched()`, `_clock()`.
- `plugins/factory/scripts/parking.py`: `_agent_busy()`, the twin of `_gate_busy()`, through
  `park_fields()` and `park_text()`; the docstring.
- `plugins/factory/scripts/run_state.py`: `_park_state()` passes an agent park to a new
  `_agent_park()`, read after the step is chosen (R8); the outside rerun's `review` branch (R13);
  the docstring.
- `scripts/factory_records.py`: `PARKED_RE` and `OUTSIDE_BUSY` copies; `read_reading()` keeps
  `mem_own` and `mem_outside`.
- `scripts/sdlc.py`: `park_line()` for `OUTSIDE_BUSY`; `print_status()`'s Machine section under
  outside pressure, its heading dated whenever the culprit's line shows (round 1).
- `scripts/board.html`: `machineLine()`'s `m-culprit` span, on a wrapping line of its own under
  the gauge and muted once the reading is stale (round 1); the `.flag` rule split into
  `.reg-problem` and `.deploy-failed` (R19).
- `plugins/factory/skills/build/SKILL.md`: an `agent` printing `parked` started no session.
- Docs: `plugins/factory/README.md`'s park, `AGENTS.md`'s factory paragraph, the comments on
  `MACHINE_READING`, `MEMORY_BUSY`, `ROOM_LINE`.
- Tests: `tests/test_machine.py` (R1–R5, R11 reading), `tests/test_factory_park.py` (R6–R9),
  `tests/test_unrun.py` (R11–R13), `tests/test_modules.py` (R10 pins), `tests/test_sdlc.py` (R14,
  R10 status line), `tests/test_board.py` (R15, R10 card), `tests/test_autopilot.py` (R17),
  `tests/test_metrics.py` (R13 counts, R16); `tests/test_gate_queue.py`'s reading tables, and the
  guards' named lists in `tests/test_modules.py`, `tests/test_git_reads.py` and
  `tests/in_process.py`.
- `.sdlc/work/468-park-under-outside-memory-pressure/checks.md` (new): R18 and R19's checks.

## Work order

1. **The reading's pure parts.** `processes_of()`, `memory_split()`, `outside_pressure()`, each
   test first in `tests/test_machine.py`, marked `portable`.
2. **The reading itself.** `_busy()` writes its pid; `_factory_roots()`; `process_list()`;
   `_read_memory()` adds the two fields under pressure. Tests with stand-ins for
   `memory_pressure`, `memory_figures` and `process_list`, and a pin of both `_take_hold()`s'
   token shape.
3. **The agent park.** `OUTSIDE_BUSY`, `PARKED_RE` with `agent` (both copies, pinned),
   `parking._agent_busy()`, `cmd_agent()`'s read and park (R6, R7), its removal on a start (R9),
   then `run_state`'s reading of it (R8). Tests in `tests/test_factory_park.py`, `_claude` and the
   reading stood in for.
4. **The cause on a running session.** `ROOM_WHAT`'s third value from `MemoryWaitExpired`'s
   reading in `command-run` (R11), `OUTSIDE_MARK` in `unrun_reply()` (R12), and the outside
   rerun in `loop_state()` and `cmd_agent()` (R13). Tests in `tests/test_unrun.py` and
   `tests/test_metrics.py`.
5. **Showing it.** `read_reading()`'s fields, `park_line()`, `status`'s line (R10, R14), the
   board's span (R15), the nit's rename (R19). Tests in `tests/test_sdlc.py`, `tests/test_board.py`.
6. **Autopilot and the skill** (R17), **the no-names test** (R16), **docs and checks** (R18).

## Tests

- R1: `test_processes_of_reads_a_macos_list`, `…_reads_a_linux_list`, `…_skips_what_wont_parse`
  in `tests/test_machine.py`.
- R2: `test_memory_split_counts_a_roots_descendants_as_own`,
  `…_never_names_pid_0_and_ties_go_to_the_lowest_pid`, `…_ends_on_a_ppid_cycle`.
- R3: `test_factory_roots_are_the_live_holds_and_busy_locks`,
  `test_a_failed_pid_write_leaves_the_busy_lock_held`, `test_both_take_holds_write_a_pid_token`.
- R4: `test_the_reading_reads_no_processes_without_pressure`,
  `test_the_reading_keeps_the_split_under_pressure`, `test_a_failed_process_list_changes_nothing_else`,
  `test_process_list_runs_nothing_on_windows_or_under_the_switch`, `test_process_list_reads_ps`.
- R5: `test_outside_pressure_table`.
- R6, R7, R9: `test_agent_parks_under_outside_pressure`, `test_a_re_park_keeps_its_since_and_deadline`,
  `test_agent_starts_as_today_otherwise[own|none|unread|no-git|spec]`,
  `test_agent_removes_its_own_park_as_a_session_starts`, `test_agent_never_removes_a_gate_park` in
  `tests/test_factory_park.py`.
- R8: `test_verdicts_reads_an_agent_park_until_its_retry`, `test_an_agent_park_for_another_round_is_stale`.
- R10: `test_the_machine_records_names_stay_pinned` (`OUTSIDE_BUSY`, `PARKED_RE`) in
  `tests/test_modules.py`; `test_an_agent_park_reads_as_memory_held_outside` in `tests/test_board.py`.
- R11: `test_command_run_names_memory_held_outside`, `test_the_wait_keeps_its_last_reading_for_the_line`
  in `tests/test_unrun.py`.
- R12: `test_unrun_reply_marks_memory_held_outside`.
- R13: `test_an_outside_unrun_reply_gets_one_fresh_review`, `test_a_failed_fresh_review_takes_its_line_back`,
  `test_an_unrun_reply_not_outside_is_still_a_mend`; `test_an_outside_rerun_line_counts_as_no_mend_or_reask`
  in `tests/test_metrics.py`.
- R14: `test_read_reading_keeps_the_factorys_own_and_the_culprit`,
  `test_status_names_the_culprit_under_pressure`, `test_status_names_no_culprit_without_it`,
  `test_status_prints_no_control_character_of_a_name`, `test_status_dates_the_culprit_line` in
  `tests/test_sdlc.py`; the reading tables
  in `tests/test_gate_queue.py` give the two new keys as None.
- R15: `test_machine_line_names_the_culprit` in `tests/test_board.py`.
- R16: `test_process_names_stay_out_of_the_commit` in `tests/test_metrics.py`.
- R17: `test_autopilot_reads_a_parked_agent_as_no_failure` in `tests/test_autopilot.py`.
- R18, R19: `checks.md`'s two sections.
- The guards' named lists take the new names: `PARKING_NAMES` (`_agent_busy`, `drop_agent_park`),
  `OWN_ENV` and `NO_REF_MOVES` (`process_list`), `in_process.EXEMPT` (`_LAST_READING`).

## Rollback

`git revert` undoes it all. Not in the tree: `MACHINE_READING` in the git common dir may hold
`mem_own` and `mem_outside`, which an older reader ignores and the next reading overwrites; a busy
lock holds its pid until its holder removes it; a change's `runs/parked.md` may hold `PARKED:
agent`, which an older `verdicts` reads as no park record the script wrote, a stop: remove it with
`rm <change folder>/runs/parked.md` and rerun, and drop any `<role> <round> outside` line in
`runs/mended`, which an older reader skips anyway.
