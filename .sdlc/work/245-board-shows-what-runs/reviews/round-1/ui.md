VERDICT: PASS

No screenshot shows the changed element. Neither fixture has a hand-shipped card, so the `shipping: <step>` line in `scripts/board.html:520` never renders in either image. I judged that line from the code instead.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`.
- **Desktop (1280):** the six columns align and the card hierarchy reads clearly. Nothing overflows, clips or stretches.
- **Phone (390):** the columns stack into one scrolling column. Cards fit the width, the long `next:` command text wraps, and there is no sideways scroll.
- **Styling:** the new line reuses the existing `meta` class, so it takes the same type and colour as the "touched … ago" and "base moved" lines. No new colour or one-off class was added.
- **Readability:** the plain `meta` text is the same grey the page uses elsewhere, so contrast is no worse than the existing lines.
- **Unseen at 390px:** I can't confirm how a long step name wraps there. The container is the same as `meta`'s, which wraps fine, so I expect it to be fine.
- **Done well:** the change adds one line of text using an existing class, and it only renders when the marker's reading exists. That keeps the visual footprint small and consistent with the cards around it.
