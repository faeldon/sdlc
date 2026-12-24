---
id: 545
slug: seed-notes-at-filing
tier: 2
impact: minor
stage: shipped
created: 2026-12-23
opened: 2026-12-23T12:51Z
updated: 2026-12-24
shipped: 2026-12-24
idea: 2026-12-23-12
depends_on:
serves: [O2]
origin: self
---

# 545 — Seed notes written when an idea or bug is filed

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A seed's design notes are written only on the factory's seed path, when `/sdlc-factory:build <id>`
drafts the intent (`plugins/factory/skills/build/seed.md`, *The design notes*), and then moved by
`open-seed` into the change's worktree as `.sdlc/reports/notes.md` (`CHANGE_NOTES`), where the
spec-writer reads them. But the person discusses an idea with the supervisor before filing it,
not before building it: "I thought the notes are created when I call the idea skill, and that
should where it belongs, because usually I file the idea after the actual conversation." By build
time the session that held the discussion may have been summarised or may be another one, so the
reasoning, the options turned down and the person's words are gone. On 2026-12-23 a discussion
that ended in several seeds had its reasoning saved in a project memory, only so a later build
could still write notes from it.

`/sdlc:idea` and `/sdlc:bug` file only the register entry (`skills/idea/SKILL.md`,
`skills/bug/SKILL.md`: "It writes one file, the inbox"), so the entry is pushed to carry what the
discussion decided, and grows long. And `/sdlc:intent <id>`, the hand path, reads no notes at all.

## Outcome

- `/sdlc:idea` and `/sdlc:bug`, on each new entry, ask whether there is more than the entry says.
  When the session discussed the seed, they draft notes summarising what was decided and why,
  what was turned down and why, and the person's words where they matter. When nothing was
  discussed but the idea is clear and not trivial, they draft the supervisor's reading, labelled as
  that. An obvious seed gets none. The notes are shown in the filing question, so its yes approves
  them with the entry, and written after the yes to `.sdlc/reports/notes/<id>.md` in the main
  checkout, ignored and never committed.
- The entry stays short: a title, two to four lines of what and why, a bug's way to see it, and
  its key lines.
- `/sdlc-factory:build <id>` starts its seed draft's notes from each seed's filed notes (joined for
  a group), and `/sdlc:intent <id>` moves them into the new change's worktree as
  `.sdlc/reports/notes.md`, so the spec runs there read them.
- Retiring a seed removes its notes; retagging one keeps them.
- Triage, retro, ship and the factory's landing file entries with no notes, as today.
- **Moves O2:** the design discussion behind a seed outlives the session it happened in, until the
  change that builds it is closed.

## Adds or removes

It adds one ignored file per discussed seed, a step in two filing skills' drafts and WAITs, and
two readers (the factory's seed path and `/sdlc:intent`). It also moves when notes are written,
from build to filing, and `seed.md`'s step becomes "start from the filed notes, add what was
discussed since". Committing the notes instead would remove the need for a local file, but 486
decided against it (notes can hold pasted documents, images, local paths and other repos), and the
person confirmed on 2026-12-23 that they stay uncommitted, team mode included. Putting the
reasoning in the entry instead is what this change undoes: the entry is read by status, retro and
autopilot's intent-writer, and a long one serves none of them.

## Affected

- **Area:** the register's filing skills, the hand intent, the factory's seed path, and the
  scripts that commit and retire register entries.
- **Files & components:** `skills/idea/SKILL.md`, `skills/bug/SKILL.md`, `skills/intent/SKILL.md`,
  `plugins/factory/skills/build/seed.md`, `scripts/sdlc.py` (where the notes path is named, and
  `inbox-commit`'s retire removing a seed's notes), `plugins/factory/scripts/factory.py`
  (`cmd_seed()` and `cmd_seed_start()`'s `notes`, `cmd_open_seed()`'s move), the tests for skills
  and the seed path, and `docs/REFERENCE.md` (the register and notes).
- **Downstream:** every host that files ideas and bugs: its filing question shows more, and a yes
  writes one more ignored file. The spec-writer reads the notes, as it does now. Status, retro,
  autopilot and the board read only the entry, as now.
- **Contracts:** each skill's one WAIT, whose preview carries what the yes writes
  (`test_every_wait_names_its_preview`); `inbox-commit` as the one committer of the register,
  which never commits the notes; the board's seed drafts, which must not see the notes folder;
  486's "notes are never committed"; nothing public names a host.

## Constraints

- Notes are never committed, staged or pushed, and dirty no checkout: `.sdlc/reports/` stays
  ignored.
- Nothing is written before the filing question's yes, the notes included.
- A seed with nothing discussed and nothing to add gets no notes file.
- A supervisor's reading is labelled as such, never presented as the person's words.
- Triage, retro, ship and the landing keep filing entries with no notes.
- A seed's notes never name a host in a public place: they stay local.

## Open questions

- ~~Who removes a retired seed's notes: `inbox-commit` when it commits the retirement, or the skill after it?~~ Resolved: `inbox-commit`, after its commit succeeds (spec R4).
- ~~When several seeds come from one discussion, does each get notes of its own, repeating what they share, or one shared file that each seed names?~~ Resolved: notes of its own for each, repeating what they share; the join skips a text it already holds (spec, *The join*).
- ~~When `/sdlc-factory:build` takes a seed group, are the filed notes copied into the seed folder by `seed`, or read by the supervisor and written as today?~~ Resolved: `seed` copies them, and `open-seed` removes the filed ones (spec R10, R12).
- ~~Does `/sdlc:intent` move the notes itself, or ask the script to, given that it runs `new` from wherever the session is?~~ Resolved: a new `sdlc.py take-notes <NNN>` moves them (spec R6, R20).
- ~~What happens to a seed's notes when the change that takes it is dropped, and the seed returns to the register?~~ Resolved: `drop` puts them back to each seed before it stamps the change (spec R8).
