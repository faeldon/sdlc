VERDICT: PASS

This change has no user-facing surface. The intent says "no behaviour". It cuts AGENTS.md's Architecture section to a map of pointers and moves any detail the map held into docstrings. The task, states, words and reach checks have nothing to apply to. The one screen the factory captured, the board, is untouched by it.

## Notes
- I read `intent.md` (Tier 1, so there is no `spec.md`) and the 1280x800 board screenshot. I did not open the 390x844 shot, because no UI code changed.
- I did not read the changed paths line by line. They are AGENTS.md and the docstrings of `factory.py`, `machine_pool.py`, `board.py`, `closing.py`, `retro.py` and `sdlc.py`. The intent limits them to docstring edits. `board.py` is the only one that could affect the board page, and I judged it docstring-only for the same reason.
- I did not read the gate record, so I can't confirm the test count. The intent requires the tests that read AGENTS.md to pass unchanged.
- The board in the screenshot is coherent:
  - The needs-you cards say what to do next: "decide D1", "rerun to ask an agent again", "fix its 2 problems".
  - The columns have one-line descriptions.
  - Each card's state is in words, not colour alone.
- A reader following a pointer from the map to a docstring is the nearest thing to a user here. I did not check that each pointer lands on a docstring holding the moved detail. That belongs to the code and docs reviewers.
- The intent's open question, whether to retire seed 2026-12-23-15 once this lands, is already marked as the person's call. I'm raising nothing new on it.
- The change keeps the 400-line cap and the pinned test phrases. That keeps the contributor-facing map stable while it frees headroom.
