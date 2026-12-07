---
id: 306
slug: status-seed-groups
tier: 1
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T13:27Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-06-1, 2026-12-06-2]
depends_on:
serves: [O3]
origin: self
---

# 306 — Status names build only for a seed no draft holds, and a theme's group takes its bugs and nits

## Problem

Two gaps in `/sdlc:status`'s next-up lines, left by 284:

- `seed_command()` in `scripts/sdlc.py` copies only the refusals of `factory.py seed` that hang on
  the seed itself, so a seed already held by another lead's draft folder under
  `.sdlc/reports/seeds/` is still named for `/sdlc-factory:build <id>`, which would then refuse it
  (2026-12-06-1). Since 287, core reads those folders through `factory_records.seed_drafts()`.
- A theme's group command offers only the theme's ideas, though `/sdlc-factory:build` now takes
  bugs and nits in a group too, so a theme could be offered as one change with all its entries
  (2026-12-06-2).

## Outcome

- A seed that another lead's draft folder holds is never named for build; its line says which
  draft holds it.
- A theme's group command names every open idea, bug and nit of that theme that no change or draft
  takes, in the order `/sdlc-factory:build` accepts.
- Every other next-up line reads as today, and each case has a test.

## Approach

- In `seed_command()` (and its caller in `next_up()`), read `factory_records.seed_drafts()` and
  skip any seed a draft other than its own lead holds, naming the holder.
- In `_next_themes()`, include the theme's bugs and nits beside its ideas, excluding taken ones.
- **Moves O3:** status never points the person at a command that would refuse.
