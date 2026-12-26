---
id: 605
slug: tests-moved-past-and-phrase-greps
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 605 — Look again at ten tests their code moved past, and warn on a check that greps a phrase as one line · plan

> The builder's plan for the intent's Approach, written after reading the code.

## Files to change

- `scripts/sdlc.py`: `PHRASE_GREP_WARNING` beside `MERGE_BASE_WARNING`; `_greps_a_phrase()`,
  reading each line of a check's block with `shlex` (punctuation split) into pipelines and
  stages, with `_pipeline_greps_a_phrase()` and `_grep_phrase_files()`; `acceptance()` says both
  shapes in one warning per check, since `landing.warnings_by_check()` keeps one a check
  (`setdefault`), so `landing.py`, a sensitive path, is left alone.
- `docs/REFERENCE.md` (*Acceptance checks*), `plugins/factory/README.md` (the landing question)
  and `factory.check_warnings()`'s docstring: each restates which checks are warned.
- `tests/test_acceptance.py`: the warning's tests, beside the `merge-base` one's.
- `tests/test_factory_spike.py`: the nit, `_no_path()` over the whole row.
- The ten tests the retrospective named, and `tests/test_land.py`, which holds `in_process.py`'s
  lists to the code.

## Work order

1. The warning: tests red, `_greps_a_phrase()`, green, broken run, docs.
2. The nit.
3. The ten tests, one file at a time: each lead from reading the file against the code is
   checked against the code before anything changes; a test that can't fail as it should is made
   to, and seen red first where the fix is an assertion.

## Tests

- `test_a_phrase_grepped_line_by_line_in_a_doc_is_warned`: a phrase grepped in a `.md` file
  warns (named, `<`, piped from a reader, `git grep`, negated, `-e`); joined by `tr`, one word,
  a non-`.md` file, `echo`'s name and an unsplittable line don't.
- `test_a_check_with_both_shapes_gets_one_warning_naming_both`: one line carries both.
- `test_a_spike_row_holds_only_names_and_numbers`: no path anywhere in the row, `why` included.

## Rollback

Nothing outside git: `git revert` undoes it all.
