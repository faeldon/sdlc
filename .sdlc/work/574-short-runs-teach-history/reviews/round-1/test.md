VERDICT: PASS

I only read the diff and the gate's record. I ran no tests myself, because the gate's record is the suite's result for this round.

## Notes

The intent has no R-numbered requirements, so I mapped its three Outcome bullets to tests:

- **A short block whose step says it ran adds its row.**
  - `test_a_short_block_that_ran_adds_its_history_row` covers the pool's recorder (`_use_end`). It would fail without the change, because the `ran=True` call adds a row only through the new condition. It also checks that the unmarked call adds none, as 375 meant.
  - `test_short_accepts_that_ran_teach_the_history` covers `accept` and `precheck` end to end through the stand-in `sdlc.py`, and fails if either caller doesn't set the mark.
- **A short block that raised or ran nothing adds nothing.**
  - `test_a_marked_block_that_raised_adds_no_history_row` runs through `machine_slots()` and covers an unmarked block and a marked one that raised, via the `ended` flag.
  - `test_accept_ran_only_when_every_check_gave_an_exit` covers the predicate. Its cases are all checks passed or failed, a timeout, a check that never started (`exit=None`), no checks, problems, and an empty dict.
  - The end-to-end test also asserts that a timed-out accept adds no row.
- **After `HISTORY_MIN` runs, fit admits at 1 slot instead of 13.** The end-to-end test runs five accepts per kind and asserts `measured_cores` is read and `fit_weight == 1 < fixed`.

Two small gaps, neither a reason for CHANGES:
- The held branch of `precheck` is untested, but it takes no slots, so it writes nothing.
- The test doesn't assert that a short run with `why` set (the step refused) writes no row. The code does guard it with `not why`.

No `checks.md` exists, and the change doesn't need one: every requirement is behaviour a suite test can prove.

Gate: `./check.sh --round --remote`, Scope round. Attempt 1 passed in 490.5s and attempt 2 passed in 682.4s. I didn't read the test count out of the record.
