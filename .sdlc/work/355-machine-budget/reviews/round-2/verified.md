- KEPT: code: C1: plugins/factory/scripts/factory.py:5241: a second gate reads memory while another gate holds the only turn, so under pressure it expires as a memory wait instead of a slot wait; read memory only when `slot_pick()` would give this step something from the free slots, make the same change in `scripts/sdlc.py:3942`, and test one gate held, memory short and other slots free

## Notes

- **C1:** confirmed by reading `slot_range()`, `slot_pick()`, `machine_slots()` and `_hand_slot()`; I didn't rerun the reviewer's reproduction.
  - With 10 slots and `gate_jobs = 1`, the first gate holds slots 0–6, leaving 7–9 free.
  - A second gate's `slot_pick()` returns `[]` because the turn is taken. `mine & set(free)` is still non-empty, since a gate's range is now the whole pool, so memory is read and `MemoryWaitExpired` can be raised.
  - This goes against 317's "with none of its slots free, memory is not read", which both docstrings still state.
- **The fix:** an `accept` behind a running gate would still read memory, because it has no turn and can take slots 7–9, though fewer than it needs. The requested change doesn't cover that case, and I wouldn't widen it.
- **Gate:** I didn't run it. `build/round-2.gate.md` records PASS with `./round-check.sh` (scope: round).
