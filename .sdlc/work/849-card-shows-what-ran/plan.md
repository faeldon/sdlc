---
id: 849
slug: card-shows-what-ran
kind: plan
created: 2027-01-02
updated: 2027-01-02
---

# 849 — A factory card draws only the steps that ran, a failed gate in orange, and says where its landing is · plan

> The builder's short plan: the files the change touches and the order it built them in.

## Files to change

- `scripts/run_records.py`: `patch_ask_gate()`; `answers` on each patch row; `answered` on each
  landing round (R6).
- `scripts/board.py`: `land_clock` (`_land_clock()`, R10); the gate step's `verdict` in
  `_gate_as_recorded()` (R5); the module docstring (R14).
- `scripts/board.html`: `failed` and `skipped` states and their styles, `gateCell()`,
  `reviewsCell()`, `arbiterCell()`, `pastRow()`, `landRow()`, `patchRow()`, `underWay()`,
  `roundRows()`, `progressNotes()`, `footEnd()`, `roundsTable()` (R1–R12).
- `tests/test_board.py`: the rounds table's cases; the extended patch-row, foot, notes,
  unattended, table and gate tests; new tests for R6, R7 with R8, and R10's clock.
- `tests/test_modules.py`: the ask-record pin covers `answers` (R6).
- `tests/test_board_browser.py`: the amber test's texts; R13's fit test.
- `tests/fixtures/board/changes/019-draft-pins/` (new) and `tests/fixtures/board/build.sh` (R13).
- `docs/REFERENCE.md`: the board's card paragraphs (R14).
- `.sdlc/work/849-card-shows-what-ran/checks.md` (new): R11's removed line and R14's words.

## Work order

1. The server's facts: `answers`, `answered`, `land_clock`, the gate step's `verdict`.
2. The page's cells and rows, against the table of cases.
3. The live landing cell and red kept for the person.
4. The lines under the rows, the foot and the drawer's table.
5. The fixture and the browser test; then the docs and the checks.

## Tests

By requirement, as the spec's *Where the checks are* names them; R11's removed line and R14 are
`checks.md` sections.

## Rollback

`git revert` of the change's commit: it writes nothing outside the repo.
