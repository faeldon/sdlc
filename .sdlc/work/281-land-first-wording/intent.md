---
id: 281
slug: land-first-wording
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T13:04Z
updated: 2026-12-05
shipped: 2026-12-05
idea: [2026-12-04-51, 2026-12-04-52]
depends_on:
serves: [O6]
origin: self
---

# 281 — Every place that hands off a factory change says land first

## Problem

258 made build's report and overview name `/sdlc-factory:land` before `/sdlc:ship`, but its
Approach confined it to four paragraphs. "Other places still say a factory change is 'ready to
ship' with ship as the hand-off: the build skill's own `description` (line 3: 'ready for the
person to ship', 'Not for committing or shipping (/sdlc:ship, which the person runs)'),
`plugins/factory/README.md` line 752 (its 'changes ready to ship', which names `ready`'s own help
text in `factory.py`), `plugins/factory/skills/decide/SKILL.md` (line 45) and the root
`README.md` (line 171)." (2026-12-04-51, -52) A supervisor or person reading any of them is still
steered to ship by hand.

## Outcome

- The build skill's description, the factory README (line 752 and any like it), `decide`'s
  SKILL.md, the root README and `factory.py`'s `ready` help text name `/sdlc-factory:land` as the
  hand-off for a factory change, and `/sdlc:ship` only for what land refuses.
- A test in `tests/test_skills.py` fails if any of them says a factory change is "ready to ship"
  with ship as its next step.
- **Moves O6:** a factory change is always pointed at the landing that takes it.

## Approach

- Reword each place; keep each skill's description over 80 characters and saying when not to use
  it.
- One test that scans those files for the old hand-off wording.

## Constraints

- The skills' frontmatter rules (`tests/test_skills.py`) hold.
- `ready`'s command name and output are unchanged; only its help text.

## Open questions

- None.
