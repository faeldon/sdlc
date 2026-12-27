---
id: 623
slug: newest-notes-and-ready-at-begin
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T03:24Z
updated: 2026-12-27
shipped: 2026-12-27
idea:
depends_on:
serves: [O2]
origin: self
---

# 623 — An issues register shows its newest notes, and an addition's ready-at-begin test reads as meant

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two nits the last landing filed, each small and each in a file a landed change just edited:

- **2026-12-27-7 (from 621): `view()` keeps the first notes comment, not the newest.**
  `scripts/register_github.py`'s `view()` walks an issue's comments oldest first and keeps a
  trusted member's notes for an entry with `out["notes"].setdefault(...)`, so once newer notes are
  posted for the same entry, `notes()` (and so `entries --notes`) on an issues register still
  shows the oldest. 621's `post_notes()` reads every notes comment (`_notes_posted()`), so its
  rerun check isn't fooled, but every reader of `view()["notes"]` is.
- **2026-12-27-8 (from 604): an addition's ready-at-begin test reads wrongly.**
  `plugins/factory/scripts/train.py`'s addition check has
  `if name in state.get("ready_at_begin") or []:`, which Python reads as
  `(name in state.get("ready_at_begin")) or []`. It is safe today only because `_no_additions()`
  runs first and guarantees a list; a later edit that drops that guard makes it raise `TypeError`
  on a train whose state has no `ready_at_begin`.

- **Moves O2:** an issues register's notes read as last written, not as first written.

## Outcome

- `view()` keeps, for each entry, the newest notes comment a trusted member wrote (the last in its
  oldest-first walk), so `notes()` returns the newest text. A test posts two notes comments for one
  entry and reads back the second; it fails with today's `setdefault`.
- The addition check reads `name in (state.get("ready_at_begin") or [])`. A test drives an addition
  on a train state with no `ready_at_begin` and gets the check's own answer, not a `TypeError`.
- `./check.sh` passes.

## Adds or removes

It adds nothing: one assignment replaces a `setdefault`, and a pair of parentheses makes the
existing test read as written.

## Affected

- **Area:** the GitHub issues register, and the factory's landing train.
- **Files & components:** `scripts/register_github.py` (`view()`),
  `plugins/factory/scripts/train.py` (the addition check), `tests/test_register_github.py`,
  `tests/test_train.py`.
- **Downstream:** `entries --notes` and the spec-writer's notes on an issues register; a train's
  additions.
- **Contracts:** none: no record format, trailer or lifecycle changes.

## Constraints

- Only a trusted member's notes count, as today; an outsider's newer comment never replaces them.
- 621's `post_notes()` rerun check keeps reading every notes comment.

## Open questions

## Approach

In `scripts/register_github.py`'s `view()`, assign `out["notes"][m.group(2)] = {...}` for each
trusted notes comment instead of `setdefault`, so the last in the oldest-first walk wins; its
docstring says `notes` holds each entry's newest. In `plugins/factory/scripts/train.py`, wrap the
default: `name in (state.get("ready_at_begin") or [])`. Add a test for each in
`tests/test_register_github.py` and `tests/test_train.py`.

Nits taken in: 2026-12-27-7, 2026-12-27-8.
