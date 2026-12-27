---
id: 596
slug: marshal-plans-the-train
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 596 — A marshal agent plans the landing train and rules on its patch rounds · plan

> Written after reading `train.py`'s reading, its loop and `cmd_resolve()`, `factory.py`'s
> `cmd_agent()` and `_land_task()`, `patch_round.py`'s train rounds, `landing.py`'s question, and
> the train tests' driver (`tests/train_driver.py`), which stands in for every agent by files.

## Files to change

- `scripts/run_records.py`: `MARSHAL_REPLY` (`runs/marshal-<k>.md`) and `MARSHAL_CHECKED`
  (`runs/marshal-<k>.checked.md`), `marshal_path(k, checked)`, and `read_ruling()` (R11's reader:
  the last `RULING:` line outside a fence, its `WHY:` and `EVIDENCE:` lines, in the shapes agents
  write).
- `plugins/factory/scripts/train.py`: the marshal's state at `--begin` (`depends_on`, `marshal`,
  `failures`); in `_train_reading()`, settling a call's reply at the top (`_settle_call()`), the
  halt and the put-back it leaves, the plan's call, the failure rows (`_record_failure()`) at the
  gate's eject, the landing round's stop and the conflict, and the calls (a)–(d); `marshal_check()`
  (R7, R11, R24); `marshal_prompt()` for the agent; `TRAIN_STEPS`, `RUN_STEPS`, `RUN_EJECTS`; the
  loop going on past a failed marshal and its exit JSON's `marshal`; `cmd_resolve()` letting the
  marshal's records through a resolution's fence; `last_patch` in `_round_step()`; `_patch_halt()`
  reading a red from the change whose folder holds it; R22's docstring. Each live change's own
  paths and size (`_own_from()`, `_own_paths()`) are read from the commit it stacked on once
  stacked, and from its merge base before, leaving out the counter (`.sdlc/last-id`): from the
  merge base alone, a stacked change would count every change below it as its own, and R24's
  "a path that change edits and no other live change edits" would never hold above the first.
- `plugins/factory/scripts/factory.py`: `marshal` in `ROLES`, `FIXED_MODELS`, `TASKS`,
  `TASK_ROLE`, `TASK_PURPOSE`, `LAND_TASKS`, `TASK_PROMPTS`, `PROMPT_PARTS`, `RECORD_GLOBS`,
  `RESOLVE_RECORDS` and the `--role` choices; `holds()`; `_land_task()`'s `marshal` branch, before
  the landing round's check; `cmd_agent()` refusing any other role and vouching the reply before it
  writes it.
- `plugins/factory/scripts/patch_round.py`: a train round's `gate` prompt part names a red record
  held in another change's checkout (an accepted `FAULT` below the tip) by that checkout's path,
  found through the train's state.
- `plugins/factory/scripts/landing.py`: `MARSHAL_SAID` and `MARSHAL_SHORT`, for two or more.
- `scripts/retro.py`: `EJECT_CAUSES` gains `marshal`; `docs/REFERENCE.md`'s list of the causes
  too.
- `plugins/factory/agents/marshal.md` (new), `plugins/factory/prompts/marshal.md` (new).
- Docs: `plugins/factory/README.md` (agents table, models, landing, *Mechanism*, the records
  tree), `plugins/factory/skills/land/SKILL.md` (Step 3, Step 4; trimmed to stay in budget),
  `plugins/factory/skills/land/resume.md` (which also takes the put-back's sentence on patch
  rounds from Step 3, to keep `SKILL.md` within its budget).
- Tests: `tests/train_driver.py` (a `marshal` step and callback, `file_ruling()`, and the fake
  `claude`'s `exit`), `tests/test_train.py`,
  `tests/test_patch_round.py`, `tests/test_land.py`, `tests/test_retro.py`,
  `tests/test_metrics.py`, `tests/test_skills.py` (`AGENT_TOOLS`), and any existing test whose
  exact steps or question text a batch of two now changes.
- `.sdlc/work/596-marshal-plans-the-train/checks.md` (new): `marshal-goal`, `marshal-docs`,
  `round-diffs-cite-d1`.

Reused, not re-derived: `parking.ready()`'s `depends_on`, `names_change()`, `member_state()`,
`train_live()`, `_tip_red()`, `_red_said()`, `read_gate_file()`, `vouched()`, `_vouch()`,
`_changed_paths()`, `risk_paths()` with `_sensitive()` (as `patch_review_due()` matches),
`open_instructions()`, `patch_round.train_rounds()` / `patch_state()` / `patch_unamended()`, the
existing `train --eject` and its `_put_back()`, `_record_ejection()`.

## Work order

1. **The role.** `agents/marshal.md`, `marshal` in `ROLES` and `FIXED_MODELS`, `AGENT_TOOLS`;
   tests R1 (model, tools). Checks `marshal-goal`.
2. **The ruling's reader.** `run_records.read_ruling()`, tested on the shapes (R11).
3. **The state and the plan.** `--begin` writes `depends_on`, `marshal`, `failures`; the reading
   names `marshal` (`why: plan`) with two or more live; the next reading settles it:
   `marshal_check()` for `ORDER` (R7), the checked record (R14), `ORDER` re-ordering the live
   slots. The driver gains the `marshal` step (default reply `RULING: CONTINUE`). Tests R5, R6, R7,
   R19, then the existing two-change tests brought in line.
4. **The agent task.** `TASKS`… `_land_task()`'s branch through `train.marshal_prompt()`, the
   prompt file, vouched reply, refusals (R3, R4).
5. **Rulings.** `CONTINUE`, `PUT BACK` (fault cause `marshal`, ejected by the loop, R15's record
   and Needs you), `STOP`, `ORDER` at a later call; no reply; unvouched (R10, R12, R13).
6. **Failures and calls.** `_record_failure()` at the three places, `last_patch`, (a), (b), (c)
   (R8, R9).
7. **The red tip.** (d): the `fault` call before a bisect, `FAULT`'s evidence check, the accepted
   fault's eject or patch round, the same-evidence red bisecting (R24).
8. **The loop.** `RUN_STEPS`, `RUN_EJECTS`, a failed marshal reading again, the exit JSON, a
   cancel during the marshal (R18); autopilot's train (R20).
9. **The question, retro, metrics** (R15, R16, R17).
10. **Docs and nits** (R21, R22, R23), then the lists the docs restate.

## Tests

- R1 `test_the_marshal_runs_on_opus_unless_models_says`; `test_agents_have_their_tools_and_nothing_more`.
- R2 `checks.md` `marshal-goal`.
- R3 `test_the_marshal_runs_fresh_and_files_a_vouched_reply`,
  `test_the_marshal_task_is_refused_unless_the_train_named_it`.
- R4 `test_the_marshal_prompt_carries_the_trains_records`.
- R5 `test_a_train_of_one_never_calls_the_marshal`.
- R6 `test_the_marshals_plan_sets_the_stack_order`.
- R7 `test_a_plan_that_breaks_a_dependency_is_refused`, `test_a_plan_that_adds_or_drops_a_change_is_refused`,
  `test_a_plan_past_the_batch_limit_is_refused`.
- R8 `test_patch_round.py::test_a_second_train_round_asks_the_marshal_first`,
  `test_a_repeated_patcher_and_broken_pair_calls_the_marshal`, `test_a_second_resolution_calls_the_marshal`.
- R9 `test_each_failure_records_who_broke_whom`.
- R10 `test_a_continue_ruling_takes_the_rules_step`, `test_a_put_back_lands_the_rest_without_it`,
  `test_a_stop_ruling_stops_for_the_person`, `test_an_order_ruling_restacks_and_gates_again`.
- R11 `test_a_ruling_reads_in_the_shapes_agents_write`.
- R12 `test_with_no_marshal_reply_the_train_lands_as_today`.
- R13 `test_an_unvouched_ruling_stops_the_train`.
- R14 the checked record in `test_a_put_back_lands_the_rest_without_it`;
  `test_the_readme_names_every_run_record` (existing).
- R15 `test_a_put_back_lands_the_rest_without_it`, `test_retro.py::test_a_marshal_put_back_counts_as_its_own_cause`.
- R16 `test_metrics.py::test_a_marshal_session_gets_its_own_role_line`.
- R17 `test_land.py::test_the_landing_question_names_the_marshal_for_two_or_more`.
- R18 the existing `TRAIN_STEPS`/`RUN_STEPS` coverage tests,
  `test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun`.
- R19 `test_a_train_from_before_the_marshal_lands_as_before`.
- R20 `test_autopilots_train_meets_the_marshals_checks`.
- R21 `checks.md` `marshal-docs`; `FACTORY_BUDGETS` (existing).
- R22 `checks.md` `round-diffs-cite-d1`.
- R23 `test_patch_round.py::test_a_patch_gate_may_run_round_remote`.
- R24 `test_a_quoted_fault_skips_the_bisect`, `test_a_fault_quoting_a_line_not_in_the_red_still_bisects`,
  `test_a_fault_on_a_path_another_live_change_edits_still_bisects`,
  `test_the_same_evidence_red_after_the_round_bisects`.

## Built as planned, but

- A settled `ORDER` at a `round` call drops that round for good: the change re-stacks in the new
  order and its next landing round reviews it again, rather than reopening the round once it sits
  in its new place.
- An accepted `FAULT`'s checked record says `OUTCOME: acted, bisect skipped`.
- R8 (a)'s test is in `tests/test_patch_round.py` as the spec names it, driving the train through
  `tests/test_train.py`'s helpers (imported as a module).

## Rollback

`git revert` undoes the code. What it leaves: a train state in the git common dir written by this
change carries `marshal`, `failures` and per-change `depends_on` keys, which the reverted reading
ignores (it reads only the keys it knows), so a train under way at the revert lands as before. The
`runs/marshal-<k>.md` and `.checked.md` records already committed in a landed change's folder stay
in history; their ledger lines stay in the records ledger, harmless. Nothing is published.
