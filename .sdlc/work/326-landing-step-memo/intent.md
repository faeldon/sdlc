---
id: 326
slug: landing-step-memo
tier: 2
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T05:35Z
updated: 2026-12-08
shipped: 2026-12-08
idea: 2026-12-08-22
depends_on: [311, 315, 316, 319, 320, 321, 322]
serves: [O3]
origin: self
---

# 326 — Each landing step asks git each fact once

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

310 gave the factory a git memo (`git_memo()` and `_git_call()` in
`plugins/factory/scripts/factory.py`): while one is open, answers about refs and objects are kept,
reads of the working tree or index run every time, and anything else empties the memo before it
runs. Only two callers open one: a plain train reading (`landing.cmd_train()`) and a single
`load_config()` call. A driven train of two dropped from 743 git processes to 352 for its readings.

The steps a train takes still ask git the same questions over and over within one call: `land`
(`cmd_land()`), `gate --land` (`cmd_gate()`), `land-verdicts` (`cmd_land_verdicts()`) and `land
--close`. 310's spec ruled a memo per step out of its scope ("no step of the landing opens one"),
and carried it forward as idea 2026-12-08-22.

There is a prerequisite, nit 2026-12-08-23 from 310's ship review: the landing's own git writes run
`subprocess.run(["git", …])` directly, not through `_git_call()`: the commit (`commit -F -`),
`rebase --onto`, `reset --keep` and `rebase --continue` in `landing.py`. Today no memo is open
around them, so nothing reads stale. Once a step opens one, a `rev-parse HEAD` kept before one of
those writes would be read back unchanged after it, which is the review doc's "git state read after
the step that changed it".

## Outcome

- Every git write the landing makes empties an open memo before it runs, whether it goes through
  `_git_call()` or not (2026-12-08-23). A test opens a memo, reads a ref, runs each of the
  landing's direct writes in a scratch repo, and fails unless the next read sees the new value.
- `land`, `gate --land`, `land-verdicts` and `land --close` each open one memo for their own call,
  emptied as it returns, so no answer outlives the step.
- A test counts the git processes of a driven train's steps, as 310's count of a plain reading
  does, and fails if they rise past a set bound; the count before and after is in the change's
  notes.
- Every train test passes unchanged: each step's JSON and its effects are what they were.
- **Moves O3:** each landing does less bookkeeping, and the train tests that drive it run faster.

## Affected

- **Area:** the factory's landing (`plugins/factory/scripts/landing.py`, a `[review] sensitive`
  path) and its git reads (`plugins/factory/scripts/factory.py`)
- **Files & components:** `landing.py` (`cmd_land()`, `cmd_land_verdicts()`, the close step, and
  each direct git write: the commit, `rebase --onto`, `reset --keep`, `rebase --continue`),
  `factory.py` (`cmd_gate()`, `git_memo()`, `_git_forget()`), `tests/test_train.py`,
  `tests/factory_helpers.py`
- **Downstream:** every landing, the train loop and autopilot, which run these steps
- **Contracts:** the memo never keeps a working-tree or index read, and never outlives the call
  that opened it (310); "Landing, in `scripts/landing.py`, is the one place it commits"; the
  records ledger, whose reads must not be kept across the write that vouches a record

## Constraints

- No step's output or effect changes: only how many times git is asked.
- A step that writes and then reads (commit, then `rev-parse HEAD`) always reads the new state.
- The memo stays one process-wide value opened by one caller at a time; no step opens one inside
  the train loop's own reading.

## Open questions

- ~~Is it enough to empty the memo beside each direct write, or should the direct writes go through
  `_git_call()`?~~ Resolved: neither; one runner in `landing.py`, `_git_run()`, empties it by
  `_git_class()`'s rule, and a test holds every git call there to it (spec R1, R2).
- ~~Does `land --close`'s own rebase need the same treatment?~~ Resolved: yes, it goes through
  `_git_run()` like every other write, though `_sdlc()` already forgets before `sdlc.py close` (spec R1).
