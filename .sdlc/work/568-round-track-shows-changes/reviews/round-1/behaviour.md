VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec is the Tier 1 intent's Approach. It names no command to run, so I ran the closest paths: the change's own tests, which render the board page.
- I ran the whole suite only through the gate. Its record, `build/round-1.gate.md`, shows PASS on attempt 2.
- The diff matches the Approach.
  - `stepCell()` takes an optional tone class and keeps the `done` state and the step words.
  - `saidChanges()` is used in `pastRow()`, `patchRow()` and the current round's reviews cell in `roundRows()`.
  - `pastRow()`'s arbitrate cell takes the tone when `kept > 0`.
  - `roundsTable()` marks a `CHANGES` cell, and an arbiter cell that kept anything, with `class: "changes"`.
  - The CSS uses only the existing `--changes` and `--changes-bg` variables.
  - Every node is still built through `h()`.
- I did not check the dark theme visually. The change adds no new colours, so it inherits the existing variables.

## Evidence
- I ran the round-related tests in `tests/test_board.py` with `-n 2`, which respects the core share. All 21 passed.
- I ran `tests/test_board_browser.py -k round`. The new `test_a_round_that_sent_work_back_reads_amber` passed in a real Chromium. It compares a round that sent work back with a clean one.
- I read the full `board.html` diff against the Outcome's four bullets. All four are covered:
  - Track tone for the reviews and arbitrate cells.
  - The step words unchanged.
  - Table tone on reviewer and arbiter cells.
  - Tests for a CHANGES round and a clean round.
