VERDICT: PASS

Nothing in this change could be checked visually. The two screenshots are the existing index page at 1280 and 390 px, and neither shows a card in the states this change adds. I judged those states from the code and the intent.

## Notes
- **What I read:**
  - Both screenshots.
  - `intent.md`.
  - The grep hits in `scripts/board.py` (the `decided` and `directed` labels, around lines 672 and 1072–1193) and in `scripts/sdlc.py` (`answer_running` and `answer_words`).
  - I did not open `build/round-1.gate.md` or the test files, so I haven't confirmed the gate result.
- **States I couldn't see:**
  - A decide after a mend now gets a track instead of none.
  - A card whose builder is acting on the person's answer shows `decided D<n>` or `directed` as the current step, with elapsed time.
  - Its `next` text reads "the factory's builder is acting on your answer to D1: wait for it" (or "your direction"). That says plainly what is happening and what to do, and it fixes the original problem, where the card read as paused on the person.
- **Smaller findings:**
  - When the answer isn't tied to a decision id, the label falls back to plain `decided`. That's acceptable.
  - Cards are built with `textContent`, so no new reach or keyboard issues are introduced.
- **Done well:**
  - The words match the card's existing vocabulary. A card never claims to be waiting on the person while the builder is working.
  - A step record the board doesn't know still gives no track, rather than a wrong one.
