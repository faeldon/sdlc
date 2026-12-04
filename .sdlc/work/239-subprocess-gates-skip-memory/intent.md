---
id: 239
slug: subprocess-gates-skip-memory
tier: 1
impact: none
stage: shipped
created: 2026-12-04
opened: 2026-12-03T23:55Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-2]
reworks: [237]
serves: [O6]
origin: self
---

# 239 — Gates the test suite starts as subprocesses never read the machine's memory

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Since 237, a gate waits out memory pressure once it holds a slot. The `no_memory_reading` fixture
in `tests/conftest.py` turns that wait off by patching `memory_pressure()` on each script module
loaded in the test process. But several tests start the factory as a subprocess: `train --run`
(`test_a_train_run_killed_at_its_gate_resumes`), `autopilot --run`
(`test_autopilot_run_lands_a_seed_through_real_subprocesses`), and two `gate` processes sharing one
slot (`test_two_gates_with_a_limit_of_one_run_one_after_the_other`). A child process never sees
the patch, so its gate reads this machine's real pressure and waits, for up to `SLOT_WAIT`.

On 2026-12-04, 238's round-1 gate ran `./check.sh` (`pytest -n 18`) with
`kern.memorystatus_vm_pressure_level` at 2: it took 21 minutes and failed those 4 tests, which
would have sent 238's builder to fix a failure it didn't cause. The 18 workers likely add to the
very pressure that stalls their child gates. The train test also leaves its `train --run` and a
blocking `gate.py` running when its assert fails: they ran on for over 18 minutes, until killed by
hand.

## Outcome

- With the machine under memory pressure, `./check.sh` passes, and no gate a test starts, in its
  own process or a child process, reads this machine's memory, unless the test is marked
  `real_memory`.
- A test proves that a child `factory.py gate` started under the suite's setup doesn't wait on
  memory pressure, even with a stand-in reading that says there is pressure.
- `test_a_train_run_killed_at_its_gate_resumes` and its Windows twin leave no `train --run` or
  `gate.py` running, whether they pass or fail.
- The hand gate (`sdlc.py gate`) follows the same rule, its copy of `memory_pressure()` pinned to
  `factory.py`'s.
- **Moves O6:** a factory run stops only for a red gate its own change caused, never for one the
  test suite stalled on this machine's memory.

## Affected

- `tests/conftest.py`: the `no_memory_reading` fixture.
- `plugins/factory/scripts/factory.py` and `scripts/sdlc.py`: `memory_pressure()` and its pinned
  copy.
- `tests/test_train.py`: `_killed_at_its_gate`'s cleanup.
- The tests that pin the copies (`tests/test_hand_gate.py`, `tests/test_modules.py`).
- Read by every gate in this repo (`main`'s `./check.sh` and every factory build's gate), and in
  hosts by the real memory wait, which must not change.

## Constraints

- A real gate in a host still waits out memory pressure exactly as 237 made it; only the suite's
  own gates skip it.
- Any switch used must be one a host never sets by accident, and documented where it lives.
- `memory_pressure()` still never raises, and its copies stay identical (`tests/test_modules.py`).
- Tests marked `real_memory` still read the machine.

## Approach

Have `no_memory_reading` also set an environment variable that child processes inherit
(`monkeypatch.setenv`) beside the in-process patch, and have both `memory_pressure()` copies return
None when it is set. Wrap `_killed_at_its_gate`'s kill and wait in `try`/`finally`, so the loop's
process group is killed even when an assert fails. Add a test that starts `factory.py gate` as a
child with the variable set and a stand-in pressure reading, and shows it doesn't wait.

## Open questions

- What's the variable called, and is it documented in `docs/REFERENCE.md` as a switch a host may
  use (in its own CI, say), or only in `CONTRIBUTING.md` as the test suite's own?
- Should the other tests that start `train --run` or `autopilot --run` get the same `finally`
  cleanup, or only the one seen leaking?
