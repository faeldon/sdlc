I've built all ten requirements, uncommitted. The full gate passed (7605 passed, 69 skipped), and both `checks.md` checks pass through `sdlc.py accept 515`.

## Slices built

1. **One untracked-path reader (R1, R3, R4).** `landing._all_untracked_outside()` is now `landing.untracked_outside(entries, root, own)`. The body is the same; the exempt folder is now an argument. Its docstring says why the gate and the landing exempt different folders. `_untracked_outside()`, which only a test called, is deleted. `_ship_args()`, `_amend_record()` and `_amend_patch()` all call the new reader with the change's own folder.
2. **The gate counts through it (R2, R4).** `factory._unseen_paths()` is deleted. The gate's `Untracked:` count is now `landing.untracked_outside(landing._status_entries(root) or [], root, root / work_rel(root))`.
3. **`capped_park` (R5).** `parking.capped_park()` is deleted. `park_now()`, `_park_state()` and `_agent_park()` now call `factory.run_records.capped_park(park, cfg["park"]["deadline"])`.
4. **`shown_items` (R6).** The landing's copy is now `landing.decision_shown(folder)`, a strict UTF-8 read handed to `run_records.shown_items()`. Its two callers use it.
5. **`resolved_files` (R7).** The landing's copy is now `landing.conflicts_resolved(folder)`, which reads `run_records.CONFLICTS`. `resolution_signals()` calls it.
6. **`_terms` (R8).** `factory._terms()` is now `factory._main_terms(root)`: it finds the main checkout, then calls `run_records._terms()`. `_defused()` and `forbidden_lines()` call it.
7. **`KEPT_APART` and the docs (R9, R10).** `KEPT_APART` holds the five pairs with the spec's reasons and new comment. I rewrote the docstrings R10 names in `run_records.py`, `parking.py`, `run_state.py`, `landing.py` and `factory.py`, plus line 213 of `CONTRIBUTING.md`. `checks.md` has both sections.

## Tests added or changed, and each requirement's broken run

- **New:** `test_one_reader_lists_the_untracked_paths_outside_a_change` (R1; the symlink case moved into it) and `test_the_gate_counts_untracked_paths_as_the_landing_reads_them` (R2).
- **Rewritten:** `test_ship_args_and_the_fix_share_one_untracked_list` (R3), sharing a new `_ignoring_base()` helper.
- **Retired:** `test_both_park_caps_cut_a_record_alike`, and the `shown_items` self-comparison in `test_look_readers_are_the_factorys`.
- **Pointed at the new names:** the `decision_shown` test and the `conflicts_resolved` test.

The broken runs, one per requirement:

- **R1:** I dropped the `STATE_FILES` exemption from `untracked_outside()`. `test_one_reader_lists_the_untracked_paths_outside_a_change` went red on its assertion, with `.sdlc/last-id` listed.
- **R2:** I passed the change's own `folder` instead of `root / work_rel(root)` in the gate. `test_the_gate_counts_untracked_paths_as_the_landing_reads_them` went red on `assert 2 == 1`. This test passed against the old `_unseen_paths()` too, as the plan expected, so this broken run is what proves it.
- **R3:** I passed `root` instead of `folder` in `_ship_args()`. `test_land_without_a_snapshot_refuses_an_untracked_path` went red: the folder's own build files were named as strays.
- **R4:**
  - I added a stub `untracked_outside` to `factory.py`, and `test_the_landing_lives_in_landing` went red ("factory.py still defines ['untracked_outside']").
  - The deletions are proved by `checks.md` `## The copied readers are gone`.
- **R5:** I passed `10**6` minutes instead of the config's deadline in `_park_state()`. `test_a_forged_park_never_waits` went red on a `KeyError: 'way'`. That is a failure of behaviour, not of the assertion line: `verdicts` answered a wait where the cut gives a stop.
- **R6:** I cut `decision_shown()`'s read to its first line. `test_shown_lines_read_in_every_shape` went red: `[]` against the four notes.
- **R7:** I cut `conflicts_resolved()`'s read to 40 characters. `test_the_landings_resolutions_are_the_ones_sdlc_reads` went red: `[]` against the three paths.
- **R8:** I had `_main_terms()` read `root` instead of the main checkout. `test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder` went red: the term was filed unmasked.
- **R9:** I put a stub `capped_park` back in `parking.py`. `test_no_record_reader_is_defined_twice` went red ("defined in run_records.py and again in a factory script: [('parking.py', 'capped_park')]").
- **R10:** proved by the `checks.md` check `## No doc names a removed reader`.

Every break was put back with Edit, and each test was run green again. The last serial run of all the named tests gave 77 passed.

## Where I departed from the spec

- **`_status_entries` added to `LANDING_NAMES`.** The spec said `test_the_line_between_landing_and_its_modules_holds` would not flag the new reach. But `test_the_line_between_script_and_module_holds[landing]` failed on `_status_entries`, which `factory.py` now reaches. The spec's design says the gate reaches it "as it already reaches `landing._unlanded`", and `_unlanded` is listed there, so I listed `_status_entries` with it.
- **`capped_park` removed from `PARKING_NAMES`**, because `parking.py` no longer defines it.
- **The `_terms` pattern in the docs check is tighter than the spec's.** I changed `factory\.py.s` to ``factory\.py`?.s ...\(``. Run against the base's `run_records.py`, the spec's version doesn't match the `` `factory.py`'s `_terms()` `` docstring it is meant to catch, and the tighter one does.

`plan.md` records both test-list edits. `notes.md` has nothing left in it.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check plugins/factory/scripts scripts/run_records.py tests/test_land.py tests/test_factory_gate.py tests/test_modules.py tests/test_factory_decisions.py && uv run --group dev ruff format --check plugins/factory/scripts scripts/run_records.py tests/test_land.py tests/test_factory_gate.py tests/test_modules.py tests/test_factory_decisions.py
$ uv run --quiet --script scripts/sdlc.py accept 515
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 515
$ ! git grep -nE "nine (pairs|names)|KEPT_APART.{0,40}(nine|9)" -- AGENTS.md README.md docs plugins/factory/README.md scripts plugins/factory/scripts
$ uv run --group dev pytest -q tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_land.py::test_land_commits_the_builds_new_file_and_refuses_a_stray tests/test_land.py::test_land_without_a_snapshot_refuses_an_untracked_path tests/test_land.py::test_a_landing_leaves_out_what_the_base_ignores tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit tests/test_train.py::test_a_relanded_close_never_commits_a_staged_stray tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_factory_gate.py::test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder tests/test_factory_park.py tests/test_factory_decisions.py::test_shown_lines_read_in_every_shape tests/test_land.py::test_shown_notes_are_asked_shown_and_committed tests/test_land.py::test_the_landings_resolutions_are_the_ones_sdlc_reads tests/test_modules.py::test_no_record_reader_is_defined_twice tests/test_modules.py::test_the_landing_lives_in_landing tests/test_modules.py::test_look_readers_are_the_factorys tests/test_modules.py::test_the_line_between_script_and_module_holds
```
