---
id: 518
slug: ready-wait-has-a-cause
tier: 2
impact: minor
stage: shipped
created: 2026-12-21
opened: 2026-12-21T15:33Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-20-11
depends_on:
serves: [O4, O6]
origin: self
---

# 518 — A ready change's wait before its landing starts gets a timed cause of its own

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The retrospective of 2026-12-20 found that a factory change spends 29% of its lead time ready and
waiting (n 117), from the approver's decision to its landing's first step (`ready_wait` on the
`Sdlc-Lead` trailer). And 92% of that wait is `wait_rest`: no cause `metrics.ready_split()` times
held it. No train, dialog, gate, slot, machine wait or acceptance check was running. That makes it
the largest share of lead time with no cause, larger than the gate's 6%.

The causes that are timed (`READY_CAUSES`: `checks`, `asked`, `train`, `pool`, `memory`, `gate`,
`slot`) say what the factory was doing. `rest` says only that it was doing none of them. So the
retrospective can't tell whether the change sat ready because:

- the person chose not to land it yet, or wasn't there;
- it was held behind another change, by a hold (`runs/held.md`), a `depends_on:`, or a train it
  had to follow;
- the factory never told anyone it was ready.

Only the last two are the factory's to shorten. `closing.py`'s `_ready_split()` reads every record
it has for the timed causes, but none of the records that would split `rest`.

## Outcome

- `ready_wait` is split by at least one more timed cause, read from records the change or the git
  common dir already holds or that the factory starts writing, so that most of today's `rest`
  falls under a cause that says whose wait it was: the person's or the factory's.
- The new cause is added to the `Sdlc-Lead` trailer as a `wait_<cause>` field. This extends
  `metrics.py`'s trailer contract and redefines nothing: the parts still add up to `ready_wait`. A
  `Close` commit from before it carries no such field and is read as unsplit for it, never as 0, as
  `wait_pool` and `wait_memory` were from 359.
- The retrospective's ready-wait split (`READY_SPLIT` in `retro.py`) shows the new cause beside
  the others, so the next retrospective can say what the 29% is.
- Tests show each, and `./check.sh` passes.
- **Moves O4:** the retrospective's largest unexplained share of lead time gets a cause, so the
  direction it sets about landing rests on evidence.
- **Moves O6:** if the cause turns out to be the factory's (a change no one was told was ready),
  that becomes visible, and a later change can shorten it.

## Adds or removes

It adds one or more causes to an existing split, in the trailer format `metrics.py` already
defines for extension. Where a cause needs a record that doesn't exist yet (when the person was
first told a change was ready, say), it adds that record too. Nothing is removed: `rest` stays,
holding whatever no record explains.

## Affected

- **Area:** close's `measure` step and the retrospective's figures.
- **Files & components:** `scripts/metrics.py` (`READY_CAUSES`, `READY_TIMED`, `ready_split()`, the
  module docstring's trailer contract, `lead_trailer()`); `scripts/closing.py` (`_ready_split()`,
  `_lead_marks()`); `scripts/run_records.py`, if a new record is read there; `scripts/retro.py`
  (`READY_SPLIT` and its labels); the factory, if it must start writing a mark (for example
  `plugins/factory/scripts/factory.py` or `holding.py`); `docs/REFERENCE.md`, *Metrics*;
  `tests/test_metrics.py`, `tests/test_retro.py` and the close tests.
- **Downstream:** every `Close` commit from now on; the retrospective's reading of older ones,
  which must not change; the board, if it shows a ready card's wait.
- **Contracts:** the `Sdlc-*` trailer format, which is extended and never redefined (AGENTS.md,
  *Metrics*); `run_records.py` as the one reader of a factory run's records, kept pure;
  `closing.py` as a `[review] sensitive` path; measuring never refuses (`Sdlc-Coverage`).

## Constraints

- The parts of `ready_wait` still sum to it exactly, rounded cumulatively as now.
- An older `Close` commit reads as it did: no new field means unsplit for that cause, never 0.
- Measuring never refuses: a record that can't be read leaves its cause out, and `rest` holds the
  time.
- No cause is inferred from what a model says. Each is a span from a record with times in it.

## Open questions

- ~~Which causes split `rest`? Candidates: held (a hold's span in `runs/held.md`, or a `depends_on:`
  change not yet closed), behind (another change ahead of it in a landing order), told (from the
  supervisor's report that it is ready to the person's first landing step), and away (no session
  of the person's running).~~ Resolved: `depends` and `handed` (R1, R6, R7); held can't occur in the
  window, behind is already `train`, and away can't be read reliably.
- ~~Is there a record of when the person was told a change is ready, or must the factory start
  writing one? For example, a `ready` mark that `stage <NNN> test` stamps, and the first `land` or
  `land-check` naming it.~~ Resolved: none exists, so `stage <NNN> test` writes a handback mark (R4).
- Does a cause on the person's side, such as away, belong in the factory's figures at all, or only
  the causes the factory could shorten?
