DECISION: READY

**Why:** Round 2 is `VERDICT: PASS` from all five reviewers, the round-2 gate (`./check.sh`) is green, and all four changes the arbiter kept in round 1 are made. What is left is minor wording, two pre-existing faults and one display limit (D1) that you can weigh at the landing.

**Open items**
- No `CHANGE` is unresolved.
- Nit (code): `_progress()`'s docstring in `scripts/board.py` doesn't mention the spec step.
- Nit (code, docs): `_spec_progress()`'s docstring doesn't state the `--recheck` gap, although D1 assumed it would.
- Nit (code): `seed_draft()`'s docstring still cites `specifying()`'s rule.
- Nit (docs): the board paragraph in `docs/REFERENCE.md` doesn't describe the `spec` track.

**Decisions to confirm**
- CONFIRM: D1: the build assumed a `--recheck` may read `waiting on you: spec draft` while it runs, because nothing records it and your intent says nothing new is written for this step. Your yes at the landing is enough, since it is a brief display limit on a read-only card; the sentence D1 expected in `_spec_progress()`'s docstring was not added.

**For the person at ship**
- Look first at `spec_running()` in `scripts/factory_records.py`. A revision is detected from a `(person, revise)` line, with `decisions.md` newer than the draft.
- If a revision session fails without rewriting the draft, the card reads running until `AGENT_TIMEOUT`. Its `next:` line says to rerun if the session ended.
- `seed_draft()` now uses the same rule, so a seed card being revised also reads running.
- The `next:` line names `/sdlc-factory:spec NNN` even when `/sdlc-factory:build` is the session drafting the spec.
- The screenshots show the running card, and round 1's desktop shot showed the waiting one. Neither round shows the new cards at phone width or in a dark theme.

**Release impact**
- IMPACT: patch — the board shows more clearly what a Designing card is doing; nobody has to do anything differently and nothing new is written.

**Undone items**
- UNDONE: pre-existing: [correctness] scripts/factory_records.py:1854: a seed card also reads `waits` while its spec-writer is resumed for a revision or recheck, because the resumed id already has a cost row → dropped: the revision half is fixed in this change, since `seed_draft()` now calls `spec_running()`; the recheck half is the limit D1 asks you to accept
- UNDONE: pre-existing: scripts/board.py:1009: an upgraded factory run at `stage: plan` (`STEP: spec`, paused build track) still says `next: /sdlc:spec`, which points the person to draft the spec by hand although the factory run is the one drafting it → bug: low: scripts/board.py: An upgraded factory run's card says next: /sdlc:spec while the factory drafts the spec
