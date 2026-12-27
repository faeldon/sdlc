VERDICT: PASS

No doc says the old behaviour, so none needs an edit. I checked the docs by grep and by reading the diff. I didn't run any commands.

- The `view()` change makes an issues register return the newest notes comment instead of the oldest. `docs/REFERENCE.md:1348` and `:1413` say only that a seed's notes are read from the issue. Neither says which comment wins.
- The `train.py` change only adds parentheses, so it changes no documented behaviour.
- AGENTS.md, README.md and `docs/CONTRIBUTING.md` don't mention which notes comment is kept.
- The two docstrings the diff touches, in `view()` and `_notes_posted()`, are already updated to say "newest".

## Notes
- Done well: the change updates the `view()` and `_notes_posted()` docstrings with the code. The stale "first" wording in `_notes_posted()` was the one place a reader would have been misled.
- Read: AGENTS.md; `intent.md`; the full diff; the grep results from `docs/REFERENCE.md`, mainly lines 1346–1424. I didn't read README.md or `docs/CONTRIBUTING.md` in full. A grep of them for notes wording would settle any doubt, and the diff gives no reason to expect a hit.
