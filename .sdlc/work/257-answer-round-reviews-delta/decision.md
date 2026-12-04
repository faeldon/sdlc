DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`. Round 1's two test CHANGEs (F2, F3) are fixed, and the test reviewer passed round 2. What remains is the nits F1, F5, F6 and F7, which the reviewers marked minor or below the filing bar. The spec sets both defaults, and the build follows it.

**Open items:** None. F5 and F7 (the restart-round test passes only because the round has no record) and F1 and F6 (a parenthesis and a long README bullet) are nits marked minor.

**Decisions to confirm:**
- SETTLED: D1: The spec sets the narrowing bound as a constant, `ANSWER_DELTA_PATHS = 5` beside `GATE_FIXES` (spec.md line 163), and R-line 58 tests it. It is an internal review-scope threshold with no config key, no published interface and no cost commitment. Round 2's code and test reviews passed it.
- SETTLED: D2: The spec's design note (spec.md around line 250) sends a gate fix back to the full list, following the intent's "doubt means the full list" rule. Round 2's code and test reviews passed it, and it errs toward more review.

**For the person at ship:** Look first at `answer_round()` in `plugins/factory/scripts/factory.py` (about line 1812, where the parenthesisation nit F1 sits). Then look at the R3 `ui`/`ux` and R4 tests in `tests/test_factory_loop.py`. No published interface is touched beyond what the spec names. The README bullet at `plugins/factory/README.md:251` is long.

- IMPACT: patch — a narrowed answer round runs fewer reviewers, so a factory run costs less. Nothing a holder of the previous release must do differently, and nothing newly available.

There is no `notes.md` in the change folder, so there are no undone items.
