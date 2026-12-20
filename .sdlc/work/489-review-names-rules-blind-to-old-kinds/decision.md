DECISION: READY

**Why:** The change adds the one bullet the intent words to the end of Pass 1 in `.sdlc/REVIEW.md`. All three reviewers returned `VERDICT: PASS`. The gate record reads `GATE: PASS`. `tests/test_defaults.py` passed (129 tests), so the doc still holds only this repo's answers. There was only one round, with no disagreement and no Critical or High finding.

**Open items:** None. The code reviewer's one NIT is optional: it suggests pointing the bullet's examples at changes 456, 378 and 377. The intent fixes the bullet's wording, so I leave it. It is not in `notes.md`, because there is no `notes.md`.

**Decisions to confirm:** None. There is no `decisions.md`, so there are no open defaults or blocking decisions.

- SHOWN: The bullet's four examples are bare labels, with no pointer to escaping changes 456, 378 and 377. This was a deliberate choice, because the intent's Outcome fixes the wording. — Reviewers may find the examples terse.
- SHOWN: The change is Tier 1 and the builder wrote no `plan.md`. The proof is a `checks.md` check, which the behaviour reviewer expected to pass but did not run. The builder reports it failed before the edit and passed after. — The person may want to run the check once.
- PERSON: Run the `checks.md` check, which cuts Pass 1 out of `REVIEW.md` and greps for the bullet's opening sentence. Only the builder has run it. The landing's `accept` step can run it.

**For the person at ship:**
- Look first at the end of `## Pass 1 — Correctness` in `.sdlc/REVIEW.md`, which holds the whole diff.
- It must sit after "Two versions of the plugin's code in one run", under no new heading.
- It must not restate `guide/review.md`.
- No published interface is touched.

- IMPACT: none — Only this repo's own review doc changed. Nothing a holder of the previous release receives is different.

There are no unticked `- [ ]` items in `notes.md`, so no `- UNDONE:` lines follow. No irreversible paths are named, so no `- RECOVER:` lines follow.
