VERDICT: PASS

This change adds no page or control. The only user-facing part is the board's progress track, which now treats a `handback` step as finished. I judged the remaining states from the code, because the screenshot set has no `handback` card.

## Notes
- **What I read:** the 1280 desktop screenshot (the 390 phone one I didn't open), `intent.md`, `scripts/board.py` around lines 540–590, and the `handback` step in the build skill (`SKILL.md` line 493 onward).
- **Board track:** in `board.py`, `step in ("handback", "done")` sets `at = len(TRACK)`. A handed-back card therefore shows every step ticked, the same as a done card. That matches the intent: finished but for the move.
- **Card text:** `scripts/board.py` has no `handback` wording beyond that line. The "next:" text on such a card comes from the existing stage-based logic, which I didn't see rendered. A change at `stage: build` with a decision in may show a "next:" line that doesn't mention the hand-back. The ticked track makes this mild, but it is worth checking in a browser.
- **Skill wording:** the `handback` step in the build skill says what state the change is in and tells the supervisor to run the move, then ask `verdicts` again. The same wording is used for the other steps.
- **States I couldn't see:** a card at `handback` was not in the screenshots, which show the existing cards only. I judged it from the code, as above.
- **Done well:** the hand-back is now a step `verdicts` names, so the supervisor no longer has to remember it. The board's track and the skill's step both use the same word, `handback`.
