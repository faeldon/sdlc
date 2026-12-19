All four conflicts are resolved, and no conflict markers are left. `tests/test_board.py` and `tests/test_modules.py` pass: 675 passed, 68 skipped. I did not run the full suite.

Each conflict was two sides adding different code, so I kept both.

- **`scripts/board.html`:** I kept 456's `unbuilt_row` flag, with its hover of one line per answer. I dropped 456's `const chip = decisionWord(c);` line. The base side no longer has that line in this spot, and nothing else in the function uses `chip`.
- **`scripts/board.py`:** I kept the base side's `_opened()` and `_size()` (change 455), and 456's `UNBUILT_ROW` and `unbuilt_row()`. They sit one after the other.
- **`scripts/factory_records.py`:** The returned card dict now has the base side's `land_rounds` and 456's `unbuilt` and `patch`.
- **`tests/test_board.py`:** I kept the base side's 455 tests and 456's "answers the build doesn't follow" tests, one after the other.
- **Extra edit in `tests/test_board.py`:** `test_card_reading_reads_each_rounds_gate_and_the_landing_rounds` (from 455) failed once merged, with its card at `needs-you` instead of `ready`. The test overwrites the records ledger. That wiped the vouch for the fixture's built answer, which 456 added, so the card read as an unbuilt answer. I added one `_patched(repo, folder)` call after the ledger write, using 456's own helper. Neither side's intent changed.

I left this alone: the new `UNBUILT_ROW` text carries a hard-coded "(456 R6)" reference in a comment. That matches the surrounding style, so I didn't touch it.

## Evidence

```
$ grep -n '^<<<<<<<\|^=======$\|^>>>>>>>' scripts/board.html scripts/board.py scripts/factory_records.py tests/test_board.py
$ uv run --group dev ruff format --check tests/test_board.py scripts/board.py scripts/factory_records.py && uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_modules.py
```

The `grep` found no markers (it exits 1 on no match). It was an earlier command in a `;` chain, which is why it isn't a clean pass signal on its own. The second command ran as one `&&` chain: ruff format was clean and the tests passed.
