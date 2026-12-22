---
id: 531
slug: instruct-skill
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 531 — An instruct skill records the person's queue instructions behind one question · plan

> Written by the factory's builder after reading the code, from the approved spec.

## Files to change

- `plugins/factory/skills/instruct/SKILL.md` (new): the skill. Its shape follows `decide` (Step 0's
  `config` call, one dialog an item) and `/sdlc:idea` (four question forms under one WAIT).
- `plugins/factory/skills/build/words.md`: *Words about the queue* becomes a pointer to the skill,
  followed in place, and the `--list` block. The two other sections stay.
- `scripts/board.html`: the heading in `instructionsBand()`, the region's `aria-label`, two comments.
- `scripts/retro.py`: `SKILL_RUNS` gains `sdlc-factory:instruct`, `outside`.
- `plugins/factory/scripts/factory.py`: the comments over `INSTRUCTION_FILE` and the two files after
  it. No code.
- `docs/FEATURES.md`, `docs/PROCESS.md`: the skill's entry, its node and its `WAIT:` node.
- `docs/REFERENCE.md`, `plugins/factory/README.md`, `plugins/factory/prompts/orienting.md`,
  `AGENTS.md`: the skill named, the panel's new title.
- `tests/test_skills.py`: the four tables, and the new skill's own tests.
- `tests/test_supervisor.py`: one new test, appended; no existing test is edited (R15).
- `tests/test_board.py`: the two board tests' titles.
- `.sdlc/work/531-instruct-skill/checks.md` (new): R14's section.

Build's `SKILL.md` isn't edited: its lines that name `words.md` stay true, and it is 24 bytes under
its budget (R11).

**Reused as they are:** `cmd_instruct()`, `cmd_instruct_set()`, `cmd_instruct_close()`,
`_instruction_from()`; in the tests `_block_commands`, `_bash_rules`, `_wait_section`, `_steps`,
`_skill_text`, `GATE_QUESTION_RE`.

**Found while reading, and settled in the skill's prose:**

- `Write` refuses to replace a file the session hasn't read, so Step 3 says to `Read` a leftover
  file first; one already empty is left as it is.
- `instruct --set` skips an empty check or name file, so a check or a name can be replaced and never
  cleared, and the words and the ids can't be changed at all. The skill says so and offers a close
  and a new line, each with its own question.
- The files belong in the main checkout, and the session may be in a worktree: the skill says where
  that is.

**Patch round 1, on the person's answers:**

- D1: the skill's hold bullet says the build question offers a hold only when the change already
  waits on another and no builder has started, and otherwise to record the line and say it stops
  nothing. This departs from the spec's Design (*A hold or a direction*), whose sentence stays as
  approved. The factory README says the same.
- D2: a re-rank says which open line already holds the new rank, as a new line does.

## Work order

1. **The skill.** Tables and new tests red, then `SKILL.md`, `SKILL_RUNS`, and the two maps' entries,
   which the table tests need. The empty-files test in `tests/test_supervisor.py` pins behaviour the
   script already has, so it is green when written and proved by breaking the code.
2. **One place for the rules.** R10's test red, then `words.md`.
3. **The board.** The two tests red, then the strings.
4. **The prose.** `checks.md` red, then the docs, the prompt, `AGENTS.md` and the comments.

## Tests

In `tests/test_skills.py` unless said:

- R1: `GATED`, `READS_CONFIG`, `PREVIEW_NAMES`, `test_skills_were_found`, and every parametrized test.
- R2: `test_instruct_can_run_only_config_and_instruct`.
- R3: `test_instruct_writes_nothing_before_its_wait`.
- R4: `PREVIEW_NAMES`, `test_instruct_previews_every_part_of_the_line`.
- R5: `test_instruct_asks_four_questions_and_no_other`.
- R6: `test_instruct_writes_every_file_the_command_reads`, and in `tests/test_supervisor.py`
  `test_an_empty_file_sets_nothing_and_refuses_nothing`.
- R7: `test_instruct_runs_each_form_and_puts_no_words_on_a_command_line`.
- R8: `test_instruct_with_no_words_lists_and_stops`.
- R9: `test_instruct_names_the_step_that_acts`, which also pins D1.
- D2: `test_instruct_says_which_line_holds_a_rank`.
- R10: `test_only_the_instruct_skill_says_how_an_instruction_is_recorded`.
- R11: `test_the_factory_build_and_land_skills_stay_under_their_budgets`, as it is.
- R12: `tests/test_board.py`, `test_the_focus_panel_shows_a_row_a_line` and
  `test_the_bands_keep_their_place`.
- R13: `tests/test_feature_map.py` and `tests/test_surface.py`, as they are.
- R14: `checks.md`, *The docs name the skill and the panel*.
- R15: `tests/test_supervisor.py` and `tests/test_status.py`, no existing test edited.

## Rollback

`git revert` covers all of it: prose, one table entry, three strings on a page. Lines the skill
recorded stay in the ledger in the git common dir and read the same without the skill, since its
format doesn't change; `factory.py instruct --close S<n>` ends one. A `.sdlc/reports/instruction*.md`
left by a stopped run is ignored by git and can be deleted by hand.
