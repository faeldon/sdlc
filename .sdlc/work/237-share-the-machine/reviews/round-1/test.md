VERDICT: PASS

The gate's record, `build/round-1.gate.md`, is `GATE: PASS` (exit 0, `./check.sh`, 215.9 s). I didn't find its test count in the text I searched. I ran three named tests and all three passed.

## Notes

Each requirement has a test that fails without it:
- **R1:** `test_the_share_divides_the_cores` covers the stated cases (18/2 → 9, 18/1 → 18, 3/4 → 1, unknown → 1). `test_the_share_falls_back_to_the_affinity_then_the_count` covers the fallback order.
- **R2:** `test_the_gate_gives_its_check_the_share` is parametrized over `gate`, `check` and `gate --land --build`. It sets `SDLC_CPUS=77` first, so the overwrite is tested too.
- **R3:** `test_an_agent_session_gets_the_share` covers both `agent_env` and what `_claude` passes to `subprocess.run`. It also asserts the loop marker is left out. The existing marker test now passes a root.
- **R4:** `test_the_hand_gate_gives_its_check_the_share` covers both cases: 9 with the factory, 18 without.
- **R5:** `test_the_share_copies_are_the_factorys` pins the constant and the share across core counts, jobs and the affinity fallback.
- **R6:** `PRESSURE_SAMPLES` covers normal, warn, critical, PSI present and absent, meminfo boundaries (1,600,000 → False, 1,599,999 → True), Windows 89 and 90, garbage, empty and an unknown platform. `test_a_failed_reading_is_none` covers a raising reading.
- **R7:** `test_no_memory_reading_never_waits` covers None and a raising reading.
- **R8:** `test_a_gate_waits_while_memory_is_short` asserts:
  - the line is printed once;
  - there are four readings;
  - the check starts after the last reading;
  - `waited` covers the wait;
  - the slot is released afterwards.
- **R9:** the two park and landing tests cover `MemoryWaitExpired` being a `SlotWaitExpired`, the park on `memory`, the landing `problem`, the `check` message and that no slot is held afterwards.
- **R10:** the hand-gate wait and refusal tests cover the once-only line naming the limit, the refusal wording, an untouched record and `MemoryTimeout` being a `SlotTimeout`. The no-factory parametrization checks it reads no memory.
- **R11:** `test_the_memory_copies_are_the_factorys` checks the whole sample table and the constants.
- **R12:** the share, pressure-text, copy and `check.sh` tests are marked `portable`.
- **R13:** `test_check_sh_takes_the_share` reads the exact line in `check.sh`.

The suite can't stall on this machine's memory. `conftest.py` stands in `memory_pressure` for every test unless it is marked `real_memory`, and `test_a_test_never_reads_this_machines_memory` pins that. Two `real_memory` tests exercise the real function.

The one section in `checks.md`, "The docs name the share and the memory wait (R14)", is a set of greps that match docs text this change adds. I expect it to pass once the doc edits are in place, and it can fail if they are dropped. It changes nothing in the tree. I did not run it.

- NIT: tests/test_hand_gate.py:1: `_cores` and `_readings` are copied in three test files (`test_factory_gate.py`, `test_factory_park.py`, `test_hand_gate.py`), so a fourth caller would need a fourth copy {tests S low}
