---
id: 303
slug: held-build-continues
tier: 2
impact: minor
stage: shipped
created: 2026-12-07
opened: 2026-12-07T13:04Z
updated: 2026-12-08
shipped: 2026-12-08
idea: 2026-12-07-31
depends_on: [301]
serves: [O3]
origin: self
---

# 303 — A held build starts on its own once what it waits on lands

## Problem

Since 291, a change can be opened and held until what it waits on lands (`factory.py hold`,
`runs/held.md`, `HOLDS`, `held_question()`). But the hold's answer approves only opening and
holding: the question says "the hold … starts no agent", so once the last change it waits on
closes, the held change sits until the person runs `/sdlc-factory:build NNN` and answers a second
run question, which names the same run they already weighed and which nobody refuses. On
2026-12-07 four changes (298, 299, 300, 302) were held this way, each needing that second stop,
and the supervisor only names the command after a landing. A person who answers the hold means
"build this, once that lands"; the second stop costs their attention and buys nothing.

## Outcome

- The hold's answer approves the run itself. Its question names the run it approves (the gate,
  each depth's reviewers and rounds, every role's model, `max_runs`, the mode), as the plain `yes`
  does, worded as building once the named changes land; `runs/held.md` records what that answer
  approved, so it can be compared later.
- When the last change a hold waits on closes, the held build starts without a new question: a
  landing that closes such a change reports each hold it released, and the supervisor (or the
  landing itself) starts each one under its recorded yes: `fresh` onto the new base, then the
  builder, or for a held Tier 2 with no spec, the spec-writer, whose draft is still shown and
  asked before anything builds on it.
- A released hold still stops for the person, naming why, when `fresh` can't bring the change up
  to date, when the base branch's factory config or gate changed since the yes so the run approved
  is not the run that would start, or when a change it waited on was dropped rather than landed.
- A plain hold that asks again stays available as a typed answer, for a person who wants to
  decide later; a hold made before this change is read as that plain kind.
- Autopilot is unchanged, and so is the landing train.
- **Moves O3:** a change the person approved to build later builds without a second stop.
