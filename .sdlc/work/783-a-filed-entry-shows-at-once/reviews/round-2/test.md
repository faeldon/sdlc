VERDICT: PASS

I read the diff, the gate record and the builder's round-2 report. I ran no tests myself.

## Notes
- **Gate:** `build/round-2.gate.md` says `GATE: PASS`, `Scope: round`, exit 0, command `./check.sh --round --remote`.
- **R1, the direction (stop re-reading an issue once the list agrees with the direct read):** three new tests cover it.
  - `test_an_issue_the_listing_agrees_with_is_read_no_more` covers filing, an edit, and retiring an idea and a nit. After each, the next `fresh()` reads no issue and `wrote` is empty.
  - `test_an_issue_the_listing_lags_is_read_until_it_agrees` covers a lagging list. Each read fetches the issue again, and the last read comes once the list catches up.
  - `test_a_write_made_during_a_read_stays_to_read` covers a write that lands during `fresh()`'s direct read. The issue stays in `wrote`.
- **Mutation checks:** the builder reports three broken runs, each turning a test red, and 5 failures on the old code. These fit the tests' assertions. I didn't rerun them.
- **Round 1's tests:** the "shows at once" tests still apply, and the builder says the lag mutation turned them red.
- **No `checks.md`:** none is needed. Every requirement has a suite test that would fail without it.
- **Reader of an agent's reply:** none is added.
- NIT: tests/test_register_github.py:2562: the 737 test now stubs the private `_wrote` to {}, so it no longer shows that a clean write adds no direct read outside the new `wrote` path. Counting the reads and asserting exactly the `wrote` ones would keep the old guard. {tests S low}
