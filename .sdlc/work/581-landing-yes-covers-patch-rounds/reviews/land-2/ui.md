VERDICT: PASS

The board's screenshots show nothing from this change, so this is a PASS with a note. The change is a landing-and-patch-round flow with prompts, docs and tests. Its only front-end path is `scripts/board.py`, and the board's visible styling isn't what it altered.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`.
- At 1280px the board has aligned columns and a clear needs-you versus workflow hierarchy. Chips, cards and status colours are consistent.
- At 390px the header chips wrap cleanly, cards stack to one column, and I saw no sideways overflow or clipping.
- I didn't see the new patch-round track the change adds in `board.py` (`_patching`, `PATCHING_WHY`). No sample card in the screenshots is in a patching state, so that part is unreviewed visually.
- I could only read files and couldn't run `git diff`, so I judged `board.py` from a text search rather than its full diff. It reuses the existing `PATCH_STEPS` track-step and card-hover mechanisms, so I saw no sign of one-off styling.
- The change reuses the board's existing track pills and hover text for patch rounds, and adds no new CSS.
