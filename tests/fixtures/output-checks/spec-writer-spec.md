---
id: 042
slug: keep-drafts
kind: spec
created: 2026-10-17
updated: 2026-10-17
---

# 042 — Keep drafts · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Assumptions this rests on, each checked in the code: `drafts.save()` is the one writer of a draft,
and `drafts.load()` its one reader.

R1. **A draft survives a reload.** `drafts.save()` writes the draft to local storage on each
keystroke, and `drafts.load()` reads it back when the tab opens. A test in `tests/test_drafts.py`
saves a draft, reloads, and asserts the text.

R2. **An old draft goes.** A draft older than 30 days is removed when the tab opens:
- a test asserts a 31-day-old draft is gone;
- a test asserts a 29-day-old draft stays.

R3. **No second copy.** Saving twice keeps one draft, and the test asserting it fails if a second
row appears.

## Design

**One store, two callers.** `drafts.save()` and `drafts.load()` share one key per document. The
age check runs in `load()`, before the text is returned, so an expired draft is never shown.

## Contracts touched

- **Local storage only.** Nothing leaves the browser; the server is untouched.

## Alternatives rejected

- **Keep drafts forever.** Storage grows without bound.

## Verification

The gate runs the suite; healthy output is `tests/test_drafts.py` green.

The person's checks, which no gate runs:
- **On a phone.** Reload a tab with a draft on a phone; the draft is there.
