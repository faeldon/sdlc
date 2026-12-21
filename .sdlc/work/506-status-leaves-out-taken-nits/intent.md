---
id: 506
slug: status-leaves-out-taken-nits
tier: 1
impact: patch
stage: shipped
created: 2026-12-21
opened: 2026-12-21T10:20Z
updated: 2026-12-21
shipped: 2026-12-21
idea: 2026-12-21-1
depends_on:
serves: none
origin: self
fixes: [2026-12-21-1]
---

# 506 — Status leaves out the nits an open change already takes

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`status`'s Next up lists the cost-S nits by theme under Ready to build, one line a theme
(`[tests] 4 open, cost S`), each with a `/sdlc:intent pay down the [<theme>] nits` command. It
counts every open cost-S nit, including those an open change already takes in on its Approach's
or Requirements' `Nits taken in:` line, or on a held `Retire` line in its `entries.md`. So the
list invites a second change for nits already being paid down.

`next_up()` in `scripts/sdlc.py` already works out which nits are taken: `taken_ids`, from
`_nit_claims()` and the seed drafts, which it applies to the theme groups and the `startable`
count (306, 455). The `nits` rule alone builds its lines from `nits_summary()` over every open
cost-S nit, without it.

Seen on 2026-12-21: with 504 open (`Nits taken in: 2026-12-20-39, 2026-12-20-42`) and 505 open
(the five `[tests]` nits), `status` still printed `[instructions] 1 open`, `[factory] 1 open` and
`[tests] 4 open` under Ready to build, though `nits --touching` names 504 as `taken_by` for the
first two.

## Outcome

- `status`'s Next up counts only the cost-S nits no open change or seed draft takes: a theme
  whose cost-S nits are all taken gets no `nits` line, and a theme with some taken counts only
  the rest.
- `status --json`'s `next_up.items`, which the board's register reads, holds the same lines.
- A test with an open change taking a theme's only cost-S nit, beside another theme with one
  taken and one not, shows the first theme's line gone and the second's count at 1; it fails
  against the code as it is now.

## Adds or removes

It adds nothing new: the `nits` rule uses the `taken_ids` set `next_up()` already builds, as the
theme groups and `startable` do. The `being built` count stays ideas and bugs only, since
`status --json`'s `building` list and the board read it as those; a taken nit just leaves Next up.

## Affected

- **Area:** `status`'s Next up (`next_up()`)
- **Files & components:** `scripts/sdlc.py` (`next_up()`'s `nits` rule); a test in the suite that
  covers Next up's nits lines
- **Downstream:** `status`, `status --json`, the board's register and the `/sdlc:status` skill,
  which reads `next_up`
- **Contracts:** none

## Constraints

- A nit no open change takes still shows as before, with the same title and command.
- The `startable` count and the theme groups under `--all` are unchanged: they already leave taken
  nits out.

## Open questions

None.

## Approach

In `next_up()`'s `nits` rule, build the summary from the open cost-S nits whose id isn't in
`taken_ids`, so `nits_summary()` never sees a taken nit; `taken_ids` is already set before the
rules run. Add the test the Outcome names beside the existing Next up tests. No other file
changes.
