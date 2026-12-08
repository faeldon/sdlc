VERDICT: PASS

## Notes

**Screenshots read:** `index-1280x800.png` and `index-390x844.png` from round 2.

- **What the shots show:** at 1280px, card 015 shows `now: spec`, `1s so far · running` and the new `next:` line. The line wraps inside the card, with no clipping or sideways scroll. The new text follows the wording and styling of the neighbouring cards' `next:` lines.
- **What they don't show:** card 016 is cut off below the desktop fold, above its `waiting on you: spec draft` chip and `next:` line. The phone shot ends in Needs you, so it shows neither new card. I judged those from `scripts/board.py` and `scripts/board.html`: `.next code` has `overflow-wrap: anywhere` and the step reuses `.step.paused`, so I expect no overflow. Neither shot shows a dark theme.
- **The `next:` line kept last round:** it has been made. The running state is visible on card 015, and the waiting state has its own wording in `scripts/board.py:992-997`.
- **Smaller finding:** card 015's `next:` line runs to five monospace lines and is the longest text on the card. The `now: spec` chip still reads first, and cards 007 and 012 have lines of similar length.
- **Done well:** the rework changed only wording and state detection. It added no CSS, colour or class, so the spec step still looks like every other step track on the board.
