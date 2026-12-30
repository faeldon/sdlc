---
id: 690
slug: release-and-record-landings-in-their-own-modules
tier: 1
impact: none
stage: shipped
created: 2026-12-30
opened: 2026-12-30T12:08Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-16
depends_on:
serves: [O5]
origin: self
---

# 690 — A release's and a record's landing each have a module of their own

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`scripts/closing.py` is 6,402 lines, up from 4,374 at the start of the last retrospective's window,
and every edit to it is reviewed at full depth. It holds five ways of landing: a change's local
merge, its pull request, its direct landing, a release's pull request and a record's (a
retrospective's, a setup refresh's or a register move's). 2026-12-30-16 asks for each behind one
interface in its own module, as 553 did for the register.

Read at `4bb6f11d`, the five are not alike:

- **A release's and a record's landing are separate code already.** They are lines 4497 to 6150,
  about 1,650. Each uses the same 17 or so names from the rest of the file, neither uses the other,
  and nothing else in `closing.py` calls either.
- **A change's three ways are one tangle.** The pull request's code calls back into the rest about
  190 times, and the direct landing and the pull request call each other. The local merge's steps
  are run by the other two.
- **No code ever picks one of the five.** The register has two interchangeable backends, and
  `register_of()` picks one. A release, a record and a change are each landed by their own command,
  so a common type would have no caller.

What this is worth: a smaller file to read and review. It isn't worth fewer escapes: the four the
entry counts name the factory's `train.py`, `landing.py` and `autopilot.py`, none `closing.py`.

- **Moves O5:** a review of a release's or a record's landing reads a file of under 1,000 lines, and
  a review of a change's landing reads 1,650 fewer.

## Outcome

- A release's landing is in `scripts/land_release.py` and a record's in `scripts/land_record.py`,
  each loaded by path as `closing.py` is. `closing.py` keeps what every way shares and holds no
  copy or alias of what moved.
- No behaviour changes: every moved function, class and constant is the same code but for the
  prefix that names where a shared helper lives, shown by comparing the old file with the new ones
  by machine, comments and docstrings included. No test's expected value changes.
- `[review] sensitive` names both files, and each rule the tests hold `closing.py` to (who may push,
  the 100-line cap, no name defined twice, the lifecycle tables' readers) holds the new files too.
  Each is shown to bite on a fault planted in one of them.
- A new test fails when code in `scripts/` names something a module bound to `sdlc.py` doesn't have
  (`sdlc.closing._nope`), which no check catches today.
- A release or a record proposed by the code before this change is finished by the code after it.
- `./check.sh` passes, and so do CI's Linux and Windows jobs.

## Adds or removes

It adds two files and no new idea: no class, registry or common entry name. It removes about 1,650
lines from `closing.py`, and `of_a_record()`, a test helper that tells a record's functions from a
release's only because both sit in one file.

## Affected

- **Area:** landing: a release's and a record's pull request.
- **Files & components:** `scripts/closing.py`, `scripts/land_release.py` and
  `scripts/land_record.py` (new), `scripts/sdlc.py` (the loaders and the calls), `scripts/retro.py`,
  `.sdlc/config.toml` (`[review] sensitive`), `AGENTS.md`, `docs/CONTRIBUTING.md`, and the tests that
  name `closing.py` or patch a moved name: `tests/test_modules.py`, `tests/test_skills.py`,
  `tests/test_sdlc.py`, `tests/test_work_folder.py`, `tests/test_windows.py`,
  `tests/test_feature_map.py`, `tests/test_factory_depth.py`, the lifecycle tests, and the release,
  record, setup and register move tests.
- **Downstream:** none for a host: the commands, their reports and the state files are the same.
- **Contracts:** the core's two git pushes stay in `closing.py`, with the callers
  `tests/test_skills.py` names. The main lock is one module's state, so every way reaches it as
  `sdlc.closing._main_lock()` and no module loads `closing.py` a second time.

## Constraints

- A pure move. Something that looks wrong in the moved code stays as it is and is filed.
- A guard keyed to the file name `closing.py` is widened in this same change: the 100-line cap reads
  that file alone, so it would go quiet rather than fail.
- The new files sit directly in `scripts/`, not in a folder below it: the board's watch reads only
  that folder's own files.

## Open questions

## Approach

**The move.** Lines 4497 to 5251 go to `land_release.py` and 5252 to 6150 to `land_record.py`,
bodies as they are. A name that stays in `closing.py` becomes `sdlc.closing.<name>`, the form
`retro.py` and `pull_review.py` use. `sdlc.py` gets a loader for each beside `_load_closing()`, run
when it loads, and its calls and `retro.py`'s are repointed. Entry names stay: `_release_pr()`,
`_leave_proposal()`, `_record_pr()`, `_leave_record()`, `_record_clause()`.

**The interface is written down, not built.** What the entries already do is said once, in
`closing.py`'s docstring: an entry takes its holder, goes one step on (or, with `check_only`, says
what the step is), prints one report and gives the exit code, or gives None when the landing is
local, having made no commit, push or pull request. Each new file's docstring says only what is its
own.

**The tests.** Give each new module the rows `closing.py` and the register's modules have in
`tests/test_modules.py`, and add both to every list of scripts the other tests keep. Repoint each
stand-in that patches a moved name, the ones whose name is in a variable included. Compare the
collected test ids before and after: only additions and what replaces `of_a_record()` differ.

**The proof of the move** is a script of the build's own, run and shown in its report rather than
kept in the suite: each top-level name of the old file is in exactly one new place, its syntax tree
equal once the prefixes are taken off, and its comments equal too. The new code finishing an old
proposal is shown by loading the state the old code wrote.

**What stays, and what follows.** A change's pull request, its direct landing and its local merge
stay in `closing.py`. The first two are a second change, filed as a seed through this one's
`notes.md` with what this reading found: keep `_through_pr()`, `_save()`, `_forget_proposal()`,
`proposed_entry()`, `adopt_proposal()`, `_drops_apart()` and `drop_clause()` in `closing.py`, which
leaves it one call into the pull request's module. The local merge isn't worth a file: it is about
420 lines, and they belong beside the lock and the steps they run. A direct landing's `--check` also
leaves out the `register` step its run takes when the register is on GitHub issues
(`_check_direct()`, `_finish_direct()`): that is noted to be filed as a bug, and not changed here.
