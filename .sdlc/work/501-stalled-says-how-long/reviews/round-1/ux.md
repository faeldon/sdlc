VERDICT: PASS

The change does what the intent asks. I read both screenshots, the intent, and the changed wording in `board.py`, `board.html` and `sdlc.py`. I didn't read the tests or `docs/REFERENCE.md`. I didn't open the gate record, so I haven't confirmed the gate was green or seen its test count.

## Notes
- **Screenshots:** the 1280 and 390 widths both render. The 1280 shot shows card 017's state line as "Stalled at gate for 32 days". It has no clock time and no UTC, it's in the Stalled colour, and it wraps cleanly. The 390 shot never scrolls to the Stalled card, so the phone layout for that line is unseen. The line uses the same wrapping state-line class as the other cards, so I expect it to be fine.
- **Code:**
  - `idle_for()` in `scripts/sdlc.py` gives `25 minutes`, `2 hours` or `3 days`, singular at one. It returns "an unknown time" when a stamp won't read, so a stall never shows a blank or a raw error.
  - `board.py` (`yours()`) and `status`'s Stalled line both call it, so the two surfaces say the same thing.
  - `paintDeploy()` now says `No open deploy for <change> now.`, with no cause named. It is still built with `h()`.
- **Smaller points, none blocking:**
  - The state line and the stalled line both say "Stalled at … for …", so the card repeats itself. The intent asked for that wording on both lines.
  - If a stall's `since` is later than `now`, `idle_for()` shows "0 minutes". That's harmless.
- **What the change does well:** one shared formatter, so the board and `status` can't drift apart. Stalled wording now reads as a sentence, "for 32 days", so nobody has to convert a clock time.
