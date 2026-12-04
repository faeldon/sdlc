---
id: 238
slug: retire-flag
tier: 1
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-03T23:27Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
serves: none
origin: self
---

# 238 — A --retire flag on /sdlc:idea and /sdlc:bug

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Retiring a register entry is a bare id, `/sdlc:idea 2026-12-01-1` or `/sdlc:bug <id>`, which the
skill reads as "this entry" and then asks whether to edit (or retag) or retire. The only place that
says so is each skill's argument hint (`an entry's id to edit or retire`), and the command name
reads as "file an idea" or "file a bug", so someone who wants an entry gone has no visible way to
say so: they have to know a bare id means "this entry", then answer a question about what to do
with it.

A verb word can't fix it. Each skill reads any argument that isn't an id, a path or `--themes` as
a new entry's text, so `/sdlc:idea retire 2026-12-01-1` files an idea called "retire…". The idea
skill already uses a flag for a second mode, `--themes`, because no idea starts with `--`.

## Outcome

- `/sdlc:idea --retire <id> <reason> [why]` and `/sdlc:bug --retire <id> <reason> [why]` go
  straight to the retire path, with no edit-or-retire question. Each takes only its own kind's
  reasons: an idea's `duplicate`, `superseded` or `declined`; a nit's `duplicate`, `stale` or
  `wontfix`; a bug's `duplicate`, `not-a-bug`, `wontfix` or `cant-reproduce`.
- Each skill's argument hint and description name `--retire`, worded the same way in both.
- A bare id still edits (or retags, for a bug), and free text still files a new entry.
- The approval question (`Remove <id> from … as <reason> and commit it as "Retire <id>"?`) and the
  `Retire <id>` commit are unchanged, and the existing refusals still hold: an entry an open change
  builds or takes in, and a bug given to `/sdlc:idea`.

## Affected

- `skills/idea/SKILL.md` and `skills/bug/SKILL.md`: the argument reading, Step 2, the hint and the
  description.
- `tests/test_skills.py`, which pins descriptions and argument hints.
- The `idea` and `bug` skills' cases under `evals/`, if a fixture says how to retire.
- `docs/REFERENCE.md` or `README.md`, where they show how to retire an entry.
- Read by anyone in a host who runs these two skills. `sdlc.py` doesn't change.

## Constraints

- Each skill still has exactly one WAIT, and it still approves the same thing.
- No new `Bash` rule: the retire path still runs `inbox-commit <id> --reason`.
- Each kind's reasons and owning skill stay as they are: a bug is retired only by `/sdlc:bug`.
- `/sdlc:idea --themes` keeps its meaning.

## Approach

Add `--retire` to the "what the argument is" order in both skills, read before the bare-id check,
its id and reason checked against the entry's kind. A missing reason is asked for, from that kind's
list. A wrong kind (a bug given to `/sdlc:idea --retire`) names the skill that owns it. Update the
hints and descriptions, and add test or case coverage that a `--retire` argument reaches the
retirement question.

## Open questions

- Should a bare id keep offering "retire" as well as edit, or only edit, now that `--retire` exists?
- Should `/sdlc:bug` get `--retag` too, so every action besides filing has a flag?
