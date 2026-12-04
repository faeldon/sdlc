---
id: 257
slug: answer-round-reviews-delta
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 257 — answer round reviews delta · plan

> Written after reading `run_state.py`, `factory.py`'s `depth()`, `_rounds_at_depth()`,
> `_task_prompt()`, `cmd_agent()` and the records ledger, and the tests that pin them.

## Files to change

- `plugins/factory/scripts/factory.py`:
  - `ANSWER_DELTA_PATHS = 5` beside `GATE_FIXES`; `ANSWERED_RE`, `ANSWER_REPORT_RE` for the record.
  - `reworked()` moved here from `run_state.py` (now `factory.py` calls it too).
  - `answered_path()`, `read_answered()`, `answered_text()`, `record_answer()` (the writer,
    `_vouch()` first, reusing `_record_digest()`/`vouched()`).
  - `answer_round()` beside `depth()`: one round's reading, R3/R4's rules, reusing
    `risk_paths()`, `docs_review()`, `UI_REVIEWERS`.
  - `_rounds_at_depth()`: `run["answered"]`, each round's `complete` against its reading.
  - `_task_prompt()` `review` branch: the `answered` part in place of `reworked`/`raise-again`.
  - `cmd_agent()`: `decided` writes the record (`record_answer()`), reading the report before
    an append.
  - `PROMPT_PARTS["review"]["answered"]`, `RECORD_GLOBS` + `build/round-*.answered.md`,
    `cmd_verdicts` docstring names `answered`.
- `plugins/factory/scripts/run_state.py`: `loop_state()`'s two `review` branches take the
  round's reading's reviewers; `out["answered"]`; `reworked` called as `factory.reworked`;
  docstring no longer lists it.
- `plugins/factory/prompts/review.md`: `## answered` part.
- `plugins/factory/README.md`: the answered round in *Later rounds read the rework* and *Depth
  follows risk*, and the record in the folder map.
- Tests:
  - `tests/test_factory_loop.py`: narrowed list, each full-list return, R5, R6, R7, R8, R13.
  - `tests/test_factory_agent.py`: the record (R1, R2), the prompts and the refusal (R10).
  - `tests/test_factory_depth.py`: R9.
  - `tests/test_evidence_record.py`: R12.
  - `tests/test_modules.py`: `reworked` leaves `RUN_STATE_NAMES`.
  - `tests/test_prompts.py` + `tests/prompts/review-answered.txt`: the golden case for the part.

## Work order

1. **The record.** `answered_path`/`read_answered`/`answered_text`/`record_answer`, wired into
   `cmd_agent`'s `decided`, `RECORD_GLOBS`. Tests R1, R2, R12.
2. **The reading.** Move `reworked()`; `answer_round()`; `_rounds_at_depth()` and
   `loop_state()`'s `missing` and `answered`. Tests R3–R9.
3. **The prompt.** `PROMPT_PARTS`, `review.md`'s part, `_task_prompt()`. Tests R10, R11, golden.
4. **Docs.** README, `cmd_verdicts` docstring. Test R13.

## Tests

- R1, R2: `test_a_decided_round_records_its_answer`, `test_a_second_answer_adds_to_the_record`,
  `test_a_decided_append_to_other_work_records_nothing` (test_factory_agent.py).
- R3: `test_an_answer_round_reviews_with_the_narrowed_list`.
- R4: `test_an_answer_round_reviews_in_full_when` (parametrized: stale report, no snapshot,
  round before unsettled, kept changes, sensitive hit, past the size, empty list).
- R5: `test_a_rework_round_an_answer_adds_to_reviews_in_full`.
- R6: `test_a_restart_round_reviews_in_full`.
- R7: `test_a_narrowed_round_completes_on_its_own_list`, `test_a_rule_flipping_asks_the_rest`.
- R8: asserted in the R3/R4 tests and `test_answered_is_null_without_a_record`.
- R9: `test_an_answer_record_never_moves_the_runs_depth` (test_factory_depth.py).
- R10: `test_a_narrowed_review_is_told_the_answer`, `..._refuses_security`.
- R11: `test_every_prompt_part_is_rendered` + the golden case; `test_no_agent_but_the_builder_runs_checks`.
- R12: `test_an_answer_record_is_a_vouched_record` (test_evidence_record.py).
- R13: `test_the_readme_names_the_answer_round`.
- R14: the gate.

## Rollback

`git revert` undoes it all. Nothing is written outside the change folders but records-ledger
lines in the git common dir for `round-<N>.answered.md`, which nothing reads once reverted.
