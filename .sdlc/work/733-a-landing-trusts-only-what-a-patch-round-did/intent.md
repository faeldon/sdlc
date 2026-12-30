---
id: 733
slug: a-landing-trusts-only-what-a-patch-round-did
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-30T16:02Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-30-55, 2026-12-30-56, 2026-12-30-57]
depends_on:
serves: [O6, O2]
origin: self
fixes: [2026-12-30-55, 2026-12-30-56, 2026-12-30-57]
---

# 733 — A landing trusts a patch round only for what it committed, wrote and had reviewed

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A patch round is a small fix made to a factory change after its build and before it lands. Its
records tell the landing something untrue in three cases, all since 456. Each was seen by running it.

**A patch whose commit failed is taken as landed.** When a change already has its landing commit,
`_amend_patch()` amends the patch into it. It writes `build/patch-<k>.amended`, the record that says
so, before it stages and amends, and nothing takes the record back when git refuses. One lock held for
a moment is enough: the retry answers `committed` or `patched`, while the patch is still uncommitted
in the worktree, and the train then stops on `uncommitted outside the change's folder`. The way round
is to delete the record by hand and land again. A process killed in between leaves the same record.

**A stray file is committed after a patch round.** The landing refuses an untracked file the build
didn't write. Once a patch round has finished, `_ship_args()` accepts any file that round's snapshot
names, and the snapshot names every untracked file in the worktree. The round's own ask record had
listed that file as there before the round opened, and nobody reads the list. If the round was
reviewed, the landing's question doesn't mention the file either. A private scratch file could be
committed and pushed.

**Code edited after its review still counts as reviewed.** In a patch round a person opened,
`patch_verdicts()` counts a reviewer's reply as soon as its file exists. If the code changes after
that, only the gate runs again. The round then ends `REVIEWED: yes`, and the landing shows no
`changed since its last review` signal for code no reviewer read. A round a train opened doesn't have
this fault: it ties each reply to the build it read.

- **Moves O6:** what a landing says it committed and had reviewed is what happened.
- **Moves O2:** a patch isn't left out of its commit unseen, and a private file isn't pushed.

## Outcome

- When git refuses a patch's amend, landing the change again makes the amend. Its commit then holds
  the patch and one `Patched (patch-<k>)` paragraph, and the worktree is clean. The same holds after a
  process killed between the record and the amend, and for `land` and `land --patched` alike.
- An untracked file that was there before a change's patch round opened, and that neither the build
  nor an earlier patch round wrote, is refused by name at the landing, as it is with no patch round.
- A file an earlier patch round wrote is still accepted, though it is untracked when the next one
  opens, and so is one written by a round that ended `stop`.
- In a person's patch round, an edit after a reviewer replied asks for that review again on the new
  code. With no edit, no review runs twice.
- Each has a test that fails on today's code. `./check.sh` passes.

## Adds or removes

It adds no command, key, step or record kind. It uses what is there: the commit itself for whether a
patch is in it, the ask record's own list for what was there before, and the build mark a train's
round already writes beside each reply. It removes one difference between a person's round and a
train's.

## Affected

- **Area:** the factory's landing and its patch rounds.
- **Files & components:** `plugins/factory/scripts/patch_round.py` (`patch_unamended()`,
  `review_build()`, `patch_verdicts()`), `plugins/factory/scripts/landing.py` (`_ship_args()`), the
  factory README's *The patch round*, and the tests for both.
- **Downstream:** every host that lands changes with the factory.
- **Contracts:** only the landing commits, through `sdlc`'s own `ship`; the records ledger vouches for
  each record; a landing never deletes or moves a person's file.

## Constraints

- `patch_amended()` stays read from the record alone where the first landing's message is written:
  that commit doesn't exist yet, and the record is what names the round in it.
- The record is still written before staging, since the commit holds it.
- Whatever can't be told apart is refused or reviewed again, never let through.
- A train's round reads exactly as it does now.
- A person's round already running when this lands may ask for its reviews once more. It never stops
  for lack of a build mark.

## Open questions

None.

## Approach

**The commit decides whether a patch is in it.** `patch_unamended()` names a done round unless its
vouched `.amended` record is also in `HEAD`'s tree, at the same path with the same text. The folder is
committed whole, so a commit that took the round in holds its record, and a rebase keeps it. Every
caller (`land`, `land --patched`, the train's readings, `patch_offer()`) then sees an unfinished amend
as unfinished. `_amend_patch()` already adds its paragraph only once and can stage again. When git
can't read `HEAD`, the round counts as not amended.

**The ask record decides what was there before.** `_ship_args()` leaves a path out of what the
patch rounds vouch for when a round's ask record lists it under `UNTRACKED:`, the newest build round's
snapshot doesn't name it, and no earlier patch round wrote it. An earlier round wrote it when that
round's own ask record doesn't list it and, for a done round, its snapshot names it; for a round that
stopped or was set aside, which leaves no snapshot, when its ask record doesn't list it. So a file
dropped in between two finished rounds is refused too. It is then a stray, refused in the words used
today. `_amend_patch()`'s own refusal stays as it is.

**A reply counts for the build it read.** `review_build()` gives a person's running round its build
as it gives a train's, so `cmd_agent()` writes the `.build` mark beside each reply and each mend of
one. `patch_verdicts()` reads a due reviewer as missing unless `_reply_current()` holds, in place of
the file merely being there.

Tests drive the real commands: a refusing commit hook and an `index.lock` held for the first amend
only, for `land` and `land --patched`; a stray before the first round, one between two rounds, a file
the first round wrote, and one a stopped round wrote; an edit after a passing review, and none.
