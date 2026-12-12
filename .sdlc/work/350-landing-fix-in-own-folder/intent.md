---
id: 350
slug: landing-fix-in-own-folder
tier: 1
impact: patch
stage: shipped
created: 2026-12-13
opened: 2026-12-12T22:59Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-13-2
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-13-2]
---

# 350 — A landing fix to the change's own documents counts as a fix

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

On 2026-12-13, 349-train-tests-in-process was landed with `yes, with a change` and the fix "remove
the R10 section from checks.md". The train committed it, stacked it and ran the fix: the builder
removed the section correctly, and `land-fix --commit` refused it, "the builder changed nothing
outside the change's folder, and build/land-1.md doesn't say `FIX: ALREADY MADE` first, or as its
only answer". The train stopped at `fix`, with no gate run.

`cmd_land_fix()` (`plugins/factory/scripts/landing.py`) counts as `fixed` only tracked paths
outside `.sdlc/work/NNN-slug/` and the builder's new untracked files outside it. A fix whose whole
edit is one of the change's own documents (its `checks.md`, and as likely its `spec.md`, `plan.md`
or `intent.md`) reads as empty, so the landing offers a fix it can never take. The approver itself
advised this one (349's D3 and D4: remove the R10 section). The way round was `train --stop`, which
amended the edit into the change's commit, then a second landing with a plain yes: two questions,
a stopped train and a fix that lands with nothing in its commit saying it was made.

## Outcome

- A landing fix whose edit is to the change's own `checks.md`, `spec.md`, `plan.md` or `intent.md`
  is amended into the change's commit like any other fix, its message says `Fixed while landing`,
  and the train goes on to the gate and the landing review.
- The run records the landing itself writes in the folder while the fix runs (`runs/`, `build/`,
  `decisions.md`) still don't count as a fix: a builder that changed none of the documents still
  stops unless it answers `FIX: ALREADY MADE` with its evidence.
- A `checks.md` changed by the fix goes through the train's existing `checks` step (the read-only
  list and the approver's `CHECKS: HARMLESS`) before any `accept` runs it, as a `checks.md` changed
  since the yes does today.
- A test lands a train whose one fix removes a section from the change's `checks.md`, and it
  reaches the gate.

## Affected

- **Area:** the factory's landing.
- **Files & components:** `plugins/factory/scripts/landing.py` (`cmd_land_fix()`, and
  `_not_already_made()`'s wording), `tests/test_land.py` or `tests/test_train.py`.
- **Downstream:** the person landing a change with `yes, with a change`; the train loop's `fix`
  step; the landing reviewers, who read the fixed commit.
- **Contracts:** the landing's WAIT (what `yes, with a change` approves) is unchanged: the person's
  fix words already approve this edit. The `checks.md` clearance rule (`checks_clearance()`) stays
  the gate on what runs.

## Constraints

- Never count the landing's own run records as the builder's fix.
- A changed `checks.md` never runs unattended unless the read-only list and the approver clear it.
- No change to what the question asks or when.

## Open questions

- Which documents count: the four named, or any tracked file in the folder outside `runs/`,
  `build/`, `reviews/` and `decisions.md`?

## Approach

In `cmd_land_fix()`'s `--commit`, add to `fixed` the tracked paths changed under the change's
folder that are its own documents (`checks.md`, `spec.md`, `plan.md`, `intent.md`), leaving out
the run records; `_amend_record()` already amends the folder into the commit, and `_say_fixed()`
then says the fix. Reword `_not_already_made()`'s "changed nothing outside the change's folder" to
match. Add a test in `tests/test_land.py` (or `tests/test_train.py`, in-process) where the fix
removes a `checks.md` section and the train reaches its gate, and one where only run records
change and it still stops.
