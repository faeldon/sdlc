---
id: 273
slug: direction-reaches-running-build
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 273 — A person's direction reaches a running build, and an answered decision is never raised again · plan

> Written by the builder after reading `factory.py`'s ledger (`read_ledger()`, `cmd_decisions()`),
> its answered records (`record_answer()`), its prompt building (`_task()`, `_task_prompt()`,
> `cmd_agent()`), `run_state.loop_state()`, autopilot's `build_step()` and the board's `AT`.

## Files to change

- `plugins/factory/scripts/factory.py`:
  - `DIRECTION_RE`, `read_directions()` (R1), beside `REVISION_RE`.
  - `DIRECTED_RE`, `directed_path()`, `read_directed()`, `directed_ids()` (ids a vouched record
    of rounds `lo..hi` names), `record_directed()` (merge, `_vouch()`, write), beside
    `record_answer()` (R3). `RECORD_GLOBS` gains `build/round-*.directed.md`.
  - `reraise_of()` (R5), used by `cmd_decisions()` (a `reraised` list) and `run_state` (R6).
  - `direction_text()`: the `common.direction` part and each `decided.again` part, for
    `state["directions"]` and `state["again"]`, appended by `_task()` to every builder prompt
    before `check_line()` (R2, R6).
  - `direct` in `TASKS`, `TASK_ROLE`, `TASK_STEP`, `RESUMES`, `ROUND_PURPOSE`, `STEPS`,
    `TASK_PROMPTS` (`("decided",)`); `_task_prompt()`'s `direct` branch: target as `decided`'s.
  - `cmd_agent()`: after the reply is filed, `record_directed()` for the ids the prompt carried
    (`out["directed"]`); cost `where` for `direct` as `decided`'s.
  - `review`, `arbitrate` and `approve` prompts gain their `directed` part (R8).
- `plugins/factory/scripts/run_state.py`: `loop_state()` reads `directions`, `again` and
  `directing`, and names `direct` (R4, R6); docstring names the directed records (R13).
- `plugins/factory/prompts/common.md` (`direction`), `decided.md` (`main` + R7 line, `again`),
  `review.md`, `arbitrate.md`, `approve.md` (`directed`).
- `plugins/factory/agents/builder.md`: a direction under *Decisions that aren't yours* (R9).
- `plugins/factory/skills/build/SKILL.md`: *Words for a running change*, the `direct` bullet and
  its command (R10). The existing `factory.py agent *` rule already covers `--task direct`, so
  `allowed-tools` gains no line; a second, narrower rule would duplicate it.
- `scripts/board.py`: `AT["direct"] = 4`, labelled `directed` (R12).
- `plugins/factory/README.md`: `(person, direction)`, the `direct` row, the directed record (R13).
- `AGENTS.md`: the factory paragraph names the vouched answered and directed records (R13).
- Tests: `tests/test_factory_decisions.py`, `tests/test_factory_agent.py`,
  `tests/test_factory_loop.py`, `tests/test_factory_docs.py`, `tests/test_autopilot.py`,
  `tests/test_board.py`.
- `.sdlc/work/273-direction-reaches-running-build/checks.md` (new): R13's check.

## Work order

1. **The ledger (R1, R5).** `read_directions()`, `reraise_of()`, `cmd_decisions()`'s `reraised`.
   Tests in `test_factory_decisions.py`.
2. **Delivery (R2, R3, R7).** Prompt parts, `direction_text()`, `_task()`'s append, the directed
   record in `cmd_agent()`, `loop_state`'s `directions` from the session's first round (the
   restart's, else 1: an upgrade resumes the session). Tests in `test_factory_agent.py`.
3. **The step (R4, R6).** `direct` everywhere a task is named; `loop_state` names it while the
   newest build is unreviewed (before `parked`, `gate` and a review not yet started, never before
   `fix`, whose prompt carries the words itself) and before `approve`. The `again` parts. Tests in
   `test_factory_loop.py`, `test_factory_agent.py`.
4. **The readers (R8).** `directed` parts for `review`, `arbitrate`, `approve`.
5. **The edges (R11, R12).** Autopilot's hold (a test only), the board's `AT`.
6. **The words (R9, R10, R13).** `builder.md`, the build skill, README, AGENTS.md, docstring,
   `checks.md`.

## Tests

- R1: `test_a_direction_line_is_read_and_never_a_ledger_entry`.
- R2: `test_a_direction_written_mid_run_is_in_the_next_builder_prompt`,
  `test_a_restarts_fresh_builder_is_told_every_direction`.
- R3: `test_a_delivered_direction_is_recorded_and_vouched`,
  `test_an_unvouched_directed_record_delivers_nothing`.
- R4: `test_verdicts_names_direct_for_an_undelivered_direction`; `test_every_step_has_a_row`.
- R5: `test_an_answered_decision_raised_again_is_not_filed`,
  `test_a_reraise_matches_only_its_own_raiser`.
- R6: `test_a_blocking_reraise_resumes_the_builder_with_the_answer`.
- R7: `test_the_decided_prompt_says_every_answer_stands`.
- R8: `test_reviewers_arbiter_and_approver_are_told_the_directions`.
- R9: `test_the_direction_part_says_a_departure_is_a_blocking_decision`;
  `test_move_is_named_only_on_a_move_answer` as it stands.
- R10: `test_the_build_skill_writes_directions_as_the_persons_line`; `tests/test_skills.py`.
- R11: `test_autopilot_holds_a_change_at_direct`.
- R12: `test_a_direct_step_sits_at_rework`.
- R13: `checks.md`, *The docs name the direction step*.

## Rollback

`git revert` undoes it all. Not undone: the `build/round-<N>.directed.md` lines appended to the
records ledger in the git common dir (harmless: no reader looks for them once the glob is gone),
and `R<n> (person, direction)` lines already written to a change's `decisions.md`, which the
reverted factory ignores (no regex reads them), so a person would re-give such words through
`decide` or a restart.
