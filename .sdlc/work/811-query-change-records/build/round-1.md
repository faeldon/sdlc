I built 811: `sdlc.py records`, the failure figures in `/sdlc:retro`, and per-file failures in `/sdlc:survey`. The full gate passed (`factory.py check 811` exited 0) and nothing is committed. It raises three defaults for you, below.

## What was built, in order

1. **The module** (`scripts/change_records.py`, new). It defines the five tables, fills them, matches failed output lines to test names, and runs the one guarded query. It reads every record through `run_records`' existing readers, passed in as an extra argument. The spec's `build()` signature had no room for that, but the module must stay pure and `run_records` may be loaded only by `sdlc.py` and `factory.py`. I also added `run_records.session_lasts()`: `parse_costs()` now calls it, so the rule for a session's total line lives in one place.
2. **The retrospective's side** (`scripts/retro.py`):
   - `_ran_on()` is split out of `_underneath_side()`.
   - The JSON run keeps the test cases in `sdlc-retro-cases.json`. They are handed out through a list so the printed `tests` block still holds totals only, which an existing test checks.
   - `cmd_records()` builds into a temporary file and moves it into place with `os.replace`.
   - `tests.failures` and the host rows are added.
3. **Speed.** The first build took 35 s on this repo, one git call per file. It now lists every change folder with one `git log` (the paths each `Close` removed) and reads every record in one `cat-file --batch`, still through `_records_at()`. On 80 sampled changes the listing matched `ls-tree` exactly. A build now takes about 4 s with hosts and finds 1,472 attempts, 139 of them failed, against the spec's "about 140".
4. **The report and the survey.** `## Tests` gets a failures table after the times, or one "Nothing recorded" sentence. Each survey file gets `failures`, and the preview gets one more line.
5. **Config, command and docs.** `retro.guards` and the `records` command; REFERENCE, CONTRIBUTING's Layout row, FEATURES, both skills, `checks.md` and `plan.md`. I reran `sdlc.py record`, which updated `.sdlc/setup.json` for the new key.

I updated four existing tests for the new field, keyword and key:
- the survey's expected rows now include `failures`;
- `render_report()`'s parameter list now includes `failures`;
- the Tests section is now two paragraphs, and the test still checks the first is one sentence;
- the `[retro]` defaults dict now includes `guards`.

## Prove it can fail

Each break was made and undone with Edit. Every test went red on an assertion, and all are green again.
- **R1:** `os.replace` only when no file existed → `test_records_rebuilds_its_file_in_the_git_common_dir` red, `[[2]] == [[3]]`.
- **R2:** `gate_records()`'s `n` set to None → `test_each_row_is_what_the_readers_give` red on the row comparison.
- **R3:** `import subprocess` added to the module → `test_change_records_is_pure_and_loaded_by_retro_alone` red, "the module runs no process". The text rule is `checks.md` *The readers are reused*.
- **R4:** the authorizer allowed everything → the `attach 'x' as y` case went red. The writes stayed refused because the read-only open also blocks them; the two guards overlap, and only ATTACH depends on the authorizer alone.
- **R5:** `fetchmany(limit + 1)` → `test_a_long_answer_shows_the_first_rows_and_counts_the_rest` red, `201 == 200`.
- **R6:** the word-boundary lookahead removed → `test_a_failed_attempt_names_the_cases_on_its_lines` stayed green at first. The word index already kept `test_a` out of `test_ab`. I added a plain case beside a parametrised line and a stem inside a longer file name, and it then went red on "test_z[1] is its own".
- **R7:** a stand-in case kept when none was read → `test_the_json_run_keeps_the_cases_and_a_failed_reading_leaves_them` red on the `exit 3` bytes.
- **R8:** a host change labelled with its own folder name → `test_another_repo_s_rows_hold_numbers_and_fixed_words_alone` red, the slug showing up in the rows.
- **R9:** `_guards()` made a bare prefix match → `test_a_guard_names_a_case_by_its_id_or_the_start_of_it` red on `test_y` / `test_yz`.
- **R10:** `last` ordered ASC → `test_each_slow_test_and_guard_shows_the_gates_it_failed_in` red.
- **R11:** "quiet" put in `FAILURES_NOTE` → `test_the_figures_never_list_the_tests_that_never_failed` red.
- **R12:** `_report_failures()` ignored the kept day → `test_the_report_renders_the_failures_in_each_state` red.
- **R13:** the preview's failures line dropped → `test_the_survey_shows_each_test_file_s_recorded_failures` red. It first went red on the R10 break, so I reran it against its own break alone.
- **R14:** the `unset` check removed from `_failures()` → `test_a_repo_with_nothing_recorded_answers_plainly` red, `'none' == 'unset'`.
- **R15:** the `Sdlc-Role` fallback gated on `Sdlc-Runtime` → `test_a_change_before_the_runtime_line_gives_its_role_models` red.
- **R16:** `newline="\n"` dropped from `_keep_cases()`' write → `test_windows.py::test_every_file_written_is_lf[retro.py]` red. R4's and R6's tests are marked `portable`.
- **R17:** proved by `checks.md` *Records asks first*.
- **R18:** proved by `checks.md` *The docs name it*; `test_the_docs_point_to_the_new_modules` was red until the Layout row existed.

Nothing was left in `notes.md`.

- DECISION: [default: spec] Host rows drop every string outside the vocabulary, so a host change's `sha`, `close_at` and the `claude`/`models`/`plugin` it ran on are null. Going ahead with that unless told otherwise.
  - OPTION: drop them — R8 read strictly: only numbers and fixed words; a host row can't say when it closed
  - OPTION: keep `close_at` — a date names no host; R8 would need rewording to allow it
  - WHY: R8 says every string left in host rows is a word of `_vocabulary()`
- DECISION: [default: spec] `host-<k>:<n>` uses `n` as the change's position in that host's close order, not its id. Going ahead with that.
  - OPTION: position — names nothing of the host's numbering
  - OPTION: the change's id — lets two readings be compared; a number of the host's own
  - WHY: the spec doesn't say which, and position gives away least
- DECISION: [default: spec] `records --schema` prints the fixed `CREATE` text without rebuilding the file. Going ahead unless told otherwise.
  - OPTION: no rebuild — instant; the file is left as it was
  - OPTION: rebuild first — R1 read literally ("each time it runs"); about 4 s for fixed text
  - WHY: the schema doesn't depend on history

## Evidence

- `uv run --group dev pytest -q -p no:xdist tests/test_change_records.py`: 28 passed. The same file with `tests/test_windows.py` and the module pin: 488 passed.
- `tests/test_retro.py`, `test_windows.py`, `test_skills.py`, `test_sdlc.py`: 2080 passed and 5 failed. Those 5 were fixed and rerun by name, with the new file: 34 passed.
- `test_modules.py`, `test_feature_map.py`, `test_registry.py`, `test_tune.py`, `test_windows.py`, `test_nothing_local.py`: 752 passed and 3 failed (the Layout row, the two writes with no WAIT, `SCRIPTS`). After the fixes, 8 passed by name.
- `factory.py check 811`, first run: exit 1 on `test_config_resolution.py::test_retro_after_releases_is_a_whole_number` and `test_defaults.py::test_this_repos_setup_record_is_current`. Fixed and rerun by name: 2 passed.
- `factory.py check 811`, second run: exit 0, "Remote gate passed: run 53066548357". No code was edited after it.
- `sdlc.py records "select count(*), sum(verdict = 'FAIL') from gate_attempt where change not like 'host-%'"` on this repo: `[[1472, 139]]` in 3.96 s. `records --schema` printed five `CREATE TABLE` lines.
- `sdlc.py accept 811`: all three checks passed. `sdlc.py checks 811`: no warnings after the rewrap fix.
- List search: `git grep` for `survey-report`, `sdlc-retro-tests.json`, `test_paths`, `indicators.py` and counts of commands or keys in README, docs and AGENTS.md. The only stale list was `retro.py`'s docstring naming its commands, now updated.

I rewrote the *Records asks first* check in `checks.md` without `sed`. All three acceptance checks pass under `sdlc.py accept 811`, and `sdlc.py checks 811` shows no warnings or problems.

The `sed` line picked out the `READ_ONLY = ( … )` tuple and looked for `"records"` in it. It is now two grep lines that read the file whole:

```sh
grep -qzE 'READ_ONLY = \(([^)]|[[:space:]])*"status"' scripts/sdlc.py
grep -czE 'READ_ONLY = \(([^)]|[[:space:]])*"records"' scripts/sdlc.py | grep -qx 0
```

The first line checks that the pattern still finds the tuple, so a renamed or reshaped tuple fails the check instead of passing it silently. The second passes only while `"records"` is not inside it. The `ALLOW_RULES` line and the skills line are unchanged.

- **Why the odd pattern:** the checks run under `sh` with the system grep (`/usr/bin/grep`, BSD). There, `[^)]*` doesn't cross a newline even with `-z`, so the simpler pattern matched nothing. Adding `[[:space:]]` as an alternative lets it span the tuple's lines, and it still can't run past the closing `)` into `"records"` further down the file.
- **Proof it can fail:** under `sh`, the pattern finds `"status"` and `"groom"` in the tuple and doesn't find `"survey"` or `"records"`. On a scratch copy of `sdlc.py` with `"records"` added to the tuple, it counts 1, so the check fails.

This round changed only `checks.md`, so the earlier gate run (`factory.py check 811`, exit 0) still covers the code.

## Evidence

- Under `sh -c` with `/usr/bin/grep`: the new pattern gave 1 for `"groom"` and `"status"`, 0 for `"records"` and `"survey"`, and 1 for `"records"` in `/tmp/b811/ro/sdlc.py`, the copy with `"records"` added.
- `sdlc.py checks 811`: `[] []`.
- `sdlc.py accept 811`: passed; all three checks true.
