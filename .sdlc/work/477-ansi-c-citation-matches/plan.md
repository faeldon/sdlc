# 477 — Plan

> How the change is built, written after reading the code: the files, the order, the tests.

## Files to change

- `plugins/factory/scripts/evidence.py`: `_command_key()` gains a quote-aware word reader
  (`_command_words()`), an ANSI-C decoder (`_ansi_c()`) and its one canonical form
  (`_ansi_c_word()`); `_part_run()` reads a part's words from `_command_words()` rather than
  `str.split()` of its key, so a quoted non-ASCII space stays in its word there too; the refusals'
  shown commands go through `_shown()`, which escapes a non-ASCII space. The docstring's
  judgement paragraph says the rule once.
- `tests/test_evidence_record.py`: the tests. (The intent names `tests/test_evidence.py`, which
  tests this repo's own `.sdlc/evidence.py`, a different module; the factory evidence check's tests
  live in `tests/test_evidence_record.py`.)

Reused: `ECHO_EXIT_RE`, `_redacted()`, `_judged()`/`_call()`/`_parted()` in the tests.

## Open question answered

The record (`build/*.evidence.md`) stores each call's command as the session ran it
(`evidence_run_text()`), and no key is stored; the one stored digest, `Replaced:`, is of a reply's
citations, so it changes only for a citation holding a `$'…'` word or a quoted non-ASCII space, as
the intent says. The key is built at compare time, on both sides.

## Work order

1. The key: `_command_words()`, outside quotes any whitespace a word break (today's `split()`),
   inside `'…'` and `"…"` runs of ASCII whitespace collapsed to one space and any other kept,
   a `$'…'` word decoded by bash's rules and written back in one form; an open quote keys as
   today; a command with no `$'` and no non-ASCII space takes today's path unchanged.
2. Matching parts: `_part_run()` on `_command_words()`.
3. The shown call: `_shown()` in every refusal that quotes a citation, a call or a key.

## Tests

- `test_an_ansi_c_word_keys_by_its_value`: each escape on either side, the near miss, an open
  `$'`, today's keys unchanged.
- `test_a_quoted_non_ascii_space_is_part_of_its_word`: NBSP inside each quote kind.
- `test_a_citation_with_an_ansi_c_escape_matches_its_call`: through `evidence_problems()`, either
  side, as a part, and the near miss refused with the call shown escaped.

## Rollback

`git revert` undoes it all: nothing is written outside the code.
