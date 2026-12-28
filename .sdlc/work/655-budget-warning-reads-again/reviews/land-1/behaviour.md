VERDICT: PASS

The change does what the intent's Outcome says. The tests I ran pass, and I found nothing to send back.

- DECISION: none open. D1 and D2 in `decisions.md` are answered.

## Notes
- `checks.md` doesn't exist for this change (Tier 1), so there are no acceptance checks to read.
- I didn't run the whole suite. The gate record `build/round-1.gate.md` shows `./check.sh --round --remote` passing with exit 0.
- I found no gap between the intent and the code. I ran no live `gh api` call, because the tests fake the billing reads.

## Evidence
I read the diff from `b19b9cd` and the intent. The code does these things:
- `_cached()` now also returns the cache's `rechecked` mark.
- `billing()` returns a pair, the figures and whether a recheck is allowed. It re-reads on `recheck=True` and writes the mark into the cache.
- `budget_figures()` re-reads once when the cached figures would warn and haven't been rechecked yet. It then warns from that new read alone.

A failed re-read gives no warning and is cached as a failure. A re-read that still warns is cached with `rechecked: true`, so the next gate within the day makes no call. A read taken fresh, or one that is itself a recheck, never triggers a second read. `CONTRIBUTING.md` and the module docstring describe the new behaviour.

I ran `pytest tests/test_remote_gate.py -k "billing or budget or warning"` with 2 workers. All 46 tests passed, including these:
- The new `test_a_fresh_cache_that_warns_reads_again` for raised, still spent and failed.
- `test_a_fresh_billing_cache_makes_no_call`.
- The GET-only test for the billing read.
