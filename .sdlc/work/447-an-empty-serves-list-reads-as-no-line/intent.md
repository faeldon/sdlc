---
id: 447
slug: an-empty-serves-list-reads-as-no-line
tier: 1
impact: patch
stage: shipped
created: 2026-12-18
opened: 2026-12-18T11:13Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-16
depends_on:
serves: [O3]
origin: host
fixes: [2026-12-18-16]
---

# 447 — An empty `serves: []` list reads as no `serves:` line

## Problem

An intent whose `serves:` line is an empty list (`serves: []`, or a bare `serves:`) is read as a
problem: `serves_errors()` (`scripts/sdlc.py`) returns `serves: empty; name the outcomes this
serves from the product doc, or none`. So `vet` reports it, and `needs_of()` puts every problem
first at any stage. The board and `status` therefore list a change that is only building under
Needs you, with `needs you: fix its 1 problem`, while its card says `now: build`. It happened in
a host: a change built by the factory, whose intent an agent drafted by hand with `serves: []` to
mean "no outcome", sat under Needs you for its whole build (2026-12-18-16).

Agents write `[]` because it is the natural way to say "nothing" in YAML, and the intent skill's
`serves: none` is easy to miss. Since 410 the plugin reads a *missing* line as serving no outcome
(`unlinked` in `retro`), with no problem while building, and ship and close still ask for the
outcome before landing (`artifact_gaps()`'s `serves: missing` gap). An empty list says the same
thing, but it is read three other ways today:
- `serves_errors()` calls it an error;
- `artifact_gaps()` passes it to `serves_errors()` rather than reporting it as missing;
- `retro`'s outcome coverage (`scripts/retro.py`) counts it neither as `unlinked` (`serves is
  None`) nor as `none`.

Without a product doc, `serves: []` is also refused as `serves: set, but there is no product
doc`, though it names nothing.

## Outcome

- An intent's `serves: []`, or a bare `serves:` with no value, is read everywhere exactly as an
  intent with no `serves:` line:
  - `vet` reports no problem for it, with or without a product doc;
  - the board and `status` show the change in the column its stage gives, not under Needs you;
  - `retro` counts it under `unlinked`.
- Ship's, sync's and close's output check still refuses it before landing with the missing
  line's gap (`serves: missing, and the repo has a product doc`, naming intent's step), as for no
  line. So the person still chooses an outcome or `none` before anything lands, and `[]` is
  never taken as their `none`.
- `serves: none`, a list of outcomes, an unknown id and `none` mixed with outcomes read as they
  do today.
- Tests pin each case: `[]` and a bare `serves:` with and without a product doc, in `vet`, in
  `needs_of()` through a building change's record, in `artifact_gaps()`, and in `retro`'s
  `unlinked`.
- **Moves O3:** a building change goes under Needs you only for what it needs from the person
  now, never for how an agent spelled "no outcome".

## Adds or removes

It removes a problem, the `serves: empty` error, rather than adding a special case. One reader
makes an empty list the same as an absent line, so every caller sees one shape. The other fix,
teaching agents to write `none`, would leave the trap in place for the next agent or person who
writes `[]`.

## Affected

- **Area:** how core reads an intent's frontmatter.
- **Files & components:** `scripts/sdlc.py` (`serves_errors()`, the `rec["serves"]` readers, and
  `artifact_gaps()`), `scripts/retro.py` if it reads the line on its own, `tests/`. The factory's
  `serving_clause()` (`plugins/factory/scripts/factory.py`) already words `[]` as `serving no
  outcome`: check that it still agrees.
- **Downstream:** the board, `status`, `vet --strict`, ship's, sync's and close's output checks,
  and `retro`'s outcome coverage, in every host.
- **Contracts:** frontmatter is read as text, never through YAML (`frontmatter_list()`). The
  meaning of an existing frontmatter key changes only for a value that was refused until now, so
  nothing a host has landed reads differently.

## Constraints

- `serves: none` stays the only way to record "serves no outcome" as the person's decision. `[]`
  must never be counted as `none`.
- Ship, sync and close still refuse an intent with no real `serves:` answer when the repo has a
  product doc.

## Open questions

- None.

## Approach

Read `serves:` once, through one helper (`serves_of(text)`, say) that returns None for a missing
line, an empty list or a bare key, and the values otherwise. Use it wherever `sdlc.py` reads the
line today: the change record's `rec["serves"]` (both readers) and `artifact_gaps()`. Then
`serves_errors()` and the gap's `serves is None` check need no case of their own, and
`serves_errors()` loses its `if not serves` branch. Make `retro.py` read the line the same way,
if it doesn't already through the record. Add the tests the Outcome names next to the existing
`serves:` tests, and check that the factory's `serving_clause()` still words `[]` as `serving no
outcome`.
