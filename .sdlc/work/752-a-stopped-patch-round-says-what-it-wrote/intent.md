---
id: 752
slug: a-stopped-patch-round-says-what-it-wrote
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-30T18:36Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-31-7, 2026-12-31-2]
depends_on:
serves: [O2, O6]
origin: self
fixes: [2026-12-31-7]
---

# 752 — A stopped patch round says what it wrote, so a private file added later is refused

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

**A private file added after a stopped patch round can still be committed.** 733 made the landing
refuse an untracked file no round wrote. One case is left. A round that stopped, or that a train set
aside, leaves no snapshot of its files, so `_patch_wrote()` in `landing.py` goes by its ask record
alone and counts every untracked file that record doesn't list as that round's work. Say a person
adds a scratch file after the round stops and before the next one opens. The next round runs to its
end, and the landing commits the file with the change, where it can be pushed. Nothing names it.
733's security reviewer found this in its first round.

**Three smaller leftovers of 729 and 737**, each a fact kept in two places or a doc that fell behind:

- `run_records.cost()` and `factory.costs_of()` each parse `runs/costs.jsonl`, line for line the same,
  held together only by a test.
- `register_github._newest()` orders an issue's comments by id, then creation time, and `view()` by
  creation time, then id. They agree on GitHub, where ids rise as comments are made. One test's
  comments have dates that don't, so the two can't share an order today.
- `scripts/trackers/github.py`'s `issue()` docstring names only 585's read. Since 737 the register
  also reads through it to see whether a recorded write landed.

- **Moves O2:** a file the person never meant to share isn't committed or pushed for them.
- **Moves O6:** what a landing says a patch round wrote is what it wrote.

## Outcome

- With a patch round stopped, a file added to the worktree afterwards, and a later round run to its
  end, landing the change refuses that file by name, in the words used today for any other stray.
- A file the stopped round did write is still accepted after a later round is done, whether the round
  was a person's or a train's.
- The same holds for a round a train set aside: a file added after it is refused.
- A round that stopped before this change, with no snapshot, counts as having written nothing the
  landing can prove: such a file is refused by name, and the person can stage it by hand.
- A stopped round's new snapshot changes nothing else: it never makes the round read as done, its
  answers as built, or its code as reviewed.
- `runs/costs.jsonl` is parsed in one place, and both callers give the figures they give today.
- `_newest()` and `view()` order comments by one function.
- `issue()`'s docstring names its three readers.
- Each of the first four has a test that fails on today's code. `./check.sh` passes.

## Adds or removes

It adds one record: the snapshot a done round already writes, now written on a stop too. Removing
something wouldn't do instead: with no record of what a stopped round wrote, the landing can only
guess, or refuse work the round really did. The set-aside case adds nothing, since its record already
holds the worktree's tree. The three leftovers remove a second parser and a second ordering.

## Affected

- **Area:** the factory's patch rounds and landing; the register's comment order; the run cost reader
- **Files & components:** `plugins/factory/scripts/patch_round.py` (`_record_patch_end()`),
  `plugins/factory/scripts/landing.py` (`_patch_wrote()`, `_patch_strays()`),
  `scripts/run_records.py` (`cost()`), `plugins/factory/scripts/factory.py` (`costs_of()`),
  `scripts/register_github.py` (`_newest()`, `view()`), `scripts/trackers/github.py` (`issue()`),
  `plugins/factory/README.md` where it lists a patch round's records, and their tests
- **Downstream:** hosts that run the factory. A round that stopped before the update may have a file
  refused at landing that was accepted before.
- **Contracts:** none changed. A record is trusted only while the ledger vouches for it, and landing
  still commits only through `sdlc`'s own `ship`.

## Constraints

- A stop is always recorded. When the snapshot can't be taken (no base branch, or git fails), the
  round still ends `stop`, with no snapshot, and the landing then refuses rather than guesses.
- Every reader that takes a snapshot to mean a done round goes by `done_patches()` first, and stays
  that way.
- `run_records.py` stays pure: no subprocess, and no import of either script.
- The tracker's behaviour doesn't change, only its docstring.

## Open questions

- ~~Can a file added while a round is still open be told apart?~~ Resolved: no. It looks the same as
  the builder's own, and this change doesn't claim otherwise.

## Approach

**A stop writes the snapshot too.** `_record_patch_end()` writes `build/patch-<k>.snapshot` on `stop`
as on `done`, by the same `_landing_hashes()`, vouched before it is written, beside the stop record.
Both a person's stop (`patch-verdicts --record`) and a train's (`stop_train_round()`) go through it.
With no base branch, or when git can't read the tree, it writes the stop record alone.

**The landing reads it for every ended round.** `_patch_wrote()` answers from the round's own record,
never from the round's being unfinished: a done or stopped round wrote a path when its ask record
doesn't list it and its vouched snapshot names it; a round set aside, when its ask record doesn't list
it and the tree its vouched aside record names (`ASIDE-TREE:`) holds it. With no such record, or one
git can't read, the round didn't write it. `patch_snapshot()` and every other reader still start from
`done_patches()`, so a stopped round's snapshot is read here alone.

**One parser for the costs.** `run_records.py` gets the one function that turns the file's bytes into
its rows and each session's last total. `run_records.cost()` and `factory.costs_of()` both build on it,
each adding only what it alone reports (the time, and the tokens).

**One comment order.** A small function in `register_github.py` orders by creation time, then id, a
comment with no id yet last, and `_newest()` and `view()` both use it. The test
`test_stopped_notes_are_posted_over_older_ones` gets a date for its older comment that is older.

**The docstring** names the reads 585 and 737 make.

Tests drive the real commands: a person's round stopped, then a file added, then a round done and the
change landed; the same with a train's stopped round and with one set aside; a file the stopped round
wrote, accepted; a stopped round with its snapshot removed, refused; and that a stopped round with a
snapshot is in neither `done_patches()` nor `patch_snapshot()`.

Nits taken in: 2026-12-31-6, 2026-12-31-1.
