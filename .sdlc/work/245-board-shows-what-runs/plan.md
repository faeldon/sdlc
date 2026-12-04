---
id: 245
slug: board-shows-what-runs
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 245 — The board shows what is running, and only what needs you under Needs you · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/board.py`: `_Live` watches a signature of `scripts/*.py` (beside `SOURCE`) and reloads
  the pair through a fresh `sdlc.py`'s own `_load_board()` (R1, R2); `_entry()` sets `shipping`
  through `sdlc.shipping_of()` and `opened_by` from `rec` (R8, R18); `next_action()` names a ship
  under way (R9); `autopilot_band()` and `_lock_held()` (`train_run_held()` becomes a call to it),
  `AUTOPILOT_RUN_LOCK`, `AUTOPILOT_ENDED_SHOWN`, `state()`'s `autopilot` (R11–R15); `route()`'s
  `/autopilot` (R16); the docstring (four routes, the reload of the pair, the band).
- `scripts/sdlc.py`: `SHIP_MARKER`, `SHIP_STEPS`, `SHIP_STALE`, `_write_ship_marker()`,
  `_mark_shipping()` (resolves the change quietly, writes nothing to stdout), `shipping_of()`
  beside `mend_running()` (R3–R6); `--shipping` on `base`, `resolve`, `preflight`, `accept`,
  `findings` (R3); `cmd_ship()` unlinks the marker after the stamp (R5); `needs_of()` and
  `column()` read `shipping` (R7, R8); `status`'s open-change loop sets it and `_change_lines()`
  prints `· shipping: <step>` (R8).
- `scripts/factory_records.py`: copies `AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK`, `REPORTS`,
  `review_debt()`, `change_risk()` (with `RISK_OTHER`), plus `AUTOPILOT_FILES` (the route's two
  names) and `autopilot_state(text)`, the band's parser (R13, R15). Reuse `cost()` for the
  dollars. As built: the lock's name lives here with the state's, not in `board.py` beside
  `TRAIN_RUN_LOCK` as the spec's design sketched, since R13 names `factory_records` and
  `test_no_factory_record_is_named_outside_its_reader` then keeps it there.
- `scripts/board.html`: the `shipping:` line on a card (R9), Landing's subtitle (R9), the
  `body.autopilot` border and `#autopilot` band (R17), the `autopilot` mark (R18).
- `skills/ship/SKILL.md`, `skills/ship/conflict.md`: `--shipping` on every `base`, `resolve`,
  `preflight`, `accept`, `findings` call; a `preflight <NNN> --shipping` before a fix answer's
  edits; one sentence that the marker is state, not one of the writes before the WAIT (R10).
- `AGENTS.md`: `SHIP_MARKER` beside `UPDATE_CACHE` and `CI_CACHE`; autopilot's state, run lock and
  report folder among core's reads of the factory (R19).
- `docs/REFERENCE.md` (*The board*): the ship marker and the autopilot band, a line each.
- `tests/test_board.py`: R1, R2, R6–R9, R11, R12, R14–R18 tests; the existing reload test's
  `"restart" not in` flips to `in` (R2 makes every reload error say restart), and it copies all
  of `scripts/*.py` since the reload now loads `sdlc.py` beside `board.py`.
- `tests/test_ship_marker.py` (new): R3, R4, R5 against real worktrees.
- `tests/test_skills.py`: `test_ship_marks_every_step` (R10).
- `tests/test_modules.py`: `test_the_bands_figures_are_autopilots` (R13),
  `test_agents_md_names_every_state_write_and_factory_read` (R19).
  `RECORD_NAMES` and `RECORD_FILES` gain the autopilot names, so no other core file spells them.
- `tests/test_skills.py`: `test_ship_s_skill_stays_under_its_budget` rises from 480 to 483 lines
  for R10's `--shipping` sentence, which binds every ship run (as 210's did).
- `tests/test_board.py`'s `test_status_records_only_gain_keys` gains `shipping` among the keys
  `status` adds (R8).
- `scripts/board.py` loses `_load()` and `_mtime()`: `_Live` now loads the pair (`_load_pair()`).

## Work order

1. **A: the pair reloads.** `test_a_changed_sdlc_py_is_reloaded_with_the_board` and
   `test_an_sdlc_py_that_wont_load_keeps_the_old_pair_and_says_restart`, red; then `_Live`'s
   signature and `_load_pair()`; the existing reload test moved onto a full copy of `scripts/`.
2. **B1: the marker is written and removed.** `SHIP_MARKER`, `_write_ship_marker()`, the flag on
   each command, `ship`'s unlink; R3, R4, R5 tests.
3. **B2: the marker is read.** `shipping_of()` (R6), `needs_of()`/`column()` (R7, R8), the board's
   and `status`'s readings (R8), `next_action()` and `PRECEDENCE` (R9), the page and subtitle (R9).
4. **B3: ship passes the flag.** `skills/ship/*.md` and `test_ship_marks_every_step` (R10).
5. **C1: the band's state.** `factory_records` copies and `autopilot_state()` (R13, R15),
   `autopilot_band()` and the lock read (R11, R12, R14), `opened_by` (R18).
6. **C2: the route and the page.** `/autopilot` (R16), the band and mark in `board.html` (R17, R18).
7. **R19 and the docs.** AGENTS.md, REFERENCE.md, `board.py`'s docstring; the pin test.

## Tests

- R1: `test_a_changed_sdlc_py_is_reloaded_with_the_board` (`tests/test_board.py`).
- R2: `test_an_sdlc_py_that_wont_load_keeps_the_old_pair_and_says_restart`; the existing
  `test_a_board_that_wont_reload_says_so_on_the_page`, and the reload test's flipped assertion.
- R3: `test_ship_steps_write_their_marker_only_when_shipping` (`tests/test_ship_marker.py`).
- R4: `test_the_ship_marker_dirties_nothing_and_changes_no_output` (portable).
- R5: `test_ship_removes_the_ship_marker`.
- R6: `test_a_stale_or_finished_ship_marker_reads_as_none`.
- R7: `test_a_ship_under_way_needs_nothing_but_its_question`.
- R8: `test_a_ship_under_way_sits_under_landing`; the extended
  `test_status_places_each_change_under_its_board_column`.
- R9: `PRECEDENCE` rows `shipping` and `shipping asking`; `test_the_page_says_shipping_only_from_the_marker`.
- R10: `test_ship_marks_every_step` (`tests/test_skills.py`).
- R11: `test_reading_autopilot_creates_nothing_and_holds_nothing`, `test_no_autopilot_state_no_lock_probe`.
- R12: `test_a_running_autopilot_fills_the_band`.
- R13: `test_the_bands_figures_are_autopilots` (`tests/test_modules.py`), and the existing
  `test_every_shared_name_is_the_factorys`.
- R14: `test_an_ended_or_interrupted_run_says_so`.
- R15: `test_an_unreadable_autopilot_state_is_the_bands_problem`.
- R16: `test_the_autopilot_route_serves_only_its_two_files`.
- R17: `test_the_band_shows_only_from_state_autopilot`.
- R18: `test_a_card_autopilot_opened_carries_its_mark`.
- R19: `test_agents_md_names_every_state_write_and_factory_read` (`tests/test_modules.py`).

## Rollback

`git revert` undoes all the code and docs. What it does not undo: ship markers
(`sdlc-ship.<NNN-slug>.json`) already written in a repo's git common dir by a ship run with this
version. They are inert once the code is gone (nothing reads them), stop counting after three
hours anyway, and are removed with `rm "$(git rev-parse --git-common-dir)"/sdlc-ship.*.json`.
