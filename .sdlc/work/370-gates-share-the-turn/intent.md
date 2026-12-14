---
id: 370
slug: gates-share-the-turn
tier: 2
impact: patch
stage: shipped
created: 2026-12-14
opened: 2026-12-14T01:35Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-14-16
depends_on:
serves: [O5]
origin: self
---

# 370 — Let gates admitted by measured fit share or skip the gate turn

## Problem

366-admit-by-measured-fit made heavy factory steps start by measured fit: a step starts when the
cores in use plus what its kind has measured fit under the machine's cores, with no memory
pressure. But every gate still needs one of the gate turns, the first `gate_jobs` slots of the
pool (`gate_turns()`, `slot_pick()` in `plugins/factory/scripts/factory.py`), and with the
default `gate_jobs = 1` there is one turn. So two gates never run at once, however well they fit:
a second change's gate waits the whole of the first one's run (about 12 minutes on this repo)
while the cores sit under their target. 366 left this as an undone note (its D2, decided "land as
built and file the gate turn"), and its spec's Verification step 2, "Gates sometimes run two at
once", can't hold until this lands.

The turn was the fixed weights' guard against two gates overloading the machine. Under measured
fit the CPU reading already guards that, so for a gate admitted by fit the turn is a second bound
that only serialises.

## Outcome

- A gate admitted by measured fit no longer waits for a gate turn: two gates whose measured cores
  fit together under the target run at once, with the default `gate_jobs = 1`.
- A gate admitted by its fixed weight (no measured history, no CPU reading, or a reading that
  failed) still takes a turn exactly as today, so a machine with no reading behaves as it does now.
- A check inside an agent's session still always finds room: `slot_range()`'s reserve for a
  nested check is kept.
- Queue order holds: a gate admitted by fit never overtakes a step ahead of it in line.
- The board's machine strip and `status` still say how each held slot was admitted.
- **Moves O5:** a factory run stops serialising gates that would fit, and the host's machine is
  used without starving it.

## Affected

- **Area:** the factory's machine pool and gate queue.
- **Files & components:** `plugins/factory/scripts/factory.py` (`gate_turns()`, `slot_pick()`,
  `slot_range()`, `take_plan()`, `machine_slots()`), its pinned copies in
  `scripts/factory_records.py`, `tests/test_machine.py`, `tests/test_gate_queue.py`, the factory
  README's and `docs/REFERENCE.md`'s machine sections, `AGENTS.md`'s factory paragraph.
- **Downstream:** every factory run's gates, the landing train's tip gate, the hand gate
  (`sdlc.py gate`, which reads the pool through `factory_records.py`), the board's strip and
  `status`'s Machine line.
- **Contracts:** the copies of `factory.py`'s pool functions in `scripts/factory_records.py`,
  pinned by `tests/test_modules.py`; `[machine] gate_jobs` keeps its meaning for a gate admitted
  by fixed weight.

## Constraints

- Every wait still ends: no gate waits forever on a turn or on cores, and `SLOT_WAIT` still
  bounds it.
- No new config key unless its default keeps today's behaviour for a gate admitted by fixed
  weight.
- The landing's gate (`level: land`) keeps its place at the head of the queue.

## Open questions

- ~~Share or skip? A gate admitted by fit could skip the turn altogether, or the turns could be
  shared (more turns while the CPU reading has room). Which is simpler and keeps every wait
  ending?~~ Resolved: skip; a gate admitted by fit takes no turn and picks like an accept (spec R2, Design).
- ~~Does a fit gate still count against `gate_jobs` for the hand gate, which may not have a CPU
  reading of its own?~~ Resolved: the hand gate never admits by fit and still takes a turn; a fit gate holds one only when the pool past the turns is full (spec R9).
