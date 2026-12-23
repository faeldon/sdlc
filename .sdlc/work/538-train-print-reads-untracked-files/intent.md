---
id: 538
slug: train-print-reads-untracked-files
tier: 1
impact: patch
stage: shipped
created: 2026-12-23
opened: 2026-12-23T10:12Z
updated: 2026-12-23
shipped: 2026-12-23
idea: 2026-12-23-9
depends_on: []
serves: [O3]
origin: self
closes: [530]
fixes: [2026-12-23-9]
---

# 538 — A train retries a refused change once a file in its uncommitted folder is fixed

## Problem

When a landing command refuses a change, `_train_fail()` in `plugins/factory/scripts/train.py`
stores a print of its worktree (400 R7), and the next reading retries the step only when
`_worktree_print()` says the worktree changed since (R8); with nothing changed it names `eject`,
cause `refusal`, "nothing in its worktree changed since it refused". The print is sha256 over
`HEAD`, the paths and codes `landing._status_entries()` lists, and `git diff --binary HEAD`.

A change's own folder, `.sdlc/work/NNN-slug/`, is untracked until the train's `commit` step, and
so is any file the change adds. `git diff HEAD` holds none of an untracked file's contents, and
its status entry is only `?? <path>`, which an edit leaves the same. So fixing what a refusal names
inside the change's folder (its `intent.md`, `spec.md`, `plan.md`, `checks.md` or `notes.md`)
changes nothing in the print, and the reading ejects the change though its cause is gone. The way
on the refusal gives, "fix what it says in its worktree, then rerun /sdlc-factory:land", can't work
for any refusal whose cause is in those files.

Met twice: on 2026-12-23, 537 was left out of its train after its `spec.md` placeholders were
fixed, and it had to land in a train of its own; and in issue #530, a change refused at `commit`
for an intent with no `serves:` line was ejected after the line was added.

## Outcome

- After a refusal, an edit to any untracked file in the change's worktree (its folder's files
  above all) changes the print, so the next `factory.py train` reading retries the step that
  refused instead of naming `eject`.
- A rewrite of the change's `runs/` (every refusal rewrites `runs/land-step.md`) still leaves the
  print as it was, so a refusal with nothing fixed is still an `eject` naming it (R8's test holds).
- A test in `tests/test_train.py` refuses a change, edits a file inside its uncommitted folder, and
  reads the train again: it fails on today's print and passes with the fix. The two 400 tests on
  the print (`test_a_refusal_records_its_worktree_print`,
  `test_a_refusal_with_nothing_changed_stays_an_eject_naming_it`) pass unchanged.
- **Moves O3:** a change whose refusal was fixed where the refusal said takes no second train and no
  ejection: one rerun of `/sdlc-factory:land` lands it.

## Adds or removes

It patches what the print reads: the contents of each untracked file `_status_entries()` already
lists (it runs with `--untracked-files=all`), `runs/` still left out. Nothing underneath would do
it instead: the folder is untracked by design until `commit` (the change's branch never carries it
early), so the print has to read those files itself. No new rule, refusal or key.

## Affected

- **Area:** the factory's landing train.
- **Files & components:** `plugins/factory/scripts/train.py` (`_worktree_print()`),
  `tests/test_train.py`.
- **Downstream:** the train's own reading, through `failed_print`; the person rerunning
  `/sdlc-factory:land` after a refusal. A print stored by a train already under way, from before
  the fix, compares unequal once, which retries that step: the step's own checks re-check its
  cause, so the cost is one extra attempt, never a wrong landing.
- **Contracts:** none of the policy doc's invariants; `train.py` is a `[review] sensitive` path.

## Constraints

- A refusal with nothing changed must still eject (400 R8), so the change's `runs/` stays out of
  the print.
- The print stays a pure read: no `git add`, no index change, nothing written in the worktree.
- A file git lists but that can't be read (gone between status and read) leaves the print None,
  as an unreadable `HEAD` or diff does today, which R11 already reads as nothing to compare.
- AGENTS.md's `## Architecture` section is at its 400-line cap: the change adds no net lines there.

## Open questions

- Should an untracked file outside the change's folder (a stray) be hashed by contents too, or
  only by its path as today? The Approach hashes every untracked file's contents, since a stray a
  refusal names (an untracked file `ship` refuses) is fixed the same way.

## Approach

In `_worktree_print()`, after the status entries and the diff, read each entry whose code is `??`
and whose path isn't under the change's `runs/`, in the sorted order the entries already use, and
add its path and its bytes to the digest (`f"{path}\0"`, then the bytes, then `\0`). An entry that
is a directory or a link is hashed by what `os.readlink` or its path gives, never followed. An
`OSError` reading one returns None. Extend its docstring to say untracked files are read by
contents. Add a test beside `test_a_refusal_records_its_worktree_print`: refuse a change, edit its
folder's `intent.md`, and check the stored print differs and the next reading is not `eject`; and
one that rewrites `runs/land-step.md` alone still prints the same.
