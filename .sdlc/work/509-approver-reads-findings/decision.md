DECISION: READY

**Why:** Both Outcome sentences are in `approver.md` and pinned by `test_the_approver_never_escapes...` as named below. Round 1's three reviewers all returned PASS. The gate's first attempt failed on a stale pin of the old ESCALATE wording, which the builder updated, and attempt 2 passed. There is no `decisions.md`, so no ledger line is open, and no Critical or High finding is open.

**Open items:** None. The only notes are two cosmetic nits about an orphan line in `approver.md:51` (code and docs reviewers). They are style-only and not worth a carried item.

**Decisions to confirm:** None. There are no open blocking decisions or defaults.

- SHOWN: The change is prompt-only, with no script, record or ledger-format change. It stops an approver from escalating on an unticked `finding` ledger line alone. The landing still lists such a line under *Findings to read*, and its yes records it seen.
- SHOWN: The code reviewer didn't run the tests itself and relied on the gate's PASS record. The behaviour reviewer ran the three approver tests.

**For the person at ship:** Look first at the new sentence in `plugins/factory/agents/approver.md` (*What you're given*) and the reworded *ESCALATE* paragraph. Then look at `test_the_approver_never_escalates_on_a_finding_line` in `tests/test_skills.py`. No published interface is touched. The intent lists its contracts as none.

- IMPACT: patch — the approver stops escalating on an open finding line alone, so changes land from Ready where they would have stalled under Needs you. Nothing else someone holding the previous release receives has changed.

No `notes.md` exists, so there are no unticked items to dispose of.
