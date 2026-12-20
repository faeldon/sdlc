---
id: 486
slug: spec-writer-reads-the-design-notes
tier: 2
impact: minor
stage: shipped
created: 2026-12-20
opened: 2026-12-20T04:19Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-27
depends_on:
serves: [O3]
origin: self
---

# 486 — The spec-writer reads the supervisor's design notes from the discussion, kept out of the repo

## Problem

A seed is often designed in a long talk between the person and the supervisor before any agent
runs: the decisions and why, the options turned down and why, examples such as a rendered output,
and the person's exact words where they matter. The spec-writer is a fresh session. It reads the
intent, the repo and any revision line (`R<n>` in the seed folder's `decisions.md`), and nothing
of that talk. An intent's shape holds conclusions, not reasoning or examples, and the supervisor
compresses when it writes one. So a spec can miss what was settled, or bring back an option the
person already turned down, and nothing shows the gap.

Seen designing 2026-12-20-26: its first spec draft specified the script side in detail and the
person-facing design (the update's shape, the order of picks, the landing judgment) barely at
all, and left out three points the person had settled. It took rewriting the intent with an
example render and a revision run to get them in.

## Outcome

- **The supervisor may write design notes** for a seed, in prose, to
  `.sdlc/reports/seeds/<lead>/notes.md`, before the spec-writer runs: the decisions and why, the
  options rejected and why, examples (a rendered output, a sample), and the person's words where
  they matter. The build skill's seed steps say when: when the seed was designed in discussion
  beyond what the register entry says. A seed with nothing discussed has none, and nothing
  changes for it.
- **The person sees them before they shape anything.** The seed's question shows the notes beside
  the draft intent, since they are the supervisor's reading of the talk, not the person's words,
  and `start`'s shown hashes cover them, so `open-seed` refuses notes that changed after the
  question. `edit the intent` may correct the notes too, and the spec-writer is told so.
- **The spec-writer reads them when they exist,** told so by its prompt: each decision in them
  becomes a requirement, goes under *Alternatives rejected*, or is named in its questions as not
  taken, with why. A gap then shows in the questions instead of passing silently. A revision run
  reads them as they stand.
- **The notes are never committed.** They can be long and hold pasted documents, images,
  references to local files and other repos, which would add to what the repo's checks must keep
  safe for a public history, and the intent and spec carry what lasts. `open-seed` moves them to
  an ignored place in the main checkout keyed by the change, not into the change's folder, so a
  later spec run of the same change (a restart, an upgrade, a released hold) still reads them.
  Nothing else reads them: no builder, reviewer, approver, board, status or retro.
- **A change opened by `/sdlc:intent`, then built by the factory,** can have notes the same way,
  in that ignored place, for `/sdlc-factory:spec` and the build skill's spec-writer.

## Adds or removes

Adds one optional file the supervisor writes, one part of the spec prompt, one more file in
`start`'s shown hashes and `open-seed`'s moves, and the steps in the build and spec skills that
say when to write it and how to show it. No new command, no new check. Nothing underneath does
the job instead: the intent is the right record of what the change is for and should stay short,
and a revision line holds only the person's words, never the supervisor's reading of a long talk.

## Affected

- **Area:** the factory plugin's seed path and spec-writer; nothing in core.
- **Files & components:** `plugins/factory/skills/build/SKILL.md` (the seed steps S2 to S4 and
  *The seed's answers*), `plugins/factory/skills/spec/SKILL.md`, `plugins/factory/prompts/spec.md`
  (a new part naming the notes), `plugins/factory/scripts/factory.py` (`cmd_start()`'s shown
  hashes for a seed, `cmd_open_seed()`'s moves, `agent --task spec`'s prompt parts),
  `plugins/factory/agents/spec-writer.md`, `plugins/factory/README.md`, `docs/FEATURES.md`, and
  their tests.
- **Downstream:** every host with the factory enabled; a seed without notes is unchanged.
- **Contracts:** writes before a WAIT (the notes are a draft in the ignored seed folder, beside
  the draft intent, deciding nothing; the seed question still approves the run); nothing about a
  project (the notes never enter the repo, so no leak scan reads them); the person's words never
  go on a command line; agents that judge have no Write.

## Constraints

- The notes never reach a commit, an issue or a tracker: not through `open-seed`, a sync, or a
  change's folder.
- The person always sees the notes before a spec run reads them, and a change to them after the
  question refuses `open-seed`, as a changed draft does.
- A seed with no notes runs exactly as today.

## Open questions

- ~~Where exactly do a change's notes live after `open-seed`: `.sdlc/reports/notes/<NNN-slug>.md`,
  or the git common dir, which every worktree shares?~~ Resolved: neither; in the change's worktree at `.sdlc/reports/notes.md`, under its self-ignoring `.sdlc/reports/`, where its spec-writer runs (spec R4, R10)
- ~~Does close remove them, or leave them for the person, since nothing commits them?~~ Resolved: close and drop remove them with the worktree, by the plain `git worktree remove` they already make (spec R11)
- ~~Does a long notes file go in the question's preview cut to 40 lines with its path, or only be
  named, since the person usually read it as it was discussed?~~ Resolved: the preview names them in one line with their path and length, and the skill shows them whole above the dialog (spec R8, R13)
