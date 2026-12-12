---
id: 345
slug: surface-supervised-calls
tier: 2
impact: patch
stage: shipped
created: 2026-12-12
opened: 2026-12-12T01:11Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-11-12
depends_on: [341]
serves: [O4, O5]
origin: self
---

# 345 — The retrospective never calls a command unused when it runs where no record shows it

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

For three windows running, `retro`'s `surface` has put `sdlc.py groups`, `lookup`, `mark-spec`,
`factory.py write-spec` and `sdlc-factory:spec` on its retire list (`RETIRE_AFTER`). But the
skills do run them: 2026-11-22-44 found every one called. They run from the supervisor's session
or the person's, outside any change's recorded sessions, so no `Sdlc-Tool` trailer ever counts
them. The 2026-12-11 retrospective's Simplicity insight recommended checking callers before
retiring them, and its direction doc dropped the retirement for this reason (seed 2026-12-11-12).

`_states()` in `scripts/retro.py` marks a command `unmeasured` (`OUTSIDE_WHY`) only when *all* of
its calling skills run outside a change (`SKILL_RUNS`). Some cases slip through:
- `write-spec` is called by `sdlc-factory:build` (supervised) and by `sdlc-factory:spec`, which
  counts as inside.
- `groups` and `lookup` are called by `/sdlc:intent` before the change it opens exists.
- `mark-spec` is called only by `/sdlc:spec`.

In each case one caller counted as inside is enough for zero uses to read as `unused`. So the
retire list holds things a record could never have shown running, which `surface`'s own rule
("an item no record could show is `unmeasured`, never `unused`") forbids.

## Outcome

- A command whose every call a skill makes runs where no change's sessions record it reads as
  `unmeasured`, with its `why`, never `unused`. This holds whether the call runs in the
  supervisor's session, the person's main-checkout session, or a step before the change exists.
- On this repo's history, `groups`, `lookup`, `mark-spec`, `write-spec` and `sdlc-factory:spec`
  leave the retire list, unless a record shows a window in which a call could have been counted
  and wasn't.
- A command a record could show running, and that didn't run, is still `unused`, so the retire
  list keeps meaning something.
- `docs/FEATURES.md` and `docs/PROCESS.md` stay true to the code (`tests/test_feature_map.py`).

## Affected

- **Area:** the retrospective's Simplicity band (`surface`)
- **Files & components:** `scripts/retro.py` (`SKILL_RUNS`, `_states()`, `_callers` or wherever a
  command's calling skills are found, perhaps per call site rather than per skill), possibly the
  skills' text if a call site needs marking, `docs/REFERENCE.md` (*Retrospectives*), tests
- **Downstream:** every retrospective's retire list and surface share, here and in the host
  repos' figures, and the person deciding what to retire
- **Contracts:** `surface` is built from the code (`COMMANDS`, `CONFIG_KEYS`, the skill folders),
  never a hand-kept list; an item no record could show is `unmeasured`, never `unused`; `retro` is
  read-only but for its report; `factory.py` is read as text, never run

## Constraints

- The surface share's definition (`used / (used + unused)`) is unchanged. Only which items count
  as unused changes.
- No hand-kept list of command names: whether a call is recorded is decided from where the skill
  runs it, as `SKILL_RUNS` does for skills.

## Open questions

- ~~Is the fix per call site (each skill's step that runs the command, inside or before the change)
  or per skill, with `sdlc:intent` and `sdlc:spec` given a where of their own?~~ Resolved: per
  file (a side file can be classed in `SKILL_RUNS`), and by whether a recorded caller ran in the
  window (spec R1, R2).
- ~~Should a command with one recorded caller and one unrecorded one be `used` when any record
  counts it, `unmeasured` when none does, and `unused` never? Or `unused` when the recorded caller
  ran in the window and didn't call it?~~ Resolved: `used` when any record counts it, `unmeasured`
  when no recorded caller ran, `unused` only when one ran and didn't call it (spec R2, R3).
