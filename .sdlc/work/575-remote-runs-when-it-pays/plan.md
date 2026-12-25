---
id: 575
slug: remote-runs-when-it-pays
kind: plan
created: 2026-12-25
updated: 2026-12-25
---

# 575 — A remote runs only when it pays · plan

> Written after reading `_gate_step()`, `_held_run()`, `cmd_check()`, `_remote_check()`,
> `machine_pool.machine_slots()`, `_use_end()`, `_append_history()`, `measured_cores()`,
> `run_records.read_gate_attempts()` and `tests/remote_gate.py`'s `poll()`.

## Files to change

- `plugins/factory/scripts/factory.py`: beside `REMOTE_PAIRS`, `REMOTE_PAYS = 2`, `REMOTE_LOCAL`
  (R4's table: each pair's `(step, level, scope)`, and `check`'s), `REMOTE_CHECK_RE` beside
  `BUSY_RE`; beside `HISTORY_ROWS`, `HISTORY_FIELDS` (the four fields a block's `done` may hand its
  history row: `seconds`, `scope`, `remote`, `overhead`). New pure functions `measured_seconds()`,
  `measured_overhead()`, `remote_overhead()` (R6's rule on one run), `remote_pays()`, which
  `_gate_step()` and `cmd_check()` call once before their remote, and `weighed_text()`, the
  line's text both write; two small helpers, `_history_figure()` (a finite number of 0 or more)
  and `_nearest_rank()`, shared by the two readers. `_held_run()` takes the row's
  fields (`scope`, and `remote` for a remote run) and hands them, with `seconds` and any
  `overhead`, to `machine_slots(done=...)`; `cmd_check()` hands its own. `_gate_step()` writes the
  `Weighed:` line after `Reused:` and before `Remote:`, the output's `weighed`, and a kept-here
  `why`. Docstrings of `cmd_gate()`, `cmd_check()`, `_remote_check()` say "when it pays".
- `plugins/factory/scripts/machine_pool.py`: `_use_end()` takes the `done` fields named in
  `factory.HISTORY_FIELDS` onto the history row; `_append_history()` trims by `(step, level, size,
  scope)`. No new function, no constant (`test_machine_pool_defines_no_constant`).
- `tests/remote_gate.py`: `check_seconds(run)` (pure), and `poll()` prints
  `SDLC-REMOTE-CHECK: <seconds>` once after a 0 or 1 verdict, before the verdict's own lines, so a
  red run's last line is still its run number; the docstring names the line.
- Tests: `tests/test_factory_gate.py` (R1-R3, R8-R10), `tests/test_machine.py` (R4-R6's pure
  readers and the writer), `tests/test_remote_gate.py` (R7).
- `.sdlc/work/575-remote-runs-when-it-pays/checks.md` (new): *No new switch* (R11), *The docs say
  when a remote pays* (R12).
- Docs (R12): `docs/REFERENCE.md` (the three key comments, `commands.round_remote`'s paragraph,
  the landing's remotes, the `SDLC-REMOTE-CHECK:` contract, and measured fit's description of the
  history file, which now names the new fields), `plugins/factory/README.md`,
  `docs/CONTRIBUTING.md` *The round gate off this machine*, `.sdlc/SDLC.md` *The gate and the slow
  gate*, `.sdlc/config.toml`'s comment over `round_remote`.

Reused, not re-derived: `machine_pool._history_rows()` (the one reader of the file),
`_slot_dir()`, the nearest-rank rule `measured_cores()` uses, the `done` dict 574 added to
`machine_slots()`, `_base_command()` for the remote key.

## Work order

1. **History rows carry seconds and scope (R5).** `HISTORY_FIELDS`, `_use_end()`'s extra fields,
   the trim key; `_held_run()` and `cmd_check()` fill `done`. Tests in `test_machine.py`.
2. **The local figure (R4).** `measured_seconds()`, pure, with its two tests.
3. **The remote's check time (R7).** `remote_gate.check_seconds()` and the printed line.
4. **The overhead (R6).** `remote_overhead()` on one run, written by `_held_run()` for a remote
   run, `remote: <key>` on its row; `measured_overhead()`, the median.
5. **The rule in the gate (R1-R3, R8, R10).** `remote_pays()`, its call in `_gate_step()`, the
   `Weighed:` line and `why`.
6. **The rule in `check` (R9).**
7. **Checks and docs (R11, R12).**

## Tests

- R1 `test_a_short_step_runs_here_by_the_rule` (per pair: round, land, bisect, and patch): no
  remote marker, a `gate`/`gate` hold, no `Remote:` line, the `Weighed: … so here` line and `why`.
- R2 `test_a_long_step_still_runs_remote_first`: the remote runs first, its 75 falls back, and the
  record keeps `Weighed: … so remote` and the 75's `why`.
- R3 `test_too_few_figures_run_the_remote_as_today`: 4 usable rows on one side and 20 unusable
  ones of each kind.
- R4 `test_the_local_figure_reads_its_own_scope_alone`, `test_the_local_figure_is_the_90th_percentile`.
- R5 `test_a_gate_row_records_its_seconds_and_scope`, `test_fit_admission_ignores_the_new_fields`,
  and `test_the_history_trims_by_scope` for the trim key.
- R6 `test_a_remote_run_records_its_overhead`, `test_no_overhead_from_a_75_a_timeout_or_a_bad_line`,
  and the pure `test_the_overhead_figure_is_the_median_of_its_own_key`.
- R7 `test_a_finished_run_reports_its_check_time`,
  `test_no_check_time_without_step_times_or_on_a_fallback`.
- R8 `test_the_weighed_line_sits_before_remote`, `test_a_kept_here_attempt_reads_as_local`.
- R9 `test_check_runs_here_by_the_rule`.
- R10 `test_nothing_is_weighed_without_a_remote_to_run` (leak, `--build`, `land_rest`, no key).
- R11, R12: `checks.md`.

## Rollback

`git revert` undoes the code and docs. Not undone: the `seconds`, `scope`, `remote` and `overhead`
fields already written onto `sdlc-factory-machine-history.jsonl` rows in the git common dir. They
are harmless to the old code (`measured_cores()` reads only `cores`, `step`, `level`, `size`), and
the trim drops them in time; `rm "$(git rev-parse --git-common-dir)"/sdlc-factory-machine-history.jsonl`
clears the file whole, losing only the fit measure until it refills.
