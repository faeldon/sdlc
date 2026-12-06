---
id: 273
slug: direction-reaches-running-build
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T11:00Z
updated: 2026-12-07
shipped: 2026-12-07
idea: 2026-12-04-13
depends_on:
serves: [O6]
origin: host
---

# 273 — A person's direction reaches a running build, and an answered decision is never raised again

## Problem

"A person's words can't reach a build once it runs: a direction given after a restart's yes
('keep the screen in this change, build it in mock mode') waited in decisions.md until the next
step, because `restart --words` only works before the restart, and the builder meanwhile split the
spec on the approver's suggestion. An approval given mid-review had no step to reach the builder.
And a builder resumed once per decision raised the same canvas question twice after it was
answered." Both were seen in a host. The person's only ways in are a blocking decision the builder
chose to raise, or a restart that throws the build away.

## Outcome

- A person's direction given while a run is under way reaches the builder at its next step
  (build, rework, fix, mend), without a restart.
- A decision the ledger already answers is answered from the ledger, never raised to the person
  again.
- The direction is recorded as the person's words, in the change's folder, and the round that
  read it says so.
- Tests: a direction written mid-run is in the next step's prompt; a builder's `- DECISION:` line
  matching an answered one is not filed as open.
- **Moves O6:** the person steers a build without stopping it, and answers each call once.

## Constraints

- Words never go on a command line (the factory's rule for a person's words).
- No agent writes the person's answers or directions; only the supervisor, from what they said.
- `verdicts` decides from the rounds alone.
- Changes what a running build reads beyond its approved spec, so the spec must say how a
  direction that departs from the spec is treated (a `revise`, an `upgrade`, or a decision).

## Open questions

- ~~One direction file read every step, or `R<n> (person, direction)` lines in `decisions.md`?~~
  Resolved: `R` lines in `decisions.md` (spec R1).
- ~~How is "the same decision" told: by id, by its question's text, or by the builder citing the
  answered line?~~ Resolved: by text, first line, or the same role, kind, options and why in any
  round (spec R5); a rewording with new options still reaches the person.
- ~~Does a direction the reviewers must know reach them too?~~ Resolved: yes, reviewers, the
  arbiter and the approver (spec R8).
