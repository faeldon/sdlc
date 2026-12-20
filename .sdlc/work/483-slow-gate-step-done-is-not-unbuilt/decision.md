DECISION: READY

**Why:** The change does what the intent's Outcome asks. A `Before the slow gate:` line answered `done` or `not needed` is no longer unbuilt, in `factory.py`'s `unbuilt_answers()` or in core's `unbuilt()`. An answer in the person's own words still counts as changed. All three round-1 reviewers returned PASS and `build/round-1.gate.md` is `GATE: PASS`. The reviewers found no Critical, High or Medium finding and no gap in the spec. Both copies of the rule are covered by tests that fail on the old code. `tests/test_modules.py` pins the two copies together, and the README sentence is in place.

**Open items:** None. The only two findings are nits, which no round asked to fix and which are not in `notes.md`:
- code reviewer: `scripts/factory_records.py:1087`, the `# fmt: skip` on a wrapped condition.
- docs reviewer: `plugins/factory/README.md:626-631`, uneven line wrapping.

**Decisions to confirm:**
- SETTLED: D1: The intent's Approach asks only for a match on exactly `done` or `not needed`. The plan settles case and spacing: it trims and lowercases because the decide skill may tick `Done`. The code follows `BEFORE_BUILD_SETTLED_RE`, which already ignores case, and the code reviewer agreed. Anything beyond the two words is still a changed answer, so it adds no scope, policy or interface.

**Reasons to escalate:** None.

**SHOWN:**
- SHOWN: The reviewers ran only fixture-based tests, not `ask --answered` or `start --for build` on a live run — the behaviour is proven through the shared functions the tests call, not an end-to-end run.

**For the person at ship:**
- Look first at `slow_gate_settled()` and `BEFORE_BUILD_OPTIONS` in `plugins/factory/scripts/factory.py`. Then read the matching condition in `scripts/factory_records.py`'s `unbuilt()`, which is pinned to `factory.py`'s by `tests/test_modules.py`.
- No published interface is touched. The change adds no command, key or record.

- IMPACT: patch — The factory no longer asks for a pointless patch round after a person answers a slow-gate step `done`. Nothing anyone holding the previous release has to do changes.

There is no `notes.md`, so no `- UNDONE:` lines are needed.
