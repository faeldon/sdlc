All 13 requirements are built and the full gate passes. `records` now reuses its file until something it was built from changes, and four new tables answer in any repo, hand-built changes included. The work is uncommitted in the worktree.

## Slices built

1. **`metrics.stops()`** (R1): a stage's stops are gate + question + extra, and `None` when any of the three isn't a number. `summarize()`'s total now calls it. `summarize()` already had a local list called `stops` that hid the new function, so I renamed that local to `stopped`: seven mechanical lines.
2. **Four new tables in `change_records.py`** (R1–R4, R12): `stage`, `review`, `finding` and `fixed_bug`, added after 811's five.
   - A new `reviewed()` fills them from dicts it is handed and parses no text.
   - A value that isn't a number, or text that isn't a string, is null, never 0.
   - `BUILT`, `write_key()` and `read_key()` hold the key, outside `TABLES`.
3. **Filling the rows in `retro.py`** (R1–R6):
   - `_stage_rows()` reads `parse_trailers()`' stages and adds `stops`.
   - `_review_at(show, counts)` now takes a `show`; `bugs_retro()` passes its own.
   - `_fixed_rows()` turns `unknown` into null and never asks GitHub.
   - `_introducer()` is now shared with `bugs_retro()`.
   - Host rows keep numbers and fixed words only, and pass through `_scrub()` before the reported day and the `host-<k>:<n>` label are added.
4. **The key and reuse** (R7–R11):
   - `read_host()`'s first half is split out as `_host_at()`. `_read_hosts()` takes a reader and a `discover` flag.
   - New functions: `_code_digest`, `_records_hosts_key`, `_records_key`, `_records_path`, `_records_reused`, `_records_write` and `_records_current`.
   - `cmd_records` prints `rebuilt`. `_failures()` reads through `_records_current(write=True)` and `_survey_failures()` through `write=False`.
5. **Docs** (R13): `REFERENCE.md`, `FEATURES.md` and the Layout row in `CONTRIBUTING.md`, plus `checks.md` for R13. `accept 812` passes with no warnings.

## Existing tests I changed

- `test_records_rebuilds_its_file_in_the_git_common_dir` assumed a rebuild on every run, which this change removes. It now closes one more change before the broken build, so it still shows the old file stays whole.
- `test_the_file_holds_each_table_and_column` now checks the nine tables.
- `tests/test_stage_lifecycle.py`: the full gate flagged `change_records.reviewed` as reading a change's stage. That's a false positive: `"stage"` there is the table name. I added it to `PASSES_ON` with that reason.

## Proof each test can fail

Each break was made, its test run by name and seen failing on its assertion, then the file's exact bytes restored, the test run green again and the scripts checked unchanged by hash.

- **R1:** `stops()` summed only gate and question → the stage-line test went red. Stage fields defaulted to 0 → the older-line test went red.
- **R2:** review counts defaulted to 0 → the review-state test went red.
- **R3:** `by` forced to null → the `By: code` row went red.
- **R4:** `unknown` kept as text → the fixed-bug test went red. Calling `fixed_bugs()` in the build → the fake `gh` was called and the test went red. That needed a github.com remote added to the test; without one the tracker refuses before calling `gh`, so the test first passed while broken.
- **R5:** introducer forced to null → the join came back empty, red.
- **R6:** a host's reported day left unshaped → the marker showed up in a cell, red.
- **R7:** a null key written → the key test went red.
- **R8:** reuse disabled → the second query rebuilt, red.
- **R9:** each part dropped from the key in turn (base commit, host head, cases, plugin version, config, code bytes, host list) → its own test went red.
- **R10:** a keyless file accepted → red. Only `OperationalError` caught → a non-SQLite file raised `DatabaseError`, red. Unresolvable base given a stand-in, failed-host check removed, unreadable-code error passed over → each test went red.
- **R11:** `_failures()` and `_survey_failures()` each switched back to the in-memory build → the "file was current" assertion went red.
- **R12:** a column added to `failed_test` → the byte-for-byte test went red.
- **R13:** proved by `checks.md`, so no broken run.

## Tests run

- `tests/test_change_records.py`: 53 passed
- `tests/test_metrics.py`: 308 passed
- retro, retro hosts, modules, windows, nothing-local and change-records suites together: 1285 passed
- `tests/test_stage_lifecycle.py`: 52 passed

`plan.md` is still the unfilled scaffold; I wrote no plan. `notes.md` has one open item: each rebuild still runs `claude plugin list` through `_discover()`, and `discover=False` there would skip it.

- DECISION: [default: spec] For the survey, R11's "file unavailable" test stubs `_records_path` to None, not `_ledger_dir`. Going ahead unless told otherwise.
  - OPTION: stub `_records_path` — only the records file is hidden, so the survey still reads its kept cases and the comparison means something; the wording differs from the spec
  - OPTION: stub `_ledger_dir` — the spec's words; it also hides the kept cases, so the survey's figures are all None and the comparison proves nothing
  - WHY: `_failures()` is still tested with `_ledger_dir` stubbed, as written; the survey alone needs the narrower stub
- DECISION: [default: spec] `fixed_bug.introduced_by` is stored as `parse_trailers()` reads it, so a bare number like `introduced_by=042` is stored as `42`. Going ahead unless told otherwise.
  - OPTION: keep the shared reader's value — no second parser, which the constraints ask for; `introducer` still resolves it through `names_change()`; the leading zeros are lost
  - OPTION: reparse the raw line — exact text; a second reader of `Sdlc-Fixes` that could drift from the first
  - WHY: the intent's "existing readers are reused" constraint, and `bugs_retro()` already reads it this way
- PERSON: run `uv run --quiet --script scripts/sdlc.py records 'select stage, count(*), sum(stops) from stage group by stage'` twice in this repo: the first should print `"rebuilt": true`, the second `"rebuilt": false` quickly with the same rows, and after `git commit --allow-empty` on the base branch the next should print `"rebuilt": true`. The maintainer.
- PERSON: run one query in a host repo with no factory, for example `select f.change, f.rank, f.disposition, b.bug from finding f left join fixed_bug b on b.introducer = f.change`, and check it returns rows. The maintainer.
- PERSON: run `/sdlc:retro` and `/sdlc:survey` once each and check the failures table and the "failed in N recorded gates" lines match the last report's figures for the same window. The maintainer.

## Evidence

- `uv run --group dev pytest -q tests/test_change_records.py -n 4` before any code: 26 failed, 27 passed, each failure a missing table or `rebuilt` key. After the code: 53 passed.
- The first run of the neighbouring suites: 100 metrics tests failed with `TypeError: 'list' object is not callable`. After the rename, `pytest -q tests/test_metrics.py`: 308 passed.
- `pytest -q tests/test_retro.py tests/test_retro_hosts.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_change_records.py -n 1`: 1285 passed. `test_survey_writes_nothing` is unchanged and passes.
- `/tmp/p812/prove.py` ran each break with `pytest -x` by name: every break exited 1 with the assertions listed above, and every restore exited 0. `shasum -c` confirmed all scripts restored byte for byte.
- Timing the key in this repo, read-only: the code digest 0.003 s; the whole key, host heads included, about 0.4 s.
- The first `factory.py check 812`: 1 failed, 12590 passed (the lifecycle false positive). `pytest -q tests/test_stage_lifecycle.py` after the entry: 52 passed.
- The final `factory.py check 812` was green, ending `✔ Validation passed`. A rerun said the code "already passed an earlier check … nothing ran", exit 0.
- `ruff check scripts tests` and `ruff format --check scripts tests` are clean.
- `sdlc.py accept 812`: `"passed": true`, `"warnings": []`.
- Docs search: `git grep -n "failed_test\|five tables\|the five\|:memory:\|Built in memory\|built in memory\|rebuilt in memory"` and `git grep -n "sdlc-retro-cases\|TEST_CASES\|test cases it read\|keeps the test\|writes nothing but"` over docs, README, AGENTS.md, scripts, skills and the factory README. They led to updating the `change_records.py` and `retro.py` module docstrings, `cmd_retro`'s docstring, and the failures paragraph in `REFERENCE.md`. `git grep "rebuilds .*each run\|each time it runs"` finds nothing left.

I've rewritten the one acceptance check in `checks.md` so the factory's read-only list passes it, and the factory can now run it unattended before the landing.

**What was wrong:** four of its `grep` lines matched a doc bullet, so each pattern began with `-`. The list reads a word that starts with `-` as grep flags, even after `--`, and counted one of them as a flag that follows symlinks.

**The fix:** I took the leading bullet dash off those four patterns and dropped the `--`. They now start at the backticked table name, for example `` grep -qzE '`stage`:[[:space:]]+each[[:space:]]+`Sdlc-Stage`[[:space:]]+line' docs/REFERENCE.md `` (likewise for `review`, `finding` and `fixed_bug`). Each still needs the table's own bullet text, so a revert of the docs still fails it. The other ten lines are unchanged. I changed no code, so the round's green gate still stands.

## Evidence

- `off_list_checks()`, the factory's own reading of `checks.md`, returns `[]`: nothing refused.
- `read_only_command()` passes each line of the block on its own, and the whole block with its trailing newline stripped.
- `sdlc.py accept 812` still passes, with `"problems": []` and `"warnings": []`.
