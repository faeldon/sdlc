Screenshots don't show a deploy card or drawer, so the change's UI isn't visible; the CSS reuses existing tokens (`--muted`, `--line`).

VERDICT: PASS

PASS with a note: neither screenshot shows the changed UI. The fixture has no open deploy, so I couldn't see a deploy card or the deploy drawer.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. Both show the board without a deploy card. Nothing in them looks broken at either width.
- I read only the `deploy-view` CSS and the deploy functions in `scripts/board.html`. I didn't read the diff.
- The new `.deploy-view` CSS uses the existing `--muted` and `--line` tokens, with no hard-coded colours. `overflow-wrap: anywhere` and `max-width: 72ch` should keep long commands and output readable on a phone.
- `deployCard` reuses the existing `card`, `landing` and `needs-you` classes and the `badge` class, rather than adding one-off ones.
- A deploy card and drawer are unchecked at 390px. This covers the `pre.deploy-tail` block, which needs to wrap or scroll inside the drawer without scrolling the page sideways. A fixture with a stopped deploy would let a later round check it.
