---
id: 457
slug: one-action-row-and-drawer-head
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 457 — One action row on a card that waits on the person, and a drawer head that follows the card · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/board.py`: `yours(entry)` (new, pure) beside `unbuilt_row()`, with its state table
  (`YOURS_WHY`, the escalation needs' prefixes); `_entry()` stores `entry["yours"]` last, after
  `next` and `column`. `_mark_loops()` and `_mark_waits()` already read `needs`, `next` and
  `column` again for a train card with no loop and a held card, so each sets `yours` again after
  them, or the row would say the old need. `next_action()`'s docstring drops "follows the card's
  `needs you:` line". Reuses `UNBUILT_ROW`, `unbuilt_hover` and `next_action()`; calls nothing of
  `sdlc`'s.
- `scripts/board.html`:
  - CSS: `.yours` and its three colours, `.d-yours`, `.d-row`, `.d-pill`, `.d-issue` (as `.d-raw`);
    the rules of the removed lines go (`.needs`, `.pill-needs`, `.pill-stall`, `.badge.answered`,
    `.foot .next`, `.d-needs`). `.flag` stays: `seedsView()` still uses it.
  - Markup: `#d-needs` becomes `#d-yours` (`tabindex="-1"`), and a `#d-row` under the title holds
    the row, size line and foot.
  - Cards section: `COLUMNS` moves into it (so `drawerHead()` runs under node); new `ICONS`
    (`flag`, `flag-check`, `wrench`, `stop`, `check`, `arrow-straight`, `arrow-detour`, `github`),
    `actionRow(c)`, `yoursSection(c)`, `drawerHead(c)`; `card()` loses its flags, needs line,
    stalled line, `next:` line, problems fold and answered badge, and puts the row under the title;
    the collapsed pill is the live step, else the first badge; `dur()` gains days (R15);
    `decisionWord()` goes.
  - Outside it: `drawerMeta()` goes; `openDrawer(name, at)` places what `drawerHead()` and
    `yoursSection()` return and focuses `#d-yours` when opened from the row; the board's click
    handler checks `[data-yours]` first; the Copy branch moves from `#d-doc`'s listener to one on
    `#drawer`; `openSeeds()` empties `#d-yours` and `#d-row`.
- `tests/test_board.py`: the new tests below; rewrites `test_a_needs_card_names_what_it_needs`
  (as `test_a_card_says_what_it_needs_once`), `test_no_card_shows_the_decision_pill` and
  `test_the_page_labels_a_landing_track_and_says_why_it_stopped` (its landing problems now
  reach the Yours section through `yours()`, not `card()`); extends
  `test_status_json_carries_no_board_fields`.
  `test_no_column_key_is_a_class_the_page_styles_on_its_own` lets `.yours` scope a column's class
  as `.col` and `.card` do: R8 names the row's classes `yours needs-you`, and the guard refused
  `.yours.needs-you`.
- `tests/test_board_browser.py`: rewrites the three fold tests, `test_cards_collapse_and_expand`
  and `test_the_change_drawer_groups_its_files`; adds `test_the_row_opens_the_drawer_at_yours` and
  `test_the_yours_command_copies`. `test_an_open_fold_stays_open_across_a_poll` now opens the one
  fold left under a card, a run's stopped-early reasons (`014-draft-notify early`).
  `test_the_drawer_holds_focus_and_returns_it_to_its_card` clicks the card's number: its centre is
  now the row on a waiting card, which opens at Yours (R11).
- `docs/REFERENCE.md`: the board paragraph (R16).
- `docs/FEATURES.md`: the `card` and `drawer` entries (R16).
- `.sdlc/work/457-one-action-row-and-drawer-head/checks.md` (new): `## Docs name the action row`.

## Work order

1. **`yours()` in `board.py`** (R1–R7): the function and its call in `_entry()`, `_mark_loops()`
   and `_mark_waits()`, tested from dict fixtures run through the same readers `_entry()` calls
   (`needs_of()`, `answered()`, `unbuilt_row()`, `next_action()`, `column()`), and through
   `_cards(repo)` for 456's `_unbuilt_ready` and `_escalated`. The page is untouched, so the
   board still works.
2. **The card's row** (R8–R10): `actionRow()`, the icons, the CSS, and `card()`'s subtraction, the
   collapsed pill; node tests, then the browser fold and collapse tests rewritten.
3. **The Yours section and Copy** (R11, R12): `yoursSection()`, `#d-yours`, the row's click, the
   Copy handler on `#drawer`; node test, browser tests.
4. **The drawer head** (R13, R14): `drawerHead()`, `#d-row`, the issue link; `drawerMeta()` and
   `decisionWord()` go; node tests, the browser drawer test updated.
5. **`dur()` in days** (R15): node test.
6. **Docs and the acceptance check** (R16): REFERENCE.md, FEATURES.md, `checks.md`.

## Tests

- R1: `test_the_row_shows_only_while_the_card_waits_on_you` (portable): a card per column from
  dicts, a mend under way and a running patch round among Building's.
- R2: `test_each_state_has_its_row` (portable, parametrised over the eight states from dicts) and
  `test_each_state_has_its_row_from_the_runs_files`, through `_cards(repo)`: 456's
  `_unbuilt_ready` (wrench) and `_escalated` (flag, then flag-check once answered).
- R3: `test_two_needs_keep_the_first_state_and_count_the_rest` (portable).
- R4: `test_the_path_badge_reads_the_happy_path_or_a_detour` (portable).
- R5: `test_the_rows_hover_is_one_sentence` (portable); 456's
  `test_the_card_names_its_unbuilt_answers` unchanged.
- R6: `test_yours_carries_the_detail_problems_and_command` (portable).
- R7: `test_status_json_carries_no_board_fields` extended with `yours`; `sdlc.py` not in the diff.
- R8: `test_a_card_draws_its_action_row` (node).
- R9: `test_a_card_says_what_it_needs_once` (portable), `test_no_card_shows_the_decision_pill`
  (node, updated), and the browser tests `test_a_stop_is_one_line_and_its_problems_fold`,
  `test_an_open_fold_stays_open_across_a_poll`, `test_a_cards_problems_fold_under_it` rewritten.
- R10: `test_cards_collapse_and_expand` (browser).
- R11: `test_the_yours_section_holds_the_whole_need` (node), `test_the_row_opens_the_drawer_at_yours`
  (browser).
- R12: `test_the_yours_command_copies` (browser); the two register copy tests unchanged.
- R13: `test_the_drawer_head_follows_the_card` (node), `test_the_change_drawer_groups_its_files`
  (browser, updated).
- R14: `test_the_drawer_links_its_github_issue` (node).
- R15: `test_a_long_duration_reads_in_days` (node).
- R16: `checks.md`'s `## Docs name the action row`, run by `sdlc.py accept`.

## Rollback

`git revert` undoes all of it: the change writes nothing outside the repo, adds no route, record
or config key, and `/state.json`'s new `yours` field has no reader but the page served with it.
