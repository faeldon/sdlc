---
id: 307
slug: retro-figure-gaps
tier: 2
impact: minor
stage: shipped
created: 2026-12-07
opened: 2026-12-07T13:27Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-11-22-41, 2026-12-04-4, 2026-11-21-49, 2026-11-20-56]
depends_on:
serves: [O4]
origin: self
---

# 307 — The retrospective reads fixed bugs, hand-written specs' drift, autopilot's overturns and call-only key reads

## Problem

Four figures the retrospective reads wrong or not at all:

- A milestone's `Groups:` line can name a `[bug]`, and the change that fixes it removes the entry
  with an `Sdlc-Fixes:` trailer on its `Close` commit, but `retro`'s `direction.milestones` still
  reads that entry as `vanished`, not shipped (2026-11-22-41; 198 fixing 2026-11-20-27 under M20 is
  the case).
- A spec written by hand with `/sdlc:spec` has no drift figure, because nothing records a hash of
  `spec.md` when design ends; only factory specs, drafted by the spec-writer, get one
  (2026-12-04-4).
- The overturn rate for autopilot's calls (a `→ decided by autopilot:` line the person later
  reversed) is listed as unmeasured (`OVERTURNED`, `count: None`), left for later by 216
  (2026-11-21-49).
- The surface's key scan counts any mention of a key's name as a read, so a key a command reads on
  one branch looks the same as one it reads on every run (2026-11-20-56).

## Outcome

- A bug a landed change fixed (its id on an `Sdlc-Fixes:` trailer) reads `shipped` under its
  milestone, with the change that fixed it.
- `/sdlc:spec` records a hash of `spec.md` when design ends, and a hand-written spec gets the same
  drift figure a factory spec does.
- The retrospective counts autopilot's calls that a person later overturned, and how many, from
  records that already exist, or says exactly which record is missing; `OVERTURNED` stops being
  unmeasured when it can be counted.
- The surface's key scan separates keys read on every run from keys read on a branch, by following
  calls rather than every mention.
- Every other figure reads as today, and each has a test.
- **Moves O4:** the retrospective's figures rest on what happened, not on what it couldn't see.
