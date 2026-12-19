VERDICT: PASS

The docs match the change. The build follows the person's R1 direction. The one thing I didn't check is how the new column and card wording renders on the page.

- `scripts/board.html:1251-1252` now says `paused · starts when they land` for an approving hold and `paused · asks when they land` for a plain one. It says `lands after` for a change kept only by `depends_on:`.
- `docs/REFERENCE.md:1260-1262` and `plugins/factory/MACHINE.md:124-127` give the same three phrases. Both say when each applies, and that a row ends with how long the change has waited.
- I found no leftover doc line that uses the old `held` or `depends_on` tag words for these rows (grep of `docs/`, `README.md` and `plugins/factory/*.md`).
- `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` make no claim about these rows, and the diff doesn't touch them. The stale-lines list was empty.

## Notes
- NIT: docs/FEATURES.md:166: the `Landing` wording now covers a change that is "being shipped, or committed". I didn't check that against `column()`. {docs S low}
- Done well: the same three phrases appear in REFERENCE.md, MACHINE.md and the code, and the held-on-approval case is described precisely.
- Read: all four named docs, the diff of the docs and `board.html`/`board.py`, and grep for `held_approves`. I ran no gate.
