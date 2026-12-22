---
id: 523
slug: lifecycle-tables
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 523 — The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests · plan

> Written after reading the code, before any of it changed. Kept true to what was built.

## Files to change

- `scripts/run_records.py`: `DEPLOY_LIFECYCLE`, `TRAIN_LIFECYCLE`, `MEMBER_LIFECYCLE` and
  `STAGE_LIFECYCLE` beside `PATCH_LIFECYCLE`, with `deploy_state()`, `train_state()`,
  `member_state()`, `starts_from()` (the states a command may start from: its transitions' and the
  table's `stays`) and `moves_to()` (where a command may take one). Pure: each takes what the
  caller read.
- `scripts/sdlc.py`: `run_records` loads above `STAGES`, which is read from the table, with
  `PLAN_REQUIRED_FROM`, `SPEC_REQUIRED_FROM` and `UPGRADE_FROM`; `analyze()` tells an open change
  from a closed one by `closes`; `cmd_ship()` refuses a dropped change (R16).
- `scripts/closing.py`: `_open_deploys()` reads `closes` from the deploy table, `_close_refusals()`
  from the stage table.
- `plugins/factory/scripts/factory.py`: `STAGES`, `STARTS` and `HOLDS` read from the table;
  `cmd_stage()` refuses an undeclared move (R15); `train_refusal()`, asked by `_start_out()`,
  `cmd_restart()` and, before it moves the branch, `cmd_fresh()` (R11); `cmd_upgrade()`,
  `cmd_fresh()` and `cmd_restart()` read where they start.
- `plugins/factory/scripts/patch_round.py`: `patch_offer()` reads `patches`; `cmd_patch()` asks
  `train_refusal()`.
- `plugins/factory/scripts/landing.py`, `parking.py`: `cmd_precheck()`, `_land_readiness()` and
  `ready()` read `prechecks` and `lands`.
- `plugins/factory/scripts/train.py`: `train_live()` asks `member_state()`; `_train_begin()` reads
  `begins`.
- `tests/lifecycles.py` (new): the shared harness: a table is well formed, commands make their
  declared moves alone, cells, the source scan, the diagram.
- `tests/test_lifecycles.py` (new): the harness's own tests on a sample table (R1), the rule over
  every `_LIFECYCLE` table (R2), and the diagrams (R19).
- `tests/test_patch_lifecycle.py`: moved onto the harness, its cells unchanged.
- `tests/test_factory_agent.py`, `tests/test_factory_seed.py`: two tests took a change from `design`
  to `test`, or from `test` to `build`, by `stage`, which R15 now refuses; each goes by `build`.
- `tests/test_deploy_lifecycle.py`, `tests/test_train_lifecycle.py`,
  `tests/test_stage_lifecycle.py` (new): each lifecycle's fixtures and cells.
- `docs/PROCESS.md` (*Lifecycles*), `docs/CONTRIBUTING.md` (*The lifecycle tables*), `AGENTS.md`,
  `plugins/factory/README.md`, `README.md` (what `docs/PROCESS.md` holds).
- `.sdlc/work/523-lifecycle-tables/checks.md` (new): `the docs name each table` (R20).

Reused, not re-derived: `factory_helpers` (a change at a stage, `_gate_config`, `_escalated`),
`train_driver` and `in_process` (a train's steps in process), `test_deploy.py`'s way of holding a
lock (another descriptor in the same process, which `flock` treats as another holder),
`deploy_running()`, `train_running()`, `patch_offer()`, `restart_state()`.

## Work order

Each step ends with its own tests green.

1. **The harness.** `tests/lifecycles.py` out of `test_patch_lifecycle.py`; `test_lifecycles.py`
   shows each check failing on a sample. R1, R2.
2. **The deploy.** Table and `deploy_state()`, readers' cells, `_open_deploys()` on `closes`. R3-R6.
3. **The train.** Both tables and their state functions, `begins`, then the build's guard. R7-R11.
4. **The stages.** Load order in `sdlc.py`; `STAGES` and the guards from the table; then the two
   guard fixes, `stage` and `ship`. R12-R18.
5. **The docs.** Diagrams, CONTRIBUTING, AGENTS.md, the README, `checks.md`. R19-R21.

## Tests

- R1: `test_lifecycles.py`, one test for each way the sample table is broken.
- R2: `test_lifecycles.py`, over every `_LIFECYCLE` name in `run_records.py`.
- R3-R6: `test_deploy_lifecycle.py`: the state from a real record and lock, the trail of `close` and
  `deployed`, the cells and the scan, `closes`.
- R7-R11: `test_train_lifecycle.py`: the same for the train and its members, `begins`, `builds`.
- R12-R18: `test_stage_lifecycle.py`: names and order, no literal list, each guard followed, the
  moves, `stage`'s and `ship`'s refusals, the three kinds of reader, each guard in every stage.
- R19: `test_lifecycles.py`: each diagram drawn from its table, compared with the doc.
- R20: `checks.md`, *the docs name each table*.
- R21: `tests/test_modules.py`, unchanged.

## Rollback

`git revert` undoes all of it. Nothing is stored in a new shape: no record, state file or
frontmatter value changes, so a train, a deploy or a change in flight reads the same before and
after. The three refusals (R11, R15, R16) go with the revert.
