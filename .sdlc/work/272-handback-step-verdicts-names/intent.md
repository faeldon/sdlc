---
id: 272
slug: handback-step-verdicts-names
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:59Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-17
depends_on:
serves: [O6]
origin: host
---

# 272 — The build's hand-back is a step verdicts names

## Problem

"The supervisor forgot the build's hand-back (`stage NNN test` after `done`), leaving a finished
change at `stage: build`." `verdicts` (`loop_state()` in `plugins/factory/scripts/run_state.py`)
says `next: done` once a readable decision is in, and the move to `stage: test` is a line in
build's Step 3 for the supervisor to remember. A host's supervisor forgot it; so did autopilot on
2026-12-04, leaving 250, 251 and 252 at `stage: build` (bug 2026-12-04-43, change 265), where
`land-check` can't see them and `status` lists them as still building.

## Outcome

- "`verdicts` returns `next: handback` while a readable decision is in and the stage hasn't
  moved", and `done` only once the change is at `stage: test`.
- Build's skill takes the `handback` step as it takes every step `verdicts` names, so the
  hand-back is one the loop names rather than one to remember.
- Tests: a change with a decision at `stage: build` reads `handback`; at `stage: test`, `done`.
- **Moves O6:** a change the factory finished is always in front of its person to land.

## Approach

- In `loop_state()`, read the change's stage and name `handback` before `done` while it is
  `build` with a readable decision.
- Build's `SKILL.md` Step 3: `handback` runs `factory.py stage <NNN> test`, then `verdicts` again.
- Every reader of `next: done` (the board, `status`, autopilot) treats `handback` as finished but
  for the move; 265 can use it for autopilot's held changes.
- Tests in `tests/test_factory*.py` for both readings, and `test_skills.py` for the step.

## Constraints

- `verdicts` decides from the rounds and the change's own files alone.
- `stage` is the only writer of `stage:`; `verdicts` never moves it.

## Open questions

- Should `handback` go before or after 265, which hands back autopilot's held changes?
