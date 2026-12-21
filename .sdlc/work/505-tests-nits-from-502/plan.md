# Plan

> How 505 is built: the files it changes, the order, the tests and what a revert wouldn't undo.

## Files to change

- `tests/train_driver.py`: the default reask branch calls `_recorded(reply)`, as the review and
  mend branches do; `DRIVER_STEPS` is removed (only `tests/test_train.py` imports it).
- `tests/test_train.py`: a test that drives a landing `reask` with no `mend`, by recording the
  role's landing mend in `runs/mended` from the `review` stand-in, so the round goes straight to
  `reask`; the step check reads `drive_train`'s `nxt == "<step>"` and `nxt in (…)` branches from
  `inspect.getsource()` in place of `DRIVER_STEPS`.
- `tests/test_factory_seed.py`: `test_start_routes_a_seed_to_its_form` also stubs `cmd_start` and
  checks a change number reaches it, with its purpose and model, and never the seed form.
- `tests/test_factory_depth.py`: the "unlisted" half. Breaking either side of the rule (the
  question's `if sensitive:` and the preview's `sensitive and`) already turns it red, since the
  defaults' `[light] rounds` (2) are below `rounds` (3). It stays, with an assertion that pins that
  premise (`factory._docs_round_can(out)`), so a change of defaults can't make it vacuous.
- `tests/test_indicators.py`: unit tests of `repeat_runs`, `rework_chains`, `bullet_leads` and
  `prompt_keys`, each at its bound.

Reused: `_recorded()` (`tests/factory_helpers.py`), `_three()`, `_begin()`, `verdict()`,
`factory._docs_round_can()`.

## Work order

1. The reask branch: test first (red: the behaviour reply is unvouched and 002 is ejected), then
   `_recorded(reply)`.
2. The step check from the driver's source; drop `DRIVER_STEPS`.
3. The seed routing's change-number side.
4. The "unlisted" premise.
5. The four indicator tests.

## Tests

- Reask: `test_a_landing_reask_with_no_mend_writes_a_vouched_reply`.
- Steps: `test_the_train_driver_takes_every_step_a_reading_names`.
- Routing: `test_start_routes_a_seed_to_its_form`.
- Unlisted: `test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full`.
- Indicators: `test_repeat_runs_*`, `test_rework_chains_*`, `test_bullet_leads_*`,
  `test_prompt_keys_*`.

## Rollback

Tests only: `git revert` undoes all of it.
