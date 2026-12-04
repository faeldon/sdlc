# Build report: 260, card-stop-one-line, round 1

On the board, a mending card now shows one grey line, and a stopped card shows one red line. Each card's problems fold away under it, and a long command in one is cut short, whole on hover. All of it is uncommitted. The full gate passed: 4411 tests, 30 skipped.

This is a Tier 1 change, but it touches more than a couple of files, so I wrote `plan.md` first. The card is a `<button>`, and a `<details>` fold can't legally sit inside one: a click on it would also open the drawer. So a card with problems becomes a `div.card-wrap` holding the unchanged button and, under it, a `details.fold` styled as the card's foot. A card with no problems is still the bare button.

## Slices built
1. **Fixture.**
   - 006's `runs/stopped.md` now holds three long problems with a chained command, written by `factory.stop_text()` itself.
   - A new card, `013-draft-rename`, is being mended, and its `runs/step.md` is written by `factory.step_text()`.
   - `build.sh` stamps `SINCE: @NOW@` with the build's time, so the mend reads as running when the screenshots are taken.
2. **Page (`scripts/board.html`).**
   - A mending card gets a `.state` line in the muted colour: `mending the builder: asking it again for round 1's reply`.
   - A stopped card's per-problem red lines are gone. Its one red line is the existing `needs you:` line, and its way on stays on `next:`.
   - The fold holds the stop's problems and a stopped landing's problems; the landing's `landing stopped: …` lines were removed from `progressRow()`. Its summary reads `N problems`, every node is built through `h()`/`textContent`, and a code span over 32 characters is cut to its first words plus `…`, with the whole text as its `title`.
3. **Poll.** When a poll rebuilds the cards, an open fold stays open and its summary keeps focus.
4. **Docs.** `docs/REFERENCE.md`'s board section now says how a stop reads. The plan didn't name this file, and `plan.md` now notes it.

I looked at a screenshot of the fixture board, and it reads as intended.

## Tests added or changed
- **`test_a_stop_is_one_line_and_its_problems_fold`** (browser), on the fixture:
  - the mending card's state line has the exact text, and the card has no flag and no red text;
  - the stopped card has exactly one red element, its `needs you:` line;
  - each fold starts closed, says `3 problems`, opens no drawer, and opens to every problem word for word (each cut command read back from its `title`).
- **`test_an_open_fold_stays_open_across_a_poll`** (browser): a fold stays open, with focus, through a rebuild.
- **`test_the_board_fixture_shows_every_card_state`** now also requires a mending card and a stopped card, each with two or more problems. It failed first, for the expected reason: no mending card.
- **Page-source pins updated:**
  - the mending test now pins the state line, not `"mending" : "stopped"`;
  - the landing test pins that the problems moved out of `progressRow()` into the card's fold.

Before the page change, both browser tests failed for the expected reason (no `.state`, no `.fold`). After it, the 8 named tests below passed.

## In `notes.md`
- The `stopped early: …` lines are still red, though such a run goes to the approver and not yet to the person.
- A card's own `problems` lines (a file that won't read) are still shown in full, in red.

## Decisions
- DECISION: [default] A stopped card's one red line is the existing `needs you: stopped: <way>` from `needs_of()`, with the way-on sentence (`rerun /sdlc-factory:build NNN, …`) left on its `next:` line, rather than a second red line repeating it. Going ahead unless told otherwise.
  - OPTION: keep the `needs you:` line as the one red line — one red line, the same words `status` prints; the rerun command is on `next:`, not on the red line
  - OPTION: replace that line's text on the board with `stopped.next` — the command sits in red, but the board and `status` then word the need differently
  - WHY: the intent asks for one red line, and `needs_of()` is the single rule both the board and `status` read
- DECISION: [default] Open question 1: the fold is enough, with no link to `runs/stopped.md` on the card, since the drawer already lists that file. Going ahead unless told otherwise.
  - OPTION: fold only — no second clickable thing on the card
  - OPTION: add a link — one click to the record, but a second interactive control beside the card's button
  - WHY: the fold shows every problem word for word, and the record is one click away in the drawer
- DECISION: [default] Open question 2: a park stays neutral until its deadline; past it, `needs_of()` already makes it a red `parked past its deadline` need. Going ahead unless told otherwise.
  - OPTION: as now — red only once the person can act
  - OPTION: red as the deadline nears — earlier warning, but red for something not yet the person's
  - WHY: the intent keeps red for what sits under Needs you

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_board_browser.py::test_a_stop_is_one_line_and_its_problems_fold tests/test_board_browser.py::test_an_open_fold_stays_open_across_a_poll tests/test_board.py::test_the_board_fixture_shows_every_card_state tests/test_board.py::test_the_board_fixture_stops_as_the_factory_writes tests/test_board.py::test_a_card_being_mended_is_building_with_a_mending_step tests/test_board.py::test_the_page_labels_a_landing_track_and_says_why_it_stopped tests/test_board.py::test_no_column_key_is_a_class_the_page_styles_on_its_own tests/test_board.py::test_the_page_is_self_contained_and_never_parses_data_as_html
$ uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py
$ uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 260
