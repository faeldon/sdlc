---
id: 246
slug: own-files-and-readable-escalations
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T03:34Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on: [243]
fixes: [2026-12-04-18, 2026-12-04-19]
reworks: [014, 145]
serves: [O2, O6]
origin: host
---

# 246 — Ship stages only the change's own files, and an escalation always shows its reasons

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

- **Stray files are committed (2026-12-04-18).** Worktrees collect untracked files (a lock file a
  tool wrote was one), and `sdlc.py ship` stages everything the checkout has uncommitted
  (`_stage_change()`, `scripts/sdlc.py:4625`, untracked files included); the factory's landing runs
  the same ship. So a stray file would be committed, and pushed, with the change.
- **An escalation shows nothing to decide (2026-12-04-19).** An approver wrote its `- ESCALATED:
  look:` line inside backticks. `REASON_RE` (`^\s*- ESCALATED:…`, `factory.py:432`) never matches a
  line that starts with a backtick, so `decisions` never filed it, and `/sdlc-factory:decide` found
  nothing open on a change whose `decision.md` said ESCALATE.

## Outcome

- Ship, and the landing through it, stage only the paths in the change's diff and the files its own
  steps wrote; an untracked file nothing in the change wrote is left unstaged and named, and the
  person can still add one deliberately.
- A look line inside backticks is read as one, or a `decision.md` that says ESCALATE with no reason
  the ledger can read is refused, never filed as nothing to decide.
- A test reproduces each case and fails today.
- **Moves O2:** no stray file reaches a change's commit.
- **Moves O6:** an escalated change always shows the person what to decide.

## Affected

- `scripts/sdlc.py`: `_stage_change()` and ship's staging.
- `plugins/factory/scripts/factory.py`: `REASON_RE`, `escalation_reasons()`, and `land` through
  ship.
- Possibly `plugins/factory/agents/approver.md`, if the fix is a rule on how reasons are written.
- Read by every ship and factory landing, and every `/sdlc-factory:decide`, in every host.

## Constraints

- Nothing the change itself wrote (its folder, its code, its `entries.md`) is ever left out of its
  commit.
- Staging never uses `git add -A`; paths are named after `--`.
- Close's and resolve's staging stay as 243 leaves them.

## Open questions

- ~~How does ship tell "nothing in the change wrote this", and does it refuse, or leave it out?~~
  Resolved: the change's own files are its folder, the `STATE_FILES` and, for the factory, the
  newest build snapshot; a ship by hand refuses an untracked path neither `--add` nor `--leave`
  names (spec R1–R6), and the factory's landing leaves it out and names it in `left` (R7–R8).
- ~~For -19: read backticked lines, refuse an ESCALATE whose reasons won't parse, or both?~~
  Resolved: both (R9–R12).
- ~~Wait for 243 to land first, or build alongside?~~ Resolved: 243 has landed and is in this
  branch.
