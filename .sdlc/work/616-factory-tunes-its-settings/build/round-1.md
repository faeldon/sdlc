I built 616: `factory.py tune`, `tune --commit`, the new `tuning.py` module and the `/sdlc-factory:tune` skill, as the spec asks. It is uncommitted and has a green full check (`./check.sh` through `factory.py check 616`) with no edit after it.

## Slices built

1. **The `effort` field (R8).** `run_records.spend_rows()` rows now carry `effort`: the value from `costs.jsonl`, or null when the row has none.
2. **`tuning.py` (R2–R13, R19).** A new module, loaded by path and bound to `factory.py`'s names like `holding.py`. It lists every `factory.toml` key once, with its value, default, whether the file sets it, and whether changing it could lighten a review (`LIGHTENS_REVIEW`). It reads the newest `TUNE_WINDOW` (30) closes through `closes()` and takes each figure from `run_records`' readers alone. A row over fewer than 5 changes is marked `few`, and with no history every figure gives one reason why it is unmeasured.
   - On this repo's real history it reads 30 closes (29 factory, 1 by hand), prints 82 lines and takes about 6 seconds.
3. **`factory.py tune` and `tune --commit` (R1, R13, R14).** `--commit` runs this version's `setup-commit` with `pinned=True`, naming `.sdlc/factory.toml` alone. It refuses in an agent's session and while autopilot runs.
4. **The skill (R15–R17).** `plugins/factory/skills/tune/SKILL.md` plus a side file, `pr.md`, for hosts that land through pull requests. Per R16, `tune --commit --check` runs in Step 1, before the WAIT heading.
5. **Maps and docs (R18, R20).** Updated `FEATURES.md`, `PROCESS.md`, `AGENTS.md` (writing-skills list, the factory's commit sentence, the module list), the factory README, `MACHINE.md` and `CONTRIBUTING.md`'s layout table. `SKILL_RUNS` in `retro.py` now classes the skill as `outside`.

The first full gate was red: three more lists have to name every factory module. I added `tuning.py` to `.sdlc/function-heat.py`'s `FILES` and `tests/test_windows.py`'s `SCRIPTS`. A 13th file pushed the heat indicator past `EVIDENCE_LIMIT`, so `TOP` went from 8 to 7 (decision below). The second run's only failure was in `test_machine.py`, which this diff doesn't touch; it passed here by name, and the third run was green.

## Tests added
- **`tests/test_factory_tune.py`**, 18 tests: the ones R1–R14 and R16 name, plus `test_tune_flags_go_with_commit`.
- **`tests/test_retro.py`**: `test_spend_rows_carry_their_effort`.
- **`tests/test_skills.py`**: the skill joins `GATED`, `READS_CONFIG`, `PREVIEW_NAMES` and `test_skills_were_found`.
- **`tests/test_modules.py`**: `TUNING_PY` and `TUNING_NAMES` are in every bound-module list. `test_no_name_is_defined_twice_across_the_split` now checks `tuning.py` against `factory.py`, every bound module and `run_records.py`.

## Each requirement's broken run
- **R1:** made `cmd_tune` print `json.dumps(out)` on one line; `test_tune_prints_a_key_a_line_and_writes_nothing` went red (`[] == [...]`).
- **R2:** `_settings` stopped listing the `evidence` table's keys; `test_tune_lists_every_key_once` went red.
- **R3:** removed `land.probe` from `LIGHTENS_REVIEW`; `test_tune_marks_the_keys_that_can_lighten_a_review` went red.
- **R4:**
  - set `few` at below 4 instead of `TUNE_FEW`; `test_a_figure_over_too_few_changes_says_few` went red (`(4, None) == (4, True)`).
  - let `_row` measure a figure taken over nothing (`n` ignored); `test_a_figure_is_unmeasured_never_zero` went red.
- **R5:** sliced the window to 31; `test_tune_reads_the_newest_thirty_closes` went red (`(31, 30, 2, 29)`).
- **R6:** showed `dropped` even for runs from before the arbiter; `test_tune_counts_each_reviewer_s_kept_and_dropped_lines` went red (`dropped: 0` on the pre-arbiter run).
- **R7:** took rounds over every run instead of the depth's; `test_tune_splits_rounds_by_depth` went red.
- **R8:**
  - forced `spend_rows`' `effort` to None; `test_spend_rows_carry_their_effort` went red.
  - counted rows with no effort under `medium`; `test_tune_splits_a_role_s_spend_by_model_and_effort` went red.
- **R9:** counted changes with no wait rows; `test_tune_reads_the_machine_waits_and_use` went red (`2 == 1`).
- **R10:** treated every factory change as landed; `test_tune_reads_the_landing_figures` went red.
- **R11:** summed mends from their causes; `test_tune_overall_rows` went red (`3 == 2`).
- **R12:** showed the full-depth note whatever `[review] sensitive` holds; `test_tune_notes_only_what_holds` went red.
- **R13:**
  - swallowed the parse error; `test_tune_refuses_a_config_that_won_t_parse` went red (`0 == 1`).
  - dropped the no-history reason; `test_tune_with_no_history_says_why_once` went red on its set of reasons. Its first try failed on a KeyError caused by the other break; with that one reverted it failed on its own assertion.
- **R14:** set `pinned=False`; `test_tune_commit_names_the_factory_config_alone` went red.
- **R15:** removed "diff" from the WAIT's preview clause; `test_every_wait_names_its_preview[sdlc-factory:tune]` went red.
- **R16:** put a bare `tune --commit` before the WAIT heading; `test_tune_skill_writes_nothing_before_its_wait` went red.
- **R17 and R20** are proved by `checks.md` sections, both passing through `sdlc.py accept 616`. No broken run needed.
- **R18:** `test_every_fixed_term_has_an_entry`, `test_the_process_map_holds_every_stage_skill_and_wait` and `test_every_skill_says_where_it_runs` went red on their assertions before the entries existed.
- **R19:** `test_no_name_is_defined_twice_across_the_split` went red on `_figures` and `_notes` (since renamed), and `test_the_docs_name_every_factory_module` went red before `AGENTS.md` named the module.
- **R21:** the green full check.

Every break was undone with Edit. Afterwards ruff and the affected test files passed (1411 tests) and the diff stat matched the build's.

## Named runs
- `test_factory_tune.py` + `test_skills.py`: 699 passed.
- The module, map, surface, docs and nothing-local tests: 1010 passed.
- tune, skills, retro, modules, map and surface together: 1411 passed.
- heat, windows and map: 408 passed.

## plan.md and notes.md
- **`plan.md`:** the unfilled scaffold is replaced by a short plan, with `## Files to change`.
- **`notes.md`**, two items:
  - R2 lists `autopilot.risk_weights.<k>` for `RISK_WEIGHTS` alone, but `autopilot_config()` also takes a weight for every signal kind and for `pushed`/`stacked`. A host setting one of those sees no key for it in `tune`.
  - `tune --commit --check` refuses in my session (it is an agent's session, by design), so the live run of it is left to the person's Verification. The stand-in test pins its arguments.

## The lists your docs restate
I reran both searches without pipes, and both exit 0.
- **The skill-list search** turns up every place that lists the factory's skills: `docs/FEATURES.md`, `docs/PROCESS.md`, the factory README's skill list (lines 185–189), and `AGENTS.md`.
  - Each of these now names `tune`, and the README's "only the landing commits" now says "commits a change".
  - `REFERENCE.md`'s hits name spike and instruct in passing and list no skills.
- **The module-list search** for `patch_round.py` finds two lists:
  - `CONTRIBUTING.md`'s layout table, which now has a `tuning.py` row.
  - `.sdlc/REVIEW.md:70`, which lists the modules that judge or parse an agent's output. `tuning.py` does neither, so it stays out.
- No doc restates `HELP_ORDER`.

- DECISION: [default: scope] (in `.sdlc/function-heat.py`) Lower the heat indicator's `TOP` from 8 to 7 so 13 files' rows stay under `EVIDENCE_LIMIT`? Going ahead with 7 unless told otherwise.
  - OPTION: `TOP = 7`: every factory module stays in the heat indicator, as `test_heat_reads_every_factory_module` requires; each file shows one fewer hot function.
  - OPTION: raise core's `retro.EVIDENCE_LIMIT`: every file keeps 8 rows, but it changes a limit every host's retrospective reads.
  - OPTION: leave `tuning.py` out of `FILES`: no change to the output, but the test that keeps every factory module in fails.
  - WHY: 7461f321 lowered `TOP` from 10 to 8 the same way when `train.py` and `patch_round.py` joined.
- PERSON: run `/sdlc-factory:tune` from this repo's main checkout. Check that each proposal cites a figure and its `n`, none comes from a `few` row, and one that would lighten a review starts `lightens review:`. Check that the preview is the diff of `.sdlc/factory.toml`, a yes makes one `Refresh the sdlc setup for <version>` commit holding that file alone, and with nothing worth changing it asks nothing. The maintainer.

## Evidence

```
$ uv run --group dev ruff check .
$ uv run --group dev pytest -q -p no:randomly -n 1 tests/test_factory_tune.py tests/test_skills.py tests/test_retro.py tests/test_modules.py tests/test_feature_map.py tests/test_surface.py
$ uv run --group dev pytest -q -p no:randomly -n 1 tests/test_function_heat.py tests/test_windows.py tests/test_feature_map.py
$ uv run --quiet --script scripts/sdlc.py accept 616
$ git grep -n "sdlc-factory:spike\|factory:instruct" -- README.md docs plugins/factory/README.md plugins/factory/.claude-plugin .claude-plugin AGENTS.md
$ git grep -n "patch_round.py" -- docs/CONTRIBUTING.md README.md docs/REFERENCE.md .sdlc/*.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 616
```
