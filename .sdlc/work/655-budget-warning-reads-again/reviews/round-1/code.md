VERDICT: PASS

Every Outcome requirement has code and a test that fails without it. I read the diff and the gate record. I did not run any tests myself.

- **Recheck on a warning:** `budget_figures()` re-reads once when the cached figures would warn and takes the warning from that read alone. `test_a_fresh_cache_that_warns_reads_again` covers raised, still spent and failed.
- **No call when nothing warns:** a fresh cache that warns of nothing makes no call. The "fresh figures" and "fresh failure" cases in `test_a_fresh_billing_cache_makes_no_call` still hold.
- **At most one recheck a day:** the cache marks a recheck with `rechecked`, so the next gate within `BILLING_FRESH` makes no call. The test checks this with a later `now`.
- **Read-only:** every call is still a GET. No GET-only test was run.
- **Docs:** CONTRIBUTING.md and the module docstring say the new behaviour.
- **Gate:** the gate record `build/round-1.gate.md` is PASS.

## Notes
- A spent budget that is read fresh costs two reads a day: the new read, then one recheck on the next gate. The Outcome allows this. It is one extra call a day, not one per gate.
- `billing()` now returns a pair, and `budget_figures()` is its only caller, so no other caller needed changing.
- An old cache file with no `rechecked` key reads as not rechecked, so it is rechecked once. That is harmless.
- Done well: the builder reused `_billing_world`, `_billing_cache` and `_billing_calls`. The existing 602 tests were adjusted only where the recheck changes what they assert.
