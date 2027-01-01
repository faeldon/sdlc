---
id: 817
slug: a-landing-records-what-made-it-ask
tier: 2
impact: patch
stage: shipped
created: 2027-01-01
opened: 2027-01-01T08:26Z
updated: 2027-01-01
shipped: 2027-01-01
idea: [2027-01-01-8, 2027-01-01-12]
depends_on:
serves: [O6, O3]
origin: self
---

# 817 — A landing records what made it ask, and drops the git reads it never uses

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

**Nobody can say what stops a landing from approving itself.** A batch with no risk signal lands
without asking, and none has: 0 of the 51 changes in the retrospective of 2027-01-01's window, and
0 of the 141 in the one before. `land_signals()` in `plugins/factory/scripts/landing.py` works out
each change's signals, and already sorts them into fixed kinds (`SIGNAL_KINDS`). The landing's
question shows them, and then they are gone: the change's commit says who approved it (`by=`) and
how it was gated (`gate=`), never what made it ask. So no retrospective can name the commonest
signal, or say whether it earns the stop it costs the person.

**The landing asks git for answers it doesn't use.** It works out which paths a change touches when
nothing reads them, or when it already has them:

- `train --begin` does it for every ready change, through `parking.ready()`, and begin reads neither
  the paths nor the overlaps.
- `_behind_base()` does it however little the base branch has moved, and its answer is used only for a
  change at least `[land] behind` commits behind.
- `change_entry()` works out the same parts of a change twice, once inside `land_signals()`.

The survey of 2027-01-01 put this at about seven git calls for each change landed, and about 5,800
of the 628,808 processes the test suite starts.

## Outcome

- Each change a landing takes carries, in the repo's history, the kinds of signal that were raised
  for it when its landing was approved. A change with none says so, which is not the same as a
  change whose landing recorded nothing.
- Only the kinds are recorded, in fixed words: never a path, a decision's text or an issue's.
- The retrospective counts, over its window, how many landed changes each kind was raised for, and
  how many changes would have had nothing left to ask as kinds are removed one after another, the
  one that clears the most first. Landings from before this change are counted as unrecorded, never
  as clear.
- `train --begin` no longer works out any change's paths, a change is compared with its base only
  once it is far enough behind for the landing to say so (`[land] behind`), and one change's parts
  are worked out once for each check.
- Nothing about a landing's decision changes: the same signals are raised, in the same words, and
  every reading that names an unreviewed edit still asks git itself.
- The tests' limits on git calls are lowered to what the landing now makes, so the reads can't creep
  back.
- **Moves O6:** the next retrospective can name the signal that stops the most landings, and propose
  removing it or say what it caught.
- **Moves O3:** nothing by itself. It gives the figures a later change needs to drop a stop that
  isn't earning its place.

## Adds or removes

It adds one recorded fact to a landing, and one count to the retrospective's report. Nothing
recorded today can stand in for it: the signals depend on the change's folder, the base branch and
the machine's records as they were at the question, and the folder's state at that moment isn't
kept. The kinds themselves are already worked out, so no new judgement is added.

It removes git reads, and adds no store of answers in their place.

## Affected

- **Area:** the factory's landing, the metrics a landing's commit carries, and the retrospective.
- **Files & components:** `plugins/factory/scripts/landing.py`, `train.py`, `parking.py`;
  `scripts/metrics.py`, `scripts/retro.py`; `templates/retro.md` if the report gains a line of its
  own there; their tests and docs.
- **Downstream:** every host with the factory enabled gets the recorded kinds on its landings and the
  count in its retrospectives. The change records may read them too.
- **Contracts:** the trailer contract in `scripts/metrics.py`'s docstring, which is extended and never
  redefined; `[review] sensitive`, which names `landing.py` and `train.py`; `irreversible`, if
  `templates/` is edited.

## Constraints

- No signal is added, dropped, reworded or reordered, and `clear` means what it means today.
- No reading of the working tree is kept between checks (`tests/test_train.py` pins this).
- A reading that can't be recorded never stops a landing: it is left unrecorded, with why.
- What a landing records must hold for each way of landing: directly, through a pull request, in a
  train or alone, approved by the person, by itself or by autopilot.
- Nothing recorded names a host, a path or a person.

## Open questions

- ~~When are the kinds taken: as the question the person answered showed them, or as the change is
  committed? The two can differ, since answering the question settles some of them.~~ Resolved: as
  the landing's question showed them, or autopilot's own `land-check` read them, never at the commit
  (R1 to R4).
- ~~Where are they written: a new field on the `Sdlc-Landed` line, or a line of its own?~~ Resolved:
  a field, `signals=`, before `gate=`, written and rewritten with `by=` (R5, R6).
- ~~A change added to a train under way, and a landing approved by itself or by autopilot, was never
  in a question. What does each record?~~ Resolved: a change added mid-train or approved by itself
  records `none`, since a signal refuses it; autopilot records its own reading (R3 to R5).
- ~~A batch lands together, so one change's signal makes the whole batch ask. Does the count need
  the batch as well as the change?~~ Resolved: no: the count is by change, and a batch figure is
  left out (R9).
- ~~Some kinds are raised together for the same reason, as an assumed default raises both `open` and
  `assumed`. How does the running count treat those, when removing either one alone clears
  nothing?~~ Resolved: when no single kind clears another change, the pair that clears the most is
  removed as one step (R9).
- ~~A host's `[land] probe` runs between the two readings of a change's parts and may edit the tree.
  Are the parts read again after a probe has run?~~ Resolved: yes, only when a probe ran (R13).
