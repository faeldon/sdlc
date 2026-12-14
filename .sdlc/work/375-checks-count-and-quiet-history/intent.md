---
id: 375
slug: checks-count-and-quiet-history
tier: 1
impact: patch
stage: shipped
created: 2026-12-14
opened: 2026-12-14T11:00Z
updated: 2026-12-14
shipped: 2026-12-14
idea: [2026-12-14-1, 2026-12-14-2, 2026-12-14-17]
depends_on:
serves: [O5]
origin: self
fixes: [2026-12-14-1, 2026-12-14-2]
---

# 375 — Count a checks.md check as a requirement's proof in every factory role, and keep barely-run blocks out of the machine history

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two factory roles still ask for proof the process says a requirement doesn't need, and each ask
costs a round. `guide/review.md` (Pass 1) says a requirement with code but no test that would fail
without it is a finding "unless only a revert could fail it and the change's `checks.md` holds the
check that proves it", and 362-revert-only-to-checks told `reviewer-test` to ask for such a check in
`checks.md` instead of a suite test. But `plugins/factory/agents/reviewer-code.md` (Pass 1,
line 67, and the verdict rule at line 100) still counts "code but no test that would fail without
it" as a Required finding with no such exemption, so the code reviewer can ask for the very suite
test the test reviewer is told to reject (2026-12-14-1, med). And
`plugins/factory/agents/approver.md` lists "a requirement with no test" (lines 55 and 112) as a
look it always escalates, with no exemption for a requirement a sound `checks.md` section proves,
so a change built exactly as the process asks can be escalated for it (2026-12-14-2, low). Every
CHANGE a reviewer asks for costs a rework and a round gate, and every needless escalation a stop
for the person.

Beside them, in the machine's measure: `_use_end()` (`plugins/factory/scripts/factory.py`, ~5291)
adds a row to `MACHINE_HISTORY` for any held block whose `wall` is above 0, so a block that barely
ran (a gate that never started its command, an instant failure) adds a near-zero `cores` row, and
several in a row pull that step's 90th-percentile measure, and so its `fit_weight()`, down to 1
(2026-12-14-17, left undone by 366-admit-by-measured-fit). A step admitted at weight 1 that then
runs the full suite crowds every other step on the machine.

## Outcome

- `reviewer-code.md` counts a requirement as covered when only a revert could fail it and the
  change's `checks.md` holds the check that proves it, in the words `guide/review.md` uses, in its
  Correctness pass and its verdict rule alike; it never asks for a suite test in that case.
- `approver.md` reads a requirement a sound `checks.md` section proves as one with its test: no
  `look` and no ESCALATE on that ground, in both places it lists "a requirement with no test".
- A held block whose `wall` is under a floor adds no row to `MACHINE_HISTORY`; its use still goes to
  the change's `MACHINE_USE` as before. A test runs a near-instant block and a long one and asserts
  only the long one reaches the history, and that a run of instant blocks leaves `measured_cores()`
  as it was.
- **Moves O5:** fewer needless rounds and escalations, and a fit weight that no longer collapses
  after a few failed starts, so steps aren't admitted under their real weight.

## Affected

- **Area:** the factory's agent prompts, and its machine measure.
- **Files & components:** `plugins/factory/agents/reviewer-code.md`,
  `plugins/factory/agents/approver.md`, `plugins/factory/scripts/factory.py` (`_use_end()`, a new
  floor constant beside `HISTORY_ROWS`), `tests/test_machine.py` (or the history tests' file), and
  the factory README's machine-history paragraph if it states what a row is.
- **Downstream:** every factory run's code review and approver; the fit weight every held step
  takes.
- **Contracts:** the review guide's Pass 1 wording is the source the prompts copy, not changed
  here; measuring never stops a step (`_use_end()`'s rule) stays.

## Constraints

- The exemption is only `guide/review.md`'s: only a revert could fail it and `checks.md` holds the
  check. A requirement a suite test could prove still needs one.
- The approver still escalates a requirement with neither a test nor a sound `checks.md` section.
- A block under the floor still records its use in `MACHINE_USE`: only the history skips it.

## Open questions

- What floor? A gate's command that never started returns in well under a second; the shortest
  real step (a quick `check`) takes several. The build proposes one from the history it has, as a
  default.

## Approach

Copy `guide/review.md`'s exemption clause into `reviewer-code.md`'s Correctness pass and its
verdict rule's "a requirement with no code or no test", and into both of `approver.md`'s "a
requirement with no test" lines, as "a requirement with neither a test that would fail without it
nor a `checks.md` check that proves it (only a revert could fail it)". In `_use_end()`, add the
history row only when `wall` is at or above a new `HISTORY_MIN_WALL` (seconds), leaving the
`MACHINE_USE` row unchanged; test both sides of the floor and that instant rows don't move
`measured_cores()`. If the README describes the history's rows, say they skip blocks under the
floor.
