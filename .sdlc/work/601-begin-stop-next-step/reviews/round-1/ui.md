The change is text-only: it rewords one next-step string, and no CSS or markup moved. In both screenshots the cards render the same way as the surrounding ones.

VERDICT: PASS

## Notes
- I read `index-1280x800.png` and `index-390x844.png`.
- Neither screenshot shows a begin-stop card, and the fixture has no landing stopped at begin. So I couldn't see the new wording at either width. It is a plain text node in the existing next-step line, so it wraps the way the "Escalated · reconsider the approach · read the escalation" line already does at 390px.
- The longer wording could make that card taller at the phone width. I saw no sign of overflow or clipping in the neighbouring multi-line next steps.
- Nothing in the changed paths adds a colour, class or size. The change sits in `scripts/board.py` as words only, and the board's design tokens and themes are untouched.
- I didn't check the dark theme. This change adds no new colours to it.
- The intent states the outcome clearly and the tests pin it with a case for each stop kind. A begin stop is told apart by its recorded `after`, so every other stop keeps its words.
