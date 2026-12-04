I built the change: a builder report can now carry `- PERSON: <what, who runs it>`. That line no longer ends the run. The landing shows each step and makes the person run or confirm it before their yes, and autopilot holds such a change for the person. The full gate passed: 4416 tests passed and 30 skipped, ruff and the format check are clean, and both plugin validations passed. Everything is uncommitted.

**Slices built (`plan.md` written first; the build follows it)**
1. **The line and the loop (R1–R5).** `PERSON_RE` sits next to `UNTESTABLE_RE` and ignores the same empty answers. `factory.person_steps(folder)` reads only the current run's `build/round-<N>.md` files, starting at the newest restart or upgrade round. It lists each step once, in order, and never reads `.gate.md`, `.restart.md`, `.upgraded.md` or `land-*.md` files. `verdicts` now prints `person`. `early_stop()` and the rework rule are unchanged, so a step never makes a run exhausted, and an `UNTESTABLE` line still stops the run as before.
2. **The approver (R6).** `prompts/approve.md` has a new `## person` part, declared in `PROMPT_PARTS`. It is sent only when the run has steps, and it does not send the `untestable` or `next-step` parts. A new golden case, `approve-person`, has its recorded copy in `tests/prompts/approve-person.txt`.
3. **The landing (R7–R10).**
   - `land_parts()` has a new `person` part.
   - `person` is a new signal kind right after `checks`; the signal reads `person's steps to run or confirm: <n>`. So the batch is never `clear`, and `land --by auto` refuses the change.
   - The dialog lists `Person's steps:` right after `Acceptance checks:`.
   - The question gains `its person's steps run or confirmed by you as shown`. The four answers are unchanged.
   - A step is never a check, and `RUN_STEPS` (the train loop's steps) is unchanged.
4. **Autopilot (R11).** `land_batch()` holds a change that has a `person` signal, with the reason `a person's step is in it: only the person runs or confirms it`.
5. **Docs (R12).** I updated `agents/builder.md` (when to write `PERSON` and when `UNTESTABLE`, and that the first round still asks `move`/`keep` first), the build skill's `approve` step, the land skill (parts, Step 1 and signals), and the factory README.

**Tests added and what they prove**
- **`tests/test_factory_loop.py`:**
  - `test_an_empty_person_answer_is_no_step` (R1)
  - `test_person_steps_read_the_run_s_builder_reports` (R2)
  - `test_a_person_step_still_reworks` (R3)
  - `test_verdicts_lists_person_steps` (R4)
  - `test_an_untestable_line_still_stops_beside_a_person_step` (R5)
  - `test_the_person_line_is_documented` (R12)
- **`tests/test_land.py`:**
  - `test_land_check_carries_person_steps` (R7, and the dialog part of R9)
  - `test_a_person_step_keeps_the_batch_from_clearing` (R8, including `land --by auto` refusing)
  - `test_the_landing_question_names_person_steps` (R9)
  - `test_a_person_step_is_never_an_acceptance_check` (R10)
- **`tests/test_autopilot.py`:** `test_autopilot_holds_a_change_with_a_person_step` (R11), and `test_every_signal_has_a_kind` now reaches `person` (R8).
- **`tests/test_prompts.py`:** the `approve-person` case (R6).

Each new test failed for the expected reason before its code went in (a missing attribute or key, `clear` coming back true, an empty `held`). The two exceptions are R3's and R5's tests: they passed before any code was written, because the spec says those behaviours must stay as they were, so they guard against regressions. The existing `UNTESTABLE` tests pass unchanged.

**Named tests I ran:** `-k person` over `test_factory_loop.py` (16 passed with the untestable tests), the land tests (24 passed), the autopilot tests (3 passed), `test_prompts.py` (75 passed), and the docs and skill tests (596 passed). These are earlier, piped runs, so they back these counts but aren't cited below; the full gate is the cited run.

**Kept changes:** none; this was the first build round.

**`notes.md`:** nothing left there.

The approver's `person` part goes after the `exhausted` part and before the weighing text. That still matches the spec's "before `weigh_text()`".

This change edits `factory.py`, `landing.py` and `autopilot.py`, which are the running plugin's own code, so autopilot will hold it for the person. The spec already expects that, and it is not a contract break, so I raised no `- CONTRACT:` or `- RELAX:` line.

- UNTESTABLE: none

## Evidence

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 250
