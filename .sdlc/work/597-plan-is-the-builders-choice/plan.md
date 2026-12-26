---
id: 597
slug: plan-is-the-builders-choice
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 597 — A factory build's plan.md is the builder's choice · plan

> Written by the factory's builder after reading the code; read by the reviewers and the approver.

## Files to change

- `scripts/run_records.py`: `built_by()` and `plan_owed()` (new), `owes_plan_by` in
  `STAGE_LIFECYCLE` with its comment line; `first_build()` and `upgraded_build()` removed, with the
  comments that name them (`STEP`, `UPGRADED_FILE_RE`). `builder_started()` and `upgraded()` stay.
- `scripts/sdlc.py`: `artifact_gaps()`'s plan block and `vet`'s spec/plan loop ask `plan_owed()`;
  `unfilled_text()` factored out of `is_unfilled()`; `shown_artifacts()` (new) leaves out a
  template plan a build doesn't owe, used by `analyze()`; `UPGRADE_SCAFFOLDS = ("spec.md",)`, with
  `cmd_upgrade()` still reporting a `plan.md` already there as `kept`, and its help line.
- `scripts/board.py`: the card's `artifacts` and `unfilled` through `sdlc.shown_artifacts()`.
- `scripts/metrics.py`: `spec_line()` takes `plan: bool | None`, writing `plan=1|0` when told;
  the module docstring's `Sdlc-Spec` line names it.
- `scripts/closing.py`: `_spec_trailer()` passes whether the branch's `plan.md` is written.
- `scripts/retro.py`: `spec_view()`'s history path passes it the same way.
- `plugins/factory/agents/builder.md`, `approver.md`, `arbiter.md`, `reviewer-code.md`,
  `reviewer-docs.md`, `reviewer-test.md`: the plan as optional.
- `plugins/factory/prompts/build.md`, `plugins/factory/scripts/factory.py` (two upgrade messages
  and `cmd_upgrade()`'s docstring), `tests/prompts/*.txt` re-recorded.
- Docs: `AGENTS.md`, `docs/REFERENCE.md` (with `Sdlc-Spec`'s `plan=`), `guide/process.md` (then
  `sdlc.py record`), `plugins/factory/README.md` (with *What sdlc reads and writes of the
  factory's*), `plugins/factory/skills/build/SKILL.md`, `skills/status/SKILL.md`,
  `docs/FEATURES.md` (with `Sdlc-Spec`'s line).
- Tests: `tests/test_run_records.py`, `tests/test_output_checks.py`,
  `tests/test_stage_lifecycle.py` (`plan_owed()` among the stage readers), `tests/lifecycles.py`
  (`owes_plan_by` a key that is no guard), `tests/test_sdlc.py` (the live-build cases removed, the
  upgrade and status tests), `tests/test_modules.py`, `tests/test_board.py`, `tests/test_land.py`,
  `tests/test_metrics.py`, `tests/test_archive.py` (close's lines gain `plan=1`),
  `tests/test_prompts.py`, `tests/test_factory_depth.py`, `tests/test_factory_decisions.py`,
  `tests/test_retro.py` (the history path's `plan: 0`).
- `.sdlc/work/597-plan-is-the-builders-choice/checks.md` (new): R7, R10, R11, R12.

## Work order

1. The rule: `built_by()`, `owes_plan_by`, `plan_owed()`; `artifact_gaps()` and `vet` read it;
   `first_build()`/`upgraded_build()` and their tests go (R1–R4, R7).
2. Ship and the landing: a factory Tier 2 with no plan, or a written one, ships and lands (R5, R6).
3. `upgrade` scaffolds the spec alone (R8).
4. `status` and the board hide a factory build's template plan (R9).
5. The `plan=` key on `Sdlc-Spec`, from close and the retrospective (R13).
6. The prompts and their recorded copies (R10, R11).
7. The docs, then `sdlc.py record` (R12).

## Tests

- R1: `test_built_by_reads_the_builder_session`.
- R2: `test_plan_owed_follows_the_table`; `tests/test_stage_lifecycle.py`'s table of guards.
- R3: `test_a_factory_build_owes_no_plan`.
- R4: `test_a_hand_build_still_owes_its_plan`, and the existing template test.
- R5, R6: `test_ship_commits_a_factory_tier_2_with_no_plan`; a `tests/test_land.py` landing.
- R7, R10, R11, R12: `checks.md` sections.
- R8: `test_upgrade_scaffolds_the_spec_alone`.
- R9: `test_status_hides_a_factory_builds_unwritten_plan`, and a board test.
- R13: `test_the_spec_trailer_records_the_plan`, a close test in `tests/test_archive.py`, and
  `tests/test_retro.py`'s history reading, which now expects `plan: 0`.

## Rollback

`git revert` undoes all of it. Close commits made in between carry `plan=` on `Sdlc-Spec`, which a
reverted reader ignores as an unknown key. A factory change landed without a plan stays landed
without one.
