VERDICT: PASS

The change doesn't visibly alter the board in either screenshot. In `scripts/board.py` it adds one label, "directed", to the rework step when the step is `direct`. It also counts `direct` timing as rework timing.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Neither shows a card at the `direct` step, so I could not check the "directed" pill in a rendered card.
- **Not tested at the widths:** the pill is short and its siblings ("fixing", "now: mending builder") already wrap and fit. Neither screenshot shows a "directed" pill at a width, so the layout there is unconfirmed.
- **Styling:** the label goes through the existing `steps` label field, so it reuses the current pill classes. It adds no new class and no hard-coded colour.
- **Layout:** at 1280px the columns are aligned and readable. At 390px the cards stack and nothing overflows or scrolls sideways.
- **Pre-existing:** the 390px header wraps into three lines (title, time, counts). It is awkward but not this change's.
- **Done well:** it reuses the existing step-label mechanism. The "fixing" precedent is followed, so the new state needs no new CSS.
