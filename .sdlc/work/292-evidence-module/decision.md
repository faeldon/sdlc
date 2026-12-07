DECISION: ESCALATE

**Why**

The build is sound: all five round-1 reviewers passed it, the gate is green, R1–R11 each have code and a check, and the behaviour check found identical records, refusal wordings and mend causes between the base and this build. I escalate only because D1 and D2 are choices the approved spec lists under "Ask first". D1 sets review policy and cost, and D2 sets the change's scope, so neither is mine to settle.

**Open items**

None. No reviewer raised a CHANGE.

**Decisions to confirm**

- ESCALATED: D1: whether `plugins/factory/scripts/evidence.py` joins `[review] sensitive` is review policy and cost, and the spec's Boundaries reserve it as "Ask first". The security reviewer recommends adding it, in a follow-up, because the module holds the redaction and the vouched-record check. The code reviewer notes that leaving it out keeps the depth the code had inside `factory.py`. The build as it stands leaves it out.
- ESCALATED: D2: whether this change also adds an `evidence.py` row to `docs/CONTRIBUTING.md`'s file table is a question of scope, and the spec reserves it as "Ask first". The docs reviewer found that nothing in the table became false without the row. The build as it stands adds none.

**For the person at ship**

- **The diff:** look first at the early load in `plugins/factory/scripts/factory.py` (`_load_evidence()` and `_Names`, moved up beside the imports). Then look at the reference-only edits in `plugins/factory/scripts/landing.py`, the sensitive path this diff touches.
- **The move:** the code, security, test and behaviour reviewers compared it with the base. Apart from prefixes, the one change in moved code is the rewrap in `_note_unrecorded()`, which `plan.md` records.
- **Test count:** the figure of 4826 passed and 30 skipped comes from the builder's report. The gate record's output tail doesn't reach the pytest summary.
- **Retrospective indicator:** `.sdlc/function-heat.py`'s `FILES` doesn't list `evidence.py`, so the moved functions drop out of the function-heat indicator (findings F2 and F8, recorded).
- **Published interfaces:** the change touches none.
- **After landing:** the spec's person check, one real factory build to see the evidence record written as before, is still yours to run.

**Release impact**

- IMPACT: patch — the factory plugin's code and docs are reorganised, with the same refusals, records and mend causes, so nobody has to do anything differently.

**Undone items**

- UNDONE: pre-existing: tests/test_windows.py:24: `SCRIPTS` omits `plugins/factory/scripts/run_state.py` and `autopilot.py`, so the Windows rules never check either module → bug: low: tests/test_windows.py: The Windows rules never check run_state.py or autopilot.py
- UNDONE: pre-existing: tests/test_windows.py:24: `SCRIPTS` lists neither `plugins/factory/scripts/run_state.py` nor `autopilot.py`, so its subprocess-encoding, `shell=True`, LF-write and one-platform-import checks never read them. → dropped: the same fault as the item above, which is filed as the bug
