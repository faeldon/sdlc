DECISION: READY

**Why:** Every Outcome item has code and a test that fails without it. The raised, still-spent and failed re-reads are covered, a fresh cache that warns of nothing still makes no call, and every call is still a GET. All five round-1 reviews are `VERDICT: PASS`, and the gate record is PASS. The change touches only the remote-gate harness, its tests and CONTRIBUTING.md, and nothing suggests the spec was wrong.

**Open items:** none. The test reviewer's and docs reviewer's NITs are Low and don't block the landing.

**Decisions to confirm**
- SETTLED: D1: the intent's Outcome ("at most once a day while a warning stands") and its Approach settle it. The builder's `rechecked` mark catches a raise made after the day's first read, and the other two options break the Outcome: one costs two calls on every gate, and the other would miss the 2026-12-27 case. It is covered by `test_a_fresh_cache_that_warns_reads_again[still spent]`, whose second call within the day makes no read.
- D2 is a `finding` line, so it needs no decision. The plain `budget` command now also rechecks, as the intent's Downstream section expects.

**What the person should see at the landing**
- SHOWN: `tests/remote_gate.py` is a `[review] sensitive` path — the change is a local, read-only budget-forecast tweak, and the security review found no new sink.
- SHOWN: an old cache file with no `rechecked` key is read as not rechecked, so it is rechecked once — harmless, but no test pins it. A stale read that warns also costs one more read at the next gate, then none.

**For the person at ship:** look first at `budget_figures()` and `billing()` in `tests/remote_gate.py`, then the changed `test_a_fresh_billing_cache_makes_no_call`. The intent's own *Contracts* names 602's contracts (GET-only reads, the forecast never changing a gate, a fresh cache making no call). They are kept, and R5 is narrowed as the intent says. No published interface changes.

- IMPACT: none — only this repo's remote-gate test harness and its contributor doc changed, and nothing a release holder receives.

There is no `notes.md`, so no UNDONE items.
