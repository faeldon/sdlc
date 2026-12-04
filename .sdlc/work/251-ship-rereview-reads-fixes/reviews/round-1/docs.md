VERDICT: PASS

No doc now says something false after this diff, and the added behaviour is covered where a reader would look. I did not run the gate or any tests. I checked the docs against the diff and against `sdlc.py`'s own comments and docstrings.

## Notes
- NIT: docs/REFERENCE.md:771: the marker paragraph in the board section says the marker holds ship's step. It could add "and its review rounds". The *Ship* section and AGENTS.md already cover this. {docs S low}
- NIT: skills/ship/SKILL.md:358: the new winding-down sentence is one very long line. Wrapping it to the file's usual width would read better. {docs S low}
- NIT: skills/ship/SKILL.md:370: the new `fix <ids> first` clause sits in a long line next to the older wording. Wrapping it would read better. {docs S low}

Done well:
- REFERENCE.md names the exact rules, with the round-2 and round-3 triggers. It says when a fix round falls back to a full review: a fix touches a path no earlier round read, `HEAD` moved, or the content is gone. It also gives the new note-line wording.
- AGENTS.md carries the new marker contents and the unreferenced-blob side effect once, with `review_rounds_of()` as the pointer.
- The new text in `fresh.md` and `SKILL.md` matches the script's `scope` and `why` outputs.

Docs read: AGENTS.md, docs/REFERENCE.md (the Ship section and the board and marker paragraph), `skills/ship/SKILL.md` and `fresh.md` (diff), and README.md and CONTRIBUTING.md (searched; nothing relevant). I also read the `intent.md` Outcome and the `sdlc.py` diff for `SHIP_ROUNDS`, `record_review_round` and `review_rounds_of`.
