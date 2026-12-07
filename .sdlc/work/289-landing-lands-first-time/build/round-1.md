All 16 requirements are built and tested, and nothing is committed. Every test I ran by name passes. A run over the seven test files this change touches passed 1168, but I piped it to `tail` and it ran in the background, so it isn't cited below. I didn't run the full gate; the script's gate covers that.

## Slices built
1. **A fix for each change (R8–R11).** `train --begin` now takes `--fix` more than once. Each fix is stored on its own change's entry in the train state. `--begin` refuses a second fix for the same change, a change not in the batch, a fix without `--by person`, and an id that isn't a ticked `(person, fix)` line. A train state saved before this change, with one fix at the top level, still resumes. The output key is now `fixes`.
2. **The `behind` signal (R1, R2).** `[land] behind` defaults to 20 and is read only from the base branch. `land-check` counts how far each branch is behind the base and lists up to five paths both sides changed. At or past the bound it adds a `behind` signal that names the count, those paths and `leave one out`.
3. **Keeping the conflict's sides (R3, R4).** When a stack conflicts, `resolve --onto` records each conflicted file's two sides in the train state before any agent runs. `resolve --continue` then writes `runs/land-resolution`, logged in the records ledger first, into the stacked commit.
4. **Eject and stop (R5).** A change ejected by the gate keeps the resolution, and so does `train --stop`. A change ejected by a review or a refusal has it removed before its record is saved.
5. **Replay (R6, R7).** The next stack replays the kept resolution only when every condition in R6 holds; otherwise it writes nothing. The train's reading then says `replayed: true`, and `train --run` skips the resolver and runs only `resolve --continue`. A replayed round is still reviewed and signalled like any other resolved conflict.
6. **Checks that survive a rewrap (R13–R15).** The `templates/checks.md` prompt and its verbatim copy in the builder's brief now say: grep a short token, or join lines first. The test reviewer now treats a one-line grep of a multi-word phrase as a CHANGE. `.sdlc/setup.json` is re-recorded.
7. **Docs (R12, R16).** The land skill's Steps 2 and 3, the factory README's `[land]` block and train prose, and REFERENCE.md's `[land]` sentence are updated. `checks.md` has four sections, and `sdlc.py accept 289` passes all four.

## Things to know
- **Review prompt on a replayed round:** the review prompt used to point at `build/land-<n>.md`, which a replay never writes. So `--continue` now adds a third line, `replayed`, to `runs/land-resolved`, and the land-review prompt has a new `replayed` part that says no resolver ran that round.
- **Record format:** each line of `runs/land-resolution` is `<side-2 id> <side-3 id> <resolved file id> <path>`, ids first so a path with spaces still reads.
- **New helper:** `factory.vouched_text()` checks a record's text read from a commit against the ledger; `vouched()` now calls it.
- **`setup.json` version:** re-recording also moved its `version` from 1.12.0 to 1.13.0, the plugin's current version.

## Tests
New in `test_train.py`:
- R8: `test_a_train_makes_a_fix_for_each_change_before_the_gate`
- R9: `test_train_begin_refuses_a_bad_fix`, four cases
- R10: `test_a_train_state_with_one_top_level_fix_still_makes_it`
- R3, R4: `test_a_stack_conflict_keeps_its_stages_and_records_its_resolution`
- R5: `test_a_gate_ejection_keeps_its_resolution_and_a_review_one_drops_it` and `test_a_stopped_train_keeps_its_resolution`
- R6, R7: `test_a_gate_ejected_resolution_is_replayed_on_the_next_stack`
- R6: `test_a_resolution_whose_side_changed_is_not_replayed` and `test_train_run_skips_the_resolver_on_a_replay`

New in `test_land.py`:
- R1: `test_a_far_behind_change_signals_behind`
- R2: `test_the_behind_bound_is_the_base_branchs`
- R15: `test_a_check_joining_lines_survives_a_rewrap`, which runs the template's own example through `sdlc.py accept`.

Updated:
- R11: `test_train_run_makes_the_stored_fix_once` now expects the `fixes` key.
- `test_a_fix_already_made_goes_on_without_a_commit` now reads the fix from the change's own entry.
- `test_every_signal_has_a_kind` now reaches `behind`.
- The test driver skips the resolution step when a reading says `replayed`.

Each new test failed first, for the expected reason: the list-valued `--fix`, a missing `conflict` or `behind` key, the resolver running on a replay, the record kept after a review ejection, and the prompt lacking `runs/land-resolution`. R15's test was written after the template edit; against the template as committed (no "joins lines first" line) it would fail at its `next()`.

Named runs: 19 passed (new and changed tests), 207 passed (feature map, nothing-local, Windows rules, hand gate), all four acceptance checks passed, ruff clean, `vet` shows 0 problems.

**plan.md:** written first; afterwards I updated its Tests section to the real test names and added the review prompt's `replayed` part, `_fix_of()` and `vouched_text()`. `notes.md`: nothing left.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_train.py::test_a_train_makes_a_fix_for_each_change_before_the_gate tests/test_train.py::test_train_begin_refuses_a_bad_fix tests/test_train.py::test_a_train_state_with_one_top_level_fix_still_makes_it tests/test_train.py::test_train_run_makes_the_stored_fix_once tests/test_train.py::test_a_stack_conflict_keeps_its_stages_and_records_its_resolution tests/test_train.py::test_a_gate_ejection_keeps_its_resolution_and_a_review_one_drops_it tests/test_train.py::test_a_stopped_train_keeps_its_resolution tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack tests/test_train.py::test_a_resolution_whose_side_changed_is_not_replayed tests/test_train.py::test_train_run_skips_the_resolver_on_a_replay tests/test_land.py::test_a_far_behind_change_signals_behind tests/test_land.py::test_the_behind_bound_is_the_base_branchs tests/test_land.py::test_a_check_joining_lines_survives_a_rewrap tests/test_land.py::test_a_fix_already_made_goes_on_without_a_commit tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_defaults.py::test_the_factory_builder_starts_checks_from_the_same_text_as_the_template
$ uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_nothing_local.py tests/test_windows.py tests/test_hand_gate.py
$ uv run --quiet --script scripts/sdlc.py accept 289
$ uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --quiet --script scripts/sdlc.py vet

All three tests the gate failed now pass. Two were tests I hadn't updated, and one was a real regression in my code.

- **`test_factory_loop.py::test_config_defaults_and_its_warnings`**: the test still expected the old `[land]` defaults. I added `"behind": 20` to its expected config.
- **`test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-review-resolved]`**: this was a real regression. My land-review code picked the `resolved` wording only when `runs/land-resolved` had text in it, so an empty marker file got the "with no conflict" wording. It now picks `resolved` whenever the marker exists, and `replayed` only when its third line says `replayed`.
- **`test_prompts.py::test_every_prompt_part_is_rendered`**: no test case rendered the new `replayed` prompt part, and the regression above also left `resolved` unrendered. I added a `land-review-replayed` test case and recorded its expected prompt in `tests/prompts/land-review-replayed.txt`. I read the recorded text, and no other recorded prompt changed.

The named runs: `test_prompts.py` and `test_factory_loop.py` together, 236 passed; the replay test, 1 passed; ruff check and format clean. The Tests section of `plan.md` now names the new test case and its recorded prompt. Nothing went into `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_prompts.py tests/test_factory_loop.py
$ uv run --group dev pytest -q tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack && uv run --group dev ruff check . && uv run --group dev ruff format --check .
