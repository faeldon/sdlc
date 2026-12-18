I built 453: a close key's hidden characters now show as escapes in the landing question, and the board's Copy button is tested both ways. Every test I ran passes. The work is uncommitted, and the gate's verdict will be in `build/round-1.gate.md`.

**Slices built**

1. **The escape.** `_close_value()` in `plugins/factory/scripts/landing.py` now replaces each character of category Cf, Zl or Zp with its `\uXXXX` escape (`\UXXXXXXXX` past the BMP). It runs after `json.dumps`, using the standard `unicodedata` module and a `CLOSE_HIDDEN` constant. A value holding none of those characters renders exactly as before.
2. **The Copy test.** `test_the_seeds_drawer_filters_from_the_left` used to accept either `Copied` or `Copy failed`. Now it only checks that the Next up box has a button reading `Copy`. Two new tests share a helper, `_copy_says`, which opens a browser context with clipboard permissions granted. `scripts/board.html` is unchanged.

**Tests added and what they prove**
- **`tests/test_land.py::test_a_close_value_escapes_hidden_characters`:**
  - The value holds a right-to-left override (U+202E), a zero-width space (U+200B), a line separator (U+2028) and a format character past the BMP (U+E0001). The rendered text holds none of them raw, only their escapes.
  - A paragraph separator (U+2029) inside a list is escaped too.
  - Non-ASCII letters (`ürsprung — 起源`) render raw, as before.
  - A missing key still renders as `unset`.
  - Before the fix it failed for the expected reason: the characters came through raw.
- **`tests/test_board_browser.py::test_the_next_seeds_copy_says_copied`:** with the clipboard granted, the button says `Copied` and nothing else. Reading the clipboard back gives the next seed's command.
- **`tests/test_board_browser.py::test_the_next_seeds_copy_says_when_it_failed`:** a script run before the page makes `navigator.clipboard.writeText` reject, and the button says `Copy failed` and nothing else.
- **These tests can fail.** Both Copy tests passed as soon as they were written, because the board's code was already right. So I swapped its two branches (`Copied` and `Copy failed`) in `scripts/board.html` and both tests failed. I then put the line back, and `git status` shows `board.html` unmodified.

**Named tests run**
- The new escape test: 1 passed.
- The browser tests for Copy and the seeds drawer: 3 passed, none skipped.
- 452's close-key tests: 7 passed.
- `tests/test_modules.py` and `tests/test_windows.py`: 440 passed.
- `ruff check` and `ruff format --check` on the three files: clean.

**`plan.md`:** I wrote one because the Approach touches three files, using the template's sections. The build matches it, apart from the past-BMP test character, which is U+E0001 rather than the plan's U+202E.

**`notes.md`:** nothing.

**Decisions:** none raised.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest tests/test_land.py::test_a_close_value_escapes_hidden_characters -q
$ uv run --group dev pytest tests/test_board_browser.py -q -k "copy or seeds_drawer" -rs
$ uv run --group dev pytest tests/test_land.py -q -n 1 -k "close_key or only_the_base_changed or unparsable_config or moves_the_push_remote"
$ uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_windows.py
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_board_browser.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_board_browser.py
```
