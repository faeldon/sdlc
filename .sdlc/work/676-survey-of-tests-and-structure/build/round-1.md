# 676 round 1: built, all 17 requirements

`sdlc.py survey`, `sdlc.py survey-report` and the `/sdlc:survey` skill are built. The retrospective now points at the survey instead of proposing a pruning seed, and the docs and maps say so. The work is uncommitted, HEAD is still `487fccec`, nothing is staged, and the register is untouched. I didn't run the full suite: on one CPU it would take hours, and the gate runs it after this report. A real paid `/sdlc:survey` run is still the person's (the `PERSON` line below).

## Slices

1. **`indicators.code_unit()`**: splits `<path>::<symbol>` at the first `::`. A name with either side empty is `None`.
2. **`retro.survey()`, `cmd_survey()` and `cmd_survey_report()`** (R1–R8), with `cli_survey` and `cli_survey_report` in `sdlc.py`, both after `tune` in `HELP_ORDER`.
   - Neither command is in `READ_ONLY` or `ALLOW_RULES`.
   - `survey()` reads the last committed report and git, at the base branch. It never calls `_evidence`, `_times`, `_tests` or `_architecture`.
   - The script words `question` and `preview`, and the preview stays under 40 lines.
3. **`skills/survey/SKILL.md`** (R9–R12): 5,667 bytes, no side file. It is added to `SKILL_RUNS` as `outside` and to the skill tests' tables (`GATED`, `PREVIEW_NAMES`, `READS_CONFIG`, the found list).
4. **The retro skill** (R14): the pruning-seed paragraph and the "weighed for a split" clause are gone, and Step 7 has the two new end lines.
5. **Docs** (R15–R17):
   - REFERENCE has the new subsection *A survey of tests and structure: `/sdlc:survey`* at the end of *Retrospectives*.
   - FEATURES has an entry, and PROCESS's retro loop has the survey node, its WAIT, and edges from `/sdlc:retro` and to `/sdlc:idea`.
   - README has a row and AGENTS.md's list of skills that write names `survey`.
   - The docstrings of `_tests()`, `_skip()` and `_lookback()`, `retro.py`'s module docstring, the `test_times` default's comment and `.sdlc/config.toml`'s comment now say what reads them.
6. **`checks.md`**: `survey-skill-says-its-rules` (R13) and `pruning-pass-retired` (R17). Both pass `accept`, and the read-only list clears every command in both.

## Tests added
- **`tests/test_retro.py`**: twelve new `test_survey_*` tests.
  - `test_nothing_but_retro_runs_test_times` now runs `survey` too.
  - `test_reference_names_test_times_and_its_format` now requires `/sdlc:survey`, `sdlc.py survey` and the new subsection, and no "pruning pass" anywhere in REFERENCE.
- **`tests/test_skills.py`**: `test_survey_grants_explore_alone`, `test_survey_writes_nothing_before_its_wait` and `test_survey_s_skill_stays_under_its_budget`.
  - `test_the_retro_proposes_pruning_as_one_seed_and_edits_no_test` is rewritten in place as `test_the_retro_points_at_the_survey_when_tests_are_due`.
- **`tests/test_indicators.py`**: `test_code_unit_splits_a_name_at_its_first_double_colon`.

## Broken runs (prove it can fail)
Each break was put back with Edit, and its test reran green.
- **R1**: reading the oldest retrospective instead of the newest made `test_survey_reads_the_last_committed_report_and_its_age` fail on the report's path.
- **R2**:
  - Sorting the Tests rows ascending made `test_survey_ranks_test_files_by_the_reports_seconds` fail.
  - Emptying the drifted fallback made `test_survey_falls_back_to_drifted_tests_with_cost_unmeasured` fail.
- **R3**:
  - Dropping the code-kind check made `test_survey_keeps_rows_naming_no_unit_apart` fail.
  - Ranking units ascending, and emptying `paid_by`, each made `test_survey_ranks_code_units_only_by_a_named_unit` fail.
  - Skipping the gone-path branch made `test_survey_lists_a_gone_unit_as_unread` fail.
- **R4**: ignoring `--paths`, and leaving the harness out of `runs` (12 for 14), each made `test_survey_narrows_by_paths_and_counts_its_runs` fail.
- **R5**:
  - Answers set to `(yes / no)` made `test_survey_words_its_question_and_preview` fail.
  - Setting `SURVEY_SHOWN` to 30 at first still passed, because twelve rows of each fit in 40 lines. I rewrote the test to use thirty of each, and it then failed on the 40-line assertion.
  - Disabling the nothing-to-read branch made `test_survey_with_nothing_to_read_asks_nothing` fail.
- **R6**: adding a `_tests()` call inside `survey()` made `test_survey_writes_nothing` fail on its guard, and `test_nothing_but_retro_runs_test_times` fail on the `ran-times` file.
- **R7**: removing the parse refusal made `test_survey_refuses_a_config_that_wont_parse` fail.
- **R8**: a fixed `-1` number made `test_survey_report_gives_a_fresh_ignored_path` fail.
- **R9**: removing the `SKILL_RUNS` entry made `test_every_skill_says_where_it_runs` fail.
- **R10**: adding `Edit` to `allowed-tools` made `test_survey_grants_explore_alone` fail.
- **R11**: a `Write` in Step 1 made `test_survey_writes_nothing_before_its_wait` fail.
- **R12**: 913 bytes of filler made `test_survey_s_skill_stays_under_its_budget` fail at 6,580 bytes.
- **R14**: putting the old end line back made `test_the_retro_points_at_the_survey_when_tests_are_due` fail.
- **R15**: renaming the subsection first failed on an `IndexError`, not an assertion. I added a heading assertion, and the test then failed on it.
- **R16**: renaming the FEATURES entry made `test_every_fixed_term_has_an_entry` fail.
- **R13 and R17**: proved by `checks.md`.
- `code_unit()`: dropping its symbol check made its test fail on `src/drafts.py::`.

## Decisions
- DECISION: [default: spec] Preview past three test files or three units: figures for the first three, the rest named on one line without their figures. R5 says "lists every unit with its figures" and the Design says "says how many more there are". Going ahead with this unless told otherwise.
  - OPTION: first three with figures, the rest named — every one appears, and it stays under 40 lines at any count
  - OPTION: every one with its figures — full figures, but past about 15 of each it breaks the 40-line limit
  - WHY: the WAIT's 40-line rule, and the Design's "how many more"
- DECISION: [default: spec] `--paths` narrows before the `--tests` and `--code` cut, so the top three under those paths are read. Going ahead unless told otherwise.
  - OPTION: narrow first — gives the costliest under the paths the person named
  - OPTION: cut first — often leaves nothing under the paths
  - WHY: the person names paths to aim the survey there

- PERSON: run `/sdlc:survey` once in a session, about 15 paid agent runs at the default size. Check that `Agent(Explore)` spawns without a prompt, that the checkers' verdicts and corrected figures reach the report, and that the `/sdlc:idea` lines print with nothing filed — the maintainer.

## Notes
- `plan.md` is still the unfilled scaffold. I wrote no plan.
- One line in REFERENCE's *Retrospectives* runs past 100 columns. REFERENCE has no width rule, so I stopped reflowing there.
- No `notes.md` lines.

## Evidence
- **Survey tests**: `pytest tests/test_retro.py tests/test_indicators.py -k "survey or nothing_but_retro or code_unit"`: 15 passed.
- **Survey-related skill, retro and REFERENCE tests**: `pytest tests/test_retro.py tests/test_indicators.py tests/test_skills.py -k "survey or nothing_but_retro or code_unit or reference_names_test_times or retro_points_at"`: 38 passed.
- **Touched test files**: `test_retro`, `test_skills`, `test_surface`, `test_feature_map`, `test_indicators`, `test_registry`, `test_readiness`, `test_nothing_local`, `test_windows`, `test_modules`, `test_defaults`, `test_evals` and `test_tune`: 2,261 passed in 182 s. That run was before my last REFERENCE rewrap, and `test_reference_names_test_times_and_its_format` passed again after it.
- **Lint and static tests**: `ruff check .` clean, `ruff format --check .` all formatted, `pytest --static` 8 passed. `claude plugin validate --strict .` passed.
- **Survey in this repo**: `sdlc.py survey` took 2.1 s and left `git status` unchanged. It gave:
  - `report` 2026-12-24, 6 days old, and `cost.tests` unmeasured, naming `retro.test_times`;
  - `tests` the three drifted test files, `units` `commits` and `lines` with 96 rows each, `code` empty and `ranked_by` null.

  With `--unit lines`, three `factory.py` and `run_state.py` units are ranked, each with its `co_change` files and `paid_by`.
- **Checks**: `sdlc.py checks 676` has no problems or warnings, and `sdlc.py accept 676` passes both. `landing.read_only_command` returns `None` for both checks.
