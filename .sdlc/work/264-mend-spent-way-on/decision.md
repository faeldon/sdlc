DECISION: READY

**Why:** All seven round-2 reviews are `VERDICT: PASS`, and the round-2 gate record is green. Round 2 only changed `docs/REFERENCE.md` to cover the two changes kept from round 1. The code and test reviews from round 1 still stand. Nothing in the reviews says the spec was wrong. I found no `decisions.md` in the change folder, so there are no open ledger lines.

**Open items:**
- None. The only leftover is a style NIT from the code reviewer: two lines in `docs/REFERENCE.md` (around 703 and 722) run past the wrapped width.

**Decisions to confirm:**
- None. There is no blocking decision and no open default.

**For the person at ship:**
- Start with the `verdicts` stop-way logic in `plugins/factory/scripts/factory.py`. A stop whose mend is spent should now name `reask` and then `hand`, never `rerun`.
- Next, look at the wording in `runs/stopped.md`, the board and `status`, and at the matching text in `docs/REFERENCE.md`.
- I read no code diff and ran no tests myself. The reviewers' account and the green gate are my evidence.
- No published interface needing prior approval was identified.

- IMPACT: patch — a stop with its one mend spent now offers a fresh session of the role, then ship by hand, instead of a `rerun` that could never move the run on. Nothing anyone holding the previous release has to do differently.

**Undone items:**
- UNDONE: An approver's reask sends the `approve` prompt as it would read at the stop: `exhausted` is false there (a stop never sets it), so a reask after a run that ran out of rounds isn't told so. Its own last reply still holds the reasons; worth a look if approver reasks prove common. → dropped: the reask answers what the script found in the reply, and the last reply still holds the reasons; revisit only if approver reasks prove common.
- UNDONE: A reviewer's reask sends `review`'s `main` part alone, without the `reworked`, `handed` or `earlier` parts its first reply had: those depend on the step being `review`. It is told what the script found in its reply, which is what the reask answers. → dropped: by design, since the reask only answers what the script found in the reply.
