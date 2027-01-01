I built all 17 requirements of the Tier 2 spec, test first, and left them uncommitted. The full gate through `factory.py check 813` was green. After it I made one docstring edit in `scripts/change_records.py` (a wrong decision id), so that green check no longer counts; the round's gate will run again.

What it does now: a question is a committed `.sql` file, and every retrospective answers it in `retro`'s JSON (`questions`) and in the report under `## Questions`. The plugin ships two, `stops-by-stage` and `bugs-past-review`, in `questions/`; this repo's own is `.sdlc/questions/code-review-trial.sql`.

## Slices built

1. **The guard, time limit and own-rows copy** (`scripts/change_records.py`; R4, R5, R7, R8). The question guard is `records`' guard plus a refusal of any read of `failed_line`. `run()` takes named parameters and an optional time limit. `own_only()` strips every other repo's row, and `questions_reading()` makes the in-memory copy. That copy first commits any open transaction on the source: without it the backup waited for ever on the in-memory build, and my first test run hung until I found that.
2. **Reading and running the questions** (`scripts/retro.py`; R1, R2, R6, R8–R11, R17).
   - The repo's files are read from the base branch's commit, never the checkout.
   - `retro()` and `retro_report()` open the records once and share that reading between the failure figures and the questions.
   - A rebuild now reads the host list with `discover=False` (the nit in R17).
   - I caught a bug of my own here: `retro()` already had a local `questions` (blame's rework questions), and mine overwrote it. Mine is now `saved`.
3. **The report** (R3): `## Questions` in `templates/retro.md` right after `## Indicators`, named in the template's note. `setup.json` is re-recorded (R16).
4. **The two shipped questions** (R12), then this repo's own (R13).
5. **The skill bullet, the docs and `checks.md`** (R14, R15): a REFERENCE section, CONTRIBUTING's two rows, a FEATURES entry, and four checks, all passing with no warnings.

Tests: `tests/test_questions.py` is new, with 34 tests. I added one to `tests/test_defaults.py` (below) and updated two in `tests/test_retro.py`: the `render_report()` signature test, and `test_underneath_reads_history_alone`, which now turns the plugin's questions off because the records' key reads the plugin's version. `test_retro.py`'s section list also gains "Questions".

## Each requirement's broken run

Every break below was made with Edit, its test run by name, and put back with Edit.
- **R1**: A repo file no longer replacing the plugin's made `test_a_repo_question_replaces_the_plugins_of_its_name` fail (`'plugin' == 'repo'`). Reading the repo file from the checkout made `…only_the_checkout_holds_is_never_read` fail (`'edited' == 'committed'`). Counting only blank lines as "no statement" made `…with_no_statement_is_off` fail (beta answered `ok`).
- **R2**: Dropping `"why": None` from an answered entry made `test_retro_answers_each_saved_question` fail.
- **R3**: A cell without its line breaks joined made `test_the_report_shows_each_questions_answer` fail. The report opening the records with no cases made `…give_one_answer_a_day` fail (`named` showed "No rows.").
- **R4**:
  - Turning off the `failed_line` refusal made `…cannot_read_failed_output_lines` fail (the rows came back).
  - Letting the question guard allow everything made `…that_writes_is_refused_in_its_place` fail (the insert ran).
  - Opening `records`' file under the question guard made `test_records_still_reads_failed_lines` fail (`not authorized`).
  - The two-statement test has no code of mine to break: Python's `execute()` does the refusing.
- **R5**: Not clearing the time limit made `…past_its_time_is_stopped_and_the_next_runs` fail. It first failed on a `KeyError`, so I tightened the test to compare the whole answer, and it then failed on its assertion. Not marking `timed_out` made that test and `test_counting_the_rest_is_inside_the_time_limit` fail.
- **R6**: Turning off the name-shape check made `…broken_question_says_why…` fail (`Bad_Name` answered).
- **R7**: Keeping the host's change rows made `test_the_copy_holds_this_repo_s_rows_alone` and `test_a_question_never_counts_another_repos_rows` fail. Not emptying a table with neither key made `test_every_records_table_is_keyed_by_change_or_attempt` fail.
- **R8**: Binding `:window` as `[]` made `…reads_the_window_by_its_names` fail.
- **R9**: `retro()` handing the failure figures no reading made `test_one_run_reads_the_records_once` fail (`[1, 1] == [1]`).
- **R10**: `QUESTION_ROWS = 25` made `…keeps_twenty_rows…` fail.
- **R11**: Turning off the read-back check made all five cases of `…shaped_as_a_read_back_table_is_refused` fail.
- **R12**:
  - `SUM` changed to `TOTAL` made `…leaves_a_null_out_of_its_sums` fail (0.0 where null is right).
  - Dropping `'minor'` made `…counts_each_step_apart` fail.
  - Opening the window clause (`OR 1`) made `…fixed_before_the_window…` fail.
  - `FROM stages` made the well-formed, no-factory and first-retrospective tests fail.
- **R13, R14**: proved by their `checks.md` sections.
- **R15**: proved by its `checks.md` section; the FEATURES entry pointed at a file that doesn't exist made `test_the_feature_map_points_at_real_things` fail.
- **R16**: With the old hash put back, the spec's named test, `test_this_repos_setup_record_is_current`, still passed: it never compares template hashes. The new `test_this_repos_setup_record_holds_each_template_s_hash` failed on it.
- **R17**: Dropping `discover=False` made `test_a_records_rebuild_never_lists_the_plugins` fail. It was also red before the fix.
- **The recursive allowance** (the first decision below): turning it off made the time-limit and twenty-row tests fail.

No `plan.md` was written; the scaffold is unchanged. `notes.md` holds what I found while building, and one unticked line: `retro` already crashed in a repo with no base branch, before this change.

- DECISION: [default: spec] Allow `WITH RECURSIVE` in the question guard? The guard as the spec words it refuses recursive queries, so R5's never-ending recursive test could never reach its time limit. Going ahead with allowing it, for questions only; `records` is unchanged, as R4 says.
  - OPTION: allow it for questions — the time limit bounds it, and it can build a series of weeks; the guard differs from `records`' in one more way
  - OPTION: keep refusing it — one guard rule for both; R5's test needs another never-ending query, and no question can recurse
  - WHY: R5 names a recursive query, and the time limit exists to bound one
- DECISION: [default: spec] Refuse the experience table's header too under R11? The next retrospective reads it back as well (`_last_experience()`). Going ahead with refusing all five headers.
  - OPTION: all five — covers every header read back; one more than the spec lists
  - OPTION: the spec's four — exactly as written; a question shaped as the experience table could pass itself off as the person's rating
  - WHY: the spec's review classes ask for every header read back
- DECISION: [default: spec] Prove R16 with an added test? The spec's named test passes with a stale template hash. Going ahead with `test_this_repos_setup_record_holds_each_template_s_hash` in `tests/test_defaults.py`.
  - OPTION: add the test — any template edit without a re-record fails the suite; one more test
  - OPTION: the spec's test alone — nothing added; R16 stays unproved
  - WHY: a test that can't fail proves nothing
- FINDING: `sdlc.py retro` raises a `TypeError` in a repo with no base branch (in `_workarounds()`), before any question is read, and it did before this change. So R2's no-base case is tested on `_saved_questions()` and `_questions()` directly. It's in `notes.md`.
- PERSON: from the main checkout, run `uv run --quiet --script scripts/sdlc.py retro | jq '.questions'` and `retro --report`. Check the three questions answer within about a minute of a normal run, that the report's tables match the JSON, and that `bugs-past-review`'s `-- ` line claims no finding was the bug. This runs `retro.evidence` and `retro.test_times`, the maintainer.

## Evidence

- `uv run --group dev pytest -q tests/test_questions.py`: 34 passed (last run after the final edit).
- `tests/test_retro.py`, `test_skills.py`, `test_output_checks.py`, `test_evals.py` and `test_questions.py` together: 1429 passed, 2 failed (the signature and underneath tests). Both updated and rerun by name: 2 passed.
- `test_change_records.py`, `test_questions.py`, `test_feature_map.py`, `test_defaults.py` and `test_modules.py`: 479 passed, 1 failed (the template note said "the plugin's"), fixed after.
- The questions file with the setup-record, template-hash and feature-map tests: 52 passed.
- `pytest --static`: 8 passed. `ruff check .`: clean. `ruff format --check .`: 562 already formatted.
- `sdlc.py accept 813`: all four checks passed, no warnings.
- `factory.py check 813`: exit 0. The static tests passed, remote gate run 53108115851 passed, and both `claude plugin validate --strict` passed.
- `sdlc.py record`: `setup.json`'s `retro.md` hash went from `684151bcd3cbe08d` to `b4447d8c7531cdf9`.
- The docs' lists: `git grep` for `{{tests}}`, `## Indicators`, "read the same file" and `sdlc-records.sqlite` across README, `docs/`, AGENTS.md, the skills and the factory README. REFERENCE's list of optional placeholders now names `{{questions}}`.
- A one-off run of `.sdlc/questions/code-review-trial.sql` on the records fixture answered `ok`.

I replaced the `git grep` in *This repo's question is a file, and no plugin code names it* with a plain `grep -r`, a shape the read-only list allows. `git grep` was the only refused command in `checks.md`, and the check now proves the same thing. Only `checks.md` changed this round, and no code.

The new line searches the whole checkout for the name `code-review-trial`, leaving out `.sdlc/` and the folders no change writes (`.git`, `.venv`, `__pycache__`, `.pytest_cache`, `.ruff_cache`). The check fails if any file outside `.sdlc/` names it, whether tracked or not, as `git grep --untracked` did.

To show the search can fail: the same `grep -rIl` without `--exclude-dir=.sdlc` lists eight files, all inside `.sdlc/` (the spec, the reports, `checks.md`). With the exclusion, it finds none. So it reaches the files, and a mention outside `.sdlc/` would make the count non-zero and fail the check.

## Evidence

- The rewritten `grep -rIl …` run by hand: 0 matches with `.sdlc` left out; 8 paths, all under `.sdlc/`, with it searched.
- `uv run --quiet --script scripts/sdlc.py accept 813`: all four checks passed, with no warnings and no problems. `git status` shows the same files as before.
