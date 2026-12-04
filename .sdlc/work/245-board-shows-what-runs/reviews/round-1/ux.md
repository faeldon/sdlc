VERDICT: PASS

I judged the new UI states from `board.html` and `board.py` alone, because the screenshots don't exercise them. The stale-board notice, the shipping line and the autopilot band all work for the person; I found no blocker.

## Notes

- **Read:** both screenshots (1280×800 and 390×844), `intent.md`, and `scripts/board.html` (band, card, status, and the render and poll code). From `board.py` I read the docstring, the `/autopilot` route and the `reload_error` text. I did not read `spec.md`, `decisions.md`, the gate record or the other changed paths.
- **Not visible in either screenshot:** the autopilot band, the red page border, the autopilot card mark and the `shipping: <step>` line. The fixture seems to hold no autopilot run or ship marker. I judged those states from the code.
- **Reach:** the band's links are real `<a>` elements with `rel="noopener"`. The band is a wrapping flex row, so it should reflow at 390px. The 3px red border costs a little width at that size.
- **Autopilot band wording:** the band covers the states the intent asks for: running, ended (with a summary link), interrupted, and a quiet line when the state can't be read. Each says what happened.
- **Stale board:** the status line shows `stale · … restart the board to pick it up`, and cards no longer error. This meets the outcome.

Smaller findings (not blocking):
- `board.html:564`: the "N calls to review" link always shows, even at 0 calls. If `escalations.md` doesn't exist, `/autopilot?file=escalations` returns a bare 404. Consider plain text when the count is 0.
- `board.html:520`: the shipping line is a muted `meta` line, so it is easy to miss. Its text ("shipping: rebase") is clear, but a small badge would stand out more, since this is what keeps a card out of Needs you.
- `board.html:546`: "its loop ended with no summary: interrupted" tells the person nothing to do. A hint such as "rerun `/sdlc-factory:autopilot`, or check the run's folder" would help.
- `board.html:629`: the stale notice only appears in the small status line. A long message with a restart instruction is easy to overlook there.
- `board.html:558`: "run <id>" gives the raw id with no label for what it is. It is a minor wording point.

Done well: the autopilot band and the shipping line are built only with `h()`/`textContent`. The band is rebuilt only when its text changes, so a link keeps focus between polls. The status live region stays quiet on each poll, so a screen reader isn't spammed.
