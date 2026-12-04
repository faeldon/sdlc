---
id: 270
slug: register-moves-no-regate
tier: 2
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:55Z
updated: 2026-12-05
shipped: 2026-12-05
idea: 2026-12-04-49
depends_on: [269]
serves: [O5]
origin: self
---

# 270 — A landing train doesn't gate again when the base branch moved only by register commits

## Problem

A train follows `main` moving under it (`land.moves`) by re-stacking every change and gating the
tip again, but a commit that touches only `.sdlc/work/inbox.md` (`File`, `Update`, `Retire`)
can't change what the gate tests. On 2026-12-04, register commits during 255's train cost it two
extra gates and two landing review rounds. Filing a bug or an idea while a train runs is ordinary
work, and today it costs the landing a gate each time.

## Outcome

- A move whose new commits touch only the register (`work.register`) rebases each change without
  a new gate or landing review.
- A move with any other path in its new commits gates and reviews as today.
- Land's question says so, since it changes what the yes says is gated.
- Tests: a register-only move lands with no new gate record; a move with one other path gates.
- **Moves O5:** a landing costs fewer gates and review sessions while people file work beside it.

## Constraints

- Changes what a WAIT approves (land's question), so Tier 2.
- The register is still committed only by `inbox-commit` and close; the train never edits it.

## Open questions

- ~~Does a register-only move count toward `land.moves`?~~ Resolved: no, it is counted apart as `register_moves` (spec R3).
- ~~Does `Close` of another change count as register-only, or only `inbox-commit`'s commits?~~ Resolved: neither by subject; the tree diff decides, so another change's `Close` (its merge brings code) is followed as today (spec R1, Design).
