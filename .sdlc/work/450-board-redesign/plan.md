---
id: 450
slug: board-redesign
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 450 — Board redesign: header, machine strip, attention band and collapsible cards · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/factory_records.py`: two new readers, `run_span()` (R1) and `file_notes()` (R2), and
  `gate_record()`, the matcher of the four gate-record shapes R2's pin reads. Reuses
  `timed_rows()`, `land_sinces()`, `builder_started()`, `opening()`, `VERDICT_RE`, `CHANGE_RE`,
  `KEPT_RE`, `DROPPED_RE`, `DECISION_RE`, `LEDGER_RE`, `read_unrun()`, `gate_attempts()` and
  `vouched_in()`.
- `scripts/board.py`: `_entry()` computes the records ledger for both modes, adds `run` (factory
  only, `elapsed` from the state's `now`) and `file_notes` (the module's notes plus `notes.md`
  and `findings.md`, from what the card already read); `register()` copies `found["all"]`'s
  groups and rows, adding `group: "ready"` to nit rows.
- `scripts/board.html`: the redesign. Theme variables under `:root`, the system's dark and
  `[data-theme]`; header (Seeds button, repo over `#totals` and the live dot, state links,
  collapse-all and theme switches); the Machine strip (`machineLine()` meter and words,
  `gateQueue()` rows, `waitingRows()`); `render()` builds the attention band, the divider and
  the flow; `columnOrder()` without `NARROW`; `card()` reordered into a `.card-wrap` with its
  chevron, a collapsed line and a footer; the findings meta for both shapes (R4); the seeds
  drawer on the left with filter pills, a boxed Next up with Copy, and one waiting section; the
  change drawer's `#d-meta`, `#d-needs` and grouped files with notes. Pure helpers move inside a
  `// ---- cards` … `// ---- end cards` section so node tests can run them.
- `tests/test_board.py`: new tests for R1, R2, R3, R4, R6's source rule, R7's node test, R13,
  R14; the pinned tests R12 names edited to the new strings (the render key, `columnOrder()`);
  the fixture test extended for R15.
- `tests/test_modules.py`: R2's pin of `gate_record()` against `factory.py`'s path builders.
- `tests/test_board_browser.py`: R5, R6, R8, R9, R10, R11 tests; the seeds test's count read
  from the button's accessible name.
- `tests/fixtures/board/changes/` (new `017-draft-sort`, `018-draft-undo`; `005-draft-sharing`
  gets `plan.md`; `014-draft-notify` gets `build/round-1.gate.md`) and
  `tests/fixtures/board/build.sh` (vouches each `build/*.gate.md` in the records ledger).
- `docs/REFERENCE.md`, `docs/FEATURES.md` (entries for `attention band` and `Machine strip`),
  `plugins/factory/MACHINE.md`, `plugins/factory/README.md`: the board's layout as it now is.
  `skills/dashboard/SKILL.md` was read and left alone: its description names no layout.
- `.sdlc/work/450-board-redesign/checks.md`: R16's `## Board docs` check.

## Work order

1. **Server fields.** `factory_records.run_span()` and `file_notes()` with `gate_record()`;
   `board._entry()` sets `run` and `file_notes`; `register()` gives nit rows their group. Tests
   for R1, R2 (both halves), R3 and R14, red first.
2. **Fixture.** A stalled change, a held change waiting on an open one, a plan on 005, a FAIL→PASS
   round gate on 014 vouched by `build.sh`; the fixture test asserts each (R15).
3. **Page: cards and layout.** The `// ---- cards` section, `card()` reordered with footer,
   chevron and collapsed line, findings for both shapes (R4 node test); `columnOrder()` and
   `render()`'s band, divider and flow (R6); the header and its switches (R5, R8, R9); edited
   pinned tests (render key, column order).
4. **Page: strip and drawers.** `machineLine()`'s meter and cpu, `gateQueue()` rows,
   `waitingRows()` (R7 node test); the seeds drawer (R10) and the change drawer (R11).
5. **Browser tests** for R5, R6, R8–R11 on the fixture, with the existing ones green.
6. **Docs** (R16) and `checks.md`.

## Tests

- R1: `test_a_factory_card_times_its_run` (test_board.py): no rows, rows only, decided, decided
  with a landing approver row excluded, a card built by hand.
- R2: `test_each_file_gets_its_note` (test_board.py), one folder holding each kind, the whole map;
  `test_the_gate_records_file_notes_reads_are_the_factorys` (test_modules.py).
- R3: `test_the_register_gives_nits_the_ready_group` (test_board.py).
- R4: `test_a_cards_findings_never_print_an_object` (node over the page's `card()`).
- R5: `test_the_header_reads_in_order` (browser).
- R6: `test_the_attention_band_leads_the_flow` (browser, 1280 and 600 px);
  `test_needs_you_and_stalled_lead_at_every_width` (source) replaces the phone-width one.
- R7: `test_the_strip_says_cpu_only_when_read` (node over `machineLine()` and `gateQueue()`);
  the browser fixture test finds a Waiting on others row.
- R8: `test_cards_collapse_and_expand` (browser).
- R9: `test_the_theme_switch_is_remembered` (browser).
- R10: `test_the_seeds_drawer_filters_from_the_left` (browser); the existing seeds test.
- R11: `test_the_change_drawer_groups_its_files` (browser).
- R12: the existing source tests, the render-key one edited to the new array.
- R13: `test_the_bands_keep_their_place` (source).
- R14: `test_status_json_carries_no_board_fields`; the existing route, method, host and
  `tests/test_stalled.py` tests unedited.
- R15: `test_the_board_fixture_shows_every_card_state`, extended.
- R16: `checks.md`'s `## Board docs`.

## Rollback

`git revert` undoes all of it: the board writes nothing to the repo or the git common dir. What a
revert leaves is in the person's browser: `localStorage`'s `sdlc-board-theme` and
`sdlc-board-collapsed:<repo_id>` keys, which the reverted page never reads; clearing the site's
data for `127.0.0.1:<port>` removes them.
