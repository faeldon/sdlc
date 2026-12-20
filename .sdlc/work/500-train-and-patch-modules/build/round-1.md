The build is done. `train.py` and `patch_round.py` exist, `landing.py` keeps the landing, and the full gate passes: 7,486 tests passed, 69 skipped. Everything is uncommitted; HEAD is still `fd7f1961` and the register is untouched.

**What moved** (`plan.md` lists every name and where it went):
- **`train.py`, 2,344 lines:** the train, its run loop and `resolve`, cut whole with their comments. Every read of a name left behind is now `factory.landing.<name>`. The move also took 37 helpers only the train calls and five train-only constants: `LOCK_TRIES`, `LOCK_WAIT`, `UNMERGED`, `SED_BACKUPS`, `SYMLINK_MODE`.
- **`patch_round.py`, 579 lines:** R4's names, plus `_unlanded_shipped()`, which only `patch_offer()` calls. `cmd_patch` and `cmd_patch_verdicts` lost their `@memo_call`, because the loader wraps a module's commands instead (R1).
- **`landing.py`:** 5,751 → 3,477 lines. **`factory.py`:** 14,426 → 13,963 lines, plus the two loaders. The three `train` locals are renamed `found`, `placed` and `state` (R13).
- **Reaches:** `autopilot.py` (3 reaches), core's comments, the docs, `[review] sensitive`, the round gate, the heat indicator and the pins now point to the new modules.

**The tests** changed only in how they reach a moved name. R17's check confirms no `def test_` or `assert` line was loosened. Two reach forms beyond the spec's list:
- `test_land.py` had `L = factory.landing` aliases. In the seven functions that reach only the train through it, the alias now points at `factory.train`.
- `test_board.py`'s scan of the steps a landing records now reads all four factory files.

**Each requirement's broken run:**
- R1: I removed `_memo_commands(mod)` from `_load_train()`; `test_every_command_function_opens_the_memo` failed, naming `factory.train.cmd_train` and `cmd_resolve`.
- R2: I renamed `build_due` in `train.py`; `test_the_train_lives_in_train` failed: "train.py lacks ['build_due']".
- R3: I renamed `carried_fix` in `landing.py`; `test_the_landing_lives_in_landing` failed: "landing.py lacks".
- R4: I renamed `patch_amended` in `patch_round.py`; `test_the_patch_round_lives_in_patch_round` failed.
- R5: I renamed `factory.py`'s `_patch_cfg`; `test_the_patch_rounds_neighbours_stay` failed: "factory.py no longer defines".
- R6: `test_the_line_between_landing_and_its_modules_holds[train]` failed on the built code ("should move: ['_tree_changed']") until the function moved.
- R7: I added a copy of `STATE_FILES` to `train.py`; `test_no_name_is_defined_twice_across_the_split` failed.
- R8: I changed one of resolve's `_amend_record(` calls to `_land_commit(`; `test_the_train_and_the_patch_round_commit_nothing[train.py]` failed.
- R9: before the config edit, `test_the_landing_code_is_reviewed_in_depth` failed with depth `light` for `train.py`.
- R10: I changed resolve's `GIT_EDITOR` from `true` to `false`; `test_each_git_call_keeps_its_overrides` failed.
- R11: I dropped `train.py` from `_LANDING`; `test_every_trigger_path_exists` failed on its new assertion.
- R12: `test_heat_reads_every_factory_module` failed until `FILES` named both modules. `test_this_repos_rows_stay_under_the_evidence_limit` then failed at `TOP` 10 (23,775 bytes) and 9 (21,433).
- R13: `test_no_factory_function_shadows_a_new_module` failed on the three locals before the renames.
- R14: both docstring tests failed against placeholder docstrings, listing every missing rule.
- R15, R16, R17: proved by the three `checks.md` sections, which all pass through `sdlc.py accept 500`.

Each break was put back with Edit, and the same tests then passed (10 passed).

**Runs by name:** the 9 broken-run tests (10 passed, one is a second parameter); the module, heat, depth and round-gate files (237 passed); the 12 train and land tests (12 passed). Those 12 had failed in a background run while I was still editing `landing.py`: `inspect` read shifted lines, and the `L` aliases weren't fixed yet. Every one passes on the settled tree.

**`plan.md`** has a section on what the build found beyond the spec: `_tree_changed()`, the aliases, the board scan, `TOP`, R17's reading, `REVIEW.md` and the rewraps. **`notes.md`:** nothing left there.

**Decisions** (two are spec slips, two are calls I made within the spec's limits):
- DECISION: [default: spec] Move `_tree_changed()` to `train.py`, against the Design table, which kept it in `landing.py`? Going ahead with the move, since only the train calls it and R6's test fails while it stays.
  - OPTION: move it — R6 holds; the table is wrong about one helper
  - OPTION: keep it in `landing.py` — matches the table; R6's test needs an exemption
  - WHY: the spec says R6's tests decide the helpers it leaves unnamed
- DECISION: [default: spec] Let R17's check read parentheses like whitespace, and read `factory.patch_round.patch_unamended` and `patch_amended` as `factory.landing.<name>`? Going ahead with both.
  - OPTION: refine the reading — `ruff format` re-parenthesises a line whose reach changed length, and those two came from `landing.py`, not `factory.py`
  - OPTION: the spec's reading as written — fails on four unloosened lines
  - WHY: both are reach changes the spec's normalisation didn't foresee
- DECISION: [default: policy] Lower `TOP` in `.sdlc/function-heat.py` from 10 to 8? Going ahead with 8.
  - OPTION: 8 — the largest that passes; one under the bound, ~19 KB of the 20,000-byte limit
  - OPTION: 9 — fails at 21,433 bytes
  - WHY: the spec asks for the largest passing value, not below 8
- DECISION: [default: policy] Rewrap the lines a prefix pushed past 100 columns? Going ahead: five such lines, plus what `ruff format` rewrapped itself.
  - OPTION: rewrap — whitespace and line breaks only; no other change to a moved body
  - OPTION: ask before each — the Boundaries ask first for any edit beyond the prefixes
  - WHY: the gate's lint refuses those lines otherwise
- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 500
$ uv run --quiet --script scripts/sdlc.py accept 500
$ uv run --group dev pytest -q -p no:randomly tests/test_git_reads.py::test_every_command_function_opens_the_memo tests/test_modules.py::test_the_train_lives_in_train tests/test_modules.py::test_the_landing_lives_in_landing tests/test_modules.py::test_the_patch_round_lives_in_patch_round tests/test_modules.py::test_the_patch_rounds_neighbours_stay tests/test_modules.py::test_no_name_is_defined_twice_across_the_split tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_round_gate.py::test_every_trigger_path_exists
$ uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_function_heat.py tests/test_factory_depth.py::test_the_landing_code_is_reviewed_in_depth tests/test_round_gate.py
$ uv run --group dev pytest -q -p no:randomly tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names tests/test_train.py::test_the_loops_run_with_no_memo tests/test_land.py::test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack tests/test_land.py::test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_land.py::test_a_carried_fix_it_cant_vouch_for_is_none tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory
$ ! git grep -n "landing\.py" -- scripts/board.py scripts/factory_records.py scripts/retro.py
$ ! git grep -nE "landing and train|landing, land-check, train, resolve" -- docs README.md plugins AGENTS.md .sdlc/REVIEW.md
$ wc -l plugins/factory/scripts/landing.py plugins/factory/scripts/train.py plugins/factory/scripts/patch_round.py plugins/factory/scripts/factory.py
```
