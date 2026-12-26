I built all 13 requirements, nothing is committed, and the full `check` passed. I raised no decisions and asked to skip no reviewers (`scripts/closing.py` is a sensitive path, so the whole panel runs).

## Slices built

1. **The rule (R1–R4, R7).**
   - `run_records.built_by()` returns `"factory"` when `runs/builder.sessions` is a file, otherwise `"hand"`, and never raises.
   - `STAGE_LIFECYCLE` has a new key, `owes_plan_by: ("hand",)`. `run_records.plan_owed(folder, stage, shipping)` is the one place that reads it.
   - `artifact_gaps()` and `vet` both call `plan_owed()`; their build-time exceptions are gone.
   - `first_build()` and `upgraded_build()` are removed, with their tests in `test_sdlc.py`, the monkeypatch case in `test_output_checks.py`, their names in `test_modules.py`, and run_records' now-unused `import time`.
   - I kept one of the removed tests in a new form, `test_a_factory_build_hides_no_other_problem`: a factory build still reports an unfilled spec or intent.
   - `tests/lifecycles.py` now lists `owes_plan_by` in `SHAPE` (a key that isn't a guard), and `plan_owed` is added to `test_stage_lifecycle.py`'s list of functions that read a stage.
2. **Ship and the landing (R5, R6).** No new code. These are tests in `test_output_checks.py` and `test_land.py`.
3. **Upgrade (R8).** `UPGRADE_SCAFFOLDS = ("spec.md",)`. A `plan.md` already in the folder is still reported `kept`. The command's help line and both `cmd_upgrade` docstrings are updated.
4. **Status and the board (R9).** A new `sdlc.shown_artifacts()` is used by `analyze()` and the board's card. It leaves out a template `plan.md` when the build doesn't owe one.
5. **The trailer (R13).** I split `unfilled_text(text, name)` out of `is_unfilled()` so there is one scaffold rule. `metrics.spec_line(..., plan=)` adds `plan=1|0` at the end of the line. Close's `_spec_trailer()` and the retrospective's history path both pass it.
6. **Prompts (R10, R11).** The builder's plan section is shorter: 216 words before, 169 now, under the new heading `## First: read the code`. Every reviewer and the approver now read `plan.md` "when there is one". I edited `prompts/build.md` and the factory's two upgrade messages, and re-recorded `tests/prompts/*.txt`; only the intended lines changed.
7. **Docs (R12).** The docs listed in R12 are updated, plus the `Sdlc-Spec` passages in REFERENCE.md and FEATURES.md and the factory README's list of what sdlc reads of the factory's files. Because `guide/process.md` changed, I re-ran `sdlc.py record`; drift reports 0 breaking, refresh and report.

## Proof that each test can fail
- **R1:** I made `built_by()` read any `runs/` folder as the factory's. `test_built_by_reads_the_builder_session` failed (`'factory' == 'hand'`).
- **R2:** I hardcoded `("hand",)` in `plan_owed()` instead of reading the table. `test_plan_owed_follows_the_table` failed (`[] == [('plan', 'no plan.md')]`).
- **R3:** I put back the old stage-only rule in `artifact_gaps()`. All of `test_a_factory_build_owes_no_plan` failed on its gap assertion.
- **R4:** I set `vet`'s `owed["plan.md"]` to False. All of `test_a_hand_build_still_owes_its_plan` failed on `_plan_problems`.
- **R5:** I made `plan_owed()` ignore who built the change. `test_ship_commits_a_factory_tier_2_with_no_plan[none]` and `test_a_factory_tier_2_lands_with_no_plan_or_with_the_one_it_wrote[None]` failed: ship refused with `no plan.md`.
- **R6:** I made `shown_artifacts()` hide a written plan. `test_status_hides_a_factory_builds_unwritten_plan` (row `003`) and `test_a_factory_builds_unwritten_plan_is_off_its_card` failed. Ship and the landing keeping a written plan is existing behaviour, pinned by the `written` / `PLAN_597` parameters.
- **R7, R10, R11, R12:** proved by `checks.md`, all four green. I confirmed at the base that the old section has more words and the docs lack the new phrases, so they would fail there.
- **R8:** with `plan.md` still in `UPGRADE_SCAFFOLDS`, `test_upgrade_scaffolds_the_spec_alone` failed on its assertion (`['spec.md', 'plan.md']`).
- **R9:** with the filter turned off in `shown_artifacts()`, both the status test and the board test failed.
- **R13:**
  - When close read any `plan.md` as written, `test_close_records_a_factory_tier_2_that_landed_with_no_plan` failed (`plan=1`).
  - When `spec_line` always wrote `plan=`, `test_the_spec_trailer_records_the_plan` failed.
  - When the retrospective dropped the `plan` argument, `test_spec_view_reads_a_hand_specs_drift_from_history` failed.

## Other test edits
- Close's expected `Sdlc-Spec` lines in `test_archive.py` now end in `plan=1`.
- `test_retro`'s history rows now include `plan: 0`.
- `test_factory_decisions` expects `created == ["spec.md"]` and an upgraded prompt with no `plan.md` in it.
- The question text in `test_factory_depth` is updated.
- `test_prompts.py`'s list of prompt-only sentences and its refusal cases now point at the new wording.

## Things worth knowing
- **R9's `--json` part has nothing to hide.** `status --json`'s change records hold only `change`, `stage` and `stalled`, with no artifact list. So the status test pins `analyze()`'s record, which both the status line and every reader use.
- **A gate failure I caused and fixed.** The first full gate failed twice. My rewrap of `reviewer-code.md` split the phrase "review guide" that `test_skills` looks for, and `test_retro`'s history rows needed `plan: 0`. Both are fixed and the second full run passed. That run was piped through `tail`, so I don't cite it below; the unpiped named-test run is cited instead.
- **Left as they were:** `PLAN_REQUIRED_FROM` stays, as the spec says. `OLD_NAMES` in `test_modules.py` still lists `factory_first_build` and `factory_upgraded_build`, which are names an earlier change retired; the R7 check covers `scripts` and `plugins` only.

`plan.md` now lists the extra files: the `lifecycles.py` shape key, the retro test, the docs beyond R12's list, and the factory docstring. Nothing is left in `notes.md`.

- UNTESTABLE: none
- PERSON: run one real factory Tier 2 build (`/sdlc-factory:build`) and land it with `/sdlc-factory:land`: the run never stops on the plan, `status` and the board show no `plan~` for it, and its `Close` commit carries `Sdlc-Spec: … plan=0` or `plan=1` (paid; the maintainer)
- PERSON: `sdlc.py run-cases` for the factory's build skill, if its cases touch the plan's wording (paid; the maintainer)

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_run_records.py tests/test_output_checks.py tests/test_sdlc.py tests/test_stage_lifecycle.py tests/test_board.py tests/test_metrics.py tests/test_prompts.py tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history tests/test_skills.py::test_the_factory_s_agents_read_a_review_doc_as_additions_to_the_guide tests/test_land.py::test_a_factory_tier_2_lands_with_no_plan_or_with_the_one_it_wrote tests/test_archive.py::test_close_writes_the_spec_line tests/test_archive.py::test_close_records_a_factory_tier_2_that_landed_with_no_plan tests/test_factory_decisions.py::test_upgrade_writes_the_record_then_the_tier tests/test_factory_decisions.py::test_the_upgraded_build_resumes_the_builder_into_round_p tests/test_factory_depth.py::test_the_build_question_carries_on_an_upgraded_run
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 597
$ ! git grep -n -e 'first_build' -e 'upgraded_build' -e 'while the factory is still writing' -e 'rewrites plan.md' -- scripts plugins docs guide skills AGENTS.md README.md
```

The named-test run: 1540 passed, 87 skipped.
