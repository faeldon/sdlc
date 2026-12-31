---
id: 789
slug: a-patch-round-owns-only-its-own-edits
tier: 2
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T04:02Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-31-49, 2026-12-31-48]
depends_on:
serves: [O6]  # proposed from 2026-12-31-49: O6 (Trusted autonomy)
origin: self  # proposed from 2026-12-31-49
---

# 789 — A patch round owns the edits it made, no more and no fewer

## Problem

When a landing train puts a change back, patch rounds rework it in its worktree. The next landing has
to tell a round's own edits from anyone else's. 780 made it name and refuse an edit no round made. Two
cases still go to the wrong owner.

- **An edit made after a round began counts as that round's** (`2026-12-31-49`). `_patch_item()` and
  `unmade_edits()` compare the round's opening tree with the worktree as it stands now, not as it stood
  when the round ended. So an edit made to any file after the round is taken as the round's. It is
  named as `changed since its last review` and lands on the yes that names it, where the same edit made
  before the round began is refused.
- **A stopped round's edits belong to nobody** (`2026-12-31-48`). A round that stops leaves its edits
  uncommitted. They are already there as the next round opens, so that round doesn't count them as its
  own either, and the landing refuses them until the person removes them by hand, even when the next
  round was built on top of them and its reviewers read the result. An untracked file already has an
  answer: `_patch_wrote()` finds the round that wrote it from that round's own records.

## Outcome

- The landing takes a done round's paths from what that round's own vouched records say it left, never
  from the worktree as it stands later.
- An edit made outside the change's folder after a round ended is named before the yes, whichever file
  it is in, and never lands as that round's work.
- An edit a stopped round made, and a later finished round kept, lands with that later round once a
  review has read it. Until then it is named as unreviewed.
- An edit neither round made is still refused by name, as 780 has it.
- A round recorded before this change reads as it does today, or is named as unreviewed, never as clean.
- **Moves O6:** each uncommitted edit on a put-back change is put down to the round that made it, or to
  no round.

## Adds or removes

It aims to remove a guess: ownership read from the worktree becomes ownership read from records the
rounds already write. It adds a record only if those can't answer.

## Affected

- **Area:** the factory's landing of a change a train put back
- **Files & components:** `plugins/factory/scripts/landing.py` (`_patch_item()`, `unmade_edits()`,
  `_gone_unmade()`, `patch_unreviewed()`, `_amend_patch()`), `plugins/factory/scripts/patch_round.py`
  (`_patch_diff()`, `_record_patch_end()`), `plugins/factory/README.md` and their tests
- **Downstream:** `land-check`, the landing question, a self-approving batch and autopilot, which all
  read these signals
- **Contracts:** a record is a verdict only while the records ledger vouches for it, and no batch
  approves itself over an unreviewed edit

## Constraints

- Nothing that is refused or named today may land unnamed.
- Nothing is stashed, reset or removed from a worktree: the person's edits stay where they are.
- The three ways an edit can look (staged, unstaged, a deletion or a rename's old path) keep 780's rules.
- Line endings and filters git converts on checkout never make a reviewed path read as changed (780).

## Open questions

- ~~When a file a round changed is edited again after the round ended, is it refused, or named and landed
  on the yes that names it, as today?~~ Resolved: Refused, naming the round and the tree to put it back to (spec R4).
- ~~Does a stopped round's edit need the later round to have changed that file, or only its review to have
  read the whole tree?~~ Resolved: Neither. It is enough that the later round opened on it unchanged, and it is named as
  unreviewed until a review reads it (spec R6).
- ~~A round of the person's own records hashes, not a tree. Are they enough, or must it record its tree
  as a train's round does?~~ Resolved: It records its tree, as does a stopped round when git can write it (spec R1, R2).
