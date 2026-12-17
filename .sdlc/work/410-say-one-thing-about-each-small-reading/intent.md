---
id: 410
slug: say-one-thing-about-each-small-reading
tier: 2
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-16T22:24Z
updated: 2026-12-17
shipped: 2026-12-17
idea: [2026-12-15-18, 2026-12-12-5]
depends_on:
serves: [O3]
origin: self
closes: [389]
fixes: [2026-12-15-18]
---

# 410 — A missing serves: line, the tracker's refusal and a command written message-first each read one way

## Problem

Three small places read or word something two ways, so a person is told one thing and then
another.

**A missing `serves:` line is "serving no outcome" at the question, then a problem (2026-12-15-18,
#389).** With a product doc, an intent with no `serves:` line is worded "serving no outcome" by
`factory.py`'s `serving_clause()` (line ~11034), the same as `serves: none`, so the person approves
that. Then `sdlc.py`'s `serves_errors()` (line ~1296) reports "serves: missing; name the outcomes
this serves from the product doc, or none" for the open change, under both Problems and Needs you,
and the board moves a running change to Needs you for a format problem the question never
mentioned. The bug proposes reading a missing line as `none` everywhere, keeping the empty, mixed,
unknown-outcome and no-product-doc checks; the other way is for the question to say the line is
missing.

**The GitHub tracker's refusal names a retired key (2026-12-12-5).** `scripts/trackers/github.py`
(line ~280) refuses an issue number a local folder holds with "Keep `ids = "local"` until those
are archived", but `[archive]` no longer has an `ids` key (it is `ids_from`), so the advice can't
be followed.

**A command written message-first isn't counted as a command (nit 2026-12-15-1).**
`scripts/metrics.py`'s `COMMAND_RE` (line ~292) matches only an entry that starts with
`<command-name>`. A slash command recorded with `<command-message>` first isn't counted as one, and
its tags may be counted as the person's words in the metrics.

## Outcome

- A change whose intent has no `serves:` line is described the same way by `start`'s question,
  `status`, `vet` and the board: either everywhere as serving no outcome, or everywhere as missing
  the line, with the question saying so before the yes. The spec chooses which, and says how a
  host's existing intents and retrospectives read either way.
- The GitHub tracker's refusal names the key a host can set today.
- `COMMAND_RE` counts a slash command whether `<command-name>` or `<command-message>` comes
  first, and the message's tags are never counted as the person's words.
- Tests pin each.
- `./check.sh` passes.
- **Moves O3:** a running change isn't moved to Needs you for something its yes already covered.

## Affected

- **Area:** core's reading of intents and transcripts, the factory's question, a tracker's text.
- **Files & components:** `scripts/sdlc.py` (`serves_errors()`, and what `status`, `vet` and the
  board read from it), `plugins/factory/scripts/factory.py` (`serving_clause()`),
  `scripts/trackers/github.py` (the refusal's words), `scripts/metrics.py` (`COMMAND_RE`), the
  intent and build skills if they say the line is required, and their tests.
- **Downstream:** hosts with a product doc (their intents' `serves:` lines, the retrospective's
  outcome figures), the board, metrics read from transcripts.
- **Contracts:** `scripts/trackers/` is on `[review] sensitive`; an existing frontmatter key's
  meaning is a Tier 2 matter (SDLC.md); metrics' event list and trailer format are a contract to
  extend, never redefine; a tracker never reads `.sdlc/`.

## Constraints

- The empty, mixed, unknown-outcome and no-product-doc `serves:` checks keep working.
- No trailer's format changes.
- The tracker's refusal still refuses the same calls; only its words change.

## Open questions

- ~~Read a missing `serves:` as `none` everywhere, or have the question say it's missing? Which
  reads a host's existing history and retrospectives more truly?~~ Resolved: an open change with
  no line reads as serving no outcome at the question, in `status`, `vet` and the board (spec
  R1–R4); `retro` keeps it in `unlinked`, apart from `none`, so history reads as it did (R5).
- ~~Does the intent or build skill still need to require the line, or only propose it?~~ Resolved:
  neither requires it today; only setup's Step 6 and `drafts.md` call it required, and R7 fixes
  both.
