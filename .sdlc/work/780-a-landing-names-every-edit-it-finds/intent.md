---
id: 780
slug: a-landing-names-every-edit-it-finds
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T01:20Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-31-37, 2026-12-31-38, 2026-12-31-30, 2026-12-31-31]
depends_on: [764]
serves: [O6]
origin: self
fixes: [2026-12-31-37, 2026-12-31-38]
---

# 780 — A landing names every edit it finds and every bug it couldn't read, and drops a task nothing starts

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Five loose ends in how a factory landing reads a change and reports on it.

- **A staged edit can land with nobody told** (bug `2026-12-31-37`). A train puts a change back. Someone then edits a
  file in its worktree and runs `git add`. The next patch round doesn't touch that file, but the landing commit
  takes the edit in with the round. Opening the round, `land-check` and the landing question never name it. If
  the round was reviewed and nothing else needs the person, the batch counts as clear and lands with no
  question.
- **An unstaged edit is named too late** (`2026-12-31-31`). The same edit left unstaged does stop the train, by name,
  but only after the yes and sometimes after the gate has run.
- **A bug's lost details are never mentioned** (bug `2026-12-31-38`). With the register on GitHub issues, close can fail
  to find or read a bug the change fixes. It records the bug as `unknown` and says why in `fixes_unknown`. A factory
  landing drops that note on every way of landing.
- **The builder still has a `resolve` task nothing starts** (`2026-12-31-30`). Every factory landing is a train, which
  resolves a conflict through `train-resolve`. The older task runs only when someone types it, and its prompt never
  learned about split or deleted files.
- **A repo that converts line endings may never clear a reviewed patch round** (nit `2026-12-31-32`). `_hashes_at()`
  hashes what git stores, while a snapshot hashes what is on disk. Where git converts between the two, as it
  commonly does on Windows, or a filter such as Git LFS does, the hashes differ and a reviewed round still shows as
  unreviewed.

## Outcome

- On a change a train put back, `land-check` and the landing question name every uncommitted edit outside the
  change's folder that none of its finished patch rounds made, staged or not. Such a batch is never clear.
- The landing refuses such an edit by name, staged or not, before it commits, stacks or gates anything. No
  staged edit reaches a landing commit through a patch round that didn't make it, in a running train either.
- Removing the edit is enough to land the change on the same yes.
- When a landed or proposed change's fixed bug was recorded as `unknown`, the loop's final JSON names the change,
  the bug's id and why, on all three ways of landing. Through a pull request it still does when a later run
  finishes the change. The land skill's report says it.
- `factory.py agent NNN --task resolve` is refused as an unknown task, and its prompt is gone. `factory.py resolve`
  and `train-resolve` work as before. Runs recorded under the old task still read as they do today.
- With line endings converted on checkout, a reviewed patch round clears the paths it changed, and a test says so.
- **Moves O6:** no batch approves itself while a put-back change holds an edit none of its patch rounds made.

## Adds or removes

Adds one signal, one refusal and one field in the loop's report. Removes a task, its prompt and its tests.
Limiting the landing's commit to the round's paths wouldn't do alone: the edit would then stop the train after the
yes, as the unstaged one does now.

## Affected

- **Area:** the factory's landing, train and patch rounds.
- **Files & components:** `plugins/factory/scripts/landing.py`, `train.py`, `patch_round.py`, `factory.py`,
  `plugins/factory/prompts/resolve.md` (removed), `plugins/factory/skills/land/SKILL.md`, `pr.md`,
  `plugins/factory/README.md`, and the landing, train and prompt tests.
- **Downstream:** whoever lands a change that a train put back, or one that fixes a bug, through the factory.
- **Contracts:** the landing approves itself only when no change carries a signal; `landing.py` is the one place the
  factory commits.

## Constraints

- A build at `stage: test` reads as it does today: its whole build is uncommitted, and its unreviewed edits are
  already named.
- A stopped patch round's own edits, left in the worktree, still let the next round open.
- An untracked file the base branch ignores is still left where it is and never counted.
- The answers of the landing question, and what each does, don't change.
- Which commit a hand `git commit --amend` made, and the `unreviewed=` count on a put-back change's commit, are not
  part of this change.

## Open questions

- ~~Should the yes land the named edit instead of the landing refusing it?~~ Resolved: no. An unstaged one is refused
  today, and a person who wants it in the change says so in a patch round, where it is built, gated and reviewed.

## Approach

Nits taken in: 2026-12-31-32.

**The edits.** One function in `landing.py` lists a put-back change's uncommitted paths outside its folder, less those
its finished, not yet landed patch rounds changed (`_patch_item()`) and those `_counted_dirty()` already leaves out.
`land_signals()` names what it finds, saying to remove it before the yes. The train's first step for the change
refuses the same list. `_amend_patch()` checks it too, before it stages anything, so `land --patched` in a running
train is covered. Opening a patch round names such a path in what it prints, and refuses nothing.

**The bug's note.** `land --close` passes `fixes_unknown` on when it proposes a change, and the train's state keeps it
until the change is finished. `_run_steps()` gathers it from each close and `_run_end()` prints it, as `released` is.
Step 4 of the land skill says it.

**The `resolve` task.** Remove it from the task tables, `_land_task()`, `prompts/resolve.md` and the tests that start
it. What reads a past run's cost row or step keeps the name.

**The hashes.** Prove the mismatch first with a repo whose `.gitattributes` converts line endings, then compare both
sides in one form, without changing what a snapshot holds. If that can't be done without changing it, say so in
`_hashes_at()`'s docstring instead and report it as a finding.
