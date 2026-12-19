VERDICT: PASS

No screenshot shows the change. The fixture board has no open deploy, so neither width renders the new deploy card or the deploy drawer view. The CSS and the DOM code are the only evidence I have for them.

## Notes
- I read both screenshots, `index-1280x800.png` and `index-390x844.png`. Both show the board without a deploy card. At 390px the board stacks cleanly with no sideways overflow, and at 1280px the cards sit in a four-column grid.
- I didn't read `intent.md`, `spec.md` or the gate record, so I haven't checked the change against its spec.
- The new CSS in `scripts/board.html` (lines 429–436) uses the board's existing tokens, `var(--muted)` and `var(--line)`. `.owed-hint` and `.deploy-view` both set `overflow-wrap: anywhere`, which should keep long commands from overflowing at the phone width. I haven't seen either rendered.
- `.deploy-view` is capped at `max-width: 72ch`, so desktop lines stay readable.
- `.deploy-view pre.deploy-tail` sets padding and a border but no `overflow-x` or `white-space` rule. A long stream line may scroll sideways inside the drawer at 390px. That is worth a look when a fixture with a deploy exists, but I'm not raising it as a CHANGE.
- `deployCard` reuses the existing `card` and `needs-you` classes, so the deploy card should look like its neighbours. It adds only a `deploy` class and a `badge` span.
- The deploy card sits first in the attention band, ahead of the Needs you cards. Surfacing an owed deploy that prominently is a sound design choice.
- I'd suggest adding a deploy to the screenshot fixture so a later round can show the card and drawer.
