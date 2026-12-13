# 365-land-probe — entries

## [2026-12-14-5] [bug] A change's own [git] base can pick the factory.toml its landing recheck reads

Found by the review of 365-land-probe.
pre-existing: plugins/factory/scripts/factory.py:884: `_base_factory(root)` finds the base by calling `_base(root)`, which reads `[git] base` from the on-disk `.sdlc/config.toml` of whatever checkout `root` is. `_land_readiness()` passes the change's worktree as `root` (landing.py:1906). So during `land`, `[land]` is read from whichever branch the change names, not always from the base branch: `auto` and `batch` today, and now `probe` too, for `land --by auto`. The fix is the same: resolve the base from the main checkout.

Severity: med
Paths: plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py

## [2026-12-14-6] [bug] The factory README's risk-signal list leaves out behind and a person's step

Found by the review of 365-land-probe.
pre-existing: [context] plugins/factory/README.md:209: the same risk-signal list already leaves out `behind` and a person's step, both of which are signals (the README says so at its `[land] behind` and person's-step passages).

Severity: low
Paths: plugins/factory/README.md
