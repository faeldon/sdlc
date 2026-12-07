# Plan

> Tier 1 with a plan because its Approach touches more than a couple of files: the files, the
> order and the tests, written after reading the code.

## Files to change

- `tests/test_windows.py`: `SCRIPTS` gains `scripts/board.py`, `scripts/factory_records.py`,
  `plugins/factory/scripts/run_state.py` and `autopilot.py`; the one-file test
  `test_every_factory_module_is_a_windows_script` becomes a glob of both script folders (trackers
  included) against `SCRIPTS`.
- `.sdlc/function-heat.py`: `FILES` gains every factory module (`evidence.py`, `parking.py`,
  `run_state.py`, `autopilot.py`); its docstring stops counting "four scripts". Eight files at
  `TOP = 15` print about 23k characters at their widest, past retro's 20k `EVIDENCE_LIMIT`
  (`test_this_repos_rows_stay_under_the_evidence_limit`), so `TOP` drops to 12 (about 18.4k).
  `tests/test_function_heat.py` gets a test that every `plugins/factory/scripts/*.py` is in it.
- `scripts/factory_records.py`: a copy of `factory.py`'s `CONTROL_RE`, pinned for free by
  `test_every_shared_name_is_the_factorys`; `read_park()` drops it from `resource` and `holder`;
  its `read_park()` and `capped_park()` docstrings name `parking.py`; a `text_of()` helper, local
  to `specifying()`, for its three read-text-if-file lines (`reading()`'s like line is left).
- `plugins/factory/scripts/parking.py`: `read_park()` drops `factory.CONTROL_RE` the same way.
- `scripts/sdlc.py`: the comment above `PARK_DEADLINE_DEFAULT` names `parking.py`'s `_park()`;
  one `_checked_now()` for `check_update()` and `_write_ci_cache()`.
- `AGENTS.md`: the factory's host commands sentence names `shots` (`[ui] serve`, `[ui] shoot`).
- `tests/test_modules.py`: an ESC record in `PARK_RECORDS` (both readers alike), a test that it
  reaches neither reader's fields, `CONTROL_RE` in `RECORD_NAMES` and the park pin set.

## Work order

1. Windows rules: the glob test (red: four scripts missing), then the list; fix any rule they break.
2. Heat: the test (red), then `FILES`.
3. Park control characters: the ESC test on both readers (red), then `CONTROL_RE` in each.
4. Prose: docstrings, the comment, AGENTS.md's sentence. No behaviour.
5. Refactors under their existing tests: `specifying()`, the two cache writers.

## Tests

- `test_every_script_is_a_windows_script` — the outcome that a new script fails until listed.
- `test_heat_reads_every_factory_module` — `function-heat.py` reads every factory module.
- `test_a_park_s_control_characters_reach_no_reader` — an ESC in `RESOURCE:`/`HOLDER:` reaches
  neither reader; the ESC record in `PARK_RECORDS` keeps the two readers equal.
- Refactors: `tests/test_base_ci.py`, the update-cache tests and the `specifying` tests, unchanged.

## Rollback

Nothing outside the repo is written: `git revert` undoes it all.
