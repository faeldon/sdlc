DECISION: ESCALATE

**Why:** All seven reviewers passed round 1 and the gate is green. The put-back naming, the once-per-version rules note and the `STEP_GIT_BOUND` remeasure are built and tested. The hook outcome is met only for the copy read in place, which was already silent, so the change adds a test and no code. Whether to also silence a cached copy loaded beside a clone is a scope call, and `decisions.md` marks it `REASON: scope`, so only the person can make it.

**Open items:**
- None. All round-1 findings are nits, and none is a CHANGE.

**Decisions to confirm:**
- D2 and D4 are ticked-style findings with no options. Both record the same fact: the in-place copy was already silent, so the line came from a cached copy.
- D1 and D3 are the same default asked twice, which is the ledger duplication code's nit names.
- ESCALATED: D1: Whether to leave the hook's code as it is and only pin the clone's silence, or also silence a cached copy loaded beside a clone, is a scope choice. The second option rests on `claude plugin list` row shapes that are not yet recorded, and it would miss a `--plugin-dir` clone.
- ESCALATED: D3: This is the same question as D1, a scope choice between pinning only and adding a guard for the cached copy. Only the person can say whether the Outcome ("no line when read in place from a clone") is met by the test alone.

**Every other reason you escalate for:**
- None beyond D1 and D3.

**Shown at the landing:**
- SHOWN: The update-hook outcome is a test only, with no code change. The reported 1.15.0 line came from a cached marketplace copy loaded beside the clone, which this release can't change. — The person should know the line can still appear once a session while both copies load.
- SHOWN: `decisions.md` holds each question twice (D1 with D3, D2 with D4). — Answering either D1 or D3 settles the pair.
- SHOWN: The diff adds a stray blank line at `plugins/factory/scripts/factory.py:12664`. — It is style only.

**For the person at ship:** Look first at `plugins/factory/scripts/landing.py: landed_tip()` and its pinned copy in `scripts/factory_records.py`. Then look at `scripts/sdlc.py: put_back()` and `_close_line()`, and at `rules_told()` and `command_slots()` in `factory.py`. The diff touches no published interface that needed approval.

- IMPACT: patch — status and the board name the right landing command for a put-back change, and the rules note prints once per `claude` version. Nothing anyone receives gains a capability or needs a step.

`notes.md` doesn't exist, so there are no undone items to dispose of.
