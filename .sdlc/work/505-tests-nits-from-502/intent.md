---
id: 505
slug: tests-nits-from-502
tier: 1
impact: none
stage: shipped
created: 2026-12-21
opened: 2026-12-21T09:46Z
updated: 2026-12-21
shipped: 2026-12-21
idea:
depends_on:
serves: none
origin: self
---

# 505 — The [tests] nits 502 left: tests that can fail, and the driver's untested branch

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

502-tests-that-can-fail left five tests that pass whatever the code does, or code a test never
runs. Each was filed as a [tests] nit when it landed:

- **`tests/train_driver.py`'s reask branch is never run.** No test passes `drive_train`'s
  `reask=` parameter. Its default branch, reached only with no `mend`, writes the reply without
  `_recorded()`, so a reask reply goes unvouched, unlike every other reply the driver writes.
  Nothing would notice if it broke.
- **The driver's steps are a list kept by hand.** `test_the_train_driver_takes_every_step_a_reading_names`
  in `tests/test_train.py` checks `TRAIN_STEPS <= DRIVER_STEPS`, and `DRIVER_STEPS` is a
  frozenset typed into the driver. A new step added to both lists, with no
  `elif nxt == "<step>"` branch in `drive_train`, still passes. The driver then raises "can't take
  the step" only in whichever test first reaches it.
- **`test_start_routes_a_seed_to_its_form` checks one side.** In `tests/test_factory_seed.py` it
  covers only a register id reaching `cmd_seed_start`. A change number reaching `cmd_start`
  through `cli_start` goes unchecked, so a routing that sent everything to the seed form would
  still pass.
- **One half of the docs-round omission test can't fail.** The "unlisted" half of
  `test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full`
  (`tests/test_factory_depth.py`) asserts that no docs round is named, on a change with no
  sensitive list and the default rounds. In that setup nothing could ever name one, so the
  assertion proves nothing.
- **Four indicators have no tests of their own.** `repeat_runs`, `rework_chains`, `bullet_leads`
  and `prompt_keys` in `scripts/indicators.py`, which feed the retrospective's
  `simplicity.subtraction`, are reached only through `retro`'s whole output. A wrong threshold
  there shows up as a quietly different report.

## Outcome

- A test drives a train through a landing `reask`, with no `mend` given. The driver's default
  reask branch runs and writes its reply through `_recorded()`.
- The step check reads `drive_train`'s own branches from its source, in place of
  `DRIVER_STEPS`. Removing a branch while its step stays in `TRAIN_STEPS` fails the test. The hand
  list is gone, unless something else still needs it.
- `test_start_routes_a_seed_to_its_form` also checks that a change number goes to `cmd_start`,
  with its purpose and model.
- The "unlisted" half sets up a run where a docs round would be named if the no-sensitive-list
  rule broke, for example `[light] rounds` below `rounds`. It fails when that rule is broken, or
  it is removed if no such setup exists.
- `tests/test_indicators.py` has a unit test for each of the four functions. Each covers its
  threshold or edge, for example three changes within seven days for `repeat_runs` and the
  `least` length for `rework_chains`, so a wrong bound fails.
- `./check.sh` passes, and no production code changes.

## Adds or removes

The change adds tests and removes the hand-kept `DRIVER_STEPS` list where the driver's own
branches can replace it. Nothing is added to `scripts/` or `plugins/`.

## Affected

`tests/train_driver.py`, `tests/test_train.py`, `tests/test_factory_seed.py`,
`tests/test_factory_depth.py` and `tests/test_indicators.py`. The only readers are the gate, CI
and the next person to change these functions. No host sees any of it. It waits on no open
change. 504 also edits `tests/test_supervisor.py`, which this change doesn't touch.

## Constraints

- Every test still passes on its own and under `-n auto --dist worksteal`, and anything marked
  `portable` still runs on CI's Windows job. A test that reads source with `inspect` keeps working
  there, as `test_the_train_driver_takes_every_step_a_reading_names` already does.
- No production code changes. A test that can only be made to fail by changing code is reported
  as such, not worked around.

## Approach

- Give the driver's reask branch `_recorded(reply)` and drive one landing reask in a test.
- Derive the driver's steps from `inspect.getsource(drive_train)`, through its
  `nxt == "<step>"` branches, and check that set against `TRAIN_STEPS`.
- Add the change-number case to the seed routing test.
- Rework or remove the "unlisted" half.
- Write the four indicator unit tests from each function's docstring.

Nits taken in: 2026-12-20-44, 2026-12-20-45, 2026-12-20-47, 2026-12-20-48, 2026-12-20-49.

## Open questions

- For the "unlisted" half: is there a setup with no sensitive list in which a broken rule would
  name a docs round, or should that half simply be removed?
- Does anything outside `test_train.py` import `DRIVER_STEPS`? If so, it stays, checked against
  the branches.
