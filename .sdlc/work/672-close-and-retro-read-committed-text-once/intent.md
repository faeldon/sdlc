---
id: 672
slug: close-and-retro-read-committed-text-once
tier: 2
impact: none
stage: shipped
created: 2026-12-29
opened: 2026-12-29T01:58Z
updated: 2026-12-29
shipped: 2026-12-29
idea: 2026-12-29-4
depends_on:
serves: [O5, O6]
origin: self
---

# 672 — Close and the retrospective read committed text once

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Close and the retrospective ask git for the same committed text many times in one command. Counted
in the test run measured on 2026-12-29 (575,352 child processes, about 10 ms each):

- **Close** (`scripts/closing.py`, 72,485 processes a run). The register is read twice in a row:
  `register_plan()` reads it, then the plan it calls reads it again (2,562 of
  `register_file.py:read`'s 5,964). A change's `intent.md` is read from its branch up to ten times
  in one close, one file per process. `_step_delete_branch` asks `rev-parse --verify` one ref at a
  time (2,450). `_pr_register` plans twice.
- **The retrospective's records** (`scripts/retro.py`, 26,712). Every record and doc blob is its
  own `git show` (7,124), most of them for paths the commit doesn't hold, because readers are
  handed a per-file `show(rel)`.
- **The history walk.** `closed_changes()` starts three git processes per landed change (8,321,
  with `_change_base` 4,443 beside it), and `_release_of` runs `git tag --contains` per change.
  The base branch holds 628 `Close` commits, so one whole-history read is about 1,885 processes,
  and it grows with every close.

The review's skeptics put the savings at up to 16,000 processes a test run for close, 12,500 for
the records and 7,000 for the walk: estimates, overlapping, none re-measured. A host's own
retrospective pays the second and third on every run.

## Outcome

- Close reads the register once and hands the text on, inside the file backend alone; reads its
  own folder's kept files once; and asks for the refs it deletes in one listing.
- The retrospective reads a commit's record blobs through one batch reader, which gives the same
  text as today's read for a CRLF file, an empty file and a missing path. A twin of
  `test_the_memo_changes_no_figure` shows every figure unchanged.
- `closed_changes()` takes each change's body from the walk itself. A test compares the old and
  new reading record for record over a history holding each shape the walk handles (a
  pull-request close, a `Close` that left the folder, a body holding the separator, a `since`
  that cuts a change's own commit).
- The `Close` commit's trailers are byte-identical, close's refusals and their order are
  unchanged, and release, status and the board read the same closed changes.
- A run measured the same way shows the named rows down.

## Adds or removes

It removes repeated reads and adds one helper, a batch blob reader in `scripts/sdlc.py`, with two
comparison tests that pin today's answers. No rule, refusal or config key is added. Whether it
also adds one behaviour, close refusing a branch that moved between its checks and its merge, is
an open question below.

## Affected

- **Area:** close, the file register's backend, the retrospective, and the walk over landed
  changes that release, status and the board share.
- **Files & components:** `scripts/closing.py`, `scripts/register_file.py`, `scripts/sdlc.py`
  (`closed_changes`, `_change_base`, the new reader), `scripts/retro.py`, `tests/test_retro.py`
  (the read-count tests), the release tests, `tests/in_process.py` if a cache is named.
- **Downstream:** every host. Close is where a mistake costs a host's work or history;
  `closed_changes()` decides what a release holds.
- **Contracts:** `scripts/closing.py` and `scripts/register_file.py` are `[review] sensitive`;
  close's git steps refuse rather than force and a rerun resumes; `_config_at` reads the base as
  it was before the merge; the register's file is opened by the backend alone; the git memo's
  keying and `test_a_retrospective_repeats_no_kept_read`; `scripts/run_records.py` starts no
  process; no function in `closing.py` over 100 lines.

## Constraints

- Close's own moments stay their own reads: the base's tip read as the `before` compared after
  the merge, and the read that feeds the start ref. Only reads before the lock share.
- No snapshot taken before the merge is reused after it unless the open question on the merge is
  answered; if the branch gains a commit in between, a kept read would describe another commit.
- The issues backend keeps its fresh read of GitHub; the backend interface gains nothing.
- The batch reader reads bytes and decodes each blob after, and still raises on a blob that isn't
  UTF-8.
- The tests the notes list as not to be pruned, merged or renamed before this lands stay as they
  are, and no test is renamed here.
- Each saving is re-measured after it is built.

## Open questions

- ~~One change, as asked here, or several in order: close's mechanical reads; the batch reader with
  the records; the history walk; the close snapshot once the merge question is answered? The
  design notes recommend four, each reviewed and re-measured alone.~~ Resolved: one change, approved as drafted, in parts A to D that each stand alone
- ~~Close's folder: the kept reads of the intent and `entries.md` only, or a whole-folder batch?~~ Resolved: the kept reads of `intent.md` and `entries.md` only (spec R17)
- ~~Is close's merge pinned to the commit its refusals read, so a branch that moved is refused, or
  are the kept reads keyed again by the tip read after the merge? Pinning changes behaviour.~~ Resolved: not pinned: the kept reads are keyed by the tip `_step_verify()` reads after the merge, so no behaviour changes (spec R17)
- ~~How does `register_plan()` hand its text over: inside the file backend alone?~~ Resolved: inside the file backend alone, through `register_file.plan_text()` (spec R1, R2)
- ~~`test_a_retrospective_repeats_no_kept_read` reads two batch calls on one root as a repeat, since
  they differ only on stdin: how does that test change with the reader?~~ Resolved: its recorder also records stdin, so a batch repeats only when argv and input both repeat; the test keeps its name (spec R11)
