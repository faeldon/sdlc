VERDICT: PASS

The wording the person directed shows in both screenshots. The Waiting on others row reads "018 waits on 005 paused · asks when they land", and `board.html:1251-1252` also covers "lands after" and "paused · starts when they land".

## Notes
- I read `index-1280x800.png` and `index-390x844.png`, plus `board.html` around line 1250.
- At 1280px the Waiting on others row sits on one line with its age at the right and no clipping. At 390px the row fits without sideways scroll.
- At 390px the filter pills wrap to two rows and the strip sections stack. Nothing overlaps.
- The screenshots show only the "paused · asks when they land" variant, so the "starts when they land" and "lands after" strings were checked in the source only. The 390px row is close to full width with the shorter string, so "paused · starts when they land" may crowd the age there. It looked able to wrap, but no screenshot shows it.
- What the change does well: needs-you cards use the board's existing red and amber states, and the top of the board reads in priority order (Needs you, then Stalled). The new wording is plain and calm and adds no new styles.
