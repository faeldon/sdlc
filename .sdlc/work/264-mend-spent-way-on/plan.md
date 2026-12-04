---
id: 264
slug: mend-spent-way-on
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 264 — A stop whose one mend is spent offers a way on that moves the run · plan

> Written by the builder after reading the code: what changes, in what order, what proves each
> requirement, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/run_state.py`: `loop_state()` keeps `owed` (the mendable problems by
  role before the mended roles are dropped), splits it into `left` / `spent` / done by
  `factory.mended()` and the new `factory.reasked()`, and picks `mend`, `reask`, `hand` per the
  spec's order; `out["reask"]` is always set (`[]` but on a `reask` stop).
- `plugins/factory/scripts/factory.py`:
  - `start --for build` at `stage: build`: `start_reask()` reads `loop_state()` and adds `reask`;
    `build_question()` and `build_preview()` name each role (`reask_roles()`).
  - `reasked(folder)` beside `mended()`; `mended()` is untouched (it already skips `… reask`).
  - `TASKS`, `LAND_TASKS`, `TASK_PURPOSE` (`rerun`), `LAND_TASK_STEP` (`land-reask` → `mend`),
    `TASK_PROMPTS` gain `reask` / `land-reask`; `PROMPT_PARTS` gains `reask` (`builder`).
  - `_task()` appends `check_line()` to a builder reask as to a builder mend; `_task_prompt()`
    sends `task == "reask"` to a new `_reask_prompt()`, reusing the `review`, `approve` and
    `arbitrate` branches with the stop's round, plus the matching `mend` part (`evidence_mend()`
    included); `_land_task()` gains `land-reask`, reusing `land-mend`'s branches with fresh
    sessions and its own check against `land_verdict()`'s `reask`.
  - `cmd_agent()`: R6's refusals (role needed, `autopilot_running()`, not named by `verdicts`,
    already reasked), never `--resume`, never appended to `runs/<agent>.sessions`,
    `_record_mend()`/`_unrecord_mend()` as a mend, `runs/mended` gets `<role> <round> reask`.
  - `WAYS`, `WAYS_WHY` gain `reask`, `hand` (the `mend` sentence no longer says "ship it by hand"
    straight after the mend); `STOPPED_RE` reads both; `cmd_verdicts`' docstring.
- `plugins/factory/prompts/reask.md` (new): the builder's reask part.
- `plugins/factory/scripts/landing.py`: `land_reasked()`; `land_verdict()` the same rule against
  the landing round's allowance (`next` `reask`, then a `stop` naming `/sdlc:ship NNN`);
  `TRAIN_STEPS` gains `reask`; `_run_plan()` gains a `reask` stop (R9). The train's landing loop
  already returns `done(verdict["next"], …)`, so it reports `reask` without ejecting.
- `scripts/factory_records.py`: `STOPPED_RE`'s copy.
- `scripts/sdlc.py`: `FACTORY_STOP_NEEDS` gains `reask`, `hand`; `mend_running()` and
  `needs_of()`'s mend-left-unanswered branch accept `reask`.
- `plugins/factory/skills/build/SKILL.md`: Step 0 names `start`'s `reask`; Step 3 runs each
  reask after the yes, before step 2; the stop section names `reask` and `hand`.
- `plugins/factory/skills/land/SKILL.md`: *Resuming*'s `reask` dialog. Built without a new rule:
  the skill's rules are pinned to the four commands it runs itself
  (`test_land_runs_the_train_unattended`), and its paid runs (`accept`, `cases`) run behind the
  harness's prompt, so `agent --task land-reask` is named inline and runs the same way.
- `plugins/factory/README.md`: the `stop` row and `runs/stopped.md`'s line name every way.
- `AGENTS.md`: the mend sentence gains the reask's allowance; autopilot's list gains "or reasks
  an agent".
- Tests: `tests/test_factory_agent.py` (`start`'s test included), `test_factory_decisions.py`,
  `test_factory_loop.py`, `test_land.py`, `test_train.py` and `train_driver.py` (the driver takes
  a `reask` as the person's choice to ask afresh), `test_sdlc.py`, `test_board.py`,
  `test_skills.py`, `test_factory_docs.py`.

## Work order

1. **The record and the rule (R1–R4, R7).** `reasked()`, `owed`/`left`/`spent` in `loop_state()`,
   `reask`/`hand` in `WAYS`, `WAYS_WHY`, `STOPPED_RE` (both copies). Tests: the parametrized
   `test_a_spent_mend_names_reask_not_rerun`, the mixed, spent-reask and other-cause tests, the
   counting test; the existing `rerun` assertions for spent mends become `reask`.
2. **The command (R5, R6).** `agent --task reask`: prompt file, `_reask_prompt()`, `cmd_agent()`'s
   refusals and record. Tests: the fresh-session test and the refusal test.
3. **The landing (R8, R9).** `land_reasked()`, `land_verdict()`, `land-reask` in `_land_task()`,
   `TRAIN_STEPS`, `_run_plan()`. Tests: `test_a_landing_round_reasks_once_then_stops`, the train's
   stop.
4. **What the person sees (R10–R12).** `FACTORY_STOP_NEEDS`, `mend_running()`, `start`'s `reask`
   in its question and preview. Tests: the needs table, the board card, `start`'s question.
5. **The skills and docs (R13–R15).** Build and land skills, README, AGENTS.md. Tests: the skills'
   naming test, the README test.

## Tests

- R1: `test_a_spent_mend_names_reask_not_rerun` (parametrized: builder evidence, behaviour
  evidence, reviewer verdicts, approver decisions, arbiter answers); the existing spent-mend
  assertions in `test_factory_agent.py`, `test_factory_decisions.py`, `test_factory_loop.py` say
  `reask`.
- R2: `test_a_mixed_stop_mends_first_then_reasks`.
- R3: `test_a_spent_reask_names_hand`.
- R4: `test_a_spent_mend_beside_another_cause_stays_rerun`; the existing way tests unchanged.
- R5: `test_a_reask_runs_a_fresh_session_and_writes_over_the_reply`.
- R6: `test_a_reask_is_refused_out_of_turn`.
- R7: `test_mend_and_reask_lines_are_counted_apart`.
- R8: `test_a_landing_round_reasks_once_then_stops` (`tests/test_land.py`).
- R9: `test_a_train_stops_at_a_reask_and_never_ejects_for_it` (`tests/test_train.py`).
- R10: `test_stop_text_writes_every_way` widened.
- R11: `tests/test_sdlc.py`'s needs table, and a board card test for `reask` and `hand`.
- R12: `test_start_names_a_reask_in_its_question`.
- R13, R14: `test_only_build_and_land_name_a_reask`.
- R15: `test_the_readme_names_every_way`.

## Rollback

`git revert` undoes all of it. A host run that recorded `<role> <round> reask` lines in
`runs/mended` before a revert keeps them; the old readers skip them (`mended()` wants digits,
`land_mended()` an exact `land-<n>`), so nothing needs removing. A `runs/stopped.md` holding
`STOPPED: reask` or `hand` would read as no way after a revert (the board falls back to "read
runs/stopped.md"); the next `verdicts --record` writes it over.
