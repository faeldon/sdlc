I addressed all nine kept changes and the three nits. The three code bugs the review found were real: each new test failed for the reason it named before the fix, and passes after. The other new tests pin behaviour the code already had, so they would fail if it were removed. Everything is still uncommitted.

**Kept changes:**
- **User's diff config breaks the hunks:** both diffs in `overlap_of()` now pass `--no-ext-diff --no-textconv --no-color`. `test_a_users_diff_config_changes_no_hunk` sets `diff.external` and `color.ui=always` in the repo and expects `named_fn` touched, with `hold` true. It failed first (`touched` empty, `hold` false).
- **Italics missed:** an italic may now cross one newline, but never a blank line, with its whitespace read as one space. A code span inside an italic keeps its text, with only the backticks dropped, and a `*` inside code opens or closes nothing. Both cases are in `test_named_symbols_reads_spans_and_never_a_path`, which failed first (it gave `The   record`).
- **R4 and edge cases without tests:** insertion, deletion and unread are each covered through `_wait()` (the next three bullets). `_wait()` can now commit the edit, delete the file, write bytes, add files on the base and set git config.
- **Diff against the fork:** `test_the_diff_is_read_against_the_fork_in_its_old_lines` commits the edit to `named_fn` on 288's branch and asserts `touched == ["named_fn"]` with `hold` true.
- **Spans read from the file at the fork:** the same test inserts four lines above `named_fn` twice. With an edit to `named_fn`'s body, it is touched and holds. With an edit to `other_fn` only, nothing is touched and it doesn't hold.
- **Insertion rule:** `test_a_hunk_is_read_at_its_old_lines` (portable) covers `-5,0`, `-3` and `-12,3`. A pure insertion inside `named_fn` through `_wait()` is touched and holds.
- **Deleted path:** in `test_a_deleted_or_unread_path_holds`, 288 deletes `src/run_state.py`; `touched == ["named_fn"]` and `hold` is true.
- **Unread path:** in the same test, a named file that isn't UTF-8 at the fork reads `unread` and holds. `overlap_of(tree, None, …)` now returns `unread`; it failed first with a `TypeError` from the unguarded `numstat` call.
- **Heading match and `function` lines:** `test_a_heading_matches_a_section_or_a_whole_word` (portable) covers:
  - a heading that differs in case and carries backticks;
  - a heading with its `*` dropped;
  - a symbol as a whole word in a longer heading, but not as part of a word;
  - code matching by name only.

  The spans test gains an `export function` and a `function` case in JS. A non-layout edit to the named `.md` section touches it and holds, in the same-code test.

**Nits:**
- The `numstat` call now has the `if fork else None` guard, which fixes the `TypeError` above.
- The sensitive wait in `test_each_wait_is_shown_with_its_measure` now asserts `sensitive` true and `hold` false.
- The section comment now says the hold is first only when a wait's `hold` is true (`depends_on`, the same code, or an unread path), and offered typed otherwise.

**Runs:**
- The new and extended tests: 10 passed, after 3 failed before the fixes.
- `test_factory.py` and `test_factory_seed.py`: 95 passed.
- The portable tests in `test_factory.py`: 6 passed.
- The six static-invariant files: 782 passed.
- ruff format and check: clean.

**`plan.md`:** its Tests section lists this round's new tests. `notes.md` has nothing left in it.

No new decisions this round. D1 (data files have no spans) and D2 (the `unread` field, and ` | ` between paths) are still open defaults from round 1.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_factory.py -k "named_symbols or symbol_spans or heading_matches or hunk_is_read or same_code or against_the_fork or diff_config or deleted_or_unread or shown_with_its_measure"
$ uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory.py tests/test_factory_seed.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory.py tests/test_factory_seed.py
$ uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py
$ uv run --group dev pytest -q -m portable tests/test_factory.py
$ uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_windows.py tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py
