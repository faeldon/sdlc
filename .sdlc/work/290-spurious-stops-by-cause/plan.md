---
id: 290
slug: spurious-stops-by-cause
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 290 — The factory's spurious stops are counted by cause, and the commonest, the behaviour brief's `cat`, goes · plan

> Written after reading `cmd_agent()`, `evidence_problems()`, `run_state.loop_state()`,
> `landing.land_verdict()`, `factory_records.autonomy_counts()` and `retro._autonomy()`.

## Files to change

- `plugins/factory/scripts/factory.py`: `MEND_CAUSES` and `MEND_CAUSE_NAMES` beside `MENDED`;
  the evidence wordings as named constants (`EVIDENCE_NO_SECTION`, `EVIDENCE_CITES_NOTHING`,
  `EVIDENCE_NO_RECORD`, `CITED_NEVER_RAN`, `CITED_NO_EXIT`, `CITED_PART_RUN`, `CITED_RED_RUN`),
  formatted into `evidence_problems()`'s and `_flipped()`'s messages with the same text as today;
  `MEND_MARKERS` (marker → cause, in R3's order) and the pure `mend_causes(role, problems)`;
  `mend_problems()`, the verdict state's problems a mend or reask answers (`state["problems"]` for
  the build loop, `landing.land_verdict()` for a landing), filtered by the target's path as
  `evidence_mend()` filters; in `cmd_agent()`, the causes worked out before the session and the
  `runs/mend-causes` line written just before the `runs/mended` line.
- `scripts/factory_records.py`: copies of `MEND_CAUSES` and `MEND_CAUSE_NAMES`;
  `autonomy_counts()` gains `causes` and `roles`.
- `scripts/retro.py`: `_autonomy()` sums them into `spurious_stops["by_cause"]` and
  `["by_role"]`, ordered (`_stop_order()`); `_autonomy_text()` adds the clause.
- `plugins/factory/agents/reviewer-behaviour.md`: the gate record named in prose only.
- `docs/REFERENCE.md`, `docs/RETRO-SCORECARD.md`: `runs/mend-causes`, `by_cause`, `by_role`.
- Tests: `tests/test_factory_agent.py` (R1, R3, R4, R10), `tests/test_land.py` (R1's landing
  half, R2's existing assertion), `tests/test_retro.py` (R5, R6, R7, R11),
  `tests/test_modules.py` (R8), `tests/test_factory_depth.py` (R9).

Reused, not re-derived: `evidence_mend()`'s prefix rule, `RENAMED`, `land_round()`,
`landing.land_verdict()`, `test_every_shared_name_is_the_factorys` (the generic pin, R8).

## Work order

1. **The classifier** (R3, R4): constants, `mend_causes()`, its parametrised test built through
   the real constructors.
2. **The writer** (R1, R2, R10): `mend_problems()` and the write in `cmd_agent()`; build mend and
   reask in `test_factory_agent.py`, the landing mend and reask in `test_land.py` (its `_landing`
   fixture lives there); `test_mend_causes_decide_nothing`.
3. **The reader** (R5, R8): `factory_records` copies and `autonomy_counts()`; `RECORD_NAMES`.
4. **The retrospective** (R6, R7): `_autonomy()` and `_autonomy_text()`.
5. **The brief** (R9), then **the docs** (R11).

## Tests

- R1: `test_a_mend_records_its_cause_beside_its_line` (build mend, reask, failed session) in
  `test_factory_agent.py`; `test_a_landing_mend_records_its_cause_beside_its_line` in
  `test_land.py` (landing mend and landing reask), since the landing fixture needs `uv` and lives
  there.
- R2: `test_a_landing_mend_writes_into_its_landing_round` unchanged; R1's tests assert
  `runs/mended` holds no cause token.
- R3, R4: `test_each_mend_cause_comes_from_its_own_stop` (parametrised, `read-cited` the `cat` of
  the gate record) and `test_an_unknown_problem_is_other`.
- R5: `test_autonomy_counts_read_each_mend_cause`. R6: the updated whole-dict assertion and
  `test_retro_autonomy_names_stops_by_cause`. R7: `test_autonomy_text_names_stops_by_cause`.
- R8: `RECORD_NAMES` and `test_every_shared_name_is_the_factorys`.
- R9: `test_no_agent_prompt_lets_a_read_leave_its_exit_off`, reversed.
- R10: `test_mend_causes_decide_nothing`. R11: `test_the_reference_names_stops_by_cause`.

## Rollback

`git revert` undoes it all. A run in flight leaves `runs/mend-causes` in its change folder; the
reverted code never reads it, and close removes it with the folder. Nothing outside the repo.
