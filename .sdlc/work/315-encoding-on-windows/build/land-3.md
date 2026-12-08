I made both fixes. For `_land_round` the fix needed was `newline="\n"` rather than encoding, which its writes already name. All the tests I ran pass.

**`spec_running()` in `scripts/factory_records.py`:** this function arrived from 319 after my build. It read `runs/costs.jsonl` with its own `read_text(...) if costs.is_file() else ""`, and now uses `text = _text_or_empty(folder / COSTS)` instead. The resulting text is the same. I left its other two reads alone because they aren't file-or-empty reads:
- `runs/spec-writer.sessions` returns `None` when the file is missing.
- The ledger is read only when both it and the draft exist.

**`_land_round` in `tests/test_land.py`:** it reads no files, and its four writes already pass `encoding="utf-8"`. After the base moved, they had lost the `newline="\n"` I added last round, and the Windows helper check fails on that. So I added `newline="\n"` to those four writes again (lines 5246, 5247, 5250 and 5253), and nothing else.

**Tests run:**
- `test_board.py`, `test_modules.py` and `test_land.py`, which cover `spec_running`'s callers and the one-helper check: 727 passed, 54 skipped.
- The Windows encoding checks on every test file: 176 passed.
- `ruff format` reformatted one of the two files; `ruff check` is clean on both.

## Evidence

$ uv run --group dev ruff format tests/test_land.py scripts/factory_records.py && uv run --group dev ruff check tests/test_land.py scripts/factory_records.py
$ uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_modules.py tests/test_land.py "tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_land.py]" "tests/test_windows.py::test_every_portable_test_names_its_encoding[test_land.py]"
$ uv run --group dev pytest -q tests/test_windows.py -k "helpers_name_their_encoding or names_its_encoding"
