---
id: 616
slug: factory-tunes-its-settings
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T13:36Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-24-30
depends_on: [589, 591, 593, 596, 597, 598, 602, 608, 611, 613, 619]
serves: [O6]
origin: self
---

# 616 — The factory tunes its own settings from what its runs show

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`.sdlc/factory.toml` holds the settings that decide how a factory run spends time and money: the
machine's slots, the reviewers and rounds at full and light depth, which roles run on which model
at which effort, the light depth's threshold, `max_runs`, and the autopilot's bounds. Each was set
by hand, once, and is changed only when someone notices something. The factory's own records
already hold what would show whether a setting is right: each run's cost and time by role, how
often each reviewer's `CHANGE` lines the arbiter kept or dropped, rounds per change, machine waits
by cause, red round gates, and mends by cause.

`/sdlc:setup tune` (561) puts each core config key beside the repo's own figures and proposes
edits behind one approval, but it never edits `.sdlc/factory.toml`, and `sdlc` can't read the
factory's settings or most of its records. Nothing does the same for the factory. So a reviewer
whose findings the arbiter almost always drops keeps running every round, a role on a costly model
keeps it where a cheaper one would do, and the slots stay where they were set while agents wait.

## Outcome

- `factory.py tune` prints each `.sdlc/factory.toml` setting beside the figures the factory's run
  records hold for it, read-only, in the same shape as `sdlc.py tune`: the key, its value, its
  default, whether the file sets it, whether changing it could lighten a review, and each figure
  with its value and the `n` it was taken over, or `unmeasured` with why.
- `/sdlc-factory:tune` reads it and proposes edits to `.sdlc/factory.toml` behind one approval, with
  the same three outlets as `/sdlc:setup tune`: an edit that works alone, a seed for code a setting
  needs, or a `/sdlc:bug` line for a gap in the plugin. A proposal that would lighten a review says
  so first. With nothing worth changing it says so and writes nothing.
- The core's figures the factory needs (a round gate's time, `round_check`, `land_rest`) are read
  through the factory's own copies of the core's parsing, pinned by tests, never by importing
  `sdlc.py`.
- `./check.sh` passes.

- **Moves O6:** the factory's settings follow what its runs show, so a run spends on the reviews
  and models that catch faults, and stops for the person no more often than it needs to.

## Adds or removes

It adds a read-only command and a skill with one WAIT. Nothing underneath could be removed instead:
`sdlc.py tune` can't read the factory's settings or records, by the boundary that keeps `sdlc`
from loading the factory. It reuses `sdlc.py tune`'s output shape and the setup skill's three
outlets rather than inventing new ones.

## Affected

- **Area:** the factory's settings and run records.
- **Files & components:** `plugins/factory/scripts/factory.py` (a `tune` command),
  `plugins/factory/scripts/run_records.py` or a module beside it for the figures,
  `plugins/factory/skills/tune/SKILL.md`, the factory README, and tests (the skill invariants, the
  feature map).
- **Downstream:** none until the person runs it; afterwards every factory run reads the settings
  it changed.
- **Contracts:** `factory.py` never imports `sdlc.py`; a skill that writes has exactly one WAIT,
  asked in a dialog with its preview; `.sdlc/factory.toml` is the host's, edited only behind a yes.

## Constraints

- Read-only up to the yes: git reads and files alone, no agent, no host command, no network.
- Never propose a setting from a figure taken over too few runs to mean anything: the figure's `n`
  is always shown, and the skill says when it is too small to act on.
- The autopilot's `[autopilot] guards` and anything that guards a review are proposed only with
  `lightens review:` first.
- The new skill counts toward O7's token measure: keep it short, and put what only some runs need
  in a side file.

## Open questions

- ~~Which settings have figures enough to propose from today, and which only get `unmeasured` until
  the records hold more?~~ Resolved: the panel, rounds, each role's model and effort,
  `machine.slots`, `land.batch`, `land.moves` and `autopilot.debt`; the rest show none until a
  record holds one, and a figure over fewer than 5 changes is `few` (spec R4–R11).
- ~~Should `/sdlc-factory:tune` also be offered from `/sdlc:setup tune` when the factory is enabled,
  or stay its own skill?~~ Resolved: its own skill, with no pointer from setup's tune (spec,
  Alternatives rejected).
- ~~Does the retrospective name a factory setting worth tuning, the way it names a core key, or is
  that left to this skill?~~ Resolved: left to this skill; a retro pointer would be a change of its
  own.
