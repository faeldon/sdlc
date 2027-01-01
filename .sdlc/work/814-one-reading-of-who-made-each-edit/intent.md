---
id: 814
slug: one-reading-of-who-made-each-edit
tier: 2
impact: patch
stage: shipped
created: 2027-01-01
opened: 2027-01-01T04:46Z
updated: 2027-01-01
shipped: 2027-01-01
idea: 2027-01-01-5
depends_on:
serves: [O6]
origin: self
---

# 814 — One module says which patch round made each edit

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A patch round reworks a change that is ready to land, or one a landing train put back. The landing
then has to say which round made each edit, so that nothing lands unnamed and nobody's own edit is
taken as a round's. The same question is answered in several places, by different rules:

- **By trees.** `round_owners()` in `landing.py` compares a round's opening and end trees with the
  worktree. It decides what a landing commit takes in, what it refuses, and what it names as
  unreviewed.
- **By snapshots.** `_patch_strays()` and `_patch_wrote()`, in the same file, decide whether a round
  wrote an untracked file, from hashes, the ask record's list and a set-aside round's tree. A change's
  first landing commit asks both rules about the same files, one after the other (`_ship_args()`, then
  `_patch_plan()`).
- **By the worktree as it stands.** The train's `_shared_paths()` compares two paired rounds by what
  has changed since each opened, whether or not the round has ended. `_round_diffs()` reads a round's
  trees again for itself.

Bugs keep coming from this code. The retrospective of 2027-01-01 found that 15 of its window's 40 bugs
name it, 8 of them introduced by 456 alone. 733, 752, 761, 780 and 789 each fixed one reader. 789 gave
the put-back path a single reading, and the others stayed as they were.

## Outcome

- One module answers, for each path outside the change's folder: which patch round made it, that none
  did, or that it changed after its round ended.
- The landing, the train and the patch round all ask that module. None of them compares a round's
  trees, snapshots or lists of untracked files to decide it for themselves.
- A round still running is the one exception: its build is the worktree as it stands.
- Every edit refused or named today is still refused or named, in the same words. Where two rules
  disagree about a path today, the spec lists the case and which answer wins, and never picks the one
  that lets an edit through unnamed.
- A test fails if another module starts working out a round's edits for itself.
- **Moves O6:** the next change to how a round's edits are read is made in one place, so fewer
  landings stop, or let something through, over an edit put down to the wrong round.

## Adds or removes

It adds one module and removes the second and third rules, so there should be less code to answer the
question than there is now. If the spec finds the snapshot rule can't be replaced by the tree rule
without losing a case, it says which case, and that rule moves into the module instead of staying
where it is.

Fixing the next wrong reader where it stands was the other way. That has been done five times.

## Affected

- **Area:** the factory's landing of a change with patch rounds, and the train.
- **Files & components:** `plugins/factory/scripts/landing.py` (`round_owners()`, `unmade_edits()`,
  `_patch_item()`, `_patch_strays()`, `_patch_wrote()`, `_gone_unmade()`, and their callers),
  `plugins/factory/scripts/train.py` (`_shared_paths()`, `_round_diffs()`),
  `plugins/factory/scripts/patch_round.py`, a new module beside them that `factory.py` loads and
  binds, `tests/test_modules.py`, `plugins/factory/README.md`, `AGENTS.md` if its map changes, and
  `[review] sensitive` in `.sdlc/config.toml`, which must name the new module.
- **Downstream:** `land-check`, the landing question, a batch that approves itself, autopilot and the
  train, which all act on these answers.
- **Contracts:** `landing.py` is the one place the factory commits; a record counts only while the
  records ledger vouches for it; modules are loaded by path; no batch approves itself over an edit no
  review read.

## Constraints

- Nothing refused or named today may land unnamed.
- The module only reads. Staging, committing, amending and every record stay where they are.
- Whether a review read an edit (`_review_reach()`, 761) is another question, and stays out.
- Records written by earlier versions read as they do today, a round with no end tree included.
- The existing tests of these behaviours pass unchanged, but for where a function lives and the cases
  the spec lists.
- When git or a record can't be read, the answer is that it can't be read, never that it is clean.

## Open questions

- ~~Can the tree rule answer for every untracked file the snapshot rule answers for now, at a change's
  first landing commit and for a round that was set aside? If not, which cases stay?~~ Resolved: yes,
  once it reads set-aside rounds and the ask's untracked list (R5, R6); one snapshot check stays, for
  rounds recorded before 789 (R7).
- ~~Should two paired rounds be compared by what each made once it has ended, rather than by the worktree
  as it stands?~~ Resolved: yes, for a round recorded done; one still running is its worktree (R11).
- ~~Does `_round_diffs()` move too, or does it only carry a round's own diff, which is no question of who
  made what?~~ Resolved: it stays in `train.py`; it names no owner (R12, R13).
