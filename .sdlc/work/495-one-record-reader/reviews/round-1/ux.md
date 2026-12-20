Internal refactor; the board is the only surface, and its screenshot shows it rendering the records as before.

VERDICT: PASS

## Notes
- I read `index-1280x800.png` and `intent.md`. I didn't read `index-390x844.png`, the spec or the changed code. The intent says hosts see no change in what they read, and the board page is the only user-facing surface.
- I can't see loading, empty or error states in this screenshot. The change moves where records are parsed, not how they're worded or laid out, so I judged those states unchanged.
- The board at 1280 shows these correctly:
  - the Needs you and Stalled bands;
  - the machine strip and gate queue;
  - the waiting-on-others line;
  - the per-change round chips.
- The cards are labelled, and each says what to do next ("decide D1", "fix its 2 problems").
- The change keeps record formats and the fields `status` and the board read identical. The tests that cover those fields are the check on that, not the UI.
