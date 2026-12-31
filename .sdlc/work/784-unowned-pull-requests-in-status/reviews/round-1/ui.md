VERDICT: PASS

No screenshot shows the change. The fixture board in both shots has no unowned pull requests, so the new `#unowned` section is hidden. The 1280x800 and 390x844 shots also show only the top of the page. This is a PASS on the code alone.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Both show the existing header, strips, needs-you cards and flow columns, laid out cleanly at each width. Neither shows the new section.
- **Code read:** `scripts/board.html`, lines 95–140, 1433–1460 and 1736–1742.
- **It belongs:** the new section reuses the existing styling of the "On the remote" section. It uses `.remote`, `.remote-card` (with `overflow-wrap: anywhere`), `.col-head`, `.cards`, `.remote-note`, `copyable()` and the `var(--accent)` link colour. It adds no hard-coded colours or sizes, so the light and dark themes carry over.
- **Fits at every width:** the cards sit in `repeat(auto-fill, minmax(250px, 1fr))`, which collapses to one column at 390px. Long titles wrap.
- **Minor:** the section has no CSS of its own. `unowned-card`, `.card-top`, `.num` and `.meta` are unstyled here, apart from whatever rules they inherit from elsewhere in the file. I couldn't confirm their layout in a shot. If the author sits oddly beside the number, add a small flex rule for `.unowned-card .card-top`.
- **Minor:** `.who` is styled under `.col-head .who` only. Inside `.card-top` it gets the plain card text colour. Muting it would match the other cards.
- **Done well:** every node is built with `h()` and `textContent`, never an HTML string. Links are limited to `https`, with `rel="noopener noreferrer"`. The render is also skipped when the data is unchanged (`lastUnowned`).
