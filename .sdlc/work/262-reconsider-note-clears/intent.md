---
id: 262
slug: reconsider-note-clears
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:38Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-39]
serves: [O6]
origin: self
---

# 262 — An answered reconsider note clears an escalated change from Needs you

## Problem

`needs_of()` (`scripts/sdlc.py`, ~line 5562) adds `reconsider the approach` for any change whose
`decision.md` has a `## Reconsider the approach` section, and nothing but a landing or a rebuild
clears it. `/sdlc-factory:decide` asks only the ledger's open lines; the reconsider note isn't
one, so once every line is answered `decide` reports `next: ship`, while `status` and the board
still show the change under Needs you with `needs you: reconsider the approach`. On 2026-12-04,
258-build-report-names-land sat there after its one look (D1) was answered `seen`, though its
approver's own note said the approach was sound and only its scope had been too narrow. The
approver's other escalation reasons don't have this gap: each `look` is filed in the ledger and
cleared by the person's answer.

## Outcome

- An approver's `## Reconsider the approach` section is filed in the ledger as a `look` line, as
  the approver's other reasons are, so `/sdlc-factory:decide` asks it with `seen` / `checked
  something`.
- `needs_of()` shows `reconsider the approach` only while that look is open; once answered, the
  change leaves Needs you, and `status`, the board and `decide`'s `next` agree.
- A rebuild (`restart`) still archives the decision as today, and a landing's question still
  shows an ESCALATE as a signal.
- Tests fail if an answered reconsider look still shows under Needs you, or if an unanswered one
  doesn't.
- **Moves O6:** Needs you lists only what still needs the person.

## Approach

- In `factory.py`'s `decisions`, file a decision's `## Reconsider the approach` section as one
  `look` line (its text the section's first sentence), the way `escalation_reasons()` files the
  approver's other looks.
- In `needs_of()`, read `reconsider` as satisfied when that look line is ticked; core reads it
  only through `factory_records.py`'s pinned copies.
- `plugins/factory/skills/decide/SKILL.md` needs no new step: a look is already asked one at a
  time. Its prose may name the reconsider look beside the others.
- Tests in `tests/test_factory_decisions.py` and the `needs_of()` tests.
- Nits taken in: 2026-11-22-23, 2026-11-21-38, 2026-11-20-58

## Constraints

- `decide` answers nothing itself and its WAIT is unchanged: the reconsider note is one more
  look, recorded `seen` or in the person's words.
- `sdlc.py` reads factory records only through `factory_records.py` (AGENTS.md, *The factory*).
- An ESCALATE stays a landing signal; acknowledging the note never approves the change.

## Open questions

- Should a change that is restarted with the person's words also count its reconsider note as
  answered, or is the archive enough?
