# Plan

> How 483 is built: the files, the slices in order, the tests and what they prove, and what a
> revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`: lift `before_build_raises()`'s two options into a module
  constant, `BEFORE_BUILD_OPTIONS` (option, notes), and their words into `BEFORE_BUILD_ANSWERS`
  (`("done", "not needed")`), derived from it, so the options are written once. In
  `unbuilt_answers()`, skip a blocking line whose text starts with `BEFORE_BUILD_TEXT` and whose
  answer, version already dropped by `answer_version()`, is one of `BEFORE_BUILD_ANSWERS`
  (trimmed, any case: the decide skill may tick `Done`).
- `scripts/factory_records.py`: copies of `BEFORE_BUILD_TEXT` and `BEFORE_BUILD_ANSWERS` under
  the factory's names (so `test_every_shared_name_is_the_factorys` pins them), and the same skip
  in `unbuilt()`, after its `words` has its version dropped.
- `plugins/factory/README.md`: one sentence in *A step only a person can take* saying such a line
  answered `done` or `not needed` is never an answer the build doesn't follow.

Reused: `answer_version()`, `read_ledger()` (factory), `VERSION_RE` (core), both as they are.

## Work order

1. One slice: the rule in both copies, test first. A fixture in `tests/test_factory_decisions.py`
   with four decided builder-raised blocking lines and no BUILT line: a slow-gate step answered
   `done`, one `not needed @ v1`, one in the person's own words, and a plain blocking line
   answered `done`. Red on today's code (all four unbuilt), green after.
2. README sentence.

## Tests

- `test_a_slow_gate_step_answered_done_is_never_unbuilt` (tests/test_factory_decisions.py):
  `unbuilt_answers()` names only the own-words step and the plain line (`changed`); `ask
  --answered` on the two settled steps alone says `ship`, with no `unbuilt`.
- `test_core_reads_a_slow_gate_step_as_the_factory_does` (tests/test_modules.py): core's
  `unbuilt()` equals `unbuilt_answers()` on the fixture, ledger or none; and the two new names
  are in the shared set the pin compares.
- A `- BUILT:` line clears the own-words step: asserted in the same factory test.

## Rollback

Nothing outside the code: no record, key or data is written. `git revert` undoes it.
