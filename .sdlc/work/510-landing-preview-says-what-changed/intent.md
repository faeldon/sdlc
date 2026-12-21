---
id: 510
slug: landing-preview-says-what-changed
tier: 2
impact: patch
stage: shipped
created: 2026-12-21
opened: 2026-12-21T12:22Z
updated: 2026-12-21
shipped: 2026-12-21
idea: 2026-12-20-24
depends_on:
serves: [O3]
origin: host
---

# 510 — The landing's question leads with what changed since the last one shown

## Problem

`land-check`'s `shown` (`land_shown()` in `plugins/factory/scripts/landing.py`) is what the
landing's yes approves "as shown", and it goes in the dialog's preview. For a batch with checks,
undone notes, assumed decisions, the approver's notes and findings it runs past 150 lines, and the
build of the preview past 40 lines keeps only its approving part and points at the rest.

The question is often asked again for the same changes: after a patch round, after an ejection or
a put-back, after `leave one out`, after a person's step is done. Each time the person gets the
whole text again and rereads all of it to find the few lines that differ, or takes the yes on
trust. A supervisor in another repo now works around this by hand: it summarises what changed
since the last question and points to the full text. The plugin keeps no record of what it showed
last, so nothing can say what is new.

## Outcome

- When `land-check` is run for changes whose landing question was shown before, its output names
  what differs from the last `shown` for each change: lines added, lines gone, and changes that
  are new to the batch or left it. A change shown for the first time is all new.
- The dialog's preview leads with that difference, and the full `shown` is kept in a file the
  preview names, so the yes still approves the whole terms and the person can open them.
- A question shown for the first time reads as it does today.
- The record of what was shown lives where the landing's other state lives, is never committed,
  and is written only as the question is asked, never by a read-only `land-check` that asks
  nothing.
- A test runs `land-check` twice on a batch whose change gained a line between the runs and finds
  the difference named; `./check.sh` passes.

## Adds or removes

It adds one record (what the landing last showed, by change) and one field `land-check` gives.
Removing something instead was weighed: shortening `shown` itself would drop terms the yes
approves, which the WAIT rules forbid, and the 40-line cut already exists but cuts by position,
not by what is new. Nothing underneath can say "this changed" without a record of what was shown.

## Affected

- **Area:** the factory's landing question: `land-check`, `land_shown()`, and the land skill's
  Step 2, which builds the dialog.
- **Files & components:** `plugins/factory/scripts/landing.py`, `plugins/factory/skills/land/SKILL.md`,
  possibly `run_records.py` for the record's name, the factory README's landing section, tests.
- **Downstream:** the person at every landing; autopilot's landing, which approves itself only on a
  clear batch and shows no question, so it should be unaffected; the board, which reads the
  landing's records.
- **Contracts:** every WAIT shows what its yes approves as its preview, cut past 40 lines to its
  approving part naming where the rest is (`test_every_wait_names_its_preview`); `land-check` is a
  read-only reading run without a prompt; the git common dir holds the factory's state, never a
  tree.

## Constraints

- The yes approves exactly the full `shown`, as it does now: the difference is a way to read it,
  never a narrower approval.
- `land-check` stays read-only for every other caller; whatever writes the record runs only where
  the question is asked.
- Nothing about a landing question's wording changes for a first showing.

## Open questions

- ~~What a "same batch" is?~~ Resolved: keyed by change, with the last batch kept for "new to the
  batch" and "left the batch" (spec R3, R4).
- ~~Who writes the record?~~ Resolved: `land-check --asking`, run once at the start of the land
  skill's Step 2 (spec R2, R9).
- ~~By line or by part?~~ Resolved: by item, under its part's heading (spec R4).
- ~~Where the full text goes?~~ Resolved: the git common dir, beside the record (spec R2, R6).
- ~~Whether `details` gets the same treatment?~~ Resolved: no, only `shown`, through the new
  `preview` (spec R5).
