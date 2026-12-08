The encoding part of your fix was already in place, but `_land_round` still failed the new Windows check for a different reason, so I fixed that instead.

`_land_round` in `tests/test_land.py` reads no files. Its four writes (`behaviour.md`, `code.md`, `verified.md` and the `land-<k>.ask.md` file) already pass `encoding="utf-8"`. They did not pass `newline="\n"`, so the helper check this change adds (`test_every_portable_test_s_helpers_name_their_encoding[test_land.py]`) failed at lines 5165, 5166, 5169 and 5172.

I added `newline="\n"` to those four writes and touched nothing else. `ruff format` re-wrapped two of them, and `ruff check` is clean.

After the fix:
- Both Windows encoding checks pass for `test_land.py`.
- The 56 landing tests in `test_land.py` pass.
- The two encoding checks pass on every test file (173 passed), so no other helper fails the new check.

## Evidence

$ ! sed -n 5155,5173p tests/test_land.py | grep -E "read_text\(\)|open\("
$ uv run --group dev ruff format tests/test_land.py && uv run --group dev ruff check tests/test_land.py
$ uv run --group dev pytest -q "tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_land.py]" "tests/test_windows.py::test_every_portable_test_names_its_encoding[test_land.py]" && uv run --group dev pytest -q tests/test_land.py -k "landing" -n 4
$ uv run --group dev pytest -q tests/test_windows.py -k "helpers_name_their_encoding or names_its_encoding"
