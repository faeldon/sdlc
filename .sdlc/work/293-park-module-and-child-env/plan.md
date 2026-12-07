---
id: 293
slug: park-module-and-child-env
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 293 — The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env · plan

> Written after reading `factory.py`'s park (~778, ~4789–5230), readiness (~7298–7350), env
> (`share_env` ~4767, `agent_env` ~6137) and its five host or agent call sites, `run_state.py`'s
> shape, and every test that names a moved function.

## Files to change

- `plugins/factory/scripts/parking.py` (new): docstring contract (R11), `factory = None`, and
  moved verbatim with `factory.<name>` for what stays: `_park`, `busy_of`, `_until`, `park_fields`,
  `park_text`, `read_park`, `capped_park`, `park_now`, `busy_line`, `_gate_busy`, `_pause`,
  `cmd_park`, `_waits`, `cmd_ready`, `ready`.
- `plugins/factory/scripts/factory.py`: drop those definitions; keep every constant, `_clock`,
  `_stamp_time`, `_stamp_of`, `cli_park`, `cli_ready` (now calling `parking.cmd_park`/
  `parking.cmd_ready`); callers `load_config` (`parking._park`), `start` (`parking.park_now`),
  `cmd_check` and `cmd_gate` (`parking.busy_of`, `parking.busy_line`, `parking._gate_busy`); add
  `_load_parking()` beside `_load_run_state()`; replace `share_env`/`agent_env` with `child_env()`
  and pass it at `_run_check`, `_claude`, `_run_setup`, `_serve`, `shots`; update `_Names`'s
  docstring and the `SDLC_CPUS` comment.
- `plugins/factory/scripts/run_state.py`: `factory.read_park`/`factory.capped_park` become
  `factory.parking.<name>`; its docstring names the module.
- `plugins/factory/scripts/landing.py`: two `factory.ready(...)` become `factory.parking.ready(...)`.
- `tests/test_modules.py`: `PARKING_PY`, `PARKING_NAMES`, the `parking` params and PAIRS row,
  `PARKING_PY` in every factory row's siblings, the bound-live line, the three park pins through
  `factory.parking`, and the new tests of R1, R4, R5, R8 (`test_one_env_builder`), R9, R11, R12.
- `tests/test_autopilot.py`: `test_child_env_drops_the_markers_and_sets_the_share` (new);
  `test_take_markers_…` and `test_an_agent_session_gets_the_share` assert through `child_env`.
- `tests/test_factory_seed.py`: `test_setup_sees_no_marker_and_no_share` (new), beside the
  worktree-setup tests; `tests/test_factory_gate.py`: `test_check_sees_no_marker` (new).
- `tests/test_factory_park.py`, `test_factory_gate.py`, `test_factory_decisions.py`,
  `test_autopilot.py`, `test_train.py`, `test_board.py`, `test_hand_gate.py`: moved names reached
  as `factory.parking.<name>`; `_pause`'s stand-in on `factory.parking`, and `ready`'s in
  `test_autopilot.py::test_every_signal_has_a_kind` too. `test_take_markers_…` drops its unused
  `tmp_path` (`test_suite_shape.py`), keeping its name.
- `.sdlc/work/293-park-module-and-child-env/checks.md` (new): R7's two acceptance checks.
- `tests/test_windows.py`: `parking.py` in `SCRIPTS`; `test_every_factory_module_is_a_windows_script`.
- `plugins/factory/README.md`: *Mechanism* paragraph for `scripts/parking.py`; the park bullet
  trimmed to what a host sets and prints, pointing at the docstring.
- `AGENTS.md`: the factory paragraph names `parking.py` and `child_env()`.

## Work order

1. **One env builder (R8–R10).** Red: the new `child_env` test, `test_one_env_builder`,
   `test_every_host_command_gets_child_env`, and the setup/check marker tests. Green: `child_env`,
   the five call sites, `share_env`/`agent_env` removed, the two existing env tests moved onto it.
2. **The parking module (R1–R7, R11, R13).** Red: the `parking` params and new tests in
   `test_modules.py`, `test_windows.py`'s. Green: create `parking.py`, delete from `factory.py`,
   loader, callers in `factory.py`, `run_state.py`, `landing.py`, and the tests' paths to moved
   names. Then the park, gate, ready, board and hand-gate tests by file.
3. **Docs (R12).** Red: `test_the_docs_point_to_the_parking_module`. Green: README and AGENTS.md.
4. `checks.md` for R7, and the full gate through `factory.py check 293`.

## Tests

- R1: `test_the_named_code_lives_in_its_module[parking]`, `test_the_park_and_readiness_live_in_parking`.
- R2: `parking` params of the loaded-by-path, read-nothing-while-loading, never-loads-sdlc tests;
  `test_the_modules_are_bound_live`.
- R3: `test_the_line_between_script_and_module_holds[parking]` and the siblings on other rows.
- R4: `test_parking_defines_no_constant`, `test_the_park_records_names_stay_pinned`.
- R5: `test_park_and_ready_stay_factory_commands`.
- R6: the existing tests named in the spec, unchanged in what they assert.
- R7: an acceptance check in `checks.md` (no test deleted or skipped against the base branch).
- R8: `test_child_env_drops_the_markers_and_sets_the_share`, `test_one_env_builder`,
  `test_take_markers_moves_both_markers_out_of_the_env`.
- R9: `test_every_host_command_gets_child_env`.
- R10: `test_setup_sees_no_marker_and_no_share`, `test_check_sees_no_marker`, and
  `test_every_host_command_gets_child_env`'s count of `child_env()`'s arguments: one in
  `_run_check` and `_claude`, none in `_run_setup`, `_serve` and `shots`.
- R11: `test_the_parking_docstring_holds_the_rules`.
- R12: `test_the_docs_point_to_the_parking_module`.
- R13: `test_every_factory_module_is_a_windows_script` and the Windows rule tests over `SCRIPTS`.

## Rollback

`git revert` undoes all of it: the change writes no data, no state file and no record shape, and
renames no command, argument or file a host reads. Nothing outside the repo to undo.
