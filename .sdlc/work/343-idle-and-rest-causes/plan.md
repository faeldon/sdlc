---
id: 343
slug: idle-and-rest-causes
kind: plan
created: 2026-12-12
updated: 2026-12-12
---

# 343 — A factory change's idle time and ready wait are split by named cause · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/metrics.py`: `READY_CAUSES` gains `gate` before `slot`; `ready_split()` takes
  `gate=0.0` and caps `gate`, then `slot`, at what is left (the timed causes stay
  `READY_CAUSES[:3]`); new `IDLE_CAUSES` and `idle_split()`, which reuses the same clip-and-union
  as `ready_split()` (its inner `union`/`length` lifted to `_union()`/`_length()`, and the
  per-cause claim to `_claim()`, so both share them), with the agents' union taken first;
  `lead_trailer()` gains `idle=` and writes five `idle_*` fields after `idle=`, rounded
  cumulatively by one helper both splits share (`_cause_fields()`); the docstring's contract
  names the new fields and `idle_split=failed`.
- `scripts/factory_records.py`: `ANSWER_TASKS` and `idle_waits(show, listing, ready)`, reusing
  `_json_rows()`, `_run_time()`, `gate_kind()` and `read_gate_attempts()`.
- `scripts/closing.py`: `_ready_split()` passes the hand gate's `Seconds:` sum as `gate`; new
  `_idle_split()` builds `timed` (`decide` from `idle_waits()`, `asked` from the `answer` events,
  read once by a helper `_ready_split()` shares) and the two untimed sums; `_lead_line()` calls it
  in a `try` of its own when `factory and events and source == "runs" and "idle" in parts`, and
  on failure keeps the line and returns `idle_split=failed`, adding `lead: <type>: <message>` to
  `errors`. It passes `max(first, opened)` as the split's first, since `lead_time()` starts the
  clock at `opened` when the first run began before it, so the parts sum to that `idle`.
- `scripts/retro.py`: `IDLE_NAMES`, `READY_NAMES["gate"]`; `lead_view()` gains `idle_causes` and
  per-cause counts in `ready_causes` (a split line is one with 308's five fields; `gate`'s share
  only over lines carrying `wait_gate`), both through one `_cause_shares()`; `_lead_text()` adds
  the idle sentence, and both sentences head with the count most causes share and say `(of <n>)`
  beside a cause whose count differs (so the ready sentence's `gate` says its smaller count; with
  only older lines, the ready sentence is today's text).
- `docs/REFERENCE.md` *Metrics*: the `idle_*` fields, `wait_gate`, six fields for the ready
  split, `idle_split=failed`, and `process.lead.idle_causes`.
- Tests: `tests/test_metrics.py`, `tests/test_modules.py` (and `RECORD_NAMES`),
  `tests/test_archive.py` (`HAND_GATE` gains `Seconds:`), `tests/test_retro.py`.

## Work order

1. **Ready's `gate` (R7), end to end.** `metrics.READY_CAUSES`, `ready_split(gate=)`,
   `closing._ready_split()`'s `Seconds:` sum; update the 308 tests to six causes and the
   `HAND_GATE` fixture; `retro` names `gate`. The trailer writes `wait_gate` with no change to
   `lead_trailer()` (it loops `READY_CAUSES[:-1]`).
2. **Retro reads old and new ready splits (R8, R9's ready half).** `ready_causes` keyed on 308's
   five fields, `gate` over lines carrying it; the report's `(of <n>)` per differing cause.
3. **`idle_split()` and the trailer (R1, R2).** Pure, tested alone.
4. **`idle_waits()` (R3).** Pure, tested with `show`/`listing` stand-ins; `ANSWER_TASKS` pinned
   against `factory.py`'s `TASKS`.
5. **Close writes the idle split (R4, R5, R6).** `_idle_split()` and `_lead_line()`'s own `try`.
6. **Retro's `idle_causes` and the report sentence (R9, R10).**
7. **Docs (R11).** `metrics.py`'s docstring and REFERENCE.md, with the test that reads both.

## Tests

- R1: `test_idle_split_parts_sum_to_idle` (`tests/test_metrics.py`).
- R2: `test_lead_trailer_writes_the_idle_split_after_idle` (`tests/test_metrics.py`).
- R3: `test_decide_waits_are_the_gaps_before_an_answered_run`,
  `test_round_gates_count_only_rounds_up_to_ready`, `test_answer_tasks_are_the_factorys`
  (`tests/test_modules.py`).
- R4: `test_close_splits_a_factory_changes_idle` (`tests/test_archive.py`).
- R5: `test_no_idle_split_without_run_times_events_or_by_hand` (`tests/test_archive.py`).
- R6: `test_a_failed_idle_split_keeps_the_lead_line` (`tests/test_archive.py`).
- R7: `test_ready_split_parts_sum_to_ready_wait`, `test_lead_trailer_writes_the_split_after_ready_wait`
  (`tests/test_metrics.py`), `test_close_splits_a_factory_changes_ready_wait`
  (`tests/test_archive.py`), updated.
- R8: `test_lead_shares_ignore_the_cause_fields` (`tests/test_retro.py`).
- R9: `test_idle_causes_share_only_changes_with_the_split`,
  `test_ready_causes_read_an_older_split_as_it_was`, and the unchanged
  `test_ready_causes_share_only_changes_with_the_split` (`tests/test_retro.py`).
- R10: `test_the_report_shows_idle_by_cause` (`tests/test_retro.py`).
- R11: `test_every_lead_cause_field_is_documented` (`tests/test_metrics.py`).

## Rollback

`git revert` of the change's commit covers the code. It does not undo the `Close` commits closed
while it was in: they keep their `idle_*` and `wait_gate` fields, and history can't be rewritten
for them. They stay readable after a revert, since `parse_trailers()` reads any `k=v` and the
reverted `lead_view()` ignores the `idle_*` fields; it would read those lines' ready split from
308's five fields alone, so their `wait_gate` minutes would fall out of its shares (each `wait_rest`
smaller by them). Nothing needs a command to undo.
