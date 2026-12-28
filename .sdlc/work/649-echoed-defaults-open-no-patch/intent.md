---
id: 649
slug: echoed-defaults-open-no-patch
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T02:39Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-14
depends_on:
serves: [O6]
origin: self
---

# 649 — A reviewer's default that echoes the builder's opens no patch round

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When the person confirms a default a reviewer or the approver raised, `unbuilt_answers()`
(`plugins/factory/scripts/factory.py`) reads it as `kept` and unbuilt unless a later builder round
says `- BUILT: D<n>` for it, so `ask --answered` says `rebuild` and a patch round opens. A builder's
own default is never read that way: its code already is the default. But a reviewer often raises a
default only to restate one of the builder's, already built: 594's D2 (code round 1) opens
"(builder's D1, still open)", and 588's D3 (code round 1) opens "D1 is already open in
`decisions.md`" and agrees with it. Each was confirmed as is, and each opened a patch round that
changed no code: 588 patch-1 ($3.54) and 594 patch-1 ($2.88), each with a gate and a landing review
after it. Of 25 patch rounds in 556-644, 4 answered a default, and these 2 built nothing.

## Outcome

- A decided default raised by a role other than the builder, kept or confirmed, whose text names
  a ledger line the builder raised (`D<m>`, the builder's `default` line, not itself an answer the
  build doesn't follow), is built whenever that builder line is: `unbuilt_answers()` leaves it
  out, so `ask --answered` says `ship` for a ledger like 594's and 588's.
- A reviewer's or approver's default that names no builder line, or names one whose answer changed
  what was built, reads as today: unbuilt until a builder round says `- BUILT:` for it.
- A changed answer to such a line (an alternative chosen, or words typed) still reads unbuilt.
- Tests fail without it: 594's two lines, confirmed, read built; 588's D3, confirmed, reads built;
  a reviewer default naming no line still reads `kept`; one naming a builder line answered with an
  alternative still reads unbuilt; one naming a line raised by another reviewer still reads `kept`.

## Adds or removes

Adds one reading rule to `unbuilt_answers()`. Reading every reviewer default as built was turned
down: a reviewer may default to something the build doesn't do yet (218), which is why kept
reviewer defaults count at all. Asking reviewers not to restate a builder's line was turned down
too: the restatement carries their agreement, which the person reads.

## Affected

- **Area:** the factory's ledger reading (`ask --answered`'s `next`, `land-check`'s `unbuilt`
  signal, `start`'s patch round), all through `unbuilt_answers()`.
- **Files & components:** `plugins/factory/scripts/factory.py` (`unbuilt_answers()`), its tests
  in `plugins/factory/tests/`, and the decide skill's account of `unbuilt` if its words go false.
- **Downstream:** the person, who sees `ship` where they saw `rebuild`; the landing, which no longer
  shows these as `unbuilt`.
- **Contracts:** no agent answers a decision; a line the person changed is never read as built.

## Constraints

- A ledger from before this change reads the same, but for the lines this rule now reads built.
- The rule is read from the ledger and the reports on disk alone, as `unbuilt_answers()` is.

## Open questions

- How is a builder line named? Recommended, not decided: a `D<m>` in the line's text, before its
  first ` → `, that names a `builder round <N>` default in the same ledger; a superseded builder
  line (`→ superseded by D<k>`) is followed to the line that supersedes it.

## Approach

Test-first, with 594's and 588's ledger lines as fixtures, read from their `Close` commits'
parents. In `unbuilt_answers()`, before appending a `kept` line, look for `D<m>` ids in its text;
when one names a builder-raised `default` line of this ledger that `unbuilt_answers()` itself would
not list (a builder default kept, confirmed or settled, or one built after its raise), skip it as
built. Keep the change inside `unbuilt_answers()` or one helper beside it, and check the decide
skill's `rebuild` paragraph still says what the code does.
