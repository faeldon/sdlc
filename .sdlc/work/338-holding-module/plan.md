---
id: 338
slug: holding-module
kind: plan
created: 2026-12-11
updated: 2026-12-11
---

# 338 — The factory's hold and wait code has its own module · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/holding.py` (new): the 29 functions of spec R1, moved as they are, in
  `factory.py`'s order, every name that stays reached as `factory.<name>`; a docstring that is the
  hold's contract (R8); `factory = None`, no constant (R4); imports `keyword`, `re`, `time`, `Path`.
- `plugins/factory/scripts/factory.py`: the 29 functions cut out; `_load_holding()` and
  `holding = _load_holding()` beside `_load_parking()`; the callers (`_start_out()`, `cmd_start()`,
  `build_preview()`, `seed_preview()`, `cmd_seed_start()`, `gate_dependents()`, `cli_hold()`) call
  `holding.<name>`; `import keyword` removed; `_Names`' docstring names `holding.py`; the section
  comment above `HELD` cut to a line pointing to `holding.py`. Every constant stays where it is.
- `plugins/factory/scripts/landing.py`: `released_by()`'s five reads become
  `factory.holding.<name>` (R7). Nothing else.
- `tests/test_factory.py` → `tests/test_holding.py` (`git mv`): moved names reached as
  `factory.holding.<name>`, the `_pause` stand-in on `factory.holding` (R6).
- `tests/test_factory_seed.py`, `tests/test_land.py`: moved names reached as
  `factory.holding.<name>`.
- `tests/test_modules.py`: `HOLDING_PY`, `HOLDING_NAMES`, `HOLD_STAYS`; a `holding` entry in
  `PAIRS` and each parametrised list; `holding.py` among every factory pair's siblings and in
  `FACTORY_SCRIPTS`; the new tests of R1, R3, R4, R6, R8 and R9; the pinned-copy tests reach
  `factory.holding.held`, `held_approves`, `dep_states`.
- `tests/test_windows.py` `SCRIPTS` and `.sdlc/function-heat.py` `FILES`: the new path (R10).
  With a ninth file the heat rows at their widest passed `EVIDENCE_LIMIT`; per D1, `TOP` goes
  from 12 to 11.
- `AGENTS.md` (*The factory*) and `plugins/factory/README.md` (beside the parking paragraph):
  name `holding.py` (R9).
- `.sdlc/work/338-holding-module/notes.md`: `factory.py`'s line count before and after.

Reused, not re-derived: `_load_parking()`'s shape for the loader, `_Names`, the parking tests in
`tests/test_modules.py` as the model for every new test.

## Work order

1. **The pins, red.** Add `HOLDING_PY`, `HOLDING_NAMES`, `HOLD_STAYS` and every R1–R6, R8, R9
   entry and test to `tests/test_modules.py`, R10's paths to `SCRIPTS`/`FILES`; run them by name:
   they fail because `holding.py` doesn't exist (R10's because the file is missing).
2. **The move, green.** Cut the functions from `factory.py` into `holding.py` with a one-off
   script outside the repo (ast ranges; a bare read of a name that stays becomes `factory.<name>`;
   a caller left in `factory.py` reads `holding.<name>`), then the loader, `landing.py`'s five
   reads, the docstrings, ruff format. Run `test_modules.py`'s holding tests by name: green.
3. **The tests follow.** `git mv tests/test_factory.py tests/test_holding.py`; moved names
   reached as `factory.holding.<name>` there and in `test_factory_seed.py`, `test_land.py`,
   `test_modules.py`. Run those four files, `test_windows.py` and `test_function_heat.py`.
4. **The docs.** `AGENTS.md`, the README; R9's test by name. Notes with the line counts.
5. A full gate through `factory.py check 338`.

## Tests

- R1: `test_the_named_code_lives_in_its_module[holding]`, `test_the_hold_lives_in_holding`.
- R2: `test_the_line_between_script_and_module_holds[holding]` (and every factory pair, with
  `holding.py` as a sibling).
- R3: `test_the_hold_command_stays_a_factory_command`.
- R4: `test_holding_defines_no_constant`, `test_the_hold_records_names_stay_pinned`.
- R5: `test_the_modules_are_loaded_by_path[holding]`, `test_the_modules_are_bound_live`,
  `test_the_modules_read_nothing_while_loading[holding]`,
  `test_the_factory_never_loads_sdlc_py[holding.py]`, `test_every_host_command_gets_child_env`.
- R6: every test in `tests/test_holding.py`, `test_factory_seed.py`, `test_land.py`,
  `test_modules.py` passes; `test_the_hold_lives_in_holding` checks the rename.
- R7: `test_a_close_reports_the_holds_it_released`,
  `test_the_line_between_script_and_module_holds[landing]`.
- R8: `test_the_holding_docstring_holds_the_rules`.
- R9: `test_the_docs_point_to_the_holding_module`.
- R10: `test_every_script_is_a_windows_script`, `test_heat_reads_every_factory_module`,
  `test_this_repos_rows_stay_under_the_evidence_limit`.
- R11: `./check.sh`, through `factory.py check 338`.

## Rollback

`git revert` undoes all of it: the change writes no data, publishes nothing and renames no record
or command. The heat indicator reads the moved functions under `holding.py::<name>` from the next
retrospective; a revert puts them back under `factory.py::` with no other step.
