---
id: 828
slug: landing-words-for-patch-round-files
tier: 1
impact: patch
stage: shipped
created: 2027-01-02
opened: 2027-01-01T16:14Z
updated: 2027-01-02
shipped: 2027-01-02
idea: [2027-01-01-17, 2027-01-01-18, 2027-01-01-19]
depends_on:
serves: [O6, O2]
origin: self
---

# 828 — A landing says what it can't read before the yes, and never advises deleting reviewed work

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

814 gave the landing one reading of which patch round made each edit. Three things around it are
still wrong or unclear.

- **An unread record isn't named before the yes.** Before a change's first landing commit,
  `land-check` raises no signal when git can't read a patch round's records. In a scratch repo with
  such a round, the batch read as clear with no signals. `land` then refuses, and the train puts the
  change back. Nothing lands unnamed, but the train is wasted. The factory README already says such a
  batch is never clear.
- **A refusal advises deleting reviewed work.** When a file was untracked before a patch round and
  the round edited it, a put-back refuses it with "remove each, then rerun the landing". Doing that
  throws away the round's reviewed edit.
- **Two landings treat a later edit differently, and nothing says why.** When a file a patch round
  made is edited after the round ended, a first landing commits it and a put-back refuses it. 814's
  spec asks for both answers, in its R4 and its R8.

## Outcome

- `land-check` names a change whose patch round's records can't be read, at its first landing as on a
  put-back. The batch is then not clear, and the person sees why before answering.
- The put-back refusal for a file that was there before the round and that the round changed gives a
  way out that keeps the work. A test follows those words and the change lands with the file as the
  round left it.
- The difference between the two landings is written down where each rule lives, and a test fails if
  either one changes.
- **Moves O6:** no train starts on a change the landing already knows it can't read.
- **Moves O2:** following the landing's advice never deletes work a review passed.

## Adds or removes

It adds one signal in a kind that exists, and one wording. It adds no refusal and no new kind.

The third seed also offered to refuse a later edit at a first landing. This doesn't. A change with no
patch round lands the same kind of edit today, once the landing's question has named it "changed
since its last review" and the person has said yes; a scratch repo showed both cases land alike. A
refusal only where there was a patch round would be the odd one out, and would stop the person for
something the question already told them.

## Affected

- **Area:** the factory's landing.
- **Files & components:** `plugins/factory/scripts/landing.py` (`land_signals()`, `unmade_said()`,
  `_ship_args()`'s docstring), `plugins/factory/scripts/round_edits.py` (`_rounds_made()`,
  `round_owners()`), `tests/test_land_base.py`, `plugins/factory/README.md`,
  `plugins/factory/skills/build/patch-round.md`.
- **Downstream:** every host's factory landing, and the words a patch round shows as it opens on a
  change that was put back.
- **Contracts:** no batch approves itself over an edit no review read.

## Constraints

- Every edit refused or named today is still refused or named. Only the words for one case change.
- Which files each landing takes in stays as it is. The paths the new words are for must not be
  counted as the round's own, or a first landing would start committing them.
- The reading stays in `round_edits.py`; the words stay in `landing.py`.
- A change with no patch round starts no extra git process.

## Open questions

None.

## Approach

1. **Name the unread record.** In `land_signals()`, for a change whose landing commit isn't made yet,
   or whose commit failed, raise a signal when `round_owners()` is `None`, in `ROUNDS_UNREAD`'s words.
   Use the kind `unreviewed`, as the put-back case does, so no list of kinds changes. Don't say it
   twice where "no snapshot" already names the same cause. `round_owners()` returns at once when no
   round is waiting to be landed, so most changes pay nothing. Autopilot's rules stay as they are:
   such a change is still put back at its first step.
2. **Words that keep the work.** `round_owners()` also returns the paths a round changed that were
   untracked before it opened, each with its round, under a key of their own. `unmade_said()` words
   those apart: the file was there before that round and the round changed it, so keep a copy outside
   the worktree, remove it here, and have a patch round add it back, or leave it out. This was tried
   in a scratch repo: after the copy, the removal and a second round that added the file, the change
   landed with the round's content. Any other path keeps "remove each". This changes the wording
   814's R6 chose, and keeps its refusal.
3. **Write the difference down.** The docstrings of `_ship_args()` and `unmade_edits()`, and the
   README, say it once each: a first landing takes in an edit made after the build or a round because
   the question names it first; a put-back refuses it, since an amend commits whatever is staged. One
   test covers a first landing with and without a patch round, and a put-back, for a tracked and an
   untracked file.
4. **Tests.** `test_a_round_tree_git_cant_read_is_never_clean` also checks the signal and `clear` at a
   first landing. The `changed` case of `test_a_file_there_before_a_round_opened_is_none_of_its`
   expects the new words on a put-back.
