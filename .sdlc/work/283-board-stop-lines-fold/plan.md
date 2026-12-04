---
id: 283
slug: board-stop-lines-fold
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 283 — A board card folds its stopped-early reasons and its long problems, and keeps red for what needs the person · plan

> Written after reading `scripts/board.html` (`progressRow()`, `fold()`, `card()`), `board.py`'s
> `_progress()` and `_entry()`, the board fixture and 260's tests.

## Files to change

- `scripts/board.html`: `fold()` takes a key, a summary and its items, so one card can hold two
  folds; `progressRow()` draws a stopped-early reason as a neutral `state` line, one reason in full,
  more than one as a single line naming how many; `card()` folds those reasons under the card, and
  routes `c.problems` into the card's problem fold rather than one red `flag` each. Since
  `needs_of()` (unchanged) gives each problem as a `fix: <problem>` need, the page draws those as
  one `fix its N problems` on the `needs you:` line, so a problem isn't said in full twice, in red.
- `docs/REFERENCE.md`: the board paragraph says the early-stop line and both folds.
- `tests/fixtures/board/changes/014-draft-notify/` (new): a factory run at `approve`, round 2,
  its `runs/step.md` holding one `- STUCK:` and one `- UNTESTABLE:`, so it sits in Building with
  two reasons to fold.
- `tests/fixtures/board/changes/011-draft-preview/findings.md` (new): an `## Evidence` `$` line
  citing a long chained command with no `exit:`, so the card holds a long problem with a code span,
  beside its unreadable review.
- `tests/test_board.py`: `test_an_early_stop_shows_on_the_card` pins `state`, not `flag`;
  `test_a_needs_card_names_what_it_needs` pins the counted `fix` need; the fixture test asserts
  the stopped-early card and the long problems.
- `tests/test_board_browser.py`: a test that the stopped-early card has no red line and folds its
  reasons, a single reason draws one neutral line and no fold, and a card's problems fold, red only
  as its Needs-you `needs` line.

`column()`, `needs_of()` and `board.py` are untouched.

## Work order

1. Early stops: fixture card 014 and the browser and source tests (red), then `progressRow()`
   and the early fold in `card()`.
2. Card problems: 011's `findings.md` and the browser test (red), then `c.problems` into the
   card's fold.

## Tests

- Early-stop lines are neutral and fold: `test_a_stop_early_is_a_state_line_and_folds`
  (browser), `test_an_early_stop_shows_on_the_card` (source).
- Card problems fold, red only under Needs you, as one counted need:
  `test_a_cards_problems_fold_under_it` (browser), `test_a_needs_card_names_what_it_needs` (source).
- The fixture holds both: `test_the_board_fixture_shows_every_card_state`.

## Rollback

`git revert` undoes all of it: the board writes nothing, and nothing outside the repo changes.
