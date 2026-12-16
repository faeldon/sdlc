VERDICT: PASS

No required changes. The new wording is clear, and I found nothing that leaves the person stuck or misled.

## Notes
- **What I read:** both screenshots (1280×800 and 390×844), `intent.md`, and the changed code in `board.py` and `sdlc.py` (`needs_of`, `next_action`, `_mark_loops`). I did not read `decisions.md`, because the change folder has none. I also did not read the gate record, tests or docs.
- **What the screenshots show:** the fixture has no idle-loop card and no upgraded-run card. Neither new state is visible, so I judged both from the strings in code.
  - The cards that do show (006 and 007) read well at both widths: red "needs you", then a clear `next:` line.
  - At 390px the Needs you column comes first and wraps cleanly, with no overflow.
- **Idle-loop card, judged from code:**
  - The "needs you" line reads `landing loop not running: rerun /sdlc-factory:land NNN`. The `next:` line reads `the landing loop isn't running: /sdlc-factory:land NNN takes it from its last step`.
  - Both give the person the state and the command. The card moves to Needs you, so it is no longer misleading under Landing.
- **Upgraded-run card, judged from code:**
  - The `next:` line reads `its factory run drafts the spec: follow it in the session running /sdlc-factory:build NNN (rerun it if that session ended)`.
  - This matches the wording of the existing 007 card ("decide D1 in the session running…"), and it replaces the misleading `/sdlc:spec`.
- **Smaller findings:**
  - The "needs you" line says "loop not running" and the `next:` line says "loop isn't running". The wording is slightly inconsistent, but both are understandable.
  - The `/sdlc-factory:land NNN` text is plain text, not a link. That matches the rest of the board.
- **Done well:** the new text names both the problem and the exact command to run, in the same style as the existing cards. `board.py` and `status` use the same `column()` rule, so their sections can't disagree.
