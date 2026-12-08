---
id: 312
slug: split-sdlc-py
kind: plan
created: 2026-12-07
updated: 2026-12-08
---

# 312 — sdlc.py's self-contained jobs move into modules of their own · plan

> Written after reading `scripts/sdlc.py`'s three blocks (`# --- updates`, `# --- CI on the base
> branch`, the upstream block up to `cli_upstream`), `closing.py`'s loader and header, and the
> tests that read source (`tests/test_modules.py`, `test_windows.py`, `test_sdlc.py`,
> `test_work_folder.py`).

## Files to change

- `scripts/updates.py` (new): R1's names, moved unchanged but for `sdlc.<name>` reads of what
  stays (`_ledger_dir`, `plugin_version`, `_older`, `_semver`, `SEMVER_RE`, `setup_nudge`,
  `_checked_now`, the install readers and their constants). Docstring from the block's comment,
  plus the line and the binding (R11).
- `scripts/ci_reading.py` (new): R2's names; reads `sdlc._ledger_dir`, `sdlc._git`,
  `sdlc.tracker`, `sdlc._checked_now`.
- `scripts/upstream.py` (new): R3's names; `UPSTREAM_COMMON` without `DEFAULT_TRUNK`, which
  `host_specifics()`'s `add()` joins when it runs (R4); the lock as `sdlc.closing._main_lock`.
- `scripts/sdlc.py`: the three blocks go; the install readers (`release_source`, `in_place`,
  `parse_installs`, `plugin_installs`, `most_specific`, `_scope_rank`, `SCOPE_ORDER`,
  `UPDATE_PLUGINS`, `UPDATE_MARKETPLACE`, `UPDATE_TIMEOUT`) and `_checked_now()` stay under a
  comment of their own (both new modules call `_checked_now()`, so R6's rule keeps it); three
  loaders beside `_load_closing()`; call sites become `updates.<name>`, `ci_reading.<name>`,
  `upstream.<name>`; `cli_update` and `cli_upstream` stay. Imports the moved code alone used go.
- `tests/test_update.py`, `tests/test_base_ci.py`, `tests/test_upstream.py`: references only
  (`sdlc.<moved>` → `sdlc.updates.<moved>` …), R7.
- `tests/test_modules.py`: the three name sets, `SHARED_UPDATE_NAMES`, the modules in the
  parametrized tests and `PAIRS` (and in `closing`'s siblings), and the new tests for R1, R4, R11,
  R12.
- `tests/test_windows.py`: `SCRIPTS` gains the three; `test_every_core_module_is_a_windows_script`.
- `tests/test_sdlc.py`, `tests/test_work_folder.py`: `CORE` gains the three;
  `test_the_source_guards_reach_the_new_modules` in `test_sdlc.py` (it imports `_work_paths`
  from `test_work_folder`, as `test_evidence_record.py` imports from `test_prompts`).
- `AGENTS.md`: *Modules loaded by path* names the three; `check_update()` and
  `upstream_tracker()` reworded to name their module.
- `docs/CONTRIBUTING.md`: a Layout row per module.
- `.sdlc/work/312-split-sdlc-py/notes.md`: R13's figure.

## Work order

1. **The tests first.** Add the name sets, the parameters and the new tests in
   `test_modules.py`, `test_windows.py`, `test_sdlc.py`, `test_work_folder.py`; run them and see
   them fail for the missing modules.
2. **CI reading** (smallest, one shared helper): create `ci_reading.py`, its loader, the call
   sites in `preflight`, ship's question and `status`; update `test_base_ci.py`'s references; run
   `test_base_ci.py` and the `ci_reading` parameters.
3. **Updates**: create `updates.py`, keep the install readers in `sdlc.py`; `status` and
   `cli_update` call into it; update `test_update.py`; run it and the `updates` parameters.
4. **Upstream**: create `upstream.py`; intake and `cli_upstream`; update `test_upstream.py`; run
   it and the `upstream` parameters, and R4's test.
5. **Docs**: AGENTS.md and CONTRIBUTING.md; run `test_the_docs_point_to_the_new_modules` and
   `test_agents_md_names_every_state_write_and_factory_read`.
6. ruff, then the full gate through `factory.py check 312`; then the Verification commands for
   R7, R8, R13, R14; the figure into `notes.md`.

As built: steps 2–4 ran as one move, cut by a one-off script that takes each named top-level
statement (with the comment above it) out of `sdlc.py` and reads every name left there as
`sdlc.<name>` by the AST, then reviewed by hand; the tests of step 1 were red before it and green
after. R13 and R14 are also acceptance checks in `checks.md`, for the landing.

## Tests

- R1–R3: `test_the_named_code_lives_in_its_module[updates|ci_reading|upstream]`;
  `test_the_update_check_lives_in_updates` (shared readers stay).
- R4: `test_the_default_branch_is_still_a_common_name` (in `test_modules.py`, so the behaviour
  suites' diff stays references only).
- R5: `test_the_modules_are_loaded_by_path`, `test_the_modules_are_bound_live`,
  `test_the_modules_read_nothing_while_loading`, each with the new modules.
- R6: `test_the_line_between_script_and_module_holds[updates|ci_reading|upstream]`.
- R7: `tests/test_update.py`, `test_base_ci.py`, `test_upstream.py`; the spec's R7 diff pipeline.
- R8: the spec's two commands.
- R9: `test_every_core_module_is_a_windows_script`, and `SCRIPTS`' parameters.
- R10: `CORE`'s parameters, `test_the_source_guards_reach_the_new_modules`.
- R11: the three `test_the_*_docstring_holds_the_rules`.
- R12: `test_the_docs_point_to_the_new_modules`, `test_agents_md_names_every_state_write_and_factory_read`.
- R13, R14: the spec's Verification commands, run and cited.

## Rollback

`git revert` of the change's commit undoes all of it. Nothing is written outside the repo: the
caches and the upstream record keep their names and formats in the git common dir, so a reverted
script reads what the new one wrote.
