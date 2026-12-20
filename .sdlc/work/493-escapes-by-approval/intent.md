---
id: 493
slug: escapes-by-approval
tier: 1
impact: minor
stage: shipped
created: 2026-12-20
opened: 2026-12-20T08:18Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-10
depends_on:
serves: [O6, O4]
origin: self
---

# 493 — Split the escape rate and rework links by how each change was approved and by plugin version

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

In the retrospective of 2026-12-20, answers came faster and Tier 1 spent less. Over the same
window escapes rose from 0.02 to 0.09 per change and rework links from 0.04 to 0.08. Claude Code,
the models and the plugin all changed underneath, and every change was factory-built. So nothing
in the report says whether a lighter approval let the escapes through.

`retro`'s `bugs.rate.window` splits escapes by the introducing change's way (`by_way`) and by
whether it ran a stage by hand (`by_hand`). `bugs.rate.by_version` splits them by plugin version at
close. Nothing splits them by who approved the landing, the `Sdlc-Landed: by=` value (`person`,
`auto` or `autopilot`), which `scripts/metrics.py` writes and `scripts/retro.py` already reads into
its autonomy counts. Rework links (`process.rework`: links, reworked, per change) aren't split by
approval or by version at all.

## Outcome

`sdlc.py retro`'s JSON and its report give two more splits:

- **Escapes by approval.** `bugs.rate.window.by_approval`, beside `by_way` and `by_hand`: the rate
  over each class's changes in the window, by the introducing change's `Sdlc-Landed: by=`. The
  classes are `person`, `auto`, `autopilot`, `shipped` (landed by `/sdlc:ship` by hand, with no
  `Sdlc-Landed`) and `unrecorded`.
- **Rework links by approval and by version.** `process.rework` gains `by_approval` and
  `by_version`. Each counts the declared links whose *reworked* (earlier) change was in that
  class or closed under that plugin version, over that class's or version's closed changes. A
  version is shown only once `_version_rates()`'s horizon rule would show it.

Each split row carries its `n`, and a small `n` stays a hint, as the other splits are. The report's
escapes and rework tables show the new splits, `retro`'s SKILL.md Step 0 names the new keys, and
tests pin each split on a scratch history with person, auto and autopilot landings across two
plugin versions.

- **Moves O6:** the escape rate can be read as factory against manual and as auto against the
  person's yes, so a lighter approval that lets escapes through shows as its own row.
- **Moves O4:** the next retrospective can tell a process cause from a change underneath before
  it sets direction on the rate.

## Adds or removes

It adds two read-only splits to `retro`'s output and the report, reusing what is already read:
`_way()`/`_hand()` show the shape of a class reader, the `landed` record line 1227 already counts,
and `_plugin_version()` with `_version_rates()`'s horizon. It changes no existing key or figure,
writes no trailer and runs no new command. Nothing underneath could be removed instead: the
figures exist, but unsplit.

## Affected

- **Area:** the retrospective's figures.
- **Files & components:** `scripts/retro.py` (the escape rate's `window_rate()` split, the
  rework block, `_version_rates()` or a sibling of it for links, and the report's escapes and
  rework tables). `templates/retro.md` if a table's columns live there. `skills/retro/SKILL.md`
  Step 0's list. `docs/REFERENCE.md` *Retrospectives*. Tests beside the existing
  `by_way`/`by_hand`/`by_version` ones.
- **Downstream:** the retrospective skill's process pass, which weighs `rate`, and the committed
  reports under `.sdlc/retros/`, which the next one reads back as `last`.
- **Contracts:** the `Sdlc-*` trailer format (`metrics.py`'s docstring): read only, never
  redefined. `Sdlc-Landed`'s three values stay apart, and `autopilot` is folded into neither of the
  others. The report's rendering from `templates/retro.md`: a new template heading `sdlc.py` reads
  needs its `TEMPLATE_READS` entry. Measuring never refuses: a change with no record is
  `unrecorded`, never guessed. AGENTS.md's *Retrospectives* rule: counts and fixed words only.

## Constraints

- No existing JSON key or report figure changes value or meaning. The new keys sit beside the old
  ones.
- `Sdlc-Landed: by=auto` and `by=autopilot` are never counted as the person's.
- A change closed before `Sdlc-Landed` existed, or with no record, is `shipped` (no factory
  landing) or `unrecorded` (no readable `Close`), never `person`.
- Version rows follow the escape split's horizon rule (`ESCAPE_HORIZON_DAYS`, `shown`/`not_yet`),
  so a young version never shows a rate.

## Open questions

- Is a rework link counted against the reworked change's approval, or the reworking change's? The
  intent proposes the reworked one, the change whose landing let the fault through.
- Do `shipped` and `unrecorded` stay two classes, or one (`hand`) as the autonomy counts' `shipped`
  bucket is?
- Should the scorecard grow a row for the auto-approved escape rate, or stay as it is until a
  window has enough auto landings to read?

## Approach

In `scripts/retro.py`:

1. Add `_approval(rec)`, in the shape of `_way()` and `_hand()`. It returns the introducing
   change's `landed["by"]` when that is `person`, `auto` or `autopilot`; `shipped` for a readable
   `Close` with no `Sdlc-Landed`; and `unrecorded` otherwise. Add an `APPROVALS` tuple.
2. In the escape rate, build `approval_of` beside `way_of` and `hand_of`, pass an `approval=` filter
   to `window_rate()`, and add `now["by_approval"]` over each class's window changes.
3. In the rework block, add `by_approval` and `by_version`: each declared link counted under its
   reworked change's class or plugin version, over that class's or version's closed changes. The
   version rows reuse `_version_rates()`'s horizon and `shown`/`not_yet` rule, through a shared
   helper rather than a copy.
4. Render both in the report's escapes and rework tables. Name the keys in `skills/retro/SKILL.md`
   Step 0's `bugs` and `process` bullets and in `docs/REFERENCE.md` *Retrospectives*.

Tests, beside the existing ones: a scratch history with person, auto and autopilot landings and
one hand ship across two plugin versions, a bug attributed to each, and a declared rework link.
They pin each class's escapes and changes, the rework splits, a young version shown `not_yet`, and
that `autopilot` is counted in neither `auto` nor `person`.
