The plan is to reorder the train so the two small changes go first and 676 goes last.

All three changes edit `scripts/sdlc.py`, so they all overlap one another and overlap alone doesn't settle the order. None depends on another, and none touches a sensitive path. What does separate them is size and spread:

- **678** is the smallest (+41 -18). It touches only `scripts/sdlc.py` and one test file.
- **677** is next (+84 -14). It also touches only `scripts/sdlc.py` and one test file.
- **676** is much the largest (+828 -65) and spreads over 14 files: the config, `AGENTS.md`, the docs, `retro.py`, `indicators.py`, two skills and three test files. It has the most room to conflict, so it goes on top. That way, if it fails the gate or needs a patch round, it doesn't hold up the two small changes underneath.

Nothing has become ready since the train began, so there is nothing to add.

RULING: ORDER 678-status-count-line-always-shows, 677-docs-pass-lists-files-with-the-diff, 676-survey-of-tests-and-structure
WHY: all three overlap on scripts/sdlc.py and none depends on another, so the two small single-file changes (678 at +41, 677 at +84) stack first and 676 (+828 over 14 files including docs, skills, retro.py and indicators.py) goes last, where a conflict or patch round can't hold up the others
