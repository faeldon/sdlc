---
id: 371
slug: undone-notes-as-nits
kind: plan
created: 2026-12-14
updated: 2026-12-14
---

# 371 — The approver files nit-sized undone notes as nits, and the factory offers them to the next change on their paths · plan

> Written after reading `landing.py` (`read_proposals()`, `land_parts()`, `land_shown()`,
> `land_question()`, `land_signals()`, `_dispose()`), `factory.py` (`UNDONE_RE`,
> `BUG_PROPOSAL_RE`, `NIT_WEIGHT_RE`, `_task_prompt()`, `_seed_nits()`, `cmd_seed()`,
> `seed_spec_prompt()`, `seed_question()`, `seed_preview()`, `cmd_seed_start()`),
> `holding.py` (`named_paths()`, `_tracked()`) and `sdlc.py` (`nit_entries()`, `held_entries()`,
> `_nits_report()`).

## Files to change

- `plugins/factory/scripts/factory.py`: `UNDONE_RE` gains `nit`; a `NIT_PROPOSAL_RE` (the
  bug's `paths: title` split, no severity) beside `BUG_PROPOSAL_RE`; `offered_nits()` and its
  renderer beside `_seed_nits()`; `_task_prompt()`'s first spec draft and `seed_spec_prompt()`
  append the `nits` part; `cmd_seed()` gains `offered_nits`; `seed_question()` and
  `seed_preview()` name the nits taken in beyond the group; `cmd_seed_start()` refuses one that
  isn't free; `PROMPT_PARTS["spec"]` gains `nits`.
- `plugins/factory/scripts/landing.py`: `read_proposals()` reads a `nit`; `land_parts()` gives a
  fileable one a `nit` dict and `shown`, an unfileable one a seed with its reason;
  `land_shown()`, `land_question()` word it; `_dispose()` holds the `[nit]` entry, ticks
  `→ nit: <id>`, adds it to `filed`.
- `plugins/factory/prompts/approve.md` (`undone`), `plugins/factory/prompts/spec.md` (new
  `nits` part).
- `plugins/factory/agents/approver.md`, `plugins/factory/agents/spec-writer.md`,
  `plugins/factory/skills/build/SKILL.md` (S2), `plugins/factory/skills/land/SKILL.md`,
  `plugins/factory/README.md`, `docs/REFERENCE.md`: one sentence each.
- Tests: `tests/test_land.py`, `tests/test_factory_seed.py`, `tests/test_factory_decisions.py`,
  `tests/test_prompts.py` (a `spec-nits` case so the new part is rendered; `Case` stubs
  `offered_nits`), `tests/prompts/approve*.txt` re-recorded, `tests/prompts/spec-nits.txt` (new).
- `.sdlc/work/371-undone-notes-as-nits/checks.md` (new): one `grep -F` per doc sentence.

As built (departures from the first plan): the tail is read by `landing.read_nit_proposal()`
with `factory.NIT_PROPOSAL_WEIGHT_RE` (any cost and value read, so `landing.nit_unfiled()` can say
why one is carried as a seed); `land_shown()` shows any part's `shown` line, so an unfileable
nit's reason reaches the question; `missing_nits()`'s reading moved into `drafts_taken()`, which
`nits_beyond()` shares for R13 and R14, and `start`'s JSON carries `nits_beyond`; `offer_part()`
renders the `nits` part for both spec prompts; `tests/test_prompts.py`'s `Case` also fixes
`autopilot_running()` and git's worktree list, boundaries the offer reads.

Reused, not re-derived: `factory.unwrapped()` and `item_lines()` (wrap and backticks),
`NIT_COSTS`/`NIT_VALUES`, `first_sentence()`, `holding.named_paths()`/`_tracked()`, `_sdlc()`,
`_seed_nits()`, `taken_lines()`/`_section()`, `_listed()`, `prompt_part()`, `autopilot_running()`.

## Work order

1. **Read a `→ nit:`** (R1, R7): `UNDONE_RE` + `read_proposals()` nit branch, tested over the
   five shapes; the existing wrap tests stay green unedited.
2. **Show it at the landing** (R2, R3): `land_parts()`, `land_shown()`, `land_question()`;
   unfileable causes become seeds with their reason; `land-check` test.
3. **File it on the yes** (R4, R5, R6): `_dispose()`; `land` test reading the entry back through
   `held_entries()` and `nit_entries()`; rerun test; cap test.
4. **Ask the approver** (R8): `approve.md`'s `undone` part; re-record `approve*.txt`.
5. **One reader of the offer** (R9): `offered_nits()`, tested on a scratch host.
6. **Offer it to the spec-writer** (R10, R11): the `nits` prompt part, from `_task_prompt()` and
   `seed_spec_prompt()`, never under autopilot; golden `spec-nits` case.
7. **Offer it in `seed`** (R12) and **show/refuse at `start`** (R13, R14).
8. **Docs and `checks.md`**: the six sentences, each with its check.

## Tests

- R1: `tests/test_land.py::test_read_proposals_reads_a_nit_in_every_shape` (5 params).
- R2: `tests/test_land.py::test_a_nit_that_cant_be_filed_is_carried_as_a_seed` (5 params).
- R3: `tests/test_land.py::test_land_check_shows_an_undone_nit_and_the_question_names_it`.
- R4: `tests/test_land.py::test_land_files_an_undone_nit_that_sdlc_nits_reads`.
- R5: `tests/test_land.py::test_a_landing_rerun_files_an_undone_nit_once`.
- R6: `tests/test_land.py::test_an_undone_nit_is_not_counted_against_the_cap`.
- R7: the existing `tests/test_land.py` wrap and disposition tests, unedited.
- R8: `tests/test_prompts.py` goldens (`approve*.txt` re-recorded).
- R9: `tests/test_factory_seed.py::test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths`.
- R10: `tests/test_factory_decisions.py::test_the_spec_prompt_offers_the_nits_on_the_intents_paths`,
  `::test_an_autopilot_spec_prompt_offers_no_nits`; spec goldens unchanged.
- R11: `tests/test_factory_seed.py::test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths`.
- R12: `tests/test_factory_seed.py::test_seed_offers_the_open_nits_on_the_entries_paths`.
- R13: `tests/test_factory_seed.py::test_seed_question_names_the_nits_taken_in_beyond_the_group`.
- R14: `tests/test_factory_seed.py::test_seed_start_refuses_taking_in_a_claimed_nit`.
- Doc sentences: `checks.md`, one section per file.

## Rollback

`git revert` undoes the code, prompts and docs. It does not undo `[nit]` entries a landing has
already filed into the register in a `Close` commit: they are ordinary nits, read and retired as
any reviewer's are, so they can stay; to remove one, `/sdlc:triage` or an `inbox-commit` deleting
the entry. Nothing is published or written outside the repo.
