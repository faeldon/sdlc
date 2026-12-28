# Build report: 655, a budget warning is read again before it is said

The gate now checks a cached budget reading that would warn against a fresh billing read before printing anything. A budget raised since the cache was taken clears the warning at the next gate, and you no longer have to remember `budget --fresh`. The full `check` passed. The work is left uncommitted.

## Slice built (one, Tier 1 Approach)

**`tests/remote_gate.py`**
- `billing()` now also returns whether its answer came from the cache and can still be rechecked.
- A new `recheck=True` reads again and stores `"rechecked": true` in the cache. `_cached()` reads that mark back.
- `budget_figures()`: when a cached reading that may be rechecked would warn (`forecast()` not None), it reads once with `recheck=True`. The warning, or no warning, then comes from that new read alone.
- A failed recheck is cached as a failure and prints no warning, as any failed read does (602 R7).
- `budget --fresh` and the GET-only reads are unchanged.
- The module docstring now says this.

**`docs/CONTRIBUTING.md`**: the budget paragraph now says the gate reads once a day, and once more while that reading warns. It says the recheck happens before the warning, that a raise clears it at the next gate unless that day's recheck has already run, and that `budget --fresh` reads again at once.

## Tests

- **New: `test_a_fresh_cache_that_warns_reads_again[raised|still spent|failed]`.** Each case starts with a fresh cache holding a spent budget, with the clock fixed.
  - **raised:** no warning, and the cache now holds the $100 budget.
  - **still spent:** the warning matches the new read's figures, not the cached ones.
  - **failed:** no warning, and the cache holds a failure.
  - Each case then calls again later the same day and checks that no new `gh` call is made.
  - All three cases failed before the code existed, on `the cache is rewritten`.
- **Changed: `test_a_fresh_billing_cache_makes_no_call`.** The "fresh figures" and "fresh failure" cases are unchanged. The stale, new-month and other-owner cases now:
  - use a spent world (`net=33`), so the result doesn't depend on the date;
  - check that the rewritten cache is rechecked once (4 calls), and that the call after that makes none (still 4).
- **Changed: `test_run_prints_the_warning_first_on_every_exit` and `test_budget_prints_the_figures_and_fresh_rereads`.** Their warning caches are now marked `rechecked=True`, so they still test printing straight from the cache with no calls. `_billing_cache` gained a `rechecked` argument for this.

## Proving the tests can fail

Each break was made with Edit, run, and put back:
- **Recheck in `budget_figures()`:** I changed the condition to `if False and recheck …`. All three cases of the new test went red on `the cache is rewritten`.
- **Once a day:** I made `billing()` return `held, True`, ignoring the `rechecked` mark. `[still spent]` went red on `no second read within the day` (4 == 2).
- **A failed recheck is cached:** I made `billing()` return early on `got is None`, before writing the cache. `[failed]` went red on `the cache is rewritten`.

## Decisions and notes

- DECISION: [default: spec] Remember "at most one recheck a day" with a `"rechecked"` mark in the cache, set only by the recheck itself. Going ahead with this unless told otherwise.
  - OPTION: a mark set by the recheck. The first warning read of the day can be rechecked once, so a raise made after that read is caught. A raise made after that day's recheck waits up to a day, or for `budget --fresh`.
  - OPTION: no mark, recheck every gate while it warns. A raise is always caught, but a spent budget costs two `gh api` calls on every gate, which the intent rules out.
  - OPTION: mark any read that warns at read time. This would have missed the 2026-12-27 case if that read already warned, because the raise came after the read.
  - WHY: the intent's Outcome asks for at most one recheck a day while a warning stands.
- FINDING: the plain `budget` command (without `--fresh`) now also rechecks a warning cache that hasn't been rechecked yet, because it goes through `budget_figures()`. The intent's Downstream section expects this.
- Nothing was added to `notes.md`. No `plan.md` or `checks.md` was needed.
- UNTESTABLE: none

## Docs that restate it

I ran `git grep -n "once a day"` and `git grep -n "BILLING_FILE\|remote-gate-billing\|_cached(\|billing(common"` across the docs, `README.md`, `plugins/` and `tests/remote_gate.py`. The only places that restate the read limit are `docs/CONTRIBUTING.md:246` and the `remote_gate.py` module docstring, and I updated both. `.sdlc/work/inbox.md` is the register, so I left it alone.

## Evidence

- `uv run --group dev pytest -q tests/test_remote_gate.py -k reads_again`: 3 failed before the code (`the cache is rewritten`), then passed after.
- Each broken run above gave the red result named there, and the same selection went green once each break was put back.
- `uv run --group dev pytest -q tests/test_remote_gate.py -n 4`: 125 passed.
- `uv run --group dev ruff format` and `ruff check` on both files: unchanged and clean.
- `factory.py check 655`: the full gate passed, ending `✔ Validation passed`. It also printed the live remote budget warning (runs out in about 1.0 days), which now comes from a rechecked read.
