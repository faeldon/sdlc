---
id: 741
slug: a-deleted-conflict-resolves-and-the-board-says-what-it-read
tier: 1
impact: minor
stage: shipped
created: 2026-12-30
opened: 2026-12-30T15:33Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-30-63, 2026-12-30-65, 2026-12-30-66, 2026-12-30-67]
depends_on:
serves: [O3]  # proposed from 2026-12-30-63: O3 (Few stops)
origin: self  # proposed from 2026-12-30-63
fixes: [2026-12-30-63, 2026-12-30-65, 2026-12-30-66, 2026-12-30-67]
---

# 741 — A conflict can be resolved by deleting the file, ship's docs review keeps the base's list, and the board shows only what it read

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Four small faults in ship and on the board. The first three were reproduced on today's code, and the
last was found by reading it:

- **Deleting a conflicted file stops ship (2026-12-30-63).** When one side of a conflict deleted a
  file the other edited, and the answer is to delete it, `sdlc.py resolve --continue` stops with a
  file-not-found traceback, each time it is run. Only a `git rm` by hand gets past it, and ship's
  skill does no git steps of its own. The factory's own resolve was fixed for this; ship's wasn't.
- **A change can shorten its own docs review (2026-12-30-65).** `docs/REFERENCE.md` says `[docs]
  context` and `[docs] reviewed` are read from the base branch, "so a change can't take its own docs
  out of review". Whether the review runs is decided that way, but the lists ship hands the reviewer
  come from the change's own checkout.
- **One file takes down the whole board (2026-12-30-66).** A review or ledger that can't be opened (no
  read permission, or a folder or broken link in its place) raises out of the state read, so the
  board shows no change at all. `status` survives the same files.
- **The board ticks a gate it has no record of (2026-12-30-67).** For the round under way, a step
  counts as done once the run is past it. So the gate shows a green tick with no gate record, or with
  one the records ledger doesn't vouch for. Earlier rounds show a dash, and 455's spec says an
  unvouched gate never reads green.

- **Moves O3:** a conflict whose answer is to delete the file no longer stops a ship.

## Outcome

- `resolve --continue` goes on when a conflicted file was deleted and one side had deleted it. It
  refuses, saying how to go on, when both sides had kept the file.
- Ship's docs reviewer is given every doc the base branch lists, and any the change adds.
- A file the board can't open is named on its own change's card, and every other card shows as usual.
- The gate of the round under way is ticked only when its record is there, vouched for and a pass.
  Otherwise it reads as an earlier round's does.
- Each of these has a test that fails on today's code, and `./check.sh` passes.

## Adds or removes

It adds one field, `reviewed`, to `preflight`'s `context` part, and takes ship's own read of
`docs.reviewed` away. No config key and no command. Removing the board's tick instead would hide a
gate that did pass.

## Affected

- **Area:** ship, and the board.
- **Files & components:** `scripts/sdlc.py` (`cmd_resolve()`, `_context_report()`, `_task_names()`),
  `skills/ship/docs.md`, `skills/ship/conflict.md`, `scripts/run_records.py` (`card_reading()`,
  `_round()`), `scripts/board.py` (`_entry()`, and the tracks a build's card shows),
  `docs/REFERENCE.md`, and the tests of each.
- **Downstream:** anyone shipping by hand, and anyone with the board open. A factory run already reads
  the base branch's lists and has its own resolve.
- **Contracts:** `preflight`'s JSON gains a field; `context`'s `docs` may list more than before.

## Constraints

- Nothing here lets a conflict through that holds markers, or drops a file both sides kept.
- The board still writes nothing.

## Approach

Nits taken in: 2026-12-30-68.

**Resolve.** In `cmd_resolve()`'s `continue`, look for markers only in the conflicted files that are
there. For one that is gone, read its stages in the index before anything is staged: with both sides'
present (2 and 3), refuse, naming it, and say to write the file again with the answer or run
`resolve --abort`. Otherwise stage the deletion. The file is still named in `conflicts.md`.
`skills/ship/conflict.md` says in a line that deleting the file is an answer when one side deleted it.

**The docs review.** `_context_report()` reads the base branch's lists as `_docs_list_at()` does, and
adds the checkout's: the base's first, each once. Its `docs` and `stale` cover both `context` lists,
and a new `reviewed` gives both `reviewed` lists, as the config writes them. With no base branch it
uses the checkout's alone. `skills/ship/docs.md` hands the reviewer `preflight`'s `context` part, and
no longer `docs.reviewed` from `config`.

**The board's files.** `card_reading()` and `_round()` open each file so that an `OSError` adds a line
to the card's `problems` naming the file, and the rest of the card is read. `_entry()` also calls
`card_reading()` through the guard its other reads use, with an empty reading as its default, for a
file those two miss.

**The gate's tick.** The server decides it, since the page has no row for a round with no reviews yet.
Wherever `board.py` builds a build's steps, a gate step that would be `done` takes the round's own
gate from `run_records.round_gate()`: `done` only on `PASS`, else shown as an earlier round shows it
(`gate –`, or `gate FAIL`).

**The nit.** `_task_names()` reads each task file once, under the name the folder holds, so a
case-insensitive disk no longer lists a `Makefile`'s tasks twice. The three `justfile` names have the
same fault and get the same fix.

**Tests.**
- Resolve, in a real worktree: the base deleted and the change edited, the reverse, and a file both
  sides edited then deleted.
- The docs review: a change whose config cuts both lists, and one that adds to them.
- The board: an unreadable review, a folder named `notes.md` in a round, and a broken link, each beside
  a second change whose card still shows.
- The tick: no record, an unvouched one, a red one and a green one, with and without a review yet.
- The task files: compare lists, not sets.
