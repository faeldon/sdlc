DECISION: READY

**Why:** All three tests the intent asked for are built, and the reviewers say each fails when its guarded code is broken. The round gate passed, and round 1 is all `VERDICT: PASS`. The `sending` skip was removed, which the intent allows when no test can make it matter. The builder recorded that as D1, and the security reviewer traced every caller and found no behaviour change.

**Open items:** none are unresolved CHANGEs. The reviewers raised only nits:
- code: `tests/test_register_github.py:497`, the `assert total > 2` failure message is only a number.
- test: the 30s star-run limit in `tests/test_pull_request.py` costs 30s of gate time if the regression returns, and 10s would do.
- docs: `docs/REFERENCE.md:1293` says "writes nothing twice", which overstates the case while GitHub's listing lags.

**Decisions to confirm:**
- SETTLED: D1: The intent's Outcome says that if no test can make a skip matter, the skip goes and the reason is recorded here. The builder showed the `done` skip can fail a test (the lagging-listing test goes red without it), so it stays. The `sending` skip can't fail one, so it was removed. The security reviewer traced every removed `landed()` reader to a check that already runs before `once()`, and the code and test reviewers accept the removal.
- D2 and D3 are `finding` lines, not decisions. They need no line from me, and the landing shows them.

**What the person should see at the landing:**
- SHOWN: D2/D3 describe a gap that predates this change. While GitHub's listing lags, a rerun resends the one write that was stopped, an issue opened or a comment posted whose answer was lost. Writes before the stop are not resent. — "nothing filed twice" holds only once the listing has caught up.
- SHOWN: `docs/REFERENCE.md:1293` says "writes nothing twice", which the D2 gap contradicts for the stopped write. — the docs reviewer suggested softer wording.

**For the person at ship:** Look first at `scripts/register_github.py`, a sensitive path. The `sending` skip and `once()`'s `landed` parameter are removed there, and the module docstring is updated. The three new tests are in `tests/test_train.py`, `tests/test_register_github.py` and `tests/test_pull_request.py`. No published interface is touched.

- IMPACT: none — only tests were added and one unreachable skip was removed, so nothing a user of the previous release receives has changed.

- UNDONE: `register_github._post_once()` (triage's verdict comment) keeps its own `sending` skip, `there()`, which reads `verdicts(home)`, a read of its own, not `plan()`'s view. 587 looked only at `_Run.once()`; whether `there()` can ever find what a lagging listing hides is unchecked. → nit: scripts/register_github.py: check whether `_post_once()`'s `there()` skip is reachable, and remove it if not {robustness S low}
