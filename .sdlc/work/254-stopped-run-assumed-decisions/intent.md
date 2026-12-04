---
id: 254
slug: stopped-run-assumed-decisions
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T07:53Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-30]
serves: [O6]
origin: host
---

# 254 — A stopped factory change shipped by hand shows its assumed decisions

## Problem

`/sdlc:ship` shows and confirms a factory change's assumed decisions only through its
`factory.md` branch, and `preflight` names that branch only when the change has a `decision.md`
(`SHIP_BRANCHES` in `scripts/sdlc.py`). `decision.md` is the approver's, so it exists only
when a run reached `approve`. A run that stops earlier has none: an evidence stop, a third red
gate, or a stop the person ships around. Yet its builder may already have assumed defaults in
`decisions.md`, unticked `- [ ]` lines. Ship then neither shows nor confirms them, and
`sdlc.py ship` doesn't refuse. The change lands on defaults the person never saw, and its commit
carries the lines still unticked, so the ledger reads as if nobody answered them.

A host hit this on 2026-12-04. A Tier 2 factory change whose builder had raised three `default`
decisions was stopped by `verdicts` at round 2, before `approve`, by the evidence check of bug
2026-12-04-29. It was then shipped with `/sdlc:ship`. Ship's question and preview said nothing
of the three.

## Outcome

- `preflight` names `factory.md` (or a part of it for the decisions) whenever `decisions.md`
  holds an open `- [ ]` line, with or without a `decision.md`.
- Ship shows each assumed default with its `- OPTION:` and `- WHY:` lines, and its question's
  yes confirms each as shown, or the person changes one, as the factory's landing question does.
  The change's commit carries each one ticked.
- `sdlc.py ship` refuses while a `decisions.md` line is still open, as it does for an undone note.
- Tests fail if a change with open `decisions.md` lines and no `decision.md` ships without them
  shown, or ships with one unticked.
- **Moves O6:** a factory change shipped by hand lands only on calls its person saw, so it
  escapes no more often than one built by hand.

## Constraints

- Ship's WAIT stays one question, worded by `preflight --question` (`ship_question()`), never
  by hand. Its preview shows what the yes confirms.
- A change built by hand, with no `decisions.md`, ships exactly as it does today.
- The landing's own handling of assumed decisions (`land-check`'s `assumed`) is unchanged; this
  covers only the ship by hand.
- `sdlc.py` reads the factory's files only through `factory_records.py`'s copies (AGENTS.md,
  *The factory*).

## Open questions

- ~~Should a blocking line still open (never answered) refuse ship outright, or be shown like a
  default for the person to decide in ship's question?~~ Resolved: it stops ship (spec R3, R7);
  the person answers it with `/sdlc-factory:decide` first.
- ~~251 (autopilot's ship re-review) also edits `skills/ship/SKILL.md`. Should this wait on it,
  or go first?~~ Resolved: no `depends_on:`; whichever lands second takes the text conflict.
- ~~Should ship also show the stopped run's last verdicts when there is no `decision.md`, or only
  the decisions?~~ Resolved: only the decisions; ship's own passes already review such a change.
