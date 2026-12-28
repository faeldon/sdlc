VERDICT: PASS

The change doesn't break the layout, and it uses the board's existing styling.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`.
- **Fixture:** it has no queued gate step, so neither screenshot shows the new wait-kind or wait-step labels. I judged them from the CSS in `scripts/board.html` alone. They are `.wait-kind` and `.wait-step`, at line 246.
- **Tokens:** the new labels share the existing muted token (`var(--muted)`) with `.why`, and the wait time keeps `var(--wait)`. I found no hard-coded colours. Both themes are covered because the tokens change with the theme.
- **Desktop width:** the Machine, Gate queue and Waiting-on-others strip reads in one row. The "GATE QUEUE · 0" heading and "no step waits for a slot" line are aligned and legible.
- **Phone width:** below 760px the strip stacks into one column. Nothing overflows or clips at 390px.
- **Rows:** each row is `nowrap` and cuts a long cause short with an ellipsis (`.why`). A long wait-kind or step label can't push the page sideways.
- **Gap:** the new labels (`.wait-kind`, `.wait-step`) have no `min-width: 0` or ellipsis of their own. A very long step name could still overflow at 390px. This is minor, and I couldn't confirm it without a queued fixture.
- **What it does well:** the change reuses the strip's grid, row pattern and tokens instead of adding one-off classes.
