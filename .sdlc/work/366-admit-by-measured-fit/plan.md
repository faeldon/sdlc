---
id: 366
slug: admit-by-measured-fit
kind: plan
created: 2026-12-13
updated: 2026-12-14
---

# 366 — Admit heavy factory steps by measured fit instead of fixed weights · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: the pure pieces beside `step_weight()`/`usable_cores()`
  (`measured_cores()`, `fit_weight()`, `cpu_of()`, `cpu_reading()`, `read_hold()` with `_whole()`),
  `MACHINE_HISTORY` and its appender/trim/reader beside `MACHINE_USE`, `_use_end()` given the
  common dir to append to, `TICKET_CAUSES` gaining `cpu`, and `machine_slots()` deciding a mode
  on entry and waiting on cores after its memory check. As built, the wait also needed
  `_read_cpu()` (a stand-in's or failing reading checked to its shape), `_cpu_busy()` (the larger
  of the load and the live holds' declared cores, None when no other hold lives),
  `_waiting_cores()` (round 2: the cores tickets ahead in line wait for on CPU, so no step behind
  overtakes them; round 3: alone in the pool too, a step with any such ticket ahead waits, as
  decision-1 directs for R7), `_note_ticket()` (the R8 weight rewrite, and a CPU wait's `cores`),
  `CPU_PSI_FILE` and `ADMISSIONS`. A check inside an agent's session (`held > 0`) never waits on
  cores (round 2, superseding D1), shared with core and pinned. Reuses `_record_write()`,
  `_write_atomic()`, `_note_cause()`, `_ticket_alive()`, `machine_share()`, `take_plan()`
  unchanged.
- `scripts/factory_records.py`: `TICKET_CAUSES` gains `cpu`; `read_hold()` (and `_whole()`)
  become the same source as `factory.py`'s, passing `admitted` and `cores` through.
- `scripts/sdlc.py`: `machine_use()` gains `by_admission`; `CAUSE_WORDS` gains `cpu`;
  `cmd_status`/`print_status` print the `■ Machine:` line while a hold is live.
- `scripts/board.html`: `CAUSE_WORDS` gains `cpu`; `machineLine()` adds the admission split.
- `tests/conftest.py`: `SDLC_NO_CPU_READING=1` unless `real_cpu`; `pyproject.toml` the marker.
- Tests: `tests/test_machine.py` (R1–R12, R15), `tests/test_gate_queue.py` (R13),
  `tests/test_hand_gate.py` (R14), `tests/test_modules.py` (the `read_hold` pin).
  `tests/test_board.py::test_the_band_shows_the_slots_in_use_by_kind` compares a whole
  `machine_use()` dict, so it names the new key.
- Docs (R16): `plugins/factory/README.md` (*One machine budget*, *The gate queue*),
  `docs/REFERENCE.md` (*The machine's share: `SDLC_CPUS`*), `AGENTS.md`'s factory paragraph,
  `step_weight()`'s and `machine_slots()`'s docstrings; proved by `checks.md`, not the suite.

## Work order

1. **Pure measures** (R1, R2, R3): `measured_cores()`, `fit_weight()`, `cpu_of()`,
   `cpu_reading()` with the suite's switch (R15's conftest and marker land here, so no later test
   reads this machine's CPU).
2. **History** (R4): `MACHINE_HISTORY`, its append with trim, its reader; `_use_end()` appends to
   it with or without a `record`, the `runs/` row as before.
3. **Holds say how** (R12): `read_hold()` in both scripts (pinned), the hold's `admitted` and
   `cores`, the use row's `admitted`; Σ of live holds' cores.
4. **Admission** (R5–R11): mode on entry; the fit need through the unchanged queue; the cores
   check after the memory check, its `cpu` cause, its line, its fallback mid-wait, the lone-step
   rule, the one clock, the share unchanged.
5. **Core** (R13, R14): `by_admission`, the status line, the board's split and cause words; the
   hand gate's pin.
6. **Docs** (R16) and `checks.md`.

## Tests

- R1: `test_measured_cores_is_the_ninetieth_percentile_of_recent_rows`,
  `test_too_little_history_measures_nothing`.
- R2: `test_a_fit_weight_never_exceeds_the_fixed_weight`.
- R3: `test_cpu_of_reads_psi`, `test_cpu_reading_is_none_where_it_fails`,
  `test_cpu_reading_runs_no_subprocess`.
- R4: `test_a_measured_block_adds_to_the_machine_history`,
  `test_history_trim_keeps_recent_rows_per_step`,
  `test_a_history_that_cannot_be_written_never_stops_a_step`.
- R5: `test_without_a_measure_or_a_reading_a_step_admits_by_fixed_weight`.
- R6: `test_a_step_waits_while_its_cores_dont_fit`, `test_a_step_starts_when_its_cores_fit`.
- R7: `test_a_lone_step_never_waits_on_cpu`, and (round 3) its limit, a lone step behind a
  head waiting for cores: `test_a_lone_step_never_overtakes_a_head_waiting_for_cores`.
- R9 (round 3, F20): `test_a_step_never_counts_the_cores_a_step_behind_it_waits_for`, with a
  live hold and none.
- R8: `test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight`.
- R9: `test_a_cpu_wait_keeps_the_queue_order`.
- R10: `test_a_step_admitted_by_fit_is_told_its_fixed_share`.
- R11: `test_a_cpu_wait_past_its_limit_is_a_slot_wait`.
- R12: `test_a_hold_says_how_it_was_admitted`, the `read_hold` pin in `tests/test_modules.py`.
- R13: `test_status_says_how_each_held_step_was_admitted`,
  `test_status_prints_no_machine_line_with_nothing_held`,
  `test_the_board_counts_holds_by_admission`, `test_status_names_a_cpu_wait`,
  `test_the_boards_cause_words_are_statuss` (`tests/test_gate_queue.py`).
- R14: `test_the_hand_gate_admits_by_fixed_weight_alone` (`tests/test_hand_gate.py`).
- R15: `test_the_suite_reads_no_cpu`; `tests/test_windows.py`.
- R16: `checks.md`'s sections (a doc's wording only a deliberate revert could undo), in place of
  the spec's `test_the_docs_name_admission_by_fit`.

## Rollback

`git revert` undoes the code and docs. It leaves `sdlc-factory-machine-history.jsonl` in the git
common dir, which nothing reads once reverted: `rm "$(git rev-parse --git-common-dir)"/sdlc-factory-machine-history.jsonl`.
Holds and tickets written with the new fields read fine by the older code (it ignores them; a
`cpu` cause reads as `unknown`).
