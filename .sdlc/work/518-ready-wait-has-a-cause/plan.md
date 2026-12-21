---
id: 518
slug: ready-wait-has-a-cause
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 518 — A ready change's wait before its landing starts gets a timed cause of its own · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/metrics.py`: `READY_CAUSES` gains `depends` and `handed` before `rest`; new
  `READY_LATE`; `ready_split()` claims the late causes after `gate` and `slot`, against the
  `taken` spans `_claim()` already builds, and leaves out a late cause `timed` doesn't hold;
  the module docstring's trailer contract names `wait_depends` and `wait_handed`. `_claim()`,
  `_union()` and `_cause_fields()` are reused as they are: `_cause_fields()` already skips a
  cause the split doesn't hold, so `lead_trailer()` needs no change.
- `scripts/run_records.py`: `HANDBACK = "handback"`, the mark row's word, and
  `handbacks(text) -> list[datetime]`, reading `READY_WAITS` rows with `mark == HANDBACK` and a
  readable `at` (`_json_rows()`, `_run_time()`). `ready_waits()` is unchanged: it already passes
  over a row without `cause`, `since` and `until`.
- `scripts/closing.py`: `_ready_split()` takes the intent's text, the base branch and `errors`,
  and adds the two late spans in their own `try` (`_late_spans()`, new): `depends` from
  `sdlc.depends_on(text)` matched with `names_change()` against `_close_times()`, read only
  when there is a `depends_on:`; `handed` from the latest `handbacks()` mark at or before `end`.
  `_lead_line()` takes `trunk=None` (falling back to the config's `git.base` only when needed)
  and passes `errors` on; `measure_change()` passes `cfg["git"]["base"]`, making `errors` in the
  call (`errors := []`) so the function stays within `test_close_is_a_sequence_of_named_steps`'s
  100 lines.
- `plugins/factory/scripts/factory.py`: `cmd_stage()` appends
  `{"mark": run_records.HANDBACK, "at": _utc_now()}` to `run_records.READY_WAITS` after the
  intent is written, when the stage is `test`; the command's help says so.
- `scripts/retro.py`'s `lead_view()` docstring and `run_records.ready_waits()`'s name the late
  causes and the handback row.
- `scripts/retro.py`: `READY_NAMES` gains `depends` and `handed`; `READY_SPLIT` unchanged.
- `docs/REFERENCE.md`, *Metrics*: the `ready_wait` paragraph names both fields and their records,
  outside the sentence that lists `READY_SPLIT`.
- `plugins/factory/README.md`: the `runs/ready-waits.jsonl` line, and *What sdlc reads and
  writes of the factory's*, name the handback row.
- `.sdlc/work/518-ready-wait-has-a-cause/checks.md` (new): *The handback mark is documented*.
- Tests: `tests/test_metrics.py` (R1, R2, R3, R5; the old tuple's pins), `tests/test_archive.py`
  (R6, R7, R8; `test_close_splits_a_factory_changes_ready_wait` gains `wait_depends`),
  `tests/test_factory_loop.py` (R4), `tests/test_retro.py` (R9), `tests/test_modules.py` (R5's
  names).

## Work order

1. **The split** (R1, R2, R3): `READY_CAUSES`, `READY_LATE`, `ready_split()`; tests in
   `test_metrics.py`, and the old tuple's pins updated.
2. **The mark** (R4, R5): `run_records.HANDBACK`, `handbacks()`; `cmd_stage()` writes the row;
   tests in `test_metrics.py` and `test_factory_loop.py`; `test_modules.py`'s list.
3. **Close reads it** (R6, R7, R8): `_late_spans()`, `_ready_split()`, `_lead_line()`;
   tests in `test_archive.py`.
4. **The retrospective** (R9): `READY_NAMES`; test in `test_retro.py`.
5. **The docs** (R10): REFERENCE.md, metrics.py's docstring, the factory README, `checks.md`.

Each slice leaves the tree working: slice 1 adds causes nobody passes yet, slice 2 a row nobody
reads yet.

## Tests

- R1: `test_late_causes_take_only_from_the_rest` (test_metrics.py).
- R2: `test_a_late_cause_not_given_is_left_out` (test_metrics.py).
- R3: `test_the_trailer_adds_the_late_causes_before_the_rest` (test_metrics.py);
  `test_ready_split_parts_sum_to_ready_wait` and `test_machine_waits_split_ready_wait_and_idle`
  pin the new tuple; `test_the_causes_still_add_up_with_machine_waits` reads a missing late
  field as absent.
- R4: `test_handback_marks_its_time` (test_factory_loop.py).
- R5: `test_handbacks_read_only_their_rows` (test_metrics.py); `tests/test_modules.py`'s names.
- R6: `test_close_times_a_handed_back_wait` (test_archive.py), its four cases.
- R7: `test_close_times_a_dependency_wait` (test_archive.py), which also reads the base branch
  from the config when none is given; `test_close_splits_a_factory_changes_ready_wait` gains
  `"wait_depends": 0`, and so do `test_close_splits_a_factory_changes_idle` and
  `test_a_factory_change_from_before_the_times_reads_its_sessions`, which pin every `wait_*`
  field too.
- R8: `test_a_late_cause_that_cannot_be_read_is_left_out` (test_archive.py).
- R9: `test_the_late_causes_share_over_their_own_lines` (test_retro.py).
- R10: `test_reference_names_every_wait_and_idle_cause` and
  `test_every_lead_cause_field_is_documented` (existing); `checks.md`'s *The handback mark is
  documented*.

## Rollback

`git revert` undoes the code. It doesn't undo what was written while it ran: `Close` commits
carrying `wait_depends` and `wait_handed`, which a reverted retrospective reads as fields it
doesn't know (`_cause_shares()` only reads `READY_CAUSES`, so they're ignored, and `wait_rest`
on those lines is smaller than it would have been), and `handback` rows in open changes'
`runs/ready-waits.jsonl`, which `ready_waits()` passes over. Neither needs undoing.
