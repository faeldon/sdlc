---
id: 368
slug: undone-wrapped-lines
tier: 1
impact: patch
stage: shipped
created: 2026-12-14
opened: 2026-12-13T23:23Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-12-1
depends_on:
serves: [O2]
origin: host
fixes: [2026-12-12-1]
---

# 368 — Read a wrapped `- UNDONE:` line's disposition, as a wrapped `- RECOVER:` is read

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`landing.read_proposals()` (`plugins/factory/scripts/landing.py`) reads the approver's
`decision.md` one line at a time against `factory.UNDONE_RE`, which needs an item's text, `→` and
its disposition on one line. An approver that wraps a long `- UNDONE:` item, its `→ seed:`,
`→ dropped:` or `→ bug:` on an indented continuation line, gets no proposal read for it.
`land_parts()` then falls back to the default disposition, a seed titled with the note's first
sentence, and the landing's question shows and files that instead of what the approver proposed.

Seen in a host: the approver proposed `→ dropped: <reason>` on a wrapped line, the landing showed
a seed, the person approved the batch as shown, and close filed a seed that had to be retired as
a duplicate. Both of that change's undone items were wrapped, and both fell back. `read_recover()`
already joins a `- RECOVER:` item's indented continuation lines; `- UNDONE:` items don't.

## Outcome

- A `- UNDONE:` item wrapped over indented continuation lines reads as the same item written on
  one line: its text and its disposition (`seed`, `dropped` or `bug`, with a bug's severity,
  paths and title) are what the approver wrote, and the landing shows and files that.
- An item on one line reads exactly as it does today.
- A continuation never swallows the next `- UNDONE:` or `- RECOVER:` line, nor a line at the
  item's own indent or shallower.
- **Moves O2:** what the approver decided for an undone note is what lands, so nothing it
  dropped comes back as a seed, and nothing it carried is filed under the wrong title.

## Approach

- In `landing.py`, give `read_proposals()` a join step like `read_recover()`'s: for a line that
  starts `- UNDONE:` (read through `factory.unwrapped()` as `read_recover()` reads its lines),
  take every following line indented deeper than it, blank lines skipped, stopping at a line at
  its indent or shallower or at another `- UNDONE:` or `- RECOVER:` line. Join them with single
  spaces, collapsing the whitespace, then match `factory.UNDONE_RE` on the joined text. Factor the
  continuation walk into one helper the two readers share, rather than a second copy.
- Keep `UNDONE_RE` as it is. The item's text the landing matches against `notes.md` is the joined
  text, so a wrapped item finds its note as a one-line one does; check how `land_parts()` matches
  a proposal to a note (exact text, or normalized) and make the joined text match the same way.
- `read_recover()` today stops at a line `UNDONE_RE` matches; with a wrapped `- UNDONE:` first
  line that no longer matches alone, make it stop at any line starting `- UNDONE:`.
- Look for any other reader of `- UNDONE:` lines (`factory_records.py`, `uncarried()`, the
  approver's checks in `factory.py`) and give it the same join, or say in the report why it needs
  none.
- Tests in `tests/` beside the existing `read_proposals()` and `read_recover()` tests: a wrapped
  seed, a wrapped dropped and a wrapped bug item (disposition on the second line, and the item's
  text itself split across lines), each read as its one-line twin; an item followed directly by
  another `- UNDONE:` and by a `- RECOVER:`; and `land-check` on a change whose `decision.md`
  wraps an item shows the approver's disposition, not the seed fallback.
- Say in the approver's agent doc (`plugins/factory/agents/approver.md`) that an item may wrap
  onto indented lines, so the format it is asked for matches what is read.
