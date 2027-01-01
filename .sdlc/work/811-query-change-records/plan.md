---
id: 811
slug: query-change-records
kind: plan
created: 2027-01-01
updated: 2027-01-01
---

# 811 — Query a repo's change records, and see when a test last failed · plan

> The builder's plan for the spec's requirements: the files it touches, in the order it built
> them, and what proves each requirement.

## Files to change

- `scripts/change_records.py` (new): the schema, `build()`, `gate_records()`, `match()`,
  `failures()`, `open_read_only()` and `run()`; pure, handed `run_records` for every record read.
- `scripts/run_records.py`: `session_lasts()`, `parse_costs()`'s own rule for a session's total
  line, now shared with the module.
- `scripts/retro.py`: loads the module; `_ran_on()`; `_times()` gives its cases and `_slowest()`;
  `_tests()` adds `failures`; `TEST_CASES` kept by the JSON run; `RECORDS_FILE` and
  `cmd_records()`; `_records_readers()` and `_folders_removed()` batch the reads; host rows;
  the report's failures table; the survey's `failures`.
- `scripts/sdlc.py`: `retro.guards` in `CONFIG_KEYS` and `LIST_KEYS`; the `records` command.
- `tests/test_change_records.py` (new): R1 to R15.
- `tests/test_modules.py`: the module's purity pin; the two writes with no WAIT.
- `tests/test_windows.py`: the module in `SCRIPTS`.
- `tests/test_retro.py`: the survey rows' new field, `render_report()`'s new keyword, the Tests
  section's second sentence.
- `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `skills/retro/SKILL.md`,
  `skills/survey/SKILL.md`: R18.

## Work order

1. The module and its tests over an in-memory fixture (R2 to R6).
2. The retrospective's side: `_ran_on()`, the kept cases, `records`, the failures, the host rows.
3. Batch the history reads once the build took 35 seconds on this repo (now about 4).
4. The report and the survey.
5. The docs and `checks.md`.

## Tests

`tests/test_change_records.py` holds a test for each requirement but R3's text rule, R17 and
R18, which `checks.md` proves; R3's purity and R18's Layout row are also in `tests/test_modules.py`,
R16 in `tests/test_windows.py` and the `portable` marks on R4's and R6's tests.

## Rollback

`git revert` of the change's commit. It leaves `sdlc-records.sqlite` and `sdlc-retro-cases.json`
in the git common dir, which nothing then reads: `rm .git/sdlc-records.sqlite
.git/sdlc-retro-cases.json` in the main checkout removes them, losing nothing.
