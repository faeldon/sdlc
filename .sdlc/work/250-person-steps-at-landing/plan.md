---
id: 250
slug: person-steps-at-landing
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 250 — person steps at landing · plan

> The build's plan, written after reading the code: the files it changes, the order it builds
> them in, the test that proves each requirement, and what a revert would not undo.

## Files to change

- `plugins/factory/scripts/factory.py`: `PERSON_RE` beside `UNTESTABLE_RE`; `person_steps(folder)`
  beside `build_round()`, reusing `read_restarts()`, `read_upgrade()` and `build_round()`; the
  approve task in `_task()` appends the `person` prompt part; `PROMPT_PARTS["approve"]` gains
  `person`.
- `plugins/factory/scripts/run_state.py`: `loop_state()` sets `out["person"]`. `early_stop()` and
  the rework branch untouched.
- `plugins/factory/prompts/approve.md`: a `## person` part.
- `plugins/factory/scripts/landing.py`: `land_parts()` gains `person`; `SIGNAL_KINDS` gains
  `person` after `checks`; `land_signals()` adds it; `land_shown()` lists `Person's steps`;
  `land_question()` adds its clause.
- `plugins/factory/scripts/autopilot.py`: `land_batch()` holds a change with a `person` signal.
- Docs: `plugins/factory/agents/builder.md`, `plugins/factory/skills/build/SKILL.md`,
  `plugins/factory/skills/land/SKILL.md`, `plugins/factory/README.md`.
- Tests: `tests/test_factory_loop.py`, `tests/test_land.py`, `tests/test_autopilot.py`,
  `tests/test_prompts.py` with `tests/prompts/approve-person.txt` (new, recorded).

## Work order

1. The line and the loop: `PERSON_RE`, `person_steps()`, `loop_state()`'s `person` (R1–R5).
2. The approver's part: `approve.md`'s `## person`, `PROMPT_PARTS`, the approve task, the golden
   case (R6).
3. The landing: `land_parts()`, `SIGNAL_KINDS`/`land_signals()`, `land_shown()`,
   `land_question()` (R7–R10).
4. Autopilot's hold in `land_batch()` (R11).
5. The docs (R12).

## Tests

- R1 `test_an_empty_person_answer_is_no_step`; R2 `test_person_steps_read_the_run_s_builder_reports`;
  R3 `test_a_person_step_still_reworks`; R4 `test_verdicts_lists_person_steps`;
  R5 the existing `UNTESTABLE` tests unchanged and `test_an_untestable_line_still_stops_beside_a_person_step`;
  R12 `test_the_person_line_is_documented` — all in `tests/test_factory_loop.py`.
- R6 the `approve-person` golden case in `tests/test_prompts.py`.
- R7 `test_land_check_carries_person_steps`, R8 `test_a_person_step_keeps_the_batch_from_clearing`,
  R9 `test_the_landing_question_names_person_steps`, R10
  `test_a_person_step_is_never_an_acceptance_check` — `tests/test_land.py`.
- R8 `test_every_signal_has_a_kind` reaches `person`; R11
  `test_autopilot_holds_a_change_with_a_person_step` — `tests/test_autopilot.py`.

## Rollback

`git revert` undoes all of it: the change writes no data, publishes nothing, and adds no state
file. A change landed meanwhile with a `- PERSON:` line in its reports keeps the line as text no
reader acts on.
