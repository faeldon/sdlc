I built 302 and the tests pass. `start` now puts the hold first only for a `depends_on:` wait or an overlap in the same code. A smaller overlap is still shown with its measure, but `yes` comes first and the hold is taken only when typed. Everything is uncommitted, and `HEAD` is still `6b28d3ba`.

This reply reruns every cited command unpiped. The first report's lint citation was the edit-and-fix pair, and its last run had exited 1 on two long lines in the tests, fixed before the next run. It is now cited as `ruff format --check` plus `ruff check`, which passes.

**Plan.** `plan.md` is written. Since then it gained two things beyond its first draft:
- TOML, YAML and JSON files have no spans.
- `_string_after()` is a per-line scan that skips one-line strings and `#` comments. It replaced a plain toggle on `'''`. Run on `factory.py` itself, the toggle lost every span after a `'''` inside a one-line string, `waits_on` among them. A case in the R3 test pins this: under the old toggle, `def after` read as inside a string.

**Slices.** I saw each test fail first, for the reason I expected.
1. **Symbols (R2, R3).** `named_symbols()` and `symbol_spans()`, tested by `test_named_symbols_reads_spans_and_never_a_path` and `test_symbol_spans_cover_defs_assignments_and_sections` (both portable).
2. **The measure on each wait (R1, R4–R6).** `overlap_of()`, `_hunks()` and `_names_span()` are new, and each wait gets `hold`. Tested by:
   - `test_an_edits_wait_carries_its_overlap`
   - `test_a_named_function_the_open_change_edits_is_touched`
   - `test_a_rewrap_is_layout_only`
   - `test_a_hold_is_offered_only_for_the_same_code`, which covers the evidence.py case, the run_state.py case, the rewrap, the named function edited, and `depends_on` alone.
3. **The wording (R7).** `wait_text()` is new and `wait_lines()` uses it. Tested by `test_each_wait_is_shown_with_its_measure`. 291's `test_the_preview_names_each_wait` is unchanged and passes.
4. **The question (R8, R9).** `held_question()` has both forms now, and `hold` gains `first`. Tested by `test_a_mixed_wait_holds_only_on_the_same_code` and `test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed`, which covers the change form and the seed form.
5. **The docs (R11).** The rule is in `waits_on()`'s docstring, the build skill's two paragraphs and the factory README. Tested by `test_the_hold_rule_is_stated_where_it_is_read`.

**291's tests (R10).** Five comparisons of whole `waits_on` entries now compare only `change` and `why`: four in `test_factory.py` through a `_said()` helper, one in `test_factory_seed.py`. 291's two `hold ==` comparisons gain `first: True`.

**Runs this round.**
- The slice tests: 2, 6, 2, 2 and 1 passed.
- `ruff format --check` and `ruff check` on the three changed Python files: clean.

**Runs from the first report, cited unchanged.**
- `test_factory.py` and `test_factory_seed.py` with `-n 4`: 90 passed.
- The portable tests in `test_factory.py`: 4 passed.
- Six static-invariant files: 782 passed.

**Not cited.** `test_train.py` with `-n 4` passed (216, 1 skipped), but it overran the foreground timeout and finished in the background, so it has no exit in my session.

`notes.md` has nothing left in it.

- DECISION: [default] TOML, YAML and JSON files get no spans, following the spec's edge case ("has no spans … reads `mentioned only`") over R3's "any other file". Going ahead with no spans unless told otherwise.
  - OPTION: no spans for data files — a named config key is never the same code, so its hold is typed only; matches the edge case
  - OPTION: R3 as written — top-level keys become spans, so a named key the open change edits holds; contradicts the edge case
  - WHY: the spec's edge-case line names TOML and YAML explicitly, and a shared key is what the train's resolver absorbs
- DECISION: [default] Each overlap entry also carries `unread` (git couldn't read the path), beside R1's fields, and `wait_text()` joins several paths' measures with ` | `. Going ahead with both unless told otherwise.
  - OPTION: `unread` field, ` | ` join — the "unread holds" edge case shows in the data and the wording; ` | ` can't clash with `; sensitive` or the answers' ` / `
  - OPTION: no field, `; ` join — exactly R1's list; an unread path looks like an empty measure, and `; ` runs into `; sensitive`
  - WHY: the spec's edge case needs an unread path to hold and be named, and R7 leaves the join between paths open

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory.py -k "named_symbols or symbol_spans"
$ uv run --group dev pytest -q tests/test_factory.py -k "overlap or touched or layout_only or same_code"
$ uv run --group dev pytest -q tests/test_factory.py -k "shown_with_its_measure or preview_names_each_wait"
$ uv run --group dev pytest -q tests/test_factory.py -k "mixed_wait or small_overlap"
$ uv run --group dev pytest -q tests/test_factory.py -k "stated_where"
$ uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py
$ uv run --group dev pytest -q -m portable tests/test_factory.py
$ uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_windows.py tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory.py tests/test_factory_seed.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory.py tests/test_factory_seed.py
