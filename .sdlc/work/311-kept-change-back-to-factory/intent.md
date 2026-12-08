---
id: 311
slug: kept-change-back-to-factory
tier: 2
impact: minor
stage: shipped
created: 2026-12-07
opened: 2026-12-07T13:58Z
updated: 2026-12-08
shipped: 2026-12-08
idea: 2026-11-22-39
depends_on: [298, 299, 302, 303, 304, 305, 306, 307, 308]
serves: [O3]
origin: self
---

# 311 — A change the landing review kept goes back to the factory, not to ship by hand

## Problem

When a landing's review round keeps a CHANGE, the train ejects the change and `landing.py`'s
ejection reason, and the land skill's resume and report steps, tell the person to "ship it by
hand": `/sdlc:ship` from the change's worktree, a full manual review, for what is usually a small
fix the change's own builder could make. Since 289 the landing takes a fix for each change
(`yes, with a change`, `--fix <NNN>=R<n>`, `land-fix`), so the factory can already make the fix
and gate and review it again; nothing routes a kept change there.

## Outcome

- A change the landing review kept is pointed back to the factory: its ejection reason, and the
  land skill's resume and report steps, say to rerun `/sdlc-factory:land NNN` and answer
  `yes, with a change`, and offer the kept CHANGE lines from the landing round's `verified.md` as
  the fix's words, shown for the person to accept or edit.
- The fix then runs as any landing fix does (the builder's `land-fix`, the tip's gate, every
  reviewer at the run's depth), and the change's commit says a fix was made while landing.
- "Ship it by hand" stays only for what the factory can't land: a change `land-check` excludes, a
  second conflict on the same files, an unvouched record, or a fix already tried once for the same
  kept lines.
- Each path has a test, and the train's other ejections read as today.
- **Moves O3:** a kept landing change costs one fix round, not a hand ship.
