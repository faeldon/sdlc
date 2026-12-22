---
id: 523
slug: lifecycle-tables
tier: 2
impact: patch
stage: shipped
created: 2026-12-22
opened: 2026-12-21T23:09Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-22-7
depends_on: [519]
serves: [O6]
origin: self
---

# 523 — The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Each lifecycle in the plugin has a reader that works its state out of records, but nothing writes
down its transitions or the guards one lifecycle puts on another. Each command checks the states
it may start from inline, and each reader handles the states its author thought of. So a reader
can forget a state, and a guarded step can ask about the wrong ones. Bug 2026-12-22-6 was this:
the landing cleared kept lines once any patch round named them and asked only about a `stopped`
round, never a running one. 519 fixes that bug and adds the first table, `PATCH_LIFECYCLE` in
`scripts/run_records.py`, with tests that hold `patch_state()`, its readers and the landing's
guard to it.

Three more lifecycles have the same shape and no table:

- **The deploy** (`DEPLOY_RECORD` in the git common dir): none, `deploying`, `stopped`, `waiting`,
  moved by `close` (`_step_deploy()` in `scripts/closing.py`), a rerun of close, and the person's
  `sdlc.py deployed`. Its readers are `deploy_record()`, `deploy_line()`, `deploy_running()`, the
  board's deploy cards, `status` and close's `_open_deploys()`, which refuses another change's
  close while any entry stands.
- **The train** (`TRAIN_STATE` in the git common dir, `plugins/factory/scripts/train.py`): the
  train none, under way, running (its run lock held), stopped or done, and each member live,
  landed, ejected or put back, moved by `train --begin`, `--run`, `--eject`, `--cancel` and
  `land --close`. Its readers are `read_train()`, `train`'s reading, `status`, the board's train
  cards (`train_run_held()`), `land-check` and `start`'s refusal of a second train.
- **A change's stages** (`STAGES` in `scripts/sdlc.py`: `plan`, `spike`, `design`, `build`, `test`,
  `ship`, `shipped`, `dropped`), moved by `factory.py stage`, `write-spec`, `sdlc.py ship`, `drop`
  and `close`, with `spike` entered from any stage and left to the one it came from. Its guards are
  scattered: factory.py's `STARTS`, which is only part of a transition table, `vet`'s
  `SPEC_REQUIRED_FROM` and `PLAN_REQUIRED_FROM`, close's shipped-or-dropped refusal, and the
  landing's `stage: test`.

The guards between lifecycles are the ones most likely to be wrong, as the patch round's was: a
close waits on another change's deploy; a landing waits on its patch round and on the train; a
factory run starts only from certain stages and never while the train holds the change.

## Outcome

- Each of the three lifecycles has a table beside its reader, in the shape 519's
  `PATCH_LIFECYCLE` set: its states, each transition as from, to and the command that makes it, and
  the guards other lifecycles put on it. State stays derived from the records, never stored: there
  is no engine and no second copy of the truth.
- For each table, tests in the shape of 519's (`tests/test_patch_lifecycle.py`), generalised so the
  four tables share one harness rather than four copies:
  - every reader returns each declared state from a fixture in it;
  - every declared transition happens when its command runs on a fixture in its from-state, and an
    undeclared pair leaves the state as it was;
  - every reader is listed in a reader-by-state table with a cell for each state, and a source scan
    fails on a reader left out;
  - every guarded step refuses in each state its guard refuses, and only those.
- `STARTS` and the stage checks `vet`, close and the landing make are read from the stage table, not
  written inline beside it.
- Each table, 519's included, is drawn as a diagram in `docs/PROCESS.md`, pinned by a test so the doc
  can't drift from the code.
- The build loop's `verdicts` `next` and the train's `next` step stay out: they are schedulers, not
  lifecycles.
- `./check.sh` passes.
- **Moves O6:** an unattended run's guards are each written once and checked against every state,
  so a guard that asks about the wrong states fails the gate, not a landing.

## Adds or removes

Adds three tables, a shared test harness and the diagrams. It removes the inline state lists the
tables replace (`STARTS`, the hand-written stage checks), so each guard is written once. Nothing
underneath does it instead: today the readers are the only record of what each state means.

## Affected

- **Area:** the deploy, the landing train, and a change's stages, in both scripts.
- **Files & components:** `scripts/sdlc.py` (`STAGES`, `deploy_record()`, `deploy_line()`,
  `cmd_deployed()`, `status`), `scripts/closing.py` (`_step_deploy()`, `_open_deploys()`, close's
  stage refusals), `scripts/run_records.py` (beside `PATCH_LIFECYCLE`), `scripts/board.py`,
  `plugins/factory/scripts/train.py`, `plugins/factory/scripts/factory.py` (`STARTS`, `stage`),
  `plugins/factory/scripts/landing.py`, `tests/test_patch_lifecycle.py` (or a renamed shared file),
  `docs/PROCESS.md`, `tests/test_feature_map.py`.
- **Downstream:** every command that moves or reads these states; autopilot, whose holds and
  landings rest on the guards; the person reading `docs/PROCESS.md`.
- **Contracts:** `closing.py`, `landing.py` and `train.py` are `[review] sensitive` and must keep
  their placement rules (`tests/test_modules.py`); `run_records.py` stays pure, with no subprocess
  and no import of `sdlc.py`; `factory.py` never imports `sdlc.py`, so a table both read lives in
  `run_records.py` or is a pinned copy; close's lock order and its rerun-resumes rule; the train's
  run lock; `STAGES` values are read from history, so none is renamed.

## Constraints

- No state is stored that a record doesn't already hold: each table declares, it never decides.
- No behaviour changes but where a test shows a guard was asking about the wrong states; each such
  fix is named in the build report.
- The suite's time grows by seconds, not minutes: fixtures are built once per table.

## Open questions

- ~~Which of the three tables live in `run_records.py`, which both scripts load, and which beside
  their reader with a pinned copy?~~ Resolved: all in `run_records.py`, which both scripts load, so
  no copy is kept.
- ~~Is the train's lifecycle the train's own (none, under way, running, stopped, done), each member's
  (live, landed, ejected, put back), or both as two tables with a guard between them?~~ Resolved:
  both, as `TRAIN_LIFECYCLE` and `MEMBER_LIFECYCLE`, with a member's state guarding a build (R11).
- ~~Does `spike`, entered from any stage, take one wildcard transition or one per stage?~~ Resolved:
  one row per stage, written as a loop.
- ~~Should the spec split the work into phases (deploys, then the train, then stages), each its own
  set of requirements, so a round's review reads one lifecycle at a time?~~ Resolved: five phases,
  the harness, the deploy, the train, the stages, the docs.
