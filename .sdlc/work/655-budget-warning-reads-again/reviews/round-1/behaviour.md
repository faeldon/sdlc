VERDICT: PASS

## Notes
`checks.md` doesn't exist for this change, so there are no acceptance checks to read.

The gate record `build/round-1.gate.md` says `GATE: PASS` (`./check.sh --round --remote`, Scope: round). I did not rerun the gate.

The spec names no end-to-end command. The closest path is `budget_warning()` and `budget_figures()`, which the change's own tests exercise. These are the Outcome items and where I found each:
- **Cache that warns, live read raised:** `test_a_fresh_cache_that_warns_reads_again[raised]` shows no warning and a cache rewritten with budget 100. It would fail on the old code, which made no call.
- **Cache that warns of nothing, or holds a failure:** `test_a_fresh_billing_cache_makes_no_call` is changed in two places. The fresh-figures case now uses `net=33`, so its forecast is None and it makes no call. The stale/other-owner/other-month cases now expect a second pair of calls, because a read just made that warns is rechecked once (see the next paragraph).
- **Failed re-read:** the `failed` case gives no warning, caches a null billing, and makes no second call in the following day.
- **At most one re-read a day:** the cache now holds a `rechecked` flag. A re-read that still warns is stored as rechecked, and the `still spent` case makes no second read within the day.
- **GET only:** the billing-read GET-only test passes, since no write flags were added.
- **CONTRIBUTING.md:** the budget paragraph now says a warning is checked against a new read first and keeps `budget --fresh` for figures on demand.

**Extra read on a stale cache.** The flag is False on a read that was not itself a recheck. So a stale cache that is re-read and warns costs one more read at the next gate, then none. That is still at most one re-read per gate and a few per day, so it is a small cost and not a failure.

## Evidence
I read the intent and the uncommitted diff of `tests/remote_gate.py`, `tests/test_remote_gate.py` and `docs/CONTRIBUTING.md`. I ran `uv run --quiet --group dev pytest tests/test_remote_gate.py -k "billing or budget or warning or fresh" -n 2`. The result was 49 passed, which includes the new `test_a_fresh_cache_that_warns_reads_again` in all three cases and the changed `test_a_fresh_billing_cache_makes_no_call`.
