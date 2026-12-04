---
id: 253
slug: autopilot-intent-lines
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T07:51Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-31]
serves: [O6]
origin: self
---

# 253 — Autopilot's intents carry serves:, origin: and their number

## Problem

Every change autopilot opens lands under **Needs you** from the moment it opens, while it is still
building. `opened_intent()` (`plugins/factory/scripts/autopilot.py`) stamps only `idea:`,
`depends_on:`, `closes:` and `opened_by:` onto the intent-writer's draft, and the intent-writer
(`plugins/factory/agents/intent-writer.md`) isn't asked for `serves:`. This repo has a product
doc, so `serves_errors()` (`scripts/sdlc.py`) flags each one "serves: missing", and `needs_of()`
turns that problem into `needs you: fix: …` on the board and in `status`. Run 20261204T074031Z
opened 250, 251 and 252, and all three showed as needing the person while `autopilot --summary`
reported them `building`. That buries a real hold in false alarms, and each change needs
`serves:` added by hand before it can land.

Two more lines are lost on the way. A seed's `Origin: host` isn't carried into the intent's
`origin:`, so a host-found change reads as unknown to the retrospective. And the title keeps the
template's `# NNN —` (252's reads `# NNN — land-fix amends only the builder's own new files`),
because `open_seed()` calls `sdlc.py new` without `--title` and then takes the draft's heading
as it is.

## Outcome

- An intent autopilot opens carries `serves:` and `origin:`, and `vet --strict` passes on it as
  soon as it is filed. A fresh autopilot change shows under Building, not Needs you.
- `origin: host` when any seed it takes has `Origin: host`, else `origin: self`.
- Its title heading reads `# <number> — <title>`, never `NNN`.
- Tests in `tests/test_autopilot.py` fail if `opened_intent()` drops any of the three.
- **Moves O6:** autopilot's changes stop the person only for real holds, so Needs you lists only
  what needs them.

## Approach

- `opened_intent()` takes the change's number, the seed's origin and a `serves` value, and stamps
  `serves:` and `origin:` by line, as it does `idea:`. It rewrites the body's first `# NNN —`
  heading with the number.
- `serves:` comes from the run's goal when it has outcomes (`goal["serves"]`, from a milestone).
  Otherwise it is the intent-writer's own `serves:` line, which its brief now asks for from the
  product doc's open outcomes, or `none`. The script keeps only ids the product doc holds open
  and falls back to `none`, so a bad pick never fails `vet`.
- `origin:` is read from the seed's register entry (`Origin: host`), never chosen by the writer.
- Don't edit 250, 251 or 252 here: their lines are added by hand when they land.

## Constraints

- `serves:` recorded on an autopilot intent is autopilot's call, not the person's. `opened_by:
  autopilot` already marks it. The retrospective must keep reading it as autopilot's (216's rule
  that its calls are never folded into the person's).
- `opened_intent()` keeps editing frontmatter by line, never through YAML (`id: 0NN` stays as
  written).
- Autopilot holds this change when a run builds it, since it touches the code the run runs (248).

## Open questions

- Should a writer-chosen `serves:` count in the retrospective's outcome scoring at all, or only
  a goal-derived one?
- Should `status` treat a missing `serves:` on an autopilot intent as a problem at all, or only
  at landing?
