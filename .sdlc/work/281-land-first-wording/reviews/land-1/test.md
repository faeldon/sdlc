VERDICT: PASS

The change has one new test, and it can fail. I found no requirement without a test that would fail without it.

## Notes
- **Outcome 1 (the places named reword to land-first):** `test_no_factory_hand_off_says_ready_to_ship` scans the build, land, decide and status skills, both READMEs and `factory.py`, and fails on "ready to ship", "ready for the person to ship" or "order to ship them". Reverting any of those edits would trip it.
- **Outcome 2 (the test itself):** its second half checks that build's description and the root README's factory bullet name `/sdlc-factory:land` before any `/sdlc:ship`. It fails if the order flips, or if land is missing.
- **Land-round conflict:** the one conflict, in land's frontmatter `description:`, is resolved. The description keeps 275's clause and 281's "ready to land". It is still over 80 characters and still says when not to use it.
- **Leftover wording:** `grep -rniE "ready to ship|order to ship"` over `plugins`, `README.md` and `skills` finds nothing.
- **Checks:** this is a Tier 1 change with no `checks.md`, so there are none to judge.
- **Run:** I ran `uv run --group dev pytest -q tests/test_skills.py::test_no_factory_hand_off_says_ready_to_ship` and it passed (1 passed). The gate's record for this round (`build/round-1.gate.md`) says `GATE: PASS`. There is no `land-1.gate.md`, so I took the whole-suite result from the round-1 record and did not run the suite myself.
- NIT: tests/test_skills.py:2650: the regex covers only "ready to ship" and "order to ship them", so a rewording such as "then ship it" in a scanned file passes unnoticed. A broader pattern would be speculative, so this is a low-value gap. {tests S low}
