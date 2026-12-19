VERDICT: PASS

The change's only UI part is a new `unbuilt_row` flag on a card in `scripts/board.html` (lines 971–975). It reuses the existing `.flag` class, so it takes the same colour, type and spacing as the other flag lines on a card. Its hover text is one line per answer, set through `title` and `textContent`. I don't see a one-off style or a hard-coded colour in it.

## Notes
- I read both screenshots, `index-1280x800.png` and `index-390x844.png`.
- I couldn't run `git diff`, so I judged the board change from the current `board.html` and the screenshots.
- None of the cards in the screenshots shows the new row, so its rendering is unverified. Its class is shared, so I expect it to look like the neighbouring flag lines.
- At 390px nothing overflows. The header chips wrap, and the cards stack at full width.
- At 1280px the cards sit in an even grid with a clear hierarchy. The "needs you" and "stalled" chips are coloured and also say what they mean in words, so colour isn't the only cue.
- The shots show the light theme only, so dark-theme contrast for the new row is unchecked.
- The new row follows the existing `flag` pattern instead of adding a style of its own, which is what I'd want from this change.
