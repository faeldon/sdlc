---
id: 421
slug: unrun-guarded-and-shown-and-a-hold-kept-while-it-waits
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-17T09:37Z
updated: 2026-12-17
shipped: 2026-12-17
idea: [2026-12-17-15, 2026-12-17-16, 2026-12-11-17]
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-11-17]
---

# 421 — An unrun reply is guarded and shown as unrun, and reading a held change keeps its hold while it waits

## Problem

Three gaps, two left by 419 and one older bug, all in how the factory records and reads a run's state:

- **`runs/unrun` isn't watched (2026-12-17-15).** 419 records each reviewer reply whose commands
  were all refused for room in a vouched `runs/unrun`, and `verdicts` never counts such a reply.
  But `runs/unrun` isn't in `WATCHED` (`plugins/factory/scripts/factory.py`, line ~4695, beside
  `runs/unrecorded`), so a builder or resolver session that deleted it would let the unrun reply's
  verdict read, where the same edit to `runs/unrecorded` is a stop (`session_edits()`,
  `runs/edited.md`). A related nit: a `runs/unrun` deleted *after* the ledger vouched for it reads
  as no note at all, where an edit reads as `UNRUN_FORGED` (nit 2026-12-17-17).
- **The board and `status` still show an unrun PASS as PASS (2026-12-17-16).** Their round counts
  come from `factory_records.card_reading()` (`scripts/factory_records.py`, line ~742), which
  doesn't read `runs/unrun`, so a round `verdicts` holds for a mend shows a clean PASS on the
  board until the mend is done.
- **Reading a held change spends its approving hold while it still waits (bug 2026-12-11-17,
  low).** `factory.py start <NNN> --for build` on a change held with `hold --approves` stamps
  `RELEASED:` into `runs/held.md` whenever `released.starts` is false, even when the only reason is
  `still waits on <n>`, the hold's own condition. The build then no longer starts by itself when
  those changes land, and the next `/sdlc-factory:build NNN` asks again. Spending the yes is right
  when something changed since it was given (the run, the base branch's factory config or gate, a
  new wait, a dropped dependency), as 303's D5 meant, not for "not yet". The build skill's Step 0
  also says `start` "writes nothing", which led a supervisor to read a held change with it.

## Outcome

- `runs/unrun` is in `WATCHED` (and the landing's own-records list where `runs/unrecorded` is), so
  a builder or resolver session that changes or deletes it is a `runs/edited.md` stop, as for
  `runs/unrecorded`; a vouched `runs/unrun` that is later missing reads as `UNRUN_FORGED`, as an
  edited one does.
- `card_reading()` reads the vouched `runs/unrun` and shows a listed reply as unrun (not PASS) in
  the board's and `status`'s round counts, with `factory.py`'s copy of the parsing kept in step as
  `tests/test_modules.py` pins.
- `start --for build` on an approving hold whose only reason not to start is `still waits on <n>`
  writes nothing and leaves the hold unspent, so the run still starts by itself once those land;
  any other reason spends it, as today. The build skill's Step 0 says which `start` readings write.
- Tests pin each: a deleted or edited `runs/unrun` stops the run; a listed reply shows as unrun on
  the board's reading; `start` on a still-waiting hold leaves `runs/held.md` unchanged, and on a
  changed run still spends it.
- `./check.sh` passes.
- **Moves O3:** fewer surprise re-asks and fewer passes shown that no command stood behind.

## Affected

- **Area:** the factory's run records and the readings of them.
- **Files & components:** `plugins/factory/scripts/factory.py` (`WATCHED`, `unrun_replies()`,
  `cmd_start()`/the hold's release check), possibly `plugins/factory/scripts/holding.py`,
  `scripts/factory_records.py` (`card_reading()`), the build skill's Step 0, and tests.
- **Downstream:** every factory run, the board and `status`.
- **Contracts:** core reads a run's records only through `factory_records.py`, its copies pinned;
  a held yes starts one run and is spent when something it approved changed; records are vouched.

## Constraints

- A hold is never released by a reading alone; only the existing release path spends it.
- No new state file.

## Open questions

- None.

## Approach

Add `runs/unrun` to `WATCHED` and to the landing's own-records list beside `runs/unrecorded`, and
make `unrun_replies()` read a vouched-then-missing file as `UNRUN_FORGED`. Teach `card_reading()`
to read the vouched `runs/unrun` and count a listed reply as unrun, mirroring `factory.py`'s
parsing with a pinned copy. In `start`'s released check, leave the hold unspent when `why` holds
only `still waits on` lines, and update the build skill's Step 0 wording. Tests for each.
Nits taken in: 2026-12-17-17.
