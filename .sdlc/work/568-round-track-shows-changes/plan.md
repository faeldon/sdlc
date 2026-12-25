# 568 — Plan

> How the Approach is built, written after reading the code.

## Files to change

- `scripts/board.html`: a helper `saidChanges(r)` (true when any of a round's reviewers said
  CHANGES); `stepCell(state, label, title, tone)` takes an optional extra class; `pastRow()`'s
  reviews and arbitrate cells, `patchRow()`'s reviews cell and `roundRows()`'s done reviews cell of
  the round under way pass `changes`; `roundsTable()`'s CHANGES and kept-arbiter cells take
  `class: "changes"`. CSS: `.step.done.changes` and `.rounds-table td.changes`, both on the existing
  `--changes` / `--changes-bg`. Reuses `h()`, `stepCell()` and `reviewsSaid()`.
- `tests/test_board.py`: one node test over a round that sent work back and a clean one, in the
  track (build, landing, patch and the round under way) and in the table.
- `tests/test_board_browser.py`: fixture 008 (round 1 CHANGES and kept, round 2 PASS): the reviews
  cell's computed background differs between B1 and B2, and B2's equals a plain done cell's.
- `docs/REFERENCE.md`: the board's round-track paragraph says what the tone means.

## Work order

1. The track: helper, `stepCell()`'s tone, the four cells, the CSS rule; the node test's track half.
2. The table: its two cells and CSS rule; the node test's table half.
3. The browser test.

## Tests

- `test_a_round_that_sent_work_back_takes_the_changes_tone` (test_board.py): every Outcome bullet
  on the track and table, the words unchanged.
- `test_a_round_that_sent_work_back_reads_amber` (test_board_browser.py): the tone shows as colour.

## Rollback

Nothing outside the page: `git revert` undoes it.
