I fixed the one bug round 2 kept and added the test the nit asked for. The full gate passed: 5717 passed, 61 skipped, lint clean, both plugin validations passed. Nothing is committed.

**The kept change (memory read by a gate that can't start).** Since round 1 a gate may use any slot, so the old rule ("read memory while any slot this step may use is free") also fired for a second gate whose only turn was held. Under memory pressure that gate waited on memory and gave up with `MemoryWaitExpired`. A build round's gate would then have parked on `memory` instead of `gate slot`, and a landing would have stopped the train naming memory.
- Now a step behind the head reads memory only while `slot_pick()` would give it something from the free slots. `machine_slots()` in `factory.py` and the hand gate's `_hand_slot()` in `scripts/sdlc.py` both do this. The behind-the-head case from change 317 still reads memory, because there the gate can take the free slot, and its existing hand-gate test still passes.
- New tests: `test_a_gate_with_no_turn_free_never_reads_memory` in `tests/test_machine.py`, and `test_a_hand_gate_with_no_turn_free_never_reads_memory` in `tests/test_hand_gate.py`. Each holds one gate's turn with memory short and other slots free. Both failed before the fix. Now each ends in a plain slot timeout, with no memory read and no memory line.

**Nit.** `test_a_heavy_step_is_not_starved_by_light_ones` now adds a gate ahead whose only turn (slot 0) is held, followed by an agent and then an accept. The gate gets nothing, and each step behind it starts. This already passed before any change, because it pins how the code behaves today.

**`plan.md`:** a round-2 line in "As built". `notes.md` is unchanged.

The full-gate run was piped to show only its summary and finished in the background, so it is not cited below; the cited commands cover the changed code.

- UNTESTABLE: none
- PERSON: run three builds and a landing in parallel on one machine, and check that the load average stays near the core count and that `status` and the board list agents and gates with their kinds; the maintainer

## Evidence

$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -n auto tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/test_factory_park.py
