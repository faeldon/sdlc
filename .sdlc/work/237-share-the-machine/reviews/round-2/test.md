VERDICT: PASS

The kept change from last round is made. `checks.md` now matches every literal with `grep -qF`, and the README and CONTRIBUTING lines are checked as well as REFERENCE.md.

## Notes
- **Requirement coverage:**
  - R1: `test_the_share_divides_the_cores` and `test_the_share_falls_back_to_the_affinity_then_the_count`.
  - R2: `test_the_gate_gives_its_check_the_share`.
  - R3: `test_an_agent_session_gets_the_share`.
  - R4, R5: `test_the_hand_gate_gives_its_check_the_share` and `test_the_share_copies_are_the_factorys`.
  - R6, R7: `test_no_memory_reading_never_waits`, plus `test_a_test_never_reads_this_machines_memory`.
  - R8, R9: `test_a_gate_waits_while_memory_is_short`, `test_a_memory_wait_past_its_bound_parks_on_memory` and `test_a_landing_gate_past_its_memory_wait_names_memory`.
  - R10, R11: `test_a_hand_gate_waits_while_memory_is_short`, `test_a_hand_gate_past_its_memory_wait_refuses` and `test_the_memory_copies_are_the_factorys`.
  - R13: `test_check_sh_takes_the_share`.
  - I read these by name and did not run them.
- **Gate:** `build/round-2.gate.md` says `GATE: PASS`, `Command: ./check.sh`, `Exit: 0`, `Tree: unchanged`.
- **`checks.md`, section "The docs name the share and the memory wait (R14)":** this is a sound check. Each literal is in the docs, so I expect it to exit 0 and leave the tree unchanged:
  - the `### The machine's share: \`SDLC_CPUS\`` heading, at REFERENCE.md:226;
  - `pytest -n "${SDLC_CPUS:-auto}"`, at REFERENCE.md:240;
  - `the machine stayed short`, at REFERENCE.md:855;
  - `the slot wait and any memory wait before it`, at REFERENCE.md:1464;
  - `parks on \`memory\`` and `cores / gate_jobs in SDLC_CPUS`, in `plugins/factory/README.md`;
  - `SDLC_CPUS`, in `docs/CONTRIBUTING.md`.
- **A slip on my part:** I ran the check's block once by mistake. It ran from the change folder rather than the checkout root, so it failed on a missing path (`rc=2`) and changed nothing.
- NIT: tests/test_hand_gate.py:1: `_cores` and `_readings` are copied in three test files (`test_factory_gate.py`, `test_factory_park.py`, `test_hand_gate.py`), so a fourth caller would need a fourth copy {tests S low}

I ran no test myself.
