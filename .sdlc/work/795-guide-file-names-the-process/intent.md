---
id: 795
slug: guide-file-names-the-process
tier: 2
impact: minor
stage: shipped
created: 2026-12-31
opened: 2026-12-31T04:40Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-55
depends_on:
serves: [O1]
origin: self
closes:
---

# 795 — Setup's guide file says changes go through the process

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Setup writes `AGENTS.md` in a repo with neither guide file, and proposes additions to the one a repo
already has. Nothing it writes or proposes there says the repo makes its changes through sdlc.

- `skills/setup/drafts.md` asks for the commands, the architecture and an Invariants section, and no
  more.
- The `context` item of `sdlc.py readiness` checks only that a guide file exists, so a repo whose
  guide never mentions the process still reads as `complete`. `drift` reports nothing either.
- What is left to tell a session is the skills' descriptions, which other coding agents don't read.

So a session given a plain request ("build this on a separate branch") can build and merge a Tier 2
change with no intent, no spec and none of ship's review, sensitive paths included. The gate and CI
pass, and nothing says a step was skipped.

## Outcome

- In a repo with no guide file, the `AGENTS.md` setup drafts holds a short passage: a change to the
  code, config or tooling starts with `/sdlc:intent`, Tier 0 is exempt, and the process doc, named by
  its path, has the tiers.
- In a repo that has a guide file, setup proposes the same passage as a diff the person can accept,
  reword or leave out. It is proposed once, in the file that holds the guide, never also in a
  `CLAUDE.md` that only imports it.
- `sdlc.py readiness` says when no guide file has the passage, so a repo set up before this gets the
  proposal on its next `/sdlc:setup`, and `/sdlc:status` points to setup for it once, as it does for
  the landing question.
- A guide that only names the process doc's path doesn't count as having the passage. One that says it
  in the repo's own words, naming `/sdlc:intent`, does.
- A person who leaves the passage out isn't asked again, on any later run or update.
- `/sdlc:uninstall` lists the passage's lines among those that name the plugin, as it does today for
  any line naming `/sdlc:`.
- **Moves O1:** the first plain request after setup becomes a change, instead of going round the
  process unseen.

## Adds or removes

It adds a passage to what setup drafts, a check to `readiness`, and a record of a no. The passage is a
prescription, so it needs a reason: the facts a session has today, the skills' descriptions, weren't
enough to stop a Tier 2 change skipping its steps, and another agent never sees them. A hook would add
the plugin's words to every session. A passage in the repo's own file is the host's to reword, is read
by other agents too, and is still there after a context summary. Nothing underneath can be removed to
do the same job.

## Affected

- **Area:** setup, and `readiness` with the nudge `status` prints
- **Files & components:** `skills/setup/drafts.md`, `scripts/sdlc.py` (`cmd_readiness()`,
  `setup_nudge()`), `docs/REFERENCE.md`, `docs/FEATURES.md`, their tests, the `setup` case's fixture,
  and this repo's own `AGENTS.md` if the check reads it
- **Downstream:** every host: a first setup drafts the passage, and one already set up is offered it
  once
- **Contracts:** setup's WAIT; an existing guide file is never rewritten, only proposed additions;
  `readiness`'s `complete` errs towards false, and `complete` and the nudge share one rule; the plugin
  has one hook; the `setup` case's fixture stays complete; setup's `SKILL.md` stays within its budget

## Constraints

- Setup never writes or changes a guide file without the yes that showed the edit.
- The passage names the process doc by the path the repo's config gives, never a fixed one.
- No hook is added, and the one there is prints nothing new about this in every session.
- The check reads files alone, with no git and no network, since the session-start hook shares it.
- An existing passage is the host's words: setup never proposes to reword it, and no update treats a
  reworded one as missing.
- Nothing stops or refuses a session's work: this tells, it doesn't gate.

## Open questions

- ~~Where is a no kept, so an update asks once?~~ Resolved: in `.sdlc/config.toml`, as `[docs] guide_passage = false` (R5).
- ~~What exactly counts as having the passage?~~ Resolved: a line naming `/sdlc:intent` in the policy doc,
  `CLAUDE.md`, `.claude/CLAUDE.md` or `AGENTS.md`, or in a file one of them only imports (R2).
- ~~When someone asks for work without naming the process, does the passage say to offer
  `/sdlc:intent` first and go without it only when they say so?~~ Resolved: yes, in its last sentence (R4).
- ~~With the factory enabled, does the passage name `/sdlc-factory:build` too?~~ Resolved: no, `/sdlc:intent` alone (R4).
- ~~Does this repo's own `AGENTS.md` get the passage?~~ Resolved: yes, as setup renders it (R14).
