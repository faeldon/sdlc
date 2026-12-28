---
id: 667
slug: next-up-box-skips-held-seeds
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T12:14Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-36
depends_on:
serves: [O3]
origin: self
---

# 667 — The board's Next up box never names a seed another draft holds

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The register drawer's Next up box shows `register()`'s `next` (`scripts/board.py`), which is
`next_up()`'s `items[0]` (`scripts/sdlc.py`). `items` leaves out taken nits, but not a ready idea or
bug that another seed's draft holds. So the box can name a seed whose command reads `held by seed
<lead>'s draft`: no command to run, and a suggestion the person can't act on. 661 (the register
shows what is free) left this undone and carried it forward as this seed.

`status` lists the same row on purpose, with that `held by` command, and its skill says to
recommend the lead's line instead. Only the box, which names one row as the next step, gets it
wrong.

## Outcome

- The Next up box names the first row of `items` whose command isn't `held by seed …'s draft`, or
  none when every row is held. A draft's lead stays eligible, since its command,
  `/sdlc-factory:build <every id it holds>`, takes the whole draft.
- The drawer's highlighted Next up row is the same row as the box.
- `status`'s Next up list is unchanged: it still lists a held row, with its `held by` command.
- A test proves a register whose first ready row is held by another seed's draft names the next
  free row in `next`, and one whose only ready row is held names none.

## Adds or removes

It adds one rule to how `register()` picks `next`, the same rule `status`'s skill already applies
by hand. Nothing underneath would do instead: filtering `items` in `next_up()` would drop the held
row from `status` too, where it is listed on purpose.

## Affected

- **Area:** the board's register drawer.
- **Files & components:** `scripts/board.py` (`register()`), and `scripts/board.html` only if its
  highlighted row isn't read from `next`; `tests/test_board.py`.
- **Downstream:** the person reading the drawer; `status` and `next_up()`'s callers are untouched.
- **Contracts:** the board writes nothing and builds every node with `textContent` (AGENTS.md,
  *The board*); the register is read through `next_up()` and never re-ranked (`register()`'s
  docstring, 287).

## Constraints

- Never re-rank: the box takes the first eligible row in `next_up()`'s order.
- `startable`, `groups` and each row's `taken_by` are unchanged.

## Open questions

- None.

## Approach

In `register()`, set `next` to the first row of `found["items"]` whose `command` doesn't start with
`held by `, or None. `seed_command()` words that prefix for a seed another lead's draft holds and
for no other row, so the rule follows the command the row already carries. Check whether
`board.html` marks the highlighted row from `reg.next` (it reads `const next = reg.next`); if so it
follows without an edit. Add tests in `tests/test_board.py`: a seed draft holding the first ready
idea makes `next` the second; a draft holding the only ready idea makes `next` None; the lead's own
row stays eligible.
