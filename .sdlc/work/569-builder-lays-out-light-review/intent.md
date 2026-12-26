---
id: 569
slug: builder-lays-out-light-review
tier: 2
impact: minor
stage: shipped
created: 2026-12-25
opened: 2026-12-25T09:35Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-24-3
depends_on:
serves: [O5]
origin: self
---

# 569 — Let the builder lay out its own review at light depth

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

At light depth the factory runs a fixed panel whatever the diff holds: `light_reviewers()` in
`plugins/factory/scripts/factory.py` takes `[light] reviewers` (default `code`), adds `behaviour` at
either tier and `test` at Tier 2, and `JOINING` adds `docs` when a path calls for it and `ui` and
`ux` on `[ui]`'s paths. A diff that only edits a skill's prose still gets a behaviour reviewer, and
one that only reworks a test still gets every reviewer its tier names.

Reviewers were the window's biggest cost after the builder. In the 2026-12-24 retrospective, Tier 2
runs counted behaviour 103, code 63, test 63, docs 59 and security 49. The defaults were set from
four light runs' landings (the factory README's *Why these defaults*), not from what each diff
needed. Escapes stand at 0.12 per change by report date, so there is room to spend less on review
where a diff needs less, as long as escapes are watched.

## Outcome

- At light depth, the builder's report names the reviewers its diff needs, each with a one-line
  reason, and the round runs those.
- The script keeps the floor: a diff touching a `[review] sensitive` path still runs the full depth,
  as today. It refuses a list that leaves out a reviewer a rule requires (`docs` when a doc could go
  false, `ui` and `ux` on `[ui]`'s paths, and any others the spec names), and adds each one back,
  saying why. A report that names no list runs today's panel.
- The run's question and the board say which reviewers a round ran, and that the builder chose
  them, so the person sees a lighter round as lighter.
- The retrospective's escape rate is the measure. The next retrospective compares light runs that
  chose their own panel with the fixed-panel window, and a rise puts the fixed panel back.
- **Moves O5:** fewer reviewer runs and agent minutes per light change.

## Adds or removes

It removes the fixed light panel's say over a diff that needs less, and adds a list in the builder's
report, which the script checks against the rules that already decide who joins (`light_reviewers()`,
`JOINING`, `risk_paths()`). Could removing something do the job instead? Not entirely. Cutting the
default panel to `code` alone would save as much, but it would drop behaviour from the diffs that
need it, which is the miss 125 showed. So the diff has to be read, and the question is who reads it.

## Affected

- **Area:** the factory's review rounds
- **Files & components:** `plugins/factory/scripts/factory.py` (`light_reviewers()`, `depth()`,
  `verdicts`, `start`'s question and details), `plugins/factory/agents/builder.md` (its report's
  shape), the factory README's *Why these defaults* and `[light]`, `scripts/run_records.py` if the
  report's new line is read there, `scripts/board.py` / `board.html` for which reviewers a round
  ran, the retrospective's landing-catch and escape figures, and their tests
- **Downstream:** every host on the factory with `[review] sensitive` set (only their light runs
  change), the retrospective's figures, and the board
- **Contracts:** the build skill's WAIT, whose details word the light panel ("code and behaviour
  review it in up to 2 rounds"): what its yes approves changes, so it is Tier 2. Agents that judge
  have no Write (unchanged). The builder doesn't review. `[light] reviewers` as a host set it:
  whether a host's choice still binds.

## Constraints

- A sensitive path's full depth never lightens, and a run never lightens once a round has run full
  (`depth()`'s `beyond`).
- No reviewer that a rule requires is ever left out on the builder's word.
- With no list, or a list the script can't read, the run is exactly today's.
- A host that set `[light] reviewers` keeps a floor it chose.

## Open questions

- ~~Should the builder choose at all?~~ Resolved: yes, but only to skip, above a floor the script
  holds, once per run, and shown at the question, the board, the landing and the retrospective; a
  script rule by diff kind can't tell a host's executable change from its paths (spec, *Alternatives
  rejected*).
- ~~Is `behaviour` part of the floor?~~ Resolved: no; the landing runs behaviour on every change, so
  a skipped build-round behaviour review moves a catch to the landing (spec, the floor).
- ~~Does `[light] reviewers`, when a host set it, stay the panel or become the floor?~~ Resolved:
  both at once: the host's list is the floor, so nothing is skippable (spec R4, R5).
- ~~Does a round that ran fewer reviewers need its own line in the retrospective?~~ Resolved: yes,
  `by_panel` beside `by_approval` (spec R15).
