DECISION: READY

**Why:** All 14 requirements are built and covered by reviewers' accounts. R6–R10 each have named tests in `tests/test_retro.py`, and R1–R5, R11 and R13 are covered by the seven `checks.md` sections. The gate's attempt 2 passed after the one pinned-heading test was updated. Round 1 is all `VERDICT: PASS`. The person settled D1 by running `record`. R12 doesn't stand in for a test, because `test_this_repos_setup_record_is_current` runs in the gate and passed.

**Open items:**
- None open. Two docs nits remain, with no `notes.md` entry. Docs reviewer: `plugins/factory/agents/spec-writer.md:22` lists the intent's sections without *Adds or removes*. Docs reviewer: `docs/REFERENCE.md` may list sub-keys of `simplicity.subtraction` that weren't checked against the code. Neither would stop a later run.
- Code reviewer, nit: `retro.py:4677` could use a comment on the direction of the rework pairs. Test reviewer, nit: the `_patches` fixture's naming is shared by several tests.

**Decisions to confirm:**
- D1 is ticked, decided by the person. There are no open defaults.

**For the person at ship:**
- Look first at `scripts/retro.py`: `_subtraction()`, `_rules()` and `_simplicity_text()`, then at `scripts/indicators.py`: `repeat_runs()`, `rework_chains()` and `bullet_leads()`.
- Then look at the wording of `templates/intent.md` and `templates/spec.md` (irreversible paths) and the new `#### What a change could remove instead` block in `guide/process.md`.
- No published interface needs prior approval. `TEMPLATE_READS` is unchanged, and the template and `simplicity.subtraction` additions fall under the approved spec's *Contracts touched*.
- The person's own steps are R12's `record` and `drift` check, which are done, and the paid `run-cases` for the `intent` and `retro` skills.

- IMPACT: minor — a host gets a new optional `## Adds or removes` intent section and a spec clause. The retrospective can also report `simplicity.subtraction` figures. Nothing is required or refused.

**Undone items:** `notes.md` doesn't exist, so there are no `- [ ]` items.

**How to recover:**
- RECOVER: templates/intent.md, templates/spec.md: fix forward: a revert doesn't reach a host's copied template or override. A later change edits the templates to drop the section and clause, then each host refreshes through `/sdlc:setup`.
