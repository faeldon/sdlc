---
id: 349
slug: train-tests-in-process
tier: 2
impact: none
stage: shipped
created: 2026-12-12
opened: 2026-12-12T09:25Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-12-11
depends_on:
serves: none
origin: self
---

# 349 — The train and landing tests run their steps in-process

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`tests/test_train.py` (140 tests) and `tests/test_land.py` (175) are 43% of the suite's test
time: on 2026-12-12, on `main`, the full suite's 11,532s of test time held 3,602s for
`test_train.py` and 1,385s for `test_land.py`, single train tests took 55–83s, and they set the
suite's 21m40s finish, since a worker holding them ends last.

Building a test's start state is little of that: `_three()` (three ready changes) took 0.6s of
`test_a_green_train_of_three_gates_once`'s 11.4s run alone. The rest is the steps themselves.
`_loop()` already runs `train --run` in-process (`factory.landing.cmd_train`), but each step it
takes is a child process of `factory.py`, and each of those runs `sdlc.py`'s `ship` and `close`
through `_sdlc()` as `uv run --quiet --script` (about 0.5s a launch before any work), every one
making its own git calls. With ten workers each starting such chains at once, the same test took
56s inside the suite against 25s alone (2026-12-12-11).

## Outcome

- Most tests in `test_train.py` and `test_land.py` run each step and each `sdlc.py` call in the
  test's own process, through the same functions the child processes would run, so what they
  check is unchanged.
- A small, named set keeps real child processes and proves the boundary: the loop's steps as
  subprocesses (`RUN_STEPS`, the run lock passed by `TRAIN_RUN_ENV`, `take_markers()`), `_sdlc()`
  through `uv run --script`, and a cancel from another process.
- On the same machine, `test_train.py` and `test_land.py` together take at most half their test
  time on `main` before the change, and no test in either takes more than 20s alone; the spec
  names how each is measured.
- Every test that passes today passes after, and none is deleted to get there.

## Affected

- **Area:** the tests, and at most a seam in the factory's scripts that lets a test call a step
  in-process.
- **Files & components:** `tests/test_train.py`, `tests/test_land.py`, `tests/factory_helpers.py`,
  perhaps `tests/conftest.py`; `plugins/factory/scripts/factory.py`'s `_sdlc()` and
  `plugins/factory/scripts/landing.py`'s `_run_loop()` only if a test can't reach them otherwise.
- **Downstream:** every gate in this repo. A host sees nothing.
- **Contracts:** `AGENTS.md`'s *Modules loaded by path* (`landing.py` bound to `factory.py`'s
  globals, so a stand-in must reach it as `factory.<name>`); *The scripts run on Windows* (tests
  marked `portable`); the factory's `factory.py never imports sdlc.py` rule, which a test may
  bridge but the scripts may not.

## Constraints

- No change to what a landing does: a seam, if any, is a test's door, never a new path a host's
  run can take.
- The tests that prove the process boundary stay real processes.
- `tests/test_adoption.py` stays as it is: it is the end-to-end proof through `uv run --script`.

## Open questions

- ~~Can every step be reached in-process by monkeypatching `factory._sdlc` and the loop's step
  runner, or does `_run_loop()` need a seam?~~ Resolved: monkeypatching reaches both; no seam,
  and no script changes (spec R1, R3, R10).
- ~~What module state must a test reset between in-process steps?~~ Resolved: the caches spec R5
  names are emptied, the process state R4 names is put back, and a held git memo or main lock
  refuses the call; an `ast` test keeps the list complete.
- ~~Which tests are the boundary set, by name?~~ Resolved: the ten tests the spec's Design names,
  nine of them existing, marked `real_processes` (spec R6, R9).
