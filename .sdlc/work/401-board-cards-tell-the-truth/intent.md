---
id: 401
slug: board-cards-tell-the-truth
tier: 1
impact: patch
stage: shipped
created: 2026-12-16
opened: 2026-12-16T11:33Z
updated: 2026-12-16
shipped: 2026-12-16
idea: [2026-12-15-10, 2026-12-08-33, 2026-12-08-32]
depends_on:
serves: [O3]
origin: self
closes: [379]
fixes: [2026-12-15-10, 2026-12-08-33, 2026-12-08-32]
---

# 401 — The board's cards say what the person must do when a landing loop isn't running, an upgraded run drafts its spec, or a cost file won't decode

## Problem

Three cards on the board (`scripts/board.py`, read by `/sdlc:dashboard`) say something false, or
fail to say anything, about where a change stands.

**A train whose loop isn't running stays under Landing (2026-12-15-10, #379).** `train --run`
records a stop in the change's `runs/land-step.md` only for the stops `_run_plan()` builds
(`"record": True`). Its other stops (a landing command that refuses, git's lock held through every
try, a refused push, `train --cancel`, a `train` reading that refuses) and a loop that was killed
leave `land-step.md` at the last step it took, e.g. `STEP: commit`. `factory_records.landing()`
then reads the landing as in flight, `column()` keeps the card under Landing, and
`_mark_unattended()` only drops its `unattended` mark because no process holds the train's run lock.
The card looks like a train at work while nothing is running and the next step is the person's.

**An upgraded run's card points to the hand-written spec (2026-12-08-33).** A Tier 1 factory run
the person upgraded to Tier 2 goes back to `stage: plan` with `build/round-<P>.upgraded.md`, and
the factory's spec-writer drafts its spec. `next_action()` still returns `/sdlc:spec` for a Tier 2
at `stage: plan` (`scripts/board.py:1028`) whenever `_spec_progress()` doesn't name a draft in
progress, which sends the person to write by hand a spec the factory run is drafting.

**One bad byte in a cost file takes the card down (2026-12-08-32).** `factory_records.cost()`
reads `runs/costs.jsonl` with a strict `read_text(encoding="utf-8")` and no `try`
(`scripts/factory_records.py:885`), so a byte that won't decode raises `UnicodeDecodeError` out of
`card_reading()` instead of counting the line as unknown, as a line that won't parse already is.

## Outcome

- A train card whose `runs/land-step.md` names a step in flight while no process holds the train's
  run lock goes under Needs you, saying the landing loop isn't running and that rerunning
  `/sdlc-factory:land` takes it from its last step; with the lock held it stays under Landing,
  marked unattended, as today. A stop the loop recorded reads as it does today. `/sdlc:status`
  puts the change in the same section the board does.
- An upgraded factory run at `stage: plan` never shows `next: /sdlc:spec`; its next step names
  the factory run (`/sdlc-factory:build NNN`) that drafts the spec.
- A `runs/costs.jsonl` holding a byte that won't decode yields a cost with that line counted as
  unknown, and its card reads; the factory's own `run_cost()` reads the file the same way, the
  pinned pair kept in step.
- Tests cover each: no lock with an in-flight step (Needs you), the lock held (Landing,
  unattended), an upgraded run's next step, and a cost file with an undecodable byte.
- `./check.sh` passes.
- **Moves O3:** a landing that stopped is seen as stopped, so the person isn't left waiting on a
  loop that isn't running.

## Affected

- **Area:** the board and `status`'s reading of factory records; no factory step changes.
- **Files & components:** `scripts/board.py` (`_mark_unattended()`, `next_action()`,
  `_spec_progress()`'s docstring), `scripts/sdlc.py` (`column()` and the run-lock try, if `status`
  shares it), `scripts/factory_records.py` (`cost()`, `landing()`),
  `plugins/factory/scripts/factory.py` (`run_cost()`, only to keep the pinned copy in step), and
  their tests (`tests/test_board.py`, `tests/test_modules.py`, the `status` tests).
- **Downstream:** the person reading the board or `/sdlc:status` while the factory runs.
- **Contracts:** the board writes nothing and opens the train's run lock read-only, never creating
  it (AGENTS.md, *The board*); `column()` is the one rule both the board and `status` sort by;
  core's copies of a factory record's parsing live in `factory_records.py` alone, pinned by tests.

## Constraints

- The board and `status` stay read-only: no new file written, and the lock is only tried as
  `train_run_held()` tries it today.
- No change to `plugins/factory/scripts/landing.py` or what the loop records: the fix reads what
  is already there.
- A short window where no loop runs yet (between `train --begin` and `train --run`, or a resumed
  step the skill takes before the loop) may read as Needs you; that is accepted, not hidden.

## Open questions

- Should `status` try the run lock too, so its section matches the board's, or should the board
  alone mark it and `status` keep its current section? The Approach proposes sharing it.

## Approach

In `scripts/sdlc.py`, give `column()` (or the entry it reads) a `loop_idle` fact: a train card
(`progress` of kind `land` with a `train` place) whose landing is in flight while the train's run
lock is free goes under Needs you, with a next step saying the landing loop isn't running and
`/sdlc-factory:land` resumes it. Move the read-only lock try `board.py`'s `train_run_held()` makes
to where `status` can share it, tried once a reading and only when such a card exists, and keep
`_mark_unattended()` for the held case. In `next_action()`, return the factory run's step for an
upgraded run (`factory_records.upgraded_build()`'s marker, or the `round-<P>.upgraded.md` file)
before the plain `/sdlc:spec`. In `factory_records.cost()` and `factory.py`'s `run_cost()`, read
with `errors="replace"` so an undecodable line is an unknown line, and keep the test that pins the
two. Add the one sentence to `_spec_progress()`'s docstring that a recheck reads
`waiting on you: spec draft` while it runs.

Nits taken in: 2026-12-08-34.
