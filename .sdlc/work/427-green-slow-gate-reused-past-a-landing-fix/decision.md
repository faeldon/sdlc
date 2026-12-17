DECISION: READY

**Why:** Each outcome in the intent is built and has a test by the reviewers' account, round 2 is PASS from all five reviewers, and the round-2 gate (`./check.sh`) is green. All eight changes kept in round 1 were missing tests and each now has one. `_reusable_build()` runs the slow gate whenever the record is unvouched, red, from another command or itself a reuse, or the base, batch or a `build_when`/sensitive path differs.

**Open items:** None.

**Decisions to confirm:**
- SETTLED: D1: The intent's Problem (#381) and its first outcome describe reuse in the *next* train, naming `land-<n>`, and `plan.md` shows that a fix for a kept review is only made by a later train, so the running-train-only option would never reuse anything. `_reusable_build()` looks in earlier landing rounds' vouched records only when the base commit, changes and order match (`_stack_matches()`), and round 2's tests pin those limits.

**For the person at ship:**
- Read `plugins/factory/scripts/landing.py` `_reusable_build()` and `_reuse_build()` first. This is the sensitive path, and the code that lets a train skip the slow gate.
- The intent's outcome says "no green build sits on an earlier tip of the same train". The build reads "same train" as the same base, changes and order across earlier landing rounds (D1).
- One low-value nit is still open: a newer vouched FAIL on a matching stack is skipped, so an older PASS could be reused over a more recent red of content that `build_when` can't tell apart.

- IMPACT: patch — a host's landing train skips a slow-gate rerun that a landing fix can't affect, and nobody has to do anything differently.

- UNDONE: A reused attempt carries no `Seconds:` line, so a gate-time reader never counts it as a run; if a reader of `.build.md` records ever counts attempts, it should skip `Reused:` ones. → dropped: it is a note for a reader that might be written later, with no work to do now; a reused attempt already carries its `Reused:` line, and `_reused_attempts()` already reads it where it matters
