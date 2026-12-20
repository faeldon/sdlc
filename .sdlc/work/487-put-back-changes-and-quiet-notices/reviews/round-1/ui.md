VERDICT: PASS

The change touches `scripts/board.py` and adds a "Waiting on others" strip. I found nothing to rework.

## Notes
- I read both screenshots: `index-1280x800.png` and `index-390x844.png`.
- **Desktop:** the "Waiting on others · 1" block sits in the strip beside Machine and Gate queue. It uses the same small-caps label and the same muted text as its neighbours. The monospace ids and the amber "31d 21h" match the board's existing stall colour. Nothing overflows or clips.
- **Phone:** the block stacks under Gate queue, wraps cleanly and doesn't scroll sideways. The amber duration stays right-aligned.
- **Cards:** the Needs you and Stalled cards still read clearly. Red and amber differ by label text as well as colour.
- **What I did not check:** I did not read the `board.py` diff for hard-coded colours. My search of `board.py` returned nothing, and a diff-prefixed pattern wouldn't match a plain file read, so that result proves nothing. Neither screenshot shows dark mode, so I did not check contrast there.
- **Done well:** the new block reuses the existing strip's label and text styling instead of adding a one-off, so it looks like part of the board.
