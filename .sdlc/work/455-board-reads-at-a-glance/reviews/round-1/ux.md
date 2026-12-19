VERDICT: PASS

The "Waiting on others" rows follow the person's direction (R1):
- A hold whose yes approved the run reads "paused · starts when they land".
- A plain hold reads "paused · asks when they land".
- A change kept only by `depends_on:` reads "lands after".

I read `waitWords()` and `waitingRows()` in `scripts/board.html`. The 1280 screenshot shows "018 waits on 005 paused · asks when they land" with the wait time right-aligned. I found no change that needs reworking.

## Notes
- **Read:** both screenshots (1280×800 and 390×844), `intent.md`, and `waitWords()` and `waitingRows()` in `scripts/board.html`. I did not read the spec, the gate record, the other changed paths or `decisions.md`.
- **Task and words:** each row reads as a sentence: "018 waits on 005 paused · asks when they land", then the wait time. The old tag words are gone from the page.
- **Phone width (390):** the row fits on one line, and the Needs you cards stack in one column. The screenshots are cut off at the Needs you section, so I could not judge the lower sections at that width.
- **States I couldn't see:**
  - The empty and loading states come from the code only. The Waiting on others section returns `null` when nothing waits. The gate queue shows "no step waits for a slot".
  - The error state is not covered at all. I did not check what the page shows when the server can't be reached.
  - Neither "lands after" nor "paused · starts when they land" appears in a screenshot. Both come from the code only.
- **Reach:** the new text is plain content in a list item. Rows carry the next step in a `title` tooltip, which a keyboard user can't reach. That is a small gap and not one this change introduced. The next step is also shown in the card.
- **Done well:** the explanation of why a change waits is now a plain phrase in the row. The same words are used for approving and plain holds in the one function, `waitWords()`. A change that only has `depends_on:` falls back to "lands after" instead of showing nothing.
