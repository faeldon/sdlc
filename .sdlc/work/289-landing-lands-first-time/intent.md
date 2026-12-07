---
id: 289
slug: landing-lands-first-time
tier: 2
impact: minor
stage: shipped
created: 2026-12-07
opened: 2026-12-07T02:40Z
updated: 2026-12-07
shipped: 2026-12-07
idea: [2026-12-07-2, 2026-12-07-3, 2026-12-07-4]
depends_on:
serves: [O3, O6]
origin: self
---

# 289 — A landing lands the first time: a stale build meets main before its gate, a fix for each change, and checks that survive a rewrap

## Problem

On 2026-12-06 and -07 three changes that were correct took eleven landing attempts between them,
for three reasons the factory could have handled:

- **A change built far behind `main` meets today's code only at the landing gate**
  (2026-12-07-2). 265 and 273 were built about 50 commits behind `main`, and a resumed run's
  `fresh` is `held` by design, so each first met today's `main` at the landing's gate: 273 went
  red three times (a stale recorded prompt copy, then its own tests broken once 280 removed the
  evidence fallback) and was shipped by hand; 265 went red once (a test stand-in without
  autopilot's new `pinned=`). Each gate ejection threw away the landing agent's conflict
  resolution, so the next attempt resolved it again.
- **A train takes one fix** (2026-12-07-3). `train --begin` takes `--fix NNN=R<n>` once
  (`factory.py`'s `arg("--fix", …)` has no `action="append"`, where `--impact` beside it does), so a
  batch where two changes each needed a fix (273 and 280) had to be split into two trains.
- **An acceptance check that pins prose fails on a rewrap** (2026-12-07-4). 273's check grepped
  one whole phrase on a single line of AGENTS.md and `run_state.py`; the landing's conflict
  resolution merged that paragraph with `main`'s and rewrapped it, so the check failed with the text
  all there, and the train stopped at `eject`.

M28 in the direction doc sets the measure: ejections and fixes asked at the landing fall from
this window's 8 and 4 per 51 changes.

## Outcome

- A change whose branch is far behind `main` (a bound the spec sets, by commits or by files the
  base changed under its tests) is brought up to date and gated again before its landing's gate,
  or `land-check` signals it so the person sees it before the yes; and a change ejected on a gate
  fault keeps its stack's conflict resolution for its next try, so a rerun doesn't resolve again.
- `train --begin` takes one `--fix NNN=R<n>` for each change in the batch; each fix is made as
  soon as its change sits in the stack, as one fix is today.
- The builder's brief, where it asks for `checks.md`, says that a check pinning prose greps a short
  token or joins lines first; and a check failing only because the text it greps was rewrapped is
  told apart from one whose text is gone, or prevented.
- Tests for each: a far-behind change is caught before the landing gate; two fixes in one train
  are each made; a rewrapped phrase doesn't fail a check written to the new rule.
- **Moves O3:** a correct change lands on its first landing, without a fix asked at the yes.
- **Moves O6:** the landing stops its person only for what needs them.
