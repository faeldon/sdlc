VERDICT: PASS

## Notes

- **Read:** the 1280x800 and 390x844 board screenshots, and the board code the change adds (`scripts/board.py` `unbuilt_row` and its next-step line, and `scripts/board.html` lines 782–785).
- **Not read:** I didn't open `intent.md` or `spec.md`, and I didn't read the gate record, `decisions.md` or the other changed paths. The verdict rests on the screenshots and the board code alone.
- **Not seen in a screenshot:** neither screenshot has a card with unbuilt answers, so I judged that state from the code. At stage `test`, the card gets a flag row. Its text is "Answers not built · build it first". Its hover lists each answer as `D<n> (<source>): <question>`. The card's "next:" line says `/sdlc-factory:build <id> builds them, then /sdlc-factory:land`. The flag and the next step agree, and the next step names the command to run.
- **Words:** "unbuilt", "answers" and "build" are used the same way in the flag, the hover and the next-step line.
- **Reach:** the flag is a plain `div`, and the full answer list is only in a hover `title`. Keyboard and touch users see just the short text. The short text still says what to do, so the task can be done without the hover. Showing the list in the card body would make it reachable without a mouse.
- **Phone width:** the 390px layout stacks cleanly, with wrapping chips and readable cards.
- **Done well:** the board tells the person what to run next instead of showing a bare warning. The flag is built with `textContent`, so none of the answer text is rendered as HTML.
