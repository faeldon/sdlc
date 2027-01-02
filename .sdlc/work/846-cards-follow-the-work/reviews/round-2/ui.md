VERDICT: PASS

The change passes, with no CHANGE lines.

The kept finding from round 1 was a code issue. It was that an unreadable register hid every seed draft. I checked that it is fixed:
- `scripts/sdlc.py:13711-13714` (`next_up()`) now sets `standing = None` when the register wasn't read (`unread`), so every draft keeps its card.
- `scripts/board.py:238` takes `standing` from the register reading with `pop("standing", None)`. Its comment says a failed read hides no draft.

I did not run any tests.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`.
- **Desktop:** the seed draft card in Designing (2026-11-20-1, "the spec-writer is running") has a dashed border, a `seed` chip and a `T2` chip. That reads as a draft, not a change. The column grid and alignment hold.
- **Phone:** the header chips wrap, and the cards stack in one column without overflow or sideways scroll. The phone shot only reaches the Needs-you column, so the draft card isn't visible at 390px. I'm passing it on the desktop view plus the stylesheet's reuse of the existing chip and card classes.
- **Not checked:** I didn't confirm the dark theme, because no dark-theme screenshot was given.
- **Done well:** the draft card reuses the board's existing card and chip styling, with a dashed border as its only distinction. It has no one-off colours, and the status line ("the spec-writer is running · 3s so far") says what the draft is doing.
