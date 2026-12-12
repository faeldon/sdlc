DECISION: ESCALATE

**Why:** All five reviewers passed round 1, the round gate is green and only nits remain. D2 means the build doesn't deliver part of the intent's first Outcome: a landing fix to `spec.md` still stops at `runs/edited.md`, and only you can accept that or change the rule. D1 sets how far the feature reaches, which the intent still lists as an open question.

**Open items** (all nits; none asked for a CHANGE):
- F1 (code): the records-only refusal case in `tests/test_land.py` writes nothing under `reviews/`.
- F2 (security): a new line in `plugins/factory/README.md` runs past the wrap width.
- F3 (test): no case covers `spec.md`, so removing it from `FIX_DOCS` fails no test.
- F4 (test): the train test never places `accept` after `checks`.
- F5 (docs): in the README, "Your words for it" now reads as referring to `checks.md`.
- F6 (docs): the README and land skill leave out that a changed command not on the read-only list stops at `accept` without reaching the approver.

**Decisions to confirm:**
- ESCALATED: D1: this sets which documents a landing fix may amend, which is scope. The build follows the four named in the intent's Outcome and Approach, but the intent's open question (those four, or any tracked document in the folder) is still not struck.
- ESCALATED: D2: the intent's Outcome says a `spec.md` fix is amended and reaches the gate, but the build stops it because no agent may edit an approved spec. You have to choose between narrowing the Outcome and loosening that rule.

**For the person at ship:**
- Look first at `cmd_land_fix()` in `plugins/factory/scripts/landing.py`, a sensitive path, and the new `FIX_DOCS` line. It matches exact paths directly in the change's folder, so run records and nested files don't count.
- A fix can now consist only of an `intent.md` edit, frontmatter included (`tier:`, `closes:`, `depends_on:`). The security reviewer rated this Info, since your fix words start the session and the landing reviewers read the amended commit.
- `checks_clearance()` and the landing's question are unchanged.
- I found no `notes.md` in the change folder, so there are no undone items to dispose of.

- IMPACT: patch — a landing fix whose only edit is to the change's `checks.md`, `plan.md` or `intent.md` is now taken instead of refused, and nobody has to do anything differently.
