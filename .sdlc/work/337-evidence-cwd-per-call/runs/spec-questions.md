
**Answered from the code:**

1. **Does a `cd` in one call carry into the next?** The records answer part of it. 313's record shows a move outside the checkout coming back with `Shell cwd was reset to <own>`. 327's record shows a move inside the checkout not carrying: its Call 10, `uv run --quiet --group dev pytest -q tests/test_round_tests.py`, found `tests/` from the root and passed 30 tests. So moves inside the checkout don't carry (R1), and a move outside with no reset line still keeps the session away (322). Whether this is the same on every platform and Claude Code version can't be checked offline. The builder's survey of every committed record is the check that's free, and the build escalates if any record disagrees. The record needs nothing new to tell the two cases apart.
2. **How is "matches an earlier reply" decided?** By a digest of the replaced reply's citations, which `agent` writes into the new run's header (`Replaced:`), plus the condition that the reply's own session ran none of its citations. An honest reply that is the same twice ran its commands in its own session, so it is never named as copied (R8).
3. **How many of the 41 stops each cause explains** is the builder's survey, recorded in `plan.md`'s notes. It is in Verification, not a requirement, because only the person can weigh it.

**Left for you:**

1. **Should a copied reply be refused even when every citation ran in an earlier session?** With this change, 327's own reask, a fresh session that ran one `cat` and repeated its predecessor's evidence, would pass, because its citations ran in Run 1.
   - **Leave it (the spec's default):** fewer stops (O3), but a behaviour verdict may rest on a session that checked nothing itself.
   - **Refuse it:** every copied mend or reask becomes a stop, then `hand` after the reask. That gives more stops, but every verdict rests on its own session's runs (O6).
2. **Loosening 322's rule for moves inside the checkout.** This is an edit to the evidence module's contract, backed by 327's record. Approving the spec approves the loosening. If you'd rather keep every move away until a paid run proves otherwise, say so, and R1 becomes a verification item instead.
