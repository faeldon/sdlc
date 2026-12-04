The person can now change a change's impact in the landing's question, and the change lands with their impact. All nine requirements are built and tested. The work is uncommitted.

## Slices built

1. **What the dialog shows and the question (R1, R2).**
   - `land_shown()` puts `  Impact: <part> (its approver's)` or `  Impact: none proposed` right under each change's title.
   - `land_question()` now opens `each shipped with its approver's impact as shown, or the one you give` and ends `(yes / yes, with a change / leave one out / no)`.
2. **`train --begin --impact <NNN>=<part>` (R3).**
   - `factory.py` has a new `IMPACTS` tuple and `cli_train` takes `--impact` more than once.
   - In `landing.py`, the new `_persons_impacts()` refuses, before any state is written: any `--by` other than `person`, a change not in the batch, a value outside the four, and two values for one change.
   - An impact equal to the approver's is dropped. The others are stored as `changes[name]["impact"]`.
3. **Landing with the person's impact (R4, R5, R6).**
   - The new `persons_impact()` reads the impact from the change's train entry. `_land_readiness()` uses it, else the approver's, so a change whose approver proposed no impact can land with the person's (the signal stays).
   - `cmd_land()` sets that impact on `intent.md` through `_set_impact()`.
   - When the person gave an impact, the commit's last line reads `Sdlc-Landed: by=person impact=<p> proposed=<a|unset>`, before any `unreviewed=`. Without one, the line is the same bytes as today.
   - The rerun after a failed commit writes the same line.
   - `metrics.py`'s docstring documents both new fields. `parse_trailers()` already read them, so its code is unchanged.
4. **`impact: major` stays a signal (R7).** No code change: `land_signals()` still reads only `decision.md`.
5. **The skill and the docs (R8, R9).**
   - In the land skill: the description, the quoted question, Step 2's `yes, with a change` (a fix, an impact or both), and a new Step 3 paragraph that passes `--impact <NNN>=<part>` with one of the four values, never the person's words.
   - The `commit` bullet now says it sets the person's impact where one was given, else the approver's.
   - `plugins/factory/README.md` is updated to match.

## Tests added and what they prove
- R1: `test_land_shown_names_each_changes_impact`. The two exact-text `land_shown` tests now include the impact line.
- R2: the question tests in `test_land.py` and `test_train.py` now check the new words.
- R3: `test_factory_impacts_match_sdlcs`, `test_train_begin_stores_the_persons_impact`, `test_train_begin_refuses_an_impact_not_by_person` (for `auto` and `autopilot`), and `test_train_begin_refuses_an_impact_outside_the_batch_or_the_values` (four cases).
- R4: `test_a_batch_landed_with_a_changed_impact_stamps_it`, `test_a_batch_landed_without_a_change_keeps_the_approvers`.
- R5: `test_a_changed_impact_is_recorded_on_sdlc_landed`, `test_sdlc_landed_reads_back_impact_and_proposed` (the docstring check is what made this one fail first).
- R6: `test_a_persons_impact_lands_a_change_with_none_proposed`.
- R7: `test_a_changed_impact_never_clears_a_batch`.
- R8: `test_the_land_skill_passes_a_changed_impact_by_value`.
- R9: `test_no_doc_names_yes_with_a_fix`.

Each new test failed first for the expected reason, except two. `…_without_a_change_keeps_the_approvers` and `…_never_clears_a_batch` passed when first run: the first guards today's behaviour, and the second's `--begin` refusal was built in slice 2, before that test was written.

## Named runs
- This change's tests (`-k "impact or question or shown or dialog or yes_with_a_fix or person_step"` over `test_land.py`, `test_train.py` and `test_metrics.py`): 46 passed.
- `test_skills.py` and `test_modules.py`: 570 passed.
- `test_feature_map.py`, `test_nothing_local.py`, `test_windows.py` and `test_defaults.py`: 266 passed.
- `ruff check` and `ruff format --check` are clean.
- A background run of `test_land`, `test_train`, `test_metrics`, `test_skills` and `test_modules` gave 1102 passed and 1 skipped. It ran before a docstring rewrap, so it is not cited below.

## plan.md
- Written before the code, then updated to what was built: `_persons_impacts()` checks the `--begin` values, and the public `persons_impact()` reads the train entry for `_land_readiness()` and `cmd_land()`, which return it as `persons` beside the approver's `proposed`.
- No `notes.md` items, and no `checks.md`: every requirement has a test.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_metrics.py -k "impact or question or shown or dialog or yes_with_a_fix or person_step"
$ uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_modules.py
$ uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_nothing_local.py tests/test_windows.py tests/test_defaults.py
$ ! git grep -n "yes, with a fix" -- plugins README.md
