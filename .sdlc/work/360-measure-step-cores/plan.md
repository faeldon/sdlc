---
id: 360
slug: measure-step-cores
kind: plan
created: 2026-12-13
updated: 2026-12-13
---

# 360 — Measure the cores and memory each heavy factory step uses · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `MACHINE_USE` beside `MACHINE_WAITS`; `_children_usage()`
  (the `getrusage(RUSAGE_CHILDREN)` reading, `resource` imported inside it); `_append_use()` (the
  shape of `_append_wait()`); a `_use_start()`/`_use_end()` pair that `machine_slots()` wraps
  around both of its `yield`s (the pooled one and the no-pool / need-of-0 one) in a
  `try/finally`; `_gate_step()` passes `step="build"` for `--build` (R7); `MACHINE_USE` joins
  `RESOLVE_RECORDS` (R8). Reused: `_record_write()`, `_utc_now()`, `machine_share()`,
  `step_weight()`. No caller of `machine_slots()` changes but `_gate_step()`'s `step`.
- `scripts/factory_records.py`: `MACHINE_USE` copy; `machine_use(text)` on `_json_rows()`,
  `_run_time()`; `use_by_step(rows)`; `pipeline_counts()` gains `machine_use`.
- `scripts/metrics.py`: `USE_STEPS` (a copy of `retro.WAIT_STEPS`, pinned by a test),
  `use_trailers(by_step)`, a `use` branch in `parse_trailers()`, and the docstring's contract.
- `scripts/closing.py`: `_use_lines()` beside `_spec_trailer()`, called from
  `measure_change()`'s `finish()` for a factory change not dropped; ` use=failed` on a failure.
- `scripts/retro.py`: `WAIT_STEPS` gains `build`; `_machine_use(found)` beside
  `_machine_waits()`; `pipeline["use"]`; each change's `use` in `changes` (printed only with
  `--metrics`, as the rest of `changes`); `_use_text()` lines after `_machine_text()`.
- `tests/test_machine.py`: R1–R8 tests.
- `tests/test_metrics.py`: R9–R12, R14 tests.
- `tests/test_retro.py`: R13's test.
- `tests/test_modules.py`: `MACHINE_USE` in the pinned `machine` set.
- `docs/REFERENCE.md`: the pipeline's record list, its `use` figure, and *Metrics*' `Sdlc-Use`.
- `plugins/factory/README.md`: the use row beside `runs/machine-waits.jsonl`'s paragraph, with
  its limits (cpu a lower bound, peak the largest single process's).

## Work order

1. **The row, in the factory.** Test first (R1, R2, R3, R4, R5, R6): `_children_usage()`, the
   row written in `machine_slots()` on every way out of the block, none past a wait; each step
   kind run end to end on a burning command writes one row. Then R7 (`step="build"`, and
   `retro.WAIT_STEPS`) and R8 (`RESOLVE_RECORDS`).
2. **Core reads it.** `factory_records.MACHINE_USE`, `machine_use()`, `use_by_step()` and the
   pinned name (R9, R10), tested on rows as text.
3. **Close writes it.** `metrics.use_trailers()` and `parse_trailers()`' `use` (R11), then
   `closing._use_lines()` in `finish()` (R12), tested on a real branch with a stand-in reader
   that raises.
4. **The retrospective reports it.** `pipeline_counts()`' `machine_use`, `retro._machine_use()`
   and its lines (R13).
5. **Docs** (R14), with the test that names the record in both.

**Departures, as built.** A use row is appended only into a `runs/` folder the change already
has, never creating one (D1): core reads `runs/` as the mark of a factory run (the hand gate's
refusal, the board's and `status`' mode), and 155 R5 and 222 R14 pin that `check` leaves a hand
change's folder as it was. `closing._use_lines()` reads the intent's stage itself, so
`measure_change()` stays within `test_close_is_a_sequence_of_named_steps`' 100 lines.
`docs/FEATURES.md` gains `Sdlc-Use`, which `test_every_fixed_term_has_an_entry` requires.

## Tests

- R1: `tests/test_machine.py::test_each_step_kind_writes_one_use_row`, parametrized over
  `check`, `gate`, `land`, `land-build`, `accept`, `precheck`, `agent` (the existing `STEPS`),
  each step's command or stand-in running a child that burns CPU.
- R2: `test_use_row_reads_rusage_across_the_block`, a stand-in `resource` module in
  `sys.modules`: the difference, bytes on `darwin`, KiB elsewhere, null peak when it didn't rise.
- R3: `test_a_failed_or_timed_out_step_is_measured`: a check exiting 1, one past a patched
  `GATE_TIMEOUT`, and `cmd_check()`'s `return 1` on a timeout; and
  `test_a_step_that_raises_is_still_measured`, an exception leaving the block on the pooled path
  and on the path that takes nothing.
- R4: `test_a_wait_that_runs_out_writes_no_use_row`.
- R5: `test_no_accounting_writes_no_row_and_the_step_runs`, `portable`, `resource` set to None
  in `sys.modules` so its import raises.
- R6: `test_measuring_never_changes_a_step`: `runs/` unwritable and a raising `getrusage`; the
  exit, the gate record and the slots unchanged.
- R1, D1: `test_a_check_inside_an_agent_names_what_its_caller_held` (`nested`), and
  `test_a_use_row_never_makes_a_runs_folder`.
- R7: `test_a_landing_build_is_its_own_step`. R8: `test_resolve_records_hold_machine_use`.
- R9: `tests/test_metrics.py::test_machine_use_reads_every_row_shape`; the pin in
  `tests/test_modules.py`.
- R10: `test_use_by_step_sums_each_step_apart`.
- R11: `test_use_trailers_round_trip`, `test_use_trailer_leaves_unknown_peak_out`, and that
  `metrics.USE_STEPS` equals `retro.WAIT_STEPS`.
- R12: `test_close_writes_use_lines_or_says_it_failed`, on a git branch built in the test.
- R13: `tests/test_retro.py::test_pipeline_use_per_step` and
  `test_use_quotients_are_null_with_nothing_to_divide`.
- R14: `test_docs_name_the_use_record`.

## Rollback

`git revert` covers the code and docs. Not covered: `runs/machine-use.jsonl` files already
written in change folders, and `Sdlc-Use` lines already on `Close` commits. Both are harmless
after a revert: nothing reads the file once the readers are gone, and `parse_trailers()` would put
an unknown `Sdlc-Use` line under its `use` key as plain fields, which no reader looks at. Nothing
outside the repo is created.
