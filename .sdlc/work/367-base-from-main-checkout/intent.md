---
id: 367
slug: base-from-main-checkout
tier: 1
impact: patch
stage: shipped
created: 2026-12-14
opened: 2026-12-13T22:14Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-14-5
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-14-5]
---

# 367 — Read the base branch's name from the main checkout, never the change's

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The factory reads its policy from the base branch so a change can't loosen its own rules:
`_base_factory()` reads `factory.toml` as the base branch holds it, and `_review_list()` reads
`[review] sensitive` and `irreversible` the same way. But both first ask `_base(root)` which
branch that is, and `_base()` (`plugins/factory/scripts/factory.py`) reads `[git] base` from the
`.sdlc/config.toml` on disk in whatever checkout `root` is.

When `root` is a change's worktree, the change's own uncommitted `[git] base` picks the branch
whose policy is read. `_land_readiness()` (`plugins/factory/scripts/landing.py`) passes the
change's worktree, so the train's recheck at `land --by auto`, and `land_signals()`'s `behind`
text, can read `[land]` (`auto`, `batch`, and now `probe`) from whichever branch the change
names, its own included. `land-check` run from the main checkout resolves the base properly, so
this weakens a second line of defence rather than the question the person answers; but every
other caller of `_base()` given a worktree has the same hole.

## Outcome

- Whichever checkout a factory command runs in, the base branch's name comes from the main
  checkout's `.sdlc/config.toml`, so no change can choose which branch's policy governs it.
- Everything read "from the base branch" (`[land]`, `[review]` lists, `[machine]`, `[ui]`,
  `[models]`, the gate) is read from the same branch a command run from the main checkout reads.
- A test proves a worktree that sets its own `[git] base` to its own branch still gets the base
  branch's `[land]` and `[review]` lists.
- **Moves O6:** the factory's unattended landing rests on policy no change can edit.

## Approach

- In `factory.py`, make `_base(root)` read `[git] base` from `main_checkout(root)`'s
  `.sdlc/config.toml` instead of `root`'s, keeping its fallback to `main` and its `rev-parse`
  check. `main_checkout()` already resolves the main worktree from any worktree.
- Check every caller of `_base()` (about 50, in `factory.py`, `landing.py`, `autopilot.py`,
  `holding.py`, `parking.py`) for one that means the change's own branch rather than the base;
  none should, but name any that does in the report rather than changing its meaning silently.
- Check core's matching reader in `scripts/sdlc.py` (how `_config_at()` and `trunk_refusal()`
  find the base from a worktree) and, if a copy of `_base()` is pinned between the two, keep the
  pin true; if core has the same hole, say so in the report as a pre-existing item, don't widen
  this change.
- Tests in `tests/test_land.py` (or `tests/test_factory_config.py`): a worktree whose own
  uncommitted `.sdlc/config.toml` sets `[git] base` to the change's branch, and whose own
  `factory.toml` sets `[land] auto = false` or a `probe`, still reads the base branch's values
  through `_base_factory()` and `_land_readiness()`; and `_review_list()` the same for
  `[review] sensitive`.
- Windows rules hold: `as_posix()` on any path shown or compared with git's output.
