---
id: 453
slug: close-values-escape-hidden-characters-and-the-copy-test-tells-failure
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 453 — Close values escape hidden characters, and the board's Copy test tells failure from success · plan

> How 453 is built, written after reading the code: a Tier 1 whose Approach touches three files.

## Files to change

- `plugins/factory/scripts/landing.py`: `_close_value()` escapes each Cf, Zl and Zp character of
  the JSON it returns as `\uXXXX` (`\UXXXXXXXX` past the BMP), through `unicodedata.category()`.
  Nothing else in the module changes; the value's callers (`close_keys_set()`) are untouched.
- `tests/test_land.py`: one test beside 452's close-key tests, calling `_close_value()` directly.
- `tests/test_board_browser.py`: the register drawer's Copy assertion, which accepted either text,
  becomes two forced cases. The board (`scripts/board.html`) is unchanged.

## Work order

1. The escape: the test first (red on the raw characters), then the escape.
2. The Copy test: the granted case (a context with `clipboard-read`/`clipboard-write` granted)
   waits for `Copied` alone; the rejected case overrides `navigator.clipboard.writeText` with a
   rejecting function through `add_init_script` and waits for `Copy failed` alone.

## Tests

- `test_a_close_value_escapes_hidden_characters`: a value holding U+202E, U+200B, U+2028 and a
  past-BMP format character (U+E0001) renders none raw, each as its escape; a value with
  non-ASCII letters renders byte for byte as `json.dumps(..., ensure_ascii=False)` does.
- `test_the_next_seeds_copy_says_copied`, `test_the_next_seeds_copy_says_when_it_failed`: R10's
  two branches of Copy, each waiting for its own text alone.

## Rollback

Nothing outside the repo: `git revert` undoes it all.
