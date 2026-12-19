VERDICT: PASS

The UX part of this change is small: the board card's new "Answers not built" row, its "needs you" line and its "next:" line. They all work for the person.

## Notes
- **Read:** I read both screenshots (1280×800 and 390×844), `intent.md`, and the changed UI paths: `scripts/board.html` (card flags, lines 780–796), `scripts/board.py` (`unbuilt_row`, and the `next:` text at about line 1117) and `scripts/sdlc.py` (`needs_of`).
- **Not seen:** the screenshots are of the `drafts` fixture, which has no unbuilt-answer card. I judged the new row from the code, not from a picture.
- **Task and wording:**
  - An unbuilt answer shows a flag row reading "Answers not built · build it first".
  - The "needs you" line adds `build answers D1, D2`. It stays hidden while a patch round is running.
  - The "next:" line reads `/sdlc-factory:build NNN builds them, then /sdlc-factory:land`. That tells the person what to do next.
  - A running patch round has its own "next:" text ("wait for it…"), and a stopped round names why it stopped.
  - The words match across the row, the needs line and the next line.
- **Reach, minor:**
  - The per-answer lines (`D<n> (source): question`) appear only in a `title` tooltip on the row.
  - Keyboard and touch users can't see them. At phone width the card still shows the ids in "needs you", so the task can still be done.
  - Consider adding the lines to the card's expandable detail or putting the lines in the body. This is not blocking.
- **States:**
  - The "escalated: answered" badge goes away once an answer is unbuilt, because `answered()` turns false. That avoids the old misleading Ready state.
  - The row is hidden outside `stage: test`, which matches the spec.
- **Done well:** the board's flag, its needs line and its next-step command all give the same instruction, and the card no longer sits in Ready.
- **Not covered:** I did not review the decide and land skill text for wording. Those are agent and terminal prompts, not the page.
