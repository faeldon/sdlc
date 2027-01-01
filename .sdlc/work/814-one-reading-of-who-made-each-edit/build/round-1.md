# Round 1: one module now says which patch round made each edit

The new module `plugins/factory/scripts/round_edits.py` is the only reader of which round made each edit. The landing, the train and the patch round all ask it. The full gate passed through `factory.py check 814`, and no code has changed since. Both acceptance checks pass. Nothing is committed or staged.

## Slices built

1. **The module (R1, R2).** `round_owners()`, `put_back_owners()`, `unmade_edits()`, `_landed_put_back()`, `_tree_paths()` and `_gone_unmade()` moved out of `landing.py`. The new `_end_tree()` reads a `STOP-TREE:` or an `ASIDE-TREE:`, and the new `round_paths()` gives one round's paths. `factory.py` loads and binds the module like `patch_round.py`. The module defines no constant and only reads.
2. **One rule for both landings (R3–R7).**
   - A set-aside round now hands its edits to the next done round, as a stopped round does.
   - A stopped round with no `STOP-TREE:` hands on nothing, whatever its snapshot names.
   - A file listed as `UNTRACKED:` when a round opened is none of that round's, unless an earlier round made it or the build's snapshot names it (before the landing commit is made).
   - A done round recorded with no `DONE-TREE:` doesn't own an untracked file its snapshot doesn't name.
   - A path two rounds made goes to the later one, now for rounds without end trees too.
3. **One reading per landing step (R8, R10).**
   - At `stage: test`, `_land_step()` reads the rounds once and hands that reading to `_ship_args()` and `_patch_plan()`. The rerun after a failed commit hands it to `_ship_args()`.
   - Removed: `_patch_strays()`, `_patch_wrote()`, `patch_snapshot()`, `PATCH_STRAYS`, `_amend_patch()`'s check of the `UNTRACKED:` list, and the two `plain = PATCH_STRAYS` lines.
4. **Train and patch round (R11, R12).** `train._shared_paths()` now uses `round_paths()`. `_train_reading()` and `patch_round._unmade_named()` now call `factory.round_edits.*`.
5. **The guard (R13).** `test_one_module_says_which_round_made_each_edit`, plus a scratch-module test that shows the scan finds a new reader. Besides the spec's seven listed functions, the scan found three that compare trees for other reasons: `factory._check_stale`, `factory.deleted_sides` and `train._matching_attempt`. Each is listed with why.
6. **Lists the gate found missing the module.** The module was added to `tests/test_windows.py`'s script list, `.sdlc/function-heat.py`'s `FILES`, and the landing triggers in `tests/round_gate.py`. With the last one, a change to the module brings the landing tests back at round time.
7. **Docs.** The factory README's *Mechanism*, a row in CONTRIBUTING's *Layout*, `[review] sensitive` in `.sdlc/config.toml`, and `untracked_outside()`'s docstring, which named `_amend_patch()` as a caller.

## Tests, and each requirement's broken run

New tests:
- In `test_land_base.py`:
  - `test_a_rounds_file_is_read_the_same_at_either_landing`, over 6 round kinds, with both landings in each case.
  - `test_a_set_aside_rounds_file_put_back_otherwise_is_refused`.
  - `test_a_file_there_before_a_round_opened_is_none_of_its`, untouched and changed.
  - `test_an_untracked_file_after_a_treeless_round_is_refused`.
  - `test_a_first_landing_reads_the_rounds_once`.
  - `test_a_stopped_rounds_tree_alone_hands_its_file_on`.
- In `test_train_patch.py`: `test_a_pair_compares_a_done_round_by_what_it_made`.
- In `test_modules.py`: the no-constant, docstring and guard tests.

Each code break below was made with Edit, its test was run by name, and the code was put back:
- **R1:** adding `BROKEN = 1` at the top of the module made `test_round_edits_defines_no_constant` fail on its assertion.
- **R2:** adding a `factory.landing._stage()` call in `_end_tree()` made `test_the_train_and_the_patch_round_commit_nothing[round_edits.py]` fail.
- **R3:** disabling the later-round rule made `test_an_amend_cut_short_takes_in_the_same_edits_on_its_rerun` fail. `test_a_path_a_later_round_changed_lands_with_that_round` stayed green under that break, because its path lands in `after` and never reaches the rule.
- **R4:** removing `ASIDE-TREE:` from `_end_tree()` made `[aside]` fail: the landing was refused instead of committed.
- **R5:** dropping the check that the next round opened on the edit unchanged made `test_a_set_aside_rounds_file_put_back_otherwise_is_refused` fail: it committed.
- **R6:** emptying the `UNTRACKED:` exclusion made the `[changed]` case fail, with `scratch.txt` owned.
- **R7:** skipping the snapshot check made `test_an_untracked_file_after_a_treeless_round_is_refused` fail, with `new.txt` owned.
- **R8:** giving `_patch_plan()` its own reading made `test_a_first_landing_reads_the_rounds_once` fail with 2 calls.
- **R9:** removing `STOP-TREE:` from `_end_tree()` made `test_a_stopped_rounds_tree_alone_hands_its_file_on` fail: the landing was refused.
- **R11:** sending done rounds back to the live diff made `test_a_pair_compares_a_done_round_by_what_it_made` fail: it named `patch-end`, not `patch-aside`.
- **R12:** pointing `_unmade_named()` back at `factory.landing.put_back_owners` made `test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree[edit]` fail, on the missing name, which is the check R12 states.
- **R13:** an unused `patch_path(..., "snapshot")` in `landing._patch_item` made the guard fail, naming `landing._patch_item`.
- **R10 and R14:** `checks.md`'s *Retired readers* and *The module is reviewed in depth and named* prove these. Both passed through `sdlc.py accept 814`.

Two deviations from the spec:
- R5's second new test, a stop with a snapshot and no `STOP-TREE:`, is the `[stop-treeless]` case of the R4 test, with the exact refusal text asserted on both landings.
- R11's test calls `_pair_step()` directly, with `_round_step` stubbed to "done". The paired-train fixtures live in `test_train_marshal.py`, and building a real pair there would have cost a long driven train.

Existing tests: changed only where the spec allows. Calls now go to `factory.round_edits.*`. R9's test strips `STOP-TREE:`, and R14's test drops its `patch_snapshot()` assertion. One test passes the new `owners` argument to `_ship_args()`. `test_stage_lifecycle.py` names `round_edits._landed_put_back`.

`plan.md` is still the unfilled scaffold; I wrote no plan. `notes.md` holds two unticked lines: a stale "eight others" in `_factory_beside()`'s docstring, and the line count. The spec's Verification asks for fewer lines in `landing.py`, `train.py` and the module together than before. They hold 10,412 against 10,369, 43 more, of which 36 are the module's docstring. Without it they are about even.

- DECISION: [default: policy] Cut the heat indicator's per-file rows (`TOP` in `.sdlc/function-heat.py`) from 7 to 6 so the new file fits the retrospective's evidence limit. Going ahead with 6 unless told otherwise.
  - OPTION: 6 — its own comment says to cut it this way, and every module stays in the heat reading; each file shows one fewer hot function
  - OPTION: leave `round_edits.py` out of `FILES` — 7 rows stay; `test_heat_reads_every_factory_module` refuses it
  - OPTION: raise `retro.EVIDENCE_LIMIT` — rows stay; a bigger evidence payload for every retrospective
  - WHY: the gate failed at 20,961 against 20,000, and 6 is the cut the file itself documents
- DECISION: [default: spec] Apply R6's rule to a stopped or set-aside round's handed-on edits too: a file there before that round opened, which no earlier round made, isn't handed on. Going ahead unless told otherwise.
  - OPTION: apply it to every round — the rule is one rule, and no file there before any round lands unnamed through a later one
  - OPTION: done rounds only, as R6's words literally say — a stopped round's change to such a file would land with the next round, named only as unreviewed
  - WHY: the intent says never to pick the answer that lets an edit through unnamed

No review-skip line: the diff touches `landing.py` and `train.py`, which are `[review] sensitive`, so every reviewer runs.

## Evidence

- `uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_stage_lifecycle.py`: 2 failed, 306 passed. The guard named 3 more functions to list, and the README didn't name the module yet. After both fixes, the guard and docs tests: 11 passed.
- The new landing tests: 13 passed.
- `tests/test_land_base.py tests/test_land.py -k "patch or round or stray or unmade or stopped or earlier or added or amend or put_back or deletion or train_s"`: 92 passed.
- `tests/test_train_patch.py tests/test_patch_round.py tests/test_patch_lifecycle.py`: 105 passed.
- `tests/test_train_marshal.py -k "pair or aside or shar or restack"`: 20 passed.
- Each broken run above went red as described, and after restoring, all 23 of those tests passed.
- `uv run --quiet --script scripts/sdlc.py accept 814`: both checks passed, no warnings after I shortened the Layout grep to a token.
- First `factory.py check 814`: the remote gate was red on 5 tests: heat `FILES`, the round-gate load list, two Windows script lists, and `_ship_args()`'s old call. After the fixes, the heat evidence limit was also red, then fixed by the `TOP` cut. `tests/test_function_heat.py tests/test_round_gate.py tests/test_windows.py` plus the `_ship_args` test: 543 passed, then the heat file 11 passed.
- Second `check`: green. A third `check` said this code already passed (2027-01-01T05:43:23Z) and ran nothing.
- `ruff check .`: all checks passed. `ruff format`: 317 files unchanged.
- `git grep` of the docs and scripts for `patch_round.py`, the retired names and `landing.round_owners`/`unmade_edits`/`put_back_owners`: no stale mention left. The README's *Mechanism* and CONTRIBUTING's *Layout*, the only lists of factory modules, now name the module.
