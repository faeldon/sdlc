---
id: 287
slug: board-shows-the-register
kind: plan
created: 2026-12-06
updated: 2026-12-06
---

# 287 — The board shows the register and the seeds being drafted · plan

> Written after reading `scripts/board.py`, `scripts/board.html`, `scripts/factory_records.py`,
> `next_up()`/`_next_themes()` in `scripts/sdlc.py`, the seed path in
> `plugins/factory/scripts/factory.py` (`seed_entries()`, `seed_ids()`, `_seed_draft()`,
> `cmd_seed_spec()`, `_other_folders()`) and the board and module tests.

## Files to change

- `scripts/sdlc.py`: `next_up()`'s `seed()` rows gain `severity`, `priority`, `after`;
  `_next_themes()` takes the waiting entries (`pending`, already built) as a new argument, gives
  its nit rows `cost`, `issues: []`, `after: []`, and each group a `waiting` list. No printing
  changes. Reuse: `entry_priority()`, `is_bug()`, `entry_issues()`, `entry_kind()`,
  `entry_theme()`, `_age_days()`.
- `scripts/factory_records.py`: a new section at the end, "a seed's private folder": `SEEDS`,
  `SEED_ENTRY`, `SEED_OPENED`, `ENTRY_RE`, `DRAFT_TITLE_RE`, `ENTRY_TITLE_RE` (the factory's
  names and values), `seed_entries()` (a copy of the factory's), `seed_draft(folder, now)` and
  `seed_drafts(home, now)`. Reuse: `SPEC_SESSIONS`, `SPEC_DRAFT`, `COSTS`, `_json_rows()`,
  `AGENT_TIMEOUT`, `REPORTS`.
- `scripts/board.py`: `state()` gains `register` (`register()`, one `sdlc.next_up()` call on
  `sdlc.analyze(root)["open"]`, reshaped to `{count, groups, next}`, a `problem` on an exception)
  and `seed_drafts` (`sdlc.factory_records.seed_drafts(home, now)`); the module docstring says so.
- `scripts/board.html`: a header button `#seeds` with the count, `seedsView()` filling the drawer
  (files nav and Raw hidden), `seedCard()` in Designing, the render key covering both.
- `tests/test_board.py`: R1/R3 register test, R4–R6 seed-card tests, R8 extensions to the
  read-only tests, R9 page test.
- `tests/test_sdlc.py`: R2 `test_next_up_rows_carry_their_entry_lines`.
- `tests/test_modules.py`: the new names in `RECORD_NAMES` (`ENTRY_RE` beside sdlc.py's own in
  `UNRELATED`), a check that no other core file spells the seed folder's names, and R7's
  `test_the_seed_reader_is_a_pinned_copy`.
- `tests/test_board_browser.py`: a case clicking the count and finding the marked row. The fixture
  gains `changes/inbox.md`, `changes/seed-entry.md` and `changes/seed-intent.md`, flat files, since
  a new folder in `changes/` would read as a change; `build.sh` commits the register on `main` and
  makes a seed folder under a self-ignoring `.sdlc/reports/`, its spec-writer session started
  as it builds, so the UI review's shots show a running seed card too.
  `test_the_board_fixture_shows_every_card_state` asserts both.
- `tests/test_board.py`'s two pins of the render key (`test_the_render_key_holds_what_is_shown`,
  `test_needs_you_comes_first_at_phone_width_and_nowhere_else`): the page's one
  `JSON.stringify` key now also holds the seed cards and the register, as
  `[NARROW.matches, st.changes, drafts, reg]`, so a poll still rebuilds only when what shows
  changes.
- `README.md`, `docs/REFERENCE.md` (The board), `AGENTS.md` (the board's and the factory's
  paragraphs: the seed folders among core's reads).

## Work order

1. **Register rows (R2, R3 data).** Red: `test_next_up_rows_carry_their_entry_lines`. Green: the
   `next_up()`/`_next_themes()` additions. Run the status/next_up tests to show the printed text
   didn't move.
2. **Register on the board (R1, R3).** Red: `test_the_register_is_status_s_ranking`. Green:
   `board._register()` and the `state()` key.
3. **Seed cards (R4–R6).** Red: the two seed-card tests. Green: `factory_records` section and the
   `state()` key.
4. **The pin (R7).** Red: the pinned-copy test and the name checks. Green: names in place.
5. **Read-only (R8).** Extend `test_the_board_writes_nothing` and
   `test_file_never_leaves_an_open_change_s_folder` with a seed folder and a register.
6. **The page (R9).** Red: `test_the_seeds_view_and_seed_cards_are_built_from_the_state`. Green:
   the HTML/JS; then the browser case.
7. **Docs.** README, REFERENCE.md, AGENTS.md.

## Departures while building

- The seed-name check (`test_no_seed_folder_is_named_outside_its_reader`) flags a string naming
  `seeds/` or `entry.md`, and a path joined with `"seeds"`, `"entry.md"` or `"opened"`: core
  already uses `"seeds"` and `"opened"` as plain dict keys, so a bare word can't count.
- A card's title falls back to the lead entry's heading (R6), where `factory.py`'s `_seed_draft()`
  falls back to the slug, so the pin compares titles only where the draft has its heading.
- A draft whose `intent.md` won't read is a problem line, its tier unknown, and it follows a
  Tier 2's rule (`undrafted` with no session or draft).

## Tests

- R1, R3: `tests/test_board.py::test_the_register_is_status_s_ranking`.
- R2: `tests/test_sdlc.py::test_next_up_rows_carry_their_entry_lines`; the existing status and
  next_up tests, unedited, show the printed text stays.
- R4, R6: `tests/test_board.py::test_a_seed_folder_shows_a_card_until_it_opens`.
- R5, R6: `tests/test_board.py::test_a_seed_card_says_whether_its_spec_writer_runs_or_its_draft_waits`.
- R7: `tests/test_modules.py::test_the_seed_reader_is_a_pinned_copy`,
  `test_every_shared_name_is_the_factorys` (unedited), `test_the_record_readers_live_in_factory_records`
  and `test_no_seed_folder_is_named_outside_its_reader`.
- R8: `test_the_board_writes_nothing`, `test_file_never_leaves_an_open_change_s_folder`,
  `test_the_board_answers_three_gets_and_nothing_else`.
- R9: `test_the_page_is_self_contained_and_never_parses_data_as_html`,
  `test_the_seeds_view_and_seed_cards_are_built_from_the_state`, and the browser case in
  `tests/test_board_browser.py` (skips without Playwright).

## Rollback

`git revert` undoes all of it. The board writes nothing and the change adds no record, so nothing
outside the repo is left behind; `/state.json` readers lose the two new keys.
