DECISION: READY

**Why**
- Round 1 is all `VERDICT: PASS`.
- Requirements R1–R10 are each built and tested by the reviewers' account. The builder's evidence shows each test failing when its code was broken. R10 is proved by a `checks.md` section.
- The one ledger line, R1, is ticked and the person's own: it asked to drop the nit and to recommend the pull request on a base with no `[commands] check`, and the spec now does both.
- The three findings are minor, below the filing bar, and already dispositioned.

**Open items**
- None.

**Decisions to confirm**
- No blocking decisions are unticked and no defaults are open.

**What the person should see at the landing**
- SHOWN: `landing.py` is a sensitive path, and the security and code reviews both passed it. — the change reorders the answers so `yes, land directly` is first for two or more changes on a base that names a check. It adds no new push path, since the push still runs only on that chosen answer.
- SHOWN: F1–F3 are minor nits: a test written as a new parametrized test instead of an extension, two helper constants placed between tests, and one long line in `docs/REFERENCE.md`. — they are below the filing bar and none changes behaviour.

**A check only the person runs**
- PERSON: At the next landing of two or more factory changes in this repo, confirm the dialog lists `yes, land directly` first and the opening names `linux, windows` as running only once the changes are on `main`. Then use `leave one out` down to one change and confirm `yes` returns first. The person runs this.

**For the person at ship**
- Look first at `plugins/factory/scripts/landing.py`: `_recommends()`, `land_question()`'s answer order, and `land_short()`'s opening.
- The person already approved the recommendation and answer order in `intent.md` and in decision R1. No published interface changes: the answer labels are untouched, and `SKILL.md` is unedited.

- IMPACT: patch — the landing question gets a recommendation and a reordering. Nothing anyone holding the previous release has to do changes, and no config key is added.

**Undone items**
- `notes.md` doesn't exist, so there are no unticked items.
