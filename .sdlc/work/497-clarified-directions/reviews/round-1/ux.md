VERDICT: PASS

This change doesn't alter the board's layout or controls. Its only board edit is in `scripts/board.py`: the track label "directed" appears when a build's step is `direct`. That edit predates this change's UI, and the rest of the change is supervisor, skill and prompt text.

## Notes
- I read both screenshots, the 1280 and the 390 width of the board, and `intent.md`. At 390 the cards stack and the header pills wrap, and the task is still doable. I read `board.py` around the track-label code at lines 930–965. I didn't open `spec.md`, the gate record or the other changed files. The screenshots show a fixture board that has no clarified direction on it. I couldn't see whether a clarified direction appears on a card. I couldn't see a loading or error state either.
- The "directed" label reads as the word for a step done with a direction. It follows the existing wording pattern of "fixing" and "parked".
- The `directed` label has no explanation for someone who doesn't know the direction step. The board doesn't show whether the direction was clarified or came in the person's own words. If the person should see that on the card, the spec should say so. The intent only requires that readers treat both kinds the same.
- The shot's `rework` pill in the 008 B1 row stays plain, so I couldn't judge the "directed" state visually.
- The change does one thing well. A person approves the exact clarified text before anything is recorded, and the intent keeps the person's own words next to it.
