# 447 — Plan

> How the change is built, written after reading the code: what changes, in what order, and how
> each part is proved.

## Files to change

- `scripts/sdlc.py`: a new `serves_of(text)`, `frontmatter_list(text, "serves") or None`, so a
  missing line, `serves: []` and a bare `serves:` all read as None. Used by the three readers of
  the line: `load_change()` (`rec["serves"]`), `_change_record()` (`rec["serves"]`, the closed
  change's record `retro` reads), and `artifact_gaps()`. `serves_errors()` loses its
  `if not serves` branch (`serves: empty`), unreachable once no reader passes `[]`.
- `scripts/retro.py`: no change. It reads `serves` only from the records (`_change_record()` for
  closed changes, `load_change()` for open ones), so `unlinked` (`serves is None`) follows.
- `plugins/factory/scripts/factory.py`: no change. `serving_clause("[]", …)` finds no outcome id
  and already words it `serving no outcome`; a test pins it.
- Tests: `tests/test_sdlc.py`, `tests/test_output_checks.py`, `tests/test_retro.py`,
  `tests/test_factory_seed.py`.

## Work order

One slice: the helper and its three call sites, with the tests below written first and seen red.

## Tests

- `test_with_a_product_doc_every_open_change_says_what_it_serves` (`test_sdlc.py`): `[]` and a
  bare `serves:` give no `vet` problem (was `serves: empty`).
- A new test in `test_sdlc.py`: with no product doc, `[]` and a bare `serves:` give no problem
  (was `serves: set, but there is no product doc`), and `load_change()` reads both as None.
- A new test in `test_sdlc.py`: a building change with `serves: []` or a bare line, under a
  product doc, has no `serves` need in `needs_of()` and isn't in the needs-you column.
- A new parametrized test in `test_output_checks.py`: `[]` and a bare line give exactly the
  missing line's gap with a product doc, and no gap without one.
- `test_retro.py`: closed changes with `serves: []` and a bare `serves:` count under `unlinked`,
  never `none`.
- `test_factory_seed.py`: `serving_clause("[]", …)` is `serving no outcome`.

## Rollback

`git revert` undoes all of it: nothing is written outside the repo.
