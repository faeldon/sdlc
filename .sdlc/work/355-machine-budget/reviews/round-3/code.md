VERDICT: PASS

## Notes

**The kept change is made.** `machine_slots()` in `factory.py` and `_hand_slot()` in `scripts/sdlc.py` now read memory only when the step was given its slots, or `slot_pick()` would give it something from the free ones. So a second gate with no turn free ends in a plain slot timeout. Both have a test that holds one gate's turn with memory short and checks that memory is never read. The existing tests for waiting behind the head (317) are still in place. I found nothing new that the rework broke.

The three round 2 nits are all still true:

- NIT: plugins/factory/prompts/common.md:14: The builder's and resolver's prompt still says `check` "waits for a gate slot". It now waits for a gate's weight, less what the session holds. {docs S low}
- NIT: plugins/factory/scripts/factory.py:4893: With `gate_jobs` larger than `slots` (5 on a pool of 4), only 4 gates fit, so the "gate_jobs = N gates still fit" wording is not true there. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:5151: no test reads the new agents' wait line (`N of the M slots agents may hold in use`), so it could revert to the old pool-only line unnoticed. {tests S low}

**Done well:** the fix reuses `slot_pick()`, the same rule that hands out slots, instead of adding a second condition about turns. The factory and hand-gate copies stay the same.

**What I ran:**
- **Gate record:** `build/round-3.gate.md` is green (`./round-check.sh`, `Scope: round`). I did not rerun the gate.
- **Named tests:** `uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py::test_a_gate_with_no_turn_free_never_reads_memory tests/test_hand_gate.py::test_a_hand_gate_with_no_turn_free_never_reads_memory tests/test_machine.py::test_a_heavy_step_is_not_starved_by_light_ones` gave 4 passed.
