VERDICT: PASS

No doc is false after this diff, and nothing needs adding.

## Notes
- NIT: docs/REFERENCE.md:1905-1917: the Seeds-button paragraph is now one long run-on sentence, and a hard-wrapped line breaks after "under `All`, a". Splitting it into two sentences would help. {docs S low}
- Done well: the REFERENCE.md edit covers the new `Not taken` filter, which opens first and has a count equal to the button's. It also covers a taken row showing `held by` with no copy button, and the filter holding until reload. It also keeps the earlier `startable` explanation. I found no other doc that names the register's filters.
- Read: `intent.md`, the diff for `REFERENCE.md`, `sdlc.py`, `board.py` and `board.html`, and a grep of `README.md`, `CONTRIBUTING.md` and `AGENTS.md` for the filters and the drawer. I didn't read the test diffs or `plan.md`.
- Unsure: "holds until the page reloads" is my reading of the unchanged `let seedFilter` variable, which the diff keeps. I didn't check whether anything else resets it.
