# 674: retro figures name code and keep test time — round 1 build

All 23 requirements are built and nothing is committed; `HEAD` is still `94d0373f`. A full `check 674` passed and stands as this round's gate. All 23 requirements are covered: 19 by tests that I made fail by breaking the code (and then put back), 4 by `checks.md` sections. The build raises no blocking question and one default.

## Slices built

**Part B, the plugin (R1–R13)**
1. **R1–R2:** `indicators.hotspots()` and `indicators.co_change()` now take `kind` and return one list per kind.
   - Each list is ranked on its own and holds at most 10 rows.
   - Pairs whose two files are of different kinds go under `mixed`.
2. **R3:** `_architecture()` passes `_kind(cfg)`, so a host's `retro.test_paths` and `retro.doc_paths` decide where a file is listed.
3. **R4–R5:**
   - Each JUnit case now carries `classname`.
   - The new `indicators.junit_files()` sums cases per file. It uses `file`, else `classname` as given, and never turns a classname into a path.
   - An `ok` reading from `_times()` now holds `files`.
4. **R6–R10:**
   - The JSON run of `sdlc.py retro` keeps a reading, `TESTS_READING` (`sdlc-retro-tests.json`), in the git common dir. It is written through a temp file and holds totals and each failure's kind only (`exited N`, `timed out`, `could not start`, `truncated`, `not JUnit XML`), never stderr or a test's id.
   - `templates/retro.md` gains `## Tests` / `{{tests}}`. `render_report(tests=)` draws the table, and `_last_rows()` reads it back for the next report.
   - With no figures for the report's day, the section is one sentence.
   - `retro --report` and `retro-commit` only read the kept reading; neither runs `retro.test_times`.
   - `TEMPLATE_READS` is unchanged, so `{{tests}}` is optional in an override.
5. **R11–R13:**
   - `sdlc.py record` was rerun, and `drift` now reports nothing.
   - AGENTS.md now says "six writes made with no WAIT", names `TESTS_READING`, and its *Retrospectives* paragraph mentions the reading.
   - `docs/REFERENCE.md` covers the per-kind lists, `files`, the reading, the Tests section and when to point `retro.test_times` at a report a run already left. `skills/retro/SKILL.md` Step 0 and Step 2 use the new keys.

**Part A, this repo's measuring (R14–R23)**
6. **`tests/suite_tally.py`, a pytest plugin plus a by-hand builder (R14–R17):**
   - It is off unless `SUITE_TALLY_DIR` is set.
   - At `pytest_configure` it wraps whatever `Popen.__init__` is at that moment and sets `__wrapped__`, so conftest's `_spawn_git` and `in_process._Guarded` still run beneath it.
   - Each start is counted once against `<path>::<top-level name>`. Starts from the generic wrappers in `HELPERS` (`_git`, `_sdlc` and the like) count against their caller. Starts from test code count against `tests/`.
   - Starts of `gh` and `claude` are also counted against their stand-ins.
   - Each process writes its own tally; a write that fails is a warning.
   - `build` follows `tests/impact_map.py`'s pattern and writes `suite-junit.xml` and `suite-record.json`.
7. **`.sdlc/suite-cost.py` (R19–R21):** two commands, `times` and `processes`.
   - `processes` keeps the top 30 units, then the `tests/` row, then each stand-in.
   - Both refuse a missing, unreadable or older-than-2-days record by exiting non-zero.
   - Both new files are in `test_windows.SCRIPTS`.
8. **Config and docs (R22–R23):** `.sdlc/config.toml` now points `retro.test_times` and a third `retro.indicators` entry at `suite-cost.py`. `docs/CONTRIBUTING.md` explains building the record, next to the impact map's rebuild.

## How each requirement was proved

| Req | What I broke | Test that went red |
|---|---|---|
| R1 | Ranked all kinds together, cut to 10 first | `test_hotspots_rank_each_kind_apart…` (code list came back empty) |
| R2 | Same cut for pairs | `test_a_code_with_code_pair_is_never_pushed_out…` |
| R2 | Mixed pairs sent under their first file's kind | same test (code list filled with code-and-test pairs) |
| R3 | Passed `indicators.classify` instead of `kind` | `test_a_hosts_test_paths_decide…` (`['code'] == ['tests']`) |
| R4 | Turned a classname into a path | `test_junit_files_sums_each_file…` |
| R5 | Summed only the timed cases | `test_times_unset_failed_and_ok` (cases 2 ≠ 3) |
| R6 | Kept the error text instead of its kind | `test_retro_keeps_a_reading…` (stderr text showed up) |
| R7 | Signed the change as `last − value` | `test_the_tests_table_reads_back…` |
| R8 | Dropped the day check | `test_tests_without_figures_is_one_sentence` (an old reading drew a table) |
| R9 | Made the report run `_times()` itself | `test_retro_commit_renders_the_kept_reading…` ("retro-commit ran retro.test_times") |
| R10 | Added `{{tests}}` to `TEMPLATE_READS` | `test_tests_is_not_a_template_read…` |
| R12 | Put back "five writes" | `test_agents_md_names_every_state_write` |
| R14 | Removed the `SUITE_TALLY_DIR` guard | `test_off_unless_asked…` |
| R15 | Used the full qualname | `test_a_start_is_named_by_the_first_script_frame…` (`outer.<locals>.inner`) |
| R15 | Dropped the stand-in count | `test_each_stand_in_is_counted…` |
| R16 | Wrapped the real `__init__`, skipping the wrapper underneath | `test_on_it_goes_around_the_wrapper_underneath` |
| R16 | Narrowed the write's `except` | `test_a_tally_that_cant_be_written…` (traceback, non-zero exit) |
| R17 | Overwrote instead of summing | `test_build_sums_every_worker…` |
| R17 | Ignored a red suite | `test_a_red_run_or_a_failure…` (`0 == 1`) |
| R19, R20 | Multiplied `MAX_AGE` by 100 | `test_times_gives_the_kept_report…`, `test_processes_are_indicator_rows…`, `test_a_stale_record_exits_non_zero…` |
| R20 | Raised `TOP` to 90 | `test_the_widest_process_rows…` (23,912 is not under 20,000) |
| R21 | Set one copy of `MAX_AGE` to 3 days | `test_the_builder_and_the_reader_agree…` |
| R21 | Removed `suite-cost.py` from `SCRIPTS` | `test_both_are_held…` and `test_every_script_is_a_windows_script` |

- **R11** is proved by the gate's drift check; `drift` reports nothing.
- **R13** (its prose), **R18**, **R22** and **R23** are `checks.md` sections. All four pass through `sdlc.py accept 674` with no warnings.

Every piece of code was put back with Edit and its test rerun green.

## Tests added
- **`tests/test_indicators.py`:** 3 new tests, and 5 rewritten to the keyed shape and `classname`.
- **`tests/test_retro.py`:** 6 new tests. Updated: `SECTIONS`, `test_render_report_takes_the_figures_whole`, and 3 existing tests for `hotspots["code"]` and `files`.
- **`tests/test_suite_cost.py`:** new file, 15 tests.
- **`tests/test_modules.py`:** `test_agents_md_names_every_state_write` now checks the new count and name.

## Notes
- **The spec said `-n auto`; I didn't follow it exactly.** `run_suite()` uses `SDLC_CPUS` workers when set and `auto` otherwise, as `impact_map.run_suite()` does. In a plain shell that is `-n auto`.
- **Nothing proves the `could not start` kind.** It only happens when `sh` itself can't start, so the test covers `exited`, `not JUnit XML`, `timed out` and `truncated`.
- **Docs that restate the changed lists.** I searched README, docs, guide, skills, AGENTS.md and the factory README for the hotspot keys, the report's sections, the "writes made with no WAIT" count, the retro's write list and lists of `.sdlc/*.py` scripts and test helpers. The ones that needed it are updated. `docs/PROCESS.md`'s "writes:" node lists what the WAIT writes, and the reading is state, not an artifact, so I left it.
- `plan.md` is the unfilled scaffold; I didn't use a plan. `notes.md` is not written.

- DECISION: [default] Run the suite record's build on `SDLC_CPUS` workers when set, else `-n auto`, as the impact map's build does? Going ahead with that unless told otherwise.
  - OPTION: `SDLC_CPUS` or `auto` — matches `tests/impact_map.py` and keeps a build inside a session's share; a plain shell still gets every core
  - OPTION: always `-n auto` — exactly the spec's words; a build started inside a factory session would take every core
  - WHY: the spec's Design says the build follows `tests/impact_map.py`, and that is what it does

- PERSON: after it lands, from the main checkout, the maintainer:
  1. Run `uv run --group dev python tests/suite_tally.py build` while no gate is running.
  2. Run `uv run --quiet --script .sdlc/suite-cost.py processes | head` and expect `tests/`, `tests/fake_gh.py` and `factory.py::_changed_with_fork` near their measured counts.
  3. Run `sdlc.py retro`, then `retro --report` the same day: `tests.times.state` should be `ok` with about 11,396 cases, and `## Tests` should show a table.

## Evidence

- `uv run --group dev pytest -q tests/test_indicators.py`: 100 passed.
- `uv run --group dev pytest -q -n 1 tests/test_retro.py -k "Tests or tests or test_times or report or retro_commit or experience or hotspot or architecture or sections"`: 459 passed, 1 failed. The failure was `test_render_report_takes_the_figures_whole`, which pins `render_report`'s keyword list. I added `tests` to its list, and it is covered in the green `check` below.
- `uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py tests/test_windows.py`: 423 passed.
- `uv run --group dev pytest -q -p no:randomly tests/test_indicators.py tests/test_suite_cost.py tests/test_windows.py tests/test_modules.py::test_agents_md_names_every_state_write`, after formatting: 524 passed.
- `uv run --group dev pytest -q -p no:randomly tests/test_defaults.py tests/test_feature_map.py tests/test_skills.py tests/test_nothing_local.py tests/test_round_gate.py tests/test_spawn_git.py tests/test_static_gate.py tests/test_modules.py tests/test_function_heat.py`: 1203 passed.
- `uv run --group dev ruff check scripts/ tests/ .sdlc/ plugins/`: all checks passed. `uv run --group dev ruff format --check .`: 531 files already formatted.
- `uv run --quiet --script scripts/sdlc.py record`: wrote `.sdlc/setup.json`. `uv run --quiet --script scripts/sdlc.py drift`: `breaking`, `refresh` and `report` all empty.
- `uv run --quiet --script scripts/sdlc.py accept 674`: passed, all four checks true, no problems or warnings.
- `uv run --quiet --script …/factory.py check 674`: ran the gate and ended at "✔ Validation passed". It also warned that the gate mirror's Actions budget runs out about 2026-12-31. The rerun printed "this code already passed an earlier check (2026-12-29T14:47:17Z) … nothing ran" and exited 0.

All four acceptance checks in `checks.md` now pass the factory's read-only list, so the factory can run them before the landing instead of you. I didn't change any code, so the green gate from before still stands.

The list allows only `grep`, `ugrep`, `cat`, `head`, `tail`, `wc`, `test`, `[`, `true`, `false` and read-only `git`, and no glob. Three checks broke those rules:

- **No gate loads the tally (R18):** the `*.yml` glob and the `ls` are gone. It now checks that `.github/workflows` exists with `test -d`, then searches the gate files with `grep -rlE … check.sh tests/remote_gate.py tests/conftest.py .github/workflows | grep -c . | grep -qx 0`. The folder search also covers any workflow added later.
- **This repo's retro reads the kept record (R22):** `sed -n 4p` is now `tail -1`, after `grep -A3 '^indicators = \['`. It still pins the third indicator command.
- **Contributing names the suite record (R23):** `sed` was only there to keep the record's build command in the same section as the impact map's rebuild. One whole-file grep now does that: it matches from the map's build command to the record's with no `#` between, so no heading can come between them. The other three phrases are now whole-file `grep -qzE`.
  - `grep` here is ugrep, where `[^#]` doesn't match a newline even with `-z`, and BSD grep refuses a repeat count over 255. So the gap pattern is `([^#]|[[:space:]])*`, which crosses lines in both ugrep and GNU grep.

To confirm, I ran each block through the factory's own read-only judge, `landing.read_only_command()`, and all four came back clean. Two quick runs showed the rewritten checks still fail when they should: the gate check exits 1 when pointed at a file that names the tally, and the section grep exits 1 when started from the next heading.

## Evidence

- `uv run --quiet --script scripts/sdlc.py accept 674` came back `passed: true`, all four checks exit 0, with no problems or warnings. The run before the last fix had failed the R23 check with exit 2, on ugrep's "maximum repetition exceeds 255".
- `landing.read_only_command()` on each `checks.md` block, loaded through `factory.py`, returned `None` for all four.
- `printf 'a\nb\n' | grep -qzE 'a[^#]*b'` exited 1 and `'a([^#]|[[:space:]])*b'` exited 0. `grep --version` reports ugrep 7.8.4.
- The R18 grep with `tests/suite_tally.py` added to its files exited 1. The R23 grep started from `### The round gate off this machine` exited 1.
