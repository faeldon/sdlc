VERDICT: PASS

This change is almost entirely factory prompts, docs and tests. The one thing a person sees is a small addition to the board, so I judged that and the screenshots.

## Notes
- **What I read:** both screenshots (1280×800 and 390×844), plus the changed `scripts/board.py`. I ran nothing and read no other changed path.
- **The change on the board:** when a change's build step is `direct`, the "rework" chip in the round track reads "directed". That is the plain word for what is happening. It is the same chip, in the same place, and uses the same step state, current or paused, as the "fixing" label that sits beside it in the same code. Timing and typical-duration estimates count it with `rework` (`key = "rework"`), so the progress display stays consistent.
- **Screenshots:** the fixture board has no change in the directed step, so I couldn't see the new label rendered. I judged it from the code. It is a label string in the existing chip, so there are no new controls and no new states.
- **Layout and reach:** at 1280 and at 390 the board is usable. The status pills wrap, the cards stack to one column, and every card still shows what the person should do next ("decide D1", "fix its 2 problems"). Nothing was added that could break focus order or phone width.
- **Done well:** the label says "directed" in the person's terms, with no internal step name like `direct` leaking to the board. The change also reuses the existing label mechanism instead of adding a new display path.
