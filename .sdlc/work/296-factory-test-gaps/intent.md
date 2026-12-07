---
id: 296
slug: factory-test-gaps
tier: 1
impact: none
stage: shipped
created: 2026-12-07
opened: 2026-12-07T08:36Z
updated: 2026-12-07
shipped: 2026-12-07
idea:
depends_on: [293]
serves: [O6]
origin: self
---

# 296 — Close five gaps the factory's test reviewers left in its tests

## Problem

Five `tests` nits are open, each a rule the factory's code keeps that no test would catch breaking,
raised by the test reviews of 250, 268, 272, 274 and 279:

- `test_person_steps_read_the_run_s_builder_reports` (`tests/test_factory_loop.py`) covers the
  restart cutoff but not an upgraded round (`read_upgrade()`, `round-N.upgraded.md`), which 250's
  R2 also names.
- `_met_lock` in `landing.py` keeps a gate's or accept's output out of the index-lock retry, and
  its `problem` branch is unexercised: no test in `tests/test_train.py` pins either.
- `_task_prompt()`'s review branch reads reviewers from `state["answered"]` when there is one, and
  no test in `tests/test_prompts.py` passes an answered state.
- `test_a_handback_step_fills_the_track` (`tests/test_board.py`) also writes `decision.md`, which
  marks every step done on its own, so it passes with `board.py`'s change reverted.
- 279's constraint that an ejection the person chose is never undone by a later success has no
  test: eject, run `resolve --continue`, and the change should stay ejected.

## Outcome

- Each of the five has a test that fails when the rule it names is broken, and passes on today's
  code.
- No code outside `tests/` changes, unless a new test shows the rule doesn't hold, which is then a
  finding for the review rather than a silent fix.

## Approach

Nits taken in: 2026-12-04-35, 2026-12-04-58, 2026-12-04-62, 2026-12-04-63, 2026-12-05-4.

- Add or tighten one test for each, beside the tests it names, reusing the files' own helpers and
  fakes; for 2026-12-04-63, drop `decision.md` from the existing test so only the step record
  drives it.
- For each, check the new test fails with the guarded code removed or reverted (say how in the
  builder's report), so none passes without the code it pins.
- Mark a test `portable` only where its neighbours are.
- **Moves O6:** the factory's landing and review rules each have a test that would catch them
  breaking.
