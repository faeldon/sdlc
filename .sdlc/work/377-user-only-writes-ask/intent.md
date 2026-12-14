---
id: 377
slug: user-only-writes-ask
tier: 2
impact: minor
stage: shipped
created: 2026-12-14
opened: 2026-12-14T12:39Z
updated: 2026-12-15
shipped: 2026-12-15
idea: 2026-12-12-9
depends_on: [375]
serves: [O6]
origin: self
closes: [236]
fixes: [2026-12-12-9]
---

# 377 — Keep a user-only skill's write steps the person's, even when a model reads its SKILL.md

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`disable-model-invocation: true` stops only the Skill tool. A model can read a user-only skill's
`SKILL.md` and run its `sdlc.py` writes itself (`new`, `sync`, `ship`, `close`, `drop`,
`upgrade`), and a session in `auto` mode runs them unprompted. A change opened that way skips the
skill's later steps (its `serves:`, `origin:` and issue fields) and its WAIT, so only the person
should start one (2026-12-12-9, med, issue #236).

Today nothing stands in the way but the model's restraint. `/sdlc:setup` writes only `allow` rules,
one per read-only command (`ALLOW_RULES`, from `READ_ONLY`, `scripts/sdlc.py` ~10912), so a write
command gets whatever the session's mode decides: in `auto`, the classifier, which has no way to
know the command belongs to a skill only the person starts. `guide/process.md` says nothing about a
user-only skill's steps being run by hand, and neither does any skill.

## Outcome

- A write command a user-only skill runs, run by a model outside that skill, is either refused by
  the script or put to the person before it runs, so it never runs unasked, even in `auto` mode.
- Run from its own skill, after the person typed it, the same command runs as today: the skills'
  WAITs stay the only question, with no second prompt on top of them.
- `guide/process.md` (and what `/sdlc:setup` writes or tells a host) says plainly that a user-only
  skill's steps are never run by hand, and how the plugin keeps that so.
- Tests pin both sides: the command refused or asked outside its skill, and run as before inside it.
- **Moves O6:** a session stops its person for every write a user-only skill owns, whatever the
  session's mode, not only when the model chooses to respect the skill's flag.

## Affected

- **Area:** permissions; the user-only skills and the `sdlc.py` commands they run that write.
- **Files & components:** `scripts/sdlc.py` (the write commands, `READ_ONLY`, `ALLOW_RULES`),
  `skills/setup/SKILL.md` (what it writes into a host's settings), `guide/process.md`, possibly
  `skills/*/SKILL.md` for each user-only skill that runs a write command, `tests/`.
- **Downstream:** every host the plugin is set up in; the factory, whose `factory.py` runs `sdlc.py`'s
  `new`, `ship`, `close` and others itself (through `sdlc_path()`), and must keep working
  unattended under a yes the person already gave.
- **Contracts:** "Narrow `allowed-tools`" (a skill's rules grant, never restrict); "Only the named
  steps push"; the factory's landing and autopilot running `sdlc.py` as subprocesses; setup's
  `drift()` and `readiness` if setup writes something new.

## Constraints

- Nothing the person already approved may start asking again: a skill's own run, and the factory's
  subprocesses after its yes, run as today.
- No secret a model could read and replay counts as proof the person started the skill (a marker in
  a file or an env var the model can see is no barrier on its own).
- A host's own permission rules are the host's: setup may propose rules behind its own WAIT, never
  overwrite them.

## Open questions

- ~~Which mechanism: `ask` rules setup writes for each write command, a marker the skill passes that
  the script checks, the guide's word alone, or a combination? What can a model in `auto` mode not
  get around?~~ Resolved: a plugin `PreToolUse` hook, `scripts/guard.py`, denies a guarded step
  unless the newest skill the person typed grants it (spec R1–R9); the guide's word joins it (R13).
- ~~How do the factory's own subprocess calls to `sdlc.py` stay unprompted under the yes the person
  gave, without opening the same door to a model running them by hand?~~ Resolved: they are
  subprocesses no hook sees, and no factory skill or agent runs `sdlc.py` by hand (R12).
- ~~Which commands count as a user-only skill's writes: every command outside `READ_ONLY`, or only
  those a `disable-model-invocation` skill runs?~~ Resolved: those a skill's rules grant, less
  `READ_ONLY`, derived from the skills (R2).
