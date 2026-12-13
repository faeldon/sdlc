The review is done and I'm writing it up now. I found two changes to make: a slot-allocation bug that can leave a gate waiting while 9 of 10 slots are free, and four tests that fail when run inside an agent's session.

VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:4893: A gate may lock only slots `0 .. gate*gate_jobs-1` (0–6 on a pool of 10), and that range includes the agents' lowest slot, 6. If one agent is left on slot 6, `take_plan()` returns None for a gate with 9 of 10 slots free; I ran it to confirm. The gate then waits on that one session, up to `SLOT_WAIT`, and parks, while new agents keep taking the free top slots. The spec's Design says a gate or accept "may lock any slot". Fix: enforce `gate_jobs` without pinning the whole weight to the low range. For example, a gate takes one "turn" slot from `0 .. gate_jobs-1` and the rest of its weight from anywhere; this adds no new lock name. At the least, return `range(slots)` when `gate*(gate_jobs+1) > slots`, though that still fragments with `gate_jobs = 2` on 10. Change the copy at `scripts/factory_records.py:1853` the same way, and add a test with a single agent holding slot `gate-1` and the rest free, where the gate must start.
- CHANGE: [correctness] tests/conftest.py:43: The suite now depends on the caller's `SDLC_MACHINE_HELD`, which the factory sets in every agent session. With `SDLC_MACHINE_HELD=1`, four tests fail: `test_a_memory_wait_past_its_bound_parks_on_memory`, `test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1`, `test_two_checks_with_one_slot_run_one_after_the_other` and `test_a_check_waits_for_a_gates_slot`. All four pass without it, so a builder or reviewer running them by name would see false failures once this lands. Fix: add an autouse fixture that runs `monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)`. Tests that need the variable already set it themselves.

## Notes

- NIT: plugins/factory/agents/reviewer-code.md:50: The new paragraph says the whole check runs through "the `check` command your prompt names". The same file says never to run `factory.py check`, and a reviewer's prompt names no such command. The same applies to the test, docs, security and arbiter agents. Keep the phrase R12 needs, and add that it gives no leave to run the check where the file forbids it. {docs S med}
- NIT: plugins/factory/prompts/common.md:14: The builder's and resolver's prompt still says `check` "waits for a gate slot". It now waits for a gate's weight, less what the session holds. {docs S low}
- NIT: plugins/factory/scripts/factory.py:4893: With `gate_jobs` larger than `slots` (5 on a pool of 4), only 4 gates fit, so the "gate_jobs = N gates still fit" wording is not true there. {robustness S low}

**The spec contradicts itself in one place, and the build's reading is reasonable.** The Design says a ticket ahead whose need is more than is free is left out of the count. That would let light steps starve a gate, against R5. The build instead lets that ticket claim the free slots it may take, and `test_a_heavy_step_is_not_starved_by_light_ones` pins this.

**Done well:**
- `take_plan()` and `slot_range()` are small pure functions, copied into core and pinned by tests.
- An agent past the wait leaves the change's folder byte-identical, and a test compares it.
- Every test named in the spec that I searched for exists.

**What I ran:**
- **Gate record:** `build/round-1.gate.md` is green (`./round-check.sh`, `Scope: round`). I did not rerun the gate.
- **With the variable set:** `SDLC_MACHINE_HELD=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_factory_park.py tests/test_factory_gate.py tests/test_machine.py` gave 4 failed, 210 passed.
- **Without it:** the same four tests, run by name, passed.
- **Slot plan:** a `uv run --group dev python -c` call to `take_plan()` with slot 6 held and nine free returned `None`.
