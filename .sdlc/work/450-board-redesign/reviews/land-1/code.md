VERDICT: PASS

I reviewed the landing round's conflict resolutions in `scripts/board.html`, `tests/test_board.py` and the docs. I found nothing that needs changing.

- **Merge result:** No conflict markers remain in `scripts/board.html`, the tests or the docs. The only `<<<<<<<` hits are in `tests/test_train.py`, which are expected test data.
- **Deploy cards:** `deployCard` from the 448 change is kept. The deploys appear in the `needs-you` column, are counted in `n`, and are counted again in the header's `inColumn`, so the header and the column agree.
- **Render key:** `[st.changes, drafts, reg, deploys], shownAs` keeps the 448 deploys and drops the `NARROW` width switch, as the round says.
- **Gate:** `build/land-1.gate.md` records `GATE: PASS`: `./check.sh` exited 0 with the tree unchanged.

## Notes
- Done well: the resolution kept 449's CPU-reading facts in the docs (no reading on fixed weight, on Windows, or with `SDLC_NO_CPU_READING=1`) while taking 450's strip description. It also kept both sets of new tests.
- I ran no tests and no commands beyond reading the diff and the gate record.
