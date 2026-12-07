---
id: 291
slug: hold-until-dependencies-land
tier: 2
impact: minor
stage: shipped
created: 2026-12-07
opened: 2026-12-07T04:45Z
updated: 2026-12-07
shipped: 2026-12-07
idea: 2026-12-07-15
depends_on:
serves: [O3, O6]
origin: self
---

# 291 — Build can open a change and hold it until what it depends on lands

## Problem

A seed taken with `/sdlc-factory:build` either opens and builds at once or is discarded: its
question has no answer that opens the change and waits. On 2026-12-07, seed 2026-12-07-8 (the
evidence module) was drafted to a spec, then held by hand until 288, 289 and 290, all editing
`factory.py`, had landed; the only record of the hold was the supervisor's word in one session,
and the seed folder showed on the board as a draft, not as a change waiting on others.

`depends_on:` exists on every intent, but in a supervised run it only orders landings (`ready` and
`land-check` put a change after what it depends on); `start` never reads it, so nothing stops a
build whose dependencies are still in flight, and nothing tells the person when a held change can
start. Autopilot already builds a change only once what it depends on has landed; the supervised
path doesn't. Nor does anything compare a new seed or change with the changes still building:
`ready`'s `overlaps` reads only ready changes, so the call that 2026-12-07-8 shouldn't build beside
three others in `factory.py` was made by reading, not by the script.

## Outcome

- Build's question, for a seed and for a change, has an answer that opens the change (for a seed,
  `open-seed` as today: number, worktree, issue, a Tier 2's spec written) and holds it at
  `stage: plan` or `design`, with `depends_on:` naming the changes it waits on, and starts no
  builder. The hold shows on the board and in `status` as a change waiting on those, not as a
  draft.
- `start` reads `depends_on:`: while it names a change that hasn't closed, it reports what the
  change waits on and its question puts the hold first; once the last one closes, `status` and the
  board name `/sdlc-factory:build NNN` for it.
- `start` proposes the dependencies itself: the paths a seed's draft or a change's intent and spec
  name, set against the open changes' diffs (the overlap reading `ready` already has), named in
  its output and the question so the person confirms them rather than finds them.
- Tests: a held seed opens with `depends_on:` and no builder run; `start` on a change whose
  dependency is open reports the wait and offers the hold first, and offers the build once it has
  closed; a seed whose draft names a file an open change edits gets that change proposed.
- **Moves O3:** a change that must wait is opened once and started once, with no hand
  bookkeeping between.
- **Moves O6:** the factory, not the supervisor's memory, decides what may build in parallel.
