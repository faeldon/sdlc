---
id: 317
slug: gate-queue-leftovers
tier: 1
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T00:36Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-08-7, 2026-12-08-8]
depends_on:
serves: [O3]
origin: self
---

# 317 — The gate queue's leftovers: a real POSIX unlock, its grace tested, and memory read by every waiter

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

309-gate-slot-queue left three things behind:

- `scripts/closing.py`'s `_flock_unlock()` and `scripts/board.py`'s `_release()` are no-ops on
  POSIX, leaving a flock to the descriptor's close. That is right for every caller today, since
  each closes at once, but it is the trap 309 hit in `factory.py`'s `_unlock()`, where a lock held
  past its use deadlocked the queue (2026-12-08-7).
- The `SLOT_GRACE` retry in `gate_slot()` (`plugins/factory/scripts/factory.py`) and in the hand
  gate's `_hand_slot()` (`scripts/sdlc.py`), which keeps R12 when the gate ahead has taken its
  slot but not yet removed its ticket, has no test that fails without it: the only test naming it
  pins the two constants, and `test_an_uncontested_gate_starts_as_before` never reaches the grace
  (2026-12-08-8).
- Under memory pressure only the gate at the head of the queue reads memory, so the gates behind
  it time out as `SlotWaitExpired` and report busy slots while a slot was free, though the README
  says a build round's gate parks on `memory` (nit 2026-12-08-9).

## Outcome

- `_flock_unlock()` and `_release()` really release on POSIX (`LOCK_UN`), as `factory.py`'s
  `_unlock()` does since 309, and every caller still closes as before.
- One test for `gate_slot()` and one for `_hand_slot()` fail when the `SLOT_GRACE` retry is
  removed: two slots, one held, a live ticket ahead that is dropped just after the waiter's ticket
  appears, the grace made large; each asserts the gate waited 0 and printed nothing.
- A gate behind the head under memory pressure reports, and parks on, `memory` rather than busy
  slots, as the README says; a test shows it.
- Every other gate, lock and close behaves as today.
- **Moves O3:** the gate queue tells a waiting change the true reason it waits.

## Affected

- **Area:** the gate queue and its locks; close's main lock; the board's lock
- **Files & components:** `scripts/closing.py`, `scripts/board.py`,
  `plugins/factory/scripts/factory.py`, `scripts/sdlc.py` (the hand gate's slot), their tests
  (`tests/test_gate_queue.py`, `tests/test_hand_gate.py`, the close and board lock tests)
- **Downstream:** every gate, landing and close
- **Contracts:** `scripts/closing.py` is `[review] sensitive` (close holds `_main_lock()` from its
  merge to its `Close` commit); the Windows rules (no `fcntl` at module top); the hand gate's
  copies of the slot code are pinned to `factory.py`'s (`tests/test_hand_gate.py`)

## Constraints

- No lock is released earlier than its holder is done with it: `LOCK_UN` goes where the close
  already happens, never before.
- Windows keeps its own path (`msvcrt`), imported inside the function.

## Open questions

- Should a gate behind the head read memory itself on each poll, or take the head's last reading?

## Approach

Make `_flock_unlock()` and `_release()` call `fcntl.flock(fd, LOCK_UN)` before closing, as
`_unlock()` does. Add the two `SLOT_GRACE` tests as 309's notes describe (monkeypatch the grace
large, a thread drops the ticket ahead), checking each fails with the grace set to 0. Let a gate
behind the head read memory pressure on its poll and park on `memory` when it holds, and test it.
Run the gate.

Nits taken in: 2026-12-08-9.
