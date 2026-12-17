---
id: 413
slug: core-reads-from-one-place
tier: 1
impact: none
stage: shipped
created: 2026-12-17
opened: 2026-12-16T22:35Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-14-15
depends_on:
serves: [O2]
origin: self
fixes: [2026-12-14-15]
---

# 413 — Core reads the base and the git common dir from one place, and tests ignore the person's global git files

## Problem

Three places read something from the wrong place, or the long way round:

- **`sdlc.py context` takes its default base from the change's own config (2026-12-14-15).**
  `cmd_context()` (`scripts/sdlc.py`, near line 12265) sets `base = base or
  load_config(root)[0]["git"]["base"]`, reading the config of whatever checkout it's given. Run
  from a change's worktree, the change's own `[git] base` picks what the context-doc list is diffed
  against, though 367 made every other command take the base from the main checkout
  (`load_config(main_root(root))`, as at lines 3000–3056 and 7153). A change that edits its own
  `[git] base` would steer ship's context pass.
- **Two modules read the git common dir themselves (nit 2026-12-15-13).** `closing.py`'s
  `_lock_path()` (line ~106) and `board.py` (line ~242) each run `git rev-parse --git-common-dir`
  rather than `sdlc.git_common_dir()` (line ~917), which 385 made the one reader, memoised. Two
  copies of the same read can drift, and each costs a git process the memo would spare.
- **Tests still read the person's global git ignore and attributes files (nit 2026-12-13-9).**
  `tests/conftest.py` (line ~28) blanks `GIT_CONFIG_GLOBAL`, but git still reads its default
  global ignore and attributes files (`$XDG_CONFIG_HOME/git/ignore` and `attributes`, else
  `~/.config/git/…`). A person's global ignore could change a test's `git status` or `git add`,
  which the intent of 353 meant to rule out.

## Outcome

- `sdlc.py context` takes its default base from the main checkout's config, as the other commands
  do; a test runs it from a worktree whose config names another base and shows the diff is taken
  against the main checkout's.
- `closing.py`'s lock path and `board.py` get the git common dir from `sdlc.git_common_dir()`, with
  the same result as today, including `_lock_path()`'s fallback outside git.
- The test fixture sets `core.excludesFile` and `core.attributesFile` to empty files in the config
  it writes, so a global ignore or attributes file never reaches a test; a test shows a pattern in
  a fake global ignore doesn't hide a file.
- `./check.sh` passes.
- **Moves O2:** a change can't steer its own context review by editing its config.

## Affected

- **Area:** core's config and git reads, and the test harness.
- **Files & components:** `scripts/sdlc.py` (`cmd_context()`), `scripts/closing.py`
  (`_lock_path()`), `scripts/board.py`, `tests/conftest.py`, and tests beside each.
- **Downstream:** `/sdlc:ship`'s context pass; close's lock; the board; every test.
- **Contracts:** `scripts/closing.py` is on `[review] sensitive`, and its lock is close's;
  `closing.py` and `board.py` call what they share as `sdlc.<name>`; the main checkout's config is
  the one a change can't steer (367).

## Constraints

- The lock file's path is unchanged, in git and outside it.
- No test's assertion is loosened.

## Open questions

None.

## Approach

In `cmd_context()`, default the base from `load_config(main_root(root))`, as 367's commands do.
In `_lock_path()` and `board.py`'s read, call `sdlc.git_common_dir(home)` and keep the existing
fallback when it returns None. In `tests/conftest.py`'s fixture, write empty ignore and attributes
files and point `core.excludesFile` and `core.attributesFile` at them in the config it writes. Add a
test for each.

Nits taken in: 2026-12-15-13, 2026-12-13-9.
