---
id: 526
slug: ranking-cut-says-judged
tier: 1
impact: patch
stage: shipped
created: 2026-12-22
opened: 2026-12-22T06:05Z
updated: 2026-12-22
shipped: 2026-12-22
idea:
depends_on:
serves: [O6]
origin: self
---

# 526 — The autopilot ranking's "… more" line says how many cut seeds the supervisor judged in scope

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Nit 2026-12-22-9, raised by the security review of 520-autopilot-ranking-file-safe: autopilot's
WAIT shows the run's ranking through `ranking_block()` in `plugins/factory/scripts/autopilot.py`,
the first `RANKING_SHOWN` (20) seeds a line each, every line saying whether the person `named` the
seed or the supervisor `judged` it in scope (`RANKED_BY`). Past 20 it ends with one line, `- … 10
more in .sdlc/reports/autopilot-ranking.md`, a count alone. So a seed the supervisor judged in
scope, which the person never named, can sit past the cut and run under the yes without the dialog
ever flagging it: the person approves a run whose own words say every judged seed is shown, and
some aren't.

## Outcome

- With seeds past the cut, the line says how many of them the supervisor judged in scope: `- … 10
  more (4 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md`.
- With none judged among the cut ones, the line stays as it is today: `- … 10 more in <path>`.
- `test_autopilot.py` pins both forms, beside the one it already pins at line 948.
- `./check.sh` passes.
- **Moves O6:** autopilot's one yes shows everything the supervisor chose for the person, even
  past the dialog's cut.

## Adds or removes

Adds a count to one line of `shown`. Nothing else changes: the ranking's hash and its `lines` stay
the whole file's, as `ranking_block()`'s docstring says, so `--begin` reads what it read before.

## Affected

- **Area:** the factory's autopilot, its WAIT's preview.
- **Files & components:** `plugins/factory/scripts/autopilot.py` (`ranking_block()`),
  `tests/test_autopilot.py`.
- **Downstream:** the person reading autopilot's question; the run's summary, if it reuses the
  block.
- **Contracts:** autopilot's WAIT (AGENTS.md, *Autopilot*): only what the yes shows changes, never
  what it approves.

## Constraints

- The ranking file's hash, `--preview`'s `ranking.hash` and `--begin`'s check stay as they are.
- The judged count is read from the ranking's own `by` field (`judged`), never worked out again.

## Open questions

None.

## Approach

In `ranking_block()`, count the cut lines (`ranking["lines"][RANKING_SHOWN:]`) whose `by` is
`judged`, and when it is above zero, put `({n} judged in scope by the supervisor)` between the
count and `in <path>`, its words taken from `RANKED_BY["judged"]` so the two can't drift. Add a
test beside the one at `tests/test_autopilot.py:948` with judged seeds past the cut, and keep
that one for the form with none.

Nits taken in: 2026-12-22-9.
