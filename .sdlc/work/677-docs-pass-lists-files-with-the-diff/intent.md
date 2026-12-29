---
id: 677
slug: docs-pass-lists-files-with-the-diff
tier: 1
impact: none
stage: shipped
created: 2026-12-29
opened: 2026-12-29T14:30Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-29-10
depends_on: [672, 673, 675]
serves: [O5]
origin: self
---

# 677 — Fold the docs pass's file listing into the shared diff reading

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Since 671, `preflight` and `ship` read a change's diff once (`_change_diff()`) and hand it to each
part. One part still asks git on its own: `_docs_applies()` lists every file in the change's
checkout (`ls-files --cached --others --exclude-standard`) to find the listed docs, once in each
`preflight` and `ship`, whenever no changed path is itself a listed doc. It answers another
question than the diff's, so 671 left it and carried it forward as this seed.

The cost is one git process a command, and it sits beside a reading that already lists the
checkout's untracked files (`changed_paths()`), so the untracked half is asked twice.

## Outcome

- One `preflight` or `ship` asks git for the checkout's files at most once, and never lists the
  untracked files twice.
- The docs pass gives the same answer as before for every diff: same `applies`, same `why`.
- `pull_review.py`, which hands `_docs_applies()` its own file list, and `factory.py`'s copy of
  the rule, `docs_review()`, behave as before.

- **Moves O5:** a ship or a preflight starts one git process fewer.

## Adds or removes

It adds nothing a person sees. It removes a git call, or moves it into the reading the command
already makes. Removing something underneath may do instead: the pass only needs the files that
match the listed doc patterns, so asking git for those alone, or not at all where the diff
already settles the answer, could replace the full listing.

## Affected

- **Area:** ship's passes report.
- **Files & components:** `scripts/sdlc.py` (`_docs_applies()`, `_passes_report()`,
  `_change_diff()` or `changed_paths()`), and the tests that count a command's git calls.
- **Downstream:** none: the report's keys and words are unchanged.
- **Contracts:** `_docs_applies()` and `factory.py`'s `docs_review()` stay copies of one rule
  (`tests/test_factory_docs.py`); `changed_paths()`'s return shape, which other callers read.

## Constraints

- The answer never changes: a doc that names a changed path still makes the docs pass apply,
  an untracked doc included.
- `changed_paths()` keeps its shape for its other callers.
- 672 and 673 are open on `scripts/sdlc.py`; this touches other functions.

## Open questions

- None.

## Approach

Let the command's one reading carry what the docs pass needs. The smallest form: `_passes_report()`
already holds `found`, whose rows include every untracked path, so `_docs_applies()` is handed the
untracked paths from it and asks git only for the tracked files (`ls-files --cached`), or only for
those under the listed doc patterns. If the builder finds the listing can go altogether, by
testing each listed pattern against the checkout on disk, that is better still, provided ignored
files stay out as `--exclude-standard` keeps them. A test pins the git calls one `preflight`
makes on a tests-only diff, and the existing docs-pass tests pin the answer. Files:
`scripts/sdlc.py` and its tests.
