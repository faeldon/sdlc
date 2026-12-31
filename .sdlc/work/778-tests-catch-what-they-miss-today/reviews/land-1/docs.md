VERDICT: PASS

No doc is made false by this diff. AGENTS.md is the only doc it changes.

## Notes
- The two AGENTS.md edits (*Writes before a WAIT* and *Updates*) now match what `tests/test_modules.py` does. Both lists are compared in both directions, and the phrase may wrap over two lines, so a plain `git grep` misses some. The old claim that `git grep` prints the list is gone.
- I searched `docs/`, `README.md`, `.sdlc/*.md` and `guide/` for the two phrases, `a write before its WAIT, by a named exception` and `a write with no WAIT, state like the main lock`. None of them repeats the `git grep` claim, so nothing else is stale.
- NIT: AGENTS.md, *Writes before a WAIT*: the new wording says the test checks "the scripts' docstrings and comments". The reverse scan reads only top-level functions and constants, so a phrase in a method's docstring isn't seen. {docs S low}
- The rest of the diff is test helpers and test code, which no doc describes.
- I read AGENTS.md's diff, `tests/test_modules.py`'s diff and `intent.md`. I ran no commands beyond `git diff` and `grep`.
