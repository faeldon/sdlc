---
id: 840
slug: test-comments-and-survey-budget
tier: 1
impact: none
stage: shipped
created: 2027-01-02
opened: 2027-01-01T16:14Z
updated: 2027-01-02
shipped: 2027-01-02
idea:
depends_on:
serves: [O7]
origin: self
---

# 840 — Three test files say what is true, and the survey skill's size is checked first

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three small things in the tests are wrong.

- `_factory_beside()`'s docstring in `tests/test_modules.py` says it returns "all eight others". It
  returns eleven.
- `tests/static_gate.py`'s `STATIC` runs every skill's size budget before the slow tests, except the
  survey skill's. `docs/CONTRIBUTING.md` says it runs "the skills' budgets".
- The comments beside `READING_GIT_BOUND` and `STEP_GIT_BOUND` in `tests/test_train_gate.py` give
  their figures "with 817's cuts to the landing's reads". 817's cuts never reach what those two
  limits count: the code before 817 measures the same 254 and 170. A reader would think these limits
  catch the cut reads coming back, and they don't.

## Outcome

- `_factory_beside()`'s docstring is true, and stays true when a module is added.
- `pytest --static` runs `test_survey_s_skill_stays_under_its_budget`.
- Each of the two comments says what its figure is, that the limit doesn't guard 817's cuts, and
  which tests do.
- **Moves O7:** a survey skill that grows past its budget is caught in the first seconds of the gate,
  before any slow test runs.

## Adds or removes

It adds one line to a list, and corrects three comments. It removes a count that goes stale.

## Affected

- **Area:** the plugin's own tests.
- **Files & components:** `tests/test_modules.py`, `tests/static_gate.py`, `tests/test_train_gate.py`.
- **Downstream:** none. No host receives these files' effects.
- **Contracts:** none.

## Constraints

- No test is weakened, and neither limit's value changes.

## Open questions

None.

## Approach

Nits taken in: 2027-01-01-16, 2027-01-01-22, 2027-01-01-25.

1. **2027-01-01-16:** drop the count from `_factory_beside()`'s docstring, as `_beside()` in the same
   file already does. The nit asked for a corrected count; with none, the next module can't make it
   wrong.
2. **2027-01-01-22:** add `tests/test_skills.py::test_survey_s_skill_stays_under_its_budget` to
   `STATIC`, beside the other skills' budgets.
3. **2027-01-01-25:** reword the two comments: each figure was measured again at 817, whose cuts it
   doesn't count. Name the tests that do guard them: `test_begin_asks_git_for_no_changes_paths` and
   `TRAIN_GIT_BOUND` (`tests/test_train.py`),
   `test_a_change_below_the_bound_is_never_compared_with_its_base` (`tests/test_land_base.py`) and
   `test_a_change_entry_reads_its_parts_once_but_after_a_probe` (`tests/test_land_question.py`).
   Both limits stay: 254 plus 5% is 267 and 170 plus 10% is 187, which is already the measured figure
   plus the margin the nit asks for.
