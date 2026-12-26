VERDICT: PASS

This change has no page of its own. The only UI it touches is the board's round row, where it adds a "builder skipped …" tooltip. The two screenshots are the board's index page at 1280 and 390 px. They don't show a light-depth round, so I couldn't check the new tooltip visually.

## Notes
- **Read:** both screenshots, `intent.md`, the board.html round-row code (`roundRows`, lines ~911–925) and the build skill's WAIT text.
- **Screenshots:** the board lays out cleanly at both widths. The chips wrap on the phone width, and the cards stack and stay readable. Nothing in them is affected by this change.
- **Not seen:** a card for a light-depth round with skipped reviewers. I judged it from the code. The skip text is added to the review step's `title` tooltip, followed by the existing "reviews" summary. A tooltip can't be reached by keyboard or on touch. The skip is the thing the intent says the person should see ("sees a lighter round as lighter"), so I'd put "builder skipped X" in the visible step label or the card's meta line, not only in a hover title. That is a smaller finding, not a blocker, because the question and the landing also carry it according to the spec.
- **WAIT wording:** the build question now reads "(or <light reviewers> in up to <light rounds>, less any of <skippable> its builder's first report skips with a reason…)". It is long and dense, but it names what the yes allows, including that the builder may skip some reviewers.
- **Done well:** the question and the board say that the builder chose the lighter panel, so the person isn't left to infer it. The script also keeps the floor of required reviewers.
