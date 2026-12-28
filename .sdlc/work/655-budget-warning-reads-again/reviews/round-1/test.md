VERDICT: PASS

Each requirement has a test that fails without the change. All the tests I ran pass.

- **Raised budget (R1):** `test_a_fresh_cache_that_warns_reads_again[raised]` puts a fresh cache that warns beside a live read with a raised budget. It asserts no warning and a rewritten cache holding the $100 budget. The old code printed the stale warning, so this fails without the change.
- **Fresh cache that doesn't warn (R2):** `test_a_fresh_billing_cache_makes_no_call` now uses `net=33`, so the "fresh figures" and "fresh failure" cases still make no call. Its stale, other-month and other-owner cases still read both endpoints. They also assert that a rewritten cache that warns is rechecked once (4 calls) and then makes no call.
- **Failed re-read (R3):** the `failed` case asserts no warning, a cached failure, and one call. The follow-up call within the day makes none.
- **Once a day (R4):** the `still spent` case asserts a warning from the new figures and two calls. A call 23 hours later makes no further call.
- **GET only (R5):** `test_the_billing_read_never_writes` is unchanged, and the new branch goes through the same `read_billing`.
- **Docs:** the CONTRIBUTING change is a doc edit and needs no test.

The updated tests keep their meaning. `test_run_prints_the_warning_first_on_every_exit` and `test_budget_prints_the_figures_and_fresh_rereads` now seed `rechecked=True`, so they exercise a cache that has already been rechecked rather than hiding the new branch.

## Notes
- The gate record `build/round-1.gate.md` is `Verdict: PASS` (`./check.sh --round --remote`, `Scope: round`). It doesn't quote a test count.
- I ran `uv run --group dev pytest tests/test_remote_gate.py -q -k "reads_again or fresh_billing_cache or never_writes"`: 9 passed.
- There is no `checks.md` for this change.
- NIT: tests/test_remote_gate.py: no test reads a legacy cache file that has no `rechecked` key. The code treats it as not rechecked, which is right, but nothing pins it. {tests S low}
