VERDICT: PASS

No screenshot shows anything this change moved, so there is nothing to require. The changed paths include no stylesheet, no `board.html` and no `board.py`.

## Notes

- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. At both widths the visible cards sit cleanly in their columns, long commands wrap, and nothing overlaps or scrolls sideways within the captured area.
- **What isn't shown:** the one board-facing edit is the fixture `tests/fixtures/board/changes/011-draft-preview/findings.md`, which feeds card 011's problem list. Card 011 is below the visible area in both shots, so I haven't seen it rendered, either folded or open.
- **Wrapping, from the code only:** the fixture's new long backticked heading would show up in that card's folded problem list. `.fold ul` in `scripts/board.html` sets `overflow-wrap: anywhere`, so it should wrap at 390px.
- **Gate:** `build/round-1.gate.md` records PASS on attempt 2. Attempt 1 failed on two board tests about card 011's problem count and length.
- **Done well:** the fixture keeps a card with long, multiple problems, so the board's problem fold still has a realistic case to display and test.
