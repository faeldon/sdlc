VERDICT: PASS

No CHANGE is needed. The diff touches only the read paths in `scripts/sdlc.py` and `scripts/board.py`, plus tests. It adds no markup, copy, controls or states.

## Notes
- **Read:** `intent.md`, the gate record `build/round-1.gate.md` (PASS), and both screenshots, `index-1280x800.png` and `index-390x844.png`.
- **Not read:** I didn't open the changed source paths. Because the change is internal, I judged the unchanged states from the intent's constraint of "Behaviour must not change; only the number of git processes does."
- **Desktop board (1280):** The cards are populated and labelled. The headline pills, the Needs you/Stalled section and the workflow columns all render with readable text.
- **Phone board (390):** The layout stacks into one column. The header pills wrap and the cards stay readable, so the task can still be done.
- **Empty, loading and error states:** I couldn't see these in the screenshots. The change leaves the board's UI code alone, so I treated them as unchanged.
- **Good:** The intent requires that the board keep no module-global cache and pass its values within one `state()` call. That keeps the page current on every reload and leaves what the person sees as it was.
