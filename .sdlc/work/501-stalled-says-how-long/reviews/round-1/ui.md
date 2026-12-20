VERDICT: PASS

The card for 017 shows "Stalled at gate for 32 days" in the existing `--stall` colour (amber-brown, `#6e4300`) with the amber left border, at both widths. That matches the Stalled chip and heading. I only looked at the 1280px screenshot for 017, because the 390px one stops before it.

## Notes
- I read both screenshots: `index-1280x800.png` and `index-390x844.png`.
- I did not open `intent.md`, `spec.md` or the changed `board.py`/`sdlc.py` diffs. The verdict rests on the screenshots and on a grep of `board.html` for stall styling.
- The new text reuses the existing `--stall` and `--stall-bg` tokens (with dark-theme values), and `.yours.stalled` already sets that colour. I found no hard-coded colour.
- At 1280px the text fits on one line. At 390px the other cards wrap without overflow, and nothing scrolls sideways.
- The amber text on the pale card background reads clearly in the light theme. I didn't see the dark theme, but its token values are defined in `board.html`.
- Strength: the card uses a colour and a left border for "stalled" and also says it in words, so nothing depends on colour alone.
