---
id: 269
slug: landing-ship-args-agree
tier: 2
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:55Z
updated: 2026-12-05
shipped: 2026-12-05
idea:
depends_on: [268]
fixes: [2026-12-04-48]
serves: [O6]
origin: self
---

# 269 — A landing and the change's own ship agree on ship's arguments

## Problem

A landing runs `main`'s `landing.py`, which calls the change's own `sdlc.py ship` in this repo
(`_own_script()`). When a change alters what `ship` requires, `main`'s `landing.py` passes the old
arguments and the change's new `ship` refuses its own landing. 246 did this: an unclaimed
untracked file now refuses without `--add`/`--leave`, and its factory landing stopped and had to
be shipped by hand. Any change to ship's arguments will hit the same, and it is the change that
most needs the factory's review that can't land through it.

## Outcome

- A change that alters `ship`'s arguments lands through `/sdlc-factory:land` like any other.
- The landing and the `ship` it runs never disagree on arguments, whichever side changed.
- A test lands a change whose `ship` takes a new required argument, through the landing.
- **Moves O6:** no change is pushed to a hand ship by the shape of its own diff.

## Constraints

- Close already hands itself to `main`'s script and then to the merged one (`_handoff()`); the fix
  keeps that handoff as it is.
- `landing.py` and `closing.py` are `[review] sensitive`.

## Open questions

- ~~Run the change's own `landing.py` for its landing (as close hands off to the change's own
  script), or have `ship` tell the landing which arguments it needs?~~ Resolved: neither; the
  landing's `ship` and `preflight` are pinned to the factory's own version (spec R1, R2).
- ~~Is this repo the only one that can hit it, since only here does a landing run a change's own
  `sdlc.py`?~~ Resolved: yes, only `_own_repo()` hands off (spec's questions).
