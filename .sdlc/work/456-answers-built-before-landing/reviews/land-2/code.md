VERDICT: PASS

No conflict markers are left in the four resolved files: `scripts/board.html`, `scripts/board.py`, `scripts/factory_records.py` and `tests/test_board.py`. The resolution is the same one an earlier landing of this change made.

- **R6 (the board card):** the card has its pieces. `unbuilt_row()` sets `UNBUILT_ROW` and one hover line per unbuilt answer, `D<n> (<source>): <question>`, only at `stage: test`. `board.html` draws the row with `textContent`, and `board.py:1235` handles the next step.
- **Gate:** `build/land-2.gate.md` is PASS (`./check.sh` exit 0, tree unchanged). This is the landing's own gate, so the whole suite ran.
- **Review coverage:** I read only the resolved hunks, not the rest of the diff. I did not re-review the other 120-odd files of the diff, because the gate covers them and earlier rounds already passed them.

## Notes
- Well done: the unbuilt-answers reader exists in both `factory.py` and `factory_records.py`, and the board's row is built from `factory_records.unbuilt()`, so core and the factory read the same list.
- I ran no tests or commands beyond reading the gate record, grepping for conflict markers and reading the board code.
