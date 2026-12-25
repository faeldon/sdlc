VERDICT: PASS

The change touches `scripts/board.py` only in its Python data layer. It adds `_issue_base` and a `register` reader, and it adds no markup, CSS or JS. I found no UI change to review.

## Notes
- I read both screenshots, `index-1280x800.png` and `index-390x844.png`. They show the board's Seeds button, the status chips, the machine and gate panels, and the Needs-you cards.
- Neither screenshot shows anything this change added. The register is reached through the Seeds drawer, which isn't open in either shot, so the issues-backed register has no visual evidence here. This PASS rests on the code diff and the unchanged board.
- At 1280px the layout is aligned and its hierarchy is clear. At 390px the chips wrap cleanly, the cards stack, and nothing overflows or scrolls sideways.
- The board looks as it did before the change. The one change I found that could reach a page is the `problem` string returned when the register can't be read. That string is a text-only fallback, and it passes through the page's existing `textContent` path.
- What the change does well: it reads issues from a cache (`copy_only`) instead of calling GitHub from the board. That keeps the page fast and the board read-only.
