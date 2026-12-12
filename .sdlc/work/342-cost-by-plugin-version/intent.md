---
id: 342
slug: cost-by-plugin-version
tier: 1
impact: minor
stage: shipped
created: 2026-12-12
opened: 2026-12-12T00:45Z
updated: 2026-12-12
shipped: 2026-12-12
idea: 2026-12-11-13
depends_on:
serves: [O4, O5]
origin: self
---

# 342 — The retrospective shows each tier's cost per change by plugin version

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The 2026-12-11 retrospective's Tradeoffs insight saw the median cost per change rise from $2.57 to
$4.64 at Tier 1 (n 22), and from $7.84 to $9.70 at Tier 2 (n 24). Over the same window the plugin
moved from 1.12.0 to 1.13.0 and 1.14.x. `retro`'s Cost band (`_cost()`'s `per_change`, and the
report's `## Cost` table) splits dollars by tier only. So nothing shows whether the rise came with
a plugin version or with the process, and the insight could only recommend finding out (seed
2026-12-11-13).

Each change's `Sdlc-Runtime` trailer already names the plugin version it ran on. `underneath()`
reads it for the *What changed underneath* line, but `_cost()` doesn't use it.

## Outcome

- `retro --json`'s `cost` gains `per_version`: for each tier, each plugin version's `n`, median
  and total dollars, and median and total agent minutes, over the landed changes with dollars, as
  `per_change` counts them.
- A change that ran on more than one plugin version, or recorded none, is counted under
  `mixed` or `unrecorded`, never under a version it only partly ran on.
- The report's `## Cost` section shows the split as a table after the per-tier one, or one line
  saying no change recorded its version.
- `per_change` and every other Cost figure keep their values.

## Approach

In `scripts/retro.py`, `_cost()` already holds each landed change's `rec` and `usd`. Read each
change's plugin version from `rec["metrics"]["runtime"]["plugin"]`, split on `,` as
`_underneath_side()` does. One value is the version, more than one is `mixed`, and none is
`unrecorded`. Group the landed changes with dollars by `(tier, version)` and give each group the
same shape `per_change` has (`n`, `usd` median and total, `minutes` median and total), under a new
`per_version` key. In `_cost_text()` (the `## Cost` renderer), add a table with Tier, Plugin,
Changes, Median dollars and Total dollars, sorted by tier and then version, after the tier table,
or a line when there's nothing to show. Add tests in `tests/test_retro.py`:
- a window with changes on two versions, one mixed and one unrecorded, gives the right groups and
  medians;
- `per_change` is unchanged by the new key;
- the report shows the table.

Update `docs/REFERENCE.md`'s *Retrospectives* description of `cost` if it lists its keys. If a
feature map lists retro's JSON keys, update `docs/FEATURES.md` too.
