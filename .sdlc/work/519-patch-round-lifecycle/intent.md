---
id: 519
slug: patch-round-lifecycle
tier: 2
impact: patch
stage: shipped
created: 2026-12-22
opened: 2026-12-21T22:54Z
updated: 2026-12-22
shipped: 2026-12-22
idea: [2026-12-22-6, 2026-12-22-5]
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-22-6]
---

# 519 — A patch round's states are declared once, and every reader of them, the landing first, handles each

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A patch round has three states, which `factory.patch_state()` (`plugins/factory/scripts/factory.py`)
reads from the change's records: `running` (a vouched `build/patch-<k>.ask.md` with no done or stop
record), `done` and `stopped`, or none. Nothing declares them, or what may happen in each, so every
reader decides for itself which ones it asks about, and two of them leave `running` out:

- **The landing (bug 2026-12-22-6).** `unbuilt_signals()` in `plugins/factory/scripts/landing.py`
  stops counting a landing review's kept lines (`kept_at_landing()`) as `unbuilt` as soon as any
  patch round names that landing round, and it counts a patch round only once it has `stopped`. So
  from `factory.py patch NNN` until the round is done, `land-check` shows the change with no
  `unbuilt` signal. A landing could commit its worktree mid-edit, or before the fix, and under
  `land.auto` a change with no other signal would come up clear and land with no question. It
  happened with 516: `land-check 516 518`, run while 516's patch round 1 builder was editing, gave
  no unbuilt or patching signal. The carried-fix check beside it already does it right: it clears
  only once a patch round naming the fix is vouched `done`. At 516's next landing the question also
  didn't flag the patch round's paths as unreviewed, though round 1 ran no review (70 lines, no
  sensitive path).
- **`status`'s Landing line (seed 2026-12-22-5).** For a change a train put back, `_close_line()`
  in `scripts/sdlc.py` still says `→ /sdlc-factory:land NNN` while a patch round runs on it. 516's
  R16 fixed the board's next step (`board.next_action()`) alone; `status` builds its line apart.

The readers that do handle `running` (the board's row, `status`'s needs line, the factory's own
`agent` and `patch_round.py`) each do it by hand, so the next reader written can leave it out the
same way, and no test would notice.

## Outcome

- While a patch round on a change is `running`, `land-check` gives that change an `unbuilt` signal
  naming the round and that it is still running, so the batch is never `clear`, `land.auto` never
  lands it unasked, and the question tells the person to wait for the round. The landing review's
  kept lines stay `unbuilt` until a patch round naming that landing round is vouched `done`, as the
  carried fix already does; a `stopped` round still gives its own signal.
- `status`'s Landing line for a put-back change says a patch round is running while one is, and
  names `/sdlc-factory:land NNN` again once it is done.
- The patch round's lifecycle is declared once, beside `patch_state()`: its states, each
  transition as from, to and the command that makes it (`patch` opens it `running`;
  `patch-verdicts --record` ends it `done` or `stopped`), and the guard it puts on landing (a
  change lands only while its patch round is none or `done`). State is still read from the records,
  never stored.
- Tests enforce the declaration: every reader of a patch round's state (the landing's signals,
  `status`, the board, the factory's own) is given a fixture in each declared state and checked for
  what it says; each declared transition is made by running its command on a fixture in its from
  state, and the reader then says the to state; and `land-check` is checked to give a signal in
  each state the landing guard refuses. A state added to the declaration and left out of a reader
  fails the gate.
- Whether the landing should flag a patch round's paths as unreviewed when the round ran no review
  is answered in the spec, and built if it should.
- `./check.sh` passes.
- **Moves O6:** a factory change with a patch round in flight is never landed as if it were done, so
  `land.auto` stays something the person can leave on.

## Adds or removes

Adds a signal for a running patch round, a narrower clearing rule for kept lines, a `running` case
in `status`'s Landing line, and one small declaration of the patch round's states, transitions and
landing guard with the tests that hold the readers to it. Removing something underneath wouldn't do
it: the readers' separate checks are the cause, and the declaration is what lets one test cover
them all. It adds no engine and no stored state: the records stay the one source of the state.

## Affected

- **Area:** the factory's patch round and landing; `status`.
- **Files & components:** `plugins/factory/scripts/landing.py` (`unbuilt_signals()`,
  `land_signals()`), `plugins/factory/scripts/factory.py` (`patch_state()` and the declaration),
  `scripts/sdlc.py` (`_close_line()`), `scripts/run_records.py` where its pinned copy of the patch
  state reader lives, tests.
- **Downstream:** the person at the landing's question, `land.auto` and autopilot (which lands only
  a clear batch), `status`, the board.
- **Contracts:** the landing's WAIT approves itself only when no change carries a signal; a run's
  records are parsed in `run_records.py` alone; `sdlc.py` and `factory.py` never import each other,
  so a declaration both read is pinned or lives in `run_records.py`.

## Constraints

- State stays derived from the records ledger's vouched files: no new stored state field.
- `landing.py` is `[review] sensitive`; the change keeps every existing signal's words, adding only.
- A patch round's `running` state is never shown as a landing stop or a failure: it is a wait.

## Open questions

- ~~Should the landing flag a patch round's changed paths as unreviewed when the round ran no review
  under the patch review threshold, or is that by design?~~ Resolved: it should, and already does at
  `stage: test`; spec R5 adds the missing case, a change a train put back.
- ~~Where does the declaration live so that `sdlc.py`'s readers can be tested against it without
  importing `factory.py`: in `run_records.py`, or as pinned copies?~~ Resolved: in `run_records.py`,
  which both scripts load (spec R9).
- ~~Is a running patch round its own signal kind in `SIGNAL_KINDS`, or an `unbuilt` one?~~ Resolved:
  `unbuilt`, which autopilot already holds (spec R1, R6).
