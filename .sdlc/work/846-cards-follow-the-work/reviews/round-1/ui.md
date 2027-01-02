VERDICT: PASS

The screenshots show the board's index page only. They don't show a card for a fixed change after a stopped landing, a round that stopped, or a draft with retired seeds. So I could only judge the new styling from the code, not from a rendering.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`.
- **Desktop (1280):** Cards in the Needs you band line up, and the red and amber left edges match the existing status colours. Nothing overflows or overlaps. The Workflow columns start below the fold.
- **Phone (390):** The header pills wrap onto their own rows, and the cards stack in one column. Nothing scrolls sideways, and the escalation line wraps cleanly.
- **Styling:** The new `.card.seed .gone` rule in `scripts/board.html` uses `var(--muted)` and the same 12px size as the other card meta text. It follows the existing token approach.
- **Not verifiable:** I didn't see the "fix is done, land next" card text or the `gone` line for retired seeds in either screenshot. The text is plain inline copy, so I'd expect no layout risk.
- **Done well:** The existing card hierarchy is kept. The card's need line, the chips and the footer read in a clear order at both widths.
