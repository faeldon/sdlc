---
id: 304
slug: docs-followups
tier: 1
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T13:26Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-07-26, 2026-12-07-27, 2026-12-05-11]
depends_on:
serves: [O5]
origin: self
---

# 304 — Rewrap the remaining long lines, complete CONTRIBUTING's own-script list, and name the landing in the agents' prompts

## Problem

Three doc gaps are left over from 295 and 281:

- `docs/REFERENCE.md`, `plugins/factory/README.md` and `plugins/factory/skills/build/SKILL.md`
  still hold prose lines past 100 columns that no nit named (2026-12-07-26).
- `docs/CONTRIBUTING.md` lists `ship`, `drop`, `base`, `sync`, `preflight` and `findings` as the
  commands that hand themselves to the change's own script, but `OWN_SCRIPT_CMDS` in
  `scripts/sdlc.py` also holds `resolve`, `run-cases` and `gate` (2026-12-07-27).
- The factory's agent prompts (`plugins/factory/agents/builder.md`, `approver.md`, `arbiter.md` and
  the reviewers) say a person reads their work "at `/sdlc:ship`", where for most factory changes it
  is `/sdlc-factory:land`'s question (2026-12-05-11).

## Outcome

- No prose line in those three files runs past 100 columns, outside code fences, tables and
  frontmatter, with no word changed by the rewrap.
- CONTRIBUTING's list names every command `OWN_SCRIPT_CMDS` holds, and a test fails when the two
  disagree.
- Each agent prompt names the landing's question (`/sdlc-factory:land`) as where a person reads its
  work, with `/sdlc:ship` only where a change is shipped by hand; the prompt tests that pin their
  wording are updated to match.
- Nothing a skill or the script does changes.

## Approach

- Rewrap with no wording change; check each file with the same 100-column rule 295's acceptance
  check used.
- Add the three commands to CONTRIBUTING's sentence, and a test reading `OWN_SCRIPT_CMDS` against
  it.
- In each agent prompt, reword the "at `/sdlc:ship`" phrase; run the prompt tests and update any
  recorded prompt copy that changes (as 273 did for `tests/prompts/`).
- **Moves O5:** the docs and prompts a session reads say what the factory actually does.
