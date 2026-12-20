VERDICT: PASS

The screenshots don't show the changed part of the board, so this is PASS with a note. The "your instructions" band only renders when the ledger holds open instructions, and the fixture has none. Both screenshots show the page without it. I judged the band from `scripts/board.html` alone.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Both are clean. At 390px the header pills wrap, the Machine strip stacks, nothing scrolls sideways, and the contrast is fine in the light theme. I didn't see the dark theme.
- **Band styling:** `.queue-strip` reuses the existing `--muted` colour and the 12px/16px spacing of the neighbouring strips, so it fits. It has no new hard-coded colours. `flex-wrap` plus `white-space: pre-line` should keep long instruction words from overflowing at phone width, but no screenshot confirms it.
- **Rank marker:** the `#rank` is bold text, not colour alone.
- **Rendering code:** `instructionsBand` builds its nodes with `h()`, which flattens the `points` array, so `i.points.map(...)` renders correctly.
- **Done well:** the band stays hidden when empty. Its nodes are built with `textContent`-style construction (no HTML strings), in line with the board's rule.
