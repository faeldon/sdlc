VERDICT: PASS

The kept ux change is in. At `scripts/board.html:1349`, when the Not taken filter is on and open seeds exist, the drawer now says "nothing free to start: All shows what holds each open seed". "no open seeds" now shows only when nothing is open.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. Neither shows the seeds drawer, so I judged the empty-state text from the changed paths alone, not from a screenshot.
- Both screenshots show the board shell fitting at each width. At 390px the pills wrap, nothing overflows sideways, and the cards stay readable.
- The empty message reuses the existing `empty` class, so it adds no one-off styling.
- The change did well to point the person at the All pill from the empty state, so they can see what holds each open seed.
