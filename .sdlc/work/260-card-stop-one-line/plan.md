# Plan

> How 260 is built: written after reading `scripts/board.html`'s `card()` and `progressRow()`,
> `scripts/board.py`'s card fields, `sdlc.needs_of()`, and the board fixture.

## Files to change

- `scripts/board.html`: `card()`, `progressRow()`, `render()` and the CSS. Reuses `h()` (every node
  by `textContent`), `c.stopped` (`factory_records.read_stop()`: `way`, `next`, `problems`),
  `c.mending` (`factory_records.mending()`: `role`, `round`), `c.progress.step === "mend"` (set only
  while `sdlc.mend_running()` holds) and `c.land_stop` (the landing's stop, already on the card).
- `tests/fixtures/board/changes/006-draft-purge/runs/stopped.md`: long problems, written by
  `factory.stop_text()` (pinned by `test_the_board_fixture_stops_as_the_factory_writes`).
- `tests/fixtures/board/changes/013-draft-rename/`: a new factory card being mended.
- `tests/fixtures/board/build.sh`: stamps a fixture `runs/step.md`'s `SINCE: @NOW@` with the
  build's time, so a mend reads as running (`AGENT_TIMEOUT` is 3 hours) when the shots are taken.
- `tests/test_board.py`: the fixture asserts; the page-source test 233 pinned (`mending ? …`)
  changes to the new shape.
- `tests/test_board_browser.py`: the fold, the state lines and which lines are red, in Chromium.

`scripts/board.py` needs nothing: every field the state line uses is already on the card.

## The shape

- The card stays the one `<button class="card">` it is (focus return, the drawer's click handler
  and `[data-change]` all rest on it). A `<details>` is interactive content and can't sit inside a
  button, so a card with problems to fold is a `div.card-wrap` holding the button and, right under
  it, `details.fold` (`N problems`), styled as the card's foot. A card with none is the bare button,
  as now.
- Mending: one `div.state` line, not red: `mending the builder: asking it again for round N's
  reply`. No `flag` lines.
- Stopped: no new line. The card's red line is the `needs you:` line `needs_of()` already gives
  (`stopped: <way>`), and the way-on sentence is its `next:` line (`stopped.next`), as now: one
  red line, not two saying the same (decision raised).
- A landing's stop: its `landing stopped: …` flags go into the same fold; its red line is the
  existing `needs you: landing stopped at …`.
- Each folded problem: its text split on backticks; a code span longer than 32 characters shows
  its first words, up to 32 characters, and `…`, its whole text as `title`. The text outside code
  is whole, and an unmatched backtick stays text.
- Built: `docs/REFERENCE.md`'s board section says how a stop reads now (a file the plan missed).
- A rebuild on poll keeps an open fold open, and focus on its summary, by `data-fold`.

## Work order

1. Fixture: lengthen 006's problems, add 013 mending, `build.sh`'s stamp; assert it in
   `test_the_board_fixture_shows_every_card_state` (red: no mending card yet).
2. Page: state line, fold, shortened code, CSS; browser test drives the fixture (red first: no
   `.fold`), plus the page-source pin updated.
3. Fold kept open across a rebuild; browser test reopens it after a poll.

## Tests

- `test_the_board_fixture_shows_every_card_state`: the fixture holds a mending card and a stopped
  card with two or more long problems (Outcome 5).
- `test_a_card_being_mended_is_building_with_a_mending_step`: the page draws mending as a
  `state` line, never a `flag` (Outcome 1, 4).
- `test_a_stop_is_one_line_and_its_problems_fold` (browser): the mending card's state line is
  not red and it has no red line; the stopped card has exactly one red line, its `needs you:`;
  each fold is closed, says `N problems`, opens to every problem's words, a long code span is cut
  with its whole text as `title`, and clicking the fold opens no drawer (Outcome 1–4).
- `test_an_open_fold_stays_open_across_a_poll` (browser): Outcome 3 holds through a rebuild.

## Rollback

`git revert` undoes all of it: the page and the fixture only, nothing written outside the repo.
