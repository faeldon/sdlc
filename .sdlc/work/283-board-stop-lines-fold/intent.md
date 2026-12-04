---
id: 283
slug: board-stop-lines-fold
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T13:12Z
updated: 2026-12-05
shipped: 2026-12-05
idea: [2026-12-04-54, 2026-12-04-55]
depends_on:
serves: [O6]
origin: self
---

# 283 — A board card folds its stopped-early reasons and its long problems, and keeps red for what needs the person

## Problem

260 made a card show one line for its state, folded a stop's raw problems under `3 problems ▸`,
and kept red for what sits under Needs you. It left two lines that still break that rule, carried
forward as 2026-12-04-54 and -55: "`progressRow()`'s `stopped early: …` lines are still red
`flag`s, though a run stopped early goes to the approver, not yet to the person", and "a card's
`c.problems` (a file that won't read) are still one red `flag` each, in full."

In `scripts/board.html`, `progressRow()` (around line 488) draws each `stopped early: kept two
rounds running: …` and `stopped early: no test can show …` reason as a red `flag`, and a card's
`c.problems` (around line 538) are drawn the same way, in full however long. So a card the
approver is still weighing looks like one waiting on the person, and a long unreadable-file
message fills the column: the noise 260 set out to stop.

## Outcome

- A run's `stopped early` reasons are a neutral state line, not red, folded into 260's `<details>`
  fold when more than one; nothing is asked of the person until the approver decides.
- A card's `c.problems` fold the same way as a stop's: one line naming how many, opening to each
  in full; a problem is red only while the card sits under Needs you.
- The board's screenshot fixture holds a stopped-early card and a card with a long problem, and
  tests pin which lines are red and that both fold.
- **Moves O6:** red on the board means "needs you", so the cards that do need the person stand out.

## Approach

- In `board.html`, build `progressRow()`'s early-stop lines with the neutral state class 260 uses
  for mending, and route `c.problems` through 260's fold helper; every node still built with
  `textContent`.
- A fixture card for each case under `tests/fixtures/board/`, and tests in `tests/test_board.py`
  beside 260's.

## Constraints

- The board writes nothing and serves `127.0.0.1` alone; every node is built with `textContent`,
  never from HTML.
- `column()` and `needs_of()` are unchanged: only how a card draws what it already reads.

## Open questions

- With a single stopped-early reason, one neutral line or still a fold?
