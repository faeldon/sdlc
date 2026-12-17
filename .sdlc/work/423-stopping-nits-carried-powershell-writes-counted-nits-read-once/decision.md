DECISION: READY

**Why**
All three outcomes in the intent are built and tested, round 2 is `VERDICT: PASS` from code, docs and behaviour, and `./check.sh` passed on the round 2 build. The two changes kept from round 1 (the `ac`/`ni` aliases counting Bash commands as writes, and the stale `shell_edits=` definition) are both fixed and confirmed by the reviewers. The only open ledger line, D1, is one the person can weigh at the landing.

**Open items**
- None. No CHANGE is unresolved, and there is no `notes.md`.

**Decisions to confirm**
- CONFIRM: D1: The build has the approver escalate, as a look, a nit that predicts a stopped run and is missing from `notes.md` (`plugins/factory/agents/approver.md:39-42`). This follows from the intent's "carried to `notes.md`" and the existing READY rule, but the intent doesn't name the escalation, so the person's yes is enough to accept that it may cost a look at a future landing.

**For the person at ship**
- Look first at `plugins/factory/agents/approver.md:39-42` and the matching clause in `arbiter.md`. They change what future approvers and arbiters do, and only the wording is pinned by a test; no live approver or arbiter session was run.
- Then look at `scripts/metrics.py`. The four full cmdlet names count as writes in any shell call, while `ac` and `ni` count only in a `PowerShell` call, and `docs/REFERENCE.md:2183-2186` says the same.

- IMPACT: patch — `shell_edits=` counts more completely, the factory's briefs carry a nit that predicts a stop, and `open-seed` reads the nits once; nobody has to do anything differently
