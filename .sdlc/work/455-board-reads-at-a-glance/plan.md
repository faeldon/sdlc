---
id: 455
slug: board-reads-at-a-glance
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 455 — The board reads at a glance · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: `next_up()` returns `startable` (R1), computed beside `taken_ids` from
  `every` (the ready ideas and bugs) and `nits`; `_next_themes()`'s waiting rows carry
  `severity` (R26), by the ready rows' own `e["fields"].get("Severity") if is_bug(e)`;
  `opened_at()` moves here from `closing.py`, unchanged, beside `OPENED_FORMAT` (R9).
- `scripts/closing.py`: `opened_at()` removed; `_lead()`'s caller becomes `sdlc.opened_at()`.
- `scripts/factory_records.py`: `held_since()` (R8, the `SINCE_RE` match of a record with a
  `HELD:` line), `SESSION_STARTS` and `builder_model()` (R16), and in `card_reading()` each
  round's `gate` and a `land_rounds` list (R19), the gate read through `vouched_in()` and
  `read_gate_attempts()`, as `_file_note()` reads it. As built: one `round_gate()` reads a gate
  record, and one `_round()` reads a round's reviews, arbiter and gate for both lists; a landing
  round's reply that doesn't read adds no problem to the card (the build rounds' own problems are
  unchanged).
- `scripts/board.py`: `register()`'s `count` (R2); `_entry()` adds `opened`, `opened_ago`,
  `quiet_ago`, `size` and `held_since` (R9, R15, R17, R7); `_mark_waits()` takes the clock and
  sets `waited` and `waited_from` (R7); `_mark_machine_waits()` copies `weight` (R21);
  `history_samples()` reads `runs/step.md` at each `Close` commit's parent and keys by depth,
  `typical_times()` builds both keys (R23); `_progress()` and `_land_progress()` look the depth
  key up first and return `basis` (R18, R24).
- `scripts/board.html`: `svgEl()` beside `h()`, and `ICONS`/`icon()` at the head of the cards
  section (R14); the header's totals (R3); `machineLine()`, `gateQueue()`, `waitingRows()`
  (R4–R7); one attention section, the stripes, Landing's subtitle and the empty icon (R10–R13);
  the size line, the foot, `roundRows()`, `machineWait()`, no decision pill (R15, R17–R19,
  R21, R22); `roundsTable()` in the drawer (R20); `seedRow()`, `seedsView()`, the copy buttons,
  the live region and the kind tints (R25, R27–R29).
- `tests/test_next_up.py`: R1 and R26's tests.
- `tests/test_board.py`: the node harness's stand-in `document` gains `createElementNS`, and
  `_run_cards()` also takes `svgEl()`; the new tests the spec names, and the old page-word tests
  updated (the strip, `progressRow`/`roundRow`, `nothing waiting here`, the Landing subtitle,
  the estimate words, `machineWait`'s words, the register count).
- `tests/test_board_browser.py`: `#totals`, the attention band, the strip, the machine wait,
  the Seeds row's severity words and the copy tests, to the new page.
- `tests/test_modules.py`: `held_since()` pinned against `holding.held_record()` over
  `HELD_TEXTS` (R8).
- `tests/test_archive.py`: its two `opened_at` tests call `sdlc.opened_at` (R9).
- `tests/test_gate_queue.py`: `test_the_machine_doc_quotes_what_the_code_prints` checks the new
  strip words (R30).
- `tests/fixtures/board/changes/…`: a builder start row on a building factory change (the held
  change with `SINCE:` is already there as 018). As built: 005's `runs/session-start.jsonl`
  (opus, high) and a `DEPTH: light` line in its `runs/step.md`, so the browser test
  `test_a_cards_size_line_names_its_builder` reads all four parts. No fixture card was made
  quiet: `quiet` is covered by the node test of the foot and `test_quiet_follows_status_s_hours`.
- `plugins/factory/MACHINE.md`: the strip section quotes the new words (R30), and its worked case
  says the meter shows one slot booked rather than quoting the old sentence.
- `docs/REFERENCE.md`, `docs/FEATURES.md`: the board's paragraphs and lines (R31). As built,
  FEATURES.md's `card` and `step track` lines were brought up to date as well.
- `.sdlc/work/455-board-reads-at-a-glance/checks.md` (new): *opened_at lives beside
  OPENED_FORMAT* and *The docs say the board's new words* (R9, R31).

Reused, never re-derived: `sdlc.frontmatter_list()`, `sdlc.OPENED_FORMAT`, `sdlc.QUIET_HOURS`,
`sdlc._section()`/`_body_of()`, `sdlc.metrics.requirements()`, `sdlc.is_unfilled()`,
`factory_records.read_step()` (it already reads `depth`), `vouched_in()`,
`read_gate_attempts()`, `_json_rows()`, `SINCE_RE`/`HELD_RE`, `dur()` and `plural()` in the page.

## Work order

1. **The register's count (R1, R2, R26).** `startable` and waiting-row severity in `sdlc.py`,
   then `register()`'s `count`. Tests: `test_startable_leaves_out_taken_and_waiting_seeds`,
   `test_a_waiting_bug_carries_its_severity`, `test_the_register_is_status_s_ranking`.
2. **`opened_at()` moves (R9),** and the card's `opened`/`opened_ago`; `checks.md`'s first
   section. Tests: the two `test_archive.py` tests, `test_a_card_says_when_it_was_opened`.
3. **The records the card reads (R8, R16, R19).** `held_since()`, `builder_model()` and
   `SESSION_STARTS`, the rounds' `gate` and `land_rounds`. Tests: the `test_modules.py` pin,
   `test_card_reading_reads_each_rounds_gate_and_the_landing_rounds`.
4. **The card's server fields (R7, R15, R17, R21).** `size`, `quiet_ago`, `held_since`,
   `waited`/`waited_from`, the machine wait's `weight`. Tests:
   `test_a_cards_size_reads_its_records`, `test_quiet_follows_status_s_hours`,
   `test_a_waiting_card_says_how_long_it_has_waited` (server half),
   `test_a_card_says_its_step_waits_for_the_machine`.
5. **Typical times by depth (R23, R24, R18's `basis`).** Tests:
   `test_typical_times_split_by_depth`, `test_a_card_times_its_step_by_its_depth`, the estimate
   tests updated for `basis`.
6. **The page's builders (R14)** and the harness's `createElementNS`: `svgEl()`, `icon()`.
   Test: `test_icons_are_built_never_parsed`.
7. **Header and strip on the page (R3–R7).** Node tests of `machineLine()`, `gateQueue()`,
   `waitingRows()`; the static tests of the subtitle and the row's wrap.
8. **Attention band and colour (R10–R13).** CSS stripes, one section, the empty icon; the static
   and browser tests.
9. **The card body (R15, R17–R19, R21, R22) and the drawer's table (R20).** Node tests of
   `card()`, `roundRows()`, `roundsTable()`, `machineWait()`.
10. **The register drawer (R25, R27, R28) and colours (R29).** Node tests of `seedRow()` and
    `seedsView()`, the copy browser tests, the contrast test.
11. **Docs (R30, R31)** and `checks.md`'s second section; `test_feature_map.py` and
    `test_the_machine_doc_quotes_what_the_code_prints`.

## Tests

- R1: `test_next_up.py::test_startable_leaves_out_taken_and_waiting_seeds`.
- R2: `test_board.py::test_the_register_is_status_s_ranking`, updated.
- R3: `test_board.py::test_the_subtitle_names_no_base_branch`; the browser `#totals` assertion.
- R4, R5, R6: `test_board.py::test_the_strip_says_cpu_only_when_read`, rewritten;
  `test_a_strip_row_never_breaks_a_word`.
- R7: `test_board.py::test_a_waiting_card_says_how_long_it_has_waited` (server and node).
- R8: `test_modules.py::test_held_since_reads_as_the_hold_does`, over `HELD_TEXTS`.
- R9: `test_archive.py`'s two `opened_at` tests; `test_a_card_says_when_it_was_opened`;
  `checks.md` *opened_at lives beside OPENED_FORMAT*.
- R10: `test_needs_you_and_stalled_lead_at_every_width`, rewritten; browser
  `test_the_attention_band_leads_the_flow`, rewritten, and an empty-band browser test.
- R11: `test_a_cards_state_is_its_stripe_alone`; a node test of `deployCard()`'s class.
- R12: `test_the_page_says_shipping_only_from_the_marker`, updated.
- R13: `test_an_empty_column_says_so`, rewritten.
- R14: `test_icons_are_built_never_parsed`.
- R15, R16: `test_a_cards_size_reads_its_records`; a node test of the size line;
  `test_every_shared_name_is_the_factorys` covers `SESSION_STARTS`.
- R17: a node test of `card()`'s foot; `test_quiet_follows_status_s_hours`.
- R18: a node test of the estimate line and its title; the page-word and fraction tests updated.
- R19: `test_card_reading_reads_each_rounds_gate_and_the_landing_rounds`; a node test of
  `roundRows()`.
- R20: a node test of `roundsTable()`.
- R21: `test_a_card_says_its_step_waits_for_the_machine` (`weight`); a node test of
  `machineWait()`.
- R22: a node test of a READY and an ESCALATE card at `test`.
- R23: `test_typical_times_split_by_depth`. R24: `test_a_card_times_its_step_by_its_depth`.
- R25: a node test of `seedRow()`. R26: `test_next_up.py::test_a_waiting_bug_carries_its_severity`.
- R27: the two browser copy tests, moved to the label and the live region; a node test of the
  ready rows' buttons.
- R28: a node test of `seedsView()` under `all` and `ready`.
- R29: `test_the_new_colours_meet_contrast`.
- R30: `test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints`.
- R31: `checks.md` *The docs say the board's new words*; `test_feature_map.py`.
- R32 (added by D3, the person's direction R1): `test_a_waiting_row_says_why_in_plain_words`, a
  node test of `waitingRows()` over an approving hold, a plain hold and a `depends_on:` wait,
  failing if `held` or `depends_on` appears in any row. The row's words come from one
  `waitWords()` beside `waitingRows()`, reading the card's `held` and `held_approves`, which
  `_entry()` already carries. The two older row tests and the browser strip test (fixture 018, a
  plain hold) now quote the new words, as do `REFERENCE.md`, `MACHINE.md` and the factory README.

## Rollback

`git revert` undoes all of it: the board writes nothing, and the change adds no command, config
key, record or write. `status --json`'s `next_up` gains `startable`, an addition no reader
depends on yet; a revert removes it with the rest.
