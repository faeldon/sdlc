# Plan

> How 315 is built, written after reading the code: the files it changes, the order of its slices,
> the test each owes, and what a revert wouldn't undo.

## Files to change

- `tests/test_windows.py`: a new `_helper_findings()` beside `_unencoded()`. For each portable
  test, it collects the module-level functions the test calls by name, in its own file and in
  `tests/conftest.py`, and the ones those call in turn (transitively). Fixtures are reached the
  way pytest reaches them (round 1): through a portable test's parameters and a reached
  fixture's, and every `autouse=True` fixture once the file has a portable test. It reuses `_calls`-style
  AST walks, `_keywords()`, `_is_os_open()` and `_portable_tests()`. In each helper's body it
  flags a `read_text`/`write_text`/text `open` with no encoding (the `_unencoded()` rule), a
  `subprocess.run` in text mode with no `encoding=`, and a write with no `newline=`
  (`_unlf_writes()`'s rule, applied to the helper's source). A parametrized test runs it over
  every test file, and a second test shows a planted helper being caught.
- `tests/test_sdlc.py`: `_git()` gets `encoding="utf-8", errors="replace"`. The write in
  `test_mark_spec_records_the_blob_of_spec_md` gets `newline="\n"`. I also fix every other
  helper the new check finds in this file or any other test file.
- `scripts/factory_records.py`: one `_text_or_empty(path)` returns the file's text (UTF-8,
  `errors="replace"`) or `""` with no file. It lets `OSError` through, so each caller keeps its
  own handling. The name differs from the intent's `_read_text` because `sdlc.py` already has a
  `_read_text` that returns `None`, and the two shouldn't share a name with different contracts.
  - Routed through it: `specifying()`'s `text_of` (identical already), `reading()`'s decision
    and ledger reads, `confirmed_defaults()`, and `card_reading()`'s ledger read. That last one
    is strict today and has no `try`, so a stray byte in `decisions.md` raises out of a board
    card.
  - Kept apart, each saying why beside its read (`open_ledger()` and `vouched_in()` by a comment,
    `_terms()` by the docstring it already has). The shape test names `open_ledger()` and
    `_terms()` as the two allowed to keep the `… if … is_file() else …` form:
    - `open_ledger()`: ship's reader reports an undecodable ledger as a problem, so ship refuses
      rather than ticking defaults past bytes it couldn't read.
    - `vouched_in()`: it reads the ledger as `factory.py`'s `vouched()` does, strictly, so the
      two agree on what vouches.
    - `_terms()`: a copy pinned to `factory.py`'s by `tests/test_hand_gate.py`.

## Work order

1. **The helper check.** Write the planted-helper test and the parametrized check (red: the
   planted one isn't caught yet, and `_git()` fails the check). Then build `_helper_findings()`
   and fix each helper it finds, `_git()` and the line-3256 write included (green). As built:
   the check found about 120 sites in 20 test files and `conftest.py`'s `gh` fixture. Most were
   `write_text(..., encoding="utf-8")` with no `newline=`; a few were `git` helpers with
   `text=True` alone. Each got the missing keyword and nothing else.
2. **One file-or-empty read.** Write the tests:
   - `card_reading()` and `confirmed_defaults()` read past a stray byte in `decisions.md`
     (red: `UnicodeDecodeError` and `set()`).
   - An AST check that no `read_text(...) if ….is_file() else ""` is left in
     `factory_records.py` outside the helper (red).
   Then add `_text_or_empty()` and route the readers through it (green).

## Tests

- `test_every_portable_test_s_helpers_name_their_encoding[*]`: Outcome 2, and through it
  Outcome 1 for `_git()`.
- `test_an_unencoded_helper_of_a_portable_test_is_caught`: Outcome 2's "a test shows it catches
  one".
- `test_a_stray_byte_in_the_ledger_reads_past_it`: Outcome 3's behaviour.
- `test_factory_records_reads_file_or_empty_through_one_helper`: Outcome 3's "one helper".
- Outcome 1, CI's Windows job on `main`, can only be seen once this lands. Locally the portable
  set is run with `-m portable`.

## Rollback

Nothing outside git: the change edits tests and one pure reader. `git revert` undoes all of it.
