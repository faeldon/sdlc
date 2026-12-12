---
id: 341
slug: retro-intent-titles
kind: plan
created: 2026-12-12
updated: 2026-12-12
---

# 341 — A retrospective's proposed intent titles are recorded and followed through · plan

> Written by the factory's builder after reading the code, against the approved spec. Read by the
> review and the landing: what is built, in what order, and what proves each requirement.

## Files to change

- `scripts/sdlc.py`: `ITEM_RE` takes `I` (id and successor), `ITEM_KINDS["I"] = ("intent", "- ",
  "the direction doc")`; `direction_items()` reads `"GMI"`; `doc_items()`'s docstring names `I`;
  `direction_open()` routes open intents to a new `intents` list (`{id, title}`) instead of
  `goals`; `load_change()` and `_change_record()` gain `proposed` (`frontmatter_list(...) or []`).
  Reused, not re-derived: `doc_items()`'s struck forms and problems, `frontmatter_list()`,
  `dropped_changes()`, `change_dirs()`, `load_change()`, `TITLE_ID_RE`.
- `scripts/retro.py`: `_uncited()` skips intents; `NO_INTENTS` removed; new `_intent_follow()`
  beside `_milestone_follow()`; `_follow_through()` adds `intents` to its kinds and its result;
  `cmd_retro_commit()`'s direction kinds become `"GMI"`; the report's follow-through text loops
  over `("seeds", "milestones", "intents")` and drops "; intent titles aren't recorded."
- `templates/direction.md`: a `## Proposed intents` section after *Milestones*, and `- I1.` in
  the note's fenced example.
- `.sdlc/setup.json`: rewritten by `sdlc.py record` from this checkout after the template edit.
- `skills/retro/SKILL.md`: Step 0's `direction` bullet names intents and `next_ids.I`; Step 3's
  Intent disposition becomes an `I` line; Step 4 carries open `I` ids, strikes those
  follow-through scored `done` as `Done: <change>`, numbers new ones from `direction.next_ids.I`,
  writes the section even if a host template lacks it, shows titles with ids; Step 5's WAIT gains
  `, record these <P> intent titles`; Step 7 says `run /sdlc:intent I<n> to open it`.
- `skills/intent/SKILL.md`: an `I<n>` argument, read from `status --json`'s `direction.intents`,
  stop on an id not open there, `proposed: [I<n>]` shown in Step 3 and written in Step 5.
- `docs/REFERENCE.md` (*Retrospectives*, `follow_through`), `docs/RETRO-SCORECARD.md`
  (follow-through status), `docs/FEATURES.md` (a `proposed:` entry beside `origin:`).
- Tests: `tests/test_retro.py`, `tests/test_next_up.py`, `tests/test_sdlc.py`,
  `tests/test_skills.py` (new tests named in the spec; existing assertions updated).

## Work order

1. **Parsing (R1, R2).** Tests `test_direction_items_read_proposed_intents` and
   `test_proposed_intents_leave_goals_and_milestones_alone`, red; then `ITEM_RE`/`ITEM_KINDS`,
   `direction_items()`, `direction_open()`, `_uncited()`. Also `test_the_templates_example_parses_to_its_ids`
   stays green until slice 5 changes the example.
2. **The commit's refusal (R3).** `test_retro_commit_refuses_dropping_an_open_proposed_intent`,
   red; then `"GMI"` in `cmd_retro_commit()`.
3. **The link (R4).** `test_change_records_read_proposed`, red; then `proposed` on both records.
4. **Scoring (R5–R9).** `test_follow_through_scores_the_proposed_intents`,
   `test_a_matching_title_is_a_question_not_a_count`,
   `test_follow_through_counts_intents_in_its_share`,
   `test_an_older_retrospective_s_intents_are_unmeasured_once`, and the two existing assertions
   flipped, red; then `_intent_follow()`, `_follow_through()` and the report text.
5. **Template (R10).** Section and example; `test_the_templates_example_parses_to_its_ids` gains
   `I1`; `sdlc.py record`; `test_defaults.py`.
6. **Skills (R11, R12).** `test_retro_skill_records_intent_titles`,
   `test_intent_skill_writes_proposed`, red; then the skill text; `test_skills.py` whole.
7. **Docs (R13).** `test_reference_describes_every_follow_through_kind`, red; then REFERENCE.md,
   RETRO-SCORECARD.md, FEATURES.md.

## Tests

- R1: `tests/test_retro.py::test_direction_items_read_proposed_intents` (open, struck forms,
  `next_ids["I"]`, an `I` line in the product doc a problem).
- R2: `tests/test_next_up.py::test_proposed_intents_leave_goals_and_milestones_alone` (`goals`,
  `milestones`, `uncited`, `next_up` equal with and without `I` lines; `intents` listed; `status
  --json`'s `direction.intents`).
- R3: `tests/test_retro.py::test_retro_commit_refuses_dropping_an_open_proposed_intent`.
- R4: `tests/test_sdlc.py::test_change_records_read_proposed`.
- R5: `tests/test_retro.py::test_follow_through_scores_the_proposed_intents`.
- R5's order and D2: `tests/test_retro.py::test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop`
  (a built change outranks a drop and the doc's Dropped or missing line; an open change at
  `stage: dropped` reads dropped; a change naming the proposal is never a `same_title`).
- R6: `tests/test_retro.py::test_a_matching_title_is_a_question_not_a_count`.
- R9's counts: `tests/test_retro.py::test_the_report_counts_the_proposed_intents`.
- R7: `test_follow_through_scores_the_last_retrospective_s_seeds` (assertion flipped) and
  `test_follow_through_counts_intents_in_its_share`.
- R8: `tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once`.
- R9: `test_the_report_shows_the_value_figures_in_its_window` (new wording).
- R10: `tests/test_defaults.py`, `test_the_templates_example_parses_to_its_ids`, `sdlc.py drift`.
- R11: `tests/test_skills.py::test_retro_skill_records_intent_titles`.
- R12: `tests/test_skills.py::test_intent_skill_writes_proposed`; the R2 test for `status --json`.
- R13: `tests/test_retro.py::test_reference_describes_every_follow_through_kind`.

## As built

- `_intent_follow()` reads open changes with `load_change(p, home, {}, None)` (no project or
  product doc read: only `proposed`, `title` and `stage` are used). An open change at
  `stage: dropped`, not yet recorded by close, counts as a dropped change, beside
  `dropped_changes()`; the spec names only closed drops.
- Each intent row carries its `title`, beside `id` and `verdict`, so the skill and `same_title`
  can be read without the doc.
- The report lists the kinds as `seeds a of b, milestones c of d and intents e of f`.
- `sdlc.py record` also moved `.sdlc/setup.json`'s `version` from 1.13.0 to the running 1.14.1,
  as it always writes the running version.
- Two existing tests changed for the additive shapes: `next_ids` gains `I`
  (`test_statuses_reasons_successors_and_next_ids`,
  `test_a_doc_without_ids_or_no_doc_is_a_first_retrospective`) and `status --json`'s
  `direction` gains `intents` (`tests/test_autopilot.py::test_goals_come_from_the_real_status_json`).

## Rollback

`git revert` undoes all of it. What it doesn't: direction docs a host's retrospective wrote with
`- I<n>.` lines after this lands, and intents carrying `proposed:`. After a revert both read as
plain prose (an `I` line matches no `ITEM_RE`, `proposed:` is an unread frontmatter key), so
nothing breaks and nothing needs undoing; a host may delete the section by hand.
