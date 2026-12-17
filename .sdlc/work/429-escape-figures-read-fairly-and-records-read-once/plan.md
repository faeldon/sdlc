---
id: 429
slug: escape-figures-read-fairly-and-records-read-once
kind: plan
created: 2026-12-17
updated: 2026-12-17
---

# 429 — The retrospective's escape figures read fairly, and each change's records are read once · plan

> Written after reading `bugs_retro()`, `_review_at()`, `_on_paths()`, `report_figures()`,
> `process_views()`' `escapes`, `render_report()`'s escapes table, `_records_at()`, `sdlc._git()`
> and `factory.py`'s `git_memo()`/`_git_class()`/`_git_call()`, and the fixtures in
> `tests/test_bugs.py` and `tests/test_retro.py`.

## Files to change

- `scripts/retro.py`
  - `bugs_retro()`: `attributed` carries the introducer's close date; a `close_rate()` beside
    `window_rate()` (R1); `older`/`unplaced` on `now` (R2); `by_version` (R5, R6); each escape's
    findings get `names`, each row `named` (R7, R8). `window_rate()`, `by_way`, `trend` untouched.
  - `ESCAPE_HORIZON_DAYS = 28` beside `RATE_MIN_CHANGES`.
  - `_names()` (new, pure) and `_bug_text_at()` (the register at a fixing change's commit).
  - `process_views()`: `escapes` gains `by_close`, `previous_by_close`, `older` (additive).
  - `render_report()`: the escapes table's `Rate`/`Previous rate` headers say "by report date",
    then a by-close sentence and a by-version table with its horizon and `not_yet` line.
  - `_evidence()`: each host command runs under `sdlc.git_memo_off()` (R12).
  - `retro()`, `retro_report()`, `retro_insights()`: body under `with sdlc.git_memo():` (R11).
- `scripts/sdlc.py`: `_GIT_MEMO`, `_GIT_KEPT`, `_GIT_PASSED`, `_main_thread()`, `git_memo()`,
  `git_memo_off()`, `_git_class()` (a copy of `factory.py`'s, pinned), and `_git()` reading
  through the memo (R11).
- `skills/retro/SKILL.md`: the escapes paragraph names `names`/`named`, `by_close`, `older`,
  `by_version`; the layers read `names`; `on_paths` is "shares a file only" (R9).
- `docs/REFERENCE.md` *Retrospectives*: the same, in the host-facing words (R9).
- `tests/test_bugs.py`: R1, R2, R4, R5, R6, R7, R8 tests.
- `tests/test_retro.py`: R3 (report labels), R11–R14 (memo), the `_git_class` pin.
- `.sdlc/work/429-…/notes.md` (new): `## Git reads per retro()`, before and after (R10).
- `.sdlc/work/429-…/checks.md` (new): *Escape findings read by names* (R9), *Profile recorded*
  (R10).

### Where the build departed from the design

- `by_close` is `rate.by_close = {"window", "previous"}`, not a key inside `rate.window` and
  `rate.previous`, so `rate.previous` keeps its pinned shape. A window's by-close escapes are
  counted by whether the introducer is one of the changes that window closed (the same lists that
  give its `changes`), not by comparing close dates against the retrospective's date; the two
  agree on real history, and the membership never splits a change from its own window.
- `process_views()` is unchanged: its `escapes` dict is pinned whole in `tests/test_retro.py`, so
  the report reads the new readings from `bugs.rate` (`_readings_text()`).
- `_review_at()`'s findings carry `reason` too, which `_names()` reads.
- The register at a fixing change's commit is read by `_bug_texts_at()` (`_register_at()` was
  already taken).
- The memo is opened by a `_memoised` decorator on the three entries.
- `report_figures()` reads `_cost()` and `_pipeline()` before, and each change's `release` after,
  the passes that read the change's records, so the per-change `tag --contains` (a write to the
  pinned classifier) no longer empties the memo between them (profile in `notes.md`).
- The `_git_class()` pin is in `tests/test_factory_eval.py`, beside the `on_paths` pin, where
  `factory.py` is already loaded.

## Work order

1. **Profile before** (R10): a throwaway script outside the repo builds ten factory changes with
   the test helpers and counts `_git()` processes per `retro()` by calling function; the suite's
   `tests/test_retro.py` durations summed. Both into `notes.md` before any memo code.
2. **By close** (R1–R4): `close_rate()`, `older`, `unplaced`; the process view's keys; the
   report's labels and sentence. Tests in `test_bugs.py`, a `render_report()` test.
3. **By version** (R5–R6): `ESCAPE_HORIZON_DAYS`, `by_version.shown`/`not_yet`; its table in the
   report.
4. **Names** (R7–R9): `_names()`, the register at the fixing commit, `named`; skill and
   REFERENCE prose; `checks.md`'s first section.
5. **The memo** (R11–R13): core's memo and classifier, pinned to the factory's; `retro()` and
   friends open it; `_evidence()` suspends it; equality with and without it.
6. **Profile after** and the bound (R10, R14): rerun the script and the durations, write the
   after tables, set R14's number below the before per-change count; `checks.md`'s second
   section.

## Tests

- R1: `test_the_escape_rate_by_close_counts_bugs_by_their_change_s_window` (a bug reported after
  the window from a change closed in it counts; one from an older change doesn't).
- R2: `test_an_escape_from_an_older_change_is_counted_older` (`older` 1, the reported rate still
  counts it; an unattributable introducer is `unplaced`).
- R3: `test_the_report_names_each_escape_reading` (`render_report()` text holds "by report date",
  "by the window its change closed in" and the older count).
- R4: the existing pins in `test_bugs.py`/`test_retro.py`, and
  `test_adding_by_close_leaves_the_reported_rate_alone`.
- R5: `test_the_rate_by_version_counts_a_bug_within_the_horizon` (day 28 in, day 29 out).
- R6: `test_a_version_short_of_the_horizon_is_not_yet` (10 days: no rate, in `not_yet`).
- R7: `test_a_finding_names_an_escape_only_when_the_bug_cites_it`, plus a parametrised `_names()`
  table.
- R8: `test_a_fixed_bug_with_no_entry_at_its_fix_reads_names_null`.
- R9: `checks.md` *Escape findings read by names*.
- R10: `checks.md` *Profile recorded*.
- R11: `test_the_memo_is_closed_after_retro_returns_or_raises`,
  `test_a_read_outside_retro_is_never_kept`, `test_core_s_git_class_is_the_factory_s`.
- R12: `test_evidence_runs_with_no_memo_open`.
- R13: `test_the_memo_changes_no_figure`.
- R14: `test_git_reads_grow_by_at_most_the_bound_per_change`.
- R15: `./check.sh` through the factory's `check 429`.

## Rollback

`git revert` undoes all of it: nothing is written outside the repo, no config key or trailer is
added, and the new JSON keys are additive. The memo is in-process and lives for one call.
