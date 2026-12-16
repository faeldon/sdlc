---
id: 405
slug: landing-honours-the-base-ignore
tier: 1
impact: patch
stage: shipped
created: 2026-12-16
opened: 2026-12-16T12:26Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-15-7
depends_on:
serves: [O3]
origin: self
closes: [382]
fixes: [2026-12-15-7]
---

# 405 — A landing's untracked check honours the base branch's ignore rules

## Problem

A landing's slow gate wrote about 54 MB of generated output into a change's worktree (#382). The
base branch's `.gitignore` ignores that folder, but the change's branch predates the line, so git
in the worktree reports the files as untracked. The train's next `stack` then refused the change
with "uncommitted outside the change's folder": the landing's own gate made the files that blocked
it. The checks that read the worktree before a step (`_dirty()` in `_amend_record()`, and
`_untracked_outside()` before `commit`, in `plugins/factory/scripts/landing.py`) go by the
branch's ignore rules alone. A file the base branch ignores can never land anyway, yet it stops the
train and needs the person to clear it by hand.

## Outcome

- Before `commit`, `stack` and the record's amend, a path outside the change's folder that the
  base branch's ignore rules ignore is left out of the untracked and dirty checks: it neither
  refuses the step nor gets staged. It stays in the worktree untouched; the landing deletes
  nothing.
- A path the base branch doesn't ignore is refused exactly as today.
- A test builds a branch whose `.gitignore` predates a line the base added, writes an untracked
  file under that path in the change's worktree, and shows `stack` and `commit` go on; the same
  file under a path the base doesn't ignore is still refused.
- `./check.sh` passes.
- **Moves O3:** a landing's own gate output no longer stops its train.

## Affected

- **Area:** the factory's landing.
- **Files & components:** `plugins/factory/scripts/landing.py` (`_dirty()`,
  `_untracked_outside()` and their callers), `tests/test_land.py` or `tests/test_train.py`, and
  the land skill's or README's account of what a landing refuses, if it names the untracked check.
- **Downstream:** every factory landing, by hand or by autopilot.
- **Contracts:** `landing.py` is on `[review] sensitive`; the landing commits only through
  `sdlc`'s own `ship` and `close`; git calls get `git_env()`; nothing reads the base branch's
  files but by git reads of the base's tree.

## Constraints

- The base branch's rules are read from the base's committed tree, never from the change's
  worktree, so a change can't widen its own exemption.
- No file is deleted or cleaned: a path left out is only not counted.
- A tracked file stays a tracked edit, whatever any ignore rule says.

## Open questions

- Should the base's nested `.gitignore` files count, or only the root one? The builder reads what
  git itself would apply on the base's tree and says which in `plan.md`.

## Approach

Read the base branch's ignore rules from its tree (its `.gitignore` files, by `git show
<base>:<path>`, or `git check-ignore` run against a temporary copy of them) once per step, and
filter the paths `_dirty()` and `_untracked_outside()` return through them before refusing or
staging. Keep the refusal's wording for whatever is left. Pin it with a scratch repo where the
base adds an ignore line after the change branched.
