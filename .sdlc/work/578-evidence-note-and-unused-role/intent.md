---
id: 578
slug: evidence-note-and-unused-role
tier: 1
impact: none
stage: shipped
created: 2026-12-25
opened: 2026-12-25T14:03Z
updated: 2026-12-25
shipped: 2026-12-25
idea:
depends_on:
serves: [O7]
origin: self
---

# 578 — The evidence record's note says who is checked, and `_wrong()` drops its unused role

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two leftovers of 563-behaviour-evidence-by-what-ran, filed as nits when it landed, both in
`plugins/factory/scripts/evidence.py`:

- `evidence._wrong()` keeps a `role` parameter it no longer reads, now that its `RUNS_THE_CHANGE`
  branch is gone, and its one caller in `_judged()` still passes it (2026-12-25-9).
- `EVIDENCE_NOTE`, the header every new evidence record starts with, still says "A reply's
  `## Evidence` cites commands; the script checks each against this record's last run of it". Since
  563 that holds for the builder's and the resolver's replies alone: a behaviour reviewer's record
  is judged by itself, by what it ran, and its reply's citations are not checked against it
  (2026-12-25-10). A person reading a behaviour record's header is told something false about it.

## Outcome

- `_wrong()` takes `(text, run)`, and `_judged()` calls it so; nothing else changes in what it
  returns.
- `EVIDENCE_NOTE` says that a builder's or a resolver's reply cites commands the script checks
  against the record's last run of each, and that a behaviour reviewer's record is judged alone, by
  what it ran. The rest of the note (written from the session's stream, never edited, `land`
  refuses a record it didn't write) stays as it is.
- Every evidence test passes unchanged but for a test that pins the note's words, and
  `./check.sh` is green.
- **Moves O7:** the evidence module says what it does, with no dead parameter and no header that
  misdescribes a third of the records it starts.

## Adds or removes

It removes a dead parameter and corrects one sentence; it adds nothing.

## Affected

- **Area:** the factory's evidence records.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`_wrong()`, `_judged()`,
  `EVIDENCE_NOTE`), and a test in the evidence tests if one pins the note's text.
- **Downstream:** the header of evidence records written after this lands; records already written
  keep theirs, and no reader parses the note.
- **Contracts:** none: `EVIDENCE_NOTE` is listed in `tests/test_modules.py`'s names and keeps its
  name.

## Constraints

- No change to how any citation is judged: the problems `evidence_problems()` and
  `never_ran_findings()` give are the same for the same reply and record.
- The note stays one constant, written the same into every record.

## Open questions

## Approach

In `evidence.py`, drop `role` from `_wrong()`'s signature and from its call in `_judged()`
(`_judged()` keeps its own `role`, which it still reads for `RUNS_THE_CHANGE`). Reword
`EVIDENCE_NOTE`'s middle sentence to: a builder's or a resolver's reply cites commands in its
`## Evidence`, and the script checks each against this record's last run of it; a behaviour
reviewer's record is judged alone, by what it ran. Run the evidence and module tests, then
`./check.sh`.

Nits taken in: 2026-12-25-9, 2026-12-25-10.
