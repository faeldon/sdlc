VERDICT: PASS

The screenshots don't show the changed UI, so this is a PASS with a note.

The only visual change is a new card row in `scripts/board.html` (lines 782–787). It reads "Answers not built · build it first" and carries a hover title with one line per answer. Neither screenshot has a card with that row, so I could only check it in the code.

In the code, the row reuses the existing `.flag` class and `textContent`, the same as the "waits on you" and "escalated" rows beside it. It adds no new colour or size and no one-off class. It will look like its neighbours and wrap like them at 390px.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. Both show the board as it stands, light theme only.
- At 1280px the columns and cards line up and nothing overflows.
- At 390px the cards stack in one column. The header chips wrap cleanly, with no horizontal scroll or clipping.
- I read `board.html` lines 775–805. The `c.unbuilt_row` flag is added only when `board.py` supplies it, so cards without it are unchanged.
- The hover text (`title`) works only with a pointer. That is the same as the board's other hovers, and the row's own text carries the main message.
- The dark theme is toggled by the button in the header, but no dark screenshot was taken. I can't judge contrast for the new row there. It uses `.flag`, so it should match the other flags.
- The change does well to reuse the existing `.flag` styling and set text through `textContent` rather than HTML strings, which matches the board's rule.
