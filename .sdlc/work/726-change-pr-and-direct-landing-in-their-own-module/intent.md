---
id: 726
slug: change-pr-and-direct-landing-in-their-own-module
tier: 1
impact: none
stage: shipped
created: 2026-12-30
opened: 2026-12-30T14:32Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-49
depends_on:
serves: [O5]  # proposed from 2026-12-30-49: O5 (Light footprint), as 690 served
origin: self  # proposed from 2026-12-30-49
---

# 726 — A change's pull request and direct landing have a module of their own

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

690 gave a release's and a record's landing a module each and left `scripts/closing.py` at 4,769
lines. It still holds two things: close itself (the local merge, the steps every close runs, the
main lock, the pushes), and a change's landing through a pull request, with the direct landing an
admin may choose there instead. A repo that lands locally runs none of the second part.

Read at `da54f06c`:

- **The second part comes away at one call.** 99 functions and constants, about 1,650 lines before
  the comments between them, are used only by each other, `cmd_close()`'s call of `_close_pr()` and
  `sdlc.py`'s of `cmd_pr_check()`.
- **It doesn't divide further.** The pull request and the direct landing call each other, so they
  move together or not at all.
- **About 525 lines beside it are shared and stay**: the remote's readers, the base's pull, the
  forced push and the proposal's record, which the release's and the record's landing, `sdlc.py` or
  the local close also use.

What this is worth: less to read and review. Of the 11 of the last 60 landed changes that edited
`closing.py`, 690 aside, 7 edited only one of the two parts. It isn't worth fewer escapes: no bug is
known to come from the two sharing a file.

- **Moves O5:** a review of a change's pull request landing reads a file of about 1,900 lines and
  not 4,769, and a review of close reads about 1,800 fewer.

## Outcome

- A change's pull request and its direct landing are in `scripts/land_change.py`, loaded by path as
  `land_release.py` and `land_record.py` are. `closing.py` keeps close, the lock, the pushes and what
  the ways share, and holds no copy or alias of what moved.
- No behaviour changes: every moved function and constant is the same code but for the prefix that
  names where a shared helper lives, shown by comparing the old file with the new ones by machine,
  comments and docstrings included. No test's expected value changes.
- `[review] sensitive` names the new file, and each rule the tests hold `closing.py` and 690's two
  modules to holds it too: who may push, the 100-line cap, no name defined twice, the lifecycle
  tables' readers. Each is shown to bite on a fault planted in it.
- A change proposed, or stopped partway through a direct landing, by the code before this change is
  finished by the code after it.
- `./check.sh` passes, and so do CI's Linux and Windows jobs.

## Adds or removes

It adds one file and no new idea: no class, registry or common entry name. It removes about 1,800
lines from `closing.py`.

## Affected

- **Area:** landing: a change's pull request and direct landing.
- **Files & components:** `scripts/closing.py`, `scripts/land_change.py` (new), `scripts/sdlc.py`
  (its loader and calls), `.sdlc/config.toml` (`[review] sensitive`), `AGENTS.md`,
  `docs/CONTRIBUTING.md`, and the tests that name `closing.py` or patch a moved name:
  `tests/test_modules.py`, `tests/test_skills.py`, `tests/test_windows.py`,
  `tests/test_feature_map.py`, `tests/test_factory_depth.py`, and the pull request, direct landing,
  deploy and lifecycle tests.
- **Downstream:** none for a host: the commands, their reports and the state files are the same.
- **Contracts:** both git pushes stay in `closing.py`, with the callers `tests/test_skills.py`
  names: `_push_direct()` and `_propose()` move, and reach them as `sdlc.closing.<name>`. The main
  lock stays one module's state.

## Constraints

- A pure move. Something that looks wrong in the moved code stays as it is and is filed; the direct
  landing's `--check` leaving out its `register` step is filed already, as 2026-12-30-50.
- A guard keyed to a list of files takes the new one in this same change, since it would go quiet
  rather than fail.

## Open questions

## Approach

**The move** follows 690's. `_close_pr()` and what only it, the direct landing and `cmd_pr_check()`
use go to `scripts/land_change.py`, bodies as they are; a name that stays becomes
`sdlc.closing.<name>`. `sdlc.py` gets a loader beside `_load_land_record()` and calls
`land_change.cmd_pr_check()`; `cmd_close()` calls `sdlc.land_change._close_pr()`, its one call into
the new file.

**What stays in `closing.py`** is what anything else uses: `_through_pr()`, `_save()`,
`_forget_proposal()`, `proposed_entry()`, `adopt_proposal()`, `_drops_apart()` and `drop_clause()`,
as the seed names them, and each shared reader and push the local close, `sdlc.py`,
`land_release.py` or `land_record.py` calls. Where the seed's list and the calls disagree, the calls
decide.

**The docs.** `closing.py`'s docstring keeps the contract of the ways of landing and points to the
new file; what is only the pull request's or the direct landing's moves to the new file's docstring.
`AGENTS.md` and `docs/CONTRIBUTING.md` name the new place where they name the old.

**The tests.** The new module gets the rows 690's two have in `tests/test_modules.py`, and joins
every list of scripts the other tests keep. Each stand-in that patches a moved name is repointed,
the ones whose name is in a variable included. The collected test ids before and after are compared:
only additions differ.

**The proof of the move** is a script of the build's own, run and shown in its report rather than
kept in the suite: each top-level name of the old file is in exactly one place, its syntax tree
equal once the prefixes are taken off, and its comments equal too. That the new code finishes an old
landing is shown by loading the state the old code wrote.
