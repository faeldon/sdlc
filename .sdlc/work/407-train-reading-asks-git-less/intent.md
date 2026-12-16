---
id: 407
slug: train-reading-asks-git-less
tier: 2
impact: patch
stage: shipped
created: 2026-12-16
opened: 2026-12-16T12:39Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-16-4
depends_on:
serves: [O5]
origin: self
---

# 407 — The train's plain reading asks git less

## Problem

`factory.py train` with no flags (`cmd_train()` into `_train_reading()`,
`plugins/factory/scripts/landing.py`) is taken before every step of a landing: by the unattended
loop (`train --run`), by the land skill's Step 0 and by the tests' `tests/train_driver.py`. 310's
notes measured 352 git calls for the 12 readings of a green train of three, against 142 for all of
its `land`, `gate --land` and `land --close` steps together (388's notes). `tests/test_train.py`
bounds the readings at `READING_GIT_BOUND` (370), a train of two at 559 git processes with 508
measured, and a train of three's steps at `STEP_GIT_BOUND` (156). 310, 385 and 388 removed repeats
within one command; what is left is that every reading starts from nothing, so the readings now
cost more git than the steps they choose. `test_train.py` is also the suite's heaviest file (35% of
its serial time on 2026-12-16), much of it spent driving trains through these readings.

## Outcome

- `notes.md` holds a profile taken before any cut: git processes per reading, by calling function,
  at each step of a green train of three, so each cut is chosen from a measured count.
- A train of three's readings ask git measurably fewer times, and `READING_GIT_BOUND`,
  `TRAIN_GIT_BOUND` and `STEP_GIT_BOUND` in `tests/test_train.py` are lowered to the new figures
  with the same margin they have now.
- No answer outlives a write: the git memo's rules hold (385 R1–R4: a write, a child process, a
  lock or a wait empties it), and nothing is kept on disk between processes. Every existing train
  test passes unchanged in what it asserts.
- `notes.md` records `tests/test_train.py`'s summed test durations before and after.
- `./check.sh` passes.
- **Moves O5:** a landing costs fewer git processes, and the gate that runs the train tests is
  lighter.

## Affected

- **Area:** the factory's landing train.
- **Files & components:** `plugins/factory/scripts/landing.py` (`cmd_train()`,
  `_train_reading()` and what they call), possibly `plugins/factory/scripts/factory.py` (the git
  memo), `tests/test_train.py` (the three bounds), and `notes.md`.
- **Downstream:** every landing, by hand or by autopilot; the gate's run time.
- **Contracts:** `landing.py` is on `[review] sensitive`; the memo's rule that no answer outlives a
  write (385); the train's state lives in the git common dir, never in a tree; the reading's JSON is
  read by the land skill, the loop and the board, so its fields and their meaning stay as they are.

## Constraints

- The reading's output is identical for the same repo state: only how it is computed changes.
- Nothing cached across processes, and nothing cached across a write within one.
- Profile first; a cut the profile doesn't support isn't made.

## Open questions

- ~~Which questions does a reading ask about every change when only the next step's change needs
  them?~~ Resolved: the spec's Design lists the candidates from the code, and R1's profile decides
  which are cut (cut kind 1).
- ~~Which answers cannot change between two readings with no step between them, and can any be
  reused within one reading without breaking the memo's rules?~~ Resolved: only reads keyed by a
  commit id; nothing is reused across readings (R6), and within one a commit-keyed read may move
  ahead of a memo boundary (cut kind 2).
