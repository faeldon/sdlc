I've built all 16 requirements and left them uncommitted. A card that waits on the person now says so in one action row, and the drawer opens on that same answer. All 530 board tests and all 20 browser tests pass. I didn't run the full suite; the gate runs it.

**Slices built**
1. **`yours()` in `board.py` (R1–R7).** A pure function that works out the row from fields the card already has. `_entry()` calls it last. `_mark_loops()` and `_mark_waits()` call it again, because they recompute the needs, next step and column it reads; otherwise the row could show a stale need. `sdlc.py` is not edited, and `status --json` gains no `yours` field.
2. **The card's row (R8–R10).** `actionRow()` draws the state icon, the words and the path badge (a straight arrow or a detour arrow), with 8 new icons. It sits under the title, outside the part a collapsed card hides. The `needs you:`, flag, stalled and `next:` lines are gone, along with the problems fold, the `escalated: answered` badge, `decisionWord()` and their CSS. The collapsed card's pill now shows only the live step or the first badge.
3. **The Yours section and Copy (R11, R12).** `yoursSection()` fills the new `#d-yours` in the drawer. Clicking the row opens the drawer with focus on that section. The Copy handler moved from the file pane to the whole drawer, so it covers both this section and the register's copy buttons.
4. **The drawer head (R13, R14).** `drawerHead()` gives the number, two pills (`factory`/`by hand` and the column) and the title, then the card's row, size line and foot. Beside Raw, a "GitHub issue #14" button appears only when the change has an issue. `drawerMeta()` is gone, and `COLUMNS` moved into the cards section so the node harness can run it.
5. **`dur()` (R15).** A day or more now reads in days and hours (`31d 7h`).
6. **Docs (R16).** REFERENCE.md's board paragraph, FEATURES.md's `card` and `drawer` entries, and `next_action()`'s docstring are updated. Two more REFERENCE.md lines needed changing:
   - The Stalled entry now says the card's row names the step and the drawer gives the command.
   - A held change's next step is now described on hover over its Waiting on others row, not on the card.
   
   `checks.md` has `## Docs name the action row`, and it passed under `sdlc.py accept 457`.

**Tests added**
- Portable:
  - `test_the_row_shows_only_while_the_card_waits_on_you` (R1)
  - `test_each_state_has_its_row`, 12 cases covering all 8 states (R2)
  - `test_each_state_has_its_row_from_the_runs_files`, built from 456's fixtures (R2)
  - `test_two_needs_keep_the_first_state_and_count_the_rest` (R3)
  - `test_the_path_badge_reads_the_happy_path_or_a_detour` (R4)
  - `test_the_rows_hover_is_one_sentence` (R5)
  - `test_yours_carries_the_detail_problems_and_command` (R6)
  - `test_a_card_says_what_it_needs_once` (R9)
- Node:
  - `test_a_card_draws_its_action_row` (R8)
  - `test_the_yours_section_holds_the_whole_need` (R11)
  - `test_the_drawer_head_follows_the_card` (R13)
  - `test_the_drawer_links_its_github_issue` (R14)
  - `test_a_long_duration_reads_in_days` (R15)
- Browser: `test_the_row_opens_the_drawer_at_yours` (R11) and `test_the_yours_command_copies` (R12).
- I saw each new test fail before its code existed: the `yours()` tests on the missing function, the page tests on the old card lines and the missing `yoursSection()` and `drawerHead()`, and the `dur()` test on its day output.

**Existing tests changed**
- **Rewritten as the spec asks:** `test_no_card_shows_the_decision_pill`, `test_status_json_carries_no_board_fields` (now names `yours`), the three fold browser tests, `test_cards_collapse_and_expand` and `test_the_change_drawer_groups_its_files`.
- **`test_the_page_labels_a_landing_track_and_says_why_it_stopped`:** a landing's problems now come from `yours()`, not `card()`.
- **`test_no_column_key_is_a_class_the_page_styles_on_its_own`:** it refused `.yours.needs-you`. R8 names those classes, so I added `yours` to the classes allowed to scope a column's class, beside `col` and `card`.
- **`test_the_drawer_holds_focus_and_returns_it_to_its_card`:** it clicked the card's centre, which on a waiting card is now the row, so the drawer opened at Yours as R11 says. It now clicks the card's number.

**Runs**
- Chromium was missing the build Playwright 1.65.2 needs, so every browser test was skipping. I ran the install command named in the skip message; it downloaded the headless shell (about 100 MB) into `~/<dir>/Caches/ms-playwright`, outside the repo.
- The 68 skips in `tests/test_board.py` are all impossible state pairs that the next-step precedence test skips on purpose.

**`plan.md`** now records the guard change, the two browser test adjustments and the extra R2 test. **`notes.md`** has one item: the `.flag` CSS rule now only styles the register's "can't read" line, so its name should change in a separate change.

- DECISION: [default] Use these hover sentences for the six states the spec didn't word? Going ahead with them unless told otherwise.
  - OPTION: as built: "The landing stopped at a step, and waits for you to fix what it names." / "The approver escalated it to you, and it waits on your answer." / "The approver escalated it, and you have answered all it asked." / "A step its supervisor owes has sat idle with nothing running on it." / "Its review is written or its gate is green, so it is yours to ship." / "It waits on you for what the row names." — one fixed sentence each, as R5 requires; the person hasn't read them
  - OPTION: shorter labels — less to read; less on why
  - WHY: R5 fixes only two of the eight texts
- DECISION: [default] Drop the leading number from the drawer's title ("Reopen drafts", not "060 — Reopen drafts"), as the card does? Going ahead with dropping it.
  - OPTION: drop it — the number is already in the line above; the dialog's accessible name loses the number
  - OPTION: keep it — the dialog's name includes the number; the number shows twice
  - WHY: R13 lists the number and the title as separate parts

## Evidence

```
$ uv run --group dev pytest -q tests/test_board.py
$ uv run --group dev pytest -q -rs -m browser tests/test_board_browser.py
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_nothing_local.py
$ uv run --group dev ruff check scripts/board.py tests/test_board.py tests/test_board_browser.py
$ uv run --group dev ruff format --check scripts/board.py tests/test_board.py tests/test_board_browser.py
$ uv run --quiet --script scripts/sdlc.py accept 457
```

The gate failed on one test, and it's fixed. In the round-1 run, 6299 tests passed and only `tests/test_stalled.py::test_board_state_carries_stalled` failed.

**Why it failed:** the test checked that `board.html` contains `c.stalled`. This change removed the card's stalled line, so the stall now reaches the page through the card's row (`c.yours`), and the page no longer reads `c.stalled` directly.

**The fix:** I rewrote the test's last check to match how the stall is shown now. It still builds the stalled repo and checks the card's `stalled` and `column`. It now also checks that:
- the card's row says the stall: `yours.state` is `stalled` and the words start `Stalled at gate since `;
- the row's command is the stall's own command;
- the page draws the row (`actionRow(c)`) and colours it as a stall (`.yours.stalled`).

The board code is unchanged. All 19 tests in `tests/test_stalled.py` now pass, and ruff's lint and format check are clean on the file. I didn't rerun the whole suite; the gate will. `plan.md` and `notes.md` are unchanged.

## Evidence

```
$ uv run --group dev pytest -q tests/test_stalled.py
$ uv run --group dev ruff check tests/test_stalled.py
$ uv run --group dev ruff format --check tests/test_stalled.py
```
