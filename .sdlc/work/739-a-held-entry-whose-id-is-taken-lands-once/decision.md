DECISION: READY

**Why:** R1 to R14 are built and tested by the reviewers' account. Every requirement has a test that would fail without it, or a `checks.md` check for R13. The last round is all `VERDICT: PASS`, with no Critical, High or Medium finding open. The gate record is `GATE: PASS`. The R13 section of `checks.md` follows your direction: it matches across line breaks, and its `pull-request.md` check looks for wording this change adds.

**Open items:** none. These notes are nits only:
- code: `_direct_steps()` has a comment but no docstring.
- security: the non-member comment case has no test, and `_entry_texts()` copies `register_github._chunks()`.
- docs: the reflow in `REFERENCE.md` is uneven.

**Decisions to confirm**
- CONFIRM: D1: The build records an id the text match took as given too. A rerun on this clone and `next-entry` then hold it. The spec defines `fresh` as the part no record held, which fits, but it adds one more stored record. Your yes at the landing is enough to confirm it.
- CONFIRM: D2: When R6 refuses, the build tells the person to give the held entry a new id from `next-entry`, ship again, then close again. The spec names the refusal but not the way on. This wording is a policy call, so the person's yes at the landing confirms it.

**What the person should see at the landing**
- SHOWN: The R2 change reverses the refusal from change 134. A held id the base holds with other text is now filed under the next free id, not refused. `test_close_refuses_a_held_id_the_base_holds_otherwise_before_merging` became R2's test. It is worth seeing because it changes a behaviour 134 deliberately added.
- SHOWN: The id shown before the landing can still change. The note appears in `--check`, and the report and `Close` commit name both ids.
- SHOWN: The builder's last edits (a `docs/REFERENCE.md` paragraph, then `notes.md`) came after its own `factory.py check 739` pass. The round's gate record is still `GATE: PASS`, and the doc and skill tests passed afterwards.

**For the person at ship:** look first at `scripts/closing.py: _branch_register_plan()`, which now holds the rename for every way of landing. Then look at `register_github.py: give()/given()`, and `land_change.py: _direct_steps()`. No published interface needs your approval. The close skill's report fields (`renumbered`, `renumbered_note`) are new, and R13 covers them.

- IMPACT: patch — a held entry whose id was taken now lands once under the next free id, where before close refused or filed it twice. Nothing a holder of the previous release has to change.

- UNDONE: `land_record.py` (around line 422) keeps its own copy of the held-entry rename a record's landing does (`next_entry_ids()` per clash, the one-pass regex). `closing._renamed()` now holds that pass for a change's close; the record's could call it rather than repeat it. → nit: scripts/land_record.py: call `closing._renamed()` instead of keeping a second copy of the held-entry rename {refactor S low}
- UNDONE: `test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed` covers the pull request's finish alone: stopping a local close after its post, one write at a time, never gets past the archive's write. R4's test proves the local close records the id, and the plan that reads it is shared. → dropped: R4's test proves the local close records the id and the plan that reads it is shared, so the gap is covered and a local-close test of the freed-id rerun couldn't be built.
