---
id: 545
slug: seed-notes-at-filing
kind: plan
created: 2026-12-23
updated: 2026-12-23
---

# 545 — Seed notes written when an idea or bug is filed · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/run_records.py`: `FILED_NOTES`, `CHANGE_NOTES` (moved from `factory.py`) and the pure
  `joined_notes()`, beside `REPORTS` and `SEEDS`.
- `scripts/sdlc.py`: `config`'s `work.notes`; `inbox-commit --notes` and the retired entry's notes
  removed (`cmd_inbox_commit()`, `_inbox_commit()`); a new `take-notes`; `cmd_drop()` putting notes
  back; `_scaffold_left()` skipping fences. Reuses `_reports_dir()`, `main_root()`, `_one_change()`,
  `checkout_of()`, `intent_ideas()`, `frontmatter_list()`, `inbox_entries()`, `FENCE_RE`. The few
  helpers shared by these and close live together, above `cmd_inbox_commit()`.
- `scripts/closing.py`: one `_step_remove_notes()`, called beside `_step_tell_issues()`.
- `plugins/factory/scripts/factory.py`: `cmd_seed()` writes the folder's `notes.md` and gives
  `notes` (`_notes()`); `cmd_open_seed()` removes the group's filed notes; `CHANGE_NOTES` read
  through `run_records`.
- `skills/idea/SKILL.md`, `skills/bug/SKILL.md`, `skills/intent/SKILL.md`, `skills/intent/batch.md`,
  `skills/spec/SKILL.md`, `skills/drop/SKILL.md`, `plugins/factory/skills/build/seed.md`.
- `plugins/factory/skills/build/SKILL.md`, `plugins/factory/prompts/spec.md` and
  `plugins/factory/agents/spec-writer.md`: found while building. The first had the supervisor
  `Write` a change's notes, which would replace the ones `take-notes` had just moved there; the
  other two called every note a reading of a discussion, which a filed one may not be. All three
  now go by the source line.
- Docs: `docs/REFERENCE.md`, `docs/FEATURES.md`, `docs/PROCESS.md`, `AGENTS.md`,
  `plugins/factory/README.md`, and the docstrings of `closing.py` and `factory.py`'s functions.
- Tests: `tests/test_bugs.py` (`work.notes`, filing, retiring, `take-notes`, drop),
  `tests/test_register_lands.py` and `tests/test_pull_request.py` (close),
  `tests/test_factory_seed.py` (the seed path, the names), `tests/test_board.py` (no card),
  `tests/test_output_checks.py` (the nit), `tests/test_skills.py` (`PREVIEW_NAMES`), and
  `tests/test_prompts.py` with `tests/prompts/spec-notes.txt` (the spec prompt's words). Three
  existing pins gain a line: `tests/test_adoption.py` and `tests/test_config_resolution.py`
  (`work.notes`), and `tests/test_stage_lifecycle.py` (`take-notes` compares the stage itself).
- `.sdlc/work/545-seed-notes-at-filing/checks.md` (new): the sections the spec names.

## Work order

1. The nit, `_scaffold_left()` (R24): on its own, touches nothing else.
2. The paths and the join in `run_records.py`, `work.notes` (R1), and `inbox-commit --notes` with
   the retirement (R2 to R5).
3. `take-notes` (R6, R7), then `drop` putting them back (R8).
4. Close's removal, on both ways a change lands (R9).
5. The factory's seed path (R10 to R12), the board (R13), and the list of who may name them (R14).
6. The skills (R15 to R22), then the docs (R23), with `checks.md`.

Three choices the code settled:

- The join compares whole lines, so a short text is never dropped for sitting inside a longer
  line: the filed copy is removed after a join, so a false match would lose it.
- An `idea:` or `fixes:` value is made into a path only when it is a register id (`ENTRY_ID_RE`),
  never a title or anything else an intent's frontmatter holds.
- `open-seed` copies, removes the filed files, then removes the folder's copy last, so a rerun after
  any stop still finds what it has to finish.

## Tests

- R1 `test_config_names_the_filed_notes_folder`; R2 `test_inbox_commit_names_where_the_notes_go`;
  R3 `test_inbox_commit_without_notes_is_as_before`; R4
  `test_a_retirement_removes_the_seeds_notes`; R5 `test_filed_notes_never_dirty_the_checkout`.
- R6 `test_take_notes_moves_a_changes_filed_notes` and `test_notes_join_whole_texts_once`; R7
  `test_take_notes_refuses_and_is_never_preapproved`; R8 `test_a_drop_puts_the_notes_back`.
- R9 `test_close_removes_the_notes_of_what_it_retires` (a local close, a drop, a failure) and its
  pull request case in `tests/test_pull_request.py`.
- R10 `test_seed_starts_from_the_filed_notes`; R11
  `test_seed_keeps_the_notes_it_has_and_discard_keeps_the_filed_ones`; R12
  `test_open_seed_removes_the_filed_notes`, a two-id group included, and
  `test_open_seed_never_writes_the_notes_through_a_link`; R13 `test_filed_notes_are_no_seed_card`; R14
  `test_nothing_else_names_the_notes`, widened.
- R16 `test_every_wait_names_its_preview`; R20 also `test_every_command_a_skill_runs_has_a_rule`;
  R23 also `tests/test_feature_map.py`; R24 `test_a_fenced_prompt_line_is_no_gap`.
- R15, R17 to R23, and R16's question: the `checks.md` sections the spec names.

## Rollback

`git revert` covers the code, the skills and the docs. It leaves any `.sdlc/reports/notes/<id>.md`
already written: ignored, read by nothing once the code is gone, and removed with
`rm -r .sdlc/reports/notes` in the main checkout. Copy out any still wanted first, since history
has no copy. A change's `.sdlc/reports/notes.md` stays readable: 486 reads the same path.
