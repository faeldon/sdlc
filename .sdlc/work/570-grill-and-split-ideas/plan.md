---
id: 570
slug: grill-and-split-ideas
kind: plan
created: 2026-12-25
updated: 2026-12-25
---

# 570 — Grill an unclear idea before filing it, and split one into several seeds · plan

> Written by the builder after reading `skills/idea/SKILL.md`, `skills/bug/SKILL.md` (the model
> for several entries behind one yes), `tests/test_skills.py`, `tests/test_bugs.py`,
> `tests/test_evals.py`, `evals/idea/` and the four docs R13 names.

## Files to change

- `skills/idea/SKILL.md`: the offer in Step 1 (R1, R2); the grilling's row and its three kinds of
  line in Step 3's notes (R7); the split drafted in Step 3 from one `next-entry --count <n>` (R8);
  Step 4's two questions for several, and the preview clause (R9); Step 5's one file and a
  `--notes` per entry (R10); `Agent(Explore)` in `allowed-tools` and the description (R5, R12).
- `skills/idea/grill.md` (new): the rounds, the Explore lookups, the stop rules (R3, R4, R6, R14).
- `NOTICE`: one line crediting the grilling's method, with no text used (R14).
- `evals/idea-grill/` (new): `case.yaml`, `prompt.md`, `scaffold.sh` and the seven graders, copied
  in shape from `evals/idea/` (R11).
- `tests/test_skills.py`: `test_idea_grants_explore_alone` (R5),
  `test_the_grilling_writes_nothing_and_asks_no_dialog` (R6),
  `test_idea_files_a_split_behind_one_question` (R8, R9).
- `tests/test_bugs.py`: `test_a_split_s_after_line_names_a_sibling_filed_with_it` (R10).
- `tests/test_evals.py`: `STOP_CASES` gains `"idea-grill": ["inbox-commit"]` (R11).
- `docs/FEATURES.md`, `docs/PROCESS.md`, `README.md`, `docs/REFERENCE.md`: what idea now does
  (R13).
- `docs/CONTRIBUTING.md`: its layout table said a skill's branch file is read only when the script
  says so; `grill.md` is read on the person's yes, so the row names both (found by the docs search
  before the report, not in the spec).
- `.sdlc/work/570-grill-and-split-ideas/checks.md` (new): the prose requirements' acceptance
  checks (R1–R4, R7, R8, R12–R14).

Reused, not re-derived: `next-entry --count` (`cli_next_entry()`), `inbox-commit --from --notes`
(`_inbox_commit()`, `notes_paths()`), `next_up()`'s `_seed_state()` for an `After:` id, and
`/sdlc:bug`'s from-a-report wording for the questions.

## Work order

1. **The split, mechanism first.** `test_a_split_s_after_line_names_a_sibling_filed_with_it`
   (R10): no code changes in `sdlc.py`, so it is a pin, proved by breaking `_seed_state()`'s
   `waiting` branch. Then Step 5's prose.
2. **The split's question.** `test_idea_files_a_split_behind_one_question` red, then Step 3's split
   and Step 4's two questions and preview clause (R8, R9).
3. **The grant.** `test_idea_grants_explore_alone` red, then `Agent(Explore)` (R5).
4. **The grilling.** `test_the_grilling_writes_nothing_and_asks_no_dialog` red (no file), then
   `grill.md`, Step 1's offer and Step 3's notes row (R1–R4, R6, R7), and `NOTICE` (R14).
5. **The case.** `STOP_CASES` red, then `evals/idea-grill/` (R11).
6. **The description and the docs** (R12, R13), then `checks.md` for every prose requirement.

## Tests

- R1: `test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate[sdlc:idea]`, and `checks.md`.
- R2, R3, R4, R7, R8 (prose), R12, R13, R14: `checks.md` sections, one each.
- R5: `test_idea_grants_explore_alone`.
- R6: `test_the_grilling_writes_nothing_and_asks_no_dialog`.
- R8 (`next-entry --count <n>`), R9: `test_idea_files_a_split_behind_one_question`, with the
  existing gated tests for `sdlc:idea`.
- R10: `test_a_split_s_after_line_names_a_sibling_filed_with_it`, and the existing
  `test_inbox_commit_names_where_the_notes_go`.
- R11: `test_a_stop_case_keeps_every_never_write_grader[idea-grill]`,
  `test_a_judgment_grader_reads_the_whole_reply[idea-grill]`,
  `test_the_cases_are_read_with_their_tags`. Running the case is the person's (Verification).

## Rollback

`git revert` undoes all of it: skill prose, a side file, a case, tests and docs. Nothing is
written outside the repo, and no notes or register entries are made by the build.
