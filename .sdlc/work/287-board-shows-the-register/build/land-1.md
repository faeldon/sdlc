I resolved `tests/test_board.py` by keeping both sides' additions. Nothing from either side was changed or dropped.

- **265 (HEAD side):** I kept `test_a_direct_step_sits_at_rework` as it was.
- **287 (this change):** I kept the whole "register and seed drafts (287)" block, from its `REGISTER` fixture to the last seed-card assertions, as it was.
- **How they combine:** both sides only added tests at the end of the file, so they don't overlap. I put 265's test first and 287's block after it, and removed the three conflict markers.

I ran the tests matching `direct_step`, `seed` or `register`: 6 passed. I did not run the full suite.

I noticed nothing else to report.

## Evidence

$ uv run --group dev pytest -q tests/test_board.py -k "direct_step or seed or register"
