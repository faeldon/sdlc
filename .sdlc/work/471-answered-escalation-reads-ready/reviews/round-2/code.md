VERDICT: PASS

Round 2 made all three kept changes. They are docs-only, and nothing new is wrong with them.

- `docs/REFERENCE.md:1028`: the `read the escalation` rule now adds "and not every `D<n>` its `- ESCALATED: D<n>:` reasons name answered (ticked, `→ decided:`)". It reads slightly roughly after "in its ledger,", but the meaning is right.
- `docs/REFERENCE.md:2444`: the Findings bullet now says a `- FINDING: none.` line, or an empty one, files nothing.
- `plugins/factory/README.md:861`: the same behaviour is now stated there.

## Notes
- NIT: scripts/sdlc.py:7640-7643: the `needs_of` docstring was reflowed by hand, and one line now holds only "the rules". Rewrap it. {style S low}
- NIT: plugins/factory/README.md:865: the added clause "only `none` (in any case, with any punctuation) or nothing says there is none, and files nothing. It is never" runs past the file's usual wrap width. Rewrap the paragraph. {style S low}
- Done well: the docs now match the code's three exceptions, and the change has tests in `test_board.py`, `test_factory_decisions.py` and `test_sdlc.py`.
- I ran no tests or commands beyond reading the diff. This round touched only docs.
