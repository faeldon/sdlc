---
id: 517
slug: retire-factory-spec
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 517 — Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

Code:

- `plugins/factory/skills/spec/` (removed).
- `plugins/factory/scripts/factory.py`: `STARTS` loses `spec`; `spec_question()` and the
  `purpose == "spec"` branches of `_start_out()` / `cmd_start()` go; the notes block runs for
  `build` alone; `fable_refusals()`' and `cmd_seed_start()`'s `purpose != "build"` refusals go with
  them (argparse now refuses any other purpose). New beside `MOVE_ANSWER_RE`/`AMEND_ANSWER_RE`:
  `CHANGE_ANSWER_RE`, `DROP_ANSWER_RE`, `REWRITE_OPTION_RE` (the loose prefix autopilot refuses).
  New beside `amend_answers()`: `rewrite_answers()`; beside `added_by()`: `changed_by()`,
  `dropped_by()`, `rewrite_marks()` (an item's trailing marks); beside `amend_spec()`/`move_spec()`:
  `rewrite_spec()`; `requirement_items()` gains `dropped`. `AUTOPILOT_REWRITES`, and
  `autopilot_answer()` refuses the two forms. `cmd_rewrite()`/`cli_rewrite()` beside `cmd_amend()`.
  `STEPS` and `OWED_WRITERS` gain `rewrite`; `HELP_ORDER` too, after `move`. The `decided` prompt
  refusal gains a `rewrite` case beside `move`'s. `cmd_verdicts()`' docstring names the step.
- `plugins/factory/scripts/run_state.py`: `_rewrites()` beside `_moves()`/`_amends()`, read in
  `loop_state()`'s Tier 2 block; `rewriting` in the output; `next` = `rewrite` after `amend`;
  `_amends()` finds `(added by D<n>)` anywhere in an item; `early_stop()` skips dropped ids.
  `_moved_text()` (built: here, not in `factory.py`, since only `_rewrites()` calls it, as
  `tests/test_modules.py` holds) reads a moved requirement's Verification line, so an answer made
  before a later move counts as made instead of stopping the run (R12 with R13).
- `scripts/run_records.py`: `PAUSES` gains `rewrite`.
- `plugins/factory/scripts/autopilot.py`: `build_step()` holds on `rewrite` with
  `AUTOPILOT_REWRITES`.
- `scripts/board.py`: the two spec-draft next steps name `/sdlc-factory:build <id>`.
- `scripts/metrics.py`: a comment on the four tables saying `sdlc-factory:spec` is read from past
  transcripts and kept for good. No code change.

Skills, agents, prompts:

- `plugins/factory/skills/build/SKILL.md`: description drops `/sdlc-factory:spec`; the no-to-a-spec
  line names `/sdlc-factory:build` or `/sdlc:spec`; the lookup line names `change R<n> to:`,
  `drop R<n>` and `rewrite`; the step list gains `rewrite`; `allowed-tools` gains
  `factory.py rewrite *`; the files-it-writes line names `rewrite`'s edit.
- `plugins/factory/skills/build/answers.md`: **An answer that changes or drops a requirement**, the
  `rewrite` step, and the clarify rule for it.
- `plugins/factory/agents/builder.md` and `plugins/factory/prompts/common.md` (`direction`): the new
  first option, `keep R<n>` second, no `follow R<k> over R<n>`.
- `plugins/factory/agents/spec-writer.md`: its description stops naming the retired skill.
- `tests/prompts/direct.txt`: re-recorded (the `direction` part's text).

Docs:

- `AGENTS.md`: the factory's `spec` out of the skills-that-write list; *Writes before a WAIT* "by
  its build skill"; *The factory* names `move`, `amend` and `rewrite`; *Autopilot* never moves,
  changes or drops a requirement.
- `plugins/factory/README.md`: lines 109, 292–293, 326 (the skill), the loop-state table's
  `rewrite` row, *A direction that adds scope* says what `rewrite` does, the autopilot holds list.
- `docs/FEATURES.md`: the skill's entry goes; a `rewrite` entry; `amend`'s "second fixed edit"
  wording checked.
- `docs/PROCESS.md`: `fspec`/`wfspec` go, `plan -->|Tier 2, factory| fbuild`; `rewrite` in
  `fbuild`'s calls.
- `.sdlc/work/517-retire-factory-spec/checks.md` (new): the three sections R2, R4, R19 name.

Tests:

- `tests/test_skills.py`: the set of skills that write, `READS_CONFIG`, the preview map,
  `test_skills_were_found`, `test_judging_agents_return_text_the_skill_writes`,
  `test_the_spec_draft_reaches_spec_md_only_through_write_spec`,
  `test_factory_spec_brings_the_change_up_to_date_before_its_spec_writer` (R1).
- `tests/test_surface.py::test_a_skill_is_measured_by_its_own_runs` (R1).
- `tests/test_factory_depth.py`, `tests/test_factory_seed.py`, `tests/test_factory_agent.py`: the
  `--for spec` cases (R2). Built: `tests/test_factory_loop.py`'s start table, its behind-the-base
  test and its Tier 1 spec refusal, and `tests/test_factory_decisions.py`'s "a spec never
  restarts" line, also started `--for spec`, and went the same way.
- `tests/test_surface.py`: built: `test_every_skill_says_where_it_runs` lets `SKILL_STAGE` keep
  the retired name (R5), and `write-spec`'s why is now `runs outside a change's sessions`, its only
  caller the supervised build.
- `docs/REFERENCE.md` and the factory README's `runs/owed.md` row: built: `rewrite` joins the
  writers of the owed record; the README's "Three answers change the change" is four.
- `tests/test_feature_map.py`: `RETIRED_NAMES`, the retired-name fixture (R3), the both-maps test
  (R18).
- `tests/test_board.py`: the four expected strings (R6).
- `tests/test_factory_loop.py`: the rewrite tests (R7–R14).
- `tests/test_autopilot.py`: `test_autopilot_never_rewrites_a_requirement` (R15).
- `tests/test_factory_docs.py`: the two direction tests (R16), the build skill's `rewrite` step
  (R17).
- `tests/test_factory_park.py` (README table, via `STEPS`) and `tests/test_factory_sweep.py`
  (`WRITERS`, `OWED_BY`) (R8).

## Work order

1. **The edit, as functions** (R7, R9, R10, R13's reader parts): `rewrite_answers()`,
   `rewrite_marks()`, `rewrite_spec()`, `requirement_items()`' `dropped`, `_amends()`' anywhere
   search, `amend` past a drop. Pure functions over text, tested by whole-file comparison.
2. **The loop names it** (R8, R11, R12's verdicts problems, R13's `early_stop`): `_rewrites()`,
   `loop_state()`, `STEPS`, `PAUSES`, `OWED_WRITERS`, the README table row, sweep's tables.
3. **The command** (R9–R12): `cmd_rewrite()`, its refusals, the rerun; `move` of a changed
   requirement (R13).
4. **The builder waits on it** (R14): the `decided` refusal, the edited-file check.
5. **Autopilot never takes it** (R15).
6. **The offer and the skill** (R16, R17): builder.md, common.md, the prompt snapshot, answers.md,
   SKILL.md.
7. **Retire the skill** (R1, R2, R5, R6): the folder, `start`'s purpose, the tests, the board, the
   metrics comment.
8. **The docs** (R3, R4, R18, R19): `RETIRED_NAMES`, AGENTS.md, the README, both maps, checks.md.

## Tests

- R1: `test_skills_were_found` (exact set), the narrowed skill tests, `test_surface.py`'s example.
- R2: `checks.md` `## start has no spec purpose`.
- R3: `test_no_file_names_a_retired_name` (fixture line + `RETIRED_NAMES`).
- R4: `checks.md` `## AGENTS.md names no factory spec skill`.
- R5: `tests/test_metrics.py`'s fixtures, unchanged and passing.
- R6: `tests/test_board.py`'s four strings.
- R7: `test_only_the_persons_answer_rewrites_the_spec`.
- R8: `test_a_decided_rewrite_names_the_rewrite_step`, the park README-table test, sweep's tables.
- R9: `test_rewrite_changes_one_requirement_and_nothing_else`.
- R10: `test_rewrite_drops_one_requirement_and_keeps_its_number`.
- R11: `test_rewrite_rerun_writes_nothing`.
- R12: `test_rewrite_refuses_and_writes_nothing`, `test_a_rewrite_the_spec_cannot_place_stops`.
- R13: `test_amend_after_a_drop_numbers_past_it`,
  `test_changing_an_added_requirement_never_adds_it_again`,
  `test_move_takes_a_changed_requirements_words`,
  `test_an_untestable_line_for_a_dropped_requirement_stops_nothing`.
- R14: `test_decided_waits_for_the_rewrite`, `test_rewrite_never_trips_the_builder_s_next_session`.
- R15: `test_autopilot_never_rewrites_a_requirement`.
- R16: the two `test_factory_docs.py` direction tests.
- R17: `test_the_build_skill_names_the_rewrite_step`, `tests/test_skills.py`'s rule checks.
- R18: `test_tell_and_amend_are_on_both_maps`.
- R19: `checks.md` `## the docs name the rewrite`.

## Rollback

`git revert` undoes all of it: the edit writes only a change's `spec.md`, inside that change's own
folder, and commits nothing. A spec `rewrite` already edited in a host's run keeps its edit after a
revert, which is the record of the person's answer and still reads as a requirement item (its
number kept), so nothing needs undoing there. Hosts that updated stop seeing `/sdlc-factory:spec`;
a revert and a release bring it back.
