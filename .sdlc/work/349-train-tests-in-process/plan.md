---
id: 349
slug: train-tests-in-process
kind: plan
created: 2026-12-12
updated: 2026-12-12
---

# 349 — The train and landing tests run their steps in-process · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `tests/in_process.py` (new): `in_process(monkeypatch, factory, sdlc)`, which installs the
  stand-ins for `factory._sdlc`, `factory.landing._run_one` and `factory.landing._run_group`
  and the script-process guard; `_as_a_child()`, the one context manager they share;
  `REAL_PROCESS_TESTS`; `inside()`; `RESET` and `EXEMPT`, the cache list R5's `ast` test reads.
  Reuses `factory.host_env()`, `factory.UNSET_FOR_SDLC`, `factory.OWN_SCRIPT_ENV`,
  `factory.sdlc_path()`, `factory._git_forget()`, `landing._run_env()` and
  `sdlc.closing._lock_depth()`; copies none of them.
- `tests/factory_helpers.py`: `git_calls()` skips a call made while `inside()` (R8).
- `tests/test_train.py`: the autouse fixture; `real_processes` on the six boundary tests;
  R9's assertion in `test_train_run_records_each_step`.
- `tests/test_land.py`: the autouse fixture; `real_processes` on the three boundary tests; the
  new tests R1–R8 and R6 name (they use this file's `factory` and `sdlc`).
- `tests/train_driver.py`: docstring no longer says a monkeypatch can't reach the loop's steps.
- `pyproject.toml`: registers the `real_processes` marker.
- `docs/CONTRIBUTING.md`, *The gate*: the in-process mode and the marker (R12).
- No script changes (R10).

## Work order

1. **The `_sdlc` stand-in (R1, R2, R4, R5).** `tests/in_process.py` with `_as_a_child()` and the
   `_sdlc` stand-in; tests `test_in_process_sdlc_answers_as_the_script_does` (boundary),
   `..._gets_the_env_the_script_would`, `..._runs_only_the_factorys_own_version`,
   `test_an_in_process_call_refuses_under_a_held_lock`, `test_every_module_cache_is_reset_or_named`.
2. **The step stand-ins (R3, R4).** `_run_one`/`_run_group` through `factory.main()`; tests
   `test_an_in_process_step_answers_in_the_loops_shapes`,
   `test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state`.
3. **The guard and `git_calls()` (R7, R8).** `test_a_script_process_outside_the_boundary_set_fails`,
   `test_git_calls_leaves_out_an_in_process_call`.
4. **Turn it on (R6, R9).** The autouse fixtures, the markers, `REAL_PROCESS_TESTS`,
   `test_the_boundary_set_is_named`, R9's assertion; run both files whole, and move a test to
   the boundary set only where its assertion needs a real child (recorded below).
5. **Docs (R12).** CONTRIBUTING, the driver's docstring.

## Tests

- R1: `test_land.py::test_in_process_sdlc_answers_as_the_script_does` (boundary),
  `::test_in_process_sdlc_gets_the_env_the_script_would`.
- R2: `::test_in_process_sdlc_runs_only_the_factorys_own_version`.
- R3: `::test_an_in_process_step_answers_in_the_loops_shapes`.
- R4: `::test_an_in_process_step_sees_the_loops_marker_and_leaves_no_state`.
- R5: `::test_every_module_cache_is_reset_or_named`, `::test_an_in_process_call_refuses_under_a_held_lock`.
- R6: `::test_the_boundary_set_is_named`.
- R7: `::test_a_script_process_outside_the_boundary_set_fails` (`portable`).
- R8: `::test_git_calls_leaves_out_an_in_process_call`, and the two git-bound tests unchanged.
- R9: the added assertion in `test_train.py::test_train_run_records_each_step`.
- R10, R11, R12: the Verification commands, cited in the build report.

## Rollback

Tests and docs only: `git revert` undoes all of it. Nothing is written outside the repo.

## Departures from the spec

- R5's refusal on an open `factory._GIT_MEMO` applies to the step stand-ins (R3), not to the
  `_sdlc` stand-in: `landing.cmd_land()` calls `_sdlc` inside its own memo by design, and the
  real `_sdlc` empties it (`_git_forget()`) and runs a child that shares no memo of the
  factory's. The `_sdlc` stand-in calls `_git_forget()` as the real one does. Raised as a
  `[default]` decision.
- R5's exemptions name every binding the scan finds (`factory` in each of the factory's bound
  modules, `sdlc` in each of core's) and `RETIRED_KEYS`, a constant table no code writes.
