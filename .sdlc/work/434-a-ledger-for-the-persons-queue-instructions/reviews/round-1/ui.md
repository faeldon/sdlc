VERDICT: PASS

No screenshot shows the change itself. The fixture board has no instructions, so `#instructions` stays hidden at both widths. The review of the new band therefore rests on `scripts/board.html`.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. Both show the existing board, with no overflow, clipping or horizontal scroll. The header wraps cleanly at 390px.
- The new band reuses the existing `queue-strip` class and the `gate-queue` pattern. It sets `aria-label="Your instructions"`, has a `hidden` default, and puts the content in `strong` and `span` nodes built by `h()`. It adds no one-off class, hard-coded colour or size.
- A long instruction's words and `names` list could wrap awkwardly in the strip at 390px. I can't confirm this without a screenshot, so it's an unverified risk and not a CHANGE. A fixture with an open instruction would let the next round check it.
- The "stale" flag is shown as plain text (`· stale`) and doesn't rely on colour, which is good.
- The band is small and consistent with the gate-queue strip, and it hides itself when there's nothing to show.
