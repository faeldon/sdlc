---
id: 615
slug: land-skill-loop-steps-aside
tier: 1
impact: none
stage: shipped
created: 2026-12-26
opened: 2026-12-26T13:35Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-26-26
depends_on: [589, 591, 593, 596, 597, 598, 602, 608, 613]
serves: [O7]
origin: self
---

# 615 — The land skill keeps what its loop does in a side file

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`plugins/factory/skills/land/SKILL.md` is 32,999 bytes against the 33,000 its budget allows
(`FACTORY_BUDGETS` in `tests/test_skills.py`), so the next line any change adds to it fails the
gate. Left undone by 581-landing-yes-covers-patch-rounds, which proposed moving the `commit`
bullet's disposition list (about 2,150 bytes) to a side file.

That would buy room for one or two more changes. The larger part is Step 3's **What the loop
does**, about 7,700 bytes, nearly a quarter of the skill: a description, step by step, of what
`train --run` does by itself (`commit`, `stack`, `resolve`, `gate`, `build`, `eject`, `review`,
`accept`, `checks`, `close`). The session never takes those steps: after the yes it starts the loop
and reads its exit JSON. It needs them only when a step is named in a stop it reports, or the
person asks what a step does. Every landing still pays for reading them.

## Outcome

- Step 3's **What the loop does** moves, as written, to a side file beside the skill, and
  `SKILL.md` names it with the condition that reads it: when the loop's exit JSON or the train's
  reading names a step to report, or the person asks what one does.
- Nothing the session acts on moves: the commands it runs (`accept`, `cases`, `train --begin`,
  `train --run`), how it starts and reports the loop, and the rules that bind a run stay in
  `SKILL.md`.
- The skill drops by at least 7,000 bytes, and `FACTORY_BUDGETS`' figure for it stays as it is.
- `./check.sh` passes, the skills' side-file tests included.

- **Moves O7:** what a landing session reads before it acts shrinks by about a quarter.

## Adds or removes

It moves text and removes none of what it says. Nothing underneath could be removed instead:
`train --run` takes these steps itself, so what they do has to be said somewhere a session can find
it when a stop names one.

## Affected

- **Area:** the factory's land skill.
- **Files & components:** `plugins/factory/skills/land/SKILL.md`, a new side file beside it, and
  any test that pins a phrase of that section to `SKILL.md`.
- **Downstream:** every factory landing session.
- **Contracts:** a skill's side files hold no frontmatter, no WAIT, no commit and no `sdlc.py
  ship`, and `SKILL.md` names each one; the land skill's one WAIT stays in `SKILL.md`.

## Constraints

- 596 and 604 (the marshal) both edit the land skill. Keep the move to that section, so the
  landing train can absorb it.
- The side file reads as a reference, not as steps to take: no command in it is the session's to
  run.

## Open questions

None.

## Approach

Move the **What the loop does** paragraph and its bullets, from `commit` to `close`, to
`plugins/factory/skills/land/steps.md` (or a name that fits the skill's other side files), with a
one-line title note on what it is. In `SKILL.md`, in its place, one sentence: the loop takes each
step itself; `steps.md` says what each does, read when a stop or the person names one. Add it to
the skill's side-file paragraph. Move any test pinning a phrase from that section to read the side
file.
