---
id: 659
slug: tidy-after-trimmed-reviews
tier: 1
impact: none
stage: shipped
created: 2026-12-28
opened: 2026-12-28T09:22Z
updated: 2026-12-28
shipped: 2026-12-28
idea: [2026-12-28-25, 2026-12-28-26, 2026-12-28-27]
depends_on:
serves: [O6]
origin: self
---

# 659 — Tidy up after 651's trimmed reviews

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

- **Moves O6:** the person sees which reviews a landing left out after it closes, not only while
  it runs, and the build question says plainly what the builder may skip.

## Problem

651 (Reviews run where they can catch something) landed with three undone notes, each filed as a
seed:

1. **The closed landing card forgets what was left out (2026-12-28-25).** The board's landing card
   names a review the landing left out only while the step record carries `LEFT-OUT:`
   (`scripts/board.py`, the `review` row's `left out <roles>` label, from `rec["left_out"]`). Once
   `land --close` writes its own step, the past row shows plain `review`, so after the landing the
   person can no longer see that a review was skipped, or why.
2. **The train tests run at full depth by default (2026-12-28-26).** `tests/test_train.py` drives
   most landing reviews on full-depth fixtures; since 651, those that need a landing review opt
   into the light depth (`_three(..., light=True)`, `LIGHT_PATH`, 59 calls to `_three`). Most real
   runs are light, so the fixtures read further from them than they need to.
3. **The build question's skip clause is worded for several (2026-12-28-27).** It says "less any of
   behaviour its builder's first report skips with a reason" (`skips_clause()`,
   `plugins/factory/scripts/factory.py`) and the preview "less any of behaviour its builder skips"
   (`run_clauses()`), though since 651 the light depth offers one skippable reviewer at either tier.
   The builder's prompt is already worded for one or several (`skip_part()`); the question, which
   the build skill quotes (`skills/build/SKILL.md`), isn't.

## Outcome

- After a landing closes, its card's `review` row still names each reviewer the landing round left
  out, with its reason as the row's title, as it does while the step runs. A test shows the closed
  card keeping it, and a landing that left nothing out showing plain `review`.
- `_three()` and the train fixtures default to the light depth; the tests that need full depth say
  so (`light=False`), and every train test still passes.
- With one skippable reviewer, the build question and its preview name it singly ("less the
  behaviour reviewer, if its builder's first report skips it with a reason"); with several, they
  read as today. `skills/build/SKILL.md`'s quoted form says the same. A test pins both wordings.

## Adds or removes

Adds nothing new: the card keeps a reading it already makes, a fixture default flips, and a clause
gets the one-or-several wording `skip_part()` already has. No mechanism underneath would do it.

## Affected

- **Area:** the board's landing card; the train tests; the factory's build question.
- **Files & components:** `scripts/board.py` (and `scripts/run_records.py` or
  `plugins/factory/scripts/landing.py`, wherever the closed landing's step record must keep its
  `LEFT-OUT:` lines), `tests/test_train.py`, `plugins/factory/scripts/factory.py`
  (`skips_clause()`, `run_clauses()`), `plugins/factory/skills/build/SKILL.md`, their tests.
- **Downstream:** the board's page reads the card; the build skill quotes the question; the train
  tests guard the landing.
- **Contracts:** the board writes nothing and builds every node with `textContent`; the build
  question is the script's words, never a model's; a WAIT's question is pinned by
  `tests/test_skills.py`.

## Constraints

- The board still writes nothing: the left-out names come from records the landing already writes.
- Flipping the fixture default changes no test's meaning: a test that relied on full depth opts in
  explicitly, never silently changes what it checks.

## Open questions

- Should the closed card read the left-out names from the landing's own round record, rather than
  from `runs/step.md`, which `land --close` overwrites?

## Approach

Three small edits, one per seed. For the card, keep the landing round's `LEFT-OUT:` lines where the
closed landing's record is read (the round's review record, or carried into the step `land --close`
writes), so `board.py`'s `review` row finds them after the close as it does before. For the
fixtures, make `light=True` the default of `_three()` and `_repo()` in `tests/test_train.py`, and
pass `light=False` to each test that needs a full-depth landing review. For the wording, have
`skips_clause()` and `run_clauses()` name one skippable reviewer as `skip_part()` does ("the
behaviour reviewer, if its builder's first report skips it") and keep "any of …" for several, and
update `skills/build/SKILL.md`'s quoted form to match. Each with a test that fails without it.
