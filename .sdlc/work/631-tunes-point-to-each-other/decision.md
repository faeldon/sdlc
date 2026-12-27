DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`. The `_core` fix is in: a row counts as measured only with `value` not None, no `unmeasured` key and `n >= TUNE_FEW`. The `FEW` and `AT_FEW` fixtures would fail without that fix. The behaviour reviewer ran `tests/test_factory_tune.py` (25 passed), and the round-2 gate is green. Both open defaults follow the intent's own constraints. No requirement is untested or departs from the spec.

**Open items:** none. Two nits remain, both low:
- `tuning.py:146`, a style nit from the code reviewer: the `why` text has two formats.
- `docs/FEATURES.md:126`, from the docs reviewer: the tune entry is long.

**Decisions to confirm:**
- SETTLED: D1: how `sdlc.py tune` is run is an implementation detail, not a contract. The intent's Constraints and Contracts only require running the `sdlc_path()` one. `factory._sdlc()` does that, and the code and tests (null with a `why` on failure) cover the failure cases.
- SETTLED: D2: the intent's Constraints say the retrospective "reads only the figures its counts already carry", with no new counts. Train sizes aren't in those counts, so leaving them out follows the intent. The skill text uses ejections alone.

D3 is a `finding` line, so it is no reason to escalate.

- SHOWN: the remote gate mirror's Actions budget runs out today (2026-12-27) and resets 2027-01-01. Until it is raised, round gates fall back to this machine (D3).
- SHOWN: the open question on whether the factory's pointer fires on any measured figure or only when a figure argues against the value was built as "any measured figure". This is the seed's own rule, and the script decides it as a fact.

**For the person at ship:**
- Look first at `plugins/factory/scripts/tuning.py`: `_core` and `CORE_TUNE_KEYS`.
- Then `plugins/factory/skills/tune/SKILL.md`: the end line and its condition.
- Then `skills/retro/SKILL.md`: Step 2's settings bullet, Step 3's Tune disposition and Step 7's end line.
- No published interface is touched.

- IMPACT: minor — someone holding the previous release newly gets a `core` field in `factory.py tune`'s output and tune pointers in the factory's tune report and the retrospective.

`notes.md` doesn't exist, so there are no undone items.
