---
id: 638
slug: board-track-after-a-mend
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T14:25Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-26
depends_on:
serves: [O6]
origin: self
closes: [637]
fixes: [2026-12-27-26]
---

# 638 — The board shows a decide after a mend, and a builder acting on an answer

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A factory card whose builder raised a blocking decision right after a mend shows no step track at
all (bug 2026-12-27-26, issue #637). `runs/step.md` holds `STEP: decide`, `AFTER: mend`, an empty
`ROUND:`; `board.py`'s `_progress()` places a paused step by `AT.get(after)`, and `AT` has no `mend`
key, so `at` is `None` and the card gets `progress: null`: no build › gate › review strip, no round,
no elapsed time, while a sibling change shows its full track.

Then, while `factory.py agent NNN --task decided --decision Dn` (or `--task direct`) runs on the
person's answer, nothing moves `step.md` off `decide`, so the card still reads as paused on the
person, `next` saying to wait for its decision, though the builder is at work. A running mend has
its own track (`sdlc.mend_running()`, `_mend_progress()`, 233); a running `decided` or `direct`
builder has none. The person asked whether the change was building at all.

## Outcome

- A `decide` (or any step in `PAUSES`) recorded after a `mend` is placed where the mended role sits,
  as `_mend_progress()` places a mend: the builder's at `build` in round 1 and `rework` after, an
  arbiter's or approver's at `MEND_AT`, a reviewer's at `review`; shown paused, with its round (from
  `built` when `ROUND:` is empty).
- While a `decided` or `direct` builder runs, the card shows the builder's step current, labelled
  for what it is doing (`decided D12`, `directed`), with its elapsed time, and its `next` says the
  builder is acting on the person's answer; once its report lands, the next reading takes over as
  today.
- No other card's track or `next` changes.

## Approach

- `_progress()`: when the paused step's `after` is `mend`, place it at the step the mended role
  sits at, sharing one helper with `_mend_progress()` so the two can't drift; the role comes from the
  stop's record or, failing that, the builder.
- A running `decided` or `direct` agent: `factory.py agent --task decided` and `--task direct`
  record their step as they start, as `--task mend` records `STEP: mend` with `SINCE:` (233), and
  `run_records` reads it the way `mending()` does, its deadline the agent's own timeout; the board
  places it at the builder's step, current, with elapsed time, and `needs_of()`/`column()` read it as
  building, not as waiting on the person. If the agent already writes something a reader can use for
  this, use that instead of a new record, and say so.
- Tests in `tests/test_board.py`: a fixture with `STEP: decide`, `AFTER: mend` and a builder round
  report gets a non-null `progress`, the builder's step `paused`, its round set; the same run with a
  live `decided` builder gets that step `current` with `elapsed` set; each fails against today's
  code. A test that a `decide` after `build` still shows as before.

## Affected

- **Area:** the board's factory cards, and `status`'s line for a change being decided.
- **Files & components:** `scripts/board.py` (`_progress()`, `_mend_progress()`, `AT`/`MEND_AT`),
  `scripts/run_records.py` (the step record's readers), `scripts/sdlc.py` (`mend_running()`,
  `needs_of()`, `column()` if they read the new record), `plugins/factory/scripts/factory.py`
  (`agent --task decided`/`direct` recording their step), their tests.
- **Downstream:** anyone watching a factory run on the board or in `/sdlc:status`.
- **Contracts:** the board writes nothing and builds every node with `textContent`; `factory.py`
  and `sdlc.py` read each other's files through pinned copies (`run_records.py` is the one reader
  of a run's records, loaded by both); `step.md` is written over by every `verdicts --record`.

## Constraints

- The board still writes nothing; any new record is written by `factory.py agent`, the one place
  that starts the session.
- A step record the board doesn't know still gives no track, never a wrong one.

## Open questions
