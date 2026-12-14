---
id: 372
slug: record-the-machine
kind: plan
created: 2026-12-14
updated: 2026-12-14
---

# 372 — Record the machine each change ran on, so the retrospective compares durations like with like · plan

> Written after reading `scripts/metrics.py` (`parse_trailers()`, `_word()`, `_pairs()`,
> `use_trailers()`), `scripts/closing.py` (`measure_change()`'s `finish()`, `_use_lines()`),
> `scripts/retro.py` (`_pipeline()`, `_gate_spreads()`, `_machine_waits()`, `_machine_use()`,
> `_use_figures()`, `_pipeline_speed_text()`, `_machine_text()`, `_use_text()`) and the
> retrospective's test helpers (`_close(trailers=…)`, `_factory()`, `_retrospective()`).

## Files to change

- `scripts/metrics.py`: `parse_trailers()` gains the `machine` branch keeping `class=` as text
  (R4); `machine_class()` and `machine_trailer()` (R1–R3); the docstring's `Sdlc-Machine`
  paragraph (R15).
- `scripts/closing.py`: `machine_facts()` and `_physical_memory()` (R5), `_machine_line()` beside
  `_use_lines()`, and `_last_lines()`, the two together, appended last in `finish()` (R6, R7).
  Built here, not in `sdlc.py` as the spec's R5 and Design say: close is its only caller, and
  `tests/test_modules.py` requires such a function to live in `closing.py`. Tests stub
  `sdlc.closing.machine_facts`, which `closing.py` calls directly. `_last_lines()` keeps
  `measure_change()` within `test_modules.py`'s 100 lines.
- `scripts/retro.py`: `_class_of()`, `_groups()`; `_gate_spreads()`, `_machine_waits()`,
  `_machine_use()` take each change's machine and add `by_class` (R10); `core_seconds` and
  `cpu_per_run` (R11); `MIX_MOVE`, `_mix_notes()` (R12); `pipeline.classes` and `unknown` (R9);
  the Speed text (R13).
- `tests/test_metrics.py`: R1–R4's tests.
- `tests/test_sdlc.py`: `test_machine_facts_never_raises` (R5, `portable`), on
  `sdlc.closing.machine_facts()`.
- `tests/test_archive.py`: R6, R7's tests; R8's prefix lookup and `close-output.json`'s
  `_normal()`.
- `tests/test_retro.py`: R9–R13's tests; `test_pipeline_use_per_step` gains `cpu_per_run` (R11).
- `docs/FEATURES.md`: an `Sdlc-Machine` bullet (R14).
- `docs/REFERENCE.md`: *Metrics* and *Retrospectives* (R15).
- `.sdlc/work/372-record-the-machine/checks.md` (new): `## The machine line is documented` (R15).

## Work order

Slices 1–2 didn't depend on which facts go into the class; slices 3–5 waited on D1, decided
`follow R2 over R1`: the class is the spec's, of cores, memory and arch, with neither the CPU
model nor the OS name the directions named.

1. **Reading the line back (R4).** `parse_trailers()`' `machine` branch, tested with a class of
   `01234567`.
2. **The retrospective by class (R9–R14).** `_class_of()` reads the class from each record's
   `metrics.machine`; the three figures split by group only with two or more; `core_seconds`,
   `cpu_per_run`; `_mix_notes()` over this window's and the last's gates, each grouped by its
   own records; the Speed text. Tested on windows built with `Sdlc-Machine` trailers on their
   `Close` commits, so it needs no writer. Built: `_mix_notes()` takes each window's attempt
   seconds by group (`_gate_seconds()`) rather than the two gate dicts the spec's Design names,
   since a window on one group has no `by_class` to read its group's attempts from.
3. **Formatting (R1–R3)**, after the decision: `machine_class()`, `machine_trailer()`.
4. **Reading the machine (R5)**, after the decision: `machine_facts()`, plus whatever facts the
   answer adds.
5. **Writing it at close (R6–R8)** and the docs and check (R15). Built: the line is the last
   of the lines measuring writes, right after any `Sdlc-Use`; close's own `Sdlc-Base`, fixes
   and origin lines, added to the `Close` commit after measuring, still follow it, as the
   Design's `finish()` placement implies. The golden `close-output.json` gains the line after
   `Sdlc-Runtime`, its values `<machine>` by `_normal()`. In `retro.py` the gate attempts'
   helper is `_kind_attempts()`, since `_gate_attempts` is a `factory_records.py` name.

## Tests

- R1: `tests/test_metrics.py::test_the_machine_line_names_only_what_was_read`
- R2: `tests/test_metrics.py::test_a_machine_class_is_stable_and_ignores_small_memory_differences`
- R3: `tests/test_metrics.py::test_the_machine_line_matches_its_fixed_shape`
- R4: `tests/test_metrics.py::test_a_machine_class_reads_back_as_written`
- R5: `tests/test_sdlc.py::test_machine_facts_never_raises`
- R6: `tests/test_archive.py::test_close_records_the_machine_on_every_landed_change`
- R7: `tests/test_archive.py::test_a_machine_reading_that_fails_leaves_every_other_line`
- R8: the existing `test_close_times_a_factory_change_from_its_run_files` and the
  `close-output.json` golden test, then `./check.sh`
- R9: `tests/test_retro.py::test_a_change_without_a_machine_class_is_unknown_never_guessed`
- R10: `tests/test_retro.py::test_durations_split_by_machine_class_only_when_mixed`
- R11: `tests/test_retro.py::test_per_core_figures_leave_out_unknown_machines`
- R12: `tests/test_retro.py::test_a_trend_from_the_machine_mix_is_named`
- R13: `tests/test_retro.py::test_the_speed_text_names_classes_and_the_mix`
- R14: `tests/test_feature_map.py`
- R15: `checks.md`'s `## The machine line is documented`

## Rollback

`git revert` undoes it all. What it leaves: the `Sdlc-Machine` lines already written on `Close`
commits, which nothing reads once reverted (an unknown `Sdlc-*` key parses into its own dict
entry, harmlessly). Nothing is created outside the repo.
