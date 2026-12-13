VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:5241: the rework makes a second gate read memory while another gate holds the only turn. A gate's range is now the whole pool, so `mine & set(free)` is true whenever any slot is free, even though `slot_pick()` gives that gate nothing. I ran it (pool of 10, one gate held, memory pressure): the second gate printed `waiting for memory` and raised `MemoryWaitExpired`. A build round's gate would then park on `memory` instead of `gate slot`, and a landing's train would stop naming memory. Round 1's range was all held by the first gate, so it did not read memory there, and R10 says "With nothing free, memory is not read". Fix: behind the head, read memory only when this step could take something from what is free, i.e. `slot_pick(kind, need, set(free), slots, jobs)` is non-empty. Make the same change in the hand gate's copy (`scripts/sdlc.py:3942`, with `"gate"`). Add a test where one gate is held, memory is short, other slots are free, and a second gate ends in a plain `SlotWaitExpired` without reading memory.

## Notes

All the changes kept from round 1 are made:
- **Gate slots:** a gate now holds a turn slot and takes the rest from anywhere, with a test for one agent on slot `gate-1`.
- **Leaked hold:** the `no_machine_hold` fixture is in `tests/conftest.py`.
- **Tests:** the autopilot and seed holds, the UI review's hold, the agent past the wait (including the memory wording), the nested check and the real `_sdlc()` share are all covered.
- **Wait message and README:** the agents' wait line now names their own room, and both README edits are in.
- **Agent prompts:** the nit handed to the builder is done.

The first two nits below are from round 1 and still true.

- NIT: plugins/factory/prompts/common.md:14: The builder's and resolver's prompt still says `check` "waits for a gate slot". It now waits for a gate's weight, less what the session holds. {docs S low}
- NIT: plugins/factory/scripts/factory.py:4893: With `gate_jobs` larger than `slots` (5 on a pool of 4), only 4 gates fit, so the "gate_jobs = N gates still fit" wording is not true there. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:5151: no test reads the new agents' wait line (`N of the M slots agents may hold in use`), so it could revert to the old pool-only line unnoticed. {tests S low}

**Done well:** the turn-slot rule keeps the old lock names and the `gate_jobs` cap. `slot_pick()` is small and pure, and its copy in core is pinned. In a probe of seven pool shapes, the number of gates that fit matched `gate_jobs`, except where the pool is too small for that many.

**What I ran:**
- **Gate record:** `build/round-2.gate.md` is green (`./round-check.sh`, `Scope: round`). I did not rerun the gate.
- **With the hold set:** `SDLC_MACHINE_HELD=1 uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_machine.py` plus the four tests named last round: 120 passed.
- **Slot probes:** `take_plan()` calls from `scripts/factory_records.py` through `uv run --group dev python`.
- **Memory case:** a `uv run --group dev python` script against `factory.machine_slots()` in a scratch repo.
