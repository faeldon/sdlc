---
id: 318
slug: evidence-park-leftovers
tier: 1
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T01:00Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-08-4, 2026-12-07-34]
depends_on:
serves: [O6]
origin: self
---

# 318 — A symlinked checkout path is marked by its leading part, a park's notes drop control characters, and a tampered note stays unvouched

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three small leftovers in the factory's evidence and park readers:

- `_through_links()` (`plugins/factory/scripts/factory.py`, and its copy in
  `scripts/factory_records.py`) resolves a whole path to decide whether it reaches the main
  checkout through a symlink. It so follows symlinks inside the checkout too: when the checkout is
  reached through a link and the file is itself a link out of it (as `.venv/bin/python` usually
  is), the path is left unmarked, and a correct citation of it is refused with "the session never
  ran it", while the same citation after a direct run is accepted. 305's Outcome said the checkout
  is marked whether it is reached directly or through a symlink (2026-12-08-4).
- A park's `- NOTE:` lines (`runs/parked.md`, read by `plugins/factory/scripts/parking.py` and by
  core's copy) keep their control characters; nothing shows them today, but whatever does later
  should drop them, as `read_park()` already does for the resource and holder (2026-12-07-34).
- No test catches `_note_unrecorded()` (`plugins/factory/scripts/evidence.py`) re-vouching a
  `runs/unrecorded` note that still holds another reply's line after one of its lines was deleted:
  loosening `bool(old) and not lines` to `bool(old)` passes every test (nit 2026-12-08-2).

## Outcome

- `_through_links()` and its copy mark only the leading part of a path that resolves to the main
  checkout as `<path-to-clone>`, keeping the rest as written, so a linked path to an in-checkout
  symlink that points outside is marked; a test fails without it, and the two copies stay pinned.
- A park's `NOTE` lines are read with control characters dropped, in both readers, as the
  resource and holder are; a test shows it.
- A test writes a two-line `runs/unrecorded` note, deletes one line, records a third reply's run
  and asserts the note stays unvouched; it fails if the condition is loosened.
- Every other citation, park and note reads as today.
- **Moves O6:** a factory run's own records are read as written, so a correct citation is never
  refused and a tampered note is never trusted.

## Affected

- **Area:** the factory's evidence check and park records, and core's copies of their readers
- **Files & components:** `plugins/factory/scripts/factory.py`, `scripts/factory_records.py`,
  `plugins/factory/scripts/parking.py`, tests (`tests/test_evidence_record.py`, the evidence and
  park tests, `tests/test_modules.py`'s pins)
- **Downstream:** every factory run's evidence check; `status`, the board and close through core's
  copies
- **Contracts:** core's copies of `factory.py`'s parsing live in `scripts/factory_records.py` and
  are pinned by `tests/test_modules.py`; `factory_records.py` stays pure

## Constraints

- A path that doesn't reach the main checkout stays as written; a citation that should be refused
  still is.
- Both copies change together, so their pins hold.

## Open questions

- None.

## Approach

In `_through_links()`, walk the path's leading components and resolve only as far as the first
prefix that resolves to the main checkout, replacing that prefix with `<path-to-clone>` and
keeping the rest as written; mirror it in `factory_records.py`'s copy, and test a linked path to
an in-checkout symlink that points outside. Strip control characters from `NOTE` lines where
`read_park()` and core's copy read them, as for the resource and holder. Add the two-line
tampered-note test for `_note_unrecorded()`. Run the gate.

Nits taken in: 2026-12-08-2.
