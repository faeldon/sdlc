The rework is done (list intact, separate sentence), though it sits after the list's closing sentence rather than right after the parenthetical; acceptable.

VERDICT: PASS

## Notes
- The round-1 documentation finding is fixed. In `docs/REFERENCE.md`, the `Sdlc-Rework` parenthetical list is intact again. The sentence "The spec edits are read from the session transcripts, so a spec that a factory agent or a landing fixed counts none there; `Sdlc-Spec` measures that from git." follows it, as asked.
- I read the diff of `docs/REFERENCE.md` only. I ran no tests this round, and the rework touched no test files. The gate's record for this round covers the suite.
- Both round-1 nits are still true:
- NIT: tests/test_retro.py: `test_spec_figures_by_group` leaves the `0` and `21+` bands unasserted; only the `1-5` and `11-20` bands are checked. {tests S low}
- NIT: tests/test_archive.py: `_tier2_shipped` rewrites the intent by string surgery, which is brittle if the intent template changes. {tests S low}
- No `checks.md` section was in scope this round.
