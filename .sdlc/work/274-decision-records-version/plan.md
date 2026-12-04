---
id: 274
slug: decision-records-version
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 274 — A decision approving an artifact records the version approved · plan

> Written after reading `factory.py`'s ledger (`read_ledger()`, `cmd_ask()`, `unbuilt_defaults()`),
> its prompt assembly (`_task()`, `_task_prompt()`, `PROMPT_PARTS`), `run_state.py`'s review step
> and `factory_records.py`'s ledger readers.

## Files to change

- `plugins/factory/scripts/factory.py`: `VERSION_RE`, `VERSION_LINE_RE` beside `DECIDED`/`BUILT_RE`;
  `answer_version()`; `read_ledger()` adds `version`; `cmd_ask()` compares the words before the
  version; `approved_versions()` and `version_mismatches()` beside `unbuilt_defaults()` (reusing
  `unfenced_lines()` and its `round-*.md` walk); `PROMPT_PARTS` gains three parts; `_task_prompt()`'s
  `decided` and `review` branches and `_task()` (every builder task outside `LAND_TASKS`) send them.
  Readers of a ledger dict use `.get("version")`, since a test's crafted ledger may lack the key.
- `plugins/factory/prompts/decided.md` (`## version`), `common.md` (`## versions`),
  `review.md` (`## versions`).
- `plugins/factory/agents/builder.md`, `agents/reviewer-code.md`, `skills/decide/SKILL.md`,
  `skills/build/SKILL.md`, `plugins/factory/README.md`: the R9 lines.
- `tests/test_factory_decisions.py`: R1, R2, R3, R6, R9 tests; `test_a_ledger_without_alternatives_
  reads_as_before`, which pins `read_ledger()`'s exact keys, gains `"version": None` (R1 adds the
  key to every line).
- `tests/test_prompts.py` (+ three recorded copies in `tests/prompts/`): R4, R5, R7 tests and the
  golden cases that render each new part (`test_every_prompt_part_is_rendered`, R8).
- `scripts/factory_records.py`: untouched (R2 checks it).

## Work order

1. **The form read (R1–R3).** `answer_version()`, `read_ledger()`'s `version`, `cmd_ask()`'s kept
   comparison. Tests: versioned line read for each kind of line; every reader unchanged; a kept
   default with a version still kept.
2. **The decided builder told (R4, R8 part).** `decided.md`'s `version`, `_task_prompt()`'s
   `decided` branch. Golden case + test.
3. **Every builder told the set (R5).** `approved_versions()`, `common.md`'s `versions`, in `_task()`
   for builder tasks outside the landing. Golden case + tests on each builder task, and a ledger
   with none unchanged (the existing golden copies).
4. **The comparison (R6).** `version_mismatches()`. Four-case test.
5. **One reviewer told (R7).** `review.md`'s `versions`; `_task_prompt()`'s review branch picks
   `code` or the first expected reviewer in `REVIEWERS` order. Golden case + test.
6. **The words (R9).** Five docs and the test that each holds its line.

## Tests

- R1: `test_a_decided_line_carries_the_version_approved`.
- R2: `test_a_versioned_line_reads_as_today_for_every_reader`.
- R3: `test_a_kept_default_with_a_version_is_still_kept`.
- R4: `test_a_decided_version_reaches_the_builders_prompt`.
- R5: `test_every_builder_prompt_names_the_approved_versions`,
  `test_a_ledger_with_no_version_sends_todays_prompt`.
- R6: `test_a_report_naming_another_version_is_a_mismatch`.
- R7: `test_a_version_mismatch_reaches_one_reviewer_as_a_change`.
- R8: `test_every_prompt_part_is_rendered` and `test_every_prompt_matches_its_recorded_copy` with the
  new golden cases.
- R9: `test_the_version_line_is_named_where_it_is_read`, plus `tests/test_skills.py`.

## Rollback

`git revert` undoes it all. A `decisions.md` line already written with ` @ <version>` stays valid
after a revert: every reader before this change reads it as plain answer text.
