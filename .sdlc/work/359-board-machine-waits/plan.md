---
id: 359
slug: board-machine-waits
kind: plan
created: 2026-12-13
updated: 2026-12-13
---

# 359 — Show on the board when and why a change waits for the machine · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `read_ticket()` reads `cause`; `machine_slots()` gains
  `step` and `record`, rewrites its ticket's `cause` (`_note_cause()`), keeps the memory reading
  (`MACHINE_READING`, `_keep_reading()`), takes and drops a hold (`HOLD_NAME`/`HOLD_LOCK`/
  `HOLD_GLOB`, `_take_hold()`, `_drop_hold()`, `_clear_dead_holds()`), and appends the wait's row
  (`MACHINE_WAITS`, `_append_wait()`); every recording write goes through `_record_write()` and
  swallows `OSError`. Callers pass `step`/`record`: `cmd_check`, `_gate_step`, `cmd_accept`,
  `agent_hold()` (and `cmd_agent`'s call). `RESOLVE_RECORDS` gains `MACHINE_WAITS`, so a
  resolver's wait row mid-rebase is staged like `LAND_TIMES`.
- `plugins/factory/scripts/landing.py`: `cmd_precheck()` passes `step="precheck"`, `record=folder`.
- `scripts/factory_records.py`: `read_ticket()` reads `cause`; pinned copies of `HOLD_NAME`,
  `HOLD_LOCK`, `HOLD_GLOB`, `MACHINE_READING`, `MACHINE_WAITS`, `SLOT_BUSY`, `MEMORY_BUSY`,
  `read_hold()`, `read_reading()`; the reader `machine_waits()` and `machine_spans()`;
  `idle_waits()` returns `pool`/`memory` spans and drops `slot` when the rows file is there;
  `pipeline_counts()` returns `machine_waits`.
- `scripts/sdlc.py`: `gate_queue()` gives `cause`; `status` prints it; new `machine_use(home)`;
  `park_line()` words a park on the machine apart.
- `scripts/board.py`: `state()` carries `machine`; `_mark_machine_waits(changes, queue)`.
- `scripts/board.html`: the machine line in the gate-queue strip (`machineLine()`), the card's
  `waiting for the machine:` line (`machineWait()`), both by `h()`.
- `scripts/metrics.py`: `READY_CAUSES`/`IDLE_CAUSES` gain `pool`, `memory` after the timed
  causes; `READY_TIMED`/`IDLE_TIMED` name the timed causes; docstring's trailer contract extended.
- `scripts/closing.py`: `_ready_split()` and `_idle_split()` pass the rows' spans.
- `scripts/retro.py`: `IDLE_SPLIT`; `READY_NAMES`/`IDLE_NAMES` name the new causes; `_pipeline()`
  gains `machine`; `_pipeline_speed_text()` prints it.
- Tests: `tests/test_gate_queue.py`, `tests/test_machine.py`, `tests/test_board.py`,
  `tests/test_board_browser.py`, `tests/test_metrics.py`, `tests/test_retro.py`,
  `tests/test_modules.py` (pins), and the two existing folder-unchanged tests in
  `tests/test_machine.py` (`test_an_agent_past_the_wait_leaves_the_folder_as_it_was`,
  `test_an_accept_past_the_wait_records_nothing`), which now allow the one wait row R10 asks
  for, and `test_each_heavy_step_asks_its_level`'s stand-in, which takes the new keywords; the
  same stand-in in `tests/test_gate_queue.py::test_each_gate_asks_its_level`; the old split
  tests in `tests/test_metrics.py` and `tests/test_modules.py`, which pin the cause tuples and
  `idle_waits()`' keys; the `gateQueue(q)` regexes in `tests/test_board.py`, now `gateQueue(q, m)`;
  and close's exact field sets in `tests/test_archive.py`, which gain the machine's fields at 0.
- Docs: `AGENTS.md` (the factory paragraph), `docs/REFERENCE.md` (trailer fields, the band and
  the card), `plugins/factory/README.md` (holds, the cause, `runs/machine-waits.jsonl`),
  `scripts/metrics.py`'s docstring.

## Work order

1. **The ticket's cause, read and shown** (R1, R6): both `read_ticket()`s, `gate_queue()`,
   `status`'s queue line. Tested with a ticket written by hand, old and new.
2. **The waiting step publishes its cause** (R2): `machine_slots()` rewrites its ticket when the
   cause it waits on changes. Tested with `_short_of_memory` stubbed, reading the ticket while
   the step waits in a thread.
3. **The memory reading and the hold** (R5, R4): `MACHINE_READING` written at each read; the hold
   taken once the slots are held and dropped on every way out; a dead hold cleared by
   `machine_slots()` alone.
4. **The wait's row** (R10, R3): `step`/`record` from every caller, the row appended when the step
   waited past the grace, expired or not; every recording write swallowed on `OSError`.
   `RESOLVE_RECORDS` gains the file.
5. **Core's copies and reader** (R11, pins): `factory_records.py`'s constants, `read_hold()`,
   `machine_waits()`.
6. **The board and its band** (R7, R8, R16): `sdlc.machine_use()`, `board.state()`'s `machine`,
   `_mark_machine_waits()`, the page.
7. **The park on the machine** (R9): `park_line()`.
8. **Measuring** (R12, R13): `metrics.py`, then `closing.py`.
9. **The retrospective** (R14, R15).
10. **Docs** (R17).

A row's `pool` and `memory` are seconds, not spans: for the splits, `machine_spans()` lays a row's
span out as `pool` first, then `memory`, in proportion; a row with neither is `unknown` and
claims nothing in the splits (it falls to `rest`). The retro reads the seconds as recorded.

Close writes `wait_pool`/`wait_memory` and `idle_pool`/`idle_memory` on every split it writes from
now on, 0 when the branch has no rows: a change closed before this change has none of them, and
the retro takes each new cause's share over the lines that carry it.

`park_line()` keeps its `; ` between what is held and when, so `status`'s two-line split still
reads: `waited past the limit for the machine: slots; retry …, deadline …`.

## Tests

- R1: `test_gate_queue.py::test_a_ticket_without_a_cause_still_reads`; the existing
  `test_the_queue_copies_are_the_factorys` gains a ticket with a cause in its parametrize.
- R2: `test_gate_queue.py::test_a_waiting_ticket_names_its_cause` (both causes).
- R3: the existing queue tests unchanged; `test_gate_queue.py::test_a_wait_that_cant_be_recorded_still_runs_its_step`.
- R4: `test_machine.py::test_a_step_holding_slots_says_so_and_clears_it`,
  `test_a_dead_hold_is_cleared_by_the_factory_alone`.
- R5: `test_machine.py::test_each_memory_reading_is_kept_for_the_board`.
- R6: `test_gate_queue.py::test_status_names_each_waits_cause`.
- R7, R16: `test_board.py::test_the_band_shows_the_slots_in_use_by_kind`,
  `test_reading_the_machine_writes_nothing`.
- R8: `test_board.py::test_a_card_says_its_step_waits_for_the_machine`;
  `test_board_browser.py::test_a_machine_wait_shows_on_its_card` (skips without Chromium); a
  static check that the page builds both lines through `h()`.
- R9: `test_board.py::test_a_park_on_the_machine_reads_apart_from_a_host_park`; the pin in
  `test_modules.py`.
- R10: `test_machine.py::test_each_heavy_step_records_its_wait` (five steps),
  `test_a_step_that_never_waited_records_nothing`, `test_an_expired_wait_is_recorded`.
- R11: `test_machine.py::test_machine_wait_rows_read_old_and_odd_shapes`; pins in
  `test_modules.py`.
- R12: `test_metrics.py::test_machine_waits_split_ready_wait_and_idle`,
  `test_the_causes_still_add_up_with_machine_waits`.
- R13: `test_metrics.py::test_a_wait_recorded_twice_counts_once`.
- R14: `test_retro.py::test_a_line_without_machine_fields_is_still_split`.
- R15: `test_retro.py::test_the_retro_counts_machine_waits_by_step_and_cause`,
  `test_no_machine_wait_reads_as_none`.
- Round 1's review added: `test_archive.py::test_close_splits_the_machines_waits_from_the_branch`
  (R12, R13 through close), `test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds`
  (R2, R10), `test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first` (R10),
  `test_board.py::test_reading_the_machine_opens_no_slot_lock` (R7, R16) and
  `test_retro.py::test_memory_dominates_when_it_held_the_more` (R15).
- R17: the gate's doc tests (`test_feature_map.py`, the doc pins).

## Rollback

`git revert` undoes the code. What it leaves: hold files (`sdlc-factory-gate-hold-*.json`/`.lock`)
and `sdlc-factory-machine-reading.json` in the git common dir, which nothing reads after a revert
and which a live step removes or rewrites; remove by hand with
`rm "$(git rev-parse --git-common-dir)"/sdlc-factory-gate-hold-* "$(git rev-parse --git-common-dir)"/sdlc-factory-machine-reading.json`
once no factory step runs. `runs/machine-waits.jsonl` rows already committed with a change stay in
history, unread; `Close` commits already carrying `wait_pool`/`idle_pool` fields stay, and the
reverted retro reads them as unknown keys, which it ignores.
