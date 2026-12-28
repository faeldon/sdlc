---
id: 655
slug: budget-warning-reads-again
tier: 1
impact: none
stage: shipped
created: 2026-12-28
opened: 2026-12-28T03:44Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-20
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-28-20]
---

# 655 — A budget warning is read again before it is said

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The remote gate's budget forecast (602) reads the org's Actions billing through a cache kept a day:
`billing()` (`tests/remote_gate.py:745-766`) makes no call while `_cached()` (`725-742`) finds a read
under `BILLING_FRESH` (24 h, `158`) for the same owner and month. A budget raised inside that day
isn't seen. On 2026-12-28 the cache, taken 2026-12-27 09:23Z, still held a $50 budget after it was
raised to $100, so every gate printed `SDLC-REMOTE-WARN: the gate mirror's Actions budget is spent,
so remote gates fall back here until 2027-01-01: raising it by $149 would carry it there`, the
factory kept it (`factory.py:7703`) and `sdlc.py status` showed it, while the live budget had $46
left and every remote gate ran. The warning tells the person to raise a budget they just raised.

CONTRIBUTING.md (`246-258`) gives the cure, `tests/remote_gate.py budget --fresh` after a raise, but
it is a step the person has to know and remember; the session that raised the budget on 2026-12-27
didn't run it, and nothing said the warning was stale.

## Outcome

- When the cached figures would print a warning (`forecast()` not None: spent, or running out within
  `WARN_DAYS`), `budget_figures()` reads the billing again once, rewrites the cache, and warns only
  from that read's figures. A test with a fresh cache holding a spent budget, and a live read holding
  a raised one, prints no warning and leaves the cache holding the raised budget; it fails today.
- A fresh cache whose figures warn of nothing still makes no call:
  `test_a_fresh_billing_cache_makes_no_call`'s "fresh figures" case passes unchanged, and so does
  "fresh failure" (a cached failed read warns of nothing).
- A re-read that fails keeps what the forecast does on any failed read: no warning, no gate changed
  (602 R7), and the failure is cached as one, so the next gate within the day makes no call. A test
  pins it.
- The re-read is at most once a day while the warning stands: a re-read that still warns is a fresh
  cache that warns, and the next gate within `BILLING_FRESH` of it makes no call. A test pins it, so a
  spent budget doesn't cost two `gh api` calls on every gate.
- Every call is still a GET (`test_the_billing_read_never_writes` passes), and CONTRIBUTING.md says a
  warning is checked against a new read before it is printed, keeping `budget --fresh` for figures on
  demand.

## Adds or removes

Adds one branch to `budget_figures()`: re-read when the cached reading would warn. It removes a step
the person had to remember. Shortening `BILLING_FRESH` instead would spend calls on every gate to
catch a change that matters only when the forecast warns.

## Affected

- **Area:** this repo's remote gate harness, the budget forecast alone.
- **Files & components:** `tests/remote_gate.py` (`budget_figures()`, maybe a flag on `billing()` or
  `_cached()` saying the figures came from the cache), `tests/test_remote_gate.py`,
  `docs/CONTRIBUTING.md` (the budget paragraph, `246-258`).
- **Downstream:** the warning every remote gate prints first, which the factory keeps and status
  shows; `budget` (without `--fresh`) prints through the same path.
- **Contracts:** 602's: the billing read only GETs (R6), the forecast never changes a gate (R7), a
  fresh cache makes no call (R5), which this narrows to "a fresh cache that warns of nothing";
  `[review] sensitive` names `tests/remote_gate.py`, so the landing asks.

## Constraints

- The re-read decides only whether and what to warn: nothing about falling back or running a gate.
- No more than one re-read per gate, and at most one a day while a warning stands.
- The warning's two fixed lines and `WARN_SHAPE` stay as they are.

## Open questions

- ~~Re-read on "spent" alone, or on either warning?~~ Decided in the draft: either, since a raise
  makes both stale and both are rare; recheck if the builder finds a reason not to.

## Approach

Test first. Have `billing()` say whether its figures came from the cache (return a pair, or a
helper `_read_or_cached()` used by `budget_figures()`), so `budget_figures()` can tell a cached
reading from a new one. In `budget_figures()`: compute the forecast; when it is not None and the
figures were cached, call `billing(common, env, owner, at, fresh=True)` once and compute the figures
and forecast again from that read (None if it failed). Keep `budget(fresh=True)` as it is. Add the
tests the Outcome names beside `test_a_fresh_billing_cache_makes_no_call`, reusing `_billing_world`,
`_billing_cache` and `_billing_calls`. Then CONTRIBUTING.md's paragraph: a warning is checked
against a new read first, so a raise clears it at the next gate; `budget --fresh` remains for the
figures.
