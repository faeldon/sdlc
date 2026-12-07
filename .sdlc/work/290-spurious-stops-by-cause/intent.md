---
id: 290
slug: spurious-stops-by-cause
tier: 2
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T02:42Z
updated: 2026-12-07
shipped: 2026-12-07
idea: [2026-11-22-42, 2026-12-07-5]
depends_on:
serves: [O3, O6]
origin: self
---

# 290 — The factory's spurious stops are counted by cause, and the commonest, the behaviour brief's `cat`, goes

## Problem

The retrospective of 2026-12-07 counted 1.39 spurious stops per factory change (58 at build, 13 at
landing, across 36 of 51 changes): each a mend, a reply the script couldn't accept as written,
costing 70 paid runs and $11.69. But `retro` reads them from `runs/mended`, whose lines are only
`<role> <round>` (`factory.py`'s `agent` writes them; `mended()` there and
`factory_records.py`'s reader parse them with exact patterns), so no one can say which cause each
stop had: a missing `## Evidence`, a cited command the session never ran, a cited run with no
exit or a red one, verdict or decision lines that disagree, an arbiter answer the script couldn't
read (2026-11-22-42). The Autonomy and Cost insights both asked for that split before anything
else is cut.

One cause is already plain (2026-12-07-5): `plugins/factory/agents/reviewer-behaviour.md` tells
the behaviour reviewer to "run `cat .sdlc/work/NNN-slug/build/round-N.gate.md` in a shell and cite
it", beside 278's "a file you read with the Read tool is no command". A reviewer that reads the
record with Read then cites the `cat` the brief named; 287's did on 2026-12-07 and cost a mend.

## Outcome

- Each mend and reask the factory files records its cause, one of a fixed set the script names
  from the stop it mends (evidence missing, a citation never run, a run with no exit, a red run,
  verdict lines, decision lines, arbiter answers, other), in a form `mended()`, `reasked()` and
  `factory_records.py`'s reader still read, a record from before (no cause) read as `unknown`.
- `retro`'s `autonomy.spurious_stops` gains `by_cause` (and by role), so the next retrospective
  names the commonest cause with its count.
- The behaviour reviewer's brief no longer names a `cat` of the gate record to cite: it names the
  record in prose only; a test fails if the brief invites the citation again.
- Tests: a mend filed for each cause records it; an old line reads as `unknown`; `retro` counts by
  cause; the pinned copies agree.
- **Moves O3:** the stops that need no one are the ones the next change removes, by count.
- **Moves O6:** a factory run stops its person only for what needs them.
