VERDICT: PASS

## Notes
- Correctness: every outcome bullet has code and a test.
  - `pastRow()` covers both build rounds `B<n>` and landing rounds `L<n>`. `patchRow()` and the current round's done reviews cell in `roundRows()` use the same `saidChanges()` helper.
  - The tone is a class beside `done`, never in its place, so the cell text (`✓ reviews 4/4`, `✓ arbitrate`) is unchanged.
  - In `roundsTable()`, a `CHANGES` cell and an arbiter cell with `kept > 0` get `class: "changes"`. A missing `verified` or `kept` gives no tone.
  - Every node still goes through `h()`.
- Tests: `test_board.py` checks a sent-back round against a clean one in the track, the landing round, the patch round, the round under way and the table. The browser test compares computed backgrounds, so it would fail without the CSS rules.
- The gate record `build/round-1.gate.md` is PASS. I ran no tests myself.
- NIT: `tests/test_board.py` (the `_tones` helper): its docstring says "by its text", and nothing else is wrong with it. A `Todo` cell and a `rework` cell both fall out of the `step ` prefix filter correctly, so this is only a naming point. {style S low}
- Done well: the change keeps `done` meaning "the step ran" and adds only the verdict as a tone. No new state goes into `STEP_WORDS`, and `docs/REFERENCE.md` is updated alongside.
