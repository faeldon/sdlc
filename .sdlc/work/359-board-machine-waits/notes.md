# Notes

- [x] The hand gate (`sdlc.py`'s `_hand_slot()`) still takes slots with no hold and writes no → seed: 2026-12-13-17
  cause into its ticket (D-default in the round's report), so the board's strip leaves its slots
  out of `used` and shows its wait as `cause unknown`. Giving it a hold and a cause would mean
  copies of `_take_hold()`/`_note_cause()` in core, pinned to the factory's.
- [x] `machine_slots()` writes `MACHINE_READING` on every memory read (every `SLOT_POLL` for a step → dropped: R5 asks for each reading to be written, and nothing shows the write costing any load
  behind the head with a slot of its own free), as R5 asks. If that write ever shows up as load,
  writing only when the reading changes or once per `MEMORY_POLL` would do the board as well.
- [x] A row of `runs/machine-waits.jsonl` keeps seconds per cause, not spans; close lays a row's → dropped: the plan chose this layout, the retrospective reads the exact seconds, and only close's split of an alternating wait is approximate
  span out as the slots' wait first, then memory's (`machine_spans()`). Recording each cause's own
  spans would make the splits exact where a wait alternates.
