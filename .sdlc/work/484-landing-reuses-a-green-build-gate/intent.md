---
id: 484
slug: landing-reuses-a-green-build-gate
tier: 2
impact: minor
stage: shipped
created: 2026-12-20
opened: 2026-12-20T02:10Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-19
depends_on:
serves: [O5]
origin: self
---

# 484 — A landing reuses a change's green build gate when the base moved by the register alone

## Problem

Every landing runs the base branch's `[commands] check` once at the train's tip (`gate <NNN>
--land`, the `gate` step of `RUN_STEPS` in `plugins/factory/scripts/landing.py`), even when the
change's last build gate already passed on the same tree and the base has moved since only by
register entries. A train of one pays the same gate as a train of five, so the person holds ready
changes back to land them together: over the 124 changes closed from 2026-12-11 to 2026-12-20,
46 waited for their train mates, a median 36 minutes each and up to 12% of all lead time. Landing
each alone instead would have cost about 30% more gate time (about 124 landing gates against 85),
and a landing gate takes the machine's slots ahead of every build (`queue_order()`), so 11% of the
builds' slot waiting fell while one ran. Yet 40 of those 124 changes would have met a base that
moved by nothing but the register between their build's start and their being ready, had each
landed when ready: their landing gate would have tested what their build gate already passed.

The train already knows this rule between closes: `register_only()` rebases a change past a move
of the register alone with no new gate or review, because the gate tests a tree and the register
changes nothing it reads. It isn't applied before the first gate.

Where a build round ran `[commands] round_check` rather than `check` (this repo's `./check.sh
--round` leaves out the slow scratch-repo tests of `test_train.py`, `test_land.py` and
`test_retro.py` unless the round touches their code), the landing gate is the first run of what
the round left out, and the config's own comment promises it: "The landing still runs `check`, so
nothing lands less checked."

## Outcome

A train whose tip change's last build gate passed `[commands] check` on the tree as it stands, on
a base that has since moved by the register alone, with no conflict resolved while stacking and no
`[commands] build` due, closes with no landing gate run: `train --run`'s JSON and the change's
`runs/land-train.md` say the gate was reused and cite the build gate's record, which the records
ledger vouches for, and the change's commit says so too. Where that build gate ran `round_check`,
the landing still runs what the round check left out, never less than `check` in all, and the run
says which. Any other train gates its tip as today. A test shows each case: reused, reused with
the remainder run, and gated because the base moved by code, a conflict was resolved, a build was
due, or the record isn't vouched.

Whether the reuse earns its place is measurable later, from history alone. Each landed change's
commit records how its landing was gated, as a new field on the `Sdlc-Landed` trailer (`gate=` its
own `full`, `reused` or `rest`, or `train` when an earlier gate at the train's tip covered it),
extending the metrics contract and never redefining it; a commit from before has none, read as
unknown, never as a gate. The retrospective's gate figures count the landings each way beside the
landing gates run and their seconds, and how many trains were of one change, so a later
retrospective can say how often the reuse fired, the gate time it saved, and whether changes
started landing alone sooner (their ready-to-land wait) once it did.

## Adds or removes

It adds one rule to the landing's gate step, a reuse of a record the factory already writes and
vouches for, beside `register_only()`'s existing reuse between closes. Removing the landing gate
outright would land changes whose base moved by code untested together, and, where rounds run
`round_check`, land tests no gate ever ran; removing `round_check` would give back the 160 s a
round it saves. Neither does the job.

## Affected

- **Area:** the factory's landing train.
- **Files & components:** `plugins/factory/scripts/landing.py` (the train reading's `gate` step,
  `register_only()`, the tip's records), `plugins/factory/scripts/factory.py` (the gate record and
  its `Scope:` line, `vouched()`), possibly a new `[commands]` key naming what a round check
  leaves out, `scripts/factory_records.py` where core reads a landing gate record,
  `scripts/metrics.py` (the `Sdlc-Landed` trailer's new field) and `scripts/retro.py` (the gate
  figures), the land
  skill's question and `plugins/factory/README.md`, `docs/REFERENCE.md`.
- **Downstream:** every host that lands through `/sdlc-factory:land`; the retrospective's gate
  figures (`land` gate counts and seconds) and the board's landing step, which read the records a
  landing leaves.
- **Contracts:** the land skill's WAIT (its question says `gated once at the tip`, which this
  makes conditional); `[review] sensitive` (`landing.py`); the metrics trailer format (extended,
  never redefined); the records ledger (a reused gate is
  read as a verdict only while vouched); "nothing lands less checked" in this repo's config.

## Constraints

- Nothing lands less checked than `[commands] check` on its final tree, or on a tree differing
  from the one checked only in the register.
- A reused gate rests only on a vouched record of a passing `check` (or `round_check` plus its
  remainder) on the change's tree as it stands; a record written in a worktree, or one the ledger
  doesn't vouch, is never reused.
- A resolved conflict, a base moved by anything but the register, or a due `[commands] build`
  always gates, as today.
- A host's config with no new key behaves as it does today, but for the reuse itself.

## Open questions

- ~~How does a host say what its `round_check` leaves out, so the landing can run only that? A new
  `[commands]` key (`land_rest`, say), or no reuse at all when the last round gate ran
  `round_check`?~~ Resolved: a new `[commands] land_rest`, run with the round's `SDLC_CHANGED`
  (checked by digest); without it a round-scope gate is never reused (spec R4, R7).
- ~~Does the reuse also apply to a train's tip when its earlier changes were gated as one (a train
  of several whose every change's build gate is reusable), or only to a train of one?~~ Resolved:
  only a change alone on the base, since the tree comparison never matches a stack (spec R2, R5).
- ~~Which build gate counts: the newest passing round gate, a patch round's gate, or only a gate
  with no later edit to the tree (`Tree: unchanged`)?~~ Resolved: the newest vouched round or patch
  attempt on the matching tree, a PASS with `Tree: unchanged` on the base's current command (spec R2).
- ~~How does the landing's question word it, since it now says `gated once at the tip`?~~
  Resolved: a constant beside `BEHIND_SAID`, named whenever the batch is gated (spec R9).
