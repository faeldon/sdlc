- KEPT: code: C1: plugins/factory/scripts/factory.py:5652: with no live hold, `_cpu_busy()` returns None, so the cores waited for ahead in line are never counted and a later fit step can start before the head waiting on CPU; give the lone-step exemption only when no CPU-waiting ticket is ahead, and test the no-live-hold case

## Notes

**What I checked**
- I read `machine_slots()`, `_cpu_busy()`, `_waiting_cores()`, `take_plan()`, `slot_pick()` and `gate_queue_at()`. When `busy` is None, both `_waiting_cores()` and the CPU wait are skipped.
- `take_plan()` only withholds the slots the head claims, so a later agent can still take a slot left over.
- The race usually goes against the head. It sleeps `CPU_POLL` (5 s) between readings, while a slot waiter polls every `SLOT_POLL` (0.25 s).
- `test_a_later_step_never_overtakes_a_head_waiting_for_cores` only asserts the wait with a live hold. Its second block, with that hold still live, removes the head's ticket.
- I did not rerun the reviewer's reproduction or any test; reading the code settles it. The last attempt in the round 2 gate record passed.

**For the builder**
- The proposed fix still lets every CPU wait end. The first CPU-waiting ticket has none ahead of it, so it starts once no hold is live.
- It narrows the literal wording of R7 ("while no other live hold exists … starts whatever the reading says") for steps behind a CPU-waiting head. It does so to keep R9's queue order, which `machine_slots()`'s docstring already promises ("it never overtakes them").
- Update the "Alone in the pool it never waits on cores" sentence in that docstring to match.
- `test_a_lone_step_never_waits_on_cpu` has no ticket ahead, so it should still hold.
