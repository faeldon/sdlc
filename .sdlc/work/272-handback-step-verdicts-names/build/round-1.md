The hand-back from `build` to `test` is now a step the loop names, so a finished change can't be left at `stage: build` any more. Everything is uncommitted and `HEAD` is unchanged (`6d1ba9f`). The named tests and ruff pass. I also ran the full gate (`factory.py check 272`) once; it exited 0, but it ran in the background, so it isn't cited below and the script's gate has the final word.

## Plan
This is a Tier 1 change, but it touches six files, so I wrote `.sdlc/work/272-handback-step-verdicts-names/plan.md` first. The build follows it. One change to the work order: the board was its own slice instead of part of the status work. `status` needed no change, because it shows a factory change by its stage, and the fix is that the stage now gets moved.

## Slices built
1. **The loop names `handback`.** In `loop_state()` (`run_state.py`), a readable decision while `stage == "build"` now gives `next: handback`. Otherwise it still gives `done`. `verdicts` only reads the stage; `stage` is still the only thing that writes it. `handback` is added to `STEPS` in `factory.py`. The README's *The loop's states* table has a new `handback` row (stage `build`, moved on by `factory.py stage <NNN> test`). The `done` row's stage is now `test`, and the Mechanism list of steps includes `handback`.
2. **The build skill takes the step.** In Step 3 of the build skill, a new `handback` bullet runs `factory.py stage <NNN> test` and then asks `verdicts` again, which says `done`. The `done` bullet goes to Step 4. I removed the separate "3. **Hand it back.**" item. No new `allowed-tools` rule was needed: `stage *` already covers the command.
3. **Autopilot treats `handback` like `done`.** In `build_step()`, both run `finish()`: hold or answer the open lines, then `stage test`. `apply_change()`'s check for "named twice with nothing changed" also skips `handback`, as it already did for `done`.
4. **The board shows it as finished.** A `handback` step record fills the whole track, the same as `done` (`scripts/board.py`).

## Tests added, and what they prove
- `test_factory_loop.py::test_a_decision_at_stage_build_is_handed_back_before_done`: a decision at `stage: build` reads `handback` and the stage stays `build`; after `cmd_stage(test)` it reads `done`. It failed first with `'done' != 'handback'`.
- `test_skills.py::test_the_build_skill_handles_every_step_verdicts_names`: tightened so the `handback` bullet must run `scripts/factory.py stage <NNN> test` and the old "3. Hand it back." item is gone. It failed first because the bullet was missing. In `test_the_builder_leaves_the_whole_suite_to_the_gate`, the `stop` span it checks now ends at `## Step 4`, since the old anchor was removed.
- `test_autopilot.py::test_a_handback_is_finished_as_done_is`: a reading of `handback` runs `stage … test` and the change lands. It failed first because no `stage test` ran.
- `test_board.py::test_a_handback_step_fills_the_track`: a `handback` record shows all six steps done. It failed first because the card had no track (`TypeError` on `None`).
- `test_factory_park.py::test_every_step_has_a_row_and_a_bound` already covered the step list. It passes with the new README row. I wrote the branch as two plain assignments rather than a ternary because this test only scans plain assignments.

**Test runs:** 8 passed in the final named run. Before that, the seven touched test files passed together: 1339 passed, 29 skipped. That earlier run was piped, so it isn't cited.

**`notes.md`:** nothing left there.

- DECISION: [default] Ship 272 independently of 265, in either order. Going ahead unless told otherwise.
  - OPTION: either order — autopilot sends `handback` to the same `finish()` as `done`, so a change it holds still stays at `stage: build` and 265 can hand those back with or without this change; downside: a held change reads `handback` instead of `done` until 265 lands
  - OPTION: after 265 — 265 can build on `handback` directly; downside: this fix waits on 265
  - WHY: the intent's open question; nothing in this change depends on 265

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_loop.py::test_a_decision_at_stage_build_is_handed_back_before_done tests/test_factory_park.py::test_every_step_has_a_row_and_a_bound tests/test_skills.py::test_the_build_skill_handles_every_step_verdicts_names tests/test_skills.py::test_the_builder_leaves_the_whole_suite_to_the_gate tests/test_autopilot.py::test_a_handback_is_finished_as_done_is tests/test_autopilot.py::test_build_step_runs_only_the_named_commands tests/test_board.py::test_a_handback_step_fills_the_track tests/test_board.py::test_a_decision_or_a_stop_overrides_the_record
$ uv run --group dev ruff check plugins/factory/scripts/run_state.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py scripts/board.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_board.py tests/test_skills.py
