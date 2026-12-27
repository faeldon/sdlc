DECISION: READY

**Why:** Both nits from the intent are fixed. `view()` now keeps each entry's newest trusted notes comment, and the `ready_at_begin` test is parenthesised. Each fix has a new test, and the builder reverted each fix to show its test fails without it. All five reviewers returned `VERDICT: PASS` with no open findings. The round gate (`./check.sh --round --remote`) passed. `notes.md`, `decisions.md` and `plan.md` don't exist for this change, so no ledger line is open.

**Open items:** none.

**Decisions to confirm:** none.

- SHOWN: The gate warned that the remote gate mirror's Actions budget runs out on 2026-12-28, before it resets on 2027-01-01. Raising the limit by $56 would last until then. This matches the remote-gate billing issue already noted.
- SHOWN: The security reviewer noted that "newest wins" makes the `TRUSTED` check (`OWNER`, `MEMBER`, `COLLABORATOR`) matter more than before. The new test covers it: a newer outsider comment does not replace a member's notes.

**For the person at ship:** look first at the `view()` assignment in `scripts/register_github.py`, then the one-line parenthesis fix in `plugins/factory/scripts/train.py`. No published interface is touched, because the intent lists its contracts as none.

- IMPACT: patch — an issues register now shows each entry's newest notes instead of the oldest. No record format, trailer or lifecycle changes.

There are no unticked `- [ ]` items in `notes.md`, so no `- UNDONE:` lines are needed. No irreversible paths were named, so no `- RECOVER:` lines are needed.
