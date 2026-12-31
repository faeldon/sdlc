I've fixed the one kept change: a damaged copy of the register that `_whole()` let through no longer crashes the readers, and the full gate is green. Nothing is committed.

## Kept change

- **code, `scripts/register_github.py:225`:** I widened the shape check rather than catching `KeyError`/`TypeError` in each reader, because catching would also hide real coding errors in `view()`.
  - `_whole()` now also checks a holder's `body`, `title` and `state`: each must be text or None.
  - Each comment goes through a new `_comment_whole()`. It needs an `id` key that is an int or None, since `_marked()` and the notes branch subscript it and `_comment_order()` sorts by it. It needs a `body` that is text, since the notes branch subscripts it and readers call `.replace` on it. And `created`, `updated`, `association`, `author` and `url` must each be text or None.
  - A small helper, `_texts()`, does the text-or-None test.

## Tests

`test_a_damaged_copy_counts_as_no_copy` has six new cases:
- a holder body that isn't text;
- a member's notes comment with no `id`;
- a comment whose `id` is text;
- a comment with no `body`;
- a comment whose `body` isn't text;
- a comment whose `created` is an int beside the others' text (the reviewer's sort failure).

The two `id` cases turn the damaged comment into a member's `sdlc:notes:` comment through a new test helper, `_noted()`. That is the branch that reads `c["id"]`, so a plain entry comment wouldn't show the fault. Each case damages one field of a holder that has at least two comments.

All six failed on round 1's code:
- the no-`id` notes comment raised `KeyError: 'id'`;
- the `created` case raised `TypeError: '<' not supported`;
- the non-text body raised `AttributeError` on `.replace`;
- the holder body raised a `TypeError`;
- the text `id` and the missing `body` were served from the damaged copy, so the "read from GitHub again" assertion failed.

## Broken runs (each put back with Edit, then green)

- **The two `id` conditions removed:** only the two `id` cases failed.
- **The comment `body` condition removed:** only the two `body` cases failed.
- **`_texts()` made to return `True`:** only the holder-body and comment-time cases failed.

No new decisions, findings or untestable requirements this round.

## Evidence

- `uv run --group dev pytest -q tests/test_register_github.py`: 168 passed.
- `pytest -q tests/test_register_github.py -k damaged_copy`: 13 passed, after six red on round 1's code.
- `ruff check scripts tests` and `ruff format --check scripts tests`: clean.
- `factory.py check 753`: green, `claude plugin validate --strict` passed. A second run said the code had already passed and ran nothing (exit 0).
