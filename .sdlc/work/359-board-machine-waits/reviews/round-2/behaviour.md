VERDICT: PASS

## Notes

- **End-to-end path (slots full):** I reran it in a fresh scratch host with `[machine] slots = 1` and two `factory.py check` runs, standing in for two full builds.
  - The waiting card read `waiting for the machine: place 1 · gate · 7s · slots full`.
  - The band read `1 of 1 slots in use (gate 1) · memory: no pressure at <time>`.
  - `status` ended its queue line with `slots full`, and `/state.json` carried `machine` and the card's `machine_wait`.
  - There were no page errors.
  - Afterwards no hold or ticket was left in the git common dir. The waiting change had one `check` row (`pool` 20.1, `took` true), and the change that never waited had none.
- **The rework:** the only production changes I saw in `factory.py` and `landing.py` that bear on the kept list and nits are the expired-wait wording and its comments. The new tests for close's wiring, a second wait, a wait that switches cause, the slot locks and memory dominating all pass, along with the two updated close tests and the retrospective's count test (9 passed). I didn't repeat the builder's removal of the wiring to see the close test fail. Its assertions on non-zero `pool` and `memory` fields depend on that wiring.
- **Kept changes from round 1:** the tests and doc wording they asked for are in place, so I raise none of them again.
- **Not run:** I didn't run a real `agent`, `precheck`, `accept`, close or retrospective, or try real memory pressure. The person's look under two real builds is still to do.
- **`checks.md`:** the change folder has none, so there is nothing to predict.
- **Gate:** `build/round-2.gate.md` records PASS with `Scope: round`.
- **Open defaults:** D1 to D3 in `decisions.md` are unanswered. D3 changes the spec's `, retry` to `; retry` in the machine park's line. I haven't raised any of them.

## Evidence

$ python3 /tmp/b359r2.PoQXmZ/e2e.py "$PWD" /tmp/b359r2.PoQXmZ
$ uv run --group dev pytest -q -n 1 tests/test_archive.py::test_close_splits_the_machines_waits_from_the_branch tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_close_splits_a_factory_changes_idle tests/test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first tests/test_machine.py::test_an_expired_wait_is_recorded tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds tests/test_board.py::test_reading_the_machine_opens_no_slot_lock tests/test_retro.py::test_memory_dominates_when_it_held_the_more tests/test_retro.py::test_the_retro_counts_machine_waits_by_step_and_cause
