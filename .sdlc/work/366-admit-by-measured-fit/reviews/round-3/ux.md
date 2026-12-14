VERDICT: PASS

## Notes

**Read**
- Both round-3 screenshots, at 1280x800 and 390x844.
- `spec.md`, `decisions.md`, my round-2 review and the round-3 gate record (PASS, scope: round).
- `factory.py`: the `machine_slots()` wait loop and docstring, `_cpu_busy()` and `_waiting_cores()`.
- The machine-budget and gate-queue passages in `README.md`, and the measured-fit passage in `docs/REFERENCE.md`.
- The new and updated overtaking tests in `tests/test_machine.py`.
- The places where `board.html` and `sdlc.py` word the cause and the split between measured fit and fixed weight.

**The kept change:** the rework made it. With no live hold, a step now waits when a step ahead of it in line is waiting for cores (`factory.py:5657-5665`). The first such head has nothing ahead of it, so it starts. `test_a_lone_step_never_overtakes_a_head_waiting_for_cores` covers the case with no live hold.

**States the screenshots don't show**

Neither screenshot has a held slot or a waiting step, so I judged the machine line, the queue strip and `cores busy` from code only, including how they would wrap on a phone.
- **Nothing held or waiting:** there is no machine line or strip.
- **Held:** `status` and the board split the slots into measured fit and fixed weight.
- **Waiting on cores:** the terminal says the cores in use, the target, what the step needs, and whether the CPU is stalled.
- **Wait runs out:** it ends with the slot-wait error.

**Smaller findings (none required)**
1. `factory.py:5662-5676`: a step waiting only because a step ahead goes first can print `waiting for cores (2.0 of 10 in use, this step needs 1.0)`. It looks as if the step fits, and nothing says it is waiting its turn. In the no-live-hold case the wait should be short, because the head starts on its next poll. Naming the reason, such as `behind a step in line waiting for cores`, would be clearer.
2. `factory.py:5655-5664`: the "in use" figure includes cores that steps ahead are only waiting for, so it can exceed what is really running. This is my round-2 smaller finding, unchanged.
3. `factory.py:5644-5653`: a reading that fails mid-wait switches to the fixed weight without saying so. This is also unchanged.
4. `docs/REFERENCE.md:314-321`: the summary omits when a step never waits on cores, and that a step never overtakes one ahead of it in line. The README says both.

**Done well:** the README now states the new rule in one plain sentence. A lone step never waits on cores unless a step ahead of it in line is waiting for them, and a light step never overtakes a heavy one.
