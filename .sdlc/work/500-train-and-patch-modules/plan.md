---
id: 500
slug: train-and-patch-modules
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 500 — Move `landing.py`'s train and patch-round code into modules of their own · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/train.py` (new): the train, `cmd_resolve()` and its rebase, moved
  whole from `landing.py` with their comments, each reach of a name left in `landing.py` written
  `factory.landing.<name>`; a docstring holding R14's rules; `factory = None`.
- `plugins/factory/scripts/patch_round.py` (new): R4's names from `factory.py` (and
  `_unlanded_shipped()`, below) and `patch_unamended()`/`patch_amended()` from `landing.py`, each
  reach of a name left behind written `factory.<name>` / `factory.landing.<name>`; `cmd_patch` and
  `cmd_patch_verdicts` lose their `@memo_call` decorator, since `_memo_commands()` wraps a
  module's `cmd_*` as it is bound; a docstring holding R14's rules; `factory = None`.
- `plugins/factory/scripts/landing.py`: what moved removed; each reach of a moved name written
  `factory.train.<name>` / `factory.patch_round.<name>`; imports left unused removed; its
  docstring names both modules and no longer claims the train.
- `plugins/factory/scripts/factory.py`: `_load_train()` and `_load_patch_round()` beside
  `_load_landing()`; `_Names`' and `_load_landing()`'s docstrings; `landing.<train name>` becomes
  `train.<name>`; a bare patch name becomes `patch_round.<name>`; the three `train` locals renamed
  `found`, `placed` and `state` (R13).
- `plugins/factory/scripts/autopilot.py`: `factory.landing.train_running`, `RUN_UNDER_WAY` and
  `deploy_said` become `factory.train.<name>`.
- `.sdlc/config.toml`: `[review] sensitive` names `plugins/factory/scripts/train.py` (R9).
- `.sdlc/function-heat.py`: `FILES` names both modules; `TOP` lowered only if
  `test_function_heat.py` needs it (R12).
- `tests/test_modules.py`: `LANDING_NAMES` shrunk to R3's thirteen; `TRAIN_NAMES`, `PATCH_NAMES`,
  `PATCH_STAYS`; `PAIRS` rows and sibling lists; the load, bind, load-time, `sdlc.py` and
  `FACTORY_SCRIPTS` lists; the git-override rows keyed `train.py`; the new tests R2, R4–R8, R13,
  R14 name.
- `tests/test_git_reads.py` (the memo test's module list; `RUNNERS`/children rows if they name a
  moved function), `tests/round_gate.py` and `tests/test_round_gate.py` (R11),
  `tests/test_windows.py` (R12), `tests/test_factory_depth.py` (R9), `tests/test_board.py` (R10),
  `tests/test_train.py` and `tests/test_land.py` (R8's two guards read all three files).
- Tests that reach a moved name, changed in reach alone (R17): `test_train.py`, `test_land.py`,
  `test_board.py`, `test_prompts.py`, `test_autopilot.py`, `test_patch_round.py`,
  `test_factory_decisions.py`, `in_process.py`, `train_driver.py`, and any other the rewrite finds.
- Docs: `AGENTS.md`'s factory paragraph, `plugins/factory/README.md`, `docs/CONTRIBUTING.md`'s
  Layout; comments in `scripts/board.py`, `scripts/factory_records.py`, `scripts/retro.py` that
  call a moved name `landing.py`'s (R15).
- `.sdlc/work/500-train-and-patch-modules/checks.md` (new): R15, R16, R17's sections.

### Where each unnamed helper goes (R6's rule)

Computed from the call graph (a function moves when only moved code reads it, and no other
module reaches it in `landing.py`):

- **To `train.py`, beyond R2's names:** `_back_to`, `_bring_up_behind`, `_carry_fix`,
  `_change_checkouts`, `_clearance_now`, `_fix_of`, `_forged_reason`, `_fresh_round`,
  `_gate_reused`, `_log_train`, `_matching_attempt`, `_met_lock`, `_named_gate`, `_neither_side`,
  `_persons_impacts`, `_put_back`, `_read_builds`, `_read_gates`, `_record_ejection`, `_replayed`,
  `_reusable_build`, `_reuse_build`, `_reuse_gate`, `_reused_attempts`, `_round_sources`,
  `_run_retried`, `_sed_backups`, `_settle_counter`, `_stack_matches`, `_stacked`,
  `_stacked_now`, `_staged`, `_stray`, `_ungated`, `_worktree_print`, `_write_resolution`,
  `drop_entries`, and `_tree_changed`: the spec's table kept it in `landing.py`, but only the
  train's reading calls it, and R6's test (which decides the unnamed helpers) failed on it until
  it moved.
- **Constants with them:** the spec's list, and the train-only blocks it leaves unnamed:
  `LOCK_TRIES` with `LOCK_WAIT` (one comment), `UNMERGED`, `SED_BACKUPS`, `SYMLINK_MODE`.
- **Stay in `landing.py`, reached by the train as `factory.landing.<name>`:** `_amend_plain`,
  `_amend_record`, `_behind_base`, `_checks_now`, `_git_run`, `_is_ancestor`, `_land_readiness`,
  `_land_refused`, `_stage`, `_status_entries`, `_train_cleared`, `_tree_changed`,
  `_write_train_record`, `_z_listing`, `checks_clearance`, `checks_sha`, `land_verdict`,
  `open_findings`, `read_impact`, `GIT_LOCK_RE`; also `persons_impact`, `register_only` and
  `_train_followed`, which only the landing reads. `_train_cleared` and `_write_train_record`
  stay because `land` and `land --close` call them.
- **The landing reaches in `train.py`, all named:** `_train_fail`, `_train_took_part`,
  `build_due`, `train_live`, `train_names`, `train_record`, `write_train`, `LAND_FIX_CARRIED`.
- **To `patch_round.py`, beyond R4's names:** `_unlanded_shipped`, which only `patch_offer()`
  calls. Every patch constant stays in `factory.py` (R5).

### What the build found beyond the spec's lists

- Tests reached moved names two ways the spec didn't list: `test_land.py`'s local alias
  `L = factory.landing`, repointed to `factory.train` in the seven functions that reach only the
  train through it (their few landing reaches spelled `factory.landing.<name>`), and
  `test_board.py`'s scan of the steps a landing records, which reads all four factory files now.
- R17's check reads parentheses as it reads whitespace (`ruff format` moves them when a reach
  makes a line longer or shorter), and reads `factory.patch_round.patch_unamended` and
  `patch_amended` as `factory.landing.<name>`, since they came from `landing.py`, not
  `factory.py`.
- `TOP` in `.sdlc/function-heat.py` is 8: 9 still left the widest output at 21,433 bytes, over
  the 20,000 limit.
- `.sdlc/REVIEW.md`'s list of the factory files that parse an agent's reply names
  `patch_round.py`, which now holds `patch_verdicts()`.
- Lines a prefix pushed past 100 columns were rewrapped, with no other edit to a moved body.

## Work order

1. **The train.** Add to `tests/test_modules.py` the train's rows and tests (R1, R2, R3, R6, R7,
   R8, R13, R14 for `train.py`), and see them fail on the missing file. Move the code with a
   one-off AST rewrite: it cuts each top-level statement with the comments above it, and prefixes
   only global reads (local names and comprehension targets are scoped out). Then rewrite the
   reaches in `factory.py`, `autopilot.py` and the tests, and rename the three `train` locals.
   Rekey the pins (R10), the round gate (R11), the lists (R12) and `[review] sensitive` (R9).
   Run the module tests, then `test_train.py`, `test_land.py`, `test_board.py` and
   `test_autopilot.py` by name.
2. **The patch round.** Add its rows and tests (R1, R4, R5, R6, R7, R8, R14 for
   `patch_round.py`), and see them fail. Move it the same way, and rewrite the reaches in
   `landing.py`, `train.py`, `factory.py` and the tests. Run `test_patch_round.py`,
   `test_factory_decisions.py`, `test_prompts.py` and the module tests.
3. **Docs and checks.** Docstrings, AGENTS.md, the README, CONTRIBUTING.md, the comments in core,
   then `checks.md` (R15, R16, R17) and the heat indicator (R12). Finish with the full `check`.

## Tests

- R1: the parametrised load, bind, load-time and `sdlc.py` tests, each with a row for both modules;
  `test_every_command_function_opens_the_memo` names both.
- R2, R3, R4, R5: `test_the_train_lives_in_train`, `test_the_landing_lives_in_landing`,
  `test_the_patch_round_lives_in_patch_round`, `test_the_patch_rounds_neighbours_stay`,
  `test_patch_round_defines_no_constant`.
- R6: `PAIRS`' two new rows; `test_the_line_between_landing_and_its_modules_holds`.
- R7: `test_no_name_is_defined_twice_across_the_split`.
- R8: `test_the_train_and_the_patch_round_commit_nothing`;
  `test_landing_starts_git_only_through_its_runner` and
  `test_every_landing_call_to_an_own_script_command_is_pinned`, each reading all three files.
- R9: `test_the_landing_code_is_reviewed_in_depth` lists `train.py`.
- R10: the board pins, `test_landed_tip_is_the_factorys`, and the git-override tests.
- R11: `test_round_gate.py`'s two tests and its new assertion.
- R12: `test_windows.py` over both modules; `test_every_host_command_gets_child_env`;
  `test_function_heat.py`.
- R13: `test_no_factory_function_shadows_a_new_module`.
- R14: the two docstring tests.
- R15, R16, R17: `checks.md`'s three sections; R17 also needs the full `check` green.

## Rollback

`git revert` of the change's commit puts every line back where it was. Nothing outside the repo
is written: no state file, lock, env or record name changes. A `train --run` under way when this
lands keeps the old code in memory and starts each later step through the new `factory.py`,
whose commands and JSON are the same (spec, *Two versions in one run*).
