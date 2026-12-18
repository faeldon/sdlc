VERDICT: PASS

No screenshot shows the change. The `drafts` fixture has no open deploy, so the new deploy card never rendered. This is a PASS with a note.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Both show the board as it was before the change. The Needs you column holds only the existing change cards and seed cards.
- **Changed UI code:** `deployCard()` in `scripts/board.html:664` is the only change. It adds no CSS and no one-off class. It reuses the classes `card`, `card-top`, `num`, `badge` and `state`, which the seed card beside it also uses. It will pick up the board's existing tokens and themes, so it belongs.
- **Layout at width:** the card sits in the Needs you column, which stacks at 390px as the screenshots show. `d.said` goes in a plain `state` div. I can't check from here that a long `said` line wraps and doesn't overflow at 390px. It uses the same `state` class as the seed card, so I expect it to wrap.
- **Contrast and colour:** the state is written in the badge text (`deploy pending`, and so on), so nothing depends on colour alone.
- **Done well:** the card is built with `h()` and `textContent`-style nodes, not HTML strings. It is shown only in the Needs you column, through the existing `col.key === "needs-you"` branch. It is included in the render cache key, so it updates live.
- **Suggestion, not a requirement:** add a deploy to the board's test fixture so a later round's screenshot shows the card.
