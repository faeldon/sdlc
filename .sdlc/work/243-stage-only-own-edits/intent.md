---
id: 243
slug: stage-only-own-edits
tier: 2
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T02:25Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-9, 2026-12-04-11]
reworks: [077, 134]
serves: [O2]
origin: host
---

# 243 — Ship and close stage only what their own step changed

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two git steps in landing a change stage the wrong set of files, and each can lose or misplace work:

- **`resolve --continue` (2026-12-04-9).** During a ship's rebase, every conflicted file was
  resolved, and two files outside the conflict list were edited too (a version renumber). `sdlc.py
  resolve <NNN> --continue` (`cmd_resolve()`, `scripts/sdlc.py:5107`) stages only the files it
  listed as conflicted, git won't continue over unstaged changes, and so it refused twice with
  git's "You must edit all merge conflicts…", passed on unchanged, though `git ls-files -u` was
  empty. `skills/ship/conflict.md:44` then says a `--continue` refused twice means abort and stop,
  which would have discarded a correct resolution; staging the two files by hand let it continue.
- **Close's commit (2026-12-04-11).** One session appended a seed to the main checkout's
  `.sdlc/work/inbox.md`; before its `inbox-commit`, another session's `/sdlc:close` made its
  `Close` commit. `_close_commit()` (`scripts/closing.py:651`) reads the working tree's register,
  uncommitted edits included, writes close's plan over it and stages it, so the half-filed seed
  landed, pushed, in another change's `Close` commit, and the first session's `inbox-commit` then
  refused with "unchanged". A half-written entry could land the same way.

## Outcome

- `resolve --continue` checks for unstaged tracked changes outside the conflicted set, and either
  stages them as the resolution's own edits or refuses naming them; it never passes git's message
  on unchanged, so following ship's abort rule can't discard a correct resolution.
- Close commits only its own register edits: when the main checkout's register holds uncommitted
  edits close didn't make, it refuses naming them, or applies its edits to HEAD's copy and commits
  only those, so another session's entry never lands in a `Close` commit.
- A test reproduces each case and fails today.
- **Moves O2:** no host loses a resolution to the abort rule, or finds another session's entry in
  the wrong change's history.

## Affected

- `scripts/sdlc.py` (`cmd_resolve()`) and `skills/ship/conflict.md`.
- `scripts/closing.py` (`_close_commit()`, `register_plan()`), a sensitive path.
- Possibly the factory's `resolve --onto`/`--continue`, which run through `sdlc.py`'s own `resolve`.
- `docs/REFERENCE.md` where it says how close edits the register.
- Read by every ship that rebases with a conflict, and every close, in every host.

## Constraints

- Every git step close takes stays one git refuses when something would be lost, and a rerun still
  resumes where a failed step stopped.
- Close still holds `_main_lock()` from its merge to the `Close` commit, and its first parent is
  still the change's commit.
- `inbox-commit` stays the only code that commits the register on its own.
- No stash, and no merge of `main` into a branch.

## Open questions

- ~~`resolve --continue`: stage the extra edits as the resolution's own, or refuse naming them?~~
  Resolved: stage them, named in `outside` and `conflicts.md` for the review (spec R1–R2).
- ~~Close: refuse or wait when the register is dirty (how long, holding the lock?), or commit only
  its own hunks onto HEAD's copy and leave the other session's edit in the working tree?~~
  Resolved: commit close's plan on HEAD's copy as a blob, leaving the other edit in the working
  tree (spec R6–R9).
- ~~Does `conflict.md`'s abort-after-two-refusals rule change at all once refusals name their
  cause?~~ Resolved: no; it only gains a paragraph on `outside` (spec R5).
