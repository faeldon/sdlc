The change doesn't touch board.html. It only changes the text of a card's `next:` line, and the page already renders that line.

VERDICT: PASS

No screenshot shows a held card, so the change's own output isn't visible in them. The fixture board has no change with an unmet `depends_on`. PASS with a note.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. The existing cards lay out cleanly at both widths. At 390px the single column stacks without horizontal overflow, and the red "needs you" text and the blue "ready" accent stay legible.
- `scripts/board.py` (lines 166–172, 485–488, 956–957) adds only data and text: `waits_on`, `held` and a `next:` string. `board.html` and its styles are unchanged, so no new classes, colours or sizes were introduced.
- A held card would reuse the existing `next:` monospace line and the "was …" and status chips. A long "waits on NNN" string should wrap like the 012 and 008 cards' `next:` text does. I couldn't confirm that from a screenshot.
- To get visual coverage later, add a fixture card with an unmet dependency to the screenshot board.
- What the change does well: it keeps all the new state in the data layer and reuses the card's existing `next:` line. It adds no new visual component to keep consistent across themes and widths.
