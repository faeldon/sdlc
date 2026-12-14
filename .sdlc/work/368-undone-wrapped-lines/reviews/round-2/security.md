VERDICT: PASS

## Notes

The change asked for last round has been made, and this round's rework adds no new security risk.

- **The kept change was made.** `tests/test_land.py` now has a `backticked` case in `test_a_wrapped_undone_item_reads_as_its_one_line_twin`. It writes `` `- UNDONE: {WRAP_NOTE} → seed: Rename the flag` `` and asserts that `read_proposals()` reads it the same as its one-line twin. The test first asserts that the one-line form reads (`assert one_line[0]`). So if `factory.unwrapped()` were dropped from `read_proposals()` (landing.py:351), the backticked line would read as nothing, the two results would differ, and the test would fail. `test_a_wrapped_undone_item_stops_at_the_next_item` also covers a backticked next item, and the backticked `RECOVER:` form.
- **Trust boundary.** The only path this round changed is a test file. It writes fixture `decision.md` text into `tmp_path` and reads it back through `read_proposals()` and `land-check`. Nothing in it is a secret, a real path or a host name, and it runs no new shell or subprocess beyond the existing `_run`/`needs_uv` helpers.
- **What I checked and ran:**
  - `git status`, `git diff --stat` and the diff of `tests/test_land.py`.
  - Read `build/round-2.gate.md`: `GATE: PASS`, scope round, exit 0.
  - Located the `unwrapped` calls in `landing.py` (lines 351, 386 and 410).
  - Ran the two named tests in the foreground, with no parallel workers: `uv run --group dev pytest -q -n 0 "tests/test_land.py::test_a_wrapped_undone_item_reads_as_its_one_line_twin" "tests/test_land.py::test_a_wrapped_undone_item_stops_at_the_next_item"` → `5 passed`.
