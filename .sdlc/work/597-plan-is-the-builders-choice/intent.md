---
id: 597
slug: plan-is-the-builders-choice
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T04:21Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-24-4
depends_on: [581, 585, 590, 592]
serves: [O7]
origin: self
---

# 597 — A factory build's plan.md is the builder's choice

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A Tier 2 change owes a `plan.md` from `stage: build` on (`TIER_ARTIFACTS`, `PLAN_REQUIRED_FROM`,
`STAGE_LIFECYCLE["owes_plan"]` in `scripts/run_records.py`). Under the factory, the builder writes
it and no person reads it before the build starts. Approving the run accepts it unseen. Its only
readers are agents: the approver ("departing from the spec in a way `plan.md` doesn't explain",
and its Rollback for `How to recover:`), and the arbiter, code, test and docs reviewers. The builder
prompt's *First: the plan (Tier 2)* (`plugins/factory/agents/builder.md`) still says "Before any
code, write `.sdlc/work/NNN-slug/plan.md`", with its four parts, and *When the build departs from
`plan.md`, update `plan.md`*. Requiring the file dictates how the builder organises its work, and
keeps a file current that only exists because the rule says so.

To let a factory build through without the file, the checks need two exceptions today:
`artifact_gaps()` (`scripts/sdlc.py`) and `vet`'s missing-artifact check pass a scaffolded plan
while `run_records.first_build()` or `upgraded_build()` says the builder is writing it now. At
ship, and so at the factory's landing, which runs `sdlc.py ship`, a missing or scaffolded plan
refuses the change.

This is the last of M36's named prescriptions (`.sdlc/DIRECTION.md`): "a required `plan.md` at
Tier 2", grouped with 2026-12-24-3, which 569 built. The seed was raised by the retrospective of
2026-12-24.

- **Moves O7:** the plugin dictates less. A file the builder writes only because a rule says so,
  and that no person reads, stops being required. What the builder prompt says about it shrinks to
  "write one if it helps".

## Outcome

- A Tier 2 change the factory builds can reach `stage: test`, pass `vet --strict`, and land through
  `/sdlc-factory:land` (and `sdlc.py ship`) with no `plan.md`, or with the scaffold never filled.
  `status` and the board don't mark it as a gap.
- A builder that writes a `plan.md` keeps it. It is committed with the change as today, and the
  approver and reviewers read it when it is there.
- The spec stays required at Tier 2 from `SPEC_REQUIRED_FROM`, for every change.
- A Tier 2 change built by hand (`/sdlc:spec`, then plan mode) still owes its `plan.md`, as today.
- The builder prompt says a plan is its own choice, kept short, and names what the approver uses
  when there is none (the spec, the diff, and the builder's report).
- Every agent prompt that reads `plan.md` reads it as optional: none treats its absence as a
  finding.
- The approver's `How to recover:` lines no longer rest on a Rollback section that may not exist.
- `./check.sh` passes, and the tests pin both paths: a factory Tier 2 with no plan passes `vet`,
  `ship` and the landing; a hand-built Tier 2 with no plan is still refused.

## Adds or removes

It removes a requirement: `plan.md` is no longer owed by a factory-built Tier 2. It also removes the
two `first_build()` and `upgraded_build()` exceptions in `artifact_gaps()` and `vet`, if nothing
else needs them once the plan is optional. It adds one reading, whether a Tier 2 change is the
factory's, which `artifact_gaps()`, `vet`, `status` and the board share.

Dropping the requirement for every Tier 2, factory or not, would be simpler still. But it changes
the hand path's contract, where plan mode's plan is the person's to read and approve. That is a
different question, left out here.

## Affected

- **Area:** the tier contract and its checks, and the factory's agent prompts.
- **Files & components:**
  - `scripts/sdlc.py`: `artifact_gaps()`, `vet`'s missing-artifact check, `TIER_ARTIFACTS` and
    `new`'s scaffolding;
  - `scripts/run_records.py`: `STAGE_LIFECYCLE["owes_plan"]`, `first_build()`, `upgraded_build()`;
  - `scripts/board.py`;
  - `plugins/factory/scripts/factory.py`: `open-seed` and the build steps that scaffold or read
    `plan.md`;
  - `plugins/factory/agents/` (builder, approver, arbiter, reviewer-code, reviewer-test,
    reviewer-docs);
  - the build skill;
  - `docs/REFERENCE.md`, `guide/process.md`, the factory README, `AGENTS.md`'s *Tiers and stages*;
  - their tests.
- **Downstream:** every host that runs the factory at Tier 2.
- **Contracts:**
  - `STAGE_LIFECYCLE` is where stage guards are declared, never inline;
  - output checks (`artifact_gaps()`, `GAP_STEPS`, `tests/test_output_checks.py`);
  - `guide/` edits run `sdlc.py record`;
  - `.sdlc/SDLC.md` holds only this repo's answers.

## Constraints

- A hand-built Tier 2 is refused without its plan exactly as today. Only the factory's own path
  changes.
- Which changes are the factory's is read from what the factory already records (its run records
  in the change's folder), never from a new frontmatter field a person could set by hand.
- No check grows a third exception for the plan. The rule is said once, in `STAGE_LIFECYCLE`, and
  read from there.
- What the plugin says to the model shrinks (O7's measure): the builder prompt's plan section gets
  shorter, never longer.

## Open questions

- ~~Does `open-seed` (and `new --tier 2` under the factory) still scaffold `plan.md`, or does the
  builder create it only when it writes one?~~ Resolved: both keep the scaffold, since a change
  opened by hand or autopilot is scaffolded before any build anyway; only `upgrade` stops
  scaffolding it (spec R8).
- ~~What tells `artifact_gaps()`, `vet`, `status` and the board that a Tier 2 change is the
  factory's?~~ Resolved: `runs/builder.sessions`, read once in `run_records.built_by()` (spec R1).
- ~~Without a plan, where does the approver find the rollback that `How to recover:` starts from?~~
  Resolved: from `plan.md`'s Rollback when there is one, else the paths touched and the reviews, as
  Tier 1 factory runs already do; no new line in the builder's report (spec R11).
- ~~Is the retrospective's watch for M36 (escapes, rework, stops) enough to see whether dropping the
  plan hurt, or should a close record whether the builder wrote one?~~ Resolved: close records
  `plan=0|1` on `Sdlc-Spec` (spec R13).
