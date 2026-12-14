I added the tests the review asked for, so a backticked `- UNDONE:` line is now covered. All six tests on wrapped items pass. I checked that they catch the problem: with `factory.unwrapped()` taken out of both readers for a moment, the two new cases failed and the other four still passed. The code is restored and unchanged this round; only `tests/test_land.py` changed.

- **KEPT (test, `tests/test_land.py:3275`):** done. `test_a_wrapped_undone_item_reads_as_its_one_line_twin` has a new `backticked` case. It writes `` `- UNDONE: <note> → seed: Rename the flag` `` and asserts it reads the same as its one-line twin.
- **Nit (code, `tests/test_land.py:3338`):** done. `test_a_wrapped_undone_item_stops_at_the_next_item` now includes a backticked `` `- UNDONE: Ship the docs → seed: Shipping` `` and a `` - `RECOVER: secrets/: fix forward: rotate` ``, each indented deeper than the wrapped item above. Each one ends that item and is read as its plain line.

Nothing was left in `notes.md`, and `plan.md` and `checks.md` are unchanged.

- UNTESTABLE: none

No decisions raised.

## Evidence

$ uv run --group dev ruff format --check tests/test_land.py && uv run --group dev ruff check tests/test_land.py && uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or wrapped_undone_items_disposition"
$ uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or wrapped_undone_items_disposition"
