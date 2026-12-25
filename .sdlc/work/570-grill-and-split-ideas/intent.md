---
id: 570
slug: grill-and-split-ideas
tier: 2
impact: minor
stage: shipped
created: 2026-12-25
opened: 2026-12-25T09:41Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-23-13
depends_on:
serves: [O3]
origin: self
---

# 570 — Grill an unclear idea before filing it, and split one into several seeds

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`/sdlc:idea` files an idea as it is told. When the idea is thin, ambiguous or complex and nobody
discussed it, the entry and its design notes (2026-12-23-12) carry only what the person said. The
spec-writer then guesses what the idea leaves open, and the factory's run stops on a `decide` for
something that could have been settled in a minute at filing.

There is also no way to file several seeds at once. A discussion that ends in several seeds is filed
one `/sdlc:idea` run at a time, each with its own question, and the `After:` ids are typed by hand.
The mechanism for one yes filing several already exists: `next-entry --count <n>` hands out several
ids, and `inbox-commit --notes` takes several. `/sdlc:bug` uses both to file the bugs picked from a
report behind one yes. `/sdlc:idea` uses neither.

## Outcome

- When an idea looks ambiguous or complex and wasn't discussed, `/sdlc:idea` offers to grill it
  before filing. It is offered, never forced. It runs in plain text rounds, not dialogs. Each round
  puts the decisions that can be settled now, each with a recommended answer that a bare yes
  accepts. Facts the code can answer are looked up by read-only agents, not asked. It stops when
  nothing is open or the person says to file now, and its answers go into the seed's design notes as
  the person's.
- When a grilled or discussed idea is better as several seeds, `/sdlc:idea` recommends the split and
  says why. One yes files them all in one `File <id>, <id>` commit, each with its `After:` line and
  its own notes, by the same path `/sdlc:bug` takes for several bugs.
- An idea that is clear, or was already discussed, is filed exactly as today, with no extra round.
- **Moves O3:** decisions settled at filing are no longer `decide` stops in the factory's run.

## Adds or removes

This adds prose to a skill, and the design rule asks why a fact, a tool or a built-in wouldn't do.
The grilling is a conversation with the person. Nothing in the script can hold it, and no Claude
Code built-in runs it. The split needs no new mechanism: `next-entry --count` and `inbox-commit`
already file several entries with their notes. So this is skill prose alone.

To keep `SKILL.md`'s weight down (O5, O7), the grilling goes in a side file that is read only when it
is offered and taken. The split is a few lines beside Step 3's draft, modelled on `/sdlc:bug`'s.

## Affected

- **Area:** the `/sdlc:idea` skill
- **Files & components:** `skills/idea/SKILL.md` (Step 3's draft, Step 4's WAIT for several entries,
  Step 5's `next-entry --count` and `inbox-commit --notes`), a new side file `skills/idea/grill.md`,
  `tests/test_skills.py` (side-file and WAIT invariants), `evals/` cases for idea, and
  `docs/FEATURES.md` / `docs/PROCESS.md` where they map the skill
- **Downstream:** the person filing ideas, and the spec-writer and `/sdlc:intent`, which read the
  notes
- **Contracts:** a skill's WAIT, since what `/sdlc:idea`'s yes approves widens to several entries,
  so this is Tier 2. Also the skills invariants: one WAIT heading in `SKILL.md`, none in a side file,
  and a side file named in `SKILL.md`. The register is committed only by `inbox-commit`. Notes are
  never committed (`FILED_NOTES`).

## Constraints

- The grilling never writes anything before the WAIT. Its answers are only shown, then written as
  notes after the yes, like any other notes.
- Agents that look facts up are read-only (`Explore`, or the core agents' `Read`, `Grep` and `Glob`).
- One question approves the whole split, and it shows every entry and its notes, each in full or cut
  as the preview rules say.
- A no files nothing, and no id is spent beyond what `next-entry` already hands out.

## Open questions

- ~~What makes an idea "ambiguous or complex" enough to offer the grilling?~~ Resolved: the
  model's judgement against three named signs (no checkable outcome, several separable things, a
  decision the entry leaves open), and only for an idea not already discussed (spec R2).
- ~~How many rounds, at most?~~ Resolved: three, then an offer to file what is settled, the rest
  kept open in the notes (spec R3).
- ~~Should the entry name the grilling's method by its source?~~ Resolved: `grill.md` describes it
  in the plugin's own words, and `NOTICE` credits the idea with no text used (spec R14).
- ~~Does a split's `After:` chain follow landing order, and does the question say so?~~ Resolved: an
  `After:` line only where one seed truly waits on another, shown in the preview, not the question
  (spec R8).
