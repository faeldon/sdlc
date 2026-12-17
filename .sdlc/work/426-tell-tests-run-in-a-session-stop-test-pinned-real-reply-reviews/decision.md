DECISION: READY

**Why:** All three outcomes are built, the code, docs and behaviour reviewers all passed in round 1, and `./check.sh` passed on this build. The briefs' clause is proved by a sound `checks.md` section. The one part of the intent left unmet is a failing test for deleting the `pre` half of `committed`, and the code shows that half is redundant.

**Open items**
- None. No reviewer raised a CHANGE.

**Decisions to confirm**
- SETTLED: D1: `plugins/factory/scripts/landing.py:3571-3578` sets `mine["pre"]` only to the head `_landing_commit()` returned, so whenever `pre` is set the landing-commit half of `committed` (line 3962) already holds, and a test of the `pre` half alone would need a state the code never writes. The code reviewer accepted this in round 1, and the removal is carried below.

**For the person at ship**
- Read first the new clause in `plugins/factory/agents/reviewer-code.md:74` and `reviewer-test.md:75`. It changes what every future factory review treats as a finding.
- The clause is pinned only in `checks.md`, not in the suite as the intent worded it, so no suite test fails if it is dropped later (D3, which you marked seen).
- The `as_the_person` fixture was also applied in `test_factory_decisions.py` and `test_factory_loop.py`, which the intent didn't name and `plan.md` explains. No production code changed.

- IMPACT: patch — the factory's code and test reviewers ask for real-reply tests of agent-text readers; the rest is tests only.

- UNDONE: `_train_stop()`'s `committed = mine.get("pre") or _landing_commit(tree, name) is not None` (`plugins/factory/scripts/landing.py`): the `pre` half is redundant. A change with `pre` set is put back to `pre` (`_back_to()`), which is its landing commit, so `_landing_commit()` is already true there; no test can fail on deleting it. Drop it to `_landing_commit(...) is not None` alone, in a change that may touch production code (426 touched none). → nit: plugins/factory/scripts/landing.py: Drop the redundant `pre` half of `_train_stop()`'s `committed` {simplify S low}
