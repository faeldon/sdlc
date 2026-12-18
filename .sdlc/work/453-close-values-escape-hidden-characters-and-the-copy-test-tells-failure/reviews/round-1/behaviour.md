VERDICT: PASS

The change does what the intent says. I ran the escape test and the browser tests for Copy, and all 5 passed. I didn't run the full suite. The gate record for this round, `build/round-1.gate.md`, is `GATE: PASS` (round scope).

## Notes
- **`_close_value()`:** it now escapes Cf, Zl and Zp characters after `json.dumps`. It uses `\uXXXX` in the BMP and `\UXXXXXXXX` beyond it. The new test feeds a right-to-left override, a zero-width space, a line separator, a paragraph separator and a tag character. None appears raw in the output. Non-ASCII letters still render as before, and an absent key still gives `unset`.
- **Copy tests:** one case grants the clipboard, waits for `Copied` and checks the clipboard holds the command. The other forces `writeText` to reject and requires `Copy failed`. Each case rejects the other's text. The earlier either-or assertion is gone.
- **Board code:** only the test file changed.
- **`checks.md`:** it doesn't exist (Tier 1), so there were no acceptance checks to read.

## Evidence
```
$ uv run --group dev pytest -q -n 1 tests/test_land.py::test_a_close_value_escapes_hidden_characters tests/test_board_browser.py -k "close_value or copy or seeds"
```
