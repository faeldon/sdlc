DECISION: ESCALATE

**Why**
The build follows the intent's Approach, all round 2 reviews pass and the round gate is green. But `Sdlc-Runtime` records only the version at close, so the intent's Outcome ("never under a version it only partly ran on") can't be met. Accepting that narrower result, asking for more recording or holding the change is a scope call, so it is yours.

**Open items**
- No CHANGE is unresolved. Both round 1 changes (code and docs) were made and passed in round 2.
- One nit remains, raised by code and docs: `docs/REFERENCE.md` around line 1691 is about 121 characters, much longer than its neighbours.

**Decisions to confirm**
- ESCALATED: D1: the split is by the version at close, so a change that spanned a release counts under the later one, and only you can accept that narrowing of the approved Outcome.
- ESCALATED: D2: this is the same question as D1 (keep the split by closing version, documented, or record every version in a follow-up), so one answer should settle both.

**For the person at ship**
- **The question to answer:** the labels now say what the data is. The docstrings, the report heading and column, and `docs/REFERENCE.md` all say "at close". The table still can't show which versions a change ran on before it closed.
- **What it shows on real data:** in the behaviour reviewer's run of the 2026-12-11 window, 21 of 22 Tier 1 changes and 21 of 24 Tier 2 changes closed on 1.13.0. The other groups have one or two changes each, so the split may not explain the cost rise by itself.
- **Published interface:** `retro --json`'s `cost.per_version` and the new table in the report's `## Cost` section. You approved both in the intent's Outcome. No other `cost` figure changed against the base script.
- **Wording this change didn't touch:** `docs/FEATURES.md:189` still says `Sdlc-Runtime` records the "plugin version the change ran on".
- **Gate:** round 2 passed with round scope only. An earlier attempt failed on a commit-signing test unrelated to this change, and the builder reports the fix is already on `main`.

- IMPACT: minor — the retrospective can now show each tier's cost per change by plugin version at close
